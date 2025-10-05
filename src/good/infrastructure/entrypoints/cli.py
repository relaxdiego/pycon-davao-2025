import click

from ...application.services import OrderService
from .dependency import get_order_repository


@click.group()
def app():
    pass


@app.command()
@click.option("--name", prompt="Customer name")
@click.option("--product", default="Durian", prompt="Product")
@click.option("--quantity", default=2, type=int)
@click.option("--price", default=1.5, type=float)
def create(name, product, quantity, price):
    order_service = OrderService(repository=get_order_repository())

    order = order_service.create_order(
        customer_name=name,
        items=[
            {
                "product_name": product,
                "quantity": quantity,
                "unit_price": price,
            },
        ],
    )

    click.echo(f"Order {order.id} saved, total: {order.total()}")


@app.command()
def list():
    order_service = OrderService(repository=get_order_repository())

    orders = order_service.list_orders()

    for o in orders:
        click.echo(f"Order {o.id}: {o.customer_name}, Total: {o.total()}")
