---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "portalmenu-languages",
  "kind": "service",
  "version": 1,
  "title": "Portalmenu language packages and PortalHub API for existing projects",
  "status": "accepted",
  "owner": "semcod/portalmenu",
  "scope": "repository",
  "updated": "2026-12-11",
  "source_revision": "cc628dfa3efdf9e9ea30210b03abfe9e2ce0cd5d",
  "priority": "P1",
  "evidence": ["src/portalmenu/cli.py", "src/portalmenu/middleware.py", "packages/node/index.js", "packages/php/src/PortalMenu.php"]
}
---

# Portalmenu language packages and PortalHub API for existing projects

<!-- docs:section summary -->
## Cel i wynik

The same menu is available as a Python package (CLI + WSGI/ASGI), Node helper and PHP helper, all generating the same injection contract.

<!-- docs:section details -->
## Zakres i rozwiązanie

Python:
```bash
pip install portalmenu
portalmenu snippet --hub http://192.168.188.212:18880
portalmenu inject index.html --hub http://192.168.188.212:18880 --write
portalmenu serve --hub http://192.168.188.212:18880
```
`from portalmenu.middleware import PortalMenuMiddleware` (Flask/Django WSGI) or `PortalMenuASGIMiddleware` (FastAPI/Starlette) injects before `</body>` for `text/html` responses.

Node: `const { snippet, injectHtml } = require('portalmenu')` from `packages/node` (npm publish pending `npm login`). PHP: `Semcod\PortalMenu\PortalMenu::snippet()/inject()` from `packages/php` (`composer.json`, Packagist submission pending).

API contract: `GET <hub>/api/menu` → `portahub.menu/v1`, read-only CORS; `GET /api/state` full snapshot; VM control `POST /api/vms/action` is an API-side feature of PortalHub, loopback/token gated and limited to actions willmux offers.

<!-- docs:section validation -->
## Weryfikacja

Python tests 5/5, Node `node --test` and PHP `php -l` pass; PyPI `portalmenu` 0.1.1 installs; repository package test hooks run in `goal -a`.

<!-- docs:section risks -->
## Ryzyka i następny krok

npm and Packagist publications require external credentials (`npm login`, Packagist submission); the source packages are ready. The widget depends on PortalHub CORS. Next: publish a patch release with the CLI `--version` fix (currently prints 0.1.0).
