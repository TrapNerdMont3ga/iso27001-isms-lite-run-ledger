---
title: Ledger Change Log Procedure (ISO-17), Draft
date: 2026-12-21
status: Draft (approved by owner 2026-12-21; not yet in use)
owner: Lamont
---

# 08 Ledger change log procedure (ISO-17)

> **Learning legend.** A **detective control** does not stop a change; it makes sure a change is noticed and can be checked afterwards.
> A **SHA-256 hash** is a fingerprint of a file: if the file changes, the fingerprint changes. A **diff** shows which lines were added or removed.
> This control is detective because all assistants share one OS account, so the file system cannot enforce who writes.

## Who and when

- The **finance assistant** is the only writer to the production ledger. The matcher only suggests matches and never writes.
- Run this **after every write** to the production ledger, including corrections.
- Owner approval: 2026-12-21. Status: approved, in progress. Test on a synthetic copy before first use on the real ledger.

## Before the write

1. Record the current fingerprint and row count:
   `sha256sum <ledger file>` and count data rows (total lines minus the header).

## After the write

2. Record the new fingerprint and row count the same way.
3. Compare with the previous version (the latest backup copy, or the copy saved before the write) using `diff`. Count added, removed and changed lines. **Do not copy amounts, load numbers or names into the change log.**
4. Append **one line** to the change log kept beside the ledger:

```
timestamp_ET, writer_role, reason, sha256_before, sha256_after, rows_before, rows_after, lines_added, lines_removed, lines_changed
```

   - `writer_role` is a role, for example "finance assistant", never a personal name.
   - `reason` is short, for example "weekly settlement match" or "correction approved by owner".
5. Keep the change log append-only: add lines at the end, never edit or delete earlier lines. Permissions: file 600, in the ledger folder (700).
6. If a write happened without a change-log entry, or the fingerprint changed with no entry, record that as an exception in the review note.

## Review

- **Weekly** (after the Thursday settlement match) and at each scheduled integrity check: confirm every fingerprint change in the ledger matches a change-log entry, and every entry names the finance assistant as writer.
- Flag any entry with another writer role, any unexplained fingerprint change, or missing entries.
- The owner reviews flagged items. Findings go to the POA&M or corrective actions.
- Record the review in a short note: date, entries checked, exceptions, follow-up.

## Limits

- The log is self-reported by the writer. It shows what changed and when, not which assistant actually ran the write, because all assistants share one account.
- It detects changes; it does not prevent them.
