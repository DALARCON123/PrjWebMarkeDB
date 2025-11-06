# api_flask/app.py
import os
from flask import Flask
from flask_restful import Api

# 👇 Import compatible en ambos modos de ejecución
# - Modo paquete:   python -m api_flask.app   (desde .../backend)
# - Modo script:    python app.py             (dentro de .../backend/api_flask)
try:
    from .models import db, Product
    from .ressources import ProductResource
    from .schemas import ma
except ImportError:
    from models import db, Product
    from ressources import ProductResource
    from schemas import ma


def create_app():
    app = Flask(__name__)

    # === SQLite en carpeta instance (como en clase) ===
    os.makedirs(app.instance_path, exist_ok=True)
    db_path = os.path.join(app.instance_path, "products.db")
    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # === Extensiones ===
    db.init_app(app)
    ma.init_app(app)

    # === API REST (mismo patrón del profe) ===
    api = Api(app)
    api.add_resource(ProductResource, "/products", "/products/<int:product_id>")

    # === Tablas + seed mínimo si está vacío ===
    with app.app_context():
        db.create_all()
        if not Product.query.first():
            p1 = Product(picture="https://picsum.photos/seed/chaussures/600/400",
                         name="Chaussures", description="noire", price=20.5)
            p2 = Product(picture="https://picsum.photos/seed/armoire/600/400",
                         name="Armoire", description="verte", price=14.0)
            db.session.add_all([p1, p2])
            db.session.commit()

    return app


app = create_app()

if __name__ == "__main__":
    # host loopback y puerto 5000 como en clase
    app.run(host="127.0.0.1", port=5000)









