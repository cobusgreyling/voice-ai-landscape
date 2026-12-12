import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

import pytest

from landscape import http


class _Handler(BaseHTTPRequestHandler):
    hits: dict[str, int] = {}

    def do_GET(self):  # noqa: N802 (stdlib naming)
        n = self.hits[self.path] = self.hits.get(self.path, 0) + 1
        if self.path == "/ok":
            body = b"hello"
        elif self.path == "/flaky" and n < 3:
            self.send_response(503)
            self.end_headers()
            return
        elif self.path == "/flaky":
            body = b"recovered"
        elif self.path == "/limited" and n == 1:
            self.send_response(429)
            self.send_header("Retry-After", "7")
            self.end_headers()
            return
        elif self.path == "/limited":
            body = b"after wait"
        elif self.path == "/big":
            body = b"x" * 5000
        else:
            self.send_response(404)
            self.end_headers()
            return
        self.send_response(200)
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


@pytest.fixture()
def server(monkeypatch):
    _Handler.hits = {}
    srv = HTTPServer(("127.0.0.1", 0), _Handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    delays: list[float] = []
    monkeypatch.setattr(http, "_sleep", delays.append)
    yield f"http://127.0.0.1:{srv.server_port}", delays
    srv.shutdown()


def test_success(server):
    base, _ = server
    assert http.fetch(base + "/ok") == b"hello"


def test_retries_transient_errors_with_backoff(server):
    base, delays = server
    assert http.fetch(base + "/flaky") == b"recovered"
    assert _Handler.hits["/flaky"] == 3
    assert delays == [1.5, 3.0]


def test_honours_retry_after(server):
    base, delays = server
    assert http.fetch(base + "/limited") == b"after wait"
    assert delays == [7.0]


def test_client_errors_are_not_retried(server):
    base, delays = server
    with pytest.raises(http.FetchError) as err:
        http.fetch(base + "/missing")
    assert err.value.status == 404
    assert _Handler.hits["/missing"] == 1 and delays == []


def test_max_bytes_caps_the_download(server):
    base, _ = server
    assert len(http.fetch(base + "/big", max_bytes=100)) == 100


def test_connection_failure_raises_fetch_error(monkeypatch):
    monkeypatch.setattr(http, "_sleep", lambda s: None)
    with pytest.raises(http.FetchError):
        http.fetch("http://127.0.0.1:9/never", retries=1, timeout=2)


def test_retry_delay_is_capped():
    assert http._retry_delay(0, None) == 1.5
    assert http._retry_delay(10, None) == 12.0
    assert http._retry_delay(0, "999") == http.MAX_RETRY_AFTER
    assert http._retry_delay(1, "soon") == 3.0
