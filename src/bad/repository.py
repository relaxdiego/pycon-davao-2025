import json
from abc import ABC, abstractmethod
from pathlib import Path

from .orders import Order, OrderItem


class OrderRepository(ABC):
    @abstractmethod
    def save(self, order: Order) -> None:
        pass

    @abstractmethod
    def get_all(self) -> list[Order]:
        pass

    @abstractmethod
    def get_by_id(self, order_id: str) -> Order | None:
        pass


class JSONOrderRepository(OrderRepository):
    def __init__(self, file_path: str = "orders.json"):
        self.file_path = Path(file_path)

    def save(self, order: Order) -> None:
        orders = {}

        if self.file_path.exists():
            with open(self.file_path, "r") as f:
                orders = json.load(f)

        orders[order.id] = {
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
        }

        with open(self.file_path, "w") as f:
            json.dump(orders, f, indent=2)

    def get_all(self) -> list[Order]:
        if not self.file_path.exists():
            return []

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

    def get_by_id(self, order_id: str) -> Order | None:
        if not self.file_path.exists():
            return None

        with open(self.file_path, "r") as f:
            data = json.load(f)
            order_data = data.get(order_id)

            if not order_data:
                return None

            return Order(
                id=order_data["id"],
                customer_name=order_data["customer_name"],
                items=[OrderItem(**item) for item in order_data["items"]],
            )
