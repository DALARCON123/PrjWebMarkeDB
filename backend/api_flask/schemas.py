# schemas.py
from flask_marshmallow import Marshmallow
from models import Product   # ← antes decía: from api_flask.models import Product

ma = Marshmallow()

class ProductSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Product
        load_instance = True

product_schema = ProductSchema()
products_schema = ProductSchema(many=True)

