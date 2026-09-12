# 🏙️ Phân Tích Dữ Liệu Giá Nhà Tại Hà Nội
   
## 📖 Giới thiệu dự án
Dự án này tập trung vào việc phân tích và trực quan hóa dữ liệu giá nhà (Nhà phố, Chung cư, Biệt thự/Liền kề) tại 12 quận nội thành Hà Nội. 

Điểm nổi bật của dự án là bộ dữ liệu được nhóm tự khảo sát, tính toán và tổng hợp hoàn toàn trên **Excel** một cách có hệ thống, kết hợp giữa nền tảng pháp lý (**Phụ lục Nghị quyết 40/2025/QĐ-UBND - Bảng giá đất Hà Nội 2025**) và khảo sát thị trường thực tế. Kết hợp với thư viện Streamlit (Python), dự án cung cấp một ứng dụng Web App tương tác giúp người dùng tra cứu, đánh giá thị trường và trực tiếp cập nhật thông tin bất động sản một cách trực quan, dễ dàng.

## 🧮 Phương pháp thu thập và tính toán dữ liệu
Toàn bộ quá trình tính toán, tổng hợp và xử lý dữ liệu thô được thực hiện chuyên sâu trên Excel, chia làm 2 phương pháp tiếp cận chính tùy theo loại hình bất động sản:

**1. Đối với Nhà phố (Nhà dân/Nhà ống):**
Giá trị bất động sản được mô phỏng theo công thức: 
> `Giá nhà = Giá đất nền × Diện tích × Giá hoàn thiện trung bình × Hệ số khấu hao`
- **Giá đất nền:** Được nhóm tính toán và ước lượng dựa trên *Phụ lục Nghị quyết 40/2025/QĐ-UBND (Bảng giá đất nền Hà Nội 2025)*.
- **Diện tích:** Lựa chọn khoảng diện tích nhà phố phổ biến nhất là **35m² - 60m²** (được nhóm thống nhất sau khi thảo luận kỹ lưỡng). Nhóm tiến hành tính toán cả mức giá sàn (áp dụng Min - 35m²) và mức giá trần (áp dụng Max - 60m²).
- **Giá hoàn thiện trung bình/m²:** Được xác định bằng cách tham khảo chi phí thi công cao nhất (max) và thấp nhất (min) trên thị trường, sau đó tính trung bình.
- **Hệ số khấu hao:** Áp dụng theo nhóm tuổi thọ công trình (<1 năm, 1-5 năm, 5-10 năm, >10 năm).

**2. Đối với Chung cư và Biệt thự/Liền kề:**
- Dữ liệu giá được nhóm trực tiếp đi khảo sát và tham khảo từ các dự án thực tế trên địa bàn 12 quận. 
- Riêng với phân khúc Chung cư, mức giá được thu thập và phân loại chi tiết theo từng loại hình căn hộ: *Studio, 1 phòng ngủ, 2 phòng ngủ, 3 phòng ngủ, và Penthouse/Duplex*.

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
