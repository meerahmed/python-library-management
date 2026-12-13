from fastapi import FastAPI
from database import Base,engine
from router.books_controller import router
from model import books
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)


app = FastAPI(title="Library Management System")
app.include_router(router)  

# origins = [
#     "http://localhost:4200",  # Angular
#     "http://localhost:3000",  # React
#     "http://127.0.0.1:4200",
#     "http://127.0.0.1:3000",
#     "http://127.0.0.1:5500",
#     "http://localhost:5500"
# ]

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=origins,
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )


@router.get("/")
def home():
    return {"message": "Library Management API is running"}