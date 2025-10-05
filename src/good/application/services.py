from ..domain.entities import Order, OrderItem
from ..domain.ports import OrderRepository


class OrderService:
    def __init__(self, repository: OrderRepository):
        self.repository = repository

    def create_order(self, customer_name: str, items: list[dict]) -> Order:
        order = Order(customer_name=customer_name)

        for item_data in items:
            order.add_item(OrderItem(**item_data))

        self.repository.save_order(order)
        return order

    def list_orders(self) -> list[Order]:
        return self.repository.get_orders()
