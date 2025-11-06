from flask_marshmallow import Marshmallow

from api_flask.models import Product

ma = Marshmallow()

class ProductSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Product



