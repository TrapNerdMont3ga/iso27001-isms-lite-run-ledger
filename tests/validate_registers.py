#!/usr/bin/env python3
"""Validate the GRC registers of the ISO 27001 ISMS-lite project."""
import csv, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GRC = ROOT / "grc"
errors = []

def load(name):
    p = GRC / name
    with p.open(newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    if not rows:
        errors.append(f"{name}: empty"); return [], []
    head, body = rows[0], rows[1:]
    for i, r in enumerate(body, 2):
        if len(r) != len(head):
            errors.append(f"{name} line {i}: {len(r)} fields, header has {len(head)}")
    return head, [dict(zip(head, r)) for r in body]

for p in sorted(GRC.glob("*.csv")):
    load(p.name)

expected = [f"A.5.{i}" for i in range(1, 38)] + [f"A.6.{i}" for i in range(1, 9)] + \
           [f"A.7.{i}" for i in range(1, 15)] + [f"A.8.{i}" for i in range(1, 35)]
_, soa = load("statement-of-applicability.csv")
ids = [r["control_id"] for r in soa]
if len(soa) != 93:
    errors.append(f"SoA has {len(soa)} rows, expected 93")
if ids != expected:
    errors.append("SoA control IDs are not exactly A.5.1-37, A.6.1-8, A.7.1-14, A.8.1-34 in order")
themes = {"A.5": "Organizational", "A.6": "People", "A.7": "Physical", "A.8": "Technological"}
statuses = {"Implemented", "Partial", "Planned", "Not applicable"}
for r in soa:
    if r["theme"] != themes.get(r["control_id"][:3]):
        errors.append(f"{r['control_id']}: wrong theme {r['theme']}")
    if r["applicable"] not in {"Y", "N"}:
        errors.append(f"{r['control_id']}: applicable must be Y/N")
    if r["implementation_status"] not in statuses:
        errors.append(f"{r['control_id']}: bad status {r['implementation_status']}")
    if (r["applicable"] == "N") != (r["implementation_status"] == "Not applicable"):
        errors.append(f"{r['control_id']}: applicable/status mismatch")
    if not r["justification"].strip():
        errors.append(f"{r['control_id']}: empty justification")
soa_ids = set(ids)

_, poam = load("poam.csv")
poam_ids = {r["poam_id"] for r in poam}
for r in soa:
    for pid in filter(None, r["poam_ids"].split(";")):
        if pid not in poam_ids:
            errors.append(f"{r['control_id']}: unknown POA&M id {pid}")

def check_refs(rows, col, key, risk_ids=None):
    for r in rows:
        for c in filter(None, (x.strip() for x in r[col].split(";"))):
            cid = c if c.startswith("A.") else "A." + c
            if cid not in soa_ids:
                errors.append(f"{r[key]}: unknown Annex A ref {c}")

_, risks = load("risk-register.csv")
if not 8 <= len(risks) <= 15:
    errors.append(f"risk register has {len(risks)} risks, expected 8-15")
risk_ids = {r["risk_id"] for r in risks}
def level(s):
    return "Low" if s <= 4 else "Medium" if s <= 9 else "High" if s <= 16 else "Critical"
for r in risks:
    L, I, s = int(r["likelihood_1_5"]), int(r["impact_1_5"]), int(r["inherent_score"])
    if not (1 <= L <= 5 and 1 <= I <= 5):
        errors.append(f"{r['risk_id']}: likelihood/impact out of range")
    if L * I != s:
        errors.append(f"{r['risk_id']}: score {s} != {L}x{I}")
    if level(s) != r["risk_level"]:
        errors.append(f"{r['risk_id']}: level {r['risk_level']} != {level(s)}")
    if r["treatment_option"] not in {"Modify", "Avoid", "Share", "Retain"}:
        errors.append(f"{r['risk_id']}: bad treatment {r['treatment_option']}")
check_refs(risks, "annex_a_controls", "risk_id")

_, assets = load("asset-register.csv")
asset_ids = {a["asset_id"] for a in assets}
for r in risks:
    for a in filter(None, r["asset_ids"].split(";")):
        if a not in asset_ids:
            errors.append(f"{r['risk_id']}: unknown asset {a}")
for a in assets:
    for rid in filter(None, a["related_risks"].split(";")):
        if rid not in risk_ids:
            errors.append(f"{a['asset_id']}: unknown risk {rid}")

_, xw = load("soc2-crosswalk.csv")
check_refs(xw, "annex_a_controls", "tsc_criterion")
check_refs(poam, "annex_a_controls", "poam_id")
for r in poam:
    for rid in filter(None, r["related_risks"].split(";")):
        if rid not in risk_ids:
            errors.append(f"{r['poam_id']}: unknown risk {rid}")
for r in soa:
    for rid in filter(None, r["related_risks"].split(";")):
        if rid not in risk_ids:
            errors.append(f"{r['control_id']}: unknown risk {rid}")

# Leak scan
patterns = {
    "email": re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
    "ipv4": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"),
    "12-digit id": re.compile(r"\b\d{12}\b"),
    "arn": re.compile(r"arn:" + "aws", re.I),
    "personal/host identifier": re.compile("|".join(["optiprim3"+"@", "c3-"+"stig", "trap"+"nerd", "/Us"+"ers/", "/home"+"/"]), re.I),
    "real load-like number": re.compile(r"\b1\d{7}\b"),
}
for p in sorted(ROOT.rglob("*")):
    if p.is_dir() or ".git" in p.parts or p.suffix not in {".md", ".csv", ".py", ".txt"}:
        continue
    text = p.read_text(encoding="utf-8", errors="replace")
    for label, rx in patterns.items():
        for m in rx.finditer(text):
            errors.append(f"{p.relative_to(ROOT)}: possible {label}: {m.group(0)}")

# Storage decision recorded: no file may still be waiting on it
for p in sorted(ROOT.rglob("*")):
    if p.is_file() and ".git" not in p.parts and p.suffix in {".md", ".csv"}:
        if "pending storage decision" in p.read_text(encoding="utf-8").lower():
            errors.append(f"{p.relative_to(ROOT)}: still says 'pending storage decision' after the 2026-12-20 local-only decision")
if not (ROOT / "docs" / "07-hands-on-evidence-runbook.md").exists():
    errors.append("runbook docs/07-hands-on-evidence-runbook.md missing")

if errors:
    print("FAIL")
    print("\n".join(errors))
    sys.exit(1)
from collections import Counter
print("PASS: all registers parse")
print(f"SoA rows: {len(soa)}; status: {dict(Counter(r['implementation_status'] for r in soa))}")
print(f"Risks: {len(risks)}; levels: {dict(Counter(r['risk_level'] for r in risks))}")
print(f"Assets: {len(assets)}; SOC 2 crosswalk rows: {len(xw)}; POA&M items: {len(poam)} ({dict(Counter(r['status'] for r in poam))})")
