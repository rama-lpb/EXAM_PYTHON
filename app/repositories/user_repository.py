from sqlalchemy.orm import Session
from app.models.entities import User
from app.repositories.base_repository import BaseRepository


class UserRepository(BaseRepository):
    def __init__(self):
        super().__init__(User)

    def find_by_email(self, db: Session, email: str):
        return db.query(User).filter(User.email == email).first()


user_repository = UserRepository()
