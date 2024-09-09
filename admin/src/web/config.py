class Config(object):
    """Base configuration"""
    
    SECRET_KEY = "secret"
    TESTING = False
    SESSION_TYPE = "filesystem"
    
    
class ProductionConfig(Config):
    """Production configuration."""
    
    pass


class DevelopmentConfig(Config):
    """Production configuration."""
    
    pass


class TestingConfig(Config):
    """Production configuration."""
    
    TESTING = True
    
    
config  = {
    "production": ProductionConfig,
    "development": DevelopmentConfig,
    "test": TestingConfig,
}

