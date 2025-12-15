from flask import render_template, abort
from app.products import products_bp

PRODUCTS = [
    {"id": 1, "name": "Laptop", "price": 1200},
    {"id": 2, "name": "Phone", "price": 800},
]

@products_bp.route("/")
def list_products():
    return render_template("products/list.html", title="Products", products=PRODUCTS)

@products_bp.route("/<int:product_id>")
def product_details(product_id: int):
    product = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if not product:
        abort(404)
    return render_template("products/details.html", title="Product details", product=product)
