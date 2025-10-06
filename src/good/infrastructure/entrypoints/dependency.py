import os

from ...domain.ports import OrderRepository
from ..adapters.json_order_repository import JsonOrderRepository
from ..adapters.mysql_order_repository import MySQLOrderRepository


def get_order_repository() -> OrderRepository:
    repo_type = os.getenv("REPO", "json").lower()

    if repo_type == "mysql":
        return MySQLOrderRepository()
    else:
        return JsonOrderRepository()
