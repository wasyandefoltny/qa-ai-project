import logging
from http.server import ThreadingHTTPServer
from threading import Thread

import pytest

from qa_app.server import OrderHandler


@pytest.fixture
def api_url():
    server = ThreadingHTTPServer(("127.0.0.1", 0), OrderHandler)
    thread = Thread(target=server.serve_forever, daemon=True, kwargs={"poll_interval": 0.05})
    thread.start()
    logging.info("Local API started on port %s", server.server_port)
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)
