# Ticket 009: Support a same-origin PersonAuth menu endpoint

- **ID**: ticket-009
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-18

## Goal and scope

SESSION_EXECUTION_AUTHORIZATION. Allow the PortalMenu component and embedding helpers to read a public catalogue through an explicit same-origin path. Retain the PersonAuth source for existing embeds.

## Acceptance criteria

- [ ] AC-01: The local catalogue loads without sending credentials, cross-origin overrides are refused and existing embeds still use PersonAuth.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.

<!-- ticket-radar:start -->
## Ticket Radar

Initial planned-scope estimate; advisory only, not execution or merge approval.

| Measure | Initial assessment |
| --- | --- |
| Impact score | 68/100 |
| Complexity | L |
| Estimated effort | 80 min |
| Planning budget | 30 min |
| Split recommended | yes |

Diagnostics: RADAR-ACCEPTANCE-MISSING, RADAR-BUDGET-EXCEEDED.
<!-- ticket-radar:end -->
