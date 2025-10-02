from fastapi import APIRouter, Depends, HTTPException, status
from db.database import get_db
from db.hashing import Hash
from sqlalchemy.orm.session import Session
from db.models import User
from auth.oauth2 import create_access_token, ACCESS_TOKEN_EXPIRE_MINUTES
from datetime import timedelta
from db.schemas import LoginSchema

router = APIRouter(
    prefix="/auth",
    tags=['authentication']
)

@router.post('/login')
def login(request: LoginSchema, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.regNo == request.regNo).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Invalid credentials'
        )
    if  not Hash.verify(user.password, request.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Incorrect Password')

    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(data={'sub': str(user.id)},
        expires_delta=access_token_expires
    )

    return {
        'access_token': access_token,
        'token_type': 'bearer',
        'user_id': user.id,
        'regNo': user.regNo
    }
