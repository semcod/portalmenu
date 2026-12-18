# Ticket 003: Pin PortalMenu snippets to the reviewed PersonAuth widget

- **ID**: ticket-003
- **Owner**: unresolved:human
- **Status**: IN_PROGRESS
- **Workflow state**: EDIT
- **Created**: 2026-12-18

## Goal and scope

SESSION_EXECUTION_AUTHORIZATION. Pin the default Python, Node and PHP embed generators to the independently reviewed PersonAuth widget in PortalMenu PR #3. Keep the existing source override and snippet parameters.

## Acceptance criteria

- [x] AC-01: All three SDKs generate an embed using the same immutable CDN revision.
- [x] AC-02: The CDN serves the reviewed widget bytes, and source overrides still work.

## Tracking boundary

This directory contains the minimal reviewed intent. Optional participant prose
and raw command logs are not required delivery output.

<!-- ticket-radar:start -->
## Ticket Radar

Initial planned-scope estimate; advisory only, not execution or merge approval.

| Measure | Initial assessment |
| --- | --- |
| Impact score | 60/100 |
| Complexity | L |
| Estimated effort | 61 min |
| Planning budget | 30 min |
| Split recommended | yes |

Diagnostics: RADAR-ACCEPTANCE-MISSING, RADAR-BUDGET-EXCEEDED.
<!-- ticket-radar:end -->
