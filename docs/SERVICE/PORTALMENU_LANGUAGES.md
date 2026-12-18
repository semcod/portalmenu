---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "portalmenu-languages",
  "kind": "service",
  "version": 2,
  "title": "Portalmenu language packages and PortalHub API for existing projects",
  "status": "accepted",
  "owner": "semcod/portalmenu",
  "scope": "repository",
  "updated": "2026-12-18",
  "source_revision": "5f88cd07bec610a74b26e6e5afe7851d4bf42657",
  "priority": "P1",
  "evidence": [
    "github://semcod/portalmenu/src/portalmenu/cli.py",
    "github://semcod/portalmenu/src/portalmenu/middleware.py",
    "github://semcod/portalmenu/packages/node/index.js",
    "github://semcod/portalmenu/packages/php/src/PortalMenu.php",
    "https://personauth.com/api/v1/portal/menu"
  ]
}
---

# Portalmenu language packages and PortalHub API for existing projects

<!-- docs:section summary -->
## Cel i wynik

The Python, Node and PHP generators on `main` use the same immutable CDN revision of the PersonAuth widget.

<!-- docs:section details -->
## Zakres i rozwiązanie

Use the explicit widget URL when generating a snippet with an installed Python release.

```sh
portalmenu snippet --hub https://portalhub.example \
  --src 'https://cdn.jsdelivr.net/gh/semcod/portalmenu@d49223130ed9d5654fb084e72eeecbc2fea0efae/portalmenu.js'
```

The source distribution provides `portalmenu path`, `portalmenu serve` and the WSGI/ASGI middleware in `portalmenu.middleware`. The Node helper is in `packages/node` and accepts `snippet(hub, { src })`. The PHP helper is in `packages/php` and accepts `PortalMenu::snippet($hub, ['src' => $src])`.

The [PersonAuth menu endpoint](https://personauth.com/api/v1/portal/menu) serves `wellmanifest.portal/menu/v1`. PortalHub exposes the same catalog at `GET /api/portal/menu` and its host-specific inventory at `GET /api/menu`.

<!-- docs:section validation -->
## Weryfikacja

Python and Node tests and PHP syntax checks passed for the generators. All three default snippets on `main` reference the same CDN asset, whose contents match the reviewed widget.

<!-- docs:section risks -->
## Ryzyka i następny krok

The published PyPI release `0.1.7` still bundles the earlier widget and uses the earlier default script URL. The explicit URL above works with existing snippet generators. A new distribution release is needed for those changes to become package defaults.
