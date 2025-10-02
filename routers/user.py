from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func
from sqlalchemy.orm.session import Session
from db.database import get_db
from db.schemas import StudentCreate, StudentResponse
from db import db_user
from auth.oauth2 import get_current_user
from db.models import User



router = APIRouter(
    prefix='/user',
    tags=['user']
)

@router.post('/signup', response_model=StudentResponse)
def create_account(request: StudentCreate, db: Session = Depends(get_db)):
    return db_user.create_user(db, request)

@router.get('/', response_model=list[StudentResponse])
def get_all_users(db: Session = Depends(get_db), loggedIn = Depends(get_current_user)):
    return db.query(User).all()

from sqlalchemy import func

@router.get("/user-by-regNo/{regNo}", response_model=StudentResponse)
def get_user_by_regNo(regNo: str, db: Session = Depends(get_db)):
    user = db.query(User).filter(func.lower(User.regNo) == regNo.lower()).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

