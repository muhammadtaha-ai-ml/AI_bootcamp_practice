from pydantic import BaseModel


class UserModel(BaseModel):
    user_id: int
    name: str
    email: str
    age: int
    phone: str
    city: str