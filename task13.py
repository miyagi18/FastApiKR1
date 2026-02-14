from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Number(BaseModel):
    num1: int
    num2: int

@app.post('/calculate')
async def sum_func(n: Number):
   return {"result" : n.num1 + n.num2}