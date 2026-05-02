from sqlalchemy.orm import Session
from app.schemas.fournisseur_schema import FournisseurCreate, FournisseurUpdate
from app.services.fournisseur_service import fournisseur_service


class FournisseurController:
    def create(self, db: Session, body: FournisseurCreate):
        return fournisseur_service.create(db, body.model_dump())

    def find_all(self, db: Session):
        return fournisseur_service.find_all(db)

    def find_by_id(self, db: Session, fournisseur_id: int):
        return fournisseur_service.find_by_id(db, fournisseur_id)

    def update(self, db: Session, fournisseur_id: int, body: FournisseurUpdate):
        return fournisseur_service.update(db, fournisseur_id, body.model_dump(exclude_none=True))

    def delete(self, db: Session, fournisseur_id: int):
        fournisseur_service.delete(db, fournisseur_id)


fournisseur_controller = FournisseurController()
