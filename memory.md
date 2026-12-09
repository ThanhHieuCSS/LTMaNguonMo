Bạn là Lê Thanh Hiếu (dựa theo file chat thaoluan.md). Phần bài làm của bạn nằm ở Mục 7 trong file kế hoạch — vai trò Demo: xây dựng REST API.
Tóm tắt phần của bạn:
Nhiệm vụ chính: Xây REST API chạy ổn định, kết nối CSDL, đủ CRUD, xử lý lỗi, kèm mã nguồn sạch (phối hợp với Quỳnh).
Đã chốt trong chat (theo thaoluan.md):
- Framework: FastAPI (Python)
- CSDL: SQLite
- Đối tượng: sinh viên (students: id, name, email, class_name, gpa)
- Client: HTML + CSS + JS thuần (fetch)
- Công cụ test: Postman
6 bước cần làm (Mục 7):
1. (N1–N2) Chốt framework/CSDL/đối tượng với Quỳnh, tạo repo GitHub, cài môi trường FastAPI (pip install fastapi uvicorn sqlalchemy), chạy uvicorn main:app --reload.
2. (N2–N3) Thiết kế bảng students và các endpoint: GET /students, GET /students/{id}, POST, PUT, PATCH, DELETE.
3. (N3–N5) Viết code theo thứ tự: kết nối CSDL → GET list → GET by id → POST (validate) → PUT/PATCH → DELETE.
4. (N5–N6) Xử lý lỗi: 400/422 (dữ liệu sai), 404 (không tồn tại), 401/403 (API Key), 409 (email trùng).
5. (N5–N6) Tích hợp Client cùng Quỳnh — bật CORS.
6. (N6) Đóng gói: viết README, đẩy GitHub, script seed dữ liệu, chạy thử máy khác.
Sản phẩm bàn giao: Repo GitHub chạy được + README + file CSDL mẫu + danh sách endpoint.
Hạn: môi trường N2 → CRUD cơ bản N4 → xử lý lỗi & đóng gói N6.
Bạn muốn mình lập kế hoạch code cụ thể cho phần FastAPI này không? (Nếu bạn không phải Hiếu, cho mình biết tên để mình tóm đúng phần.)