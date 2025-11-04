from flask import Flask
from flask_restful import Api

from models import db, Product
from ressources import ProductResource
from schemas import ma

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///products.db'

db.init_app(app)  # Initialisation de notre DB
ma.init_app(app)
api = Api(app)
api.add_resource(ProductResource, '/products', '/products/<int:product_id>')

with app.app_context():
    try:
        db.drop_all()  # uniquement pour la formation
        db.create_all()
        chaussure = Product(picture='ert', name='Chaussure', description='noire', price=20.5)
        armoire = Product(picture='fdfd', name='Armoire', description='verte', price=14)

        # Sauvegarde des products

        db.session.add(chaussure)
        db.session.add(armoire)
        db.session.commit()  # presistance des donnes

        # Recuperation des produits
        chaussure_db = db.session.query(Product).filter(Product.name == 'Chaussure').first()
        armoire_db = db.session.query(Product).filter(Product.name == 'Armoire').first()

        print(f"{chaussure_db.id}:{chaussure_db.name}:{chaussure_db.description}")
        print(f"{armoire_db.id}:{armoire_db.name}:{armoire_db.description}")
        app.run()

    except Exception as ex:
        print(ex)












