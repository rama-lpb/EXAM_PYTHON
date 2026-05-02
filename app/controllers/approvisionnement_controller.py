from sqlalchemy.orm import Session
from app.schemas.approvisionnement_schema import ApprovisionnementCreate, ApprovisionnementUpdate
from app.services.approvisionnement_service import approvisionnement_service


class ApprovisionnementController:
    def create(self, db: Session, body: ApprovisionnementCreate):
        return approvisionnement_service.create(db, body.model_dump())

    def find_all(self, db: Session):
        return approvisionnement_service.find_all(db)

    def find_by_id(self, db: Session, appro_id: int):
        return approvisionnement_service.find_by_id(db, appro_id)

    def update(self, db: Session, appro_id: int, body: ApprovisionnementUpdate):
        return approvisionnement_service.update(db, appro_id, body.model_dump(exclude_none=True))

    def delete(self, db: Session, appro_id: int):
        approvisionnement_service.delete(db, appro_id)


approvisionnement_controller = ApprovisionnementController()
