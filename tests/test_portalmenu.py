import asyncio
from pathlib import Path

import portalmenu
from portalmenu import asset_path, inject_html, snippet
from portalmenu.middleware import PortalMenuASGIMiddleware, PortalMenuMiddleware


def test_asset_exists():
    assert asset_path().is_file()
    assert "portal-menu" in asset_path().read_text(encoding="utf-8")


def test_all_distributions_ship_the_same_personauth_widget():
    root = Path(__file__).resolve().parents[1]
    asset = asset_path().read_bytes()
    assert asset == (root / "portalmenu.js").read_bytes()
    assert asset == (root / "packages/node/portalmenu.js").read_bytes()
    assert b"https://personauth.com/api/v1/portal/menu" in asset


def test_snippet_has_hub_and_attributes():
    tag = snippet("http://192.168.188.212:18880", inline=True)
    assert 'data-portalmenu-hub="http://192.168.188.212:18880"' in tag
    assert 'data-inline="1"' in tag
    assert tag.startswith("<script") and tag.endswith("</script>")


def test_inject_before_body():
    out = inject_html("<html><body>hi</body></html>", "http://hub:18880")
    assert out.index("data-portalmenu-hub") < out.index("</body>")


def test_same_origin_snippet_defaults_to_the_local_asset():
    tag = snippet("https://hub.example", menu_path='/menu?title="hello"&page=1')
    assert 'src="/portalmenu.js"' in tag
    assert 'data-menu-path="/menu?title=&quot;hello&quot;&amp;page=1"' in tag
    assert 'src="/widget.js"' in snippet("https://hub.example", src="/widget.js", menu_path="/menu")


def test_wsgi_middleware_injects_html():
    def app(environ, start_response):
        start_response("200 OK", [("Content-Type", "text/html; charset=utf-8")])
        return [b"<html><body>x</body></html>"]

    captured = {}
    def start_response(status, headers):
        captured["status"] = status
        captured["headers"] = headers

    body = b"".join(PortalMenuMiddleware(app, "http://hub:18880")({}, start_response))
    assert b"data-portalmenu-hub" in body
    assert captured["status"] == "200 OK"


def test_asgi_middleware_injects_html():
    async def app(scope, receive, send):
        await send({"type": "http.response.start", "status": 200,
                    "headers": [(b"content-type", b"text/html")]})
        await send({"type": "http.response.body", "body": b"<html><body>x</body></html>"})

    sent = []
    async def send(message): sent.append(message)
    async def receive(): return {"type": "http.request"}

    asyncio.run(PortalMenuASGIMiddleware(app, "http://hub:18880")({"type": "http"}, receive, send))
    body = b"".join(m.get("body", b"") for m in sent if m["type"] == "http.response.body")
    assert b"data-portalmenu-hub" in body
