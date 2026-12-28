# TECH-ALIAS — source identity normalization and locator syntax

Engineering-only fix, based on the Phase 2 technical candidate
`9f619bb5c68a7fd27fb51d137f323ae64c5fbfc3`. No governance ruling,
source authentication, or lifecycle change is made here.

## Identity and metadata boundary

The title variants `UNESCO Recommendation on the Ethics of AI`,
`UNESCO Recommendation on AI Ethics`, and `UNESCO AI Ethics` resolve
case-insensitively to one stable ExternalReference identifier:
`REF-UNESCO-RECOMMENDATION-ON`. The exact old identifier
`REF-UNESCO-AI` is a compatibility alias, **never a newly minted REF**.
The canonical identifier itself is also accepted as an identification alias.
All variants select the same metadata tuple and canonical display label,
regardless of encounter order. Repeated semicolon-separated source mentions
retain their edge occurrences rather than silently deleting source evidence.

The canonical tuple retains the pre-existing **full-title diagnostic**
`instrument_version: "2021-11-24"` and descriptive `jurisdiction:
International`. These are not verified adoption or legal-jurisdiction facts.
The separate C1-P/B4-P metadata decisions must not be implemented by alias
normalization; no adoption-date correction, source-hash acceptance, locator
verification, or lifecycle change is authorized here. All minted refs and edges
remain `verification: pending`. The committed YAML objects are unaffected.

## Accepted locator syntax

- Exact case-insensitive title/ID, with no locator.
- Title/ID followed by whitespace, or a single comma/colon (optional surrounding
  whitespace), followed by a nonempty, supported locator expression.
- Supported prefixes: Article(s), Section(s), Clause(s), Paragraph(s),
  Annex(es), each followed by whitespace and nonempty detail; or
  `Govern Function` (optionally followed by whitespace and detail).
  Prefix matching is case-insensitive; locator text is retained as supplied.
  This is syntactic parsing, **not** verification that a cited provision exists
  or actually supports a requirement. D-06 still governs verification.

For a malformed known-title tail (including `UNESCO AI EthicsX`, arbitrary
undelimited text, incomplete delimiter, or unsupported locator), the original
source snippet is recorded as a `TO_VERIFY` disposition in the migration
report and requirement provenance. No REF or edge is minted for that snippet.
Unsupported, entirely unknown instruments retain the existing pending generic
identification behavior unless their generated ID collides with a reserved
instrument identity; that collision is flagged and not minted.

A conflicting metadata/version for an already-seen canonical REF produces a
`CONFLICT` disposition, preserves the prior REF evidence, and rejects the new
edge. A preexisting legacy UNESCO REF is not silently merged or rewritten;
it conflicts with the prospective canonical alias and no additional REF is
minted. All historical source strings remain in immutable source inputs.

## Regression scope

The pinned real source contains **84 parsed edges across 30 legacy Markdown
records, plus six pre-existing Batch B edges across three YAML requirements**,
for 90 total in the full replay. Regression tests freeze the pre-change
parsed edge/ref/disposition digest and combined 90-edge digest. The Batch B
inputs are pass-through; they are not re-parsed. Committed-view E2E must still
pass, while unapproved fresh replay/reconciliation must explicitly fail.
No baseline, Canon, release/staging, manifest, or UFD ledger is edited.

Institutional release remains BLOCKED. Parser identification is not approval.
