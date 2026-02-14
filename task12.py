from fastapi import FastAPI
from fastapi.responses import FileResponse

app = FastAPI()

@app.get('/')
async def get_html():
    file_path = "index.html"
    return FileResponse(file_path)