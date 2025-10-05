import json
import uuid
from dataclasses import asdict, dataclass, field
from pathlib import Path

import click

#
# Domain Entities
#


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


#
# Data persistence
#


def save_to_json(order):
    orders = {}

    file_path = Path("orders.json")
    if file_path.exists():
        with open(file_path, "r") as f:
            orders = json.load(f)

    orders[order.id] = asdict(order)
    with open(file_path, "w") as f:
        json.dump(orders, f)


def load_orders():
    file_path = Path("orders.json")
    if file_path.exists():
        with open(file_path, "r") as f:
            data = json.load(f)
            return [
                Order(
                    id=order["id"],
                    customer_name=order["customer_name"],
                    items=[OrderItem(**item) for item in order["items"]],
                )
                for order in data.values()
            ]


#
# CLI entrypoint
#


@click.group()
def cli():
    pass


@cli.command()
@click.option("--name", prompt="Customer name")
@click.option("--product", default="Durian", prompt="Product")
@click.option("--quantity", default=2, type=int)
@click.option("--price", default=1.5, type=float)
def create(name, product, quantity, price):
    order = Order(name)
    item = OrderItem(product, quantity, price)
    order.add_item(item)

    save_to_json(order)
    click.echo(f"Order {order.id} saved, total: {order.total()}")


@cli.command()
def list():
    orders = load_orders()
    if orders:
        for o in orders:
            click.echo(f"Order {o.id}: {o.customer_name}, Total: {o.total()}")


if __name__ == "__main__":
    cli()
