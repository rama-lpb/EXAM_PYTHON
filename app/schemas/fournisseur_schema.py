from pydantic import BaseModel, ConfigDict, Field


class FournisseurCreate(BaseModel):
    nom: str = Field(min_length=1)
    telephone: str = Field(min_length=1)
    adresse: str = Field(min_length=1)


class FournisseurUpdate(BaseModel):
    nom: str | None = None
    telephone: str | None = None
    adresse: str | None = None


class FournisseurOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nom: str
    telephone: str
    adresse: str
