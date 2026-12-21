---
title: Hands-on Evidence Runbook (ISO-02 access check, ISO-04 backup and restore test, ISO-05 integrity and log review)
date: 2026-12-20
status: Draft (practice run completed by the owner; evidence reviewed 2026-12-21, see ../evidence/review-2026-12-21.md)
owner: Lamont
---

# 07 Hands-on evidence runbook

You run three short checks yourself, on **made-up (synthetic) copies** of ledger files. Nothing here touches the real ledger,
costs money, needs an account, or changes any setting outside a practice folder in your home folder.

**Time:** about 60 to 90 minutes for all 30 steps. You can stop at any "Stop here" line and come back later.

## Before you start

**Practice run only.** This is a **practice run in the Ubuntu VM (Ubuntu 24.04 arm64 in UTM) on synthetic data**.
The production run ledger is **not** on your Mac or in the VM. It is on a shared, persistent Linux workspace used by your AI assistants
(local, not cloud storage). Nothing in this runbook reads, copies or changes the real ledger. Results from this practice run show that you can
perform the checks; they do not by themselves prove how the production ledger is protected.

The commands are written for the VM. Your Mac is used only to start the VM, take screenshots and collect the evidence files.

**Ground rules**

- Synthetic files only. Never copy real settlements, load numbers, amounts or names into the practice folder.
- Type or paste only the command shown. Each block is labeled **[IN THE VM]** or **[ON YOUR MAC]**. Never mix them.
- Lines starting with `#` inside a block are comments. They are safe to paste; the shell ignores them.

**Redaction reminder (before anything is committed):** screenshots and output must not show hostnames, usernames, IP addresses or email addresses.
Your shell prompt often shows your username and the machine name. If it does, crop or blur that part of the screenshot.
The commands below avoid printing your username on purpose.

## Learning legend: which check shows which ISO 27001 control

| Check | Annex A control (2022, title paraphrased) | What the check shows |
|---|---|---|
| ISO-02 access check | **A.5.15** Access control rules; **A.8.3** Restricting access to information | Only the owner account can open the store folder and files |
| ISO-02 access check | **A.5.18** Granting and reviewing access rights; **A.8.2** Privileged access; **A.5.16** Identity management | Who has accounts on the machine, and whether any extra account could reach the files |
| ISO-04 backup and restore | **A.8.13** Information backup | A backup exists and a restore from it really works |
| ISO-04 backup and restore | **A.5.30** ICT readiness for continuity | Records can be recovered after a loss |
| ISO-05 integrity and log review | **A.8.15** Logging; **A.8.16** Monitoring activities | The audit log records every stored file, and a review spots changes |
| ISO-05 integrity and log review | **A.5.33** Protection of records; **A.5.28** Collection of evidence | Stored originals are unchanged and can serve as evidence |

Note: with local-only storage, a good restore test shows the backup works. It does **not** prove there is an offsite copy. That gap is tracked as risk R-15 and POA&M ISO-14.

## Words used in this runbook

- **`ls -l` shows owner names.** That is why this runbook uses `ls -1` (names only) and `stat` when output is saved or screenshotted.
- **Terminal**: the app where you type commands. On the Mac it is Terminal (zsh). In the VM it is the Ubuntu terminal.
- **Permission**: who may read, change or open a file or folder. Shown like `drwx------`. `d` means folder; `rwx` means the owner can read, write and open it; the six `-` mean nobody else can.
- **700 / 600**: the same permissions written as numbers. 700 = only the owner can use the folder. 600 = only the owner can read and change the file.
- **SHA-256 fingerprint (hash)**: a long code calculated from a file's contents. If even one character in the file changes, the code changes.
- **Manifest**: a list of file names with their SHA-256 fingerprints, saved when files were stored.
- **Audit log**: a diary file where each line records one event, such as "file stored".
- **tar archive**: one file that bundles a folder and keeps its permissions. Used here as the backup.

## Where evidence goes and how to name it

Work happens in a practice folder `~/iso-evidence-lab` in the VM. Finished evidence is copied into this repository:

| Check | Folder in the repo | File names |
|---|---|---|
| ISO-02 | `evidence/access-control/` | `YYYY-MM-DD-iso-02-permissions.txt`, `YYYY-MM-DD-iso-02-accounts.txt`, `YYYY-MM-DD-iso-02-screenshot-01.png` |
| ISO-04 | `evidence/backup-restore/` | `YYYY-MM-DD-iso-04-restore-test.txt`, `YYYY-MM-DD-iso-04-screenshot-01.png` |
| ISO-05 | `evidence/log-review/` | `YYYY-MM-DD-iso-05-integrity-check.txt`, `YYYY-MM-DD-iso-05-tamper-demo.txt`, `YYYY-MM-DD-iso-05-review-note.md`, `YYYY-MM-DD-iso-05-screenshot-01.png` |

