# 🏙️ Phân Tích Dữ Liệu Giá Nhà Tại Hà Nội

## 📖 Giới thiệu dự án
Dự án này tập trung vào việc thu thập, tiền xử lý, phân tích và trực quan hóa dữ liệu giá nhà (Nhà phố, Chung cư, Biệt thự/Liền kề) tại 12 quận nội thành Hà Nội. Đồng thời, dự án cung cấp một ứng dụng Web tương tác (xây dựng bằng Streamlit) giúp người dùng tra cứu, đánh giá thị trường và cập nhật thông tin bất động sản một cách dễ dàng.

## 🚀 Các tính năng chính của Ứng dụng (Streamlit App)
1. **📊 Dashboard Tổng Quan:**
   - Bản đồ phân bố giá nhà tương tác (Mapbox).
   - Thống kê tỷ lệ các loại hình nhà ở (Biểu đồ tròn).
   - So sánh giá trung bình và số lượng nhà theo từng Quận (Biểu đồ cột/cột chồng).
   - Xem dải giá và phát hiện các giá trị ngoại lai (Boxplot).
2. **🔎 Tra Cứu Thông Tin:**
   - Lọc bất động sản đa tiêu chí: Quận, Loại nhà, Khoảng giá.
   - Tìm kiếm thông minh theo tên dự án (VD: Vinhomes, Ciputra...).
3. **📝 Cập Nhật Dữ Liệu:**
   - Form nhập tin đăng mới trực tiếp trên web.
   - Tự động lưu vào `user_input.csv` và cập nhật tức thời lên bản đồ.

## 📁 Cấu trúc thư mục
- `quan_ly_gia_nha.py`: File giao diện chính (Frontend) chạy bằng Streamlit.
- `data_loader.py`: File xử lý dữ liệu (Backend), làm sạch giá, diện tích và gán tọa độ (Lat/Lon).
- `housing_prices.xlsx`: Bộ dữ liệu gốc (Gồm 3 sheet: Nhà phố, Chung cư, Biệt thự liền kề).
- `Bao_cao_BTL.docx`: Báo cáo chi tiết quá trình thực hiện bài tập lớn.
- `Slide_Phan_tich.pptx`: Slide thuyết trình bảo vệ đề tài.

## 🛠️ Công nghệ & Thư viện sử dụng
- **Ngôn ngữ:** Python (3.8 - 3.12)
- **Xử lý dữ liệu:** `pandas`, `numpy`, `re` (Regular Expression)
- **Trực quan hóa:** `plotly.express` (Python), `Tableau` (cho báo cáo chuyên sâu)
- **Xây dựng Web App:** `streamlit`
- **Đọc file Excel:** `openpyxl`
