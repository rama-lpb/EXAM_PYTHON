from sqlalchemy.orm import Session
from app.schemas.auth_schema import RegisterRequest, LoginRequest
from app.services.auth_service import auth_service


class AuthController:
    def register(self, db: Session, body: RegisterRequest):
        return auth_service.register(db, body.nom, body.email, body.mot_de_passe)

    def login(self, db: Session, body: LoginRequest):
        return auth_service.login(db, body.email, body.mot_de_passe)


auth_controller = AuthController()
