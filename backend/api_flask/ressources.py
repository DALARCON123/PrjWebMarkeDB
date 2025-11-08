# ressources.py
from flask import request
from flask_restful import Resource
from models import Product, db        # ← import plano
from schemas import product_schema, products_schema
from marshmallow import ValidationError

class ProductResource(Resource):
    def get(self, product_id=None):
        if product_id is None:
            items = Product.query.all()
            return products_schema.dump(items), 200
        item = Product.query.get_or_404(product_id)
        return product_schema.dump(item), 200

    def post(self):
        try:
            data = request.get_json(force=True)
            new_product = product_schema.load(data)
        except ValidationError as err:
            return {"message": "validationError", "errors": err.messages}, 400
        db.session.add(new_product)
        db.session.commit()
        return product_schema.dump(new_product), 201

    def put(self, product_id):
        p = Product.query.get_or_404(product_id)
        try:
            data = request.get_json(force=True)
            updated = product_schema.load(data, partial=True)
        except ValidationError as err:
            return {"message": "validationError", "errors": err.messages}, 400
        for k, v in updated.__dict__.items():
            if k.startswith("_") or v is None:
                continue
            setattr(p, k, v)
        db.session.commit()
        return product_schema.dump(p), 200

    def delete(self, product_id):
        p = Product.query.get_or_404(product_id)
        db.session.delete(p)
        db.session.commit()
        return "", 204
