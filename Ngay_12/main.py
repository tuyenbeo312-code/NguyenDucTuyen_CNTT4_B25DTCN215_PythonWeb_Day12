from fastapi import FastAPI
from database import engine, Base
from routers import book_router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(book_router.router, tags=["Books"])
