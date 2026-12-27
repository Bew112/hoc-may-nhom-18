WEB CẢNH BÁO BỎ HỌC (Flask + HTML/CSS/JS)

CẤU TRÚC
  app.py            máy chủ Flask (các đường dẫn /api/...)
  mohinh.py         huấn luyện và dự đoán
  hangso.py         tên cột, nhãn tiếng Việt, nhóm thuộc tính
  templates/index.html   giao diện
  static/style.css, static/script.js
  requirements.txt, Procfile, render.yaml   dùng khi đưa lên cloud
  data.csv          (BẠN CHÉP VÀO) bộ dữ liệu UCI 697

CHẠY TRÊN MÁY
  1. pip install -r requirements.txt
  2. Chép data.csv vào cùng thư mục với app.py
  3. python app.py   rồi mở http://localhost:5000
  (Lần đầu server mất vài giây để huấn luyện mô hình.)

ĐƯA LÊN CLOUD (Render, miễn phí)
  1. Tạo tài khoản GitHub, tạo repository mới, tải toàn bộ thư mục này lên (nhớ có cả data.csv).
  2. Vào render.com, đăng nhập bằng GitHub, chọn New > Web Service, chọn repository vừa tạo.
  3. Điền: Runtime = Python 3; Build Command = pip install -r requirements.txt;
     Start Command = gunicorn app:app --workers 1 --threads 4 --timeout 120
     (hoặc chọn New > Blueprint để Render đọc file render.yaml).
  4. Bấm Create. Sau vài phút có địa chỉ dạng https://ten-ban-chon.onrender.com
  Lưu ý: gói miễn phí sẽ "ngủ" khi không có người truy cập, lần mở đầu có thể chờ khoảng 1 phút.
  Có thể dùng thay thế: Railway, PythonAnywhere (đều chạy được Flask).
