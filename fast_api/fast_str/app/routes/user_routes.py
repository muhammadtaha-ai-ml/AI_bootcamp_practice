from fastapi import APIRouter

from app.data.user_data import userData
from app.schemas.user_schema import UserModel


router = APIRouter()

dataa = userData["users"]


# GET APIs

@router.get("/users")
def getusers():
    return {
        "message": "user data fetched",
        "Users": ["user1", "user2", "user3"]
    }


@router.get("/usersByID/{user_id}/{user_name}")
def getusers_by_id(user_id: int, user_name: str):
    return {
        "message": "user data fetched",
        "user": user_id,
        "name": user_name
    }


@router.get("/user/{user_id}")
def get_user(user_id: int):

    for user in dataa:
        if user["user_id"] == user_id:
            return {
                "message": "user data fetched",
                "user": user
            }

    return {"message": "user not found"}


@router.get("/allusers")
def get_all_users():
    return {
        "message": "All users data fetched successfully",
        "users": dataa
    }


@router.get("/getUserByID/{user_id}")
def get_user_by_id(user_id: int):

    for user in dataa:
        if user["user_id"] == user_id:
            return {
                "message": "User found successfully",
                "user": user
            }

    return {
        "message": f"User not found with id {user_id}"
    }


@router.get("/users_ta/{user_id}")
def get_user_ta(user_id: int):

    for user in dataa:
        if user["user_id"] == user_id:
            return {
                "message": "User data fetched successfully",
                "user": user
            }

    return {
        "message": f"User not found {user_id}",
        "user": {}
    }


# POST APIs

@router.post("/addUser")
def add_user(
    name: str,
    email: str,
    phone: str,
    age: int,
    city: str
):

    user_id = max(
        (user["user_id"] for user in dataa),
        default=0
    ) + 1

    user = {
        "user_id": user_id,
        "name": name,
        "email": email,
        "age": age,
        "phone": phone,
        "city": city
    }

    dataa.append(user)

    return {
        "message": "User added successfully",
        "users": dataa
    }


@router.post("/addUser1")
def add_user1(userData: dict):

    user = {
        "user_id": userData["user_id"],
        "name": userData["name"],
        "email": userData["email"],
        "age": userData["age"],
        "phone": userData["phone"],
        "city": userData["city"]
    }

    dataa.append(user)

    return {
        "message": "User added successfully",
        "users": dataa
    }


@router.post("/createUser-fromRuleset")
def create_ruled_user(user: UserModel):

    dataa.append(user.model_dump())

    return {
        "message": "User created successfully",
        "users": dataa
    }


# DELETE API

@router.delete("/removeUser/{user_id}")
def delete_user(user_id: int):

    for index, user in enumerate(dataa):

        if user["user_id"] == user_id:

            dataa.pop(index)

            return {
                "message": f"User removed with id {user_id}",
                "users": dataa
            }

    return {
        "message": f"User not found with id {user_id}"
    }


# PUT API

@router.put("/UpdateUserInfo/{user_id}")
def update_user_info(user_id: int, user: UserModel):

    for index, existing_user in enumerate(dataa):

        if existing_user["user_id"] == user_id:

            dataa[index] = user.model_dump()

            return {
                "message": f"User updated successfully with id {user_id}",
                "user": dataa[index]
            }

    return {
        "message": f"User not found with id {user_id}"
    }