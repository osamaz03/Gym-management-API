from fastapi import FastAPI
from app.routers import classes , members , enrollments , trainers
from app.database.gym_database import BASE , engine

app = FastAPI()

BASE.metadata.create_all(bind = engine)

app.include_router(classes.router)
app.include_router(members.router)
app.include_router(enrollments.router)
app.include_router(trainers.router)