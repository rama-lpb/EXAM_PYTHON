from sqlalchemy.orm import Session
from fastapi import UploadFile
from app.core.exceptions import AppException
from app.repositories.produit_repository import produit_repository
from app.services.cloudinary_service import cloudinary_service


class ProduitService:
    async def create(self, db: Session, libelle: str, prix_unitaire: float, quantite_stock: int, image: UploadFile):
        existing = produit_repository.find_by_libelle(db, libelle)
        if existing:
            raise AppException(status_code=409, detail='Libelle produit deja utilise')
        image_url, public_id = await cloudinary_service.upload_image(image)
        produit = produit_repository.create(db, {
            'libelle': libelle,
            'prix_unitaire': float(prix_unitaire),
            'quantite_stock': int(quantite_stock),
            'image_url': image_url,
            'cloudinary_public_id': public_id
        })
        db.commit()
        return produit

    def find_all(self, db: Session):
        return produit_repository.find_all(db)

    def find_by_id(self, db: Session, produit_id: int):
        produit = produit_repository.find_by_id(db, produit_id)
        if not produit:
            raise AppException(status_code=404, detail='Produit non trouve')
        return produit

    def update(self, db: Session, produit_id: int, payload: dict):
        if 'libelle' in payload:
            existing = produit_repository.find_by_libelle(db, payload['libelle'])
            if existing and existing.id != produit_id:
                raise AppException(status_code=409, detail='Libelle produit deja utilise')
        produit = self.find_by_id(db, produit_id)
        produit = produit_repository.update(db, produit, payload)
        db.commit()
        return produit

    def delete(self, db: Session, produit_id: int):
        produit = self.find_by_id(db, produit_id)
        cloudinary_service.delete_image(produit.cloudinary_public_id)
        produit_repository.delete(db, produit)
        db.commit()

    def increment_stock(self, db: Session, produit_id: int, quantite: int):
        produit = self.find_by_id(db, produit_id)
        produit.quantite_stock += quantite
        db.commit()
        db.refresh(produit)
        return produit

    def decrement_stock(self, db: Session, produit_id: int, quantite: int):
        produit = self.find_by_id(db, produit_id)
        if produit.quantite_stock - quantite < 0:
            raise AppException(status_code=400, detail='Stock insuffisant: le stock ne peut pas devenir negatif')
        produit.quantite_stock -= quantite
        db.commit()
        db.refresh(produit)
        return produit


produit_service = ProduitService()
