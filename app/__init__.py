from flask import Flask, render_template
from app.config import DevelopmentConfig, TestingConfig, ProductionConfig
from app.extensions import db, migrate
from app.extensions import bcrypt, login_manager

config_map = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}

def create_app(config_name: str = "development"):
    app = Flask(__name__, instance_relative_config=True)

    config_class = config_map.get(config_name, DevelopmentConfig)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)
    bcrypt.init_app(app)


    @app.errorhandler(404)
    def not_found(e):
        return render_template("404.html"), 404

    from app.main import main_bp
    app.register_blueprint(main_bp)

    from app.products import products_bp
    app.register_blueprint(products_bp)

    from app.posts import posts_bp
    app.register_blueprint(posts_bp)

    from app.posts import models
    from app.products import models
    
    from app.users import users_bp
    from app.users import views  
    app.register_blueprint(users_bp) 

    return app
