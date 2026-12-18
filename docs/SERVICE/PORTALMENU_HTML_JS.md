---
{
  "schema": "wellmanifest.docs/document/v2",
  "id": "portalmenu-html-js",
  "kind": "service",
  "version": 2,
  "title": "Portalmenu HTML/JS injection contract",
  "status": "accepted",
  "owner": "semcod/portalmenu",
  "scope": "repository",
  "updated": "2026-12-18",
  "source_revision": "5f88cd07bec610a74b26e6e5afe7851d4bf42657",
  "priority": "P1",
  "evidence": [
    "github://semcod/portalmenu/portalmenu.js",
    "github://semcod/portalmenu/src/portalmenu/__init__.py",
    "github://semcod/portalmenu/tests/test_portalmenu.py",
    "https://personauth.com/api/v1/portal/menu"
  ]
}
---

# Portalmenu HTML/JS injection contract

<!-- docs:section summary -->
## Cel i wynik

Use one script to show the public PersonAuth portal catalog in an existing HTML page. The floating, inline and header variants use the same portal names, links and order.

<!-- docs:section details -->
## Zakres i rozwiązanie

```html
<script src="https://cdn.jsdelivr.net/gh/semcod/portalmenu@d49223130ed9d5654fb084e72eeecbc2fea0efae/portalmenu.js"
        data-portalmenu defer></script>
```

Add `data-inline="1"` for an inline menu and `data-layout="header"` for a horizontal header. Set `data-title` to change the navigation label. The script also recognizes the existing `data-portalmenu-hub` marker.

Use the custom element when its location in the page matters.

```html
<portal-menu inline data-layout="header" data-title="Portale"></portal-menu>
<script src="https://cdn.jsdelivr.net/gh/semcod/portalmenu@d49223130ed9d5654fb084e72eeecbc2fea0efae/portalmenu.js" defer></script>
```

The widget fetches [the public PersonAuth menu](https://personauth.com/api/v1/portal/menu) with credentials omitted.

<!-- docs:section validation -->
## Weryfikacja

The CDN asset matches the reviewed script byte-for-byte. The live browser check matched the ordered entries shown by the CDN embed, PersonAuth and PortalHub.

<!-- docs:section risks -->
## Ryzyka i następny krok

Content Security Policy must allow the script origin and connections to `https://personauth.com`. An unavailable catalog produces an in-menu status message. Existing embeds keep the script revision in their `src` attribute.
