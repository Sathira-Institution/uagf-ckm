# Internal review helpers

These modules support the existing **review-only** root commands documented in `docs/reviews/`:

```sh
python review_bc.py --policy-trial
python review_bc.py | python review_source_register.py
```

The six implementation-only modules now live here under `tools.review`. The commands above, JSON schemas, pinned evidence attribution, and diagnostics' failure and authority semantics are unchanged. These helpers have no independent publication or migration authority; do not use them as a verified legal assessment.

For a first encounter with UAGF, use the root README and the immutable `ckm-2.0.0-alpha/` snapshot, not these internal tools. Existing `validate_ckm.py`, `render_ckm.py`, `Makefile`, `explorer/`, and dependencies remain at their original paths. Migration/staging (`migrate_ckm.py`, `reconcile_ckm.py`, `ckm-staging/`, `batch-b/`), historical records (`legacy/`, committed `reports/`, `generated/`), and Canon/governance remain separate in their current paths, because moving them would change the evidence path contract and may invalidate pinned references. No such movement is proposed here.
