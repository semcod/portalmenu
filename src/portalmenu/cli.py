"""CLI: print or inject the portalmenu snippet, serve the bundled asset."""

from __future__ import annotations

from . import __version__ as _package_version

import argparse
import functools
import http.server
import sys
from pathlib import Path

from . import asset_path, inject_html, snippet


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="portalmenu")
    parser.add_argument("--version", action="version", version=f"portalmenu {_package_version}")
    sub = parser.add_subparsers(dest="command")
    one = sub.add_parser("snippet", help="print one script tag")
    one.add_argument("--hub", required=True)
    one.add_argument("--src")
    one.add_argument("--menu-path", help="same-origin public menu path")
    one.add_argument("--position", default="bottom-right")
    one.add_argument("--theme", default="dark")
    one.add_argument("--title", default="Portale")
    one.add_argument("--inline", action="store_true")
    inj = sub.add_parser("inject", help="inject the tag into an HTML file")
    inj.add_argument("file", type=Path)
    inj.add_argument("--hub", required=True)
    inj.add_argument("--src")
    inj.add_argument("--menu-path", help="same-origin public menu path")
    inj.add_argument("--write", action="store_true")
    srv = sub.add_parser("serve", help="serve the bundled widget and a demo page")
    srv.add_argument("--host", default="127.0.0.1")
    srv.add_argument("--port", type=int, default=18990)
    srv.add_argument("--hub", default="http://127.0.0.1:18880")
    sub.add_parser("path", help="print the bundled widget path")
    args = parser.parse_args(argv)
    if args.command == "snippet":
        kwargs = {k: getattr(args, k) for k in ("position", "theme", "title")}
        if args.src:
            kwargs["src"] = args.src
        print(snippet(args.hub, inline=args.inline, menu_path=args.menu_path, **kwargs))
        return 0
    if args.command == "inject":
        html = args.file.read_text(encoding="utf-8")
        options = {"src": args.src} if args.src else {}
        out = inject_html(html, args.hub, menu_path=args.menu_path, **options)
        if args.write:
            args.file.write_text(out, encoding="utf-8")
        else:
            sys.stdout.write(out)
        return 0
    if args.command == "path":
        print(asset_path())
        return 0
    if args.command == "serve":
        root = asset_path().parent
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(root))
        print(f"portalmenu assets on http://{args.host}:{args.port}/portalmenu.js")
        http.server.ThreadingHTTPServer((args.host, args.port), handler).serve_forever()
        return 0
    parser.error("choose snippet, inject, serve or path")
    return 2
