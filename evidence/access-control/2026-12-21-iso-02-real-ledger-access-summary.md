---
title: ISO-02 Real Ledger Access Check, Sanitized Summary
date: 2026-12-21
status: Draft
owner: Lamont
---

# ISO-02 real ledger access check: sanitized summary

- **Date:** 2026-12-21, 4:58 PM ET
- **Method:** read-only permission listing, account list and identity check on the production ledger folder. File contents were not read. Nothing in the folder was changed.
- **Result: PASS**
- **Ledger folder:** 700 (drwx------)
- **Files checked:** 3 (the ledger and 2 backup copies). All 3 are 600 (-rw-------).
- **Owner:** all 4 items (folder and 3 files) are owned by the shared assistant account.
- **Login accounts on the workspace:** 3 in total: root, the shared assistant account, and 1 other local account.
- **What this means:** 700/600 stops the other local account from entering the folder or reading the files. All AI assistants run as the same shared account, so these permissions do not separate one assistant from another. Who may write is still a procedural rule (only the finance assistant), tracked in ISO-15.
- **Raw output:** kept internally, not committed, because it contains account names and paths.
