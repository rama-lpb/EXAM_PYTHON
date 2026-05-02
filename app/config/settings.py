import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    app_name = os.getenv('APP_NAME', 'API Approvisionnements Python')
    app_env = os.getenv('APP_ENV', 'development')
    app_port = int(os.getenv('APP_PORT', '8000'))

    db_host = os.getenv('DB_HOST', 'localhost')
    db_port = int(os.getenv('DB_PORT', '5441'))
    db_name = os.getenv('DB_NAME', 'appro_db_py')
    db_user = os.getenv('DB_USER', 'postgres')
    db_password = os.getenv('DB_PASSWORD', 'postgres')

    jwt_secret = os.getenv('JWT_SECRET', 'change_me')
    jwt_algorithm = os.getenv('JWT_ALGORITHM', 'HS256')
    jwt_expire_minutes = int(os.getenv('JWT_EXPIRE_MINUTES', '1440'))

    cloudinary_cloud_name = os.getenv('CLOUDINARY_CLOUD_NAME')
    cloudinary_api_key = os.getenv('CLOUDINARY_API_KEY')
    cloudinary_api_secret = os.getenv('CLOUDINARY_API_SECRET')

    @property
    def database_url(self) -> str:
        return (
            f"postgresql+psycopg2://{self.db_user}:{self.db_password}@"
            f"{self.db_host}:{self.db_port}/{self.db_name}"
        )


settings = Settings()
