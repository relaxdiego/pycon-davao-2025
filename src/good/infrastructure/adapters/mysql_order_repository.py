from sqlalchemy import Float, ForeignKey, Integer, String, create_engine
from sqlalchemy.orm import (
    Mapped,
    declarative_base,
    mapped_column,
    relationship,
    sessionmaker,
)

from ...domain.entities import Order, OrderItem
from ...domain.ports import OrderRepository

Base = declarative_base()


class OrderModel(Base):
    __tablename__ = "orders"

    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    customer_name: Mapped[str] = mapped_column(String(255))

    items: Mapped[list["OrderItemModel"]] = relationship(back_populates="order")


class OrderItemModel(Base):
    __tablename__ = "order_items"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    order_id: Mapped[str] = mapped_column(String(36), ForeignKey("orders.id"))
    product_name: Mapped[str] = mapped_column(String(255))
    quantity: Mapped[int] = mapped_column(Integer)
    unit_price: Mapped[float] = mapped_column(Float)

    order: Mapped["OrderModel"] = relationship(back_populates="items")


class MySQLOrderRepository(OrderRepository):
    def __init__(
        self,
        connection_string: str = "mysql+mysqlconnector://root:@localhost:3306/pycon_davao_2025",
    ):
        self.engine = create_engine(connection_string)
        self.Session = sessionmaker(bind=self.engine)

    def save_order(self, order: Order) -> None:
        session = self.Session()
        try:
            order_model = OrderModel(id=order.id, customer_name=order.customer_name)
            session.merge(order_model)
            session.flush()  # Ensure order is saved before items

            for item in order.items:
                order_item_model = OrderItemModel(
                    order_id=order.id,
                    product_name=item.product_name,
                    quantity=item.quantity,
                    unit_price=item.unit_price,
                )
                session.merge(order_item_model)

            session.commit()
        finally:
            session.close()

    def get_orders(self) -> list[Order]:
        session = self.Session()
        try:
            order_models = session.query(OrderModel).all()

            return [
                Order(
                    id=model.id,
                    customer_name=model.customer_name,
                    items=[
                        OrderItem(
                            product_name=item.product_name,
                            quantity=item.quantity,
                            unit_price=item.unit_price,
                        )
                        for item in model.items
                    ],
                )
                for model in order_models
            ]
        finally:
            session.close()
