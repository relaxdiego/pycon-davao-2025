from dataclasses import asdict

from flask import Flask, jsonify, request

from ...application.services import OrderService
from .dependency import get_order_repository

app = Flask(__name__)


@app.route("/orders", methods=["POST"])
def create_order():
    order_service = OrderService(repository=get_order_repository())

    data = request.get_json()
    customer_name = data.get("customer_name")
    items = data.get("items", [])

    order = order_service.create_order(customer_name=customer_name, items=items)

    return jsonify({**asdict(order), "total": order.total()}), 201


@app.route("/orders", methods=["GET"])
def list_orders():
    order_service = OrderService(repository=get_order_repository())

    orders = order_service.list_orders()

    return jsonify([{**asdict(order), "total": order.total()} for order in orders])


def run():
    app.run(host="0.0.0.0", port=8000, debug=True)
