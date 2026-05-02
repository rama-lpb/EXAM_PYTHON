from sqlalchemy.orm import Session
from app.core.exceptions import AppException
from app.repositories.approvisionnement_repository import approvisionnement_repository
from app.repositories.fournisseur_repository import fournisseur_repository
from app.repositories.produit_repository import produit_repository


class ApprovisionnementService:
    def create(self, db: Session, payload: dict):
        fournisseur = fournisseur_repository.find_by_id(db, payload['fournisseur_id'])
        if not fournisseur:
            raise AppException(status_code=404, detail='Fournisseur non trouve')

        produit = produit_repository.find_by_id(db, payload['produit_id'])
        if not produit:
            raise AppException(status_code=404, detail='Produit non trouve')

        appro = approvisionnement_repository.create(db, payload)
        produit.quantite_stock += payload['quantite']

        db.commit()
        return approvisionnement_repository.find_by_id_with_relations(db, appro.id)

    def find_all(self, db: Session):
        return approvisionnement_repository.find_all_with_relations(db)

    def find_by_id(self, db: Session, appro_id: int):
        appro = approvisionnement_repository.find_by_id_with_relations(db, appro_id)
        if not appro:
            raise AppException(status_code=404, detail='Approvisionnement non trouve')
        return appro

    def update(self, db: Session, appro_id: int, payload: dict):
        appro = approvisionnement_repository.find_by_id(db, appro_id)
        if not appro:
            raise AppException(status_code=404, detail='Approvisionnement non trouve')

        current_product = produit_repository.find_by_id(db, appro.produit_id)
        next_product_id = payload.get('produit_id', appro.produit_id)
        next_quantite = payload.get('quantite', appro.quantite)

        next_product = produit_repository.find_by_id(db, next_product_id)
        if not next_product:
            raise AppException(status_code=404, detail='Produit non trouve')

        if 'fournisseur_id' in payload:
            fournisseur = fournisseur_repository.find_by_id(db, payload['fournisseur_id'])
            if not fournisseur:
                raise AppException(status_code=404, detail='Fournisseur non trouve')

        if next_product_id == appro.produit_id:
            diff = next_quantite - appro.quantite
            if current_product.quantite_stock + diff < 0:
                raise AppException(status_code=400, detail='Stock insuffisant: le stock ne peut pas devenir negatif')
            current_product.quantite_stock += diff
        else:
            if current_product.quantite_stock - appro.quantite < 0:
                raise AppException(status_code=400, detail='Stock insuffisant: le stock ne peut pas devenir negatif')
            current_product.quantite_stock -= appro.quantite
            next_product.quantite_stock += next_quantite

        appro = approvisionnement_repository.update(db, appro, payload)
        db.commit()
        return approvisionnement_repository.find_by_id_with_relations(db, appro.id)

    def delete(self, db: Session, appro_id: int):
        appro = approvisionnement_repository.find_by_id(db, appro_id)
        if not appro:
            raise AppException(status_code=404, detail='Approvisionnement non trouve')
        approvisionnement_repository.delete(db, appro)
        db.commit()


approvisionnement_service = ApprovisionnementService()
