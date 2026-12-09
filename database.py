from sqlalchemy import Column, Float, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./students.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class Student(Base):
    """Bảng lưu thông tin sinh viên trong SQLite."""

    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    class_name = Column(String, nullable=False)
    gpa = Column(Float, nullable=False)


def init_db() -> None:
    """Tạo các bảng trong cơ sở dữ liệu nếu chưa tồn tại."""
    Base.metadata.create_all(bind=engine)


def get_db():
    """Dependency cung cấp session CSDL cho mỗi request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
