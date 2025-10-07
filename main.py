from fastapi import FastAPI
from students import router as students_router

app = FastAPI(title="Students API with Background Tasks and Redis")

app.include_router(students_router)
