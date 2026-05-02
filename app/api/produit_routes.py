from fastapi import APIRouter, Depends, File, Form, UploadFile
from sqlalchemy.orm import Session
from app.config.database import get_db
from app.controllers.produit_controller import produit_controller
from app.schemas.produit_schema import ProduitUpdate, StockPatch
from app.middlewares.auth_middleware import auth_required

router = APIRouter(prefix='/api/produits', tags=['Produits'], dependencies=[Depends(auth_required)])


@router.post('')
async def create(
    libelle: str = Form(...),
    prix_unitaire: float = Form(...),
    quantite_stock: int = Form(0),
    image: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    data = await produit_controller.create(db, libelle, prix_unitaire, quantite_stock, image)
    return {'success': True, 'data': data}


@router.get('')
def find_all(db: Session = Depends(get_db)):
    return {'success': True, 'data': produit_controller.find_all(db)}


@router.get('/{produit_id}')
def find_by_id(produit_id: int, db: Session = Depends(get_db)):
    return {'success': True, 'data': produit_controller.find_by_id(db, produit_id)}


@router.put('/{produit_id}')
def update(produit_id: int, body: ProduitUpdate, db: Session = Depends(get_db)):
    return {'success': True, 'data': produit_controller.update(db, produit_id, body)}


@router.delete('/{produit_id}')
def delete(produit_id: int, db: Session = Depends(get_db)):
    produit_controller.delete(db, produit_id)
    return {'success': True, 'message': 'Produit supprime'}


@router.patch('/{produit_id}/increment')
def increment(produit_id: int, body: StockPatch, db: Session = Depends(get_db)):
    return {'success': True, 'data': produit_controller.increment(db, produit_id, body)}


@router.patch('/{produit_id}/decrement')
def decrement(produit_id: int, body: StockPatch, db: Session = Depends(get_db)):
    return {'success': True, 'data': produit_controller.decrement(db, produit_id, body)}
