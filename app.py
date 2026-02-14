from fastapi import FastAPI

app = FastAPI()

@app.get('/')
async def get_msg():
    return {"message": "Добро пожаловать в мое приложение FastApi!"}