from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy import text
from app.config.settings import settings
from app.config.database import Base, engine
from app.core.exceptions import AppException
from app.api.auth_routes import router as auth_router
from app.api.fournisseur_routes import router as fournisseur_router
from app.api.produit_routes import router as produit_router
from app.api.approvisionnement_routes import router as appro_router

Base.metadata.create_all(bind=engine)
with engine.begin() as connection:
    connection.execute(text('CREATE UNIQUE INDEX IF NOT EXISTS uq_fournisseurs_telephone ON fournisseurs (telephone)'))
    connection.execute(text('CREATE UNIQUE INDEX IF NOT EXISTS uq_produits_libelle ON produits (libelle)'))

app = FastAPI(title=settings.app_name, version='1.0.0')


@app.exception_handler(AppException)
async def app_exception_handler(request: Request, exc: AppException):
    return JSONResponse(status_code=exc.status_code, content={'success': False, 'message': exc.detail})


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(status_code=500, content={'success': False, 'message': str(exc)})


app.include_router(auth_router)
app.include_router(fournisseur_router)
app.include_router(produit_router)
app.include_router(appro_router)
