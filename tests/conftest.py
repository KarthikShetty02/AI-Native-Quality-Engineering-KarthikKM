import os
import socket
import threading
from http.server import HTTPServer

import pytest

from mock_app.server import Handler

HOST, PORT = "127.0.0.1", 8000


def _port_in_use(host, port):
    with socket.socket() as s:
        s.settimeout(0.5)
        return s.connect_ex((host, port)) == 0


@pytest.fixture(scope="session", autouse=True)
def mock_server():
    """Start the synthetic mock API automatically unless one is already running."""
    if os.getenv("BASE_URL") or _port_in_use(HOST, PORT):
        yield
        return
    server = HTTPServer((HOST, PORT), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield
    server.shutdown()


@pytest.fixture(scope="session")
def base_url():
    return os.getenv("BASE_URL", f"http://{HOST}:{PORT}")
