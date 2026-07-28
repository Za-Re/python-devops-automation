# Day 1 Exercise: `check_env.py`

## Requirements

1. Determine which environment to operate on, following precedence: explicit `--env` flag beats `ENVIRONMENT` env var beats nothing.
2. `--env` should only accept `dev`, `staging`, or `prod` — invalid values should be rejected automatically.
3. If neither `--env` nor `ENVIRONMENT` is set, print a clear error and return exit code `1`.
4. Support a `--verbose` flag — when set, print which source the value came from (CLI flag vs. env var).
5. On success, print `"Operating on environment: <env>"` and return `0`.

## Design Questions and Potential Decisions

- **Empty string edge case**: what should happen if `ENVIRONMENT` is set but empty (`ENVIRONMENT=""`)? Should that count as "set" or as "not provided"? (Decision: treat it as not provided — an empty value isn't a usable environment name, and silently proceeding with `env=""` would be a silent failure.)
- **`argparse` validation vs. manual validation**: when you need to restrict input to a fixed set of values, is it better to validate manually with an `if`, or let `argparse`'s `choices` parameter reject invalid input before your code even runs?

**Empty string edge case (ENVIRONMENT=""):**

Treat it as not provided. An empty string is technically "set" from `os.environ`'s point of view, but it's not a usable value — proceeding with `env=""` would print something like `"Operating on environment: "`, which looks like success while being meaningless. Checking truthiness (`if env_from_var:`) rather than just presence (`if 'ENVIRONMENT' in os.environ:`) catches this for free, since empty strings are falsy in Python

**argparse `choices` vs. manual validation:**

Prefer `choices` when the library supports it. It rejects bad input before your code runs at all, gives a consistent, auto-generated error message and `--help` text for free, and removes a branch of logic you'd otherwise have to write and test yourself. Manual `if` validation is for cases `choices` can't express.

