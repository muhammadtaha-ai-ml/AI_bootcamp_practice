
from fastapi import APIRouter, HTTPException, status

from app.schemas.student_schema import StudentModel
from app.data.student_data import students
from app.schemas.student_schema import (
    StudentModel,
    StudentUpdateModel,
    StudentPartialUpdateModel
)

router = APIRouter()


# CREATE STUDENT API

@router.post("/students", status_code=status.HTTP_201_CREATED)
def create_student(student: StudentModel):

    # Check duplicate student ID
    for existing_student in students:

        if existing_student["student_id"] == student.student_id:

            raise HTTPException(
                status_code=409,
                detail="Student ID already exists"
            )

        # Check duplicate email
        if existing_student["email"].lower() == str(student.email).lower():

            raise HTTPException(
                status_code=409,
                detail="Email address already exists"
            )

    # Convert Pydantic model into dictionary
    student_data = student.model_dump()

    # Store student
    students.append(student_data)

    return {
        "message": "Student registered successfully",
        "student": student_data
    }

@router.get("/students")
def get_all_students():

    return {
        "message": "All students fetched successfully",
        "total_students": len(students),
        "students": students
    }

@router.get("/students/{student_id}")
def get_student_by_id(student_id: int):

    for student in students:

        if student["student_id"] == student_id:

            return {
                "message": "Student found successfully",
                "student": student
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )    


@router.put("/students/{student_id}")
def update_student(student_id: int, student: StudentUpdateModel):

    for index, existing_student in enumerate(students):

        if existing_student["student_id"] == student_id:

            # Check duplicate email
            for other_student in students:

                if (
                    other_student["student_id"] != student_id
                    and other_student["email"].lower() == str(student.email).lower()
                ):
                    raise HTTPException(
                        status_code=409,
                        detail="Email already exists"
                    )

            updated_student = {
                "student_id": student_id,
                **student.model_dump()
            }

            students[index] = updated_student

            return {
                "message": "Student updated successfully",
                "student": updated_student
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


@router.patch("/students/{student_id}")
def partial_update_student(
    student_id: int,
    student: StudentPartialUpdateModel
):

    for index, existing_student in enumerate(students):

        if existing_student["student_id"] == student_id:

            update_data = student.model_dump(exclude_unset=True)

            if not update_data:
                raise HTTPException(
                    status_code=400,
                    detail="Provide at least one field to update"
                )

            if "email" in update_data:

                for other_student in students:

                    if (
                        other_student["student_id"] != student_id
                        and other_student["email"].lower()
                        == str(update_data["email"]).lower()
                    ):
                        raise HTTPException(
                            status_code=409,
                            detail="Email already exists"
                        )

                update_data["email"] = str(update_data["email"])

            students[index].update(update_data)

            return {
                "message": "Student information updated successfully",
                "student": students[index]
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


@router.delete("/students/{student_id}")
def delete_student(student_id: int):

    for index, student in enumerate(students):

        if student["student_id"] == student_id:

            deleted_student = students.pop(index)

            return {
                "message": "Student deleted successfully",
                "student": deleted_student
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


@router.get("/students/search")
def search_students(department: str):

    result = []

    for student in students:

        if student["department"].lower() == department.lower():
            result.append(student)

    return result



# COUNT STUDENTS API
@router.get("/students/count")
def count_students():

    return {
        "message": "Total students counted successfully",
        "total_students": len(students)
    }



# FILTER BY SEMESTER API
@router.get("/students/semester/{semester}")
def get_students_by_semester(semester: int):

    if semester < 1 or semester > 8:
        raise HTTPException(
            status_code=400,
            detail="Semester must be between 1 and 8"
        )

    result = []

    for student in students:

        if student["semester"] == semester:
            result.append(student)

    return {
        "message": "Students fetched successfully",
        "semester": semester,
        "total_students": len(result),
        "students": result
    }