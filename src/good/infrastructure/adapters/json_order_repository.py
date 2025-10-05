import json
from dataclasses import asdict
from pathlib import Path

from ...domain.entities import Order, OrderItem
from ...domain.ports import OrderRepository


class JsonOrderRepository(OrderRepository):
    def __init__(self, file_path: str = "orders.json"):
        self.file_path = Path(file_path)

    def save_order(self, order: Order) -> None:
        with open(self.file_path, "r") as f:
            orders = json.load(f)

        orders[order.id] = asdict(order)

        with open(self.file_path, "w") as f:
            json.dump(orders, f)

    def get_orders(self) -> list[Order]:
        if self.file_path.exists():
            with open(self.file_path, "r") as f:
                data = json.load(f)
                return [
                    Order(
                        id=order["id"],
                        customer_name=order["customer_name"],
                        items=[OrderItem(**item) for item in order["items"]],
                    )
                    for order in data.values()
                ]
        else:
            return []
