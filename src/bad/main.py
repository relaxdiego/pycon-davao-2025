import os
import sys

from .cli import create_cli
from .flask_app import create_app
from .mysql_repository import MySQLOrderRepository
from .repository import JSONOrderRepository


def get_repository():
    repo_type = os.getenv("REPO", "json").lower()

    if repo_type == "mysql":
        connection_string = os.getenv(
            "MYSQL_CONNECTION_STRING",
            "mysql+mysqlconnector://root:@localhost:3306/pycon_davao_2025",
        )
        return MySQLOrderRepository(connection_string)
    elif repo_type == "json":
        file_path = os.getenv("JSON_FILE_PATH", "orders.json")
        return JSONOrderRepository(file_path)
    else:
        raise ValueError(f"Unknown repository type: {repo_type}")


def main():
    entrypoint = os.getenv("ENTRYPOINT", "cli").lower()
    repository = get_repository()

    if entrypoint == "http":
        app = create_app(repository)
        host = os.getenv("FLASK_HOST", "0.0.0.0")
        port = int(os.getenv("FLASK_PORT", "5000"))
        app.run(host=host, port=port)
    elif entrypoint == "cli":
        cli = create_cli(repository)
        cli()
    else:
        print(f"Unknown entrypoint: {entrypoint}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
