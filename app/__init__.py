import os
from flask import Flask
from app.config import DevelopmentConfig, TestingConfig, ProductionConfig
from app.modules.dashboard import dashboard_bp

configurations = {
    "development" : DevelopmentConfig,
    "testing" : TestingConfig,
    "production" : ProductionConfig
}

def create_app(config_name="development"):
    app = Flask(__name__, instance_relative_config=True)
    if config_name not in configurations:
       raise ValueError(f"Unknown configuration : {config_name}")
    
    config_class = configurations[config_name]
    

    app.config.from_object(config_class)

    if config_name == "production" and not app.config["SECRET_KEY"]:
      raise RuntimeError("Production SECRET_KEY not configured")

    os.makedirs(app.instance_path, exist_ok=True)

    app.register_blueprint(dashboard_bp)

    return app