from sqlalchemy.orm import Session


class BaseRepository:
    def __init__(self, model):
        self.model = model

    def create(self, db: Session, payload: dict):
        entity = self.model(**payload)
        db.add(entity)
        db.flush()
        db.refresh(entity)
        return entity

    def find_all(self, db: Session):
        return db.query(self.model).all()

    def find_by_id(self, db: Session, entity_id: int):
        return db.query(self.model).filter(self.model.id == entity_id).first()

    def update(self, db: Session, entity, payload: dict):
        for key, value in payload.items():
            setattr(entity, key, value)
        db.flush()
        db.refresh(entity)
        return entity

    def delete(self, db: Session, entity):
        db.delete(entity)
        db.flush()
