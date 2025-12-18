from flask import Flask, render_template
from app.config import DevelopmentConfig, TestingConfig, ProductionConfig
from app.extensions import db, migrate

config_map = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}

def create_app(config_name: str = "development"):
    app = Flask(__name__, instance_relative_config=True)

    config_class = config_map.get(config_name, DevelopmentConfig)
    app.config.from_object(config_class)

    # ініціалізація розширень
    db.init_app(app)
    migrate.init_app(app, db)

    # обробник 404 (вимагається в Частині 1)
    @app.errorhandler(404)
    def not_found(e):
        return render_template("404.html"), 404

    # Реєстрація blueprint-ів буде у Частині 2 (posts)
    # from app.posts import post_bp
    # app.register_blueprint(post_bp)

    from app.main import main_bp
    app.register_blueprint(main_bp)

    from app.users import users_bp
    app.register_blueprint(users_bp)

    from app.products import products_bp
    app.register_blueprint(products_bp)

    from app.posts import posts_bp
    app.register_blueprint(posts_bp)

    from app.posts import models
    from app.products import models
    from app.users import models as user_models

    return app
