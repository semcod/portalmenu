"""WSGI and ASGI middleware that injects the portalmenu script into HTML."""

from __future__ import annotations

from . import snippet


def _inject(body: bytes, tag: str) -> bytes:
    marker = b"</body>"
    return body.replace(marker, tag.encode() + marker, 1) if marker in body else body + tag.encode()


class PortalMenuMiddleware:
    """WSGI: Flask, Django, Pyramid, Bottle."""

    def __init__(self, app, hub: str, **options):
        self.app = app
        self.tag = snippet(hub, **options)

    def __call__(self, environ, start_response):
        status_headers: dict = {}

        def capture(status, headers, exc_info=None):
            status_headers["status"] = status
            status_headers["headers"] = list(headers)
            return lambda data: None

        body = b"".join(self.app(environ, capture))
        headers = [(k, v) for k, v in status_headers["headers"] if k.lower() != "content-length"]
        ctype = dict((k.lower(), v) for k, v in headers).get("content-type", "")
        if "text/html" in ctype:
            body = _inject(body, self.tag)
        headers.append(("Content-Length", str(len(body))))
        start_response(status_headers["status"], headers)
        return [body]


class PortalMenuASGIMiddleware:
    """ASGI: FastAPI, Starlette, Quart."""

    def __init__(self, app, hub: str, **options):
        self.app = app
        self.tag = snippet(hub, **options)

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        start: dict = {}
        chunks: list[dict] = []

        async def capture(message):
            if message["type"] == "http.response.start":
                start.update(message)
            elif message["type"] == "http.response.body":
                chunks.append(message)

        await self.app(scope, receive, capture)
        headers = [(k, v) for k, v in start.get("headers", []) if k.lower() != b"content-length"]
        ctype = dict((k.lower(), v) for k, v in headers).get(b"content-type", b"").decode("latin1")
        body = b"".join(chunk.get("body", b"") for chunk in chunks)
        if "text/html" in ctype:
            body = _inject(body, self.tag)
        headers.append((b"content-length", str(len(body)).encode()))
        start["headers"] = headers
        await send(start)
        await send({"type": "http.response.body", "body": body, "more_body": False})
