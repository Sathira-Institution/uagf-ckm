# UAGF CKM — Build in Public (Alpha)
PY=python3
CKM_DIR ?= ckm-2.0.0-alpha        # single canonical default for validate/render; override: make CKM_DIR=ckm-staging render
RELEASE ?= 2.0.0-alpha
.DEFAULT_GOAL := help

.PHONY: help setup check demo test validate migrate render repro release

# The newcomer path intentionally fixes the Alpha dataset and decision ledger.
# Existing developer targets retain their prior paths and PY/CKM_DIR overrides.
help:
	@printf '%s\n' \
	  'UAGF Alpha | quick start (run from the repository root)' \
	  '  make setup  - Python 3.12 + venv; install pinned dependencies into .venv' \
	  '  make check  - validate Alpha snapshot and decision ledger; fresh temporary report' \
	  '  make demo   - validate Alpha, render UGR-15, and write a loss manifest + Markdown example' \
	  'Prerequisites: GNU Make, Python 3.12 with venv/pip, a POSIX shell, mktemp, and package access.' \
	  'No shell activation needed. Check/demo do not deploy or overwrite committed artifacts.' \
	  'Source mappings are pending. A technical PASS is not compliance certification.' \
	  '' \
	  'Developer targets (see docs/GUIDE.md for isolated runs):' \
	  '  make test     - technical-preparation regression + five committed-view E2E summary gates;' \
	  '                  writes reports; does not replay migration or pass --ledger to E2E.' \
	  '  make validate - validate selected CKM; does not require a ledger (use make check for Alpha).' \
	  '  make migrate  - non-authoritative diagnostic replay to a fresh temporary directory.' \
	  '  make render   - regenerate selected CKM outputs in generated/ (may overwrite files).' \
	  '  make repro    - render registry-doc twice and compare bytes; fixed /tmp/rr1.md, /tmp/rr2.md.' \
	  '  make release  - legacy technical-staging caller; intentionally fails without acknowledgment.'

setup:
	python3.12 -m venv .venv
	.venv/bin/python -m pip install -r requirements.txt
	@printf '%s\n' 'Setup complete. Next: make check or make demo.'

check:
	@set -eu; \
	if [ ! -x .venv/bin/python ]; then printf '%s\n' 'Run make setup first.' >&2; exit 1; fi; \
	work=$$(mktemp -d /tmp/uagf-check.XXXXXX); \
	printf '%s\n' "Check output: $$work/validation.json" \
	  'Scope: Alpha snapshot validation with the supplied decision ledger; not source or release-hash verification.' \
	  'UAGF provides verification infrastructure. Verification is not compliance certification. Organizational applicability and legal compliance remain the responsibility of the user and their qualified advisors.'; \
	PYTHONDONTWRITEBYTECODE=1 .venv/bin/python validate_ckm.py ckm-2.0.0-alpha --require-ledger governance/UFD_Decisions_Ledger.yaml -o "$$work/validation.json"

