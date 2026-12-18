# portalmenu


## AI Cost Tracking

![PyPI](https://img.shields.io/badge/pypi-costs-blue) ![Version](https://img.shields.io/badge/version-0.1.7-blue) ![Python](https://img.shields.io/badge/python-3.9+-blue) ![License](https://img.shields.io/badge/license-Apache--2.0-green)
![AI Cost](https://img.shields.io/badge/AI%20Cost-$0.05-orange) ![Human Time](https://img.shields.io/badge/Human%20Time-3.6h-blue) ![Model](https://img.shields.io/badge/Model-openrouter%2Fqwen%2Fqwen3--coder--next-lightgrey)

- 🤖 **LLM usage:** $0.0540 (9 commits)
- 👤 **Human dev:** ~$356 (3.6h @ $100/h, 30min dedup)

Generated on 2026-12-11 using [openrouter/qwen/qwen3-coder-next](https://openrouter.ai/qwen/qwen3-coder-next)

---

Embed the shared **PersonAuth** portal menu in HTML, JavaScript, Node.js, Python
or PHP. The same ordered links appear in the floating drawer, inline list and
header. The widget reads the public menu without sending credentials.

## Quick start (HTML)

```html
<script src="https://cdn.jsdelivr.net/gh/semcod/portalmenu@d49223130ed9d5654fb084e72eeecbc2fea0efae/portalmenu.js"
        data-portalmenu defer></script>
```

Set `data-inline="1"` to show the menu in the page or add
`data-layout="header"` for a horizontal header. Use `data-title` to change the
navigation label. If your site uses a Content Security Policy, allow
`cdn.jsdelivr.net` for the script and `https://personauth.com` for connections.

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
npm install portalmenu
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

## Menu source

The widget uses [PersonAuth's public portal menu](https://personauth.com/api/v1/portal/menu),
which follows `wellmanifest.portal/menu/v1`. Existing integrations using
`data-portalmenu-hub` can keep that attribute and update the script URL to the
revision shown above. PortalHub exposes its local service inventory separately
at `GET /api/menu`.

## Development

```bash
python -m pytest -q
python -m build
goal -a -y
```


## License

Licensed under Apache-2.0.
## Dokumentacja

Zobacz [docs/README.md](docs/README.md) (wellmanifest.docs v2).
