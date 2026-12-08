"""Fix 5 (cheap, deterministic check before the critic call).

Extracts every number, percentage, and month+year date mentioned in a draft and
checks whether each one appears somewhere in the raw source data Cortex pulled. If
a number/date shows up in the draft but nowhere in the source, that's a strong
signal of a fabricated figure, the exact 68%-vs-41% case, and we can catch it in
code for free, instantly, before paying for an LLM critic call at all.

Deliberately crude: it checks containment of the digit string, not units or
semantics. It will have false positives (a correctly-rounded or reformatted number
that doesn't appear in the pulled data verbatim) and false negatives (a wrong
number that happens to appear elsewhere in the source for an unrelated reason).
It is a fast pre-filter, not a replacement for the critic, if it finds nothing
wrong the critic still runs and still does the real semantic check.
"""

from __future__ import annotations

import re

_NUMBER_RE = re.compile(r"\b\d{1,3}(?:,\d{3})*(?:\.\d+)?%?\b")
_MONTH_YEAR_RE = re.compile(
    r"\b(January|February|March|April|May|June|July|August|September|October|"
    r"November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)\.?\s+\d{4}\b",
    re.IGNORECASE,
)

# Numbers too small/common to be worth flagging on their own (revision counts,
# step numbers, single-digit lists, etc.) — only numbers with 2+ digits or a %
# sign are treated as "claims" worth grounding.
_MIN_DIGITS_TO_FLAG = 2


def _normalize(num: str) -> str:
    return num.replace(",", "").replace("%", "").strip()


def _worth_flagging(num: str) -> bool:
    digits = _normalize(num).split(".")[0]
    return len(digits) >= _MIN_DIGITS_TO_FLAG or "%" in num


def find_ungrounded_claims(draft: str, source_data: str) -> list[str]:
    """Return a list of human-readable complaints for numbers/dates in `draft`
    that don't appear anywhere in `source_data`. Empty list = nothing to flag."""
    problems: list[str] = []

    for m in _NUMBER_RE.finditer(draft):
        raw = m.group(0)
        if not _worth_flagging(raw):
            continue
        normalized = _normalize(raw)
        if normalized not in source_data.replace(",", "").replace("%", ""):
            problems.append(
                f"draft states '{raw}' but that figure does not appear anywhere "
                f"in the pulled source data")

    for m in _MONTH_YEAR_RE.finditer(draft):
        raw = m.group(0)
        if raw.lower() not in source_data.lower():
            problems.append(
                f"draft states a date '{raw}' but that date does not appear "
                f"anywhere in the pulled source data")

    # De-dup while preserving order (same number quoted twice shouldn't double-count)
    seen = set()
    out = []
    for p in problems:
        if p not in seen:
            seen.add(p)
            out.append(p)
    return out
