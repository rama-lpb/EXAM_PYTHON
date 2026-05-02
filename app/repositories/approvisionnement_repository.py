from sqlalchemy.orm import Session, joinedload
from app.models.entities import Approvisionnement
from app.repositories.base_repository import BaseRepository


class ApprovisionnementRepository(BaseRepository):
    def __init__(self):
        super().__init__(Approvisionnement)

    def find_all_with_relations(self, db: Session):
        return db.query(Approvisionnement).options(
            joinedload(Approvisionnement.fournisseur),
            joinedload(Approvisionnement.produit)
        ).all()

    def find_by_id_with_relations(self, db: Session, entity_id: int):
        return db.query(Approvisionnement).options(
            joinedload(Approvisionnement.fournisseur),
            joinedload(Approvisionnement.produit)
        ).filter(Approvisionnement.id == entity_id).first()


approvisionnement_repository = ApprovisionnementRepository()
