"""Unratified source and field decision queue for the reviewed PR #17 snapshot.

Usage: python review_bc.py | python review_source_register.py
This reader creates no files, changes no inputs, and grants no authority.
"""
import hashlib
import json
import sys
from collections import Counter
from tools.review.review_source_observations import ADDITIONAL_NOTES, SCOPES

# Pinned review INPUT commit; this is not the commit running the generator.
REVIEW_HEAD = "6e6493cdc9e9145ac7bd67fc24b8d958c6ec530b"
SNAPSHOT_HEAD = "0a2f16acf8697dd66284f1004afb61acf498100c"
REPO = "https://github.com/Sathira-Institution/uagf-ckm/blob/"
EDGE_FINGERPRINT = "46d9455f87640a6d6b0d2c92215badb6fa3042f5dbb0bc3aaf0ed83c31ea55fe"
FIELD_FINGERPRINT = "61837b9791d929423c2f5e743cba8efec9bf442d6abbd778b0e4321738f50c8a"
SOURCE_DATE = "2026-12-29"
ADDITIONAL_SOURCE_DATE = "2026-12-30"
EU = "https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng"
TH = "https://www.dit.go.th/media/csfpmuih/20260910153851_8894.pdf#page=11"
NIST = "https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf"
UNESCO = "https://www.unesco.org/en/legal-affairs/recommendation-ethics-artificial-intelligence"

# These links identify instruments or official catalogues, not a verified obligation.
INSTRUMENTS = {
    "REF-EUAIA": (EU, "2024 Official Journal text", "legislation",
                  "EU", "recorded edition identified; applicability and amendments require separate review"),
    "REF-TH-PDPA": (TH, "2019 Royal Gazette text hosted by Thai DIT", "legislation",
                    "TH", "recorded edition identified; check sector rules and subordinate law separately"),
    "REF-NIST-AIRMF": (NIST, "AI 100-1, AI RMF 1.0 (2023)", "voluntary framework",
                      "US", "recorded edition identified; do not treat draft replacements as adopted"),
    "REF-ISO42001": ("https://www.iso.org/standard/42001", "ISO/IEC 42001:2023 catalogue",
                     "international standard", "International", "normative clause text not inspected; licensed copy required"),
    "REF-OECD-AIP": ("https://legalinstruments.oecd.org/en/instruments/oecd-legal-0449",
                     "OECD/LEGAL/0449: adopted 2019, amended 2024", "recommendation",
                     "International", "2019 adopted text C/MIN(2019)3/FINAL inspected through official archive; current amended text kept separate"),
    "REF-UNESCO-RECOMMENDATION-ON": (UNESCO, "Recommendation adopted 2021-11-23", "recommendation",
                                     "unknown (committed value)", "committed edition unresolved; official adoption and paragraph 38 observed, not ratified"),
    "REF-C2PA": ("https://spec.c2pa.org/", "C2PA specifications index", "technical specification",
                 "International", "multiple editions; no exact version selected"),
}

# Issuers/publishing authorities of the referenced instruments, not edition verification.
ISSUERS = {
    "REF-EUAIA": "European Parliament and Council of the European Union",
    "REF-TH-PDPA": "Kingdom of Thailand (2019 Royal Gazette; DIT is the hosting authority)",
    "REF-NIST-AIRMF": "National Institute of Standards and Technology (NIST)",
    "REF-ISO42001": "International Organization for Standardization (ISO) and International Electrotechnical Commission (IEC)",
    "REF-OECD-AIP": "Organisation for Economic Co-operation and Development (OECD) Council",
    "REF-UNESCO-RECOMMENDATION-ON": "UNESCO General Conference",
    "REF-C2PA": "Coalition for Content Provenance and Authenticity (C2PA)"
}

