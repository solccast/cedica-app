from dotenv import load_dotenv
import os
load_dotenv()

class Config(object):
    """Base configuration"""
    
    SECRET_KEY = "secret"
    TESTING = False
    SESSION_TYPE = "filesystem"
    
    
class ProductionConfig(Config):
    """Production configuration."""

    MINIO_SERVER = os.getenv("MINIO_SERVER")
    MINIO_ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY")
    MINIO_SECRET_KEY = os.getenv("MINIO_SECRET_KEY")
    MINIO_SECURE = True
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL")
    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_size": 10,
        "pool_recycle": 60,
        "pool_pre_ping": True,
    }


class DevelopmentConfig(Config):
    """Production configuration."""
    
    MINIO_SERVER = "minio.proyecto2024.linti.unlp.edu.ar"
    MINIO_ACCESS_KEY = "KzbDTF7g98qSdipIHp2E"
    MINIO_SECRET_KEY = "PhpjjaT64jbRvema2ePvtfosz4s6baNN0KUi2x8d"
    MINIO_SECURE = False
    DB_USER = os.getenv("db_user")
    DB_HOST = os.getenv("db_host")
    DB_PASSWORD = os.getenv("db_password")
    DB_NAME = os.getenv("db_name")
    DB_PORT = os.getenv("db_port")
    SQLALCHEMY_DATABASE_URI = (
        f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )


class TestingConfig(Config):
    """Production configuration."""
    
    TESTING = True
    
    
config  = {
    "production": ProductionConfig,
    "development": DevelopmentConfig,
    "test": TestingConfig,
}