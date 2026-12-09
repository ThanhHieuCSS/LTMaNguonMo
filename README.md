# Student Management REST API (Chủ đề 14)

REST API quản lý sinh viên xây dựng bằng **FastAPI** và **SQLite**, phục vụ phần Demo Chủ đề 14.

## 1. Cài đặt môi trường

```bash
pip install fastapi uvicorn sqlalchemy
```

## 2. Tạo dữ liệu mẫu (Seed)

```bash
python seed.py
```

Lệnh trên sẽ tạo file `students.db` và thêm 5 sinh viên mẫu (chạy lại nhiều lần không bị trùng email).

## 3. Chạy server

```bash
uvicorn main:app --reload
```

- API chạy tại: `http://127.0.0.1:8000`
- Tài liệu Swagger UI: `http://127.0.0.1:8000/docs`
- OpenAPI JSON: `http://127.0.0.1:8000/openapi.json`

## 4. Xác thực API Key

Các endpoint ghi dữ liệu (`POST`, `PUT`, `PATCH`, `DELETE`) yêu cầu header:

```text
X-API-Key: secret-api-key-123
```

- Thiếu header `X-API-Key` → trả về `401 Unauthorized`
- Sai `X-API-Key` → trả về `403 Forbidden`

*(Có thể đổi key bằng biến môi trường `API_KEY` trước khi chạy `uvicorn`.)*

## 5. Danh sách Endpoint

| Method | Endpoint | Mô tả | Yêu cầu API Key |
|---|---|---|---|
| `GET` | `/students` | Lấy danh sách toàn bộ sinh viên | Không |
| `GET` | `/students/{id}` | Lấy thông tin 1 sinh viên theo `id` | Không |
| `POST` | `/students` | Thêm sinh viên mới (`201 Created`) | Có |
| `PUT` | `/students/{id}` | Cập nhật toàn bộ thông tin sinh viên | Có |
| `PATCH` | `/students/{id}` | Cập nhật một phần thông tin sinh viên | Có |
| `DELETE` | `/students/{id}` | Xóa sinh viên (`204 No Content`) | Có |

### Quy tắc dữ liệu (`students`)
- `name`: chuỗi, không rỗng
- `email`: đúng định dạng email, duy nhất (trùng email trả về `409 Conflict`)
- `class_name`: chuỗi, không rỗng
- `gpa`: số thực trong khoảng `0.0` – `10.0` (sai định dạng/khoảng trả về `422 Unprocessable Entity`)

#### API Key
- Giá trị đang dùng: secret-api-key-123 (được khai báo ở main.py và gửi kèm trong header X-API-Key ở fontend/app.js).
- Cách hoạt động:
- GET /students (xem danh sách): không cần API Key.
- POST, PUT, PATCH, DELETE (thêm, sửa, xóa): bắt buộc phải gửi kèm X-API-Key: secret-api-key-123.
Nếu thiếu key → server trả về lỗi 401 Unauthorized.
Nếu gửi sai key → server trả về lỗi 403 Forbidden.