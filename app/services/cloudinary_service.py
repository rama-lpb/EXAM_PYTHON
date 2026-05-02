import cloudinary.uploader
from fastapi import UploadFile
from app.config.settings import settings
from app.core.cloudinary_config import cloudinary
from app.core.exceptions import AppException


class CloudinaryService:
    def validate_config(self):
        if not settings.cloudinary_cloud_name or not settings.cloudinary_api_key or not settings.cloudinary_api_secret:
            raise AppException(status_code=400, detail='Configuration Cloudinary manquante dans .env')

    async def upload_image(self, file: UploadFile, folder: str = 'produits'):
        self.validate_config()
        content = await file.read()
        if not content:
            raise AppException(status_code=400, detail='Image requise')
        try:
            result = cloudinary.uploader.upload(content, folder=folder)
            return result['secure_url'], result.get('public_id')
        except Exception as exc:
            raise AppException(status_code=400, detail=f'Echec upload Cloudinary: {str(exc)}') from exc

    def delete_image(self, public_id: str | None):
        if not public_id:
            return
        try:
            cloudinary.uploader.destroy(public_id, resource_type='image')
        except Exception:
            pass


cloudinary_service = CloudinaryService()
