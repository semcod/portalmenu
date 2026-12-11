# portalmenu (npm)

```js
const { snippet, injectHtml } = require('portalmenu');
app.get('/', (req, res) => res.send(injectHtml('<html><body>hi</body></html>', 'http://192.168.188.212:18880')));
```

Serve `portalmenu.js` from the package (or use the jsDelivr URL in `snippet`).
