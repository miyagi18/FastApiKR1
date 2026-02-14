from models import User
from fastapi import FastAPI

app = FastAPI()

user = User(
    name="Гаужаев Тимур",
    age=19
)

@app.get('/users')
async def get_info():
    return user

@app.post('/user')
async def get_adult(us: User):  
    return {
        "name": us.name,
        "age": us.age,
        "is_adult": us.age >= 18
    }
