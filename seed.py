from database import SessionLocal, Student, init_db

SAMPLE_STUDENTS = [
    {"name": "Nguyễn Văn An", "email": "an.nv@example.com", "class_name": "CNTT-K18", "gpa": 8.5},
    {"name": "Trần Thị Bình", "email": "binh.tt@example.com", "class_name": "CNTT-K18", "gpa": 9.1},
    {"name": "Lê Hoàng Cường", "email": "cuong.lh@example.com", "class_name": "KTPM-K18", "gpa": 7.4},
    {"name": "Phạm Minh Dung", "email": "dung.pm@example.com", "class_name": "HTTT-K19", "gpa": 8.0},
    {"name": "Võ Thị Hoa", "email": "hoa.vt@example.com", "class_name": "CNTT-K19", "gpa": 6.8},
]


def seed() -> None:
    init_db()
    db = SessionLocal()
    try:
        added = 0
        for item in SAMPLE_STUDENTS:
            exists = db.query(Student).filter(Student.email == item["email"]).first()
            if not exists:
                db.add(Student(**item))
                added += 1
        db.commit()
        print(f"Đã thêm {added} sinh viên mẫu vào students.db.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
