from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.controllers.auth_controller import auth_controller
from app.schemas.auth_schema import RegisterRequest, LoginRequest

router = APIRouter(prefix='/api/auth', tags=['Auth'])


@router.post('/register')
def register(body: RegisterRequest, db: Session = Depends(get_db)):
    data = auth_controller.register(db, body)
    return {'success': True, 'data': data}


@router.post('/login')
def login(body: LoginRequest, db: Session = Depends(get_db)):
    data = auth_controller.login(db, body)
    return {'success': True, 'data': data}
