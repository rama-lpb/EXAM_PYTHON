from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    nom: str = Field(min_length=1)
    email: EmailStr
    mot_de_passe: str = Field(min_length=6)


class LoginRequest(BaseModel):
    email: EmailStr
    mot_de_passe: str


class TokenResponse(BaseModel):
    token: str
