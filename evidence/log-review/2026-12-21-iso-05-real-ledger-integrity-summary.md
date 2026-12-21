---
title: ISO-05 Real Ledger Integrity Baseline, Sanitized Summary
date: 2026-12-21
status: Draft
owner: Lamont
---

# ISO-05 real ledger integrity baseline: sanitized summary

- **Date:** 2026-12-21, 4:58 PM ET
- **Method:** read-only SHA-256 baseline of the production ledger and its backup copies, plus a permission check. File contents were not printed. Nothing in the ledger folder was changed.
- **Result: BASELINE CREATED** (first run, so there is nothing earlier to compare against)
- **Files in the baseline:** 3 (the ledger and 2 backup copies)
- **Permissions:** all 3 files are 600
- **Next run:** compare against this baseline. OK means unchanged. A change after a finance-assistant write is expected and should match a change-log entry once the ISO-17 change log is in use.
- **Review note:** see [2026-12-21-iso-05-real-ledger-review-note.md](2026-12-21-iso-05-real-ledger-review-note.md)
- **Raw baseline:** kept internally, not committed, because it contains hashes and file names.
