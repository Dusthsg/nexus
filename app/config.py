import os

class Config:
    SECRET_KEY = None
    DEBUG = False
    TESTING = False 
    
class DevelopmentConfig(Config):
    DEBUG = True
    SECRET_KEY = os.getenv(
        "SECRET_KEY", "development-only-change-me"
    )

class TestingConfig(Config):
    TESTING = True
    SECRET_KEY = "your-test-key"

class ProductionConfig(Config):
    SECRET_KEY = os.getenv("SECRET_KEY_PRODUCTION")