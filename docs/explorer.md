# UAGF Explorer

[Open the interactive Alpha](https://uagf-explorer.genuinecat6.chatgpt.site/#UGR-015) · [เปิดเมนูและชื่อข้อกำหนดภาษาไทย](https://uagf-explorer.genuinecat6.chatgpt.site/?lang=th#UGR-015)

Start with UGR-015, follow the connected cards, or use the list. The sidebar filters the index. A record can point to requirements outside the current filters. The graph follows outgoing references only. A reference does not imply equivalence or inheritance. Use the browser Back button to retrace your path. Each link identifies one record, independent of search filters.

The English statement is the snapshot text. Thai labels, the UGR-15 reading aid and review cautions are editorial aids. The Explorer has no write path to the CKM. The UI and JSON downloads are for exploration only.

> UAGF provides verification infrastructure. Verification is not compliance certification. Organizational applicability and legal compliance remain the responsibility of the user and their qualified advisors.

## Scope and provenance

This static prototype uses [the Alpha snapshot at 38c1c20](https://github.com/Sathira-Institution/uagf-ckm/tree/38c1c20372c020e31137cefdb7e6bdb1d361a7e5/ckm-2.0.0-alpha). It reads neither the staging overlay nor diagnostic replay output. No external API, installation, or credentials are needed by the reader. Open explorer/index.html in a browser for local use. Share links from the hosted version.

The build reads 57 manifest-listed YAML files. Its projection includes 33 requirements, 11 domain labels, 7 source labels, 81 outgoing requirement links and 90 pending source mappings. Missing locators and unresolved editions remain visible. UGR-27 has two distinct EU references. The prototype retains both even when the source identifier is the same.

The projection uses an explicit field allowlist in [the builder](../tools/build_explorer.py). It excludes lifecycle publication metadata, provenance details, decision references, conformance levels, automation potential, ownership, controlled vocabularies and other non-selected fields. The record export includes the selected English record, revision, release, domain label, license, source URL and disclaimer. Consult the linked original record for full data. This application is separate from the four renderer profiles and their baselines.

## Maintainer checks

From the repository root with the [documented Python environment](GUIDE.md#alpha-verification-without-make) and Node.js for syntax checks, run

```bash
python validate_ckm.py ckm-2.0.0-alpha --require-ledger governance/UFD_Decisions_Ledger.yaml
python tools/build_explorer.py --check
python -m unittest discover -s tests -p test_explorer.py
node --check explorer/app.js
node --check explorer/snapshot.js
```

Run `python tools/build_explorer.py` to reproduce snapshot.js from the pinned inputs. Never edit that file by hand. The pin identifies exact bytes. It provides no independent authentication or institutional approval. When changing the snapshot, review the source revision, manifest digest, field selection, counts, translations, pending states and editorial cautions together. Rebuild and compare before updating the hosted copy.

The public preview is a separate deployment of the four static files under explorer/. A GitHub merge does not redeploy it.
