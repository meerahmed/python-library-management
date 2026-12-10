from fastapi import FastAPI
from database import Base,engine
from router.books_controller import router
from model import books

Base.metadata.create_all(bind=engine)


app = FastAPI(title="Library Management System")
app.include_router(router)  

@router.get("/")
def home():
    return {"message": "Library Management API is running"}