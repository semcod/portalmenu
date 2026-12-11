# portalmenu

Embeddable menu for **PortalHub**: add it as a dependency to any HTML, JavaScript,
Node.js, Python or PHP app and render a menu of the other portals, with VMs and
host health, without building your own navigation.

The widget fetches `GET <hub>/api/menu` (CORS, read-only) from PortalHub and
renders a floating button/drawer or an inline list.

## Quick start (HTML)

```html
<script src="https://cdn.jsdelivr.net/gh/semcod/portalmenu@v0.1.0/portalmenu.js"
        data-portalmenu-hub="http://192.168.188.212:18880" defer></script>
```

Options: `data-position` (`bottom-right`), `data-theme` (`dark`), `data-title`,
`data-inline="1"`, `data-kinds="ui,api,ctl"`.

## Python

```bash
pip install portalmenu
portalmenu snippet --hub http://192.168.188.212:18880
portalmenu inject index.html --hub http://192.168.188.212:18880 --write
portalmenu path   # bundled widget file
portalmenu serve  # local asset server
```

Flask (WSGI):

```python
from flask import Flask
from portalmenu.middleware import PortalMenuMiddleware
app = Flask(__name__)
app.wsgi_app = PortalMenuMiddleware(app.wsgi_app, "http://192.168.188.212:18880")
```

FastAPI/Starlette (ASGI):

```python
from portalmenu.middleware import PortalMenuASGIMiddleware
app = PortalMenuASGIMiddleware(app, "http://192.168.188.212:18880")
```

## Node.js

```bash
npm install portalmenu axios?  # package is dependency-free
```

```js
const { injectHtml } = require('portalmenu');
app.get('/', (req, res) => res.send(injectHtml('<html><body>hi</body></html>', 'http://192.168.188.212:18880')));
```

## PHP

```php
use Semcod\PortalMenu\PortalMenu;
echo PortalMenu::inject($html, 'http://192.168.188.212:18880');
```

## How it works

1. PortalHub discovers local portals and exposes `GET /api/menu` with CORS.
2. `portalmenu.js` picks a reachable URL (localhost vs LAN) for each portal.
3. The menu groups UI/API/control entries and shows VM count and host health.

Security: `/api/menu` is read-only; control actions stay in PortalHub and are
loopback/token gated. The widget never sends credentials.

## Development

```bash
python -m pytest -q
python -m build
goal -a -y
```
