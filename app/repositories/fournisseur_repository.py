from sqlalchemy.orm import Session
from app.models.entities import Fournisseur
from app.repositories.base_repository import BaseRepository


class FournisseurRepository(BaseRepository):
    def __init__(self):
        super().__init__(Fournisseur)

    def find_by_telephone(self, db: Session, telephone: str):
        return db.query(Fournisseur).filter(Fournisseur.telephone == telephone).first()


fournisseur_repository = FournisseurRepository()
