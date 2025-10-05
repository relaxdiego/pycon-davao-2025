import uuid
from dataclasses import dataclass, field


@dataclass
class OrderItem:
    product_name: str
    quantity: int
    unit_price: float

    def total(self) -> float:
        return self.quantity * self.unit_price


@dataclass
class Order:
    customer_name: str
    items: list[OrderItem] = field(default_factory=list)
    id: str = field(default_factory=lambda: str(uuid.uuid4()))

    def add_item(self, item: OrderItem) -> None:
        self.items.append(item)

    def total(self) -> float:
        return sum(item.total() for item in self.items)
