from flask import Flask, request, jsonify, render_template
from flask_restful import Api, Resource
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)
api = Api(app)

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    price = db.Column(db.String(100))
    in_stock = db.Column(db.String(100))

with app.app_context():
    db.create_all()

class ProductResource(Resource):
    def get(self, id=None):
        if id:
            item = Product.query.get(id)
            if not item:
                return {"message": "Product not found"}, 404
            return {col.name: getattr(item, col.name) for col in item.__table__.columns}
        items = Product.query.all()
        return [{col.name: getattr(i, col.name) for col in i.__table__.columns} for i in items]

    def post(self):
        data = request.get_json()
        item = Product(**data)
        db.session.add(item)
        db.session.commit()
        return {"message": "Product created"}, 201

    def put(self, id):
        item = Product.query.get(id)
        if not item:
            return {"message": "Product not found"}, 404
        data = request.get_json()
        for k,v in data.items():
            setattr(item, k, v)
        db.session.commit()
        return {"message": "Product updated"}

    def delete(self, id):
        item = Product.query.get(id)
        if not item:
            return {"message": "Product not found"}, 404
        db.session.delete(item)
        db.session.commit()
        return {"message": "Product deleted"}

api.add_resource(ProductResource, '/api/products', '/api/products/<int:id>')

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
