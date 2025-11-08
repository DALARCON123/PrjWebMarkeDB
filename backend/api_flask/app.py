# backend/api_flask/app.py
from models import db, Product
from ressources import ProductResource
from schemas import ma
from flask_restful import Api        # ← FALTABA ESTO
import os
from flask import Flask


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

    # === API REST (profe) ===
    api = Api(app)
    api.add_resource(ProductResource, "/products", "/products/<int:product_id>")

    # === Tablas + seed si está vacío ===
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
    app.run(host="127.0.0.1", port=5000)






