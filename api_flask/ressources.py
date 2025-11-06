# api_flask/ressources.py
from flask import request
from flask_restful import Resource
from marshmallow import ValidationError

from api_flask.models import Product, db
from api_flask.schemas import ProductSchema


class ProductResource(Resource):
    product_schema = ProductSchema()
    product_list_schema = ProductSchema(many=True)

    # GET /products   |   GET /products/<id>
    def get(self, product_id=None):
        if product_id is not None:
            product = Product.query.get(product_id)
            if not product:
                return {"message": "Produit introuvable"}, 404
            return self.product_schema.dump(product), 200

        products = Product.query.all()
        return self.product_list_schema.dump(products), 200

    # POST /products
    def post(self):
        try:
            data = self.product_schema.load(request.get_json() or {})
        except ValidationError as err:
            return {"message": "validationError", "errors": err.messages}, 400

        product = Product(
            picture=data.get("picture"),
            name=data["name"],
            description=data.get("description"),
            price=data["price"],
        )
        db.session.add(product)
        db.session.commit()
        return self.product_schema.dump(product), 201

    # PUT /products/<id>  (parcial: solo los campos enviados)
    def put(self, product_id):
        product = Product.query.get(product_id)
        if not product:
            return {"message": "Produit introuvable"}, 404

        try:
            data = self.product_schema.load(request.get_json() or {}, partial=True)
        except ValidationError as err:
            return {"message": "validationError", "errors": err.messages}, 400

        for key, value in data.items():
            setattr(product, key, value)

        db.session.commit()
        return self.product_schema.dump(product), 200

    # DELETE /products/<id>
    def delete(self, product_id):
        product = Product.query.get(product_id)
        if not product:
            return {"message": "Produit introuvable"}, 404

        db.session.delete(product)
        db.session.commit()
        # 204 No Content: sin body
        return "", 204
