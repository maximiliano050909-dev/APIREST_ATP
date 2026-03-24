from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from .config import DevelopmentConfig

# ✅ AQUÍ se crea db (NO se importa)
db = SQLAlchemy()

def create_app(config=DevelopmentConfig):
    app = Flask(__name__)

    app.config.from_object(config)

    db.init_app(app)
    CORS(app)

    # importar rutas AQUÍ (después de crear db)
    from .routes.tareas import tareas_bp
    app.register_blueprint(tareas_bp)

    return app