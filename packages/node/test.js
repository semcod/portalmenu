'use strict';
const test = require('node:test');
const assert = require('node:assert');
const { DEFAULT_SRC, snippet, injectHtml } = require('./index');
test('snippet carries hub', () => assert.match(snippet('http://h:18880'), /data-portalmenu-hub="http:\/\/h:18880"/));
test('inject before body', () => {
  const out = injectHtml('<html><body>x</body></html>', 'http://h:18880');
  assert.ok(out.indexOf('data-portalmenu-hub') < out.indexOf('</body>'));
});

test('default embed uses an immutable PortalMenu revision and preserves source overrides', () => {
  const url = new URL(DEFAULT_SRC);
  assert.equal(url.origin, 'https://cdn.jsdelivr.net');
  assert.match(url.pathname, /^\/gh\/semcod\/portalmenu@[0-9a-f]{40}\/portalmenu\.js$/);
  assert.ok(snippet('https://hub.example').includes(`src="${DEFAULT_SRC}"`));
  assert.ok(snippet('https://hub.example', { src: '/local.js' }).includes('src="/local.js"'));
});
