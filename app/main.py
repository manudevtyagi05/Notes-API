from fastapi import FastAPI
from app.routes.notes import router as notes_router
from app.routes.auth import router as user_router


app = FastAPI(title="Notes API", version="1.0.0")

app.include_router(notes_router)
app.include_router(user_router)


@app.get("/")
def home():
    return {"message": "API is running"}
