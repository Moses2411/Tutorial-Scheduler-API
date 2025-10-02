from db.models import User
from db.schemas import StudentCreate
from sqlalchemy.orm.session import Session
from db.hashing import Hash
from fastapi import HTTPException, status

def create_user(db: Session, request: StudentCreate):
    new_user = User(
        regNo=request.regNo,
        email=request.email,
        password=Hash.bcrypt(request.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def get_user_by_regNo(db: Session, regNo: str):
    user = db.query(User).filter(User.regNo == regNo).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f'User with registeration number {regNo} not found'
        )
    return user

def get_user_by_id(db: Session, user_id: int):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'User with id {user_id} not found')
    return user
