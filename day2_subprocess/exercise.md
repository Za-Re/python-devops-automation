# Day 2 Exercise: `check_tool_version.py`

## Requirements

1. Takes a required `--tool` CLI argument (name of a CLI tool to check, e.g. `git`, `aws`, `terraform`).
2. Runs `<tool> --version` using `subprocess.run`.
3. If the tool isn't installed (`FileNotFoundError`), print a clear message and return `1`.
4. If the command runs but returns a nonzero exit code, print the captured stderr and return `1`.
5. If it succeeds, print the first line of stdout (the version string) and return `0`.

Use the list form of `subprocess.run` (e.g. `[args.tool, '--version']`), not a shell string — never use `shell=True` with user-supplied input.

## Design Questions and Potential Decisions

- **List vs. shell string**: why does passing arguments as a list to `subprocess.run` (instead of building one shell string with `shell=True`) prevent shell injection, even if the tool name contains characters like `;`?
- **Empty stdout on success**: if a command exits `0` but prints nothing to stdout, is that a case worth guarding against separately, or fine to ignore? What real-world case might make no output produced?

**List vs. shell string:**

With a list, `subprocess.run` executes the program directly — each list element is passed as a literal argument to that one program, with no shell involved to interpret it. `shell=True `instead hands the whole string to `/bin/sh`, which does understand characters like `;`, `|`, `&&` as command separators/operators. So a tool name like `git; rm -rf /` passed as a list element is just one long, literal (and nonexistent) program name — it fails with `FileNotFoundError`. The same string passed to a shell would be parsed as two separate commands and both would run. The list form removes the shell as a parsing step entirely, so there's nothing left to inject into.

**Empty stdout on success:**

Worth guarding against — an empty successful result can silently produce a script that "worked" but reported nothing useful, especially when the next line of code assumes there's at least one line of output (e.g. `.splitlines()[0]` would raise `IndexError` on empty stdout). Real-world case: some tools print version info to stderr instead of stdout even on success, or a wrapper/alias might swallow output. Treating "0 output" as its own explicit error case turns a confusing crash (or worse, silent success with no info) into a clear, actionable message.

