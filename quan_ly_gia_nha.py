import streamlit as st
import pandas as pd
import plotly.express as px
from data_loader import load_and_clean_data, save_new_data, VALID_DISTRICTS
# Cấu hình trang
st.set_page_config(page_title="Quản Lý Giá Nhà Hà Nội", page_icon="🏙️", layout="wide")

@st.cache_data
def get_data():
    return load_and_clean_data('housing_prices.xlsx')

df_final, status = get_data()

# --- GIAO DIỆN ---
if status != "OK":
    st.error(f"⚠️ Lỗi: {status}")
    st.info("Hãy đảm bảo file 'housing_prices.xlsx' nằm cùng thư mục.")
else:
    # Sidebar
    st.sidebar.title("Quản Lý Giá Nhà Tại Hà Nội")
    st.sidebar.success("✅ Dữ liệu đã cập nhật đến tháng 12 năm 2025")
    
    found_types = df_final['Loại nhà'].unique()
    st.sidebar.info(f"Loại hình: {', '.join(found_types)}")
    selected_types = st.sidebar.multiselect("Lọc loại nhà (Xem Dashboard):", found_types, 
                                            default=found_types)
    df_display = df_final[df_final['Loại nhà'].isin(selected_types)]

    menu = st.sidebar.radio("Chức năng", ["Dashboard Tổng Quan", "Tra Cứu Chi Tiết", 
                                          "Cập Nhật Dữ Liệu"])

    # TAB 1: DASHBOARD
    if menu == "Dashboard Tổng Quan":
        st.title("📊 Tổng Quan Thị Trường")
        
        c1, c2, c3 = st.columns(3)
        c1.metric("Tổng tin đăng", len(df_display))
        c2.metric("Giá TB (Tỷ)", f"{df_display['Giá (Tỷ)'].mean():.2f}")
        
        avg_area = df_display['Diện tích (m2)'].mean()
        c3.metric("Diện tích TB", f"{avg_area:.0f} m²" if pd.notna(avg_area) else "N/A")
        
        st.markdown("---")
        
        col1, col2 = st.columns([2, 1])
        with col1:
            st.subheader("1. Bản Đồ Phân Bố Giá")
            fig_map = px.scatter_mapbox(
                df_display, lat="lat", lon="lon", 
                color="Loại nhà", size="Giá (Tỷ)",
                zoom=10.5, mapbox_style="carto-positron", height=450,
                hover_data=['Quận', 'Phường', 'Tên dự án'] 
            )
            st.plotly_chart(fig_map, use_container_width=True)
            
        with col2:
            st.subheader("2. Tỷ Lệ Loại Hình")
            fig_pie = px.pie(df_display, names='Loại nhà', hole=0.4)
            st.plotly_chart(fig_pie, use_container_width=True)

        st.markdown("---")

        col3, col4 = st.columns(2)
        with col3:
            st.subheader("3. Giá Trung Bình Theo Quận")
            avg_price = df_display.groupby('Quận')['Giá (Tỷ)'].mean().reset_index().sort_values('Giá (Tỷ)', ascending=False)
            fig_bar = px.bar(avg_price, x='Quận', y='Giá (Tỷ)', color='Giá (Tỷ)', text_auto='.2f')
            st.plotly_chart(fig_bar, use_container_width=True)
            
        with col4:
            st.subheader("4. Phân Bố Giá Theo Loại Nhà")
            fig_box = px.box(df_display, x='Loại nhà', y='Giá (Tỷ)', color='Loại nhà', points="outliers")
            st.plotly_chart(fig_box, use_container_width=True)
            
        st.markdown("---")
        
        # BIỂU ĐỒ 5
        st.subheader("5. Số Lượng Nhà Theo Quận")        
        df_count = df_display.groupby(['Quận', 'Loại nhà']).size().reset_index(name='Số lượng')
        
        fig_bar_count = px.bar(
            df_count, 
            x='Quận', 
            y='Số lượng', 
            color='Loại nhà',
            text='Số lượng',
            hover_data=['Quận', 'Loại nhà']
        )
        
        fig_bar_count.update_traces(textposition='inside')
        fig_bar_count.update_layout(xaxis_title="Quận", yaxis_title="Số lượng nhà")
        
        st.plotly_chart(fig_bar_count, use_container_width=True)

    # TAB 2: TRA CỨU
    elif menu == "Tra Cứu Chi Tiết":
        st.title("🔎 Tra Cứu Thông Tin")
        
        c1, c2, c3 = st.columns(3)
        quan = c1.selectbox("Quận", ["Tất cả"] + sorted(list(df_final['Quận'].unique())))
        loai = c2.selectbox("Loại nhà", ["Tất cả"] + sorted(list(df_final['Loại nhà'].unique())))
        gia = c3.slider("Khoảng giá (Tỷ)", 0.0, 1000.0, (0.0, 1000.0))
        
        search_term = st.text_input("🔍 Tìm kiếm theo tên Dự án (Ví dụ: Vinhomes, Ciputra...)", "")
        
        df_view = df_final.copy()
        if quan != "Tất cả": 
            df_view = df_view[df_view['Quận'] == quan]
        if loai != "Tất cả": 
            df_view = df_view[df_view['Loại nhà'] == loai]
        
        df_view = df_view[(df_view['Giá (Tỷ)'] >= gia[0]) & (df_view['Giá (Tỷ)'] <= gia[1])]
        
        if search_term:
            df_view = df_view[df_view['Tên dự án'].str.contains(search_term, case=False, na=False)]
        
        st.write(f"Tìm thấy **{len(df_view)}** kết quả:")
        st.dataframe(
            df_view[['Quận', 'Phường', 'Tên dự án', 'Loại nhà', 'Diện tích (m2)', 'Giá (Tỷ)']], 
            use_container_width=True
        )

    # --- TAB 3: CẬP NHẬT DỮ LIỆU (MỚI) ---
    elif menu == "Cập Nhật Dữ Liệu":
        st.title("📝 Nhập Tin Đăng Mới")
        st.caption("Dữ liệu nhập tại đây sẽ được lưu vào hệ thống.")
        
        with st.form("input_form"):
            col1, col2 = st.columns(2)
            with col1:
                input_loai = st.selectbox("Loại nhà", ["Chung cư", "Nhà phố", "Biệt thự"])
                input_quan = st.selectbox("Quận", VALID_DISTRICTS)
                input_phuong = st.text_input("Phường")
            with col2:
                input_duan = st.text_input("Tên dự án (Ví dụ: Nhà dân, Vinhome...)", "Nhà dân")
                input_dientich = st.number_input("Diện tích (m2)", min_value=10.0, max_value=10000.0, step=1.0, value=50.0)
                input_gia = st.number_input("Giá bán (Tỷ)", min_value=0.1, max_value=1000.0, step=0.1, value=3.0)
            submitted = st.form_submit_button("Lưu Dữ Liệu")
            if submitted:
                new_record = {
                    'Loại nhà': input_loai,
                    'Quận': input_quan,
                    'Phường': input_phuong,
                    'Tên dự án': input_duan,
                    'Diện tích (m2)': input_dientich,
                    'Giá (Tỷ)': input_gia
                }
                save_new_data(new_record)
                st.cache_data.clear()
                st.success(f"Đã thêm thành công: {input_loai} tại {input_quan} giá {input_gia} tỷ!")
                st.rerun()