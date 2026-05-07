import pytest
import yaml

from evalbench.runner import load_suite


@pytest.fixture
def suite_file(tmp_path):
    data = {
        "name": "Test Suite",
        "provider": "anthropic",
        "model": "claude-haiku-4-5-20251001",
        "evals": [
            {
                "id": "q1",
                "prompt": "What is 2+2?",
                "expected": "4",
                "scorer": "contains",
            },
            {
                "id": "q2",
                "prompt": "Capital of France?",
                "expected": "Paris",
                "scorer": "exact",
                "tags": ["geo"],
            },
        ],
    }
    path = tmp_path / "suite.yaml"
    path.write_text(yaml.dump(data))
    return str(path)


def test_load_suite_name(suite_file):
    assert load_suite(suite_file).name == "Test Suite"


def test_load_suite_provider(suite_file):
    assert load_suite(suite_file).provider == "anthropic"


def test_load_suite_case_count(suite_file):
    assert len(load_suite(suite_file).cases) == 2


def test_load_suite_case_fields(suite_file):
    suite = load_suite(suite_file)
    q2 = next(c for c in suite.cases if c.id == "q2")
    assert q2.expected == "Paris"
    assert q2.scorer == "exact"
    assert "geo" in q2.tags


def test_load_suite_default_scorer(suite_file):
    suite = load_suite(suite_file)
    q1 = next(c for c in suite.cases if c.id == "q1")
    assert q1.scorer == "contains"


def test_load_suite_default_max_tokens(suite_file):
    assert load_suite(suite_file).max_tokens == 1024


def test_load_suite_custom_max_tokens(tmp_path):
    data = {
        "name": "T",
        "provider": "openai",
        "model": "gpt-4o-mini",
        "max_tokens": 256,
        "evals": [{"id": "x", "prompt": "hi", "expected": "hi"}],
    }
    path = tmp_path / "s.yaml"
    path.write_text(yaml.dump(data))
    assert load_suite(str(path)).max_tokens == 256


def test_load_suite_missing_file():
    with pytest.raises(FileNotFoundError):
        load_suite("/nonexistent/path/suite.yaml")


def test_load_suite_expected_coerced_to_str(tmp_path):
    data = {
        "name": "T",
        "provider": "anthropic",
        "model": "claude-haiku-4-5-20251001",
        "evals": [{"id": "n", "prompt": "2+2", "expected": 4}],
    }
    path = tmp_path / "s.yaml"
    path.write_text(yaml.dump(data))
    suite = load_suite(str(path))
    assert suite.cases[0].expected == "4"
