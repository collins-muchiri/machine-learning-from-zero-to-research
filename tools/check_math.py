#!/usr/bin/env python3
"""Math-delimiter lint for the MkDocs teaching site (docs/).

The site renders formulas with MathJax v3 via pymdownx.arithmatex
(generic: true), whose canonical delimiters are \\( \\) (inline) and
\\[ \\] (display). A repo-wide audit found legacy $$ ... $$ blocks in
Modules 02-03 and a few stray \\$\\{var\\} sequences that render as
literal text. This lint keeps new content clean without forcing a
mass rewrite of historical pages.

Checks (severity):
  error   : unterminated \\( \\) or \\[ \\] pairs in a file
  error   : ${...} sequences outside code fences (broken math syntax)
  warning : $$ ... $$ usage (accepted by MathJax config, but new
            content should use \\[ \\])

Usage:
    python tools/check_math.py [path ...]     # default: docs/
Exit status: 1 if any error is found; warnings alone pass.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

FENCE = re.compile(r"^\s*(```|~~~)")
INLINE = re.compile(r"\\\((?:.|\n)*?\\\)")
DISPLAY = re.compile(r"\\\[(?:.|\n)*?\\\]")
DOLLAR_BLOCK = re.compile(r"\$\$(?:.|\n)*?\$\$")
BROKEN_MATHVAR = re.compile(r"\$\{[A-Za-z_][A-Za-z0-9_]*\}")


def strip_code(text: str) -> str:
    """Remove fenced code blocks so prose-only math is checked."""
    out, in_fence = [], False
    for line in text.splitlines():
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append(line)
    return "\n".join(out)


def check_file(path: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    body = strip_code(path.read_text(encoding="utf-8"))

    for open_tok, close_tok, name in ((r"\(", r"\)", "inline"),
                                      (r"\[", r"\]", "display")):
        n_open = len(re.findall(re.escape(open_tok), body))
        n_close = len(re.findall(re.escape(close_tok), body))
        if n_open != n_close:
            errors.append(f"unbalanced {name} math delimiters "
                          f"({open_tok} x{n_open} vs {close_tok} x{n_close})")

    stripped = DOLLAR_BLOCK.sub("", INLINE.sub("", DISPLAY.sub("", body)))
    for m in BROKEN_MATHVAR.finditer(stripped):
        line = stripped.count("\n", 0, m.start()) + 1
        errors.append(f"line {line}: literal '{m.group(0)}' will not render "
                      "(use \\(x\\) style math or `code`)")

    if DOLLAR_BLOCK.search(body):
        n = len(DOLLAR_BLOCK.findall(body))
        warnings.append(f"{n} legacy $$ block(s): prefer \\[ ... \\] per "
                        "docs/module-development-standard.md")
    return errors, warnings


def main(argv: list[str]) -> int:
    roots = [Path(a) for a in argv[1:]] or [Path("docs")]
    files: list[Path] = []
    for root in roots:
        files.extend(sorted(root.rglob("*.md")) if root.is_dir() else [root])

    total_errors = 0
    for f in files:
        errors, warnings = check_file(f)
        for e in errors:
            print(f"ERROR   {f}: {e}")
        for w in warnings:
            print(f"warning {f}: {w}")
        total_errors += len(errors)

    print(f"checked {len(files)} markdown files: "
          f"{total_errors} error(s)")
    return 1 if total_errors else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
