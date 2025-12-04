from flask_marshmallow import Marshmallow
from marshmallow import fields, ValidationError, validates
from api_flask.models import Product 

ma = Marshmallow()

class ProductSchema(ma.SQLAlchemySchema):
    class Meta:
        model = Product
        load_instance = True

    id = ma.auto_field(dump_only=True)
    name = fields.String(required=True)
    description = fields.String(required=True)
    price = fields.Float(required=True)
    picture = fields.String(required=True)

    @validates("price")
    def validate_price(self, value):
        if value is None or value < 0:
            raise ValidationError("Le prix doit être positif.")

product_schema  = ProductSchema()
products_schema = ProductSchema(many=True)