demo:
	@set -eu; \
	if [ ! -x .venv/bin/python ]; then printf '%s\n' 'Run make setup first.' >&2; exit 1; fi; \
	work=$$(mktemp -d /tmp/uagf-demo.XXXXXX); \
	printf '%s\n' "Demo output directory: $$work" \
	  'Scope: historical Alpha record; source mappings pending review, not a legal finding.' \
	  'UAGF provides verification infrastructure. Verification is not compliance certification. Organizational applicability and legal compliance remain the responsibility of the user and their qualified advisors.'; \
	export PYTHONDONTWRITEBYTECODE=1; \
	.venv/bin/python validate_ckm.py ckm-2.0.0-alpha --require-ledger governance/UFD_Decisions_Ledger.yaml -o "$$work/validation.json"; \
	.venv/bin/python render_ckm.py --ckm ckm-2.0.0-alpha --ckm-release 2.0.0-alpha --profile registry-ai-context --scope object:UGR-15 --out "$$work/UGR-15.txt"; \
	test -s "$$work/UGR-15.txt"; test -s "$$work/UGR-15.txt.loss-manifest.json"; \
	{ printf '%s\n' '# UGR-15: historical example / ตัวอย่างจากบันทึกเดิม' '' \
	  '> **Draft for review only.** Historical Alpha snapshot, not approved teaching content or legal advice. All source mappings shown below are pending verification. The quoted historical wording does not establish legal duties or compliance.' \
	  '> **ฉบับร่างเพื่อทบทวนเท่านั้น** แสดงบันทึกเดิมของ Alpha ไม่ใช่บทเรียนที่อนุมัติแล้วหรือคำแนะนำทางกฎหมาย การเชื่อมโยงแหล่งข้อมูลทั้งหมดด้านล่างยังรอตรวจสอบ ข้อความเดิมจึงไม่ยืนยันหน้าที่ตามกฎหมายหรือการปฏิบัติตามกฎหมาย' '' \
	  'This example is produced by the actual renderer for UGR-15. The block below preserves the renderer output, not a new interpretation. The adjacent `UGR-15.txt.loss-manifest.json` lists fields compressed or omitted.' \
	  'ตัวอย่างนี้สร้างจากเครื่องมือจริง ส่วนด้านล่างแสดงผลลัพธ์เดิม ไม่ใช่การตีความใหม่ ไฟล์ `UGR-15.txt.loss-manifest.json` ระบุข้อมูลที่ถูกย่อหรือละไว้' '' \
	  'UAGF provides verification infrastructure. Verification is not compliance certification. Organizational applicability and legal compliance remain the responsibility of the user and their qualified advisors.' '' '```text'; \
	  cat "$$work/UGR-15.txt"; printf '\n%s\n' '```'; } > "$$work/UGR-15-demo.md"; \
	printf '%s\n' "Read: $$work/UGR-15-demo.md" "Raw render: $$work/UGR-15.txt" "Loss manifest: $$work/UGR-15.txt.loss-manifest.json" "Validation report: $$work/validation.json"

test:            ## isolated technical-preparation regression + five committed-overlay E2E summary gates; writes reports; no ledger argument
	$(PY) tests/run_release_preparation.py
	$(PY) tests/run_e2e.py

validate:        ## selected CKM validation without requiring a ledger; make check validates Alpha with ledger
	$(PY) validate_ckm.py $(CKM_DIR)

migrate:         ## non-authoritative replay into new isolated paths
	@set -e; work=$$(mktemp -d /tmp/uagf-migration.XXXXXX); \
	$(PY) migrate_ckm.py --mode diagnostic --batch-b batch-b --out "$$work/candidate" --report "$$work/migration.json"; \
	printf 'Evidence: %s\n' "$$work"

render:          ## regenerate four supported profiles from $(CKM_DIR); writes repository generated/ paths
	$(PY) render_ckm.py --ckm $(CKM_DIR) --ckm-release $(RELEASE) --profile registry-doc    --out generated/UAGF-002_registry-doc.md
	$(PY) render_ckm.py --ckm $(CKM_DIR) --ckm-release $(RELEASE) --profile registry-json   --out generated/UAGF-002_registry.json
	$(PY) render_ckm.py --ckm $(CKM_DIR) --ckm-release $(RELEASE) --profile registry-jsonld --out generated/UAGF-002_registry.jsonld
	$(PY) render_ckm.py --ckm $(CKM_DIR) --ckm-release $(RELEASE) --profile registry-ai-context --scope object:UGR-15 --out generated/UGR-15_ai-context.txt

repro:           ## registry-doc reproducibility: two renders to fixed /tmp paths (RC-2)
	$(PY) render_ckm.py --ckm $(CKM_DIR) --ckm-release $(RELEASE) --profile registry-doc --out /tmp/rr1.md
	$(PY) render_ckm.py --ckm $(CKM_DIR) --ckm-release $(RELEASE) --profile registry-doc --out /tmp/rr2.md
	cmp /tmp/rr1.md /tmp/rr2.md && echo "REPRODUCIBLE: byte-identical"

release:         ## legacy entry point: fails closed; see docs/GUIDE.md#technical-staging-preparation
	$(PY) cut_release.py
