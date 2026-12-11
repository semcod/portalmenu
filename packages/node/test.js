'use strict';
const test = require('node:test');
const assert = require('node:assert');
const { snippet, injectHtml } = require('./index');
test('snippet carries hub', () => assert.match(snippet('http://h:18880'), /data-portalmenu-hub="http:\/\/h:18880"/));
test('inject before body', () => {
  const out = injectHtml('<html><body>x</body></html>', 'http://h:18880');
  assert.ok(out.indexOf('data-portalmenu-hub') < out.indexOf('</body>'));
});
