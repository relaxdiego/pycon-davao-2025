import click

from .orders import Order, OrderItem
from .repository import OrderRepository


def create_cli(repository: OrderRepository):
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

        repository.save(order)
        click.echo(f"Order {order.id} saved, total: {order.total()}")

    @cli.command()
    def list():
        orders = repository.get_all()
        if orders:
            for o in orders:
                click.echo(f"Order {o.id}: {o.customer_name}, Total: {o.total()}")

    return cli
