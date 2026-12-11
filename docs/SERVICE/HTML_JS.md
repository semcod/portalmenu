---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "portalmenu-html-js",
  "kind": "service",
  "version": 1,
  "title": "Portalmenu HTML/JS injection contract",
  "status": "accepted",
  "owner": "semcod/portalmenu",
  "scope": "repository",
  "updated": "2026-12-11",
  "source_revision": "cc628dfa3efdf9e9ea30210b03abfe9e2ce0cd5d",
  "priority": "P1",
  "evidence": ["portalmenu.js", "src/portalmenu/__init__.py", "tests/test_portalmenu.py"]
}
---

# Portalmenu HTML/JS injection contract

<!-- docs:section summary -->
## Cel i wynik

Any existing HTML or JS project can add one script tag and render a menu of all PortalHub entries and VMs without owning navigation code.

<!-- docs:section details -->
## Zakres i rozwiązanie

```html
<script src="https://cdn.jsdelivr.net/gh/semcod/portalmenu@v0.1.1/portalmenu.js"
        data-portalmenu-hub="http://192.168.188.212:18880"
        data-position="bottom-right" data-theme="dark" data-title="Portale"
        data-kinds="ui,api" defer></script>
```
The script registers `<portal-menu>` and auto-creates it from `data-portalmenu-hub`. Programmatic use:
```js
const el = document.createElement('portal-menu');
el.setAttribute('data-portalmenu-hub', 'http://127.0.0.1:18880');
document.body.appendChild(el);
```
The widget fetches `GET <hub>/api/menu` (CORS `*`, read-only), chooses localhost vs LAN links for the viewer, groups UI/API/control, shows VM count/pressure and host health, and never sends credentials. Use `data-inline="1"` for an inline list instead of the floating drawer.

<!-- docs:section validation -->
## Weryfikacja

CDN tags `v0.1.0` and `v0.1.1` return 200; `portalmenu snippet/inject` tests and `asset_path()` pass; live `/api/menu` returns `portahub.menu/v1` with 76 portals and 38 VMs.

<!-- docs:section risks -->
## Ryzyka i następny krok

If PortalHub is unreachable the widget renders a connection notice; cross-origin access requires the hub `/api/menu` CORS contract (portalhub ≥ 0.2.0). CSP must allow the script source and `connect-src` to the hub. Next: optional shadow-DOM theming tokens.