Use the date you ran the check, for example `2026-12-21-iso-02-permissions.txt`.

---

## Part A: Set up (steps 1 to 6)

### Step 1 [ON YOUR MAC]

Open the UTM app and start the Ubuntu VM. Log in to the VM as usual.

### Step 2 [IN THE VM]

Open the Terminal app in Ubuntu. Check which system you are in:

```bash
uname -s
```

What it does: prints the name of the operating system.
Good result: `Linux`. If it says `Darwin`, you are on the Mac; switch to the VM terminal.

### Step 3 [IN THE VM]

Check that the tools you need are installed:

```bash
command -v sha256sum tar stat ls
```

What it does: looks for each tool and prints where it lives.
Good result: four lines, one path per tool. If a tool is missing, stop and tell us. Do not install anything.

### Step 4 [IN THE VM]

Create the practice folders:

```bash
mkdir -p ~/iso-evidence-lab/ledger-store/originals ~/iso-evidence-lab/backup ~/iso-evidence-lab/evidence-out
cd ~/iso-evidence-lab
ls -1
```

What it does: makes a practice folder in your home folder with a fake "ledger store", a backup folder and an output folder, then lists the names.
Good result: three folders: `backup`, `evidence-out`, `ledger-store`.

### Step 5 [IN THE VM]

Create the synthetic sample files:

```bash
cd ~/iso-evidence-lab/ledger-store
printf 'SYNTHETIC gate ticket\nload: SYN-0001\nactivity: out-gate\n' > originals/gate-ticket-SYN-0001.txt
printf 'SYNTHETIC bill of lading\nload: SYN-0001\n' > originals/bol-SYN-0001.txt
printf 'SYNTHETIC fuel receipt\ngallons: 00.0\namount: 0.00\n' > originals/fuel-SYN-0001.txt
printf 'SYNTHETIC weekly settlement\ncheck: SYN-CHK-0001\nload SYN-0001 paid\n' > originals/settlement-SYN-W01.txt
printf 'load_number,status,note\nSYN-0001,matched,synthetic example\n' > run_ledger-SYNTHETIC.csv
ls -1 originals
```

What it does: writes five small text files with made-up content. They stand in for the gate ticket, bill of lading, fuel receipt, settlement and ledger CSV.
Good result: four files listed under `originals`, all named with `SYN`.

### Step 6 [IN THE VM]

Create the manifest and the audit log, and lock down permissions:

```bash
cd ~/iso-evidence-lab/ledger-store
sha256sum originals/* > manifest.sha256
for f in originals/*; do printf '{"time":"%s","event":"stored","file":"%s"}\n' "$(date '+%Y-%m-%dT%H:%M:%S%z')" "$f" >> audit_log.jsonl; done
chmod 700 ~/iso-evidence-lab/ledger-store ~/iso-evidence-lab/ledger-store/originals
chmod 600 originals/* manifest.sha256 audit_log.jsonl run_ledger-SYNTHETIC.csv
cat manifest.sha256
wc -l audit_log.jsonl
```

What it does: saves a SHA-256 fingerprint for each original in `manifest.sha256`; writes one audit-log line per stored file;
then sets the folders to 700 and the files to 600 (owner only).
Good result: four manifest lines (a 64-character code and a file name each), and `4 audit_log.jsonl`.

**Stop here.** Setup is done. Take a break if you like.

---

## Part B: ISO-02 access-permission check (steps 7 to 13)

### Step 7 [IN THE VM]

Show the folder permissions:

```bash
cd ~/iso-evidence-lab
stat -c '%a %A %n' ledger-store ledger-store/originals
```

What it does: shows the permissions of the two folders, as a number and as letters, without printing the owner's name.
Good result: both lines read `700 drwx------`.

### Step 8 [IN THE VM]

Show the file permissions in number form:

```bash
cd ~/iso-evidence-lab/ledger-store
stat -c '%a %A %n' originals/* manifest.sha256 audit_log.jsonl run_ledger-SYNTHETIC.csv
```

What it does: prints each file's permissions as a number, as letters, and the file name. It does not print the owner's name.
Good result: every line starts with `600 -rw-------`.

### Step 9 [IN THE VM]

Save the permission evidence to a file:

```bash
cd ~/iso-evidence-lab/ledger-store
D=$(date +%F)
{ echo "ISO-02 access-permission check (synthetic data)"; date
  stat -c '%a %A %n' . originals
  stat -c '%a %A %n' originals/* manifest.sha256 audit_log.jsonl run_ledger-SYNTHETIC.csv
} > ../evidence-out/$D-iso-02-permissions.txt
cat ../evidence-out/$D-iso-02-permissions.txt
```

