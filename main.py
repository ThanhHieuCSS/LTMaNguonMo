import os
from typing import List, Optional

from fastapi import Depends, FastAPI, Header, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.orm import Session

from database import Student, get_db, init_db

API_KEY = os.getenv("API_KEY", "secret-api-key-123")

app = FastAPI(
    title="Student Management REST API",
    description="REST API quản lý sinh viên (Chủ đề 14 - FastAPI + SQLite)",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup() -> None:
    init_db()


def verify_api_key(x_api_key: Optional[str] = Header(default=None)) -> str:
    """Kiểm tra X-API-Key cho các thao tác ghi dữ liệu."""
    if x_api_key is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Thiếu header X-API-Key",
        )
    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="API Key không hợp lệ",
        )
    return x_api_key


class StudentBase(BaseModel):
    name: str = Field(..., min_length=1, examples=["Nguyễn Văn A"])
    email: str = Field(..., pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$", examples=["vana@example.com"])
    class_name: str = Field(..., min_length=1, examples=["CNTT-K18"])
    gpa: float = Field(..., ge=0.0, le=10.0, examples=[8.5])


class StudentCreate(StudentBase):
    pass


class StudentUpdate(StudentBase):
    pass


class StudentPatch(BaseModel):
    name: Optional[str] = Field(default=None, min_length=1)
    email: Optional[str] = Field(default=None, pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    class_name: Optional[str] = Field(default=None, min_length=1)
    gpa: Optional[float] = Field(default=None, ge=0.0, le=10.0)


class StudentResponse(StudentBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


def _get_student_or_404(db: Session, student_id: int) -> Student:
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Không tìm thấy sinh viên có id={student_id}",
        )
    return student


def _ensure_unique_email(db: Session, email: str, exclude_id: Optional[int] = None) -> None:
    query = db.query(Student).filter(Student.email == email)
    if exclude_id is not None:
        query = query.filter(Student.id != exclude_id)
    if query.first():
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Email '{email}' đã tồn tại",
        )


@app.get("/students", response_model=List[StudentResponse], summary="Lấy danh sách sinh viên")
def list_students(db: Session = Depends(get_db)):
    return db.query(Student).all()


@app.get("/students/{student_id}", response_model=StudentResponse, summary="Lấy thông tin một sinh viên")
def get_student(student_id: int, db: Session = Depends(get_db)):
    return _get_student_or_404(db, student_id)


@app.post(
    "/students",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(verify_api_key)],
    summary="Thêm sinh viên mới",
)
def create_student(payload: StudentCreate, db: Session = Depends(get_db)):
    _ensure_unique_email(db, payload.email)
    student = Student(**payload.model_dump())
    db.add(student)
    db.commit()
    db.refresh(student)
    return student


@app.put(
    "/students/{student_id}",
    response_model=StudentResponse,
    dependencies=[Depends(verify_api_key)],
    summary="Cập nhật toàn bộ thông tin sinh viên",
)
def update_student(student_id: int, payload: StudentUpdate, db: Session = Depends(get_db)):
    student = _get_student_or_404(db, student_id)
    _ensure_unique_email(db, payload.email, exclude_id=student_id)
    for key, value in payload.model_dump().items():
        setattr(student, key, value)
    db.commit()
    db.refresh(student)
    return student


@app.patch(
    "/students/{student_id}",
    response_model=StudentResponse,
    dependencies=[Depends(verify_api_key)],
    summary="Cập nhật một phần thông tin sinh viên",
)
def patch_student(student_id: int, payload: StudentPatch, db: Session = Depends(get_db)):
    student = _get_student_or_404(db, student_id)
    updates = payload.model_dump(exclude_unset=True)
    if "email" in updates:
        _ensure_unique_email(db, updates["email"], exclude_id=student_id)
    for key, value in updates.items():
        setattr(student, key, value)
    db.commit()
    db.refresh(student)
    return student


@app.delete(
    "/students/{student_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(verify_api_key)],
    summary="Xóa sinh viên",
)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = _get_student_or_404(db, student_id)
    db.delete(student)
    db.commit()
