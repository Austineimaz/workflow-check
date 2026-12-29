# Workflow Check

Catch missing handoff details and skipped steps in a Markdown runbook before
review. This offline command checks document structure. It cannot verify that
instructions are safe, complete or executable.

## Quick start

Install Python 3.11–3.14 and copy this directory. No package installation, account,
network connection or configuration is needed. From inside the directory run

    python3 check.py example.md
    python3 -m unittest -v

On Windows use py -3 in place of python3. A valid document prints
"Workflow structure OK" and returns 0. Change step 2 to 3 in a copy to see a
line diagnostic on stderr and exit 1. Usage and file errors return 2.
In CI, run the first command with the path to your runbook and check its exit code.

## Format

Start with [example.md](example.md). Use each of these exact headings once,
in any order, with at least one content line each.

| Heading | Expected lines |
| --- | --- |
| ## Trigger | Free text describing when to start |
| ## Workflow Steps | Consecutive numbers from 1, a period, a space and text |
| ## Inputs | A dash, a space and text per input |
| ## Outputs | A dash, a space and text per output |

Use one line per item. Surrounding whitespace, blank lines and standalone
horizontal rules written as three dashes are ignored. A hash heading ends
the current section. Other sections are skipped. This is a line-based format.
Avoid embedded markup, wrapped lists, HTML comments and fenced blocks.
The checker rejects fence markers at the start of a trimmed line.
Supply a trusted regular UTF-8 file up to 1 MiB without NUL bytes.
A UTF-8 byte order mark is accepted.

Unreleased review copy. No public licence granted.

## Limits and examples

Try `python3 check.py example-build.md` for a second valid runbook.
Use `python3 check.py -- -draft.md` for a filename starting with a dash.
Save files with LF or CRLF endings. Keep each document at or below 10,000
lines. More lines produce exit 1. At most 20 diagnostics and an omission
notice are printed. Use a single space after the two hashes. Variants of
required headings with different case, missing spaces or trailing hashes
are rejected. HTML comment openers anywhere are unsupported. Lines beginning
with two hashes delimit sections even without a space. This format does
not try to reproduce the rendering of a Markdown viewer.

For automation, run `python3 -I -B check.py example.md` from a trusted
copy. The CI configuration targets Python 3.11 and 3.14 on Linux, Windows
and macOS. See [security](SECURITY.md), [contributing](CONTRIBUTING.md)
and [changes](CHANGELOG.md).