What it does: puts today's date in `D`, writes the permission results into a dated text file, and shows it.
Good result: the file lists `700 drwx------` for the folders and `600 -rw-------` for each file.

### Step 10 [IN THE VM]

Count the user accounts on the VM:

```bash
awk -F: '$3 >= 1000 && $3 < 65534 {print $1}' /etc/passwd | wc -l
```

What it does: counts the normal login accounts (system accounts are skipped) and prints only the number, not the names.
Good result: `1`, meaning only your own login account. More than 1 is not automatically wrong, but note it for review.

### Step 11 [IN THE VM]

Save the account count, not the names:

```bash
D=$(date +%F)
N=$(awk -F: '$3 >= 1000 && $3 < 65534 {print $1}' /etc/passwd | wc -l)
echo "ISO-02: number of normal login accounts on the VM: $N" > ~/iso-evidence-lab/evidence-out/$D-iso-02-accounts.txt
cat ~/iso-evidence-lab/evidence-out/$D-iso-02-accounts.txt
```

What it does: counts the login accounts and writes only the number.
Good result: a line such as `number of normal login accounts on the VM: 1`. More than 1 is not automatically wrong, but write it down for review.

### Step 12 [ON YOUR MAC]

Take a screenshot of the VM terminal showing the output of steps 7 and 8.
On a Mac: press Shift + Command + 4, then drag over the terminal window.
Check the screenshot: crop out the prompt if it shows your username or the machine name.

### Step 13 [IN THE VM]

Compare with the roles in `docs/04-roles-and-responsibilities.md`:

- Only the owner should be able to read and change the store.
- Finance reviewer: read only, and only if a separate account exists.
- Technical operator: no retention-bypass rights.

Write one sentence in the permissions file saying whether the result matches. Use `nano` or any text editor in the VM, or add the sentence later on the Mac.

**Stop here.** ISO-02 is done.

---

## Part C: ISO-04 backup and restore test (steps 14 to 21)

### Step 14 [IN THE VM]

Make the backup:

```bash
cd ~/iso-evidence-lab
D=$(date +%F)
tar -czpf backup/ledger-backup-$D.tar.gz ledger-store
ls -1 backup
sha256sum backup/ledger-backup-$D.tar.gz
```

What it does: packs the whole `ledger-store` folder into one compressed archive (`tar`), keeping permissions (`-p`), lists it, and fingerprints the archive.
Good result: one file `ledger-backup-YYYY-MM-DD.tar.gz` in `backup`, and one fingerprint line.

### Step 15 [IN THE VM]

Look inside the backup without unpacking it:

```bash
cd ~/iso-evidence-lab
tar -tzf backup/ledger-backup-$(date +%F).tar.gz
```

What it does: lists the names of what the archive contains, without unpacking it.
Good result: all four originals, the manifest, the audit log and the CSV are listed.

### Step 16 [IN THE VM]

Restore into a clean folder:

```bash
cd ~/iso-evidence-lab
mkdir restore-test
tar -xzpf backup/ledger-backup-$(date +%F).tar.gz -C restore-test
ls -1 restore-test/ledger-store
```

What it does: creates an empty folder and unpacks the backup into it. The original `ledger-store` is not touched.
Good result: `restore-test/ledger-store` contains `originals`, `manifest.sha256`, `audit_log.jsonl` and `run_ledger-SYNTHETIC.csv`.

### Step 17 [IN THE VM]

Check the restored files against the manifest:

```bash
cd ~/iso-evidence-lab/restore-test/ledger-store
sha256sum -c manifest.sha256
stat -c '%a %A %n' . originals originals/* manifest.sha256
```

What it does: recalculates each restored file's fingerprint and compares it with the manifest; then shows restored permissions.
Good result: every line ends with `: OK`, and permissions are still `700` for folders and `600` for files.

### Step 18 [IN THE VM]

Save the restore-test evidence:

```bash
cd ~/iso-evidence-lab/restore-test/ledger-store
D=$(date +%F)
{ echo "ISO-04 backup and restore test (synthetic data)"; date
  ls -1 ../../backup
  sha256sum -c manifest.sha256
  stat -c '%a %A %n' . originals originals/*
} > ../../evidence-out/$D-iso-04-restore-test.txt
cat ../../evidence-out/$D-iso-04-restore-test.txt
```

What it does: writes the backup listing, the check results and the permissions into a dated file.
Good result: the file shows four `OK` lines.

### Step 19 [ON YOUR MAC]

Screenshot the VM terminal showing the `sha256sum -c` result from step 17. Crop out the prompt if it shows your username or machine name.

### Step 20 [IN THE VM]

Write down two facts for the record:

- Where the backup is kept. For this practice it is the same VM, which is fine for a test, but a real backup should be on a separate medium.
- Whether a copy exists away from the machine. If not, that is the known gap R-15 / ISO-14. Write "no offsite copy yet".

