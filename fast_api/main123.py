from fastapi import FastAPI
from data import userData

from pydantic import BaseModel, Field, EmailStr

app = FastAPI()

dataa = userData["users"]

@app.get("/")
def home():
    return{
        "message": "This is my first API"
    }

@app.get("/users")
def getusers():
    return{
        "message": "user data fetched",
        "Users": ["user1", "user2", "user3"]
    }    


@app.get("/usersByID/{user_id}/{user_name}")
def getusers(user_id: int, user_name: str):
    return {
        "message": "user data fetched",
        "user": user_id,
        "name": user_name
    }


@app.get("/user/{user_id}")
def getusers(user_id: int):

    users = [
        {"user_id": 1, "user_name": "Taha"},
        {"user_id": 2, "user_name": "Ali"},
        {"user_id": 3, "user_name": "Ahmed"}
    ]

    for user in users:
        if user["user_id"] == user_id:
            return {
                "message": "user data fetched",
                "user": user
            }

    return {"message": "user not found"}



@app.get("/allusers")
def getallusers():
    return {
        "message": "All users data fetched successfully",
        "users": userData["users"]
    }

@app.get("/getUserByID/{user_id}")
def getallusers(user_id: int):
    return {
        "message": "All users data fetched successfully",
        "users": user_id
    }



@app.get("/users_ta/{user_id}")
def get_user_by_id(user_id: int = None):

    for user in userData["users"]:
        if user["user_id"] == user_id:
            return {
                "message": "User data fetched successfully",
                "user": user
            }

    return {
        "message": f"User not found {user_id}",
        "user": {}
    }



# POST APIS


@app.post("/addUser")
def adduser(name: str, email: str, phone: str, age: int, city: str):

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


@app.post("/addUser1")
def adduser(userData: dict):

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




# this is rule set we work always inside
class UserModel(BaseModel):
    user_id: int
    name: str
    email: str
    age: int
    phone: str
    city: str


@app.post("/createUser-fromRuleset")
def createRuledUser(user: UserModel):

    dataa.append(user.model_dump())

    return {
        "message": "User created successfully",
        "users": dataa
    }


# delete

@app.delete("/removeUser/{user_id}")
def deleteUser(user_id: int):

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


# update
@app.put("/UpdateUserInfo/{user_id}")
def UpdateUserInfo(user_id: int, user: UserModel):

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