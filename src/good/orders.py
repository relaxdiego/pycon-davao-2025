import os

from .infrastructure.entrypoints.cli import app as cli_app
from .infrastructure.entrypoints.http import run as http_app

if __name__ == "__main__":
    entrypoint = os.getenv("ENTRYPOINT", "cli").lower()

    if entrypoint == "http":
        http_app()
    else:
        cli_app()
