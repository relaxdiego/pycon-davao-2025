import mysql.connector
from mysql.connector.abstracts import MySQLConnectionAbstract
from mysql.connector.pooling import PooledMySQLConnection

from ...domain.entities import Order, OrderItem
from ...domain.ports import OrderRepository


class MySQLOrderRepository(OrderRepository):
    def __init__(
        self,
        host: str = "localhost",
        port: int = 3306,
        user: str = "root",
        password: str = "",
        database: str = "pycon_davao_2025",
    ):
        self.config = {
            "host": host,
            "port": port,
            "user": user,
            "password": password,
            "database": database,
        }

    def _get_connection(self) -> PooledMySQLConnection | MySQLConnectionAbstract:
        return mysql.connector.connect(**self.config)

    def save_order(self, order: Order) -> None:
        conn = self._get_connection()
        cursor = conn.cursor()

        try:
            # Insert or update order
            cursor.execute(
                """
                INSERT INTO orders (id, customer_name)
                VALUES (%s, %s)
                ON DUPLICATE KEY UPDATE customer_name = VALUES(customer_name)
                """,
                (order.id, order.customer_name),
            )

            # Delete existing items for this order (in case of update)
            cursor.execute(
                "DELETE FROM order_items WHERE order_id = %s",
                (order.id,),
            )

            # Insert order items
            for item in order.items:
                cursor.execute(
                    """
                    INSERT INTO order_items (order_id, product_name, quantity, unit_price)
                    VALUES (%s, %s, %s, %s)
                    """,
                    (order.id, item.product_name, item.quantity, item.unit_price),
                )

            conn.commit()
        finally:
            cursor.close()
            conn.close()

    def get_orders(self) -> list[Order]:
        conn = self._get_connection()
        cursor = conn.cursor(dictionary=True)

        try:
            # Get all orders
            cursor.execute("SELECT id, customer_name FROM orders")
            order_rows = cursor.fetchall()

            orders = []
            for order_row in order_rows:
                # Get items for each order
                cursor.execute(
                    """
                    SELECT product_name, quantity, unit_price
                    FROM order_items
                    WHERE order_id = %s
                    """,
                    (order_row["id"],),  # type: ignore
                )
                item_rows = cursor.fetchall()

                items = [
                    OrderItem(
                        product_name=item["product_name"],  # type: ignore
                        quantity=item["quantity"],  # type: ignore
                        unit_price=item["unit_price"],  # type: ignore
                    )
                    for item in item_rows
                ]

                orders.append(
                    Order(
                        id=order_row["id"],  # type: ignore
                        customer_name=order_row["customer_name"],  # type: ignore
                        items=items,
                    )
                )

            return orders
        finally:
            cursor.close()
            conn.close()
