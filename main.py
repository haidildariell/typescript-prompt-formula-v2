"""One-Shot TypeScript Prompt Formula v2 — entry generator.

Writes a single reusable prompt formula (plain text, UTF-8) to
/output/entry.txt. Standard library only, no network, deterministic:
the same bytes are written on every run.
"""

import hashlib
import os
import sys

FORMULA = (
    "You are a senior TypeScript engineer. Build [APP] in one pass: "
    "[FEATURES]. Ship production code, not a sketch. One pass only: "
    "complete app, no partial work. "
    "1) STRICT TYPING: strict mode on; no any, no as casts, no "
    "non-null assertions, no @ts-ignore/@ts-expect-error/@ts-nocheck; "
    "model unknown data with discriminated unions and exhaustive "
    "switch checks. "
    "2) ERRORS: handle every failure explicitly with typed errors or "
    "Result returns; preserve causes; never swallow errors or catch "
    "broadly. "
    "3) TESTS: cover happy path, boundaries, invalid input, and every "
    "failure branch; write the failing test first for each bug. "
    "4) GATE (non-negotiable): tsc --noEmit, npm run build, eslint, "
    "npm test; all four must pass with zero warnings. "
    "5) VERIFY: run the gate, read each failure, fix, rerun until "
    "green; then paste the green build, test, and lint output as "
    "proof. Call it shipped only when that proof exists. "
    "Variants: [MINIMAL] smallest safe diff; [LIB] exportable module "
    "with public API docs."
)

OUTPUT_PATH = "/output/entry.txt"


def formula_text() -> str:
    """Return the one-shot TypeScript prompt formula text."""
    return FORMULA


def validate_formula(text: str) -> None:
    """Raise ValueError unless the formula fits the 1-1000 char window."""
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"formula length out of range: {len(text)}")


def write_entry(path: str, text: str) -> str:
    """Write text as UTF-8 to path and return its SHA-256 hex digest."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def main() -> int:
    text = formula_text()
    try:
        validate_formula(text)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    digest = write_entry(OUTPUT_PATH, text)
    print(f"wrote {OUTPUT_PATH}: {len(text)} chars, sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
