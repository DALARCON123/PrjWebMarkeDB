from flask import request
from flask_restful import Resource
from models import Product, db
from schemas import ProductSchema
from marshmallow import ValidationError


class ProductResource(Resource):
    product_schema = ProductSchema()
    product_list_schema = ProductSchema(many=True)

    def get(self, product_id=None):
        if product_id:
            product = Product.query.get_or_404(product_id)
            return self.product_schema.dump(product)

        else:
            all_product = Product.query.all()
            return self.product_list_schema.dump(all_product)

    def post(self):
        try:
            new_product_data = self.product_schema.load(request.json)
        except ValidationError as err:
            return {"message": "validationError", "errors": err.messages}, 400
        new_product = Product(
            picture=new_product_data['picture'],
            name=new_product_data['name'],
            description=new_product_data['description'],
            price=new_product_data['price']
        )
        db.session.add(new_product)
        db.session.commit()
        return self.product_schema.dump(new_product)

    def put(self, product_id):
        try:
            new_product_data = self.product_schema.load(request.json)
        except ValidationError as err:
            return {"message": "validationError", "errors": err.messages}, 400
        product = Product.query.get_or_404(product_id)
        for key, value in new_product_data.items():
            if value is not None:
                setattr(product, key, value)
        db.session.commit()
        return self.product_schema.dump(product)


def delete(self, product_id):
    product = Product.query.get_or_404(product_id)
    db.session.delete(product)
    db.session.commit()
    return '', 204  # Non content

