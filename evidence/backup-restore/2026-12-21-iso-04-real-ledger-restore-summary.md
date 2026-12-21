---
title: ISO-04 Real Ledger Backup Restore Test, Sanitized Summary
date: 2026-12-21
status: Draft
owner: Lamont
---

# ISO-04 real ledger backup restore test: sanitized summary

- **Date:** 2026-12-21, 4:58 PM ET
- **Method:** the 2 backup copies were copied (read-only, permissions kept) to a temporary folder outside the ledger folder. Each restored copy was hashed with SHA-256 and compared with the original backup. The temporary folder was then deleted. Nothing in the ledger folder was changed.
- **Result: PASS**
- **Backup copies tested:** 2
- **Restored copies match the originals (SHA-256):** yes, 2 of 2
- **Permissions kept on the restored copies:** yes, 600
- **Temporary copy deleted:** yes
- **Limits:** this shows the backup copies can be copied and verified intact. The backups still sit in the same folder as the ledger, there is no backup schedule, and there is no copy outside the shared workspace (ISO-14, deferred by the owner).
- **Raw output:** kept internally, not committed, because it contains hashes, file names and paths.
