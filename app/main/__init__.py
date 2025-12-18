from flask import Blueprint

main_bp = Blueprint("main", __name__)

from app.main import views  # важливо: щоб маршрути підключились
