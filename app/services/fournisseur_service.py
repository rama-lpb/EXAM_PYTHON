from sqlalchemy.orm import Session
from app.core.exceptions import AppException
from app.repositories.fournisseur_repository import fournisseur_repository


class FournisseurService:
    def create(self, db: Session, payload: dict):
        existing = fournisseur_repository.find_by_telephone(db, payload['telephone'])
        if existing:
            raise AppException(status_code=409, detail='Telephone fournisseur deja utilise')
        fournisseur = fournisseur_repository.create(db, payload)
        db.commit()
        return fournisseur

    def find_all(self, db: Session):
        return fournisseur_repository.find_all(db)

    def find_by_id(self, db: Session, fournisseur_id: int):
        fournisseur = fournisseur_repository.find_by_id(db, fournisseur_id)
        if not fournisseur:
            raise AppException(status_code=404, detail='Fournisseur non trouve')
        return fournisseur

    def update(self, db: Session, fournisseur_id: int, payload: dict):
        if 'telephone' in payload:
            existing = fournisseur_repository.find_by_telephone(db, payload['telephone'])
            if existing and existing.id != fournisseur_id:
                raise AppException(status_code=409, detail='Telephone fournisseur deja utilise')
        fournisseur = self.find_by_id(db, fournisseur_id)
        fournisseur = fournisseur_repository.update(db, fournisseur, payload)
        db.commit()
        return fournisseur

    def delete(self, db: Session, fournisseur_id: int):
        fournisseur = self.find_by_id(db, fournisseur_id)
        fournisseur_repository.delete(db, fournisseur)
        db.commit()


fournisseur_service = FournisseurService()
