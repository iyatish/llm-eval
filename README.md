# evalbench

[![CI](https://github.com/iyatish/llm-eval/actions/workflows/ci.yml/badge.svg)](https://github.com/iyatish/llm-eval/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A minimal CLI for running structured LLM evaluations defined in YAML. Define a suite of prompts with expected outputs, run them against any supported provider, and get a scored results table.

```
$ evalbench run examples/basic_eval.yaml

Running Basic Geography & Math (4 cases) against anthropic/claude-haiku-4-5-20251001…

╭─────────────┬──────┬───────────────────────┬───────────────────────────────╮
│ ID          │ Pass │ Response (truncated)  │ Detail                        │
├─────────────┼──────┼───────────────────────┼───────────────────────────────┤
│ geo-france  │  ✓   │ Paris                 │ response contains 'Paris'     │
│ geo-japan   │  ✓   │ Tokyo                 │ response contains 'Tokyo'     │
│ math-add    │  ✓   │ 4                     │ '4' == '4'                    │
│ math-prime  │  ✓   │ yes                   │ 'yes' == 'yes'                │
╰─────────────┴──────┴───────────────────────┴───────────────────────────────╯

4/4 passed  (100%)
```

## Install

```bash
pip install git+https://github.com/iyatish/llm-eval.git
```

For development:

```bash
git clone https://github.com/iyatish/llm-eval.git
cd llm-eval
pip install -e ".[dev]"
```

## Quickstart

**1. Set your API key:**

```bash
export ANTHROPIC_API_KEY=sk-ant-...
# or
export OPENAI_API_KEY=sk-...
```

**2. Write a suite file:**

```yaml
name: "My First Suite"
provider: anthropic
model: claude-haiku-4-5-20251001

evals:
  - id: capital
    prompt: "What is the capital of France? One word."
    expected: "Paris"
    scorer: contains
```

**3. Run it:**

```bash
evalbench run my_suite.yaml
```

## Suite Format

```yaml
name: string          # display name shown in results
provider: string      # "anthropic" or "openai"
model: string         # model ID (e.g. "claude-haiku-4-5-20251001", "gpt-4o-mini")
max_tokens: int       # optional, default 1024

evals:
  - id: string        # unique identifier for the case
    prompt: string    # user message sent to the model
    expected: string  # expected output (interpreted by scorer)
    scorer: string    # scoring strategy (see below)
    tags: [string]    # optional list of tags for filtering
```

### Scorers

| Scorer | Passes when |
|---|---|
| `contains` | `expected` appears anywhere in the response (case-insensitive) |
| `exact` | Response equals `expected` after trimming whitespace |
| `starts_with` | Response begins with `expected` (case-insensitive) |
| `regex` | `expected` (as a regex pattern) matches anywhere in the response |

## Commands

```
evalbench run <suite.yaml>
  Run all cases and print a scored results table.
  --tag, -t <tag>     Filter to cases with this tag
  --verbose, -v       Print full model responses

evalbench validate <suite.yaml>
  Check suite structure without making any API calls.
```

## Providers

| Provider | Env var | Example model |
|---|---|---|
| `anthropic` | `ANTHROPIC_API_KEY` | `claude-haiku-4-5-20251001` |
| `openai` | `OPENAI_API_KEY` | `gpt-4o-mini` |

## Development

```bash
pip install -e ".[dev]"
pytest          # run tests with coverage
ruff check .    # lint
```

Tests run in CI against Python 3.10, 3.11, and 3.12.

## License

MIT
