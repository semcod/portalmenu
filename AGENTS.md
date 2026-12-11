# AGENTS — semcod/portalmenu

- Governance: Wellmanifest; run `wellman check` before delivery.
- Docs: `docs/README.md` (wellmanifest.docs v2, adopted revision `68b1dedf00b88649ad6fff9e309554d5ee5478d2`).
- Integration docs: `docs/SERVICE/*.md`.
- Tests: `python -m pytest -q`; npm `npm test`; php `php -l packages/php/src/PortalMenu.php`.
- Rule: the widget only reads PortalHub `/api/menu`; never puts credentials in the browser.