### Step 21 [IN THE VM]

Optional, only if you have an external drive you already own and it is OK to use: copy the archive to it and repeat steps 16 and 17 from that copy.
Do not buy anything for this. Skip this step if unsure.

**Stop here.** ISO-04 is done.

---

## Part D: ISO-05 file-integrity and log review (steps 22 to 27)

### Step 22 [IN THE VM]

Check the stored originals against the manifest:

```bash
cd ~/iso-evidence-lab/ledger-store
sha256sum -c manifest.sha256
```

What it does: recalculates each stored file's fingerprint and compares it with the manifest.
Good result: four lines ending in `: OK`.

### Step 23 [IN THE VM]

Check the audit log is complete:

```bash
cd ~/iso-evidence-lab/ledger-store
wc -l audit_log.jsonl manifest.sha256
grep -c '"event":"stored"' audit_log.jsonl
cat audit_log.jsonl
```

What it does: counts lines in the audit log and manifest, counts "stored" events, and shows the log.
Good result: 4 lines in each file, 4 stored events, and one log line per original.

### Step 24 [IN THE VM]

Save the integrity evidence:

```bash
cd ~/iso-evidence-lab/ledger-store
D=$(date +%F)
{ echo "ISO-05 integrity and log review (synthetic data)"; date
  sha256sum -c manifest.sha256
  wc -l audit_log.jsonl manifest.sha256
} > ../evidence-out/$D-iso-05-integrity-check.txt
cp audit_log.jsonl ../evidence-out/$D-iso-05-audit-log-synthetic.jsonl
```

What it does: saves the check results and a copy of the synthetic audit log.
Good result: no error messages.

### Step 25 [IN THE VM]

Tamper demo, on the **restored copy only**:

```bash
cd ~/iso-evidence-lab/restore-test/ledger-store
echo "changed" >> originals/bol-SYN-0001.txt
sha256sum -c manifest.sha256
```

What it does: adds a word to one restored file, then re-runs the check.
Good result: `originals/bol-SYN-0001.txt: FAILED` and a warning that one checksum did not match. A FAILED here is what you want: it proves the check catches changes.

### Step 26 [IN THE VM]

Save the tamper-demo result:

```bash
cd ~/iso-evidence-lab/restore-test/ledger-store
D=$(date +%F)
{ echo "ISO-05 tamper demo on restored copy (synthetic data)"; date
  sha256sum -c manifest.sha256
} > ../../evidence-out/$D-iso-05-tamper-demo.txt 2>&1
cat ../../evidence-out/$D-iso-05-tamper-demo.txt
```

What it does: saves the FAILED result, including the warning line.
Good result: the file shows one `FAILED` line.

### Step 27 [IN THE VM]

Write the review note:

```bash
cd ~/iso-evidence-lab/evidence-out
D=$(date +%F)
cat > $D-iso-05-review-note.md <<'EOF'
# ISO-05 review note (synthetic data)

- Date of review:
- Integrity check: all OK? (yes/no)
- Audit log complete: one stored event per original? (yes/no)
- Tamper demo: change detected as FAILED? (yes/no)
- Anything odd:
- Append-only note: local files can still be edited or deleted; the hash check detects change but does not prevent it.
- Follow-up:
EOF
ls -1
```

What it does: creates a short note template. Open it with `nano $D-iso-05-review-note.md`, fill in the blanks, save (Ctrl+O, Enter) and exit (Ctrl+X).
Good result: the note is filled in.

**Stop here.** ISO-05 is done.

---

## Part E: Collect, check and hand off (steps 28 to 30)

### Step 28 [IN THE VM]

Bundle the evidence into one file:

```bash
cd ~/iso-evidence-lab
tar -czf evidence-out.tar.gz evidence-out
ls -1 evidence-out evidence-out.tar.gz
```

What it does: packs the output folder so it is easy to move.
Good result: `evidence-out.tar.gz` plus the dated evidence files listed.

### Step 29 [ON YOUR MAC]

Get the evidence onto the Mac by the method you normally use to move files out of the VM (for example a UTM shared folder), and save the screenshots.
Put the files in this repository under the folders in the table above:
`evidence/access-control/`, `evidence/backup-restore/`, `evidence/log-review/`.
Rename screenshots to the names in that table.
If you are not sure how to move files out of the VM, stop and ask; do not email the files anywhere.

### Step 30 [ON YOUR MAC]

Redaction check before anything is committed:

- Open each text file and screenshot. Look for hostnames, usernames, IP addresses, email addresses, or any real financial data.
- Remove or blur anything you find.
- Tell us when the files are in place. We will run the repository check and review them before any local commit. Nothing is pushed without your OK.

**Stop here.** All three checks are done. The POA&M items ISO-02, ISO-04 and ISO-05 stay Open until the evidence is reviewed.
