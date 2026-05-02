import datetime as dt
from pydantic import BaseModel, ConfigDict, Field


class ApprovisionnementCreate(BaseModel):
    date: dt.date
    quantite: int = Field(gt=0)
    fournisseur_id: int = Field(gt=0)
    produit_id: int = Field(gt=0)


class ApprovisionnementUpdate(BaseModel):
    date: dt.date | None = None
    quantite: int | None = Field(default=None, gt=0)
    fournisseur_id: int | None = Field(default=None, gt=0)
    produit_id: int | None = Field(default=None, gt=0)


class ApprovisionnementOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    date: dt.date
    quantite: int
    fournisseur_id: int
    produit_id: int
