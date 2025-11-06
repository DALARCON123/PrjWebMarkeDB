# api_flask/app.py
import os
from flask import Flask
from flask_restful import Api

from api_flask.models import db, Product
from api_flask.ressources import ProductResource
from api_flask.schemas import ma


def create_app():
    app = Flask(__name__)

    # Asegura que la carpeta instance exista (ahí guardaremos products.db)
    os.makedirs(app.instance_path, exist_ok=True)
    db_path = os.path.join(app.instance_path, "products.db")

    # Config SQLite en /instance/products.db
    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Inicializa extensiones
    db.init_app(app)
    ma.init_app(app)

    # API REST
    api = Api(app)
    api.add_resource(ProductResource, "/products", "/products/<int:product_id>")

    # Crea tablas y seed inicial si está vacío
    with app.app_context():
        db.create_all()
        if not Product.query.first():
            p1 = Product(picture="ert",  name="Chaussures", description="noire", price=20.5)
            p2 = Product(picture="fdfd", name="Armoire",    description="verte", price=14.0)
            db.session.add_all([p1, p2])
            db.session.commit()

    return app


app = create_app()

if __name__ == "__main__":
    # Escucha en 3015 para que Postman/ASP.NET puedan llamar
    app.run(host="0.0.0.0", port=3015)











