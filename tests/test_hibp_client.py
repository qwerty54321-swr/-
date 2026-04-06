import asyncio
import sys
import types

from utils.hibp import HIBPClient


class FakeResponse:
    def __init__(self, status_code, payload=None):
        self.status_code = status_code
        self._payload = payload or []

    def json(self):
        return self._payload

    def raise_for_status(self):
        if self.status_code >= 400 and self.status_code != 404:
            raise RuntimeError("http error")


class FakeClient:
    def __init__(self, response):
        self.response = response

    async def __aenter__(self):
        return self

    async def __aexit__(self, *args):
        return False

    async def get(self, *args, **kwargs):
        return self.response


def _set_httpx(monkeypatch, response):
    fake = types.SimpleNamespace(AsyncClient=lambda timeout: FakeClient(response))
    monkeypatch.setitem(sys.modules, "httpx", fake)


def test_hibp_client_404(monkeypatch):
    _set_httpx(monkeypatch, FakeResponse(404))
    c = HIBPClient(api_key="x")
    r = asyncio.run(c.check_account("a@b.com"))
    assert r.breaches == []


def test_hibp_client_success(monkeypatch):
    payload = [{"Name": "Adobe"}]
    _set_httpx(monkeypatch, FakeResponse(200, payload))
    c = HIBPClient(api_key="x")
    r = asyncio.run(c.check_account("a@b.com"))
    assert r.breaches[0]["Name"] == "Adobe"
