import utils.session
from fastapi import FastAPI
from db import models
from db.database import engine, SessionLocal
from routers import user, course, schedules
from auth import authentication
from db.db_course import seed_courses
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    title="COP Tutorial API",
    version="0.0.1"
)

app = FastAPI(
    title="COP Tutorial API",
    version="0.0.1"
)

origins = [
    "http://localhost:3000",
    "http://192.168.56.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(user.router)
app.include_router(authentication.router)
app.include_router(course.router)
app.include_router(schedules.router)


@app.get('/')
def root():
    return {'message': 'Welcome Aboard'}

models.Base.metadata.create_all(engine)

def startup_event():
    db = SessionLocal()
    seed_courses(db)
    db.close()

app.add_event_handler("startup", startup_event)
