"""portalmenu - embeddable menu for PortalHub (HTML, JS, Node, Python, PHP)."""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version
from html import escape
from pathlib import Path

try:
    __version__ = version("portalmenu")
except PackageNotFoundError:
    __version__ = (Path(__file__).resolve().parents[2] / "VERSION").read_text(encoding="utf-8").strip()

CDN = "https://cdn.jsdelivr.net/gh/semcod/portalmenu@d49223130ed9d5654fb084e72eeecbc2fea0efae/portalmenu.js"


def asset_path() -> Path:
    return Path(__file__).with_name("assets") / "portalmenu.js"


def snippet(hub: str, *, src: str = CDN, position: str = "bottom-right",
            theme: str = "dark", title: str = "Portale", inline: bool = False,
            kinds: str | None = None, menu_path: str | None = None) -> str:
    if menu_path is not None and src == CDN:
        src = "/portalmenu.js"
    attrs = [
        f'src="{src}"',
        f'data-portalmenu-hub="{hub}"',
        f'data-position="{position}"',
        f'data-theme="{theme}"',
        f'data-title="{title}"',
    ]
    if inline:
        attrs.append('data-inline="1"')
    if kinds:
        attrs.append(f'data-kinds="{kinds}"')
    if menu_path is not None:
        attrs.append(f'data-menu-path="{escape(menu_path, quote=True)}"')
    return "<script " + " ".join(attrs) + " defer></script>"


def inject_html(html: str, hub: str, **kwargs) -> str:
    tag = snippet(hub, **kwargs)
    if "</body>" in html:
        return html.replace("</body>", tag + "</body>", 1)
    return html + tag
