# Day 3 Exercise

## `cleanup_old_logs.py`

This one ties Day 1's argparse/dry-run patterns together with Day 3's filesystem material — a realistic small ops script.

## Requirements

1. Required `--directory` argument — the folder to scan.
2. Required `--days` argument (integer) — delete files not modified in this many days.
3. Optional `--pattern` argument, defaulting to `"*.log"` — which files to consider.
4. Optional `--dry-run` flag — when set, print what would be deleted but don't actually delete anything.
5. If `--directory` doesn't exist, print a clear error and return `1`.
6. Otherwise, find matching files older than `--days`, and either:
   - print each one as `"Would delete: X"` (dry-run), or
   - actually delete it and print `"Deleted: X"` (real run)
7. At the end, print a summary count: `"3 file(s) would be deleted"` or `"3 file(s) deleted"`.
8. Return `0` on success.

## Design questions to decide before starting

Should `--directory` not existing be a `1`-returning error (like we've done for missing files/tools so far), or should "0 matching files found" be treated as a normal, successful, boring outcome?

Think about which of those two scenarios represents something actually *wrong* versus something that's just... true.

### Possible De

- `--directory` not existing → **error, return 1**. A missing directory is most likely
  a typo or misconfiguration — something actually wrong with how the script was invoked. Failing loudly here helps catch mistakes early rather than silently doing nothing.
- **0 matching files found** → **not an error, return 0**. A directory with no old logs
  to clean up is a perfectly normal, expected state — it just means there was nothing to
  do this run. Treating it as a failure would make the script noisy and unreliable when
  run repeatedly (e.g. via cron), since "nothing to clean up" is common and not a problem.

The distinction: a nonexistent directory means *the script's assumptions were wrong*;
zero matching files means *the assumptions were right, and there was simply nothing to act on*.