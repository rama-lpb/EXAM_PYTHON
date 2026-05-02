from pydantic import BaseModel, ConfigDict, Field


class ProduitUpdate(BaseModel):
    libelle: str | None = None
    prix_unitaire: float | None = Field(default=None, gt=0)
    quantite_stock: int | None = Field(default=None, ge=0)


class StockPatch(BaseModel):
    quantite: int = Field(gt=0)


class ProduitOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    libelle: str
    prix_unitaire: float
    quantite_stock: int
    image_url: str