# Each note refers to one exact occurrence, not an instrument-wide verdict.
# It describes observed source text (paraphrased) and a proposed next decision,
# never an accepted mapping. Existing source edges remain untouched.
NOTES = {
    ("UGR-15", 0): ("partial_support", "Article 14(1)-(4), especially (4)(d)-(e)",
        EU + "/pdf#page=61", "The article addresses effective human oversight, overriding output and interrupting a high-risk system safely. Not all consequential decisions require universal manual approval.",
        "Refine locator and check the distinction between provider design and deployer oversight; separate UAGF evidence examples."),
    ("UGR-17", 0): ("partial_support", "Article 14(4)(d)-(e)",
        EU + "/pdf#page=61", "These points concern operator authority over outputs and interruption to a safe state. They do not establish that any generic software stop is safe.",
        "Review human authorization, timely intervention and evidence of safe state; keep illustrative robotic withholding separate."),
    ("UGR-27", 0): ("partial_support", "Article 50(4)",
        EU + "#art_50", "Disclosure applies to deployers generating or altering qualifying content; statutory exceptions and the moderated treatment of certain creative works matter.",
        "Keep the first occurrence for separate scope review; do not infer equivalence with the whole UGR statement."),
    ("UGR-27", 1): ("locator_mismatch", "Article 3(60)",
        EU + "/pdf#page=50", "Article 3(60) defines deep fake. Article 3(66) instead concerns a general-purpose AI system.",
        "Submit a separate proposal to replace /edges/derives_from/1/locator, preserve Article 50(4), and review the definition scope."),
    ("UGR-36", 0): ("partial_support", "Articles 12, 19(1), 26(6)",
        "https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32024R1689#page=64",
        "Article 12 concerns logging. Article 19 sets a purpose-appropriate minimum of six months for logs under high-risk providers' control, subject to applicable law. Article 26 addresses deployer obligations separately. This does not support a five-year universal minimum.",
        "Separate statutory logging/retention from an explicitly UAGF or sector-specific retention policy. Review Article 26(6) separately."),
    ("UGR-36", 2): ("partial_support", "Section 23(3)", TH,
        "The 2019 Act requires notice of retention duration or a reasonably expected period; this clause does not prescribe a five-year audit-trail minimum.",
        "Use the notice clause only for its scope; review other retention and erasure rules separately."),
    ("UGR-62", 0): ("locator_mismatch", "Section 23 (current citation has different scope)", TH,
        "Section 23 governs information supplied at personal-data collection; it does not itself set a general DPIA duty.",
        "Find a proper binding Thai source if applicable; otherwise identify the assessment as policy or voluntary practice. Do not invent a replacement locator."),
    ("UGR-64", 0): ("locator_mismatch", "Section 23 (current citation has different scope)", TH,
        "Section 23 concerns collection notice rather than establishing a general PIA duty.",
        "Separate a Thai legal obligation from a recommended assessment control and resolve overlap with UGR-62."),
    ("UGR-71", 0): ("partial_support", "Article 15(1)-(4); Article 72(1)-(2) separate lead",
        EU + "/pdf#page=61", "Article 15 addresses accuracy, robustness and cybersecurity of high-risk AI and lifecycle performance. Article 72 addresses provider post-market monitoring separately. Neither sets universal numeric safety thresholds.",
        "Define context-specific acceptance thresholds and monitoring evidence; do not infer a single legal minimum."),
    ("UGR-71", 2): ("candidate_missing_locator", "MEASURE 2.6 and 3.1", NIST + "#page=35",
        "AI RMF 1.0 discusses recurring safety evaluation, risk tolerance, reliable monitoring and risk tracking. It does not prescribe one universal threshold.",
        "Review a new locator for this currently missing occurrence and distinguish voluntary framework guidance from a legal duty."),
    ("UGR-52", 1): ("candidate_missing_locator", "MEASURE 2.7", NIST + "#page=35",
        "AI RMF 1.0 calls for security and resilience evaluation and documentation. This is a partial lead, not an equivalence to the entire attack-testing requirement.",
        "Keep conformance escalation and full testing/remediation scope pending."),
    ("UGR-25", 2): ("candidate_edition", "adoption: 2021-11-23; specific locator still missing",
        UNESCO, "UNESCO's official adoption record gives 23 November 2021, rather than the diagnostic value 2021-11-24.",
        "Decide whether version means adoption date; update REF and its UGR-25 occurrence together only after approval. Locate the actual applicable paragraph independently."),
}

