from sqlalchemy.orm import Session
from app.core.exceptions import AppException
from app.core.security import security_service
from app.repositories.user_repository import user_repository


class AuthService:
    def register(self, db: Session, nom: str, email: str, mot_de_passe: str):
        existing = user_repository.find_by_email(db, email)
        if existing:
            raise AppException(status_code=409, detail='Email deja utilise')

        user = user_repository.create(db, {
            'nom': nom,
            'email': email,
            'mot_de_passe': security_service.hash_password(mot_de_passe)
        })
        db.commit()
        return {'id': user.id, 'nom': user.nom, 'email': user.email}

    def login(self, db: Session, email: str, mot_de_passe: str):
        user = user_repository.find_by_email(db, email)
        if not user or not security_service.verify_password(mot_de_passe, user.mot_de_passe):
            raise AppException(status_code=401, detail='Identifiants invalides')

        token = security_service.create_token(user.id, user.email)
        return {'token': token}


auth_service = AuthService()
