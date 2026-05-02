from sqlalchemy.orm import Session
from app.models.entities import Produit
from app.repositories.base_repository import BaseRepository


class ProduitRepository(BaseRepository):
    def __init__(self):
        super().__init__(Produit)

    def find_by_libelle(self, db: Session, libelle: str):
        return db.query(Produit).filter(Produit.libelle == libelle).first()


produit_repository = ProduitRepository()
