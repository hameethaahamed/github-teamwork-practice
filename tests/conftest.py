import threading

import pytest
from werkzeug.serving import make_server

from app import create_app


@pytest.fixture
def app_url():
    server = make_server("127.0.0.1", 0, create_app())
    thread = threading.Thread(target=server.serve_forever)
    thread.start()
    yield f"http://127.0.0.1:{server.server_port}"
    server.shutdown()
    thread.join()