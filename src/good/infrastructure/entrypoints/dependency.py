from ...domain.ports import OrderRepository
from ..adapters.json_order_repository import JsonOrderRepository


def get_order_repository() -> OrderRepository:
    return JsonOrderRepository()
