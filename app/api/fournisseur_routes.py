from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.controllers.fournisseur_controller import fournisseur_controller
from app.schemas.fournisseur_schema import FournisseurCreate, FournisseurUpdate
from app.middlewares.auth_middleware import auth_required

router = APIRouter(prefix='/api/fournisseurs', tags=['Fournisseurs'], dependencies=[Depends(auth_required)])


@router.post('')
def create(body: FournisseurCreate, db: Session = Depends(get_db)):
    data = fournisseur_controller.create(db, body)
    return {'success': True, 'data': data}


@router.get('')
def find_all(db: Session = Depends(get_db)):
    return {'success': True, 'data': fournisseur_controller.find_all(db)}


@router.get('/{fournisseur_id}')
def find_by_id(fournisseur_id: int, db: Session = Depends(get_db)):
    return {'success': True, 'data': fournisseur_controller.find_by_id(db, fournisseur_id)}


@router.put('/{fournisseur_id}')
def update(fournisseur_id: int, body: FournisseurUpdate, db: Session = Depends(get_db)):
    return {'success': True, 'data': fournisseur_controller.update(db, fournisseur_id, body)}


@router.delete('/{fournisseur_id}')
def delete(fournisseur_id: int, db: Session = Depends(get_db)):
    fournisseur_controller.delete(db, fournisseur_id)
    return {'success': True, 'message': 'Fournisseur supprime'}
