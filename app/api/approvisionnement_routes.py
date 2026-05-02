from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.controllers.approvisionnement_controller import approvisionnement_controller
from app.schemas.approvisionnement_schema import ApprovisionnementCreate, ApprovisionnementUpdate
from app.middlewares.auth_middleware import auth_required

router = APIRouter(prefix='/api/approvisionnements', tags=['Approvisionnements'], dependencies=[Depends(auth_required)])


@router.post('')
def create(body: ApprovisionnementCreate, db: Session = Depends(get_db)):
    return {'success': True, 'data': approvisionnement_controller.create(db, body)}


@router.get('')
def find_all(db: Session = Depends(get_db)):
    return {'success': True, 'data': approvisionnement_controller.find_all(db)}


@router.get('/{appro_id}')
def find_by_id(appro_id: int, db: Session = Depends(get_db)):
    return {'success': True, 'data': approvisionnement_controller.find_by_id(db, appro_id)}


@router.put('/{appro_id}')
def update(appro_id: int, body: ApprovisionnementUpdate, db: Session = Depends(get_db)):
    return {'success': True, 'data': approvisionnement_controller.update(db, appro_id, body)}


@router.delete('/{appro_id}')
def delete(appro_id: int, db: Session = Depends(get_db)):
    approvisionnement_controller.delete(db, appro_id)
    return {'success': True, 'message': 'Approvisionnement supprime'}
