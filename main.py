from fastapi import FastAPI
from core.message_handler import handler

app = FastAPI()


@app.get("/")
def health():
    return {"message": "up and running"}
