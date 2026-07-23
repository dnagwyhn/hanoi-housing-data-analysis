# 🏙️ Phân Tích Và Quản Lý Dữ Liệu Giá Nhà Tại Hà Nội

Đây là kho lưu trữ mã nguồn và tài liệu cho Bài tập lớn môn học. Dự án xây dựng một ứng dụng Dashboard tương tác bằng Python và Streamlit để trực quan hóa, tra cứu và cập nhật dữ liệu giá bất động sản (Nhà phố, Chung cư, Biệt thự) tại 12 quận nội thành Hà Nội.

## 🚀 Các tính năng chính

1. **Dashboard Tổng Quan**: 
   - Bản đồ phân bố giá nhà trực quan (Mapbox).
   - Biểu đồ thống kê tỷ lệ loại hình bất động sản.
   - Thống kê giá trung bình và số lượng nhà theo từng quận.
2. **Tra Cứu Chi Tiết**: 
   - Lọc dữ liệu linh hoạt theo Quận, Loại nhà, và Khoảng giá.
   - Tìm kiếm thông minh theo tên dự án.
3. **Cập Nhật Dữ Liệu**:
   - Form nhập liệu trực tiếp trên web.
   - Tự động lưu trữ tin đăng mới vào file `user_input.csv` và tích hợp ngay lập tức vào bản đồ.

## 📁 Cấu trúc thư mục

- `QUAN_L~1.PY` (File chạy chính - App): Chứa mã nguồn giao diện Streamlit, thiết lập các biểu đồ Plotly và quản lý các tab chức năng.
- `DATA_L~1.PY` (data_loader.py): Script xử lý dữ liệu (Pandas). Làm sạch dữ liệu giá, bóc tách diện tích, và ánh xạ tọa độ (vĩ độ, kinh độ) cho 12 quận.
- `HOUSIN~1.XLS` (housing_prices.xlsx): Bộ dữ liệu thô thu thập được (gồm các sheet: Nhà phố, Chung cư, Biệt thự).
- `BAOCAO~1.DOC`: Báo cáo chi tiết của dự án (Word).
- `PHNTCH~1.PPT`: Slide thuyết trình bảo vệ bài tập lớn (PowerPoint).

## 🛠️ Công nghệ sử dụng

- **Ngôn ngữ**: Python
- **Thư viện chính**: 
  - `streamlit`: Xây dựng giao diện Web App.
  - `pandas`, `numpy`: Xử lý, làm sạch và phân tích dữ liệu.
  - `plotly`: Vẽ biểu đồ tương tác và bản đồ.
  - `re`: Xử lý chuỗi (Regular Expression).
  - `openpyxl`: Đọc/ghi file Excel.
