from sqlalchemy.orm import Session
from fastapi import UploadFile
from app.schemas.produit_schema import ProduitUpdate, StockPatch
from app.services.produit_service import produit_service


class ProduitController:
    async def create(self, db: Session, libelle: str, prix_unitaire: float, quantite_stock: int, image: UploadFile):
        return await produit_service.create(db, libelle, prix_unitaire, quantite_stock, image)

    def find_all(self, db: Session):
        return produit_service.find_all(db)

    def find_by_id(self, db: Session, produit_id: int):
        return produit_service.find_by_id(db, produit_id)

    def update(self, db: Session, produit_id: int, body: ProduitUpdate):
        return produit_service.update(db, produit_id, body.model_dump(exclude_none=True))

    def delete(self, db: Session, produit_id: int):
        produit_service.delete(db, produit_id)

    def increment(self, db: Session, produit_id: int, body: StockPatch):
        return produit_service.increment_stock(db, produit_id, body.quantite)

    def decrement(self, db: Session, produit_id: int, body: StockPatch):
        return produit_service.decrement_stock(db, produit_id, body.quantite)


produit_controller = ProduitController()
