from pydantic import BaseModel, Field, field_validator, ValidationError
from fastapi import FastAPI
from typing import List

app = FastAPI()
feedbacks_list = []

class Feedback(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    message: str = Field(min_length=10, max_length=500)

    @field_validator('message')
    def validate_forbidden_words(cls, v):
        forbidden = {'кринж', 'рофл', 'вайб'}
        text_lower = v.lower()
        
        for word in forbidden:
            if word in text_lower:
                raise ValueError("Использование недопустимых слов")
        return v

@app.post('/feedback')
async def submit_feedback(feedback: Feedback):
    feedbacks_list.append(feedback)
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}


@app.get('/feedbacks')
async def get_all_feedbacks():
    return feedbacks_list