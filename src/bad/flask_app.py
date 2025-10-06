from flask import Flask, jsonify, request

from .orders import Order, OrderItem
from .repository import OrderRepository


def create_app(repository: OrderRepository) -> Flask:
    app = Flask(__name__)

    @app.route("/orders", methods=["POST"])
    def create_order():
        data = request.get_json()

        if not data or "customer_name" not in data:
            return jsonify({"error": "customer_name is required"}), 400

        order = Order(customer_name=data["customer_name"])

        if "items" in data:
            for item_data in data["items"]:
                if not all(
                    k in item_data for k in ["product_name", "quantity", "unit_price"]
                ):
                    return jsonify({"error": "Invalid item format"}), 400

                item = OrderItem(
                    product_name=item_data["product_name"],
                    quantity=item_data["quantity"],
                    unit_price=item_data["unit_price"],
                )
                order.add_item(item)

        repository.save(order)

        return (
            jsonify(
                {
                    "id": order.id,
                    "customer_name": order.customer_name,
                    "items": [
                        {
                            "product_name": item.product_name,
                            "quantity": item.quantity,
                            "unit_price": item.unit_price,
                        }
                        for item in order.items
                    ],
                    "total": order.total(),
                }
            ),
            201,
        )

    @app.route("/orders", methods=["GET"])
    def get_orders():
        orders = repository.get_all()
        return jsonify(
            [
                {
                    "id": order.id,
                    "customer_name": order.customer_name,
                    "items": [
                        {
                            "product_name": item.product_name,
                            "quantity": item.quantity,
                            "unit_price": item.unit_price,
                        }
                        for item in order.items
                    ],
                    "total": order.total(),
                }
                for order in orders
            ]
        )

    @app.route("/orders/<order_id>", methods=["GET"])
    def get_order(order_id):
        order = repository.get_by_id(order_id)
        if not order:
            return jsonify({"error": "Order not found"}), 404

        return jsonify(
            {
                "id": order.id,
                "customer_name": order.customer_name,
                "items": [
                    {
                        "product_name": item.product_name,
                        "quantity": item.quantity,
                        "unit_price": item.unit_price,
                    }
                    for item in order.items
                ],
                "total": order.total(),
            }
        )

    return app
