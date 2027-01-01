"""Compare a local UAGF-001 HTML export without granting source authority."""
import hashlib
import re
from html.parser import HTMLParser

from migrate_ckm import DOMAIN_CANON


class Tables(HTMLParser):
    """Capture explicit rows with their nearest preceding h2 and source lines."""

    def __init__(self):
        super().__init__()
        self.headings = []
        self.tables = []
        self.controls = []
        self.stack = []

    def handle_starttag(self, tag, attrs):
        if tag not in {"table", "tr", "td", "th", "h2"}:
            return
        parent = self.stack[-1] if self.stack else None
        expected = {"tr": "table", "td": "tr", "th": "tr"}.get(tag)
        if parent != expected:
            raise ValueError("Unexpected table or heading structure")
        self.stack.append(tag)
        if tag == "table":
            self.tables.append((len(self.headings), []))
        elif tag == "tr":
            self.tables[-1][1].append((self.getpos()[0], []))
        else:
            self.parts = []

    def handle_data(self, data):
        if self.stack and self.stack[-1] in {"h2", "td", "th"}:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if tag not in {"table", "tr", "td", "th", "h2"}:
            return
        if not self.stack or self.stack.pop() != tag:
            raise ValueError("Unbalanced table or heading")
        if tag == "tr":
            cells = self.tables[-1][1][-1][1]
            if len(cells) == 2 and cells[0] in {"Document Code", "Version"}:
                self.controls.append((len(self.tables), cells))
        elif tag == "h2":
            self.headings.append(" ".join("".join(self.parts).split()))
        elif tag in {"th", "td"}:
            self.tables[-1][1][-1][1].append("".join(self.parts).strip())


def parse_source(raw):
    doc = Tables()
    doc.feed(raw.decode("utf-8-sig"))
    doc.close()
    if doc.stack:
        raise ValueError("Incomplete table or heading")
    controls = doc.controls
    expected = [["Document Code", "UAGF-001"], ["Version", "1.0"]]
    if (len(controls) != 2 or controls[0][0] != controls[1][0] or
            sorted(row for _, row in controls) != expected):
        raise ValueError("Expected unique UAGF-001 v1.0 document control")
    candidates = [(i, m[1]) for i, heading in enumerate(doc.headings, 1)
                  if (m := re.fullmatch(r"([1-9]\d*)\. The 10 AI Governance Domains Normative", heading))]
    if len(candidates) != 1:
        raise ValueError("Expected one normative ten-domain heading")
    index, number = candidates[0]
    if sum(h.startswith(number + ".") for h in doc.headings) != 1:
        raise ValueError("Duplicate section number")
    tables = [rows for i, rows in doc.tables if i == index]
    if len(tables) != 1 or not tables[0] or tables[0][0][1] != ["Code", "Domain", "Description"]:
        raise ValueError("Expected one domain table with the supported header")
    domains = {}
    for line, cells in tables[0][1:]:
        if len(cells) != 3 or not all(cells) or cells[0] in domains:
            raise ValueError(f"Missing or duplicate domain data at line {line}")
        domains[cells[0]] = (line, cells[1], cells[2])
    if len(domains) != 10 or set(domains) != set(DOMAIN_CANON):
        raise ValueError("Expected all ten original domain IDs exactly once")
    return int(number), domains


def compare_source(raw, artifact, committed, fresh):
    section, domains = parse_source(raw)
    locator = re.fullmatch(r"UAGF-001 Foundations v1\.0 §([1-9]\d*)", artifact)
    if not locator:
        raise ValueError("Unrecognized Foundations locator in migration manifest")
    rows = []
    for oid, (line, label, description) in domains.items():
        path = f"domains/{oid}.yaml"
        before, after = committed[path], fresh[path]
        if before["id"] != oid or after["id"] != oid:
            raise ValueError(f"Inconsistent identity for {path}")
        rows.append({
            "id": oid, "line": line, "source_label": label, "description": description,
            "committed_label": before["label"], "label_matches_committed": label == before["label"],
            "matches_generator": description == DOMAIN_CANON[oid],
            "matches_committed": description == before["concern_statement"],
            "matches_replay": description == after["concern_statement"],
        })
    return {"observed_sha256": hashlib.sha256(raw).hexdigest(), "authoritative": False,
            "observed_section": section, "manifest_section": int(locator[1]),
            "section_matches_manifest": section == int(locator[1]), "domains": rows}
