from app.schemas.student_schema import StudentModel

student = StudentModel(
    student_id=101,
    full_name="Taha Sana",
    email="taha@gmail.com",
    department="Information Technology",
    semester=7
)

print(student.model_dump())