
from pydantic import BaseModel, EmailStr, Field


class StudentModel(BaseModel):

    student_id: int

    full_name: str = Field(min_length=3, max_length=100)

    email: EmailStr

    department: str = Field(min_length=2, max_length=100)

    semester: int = Field(ge=1, le=8)
    


class StudentUpdateModel(BaseModel):

    full_name: str = Field(min_length=3, max_length=100)

    email: EmailStr

    department: str = Field(min_length=2, max_length=100)

    semester: int = Field(ge=1, le=8)


class StudentPartialUpdateModel(BaseModel):

    full_name: str | None = Field(default=None, min_length=3, max_length=100)

    email: EmailStr | None = None

    department: str | None = Field(default=None, min_length=2, max_length=100)

    semester: int | None = Field(default=None, ge=1, le=8)
