from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Literal

ScorerName = Literal["exact", "contains", "starts_with", "regex"]


@dataclass
class ScorerResult:
    passed: bool
    score: float  # 0.0 – 1.0
    detail: str


def score(response: str, expected: str, scorer: ScorerName) -> ScorerResult:
    r = response.strip()
    e = expected.strip()

    if scorer == "exact":
        passed = r == e
        detail = f"'{r}' == '{e}'" if passed else f"'{r}' != '{e}'"
        return ScorerResult(passed=passed, score=float(passed), detail=detail)

    if scorer == "contains":
        passed = e.lower() in r.lower()
        detail = f"response {'contains' if passed else 'missing'} '{e}'"
        return ScorerResult(passed=passed, score=float(passed), detail=detail)

    if scorer == "starts_with":
        passed = r.lower().startswith(e.lower())
        detail = f"response {'starts with' if passed else 'does not start with'} '{e}'"
        return ScorerResult(passed=passed, score=float(passed), detail=detail)

    if scorer == "regex":
        match = re.search(e, r, re.IGNORECASE)
        passed = match is not None
        detail = f"regex '{e}' {'matched' if passed else 'no match'}"
        return ScorerResult(passed=passed, score=float(passed), detail=detail)

    valid = "exact, contains, starts_with, regex"
    raise ValueError(f"Unknown scorer: '{scorer}'. Valid options: {valid}")
