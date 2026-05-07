from __future__ import annotations

from dataclasses import dataclass, field

import yaml

from .providers import get_provider
from .scoring import ScorerResult, score


@dataclass
class EvalCase:
    id: str
    prompt: str
    expected: str
    scorer: str
    tags: list[str] = field(default_factory=list)


@dataclass
class EvalResult:
    case: EvalCase
    response: str
    scorer_result: ScorerResult
    model: str
    input_tokens: int
    output_tokens: int


@dataclass
class EvalSuite:
    name: str
    provider: str
    model: str
    cases: list[EvalCase]
    max_tokens: int = 1024


def load_suite(path: str) -> EvalSuite:
    with open(path) as f:
        data = yaml.safe_load(f)

    cases = [
        EvalCase(
            id=c["id"],
            prompt=c["prompt"],
            expected=str(c["expected"]),
            scorer=c.get("scorer", "contains"),
            tags=c.get("tags", []),
        )
        for c in data["evals"]
    ]
    return EvalSuite(
        name=data["name"],
        provider=data["provider"],
        model=data["model"],
        cases=cases,
        max_tokens=data.get("max_tokens", 1024),
    )


def run_suite(suite: EvalSuite) -> list[EvalResult]:
    provider = get_provider(suite.provider)
    results: list[EvalResult] = []

    for case in suite.cases:
        completion = provider.complete(
            case.prompt, model=suite.model, max_tokens=suite.max_tokens
        )
        scorer_result = score(completion.text, case.expected, case.scorer)
        results.append(
            EvalResult(
                case=case,
                response=completion.text,
                scorer_result=scorer_result,
                model=completion.model,
                input_tokens=completion.input_tokens,
                output_tokens=completion.output_tokens,
            )
        )

    return results
