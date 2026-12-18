'use strict';
const DEFAULT_SRC = 'https://cdn.jsdelivr.net/gh/semcod/portalmenu@d49223130ed9d5654fb084e72eeecbc2fea0efae/portalmenu.js';

function snippet(hub, options = {}) {
  const src = options.src || DEFAULT_SRC;
  const attrs = [
    `src="${src}"`,
    `data-portalmenu-hub="${hub}"`,
    `data-position="${options.position || 'bottom-right'}"`,
    `data-theme="${options.theme || 'dark'}"`,
    `data-title="${options.title || 'Portale'}"`,
  ];
  if (options.inline) attrs.push('data-inline="1"');
  if (options.kinds) attrs.push(`data-kinds="${options.kinds}"`);
  return `<script ${attrs.join(' ')} defer></script>`;
}

function injectHtml(html, hub, options = {}) {
  const tag = snippet(hub, options);
  return html.includes('</body>') ? html.replace('</body>', `${tag}</body>`) : html + tag;
}

module.exports = { snippet, injectHtml, DEFAULT_SRC };
