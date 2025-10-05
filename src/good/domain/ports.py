from abc import ABC, abstractmethod
from typing import List

from .entities import Order


class OrderRepository(ABC):
    @abstractmethod
    def save_order(self, order: Order) -> None: ...

    @abstractmethod
    def get_orders(self) -> List[Order]: ...
