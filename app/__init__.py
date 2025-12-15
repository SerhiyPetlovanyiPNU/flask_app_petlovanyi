from flask import Flask

app = Flask(__name__)

from app import views  # підключення звичайних роутів (на старті)
