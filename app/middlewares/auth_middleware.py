from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.core.security import security_service

security = HTTPBearer()


class AuthMiddleware:
    def __call__(self, credentials: HTTPAuthorizationCredentials = Depends(security)):
        if not credentials or not credentials.credentials:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Token manquant')
        return security_service.decode_token(credentials.credentials)


auth_required = AuthMiddleware()
