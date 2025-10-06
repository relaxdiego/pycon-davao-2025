from sqlalchemy import Column, Float, ForeignKey, Integer, String, create_engine
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

from .orders import Order, OrderItem
from .repository import OrderRepository

Base = declarative_base()


class OrderModel(Base):
    __tablename__ = "orders"

    id = Column(String(36), primary_key=True)
    customer_name = Column(String(255), nullable=False)
    items = relationship(
        "OrderItemModel", back_populates="order", cascade="all, delete-orphan"
    )


class OrderItemModel(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True, autoincrement=True)
    order_id = Column(String(36), ForeignKey("orders.id"), nullable=False)
    product_name = Column(String(255), nullable=False)
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Float, nullable=False)

    order = relationship("OrderModel", back_populates="items")


class MySQLOrderRepository(OrderRepository):
    def __init__(self, connection_string: str):
        self.engine = create_engine(connection_string)
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)

    def save(self, order: Order) -> None:
        session = self.Session()
        try:
            existing = session.query(OrderModel).filter_by(id=order.id).first()
            if existing:
                session.delete(existing)
                session.flush()

            order_model = OrderModel(
                id=order.id,
                customer_name=order.customer_name,
                items=[
                    OrderItemModel(
                        product_name=item.product_name,
                        quantity=item.quantity,
                        unit_price=item.unit_price,
                    )
                    for item in order.items
                ],
            )
            session.add(order_model)
            session.commit()
        finally:
            session.close()

    def get_all(self) -> list[Order]:
        session = self.Session()
        try:
            order_models = session.query(OrderModel).all()
            return [
                Order(
                    id=om.id,
                    customer_name=om.customer_name,
                    items=[
                        OrderItem(
                            product_name=item.product_name,
                            quantity=item.quantity,
                            unit_price=item.unit_price,
                        )
                        for item in om.items
                    ],
                )
                for om in order_models
            ]
        finally:
            session.close()

    def get_by_id(self, order_id: str) -> Order | None:
        session = self.Session()
        try:
            order_model = session.query(OrderModel).filter_by(id=order_id).first()
            if not order_model:
                return None

            return Order(
                id=order_model.id,
                customer_name=order_model.customer_name,
                items=[
                    OrderItem(
                        product_name=item.product_name,
                        quantity=item.quantity,
                        unit_price=item.unit_price,
                    )
                    for item in order_model.items
                ],
            )
        finally:
            session.close()