NOTES.update(ADDITIONAL_NOTES)

FIELD_KEYS = ("path", "id", "field", "before", "after", "protected")

def fingerprint(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                    separators=(",", ":")).encode()).hexdigest()

def must(condition, message):
    if not condition:
        raise ValueError(message)

def register(report):
    must(report.get("comparison") == "FAIL" and report.get("authoritative") is False
         and report.get("institutional_release") == "BLOCKED", "Expected a blocked nonauthoritative review")
    edges = report["committed_edges"]
    fields = report["fields"]
    must(fingerprint(edges) == EDGE_FINGERPRINT, "Source inventory changed; re-review evidence")
    pinned_fields = sorted(({k: f[k] for k in FIELD_KEYS} for f in fields),
                           key=lambda f: (f["path"], f["field"]))
    must(fingerprint(pinned_fields) == FIELD_FINGERPRINT, "Field comparison changed; re-review decisions")
    must(all(f["scoped_decision_ref"] is None for f in fields),
         "Field ruling state changed; refresh the register")
    must(all(e["edge_verification"] == e["ref_verification"] == "pending" for e in edges),
         "Verification state changed; refresh the register")
    seen = set()
    rows = []
    must(set(ISSUERS) == set(INSTRUMENTS), "Each source instrument requires an issuer")
    must(set(SCOPES) == set(NOTES), "Source observations require explicit scope")
    for edge in edges:
        idx = int(edge["pointer"].rsplit("/", 1)[1])
        key = (edge["id"], idx)
        must(key not in seen, "Duplicate occurrence")
        seen.add(key)
        url, edition, kind, jurisdiction, access = INSTRUMENTS[edge["ref"]]
        observation = NOTES.get(key)
        if observation:
            state, candidate, evidence_url, summary, next_action = observation
        else:
            state = "not_reviewed"
            if edge["ref"] == "REF-ISO42001":
                state = "licensed_text_required"
            elif edge["version_unresolved"]:
                state = "edition_required"
            elif edge["ref"] == "REF-OECD-AIP":
                state = "historical_edition_required"
            candidate, evidence_url, summary = None, None, None
            next_action = ("Acquire an authorized ISO/IEC 42001:2023 normative copy; inspect the recorded clause "
                           "and independently assess a specific relation." if edge["ref"] == "REF-ISO42001" else
                           "Select and authenticate the intended C2PA edition and exact section before interpreting it.")
        scope = SCOPES.get(key, "No substantive scope or exceptions assessed; source-text evidence unavailable.")
        owner = ("ISO standards reviewer" if state == "licensed_text_required" else
                 "Technical specification reviewer" if state == "edition_required" else "Source and applicability reviewer")
        rows.append({**edge, "source_record_url": url, "issuer": ISSUERS[edge["ref"]], "instrument_edition_note": edition,
                     "source_kind": kind, "jurisdiction_note": jurisdiction, "access_note": access,
                     "source_review_state": state, "candidate_locator_or_edition": candidate,
                     "observation_url": evidence_url,
                     "observed_on": (ADDITIONAL_SOURCE_DATE if key in ADDITIONAL_NOTES else SOURCE_DATE) if observation else None,
                     "source_read_status": "original_text_observed" if observation else "exact_text_unavailable",
                     "mapping_judgment": state if observation else "not_assessed",
                     "scope_and_exceptions": scope,
                     "review_owner_role": owner, "owner_assignment": "proposed_role_unassigned",
                     "source_review_status": "awaiting_independent_review_and_ratification" if observation else "blocked_missing_source_evidence",
                     "ratification_status": "pending",
                     "observation": summary, "proposed_next_action": next_action,
                     "mapping_ruling": "not_ratified", "legal_applicability": "not_assessed"})
    must(set(NOTES) <= seen, "Curated source observation does not resolve")
    must(sum(r["source_read_status"] == "original_text_observed" for r in rows) == 62,
         "Expected 62 occurrence-level source observations")
    decisions = []
    recorded_refs = {(f["path"], f["field"]): f["recorded_decision_refs"] for f in fields}
    for field in pinned_fields:
        if field["id"] in {"DOM-FAIRNESS", "UGR-52"} and field["protected"]:
            treatment = "individual_lifecycle_decision"
        elif field["protected"]:
            treatment = "preserve_and_review_prospective_lifecycle"
        elif field["id"].startswith("DOM-"):
            treatment = "accepted_foundations_source_required"
        elif field["field"] == "/jurisdiction":
            treatment = "defer_jurisdiction_metadata_decision"
        else:
            treatment = "review_unesco_edition_or_evidence"
        refs = recorded_refs[(field["path"], field["field"])]
        if treatment == "individual_lifecycle_decision":
            expected = {"DOM-FAIRNESS": "UFD-001", "UGR-52": "UFD-007"}[field["id"]]
            must(refs == {"before": expected, "after": expected}, "Historical decision context changed")
        if treatment == "individual_lifecycle_decision":
            owner, status, needed = "Founder and CKM authority reviewer", "blocked_individual_ruling", "Object-specific prospective lifecycle rationale and valid scoped decision"
        elif field["protected"]:
            owner, status, needed = "CKM authority reviewer", "awaiting_prospective_review", "Historical versus prospective lifecycle rationale and exact scoped decision"
        elif field["id"].startswith("DOM-"):
            owner, status, needed = "Foundations source custodian", "blocked_accepted_foundations", "Accepted UAGF-001 source edition, section, exact text and digest"
        elif field["field"] == "/jurisdiction":
            owner, status, needed = "Source metadata reviewer", "blocked_scope_decision", "Explicit evidence and choice of jurisdiction encoding"
        else:
            owner, status, needed = "External source reviewer", "awaiting_source_review", "Accepted UNESCO edition and paired source/edge decision; locator/evidence remains pending"
        record_url = REPO + SNAPSHOT_HEAD + "/ckm-2.0.0-alpha/" + field["path"]
        decisions.append({**field, "recorded_decision_refs": refs, "recommended_treatment": treatment,
                          "decision": "pending_individual_scope", "approved": False,
                          "review_owner_role": owner, "owner_assignment": "proposed_role_unassigned",
                          "review_status": status, "missing_evidence_or_decision": needed,
                          "evidence": {"comparison": "review_bc.py committed-to-diagnostic",
                                       "review_head": REVIEW_HEAD, "review_input_commit": REVIEW_HEAD,
                                       "field_fingerprint_sha256": FIELD_FINGERPRINT,
                                       "record_path": field["path"], "historical_alpha_record_url": record_url,
                                       "json_pointer": field["field"]}})
    return {"mode": "review_only", "review_head": REVIEW_HEAD,
            "review_input_commit": REVIEW_HEAD,
            "authoritative": False, "institutional_release": "BLOCKED",
            "edge_fingerprint_sha256": EDGE_FINGERPRINT,
            "field_fingerprint_sha256": FIELD_FINGERPRINT,
            "edge_count": len(rows), "source_read_counts": dict(Counter(r["source_read_status"] for r in rows)),
            "pending_mappings": sum(r["edge_verification"] == "pending" for r in rows),
            "missing_locators": sum(not r["has_locator"] for r in rows),
            "unresolved_versions": sum(r["version_unresolved"] for r in rows),
            "review_states": dict(Counter(r["source_review_state"] for r in rows)),
            "decision_count": len(decisions),
            "decision_treatments": dict(Counter(r["recommended_treatment"] for r in decisions)),
            "source_review_register": rows, "field_decision_queue": decisions}


if __name__ == "__main__":
    try:
        print(json.dumps(register(json.load(sys.stdin)), ensure_ascii=False, indent=2))
    except (ValueError, KeyError, TypeError, AttributeError, OSError) as exc:
        sys.exit(f"Review register unavailable: {exc}")
