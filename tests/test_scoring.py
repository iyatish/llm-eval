import pytest

from evalbench.scoring import score


class TestExact:
    def test_pass(self):
        assert score("Paris", "Paris", "exact").passed

    def test_fail(self):
        assert not score("Paris, France", "Paris", "exact").passed

    def test_strips_whitespace(self):
        assert score("  Paris  ", "Paris", "exact").passed

    def test_score_is_1_on_pass(self):
        assert score("yes", "yes", "exact").score == 1.0

    def test_score_is_0_on_fail(self):
        assert score("no", "yes", "exact").score == 0.0

    def test_detail_contains_values(self):
        result = score("London", "Paris", "exact")
        assert "London" in result.detail
        assert "Paris" in result.detail


class TestContains:
    def test_pass(self):
        assert score("The capital is Paris.", "Paris", "contains").passed

    def test_case_insensitive(self):
        assert score("the capital is paris.", "Paris", "contains").passed

    def test_fail(self):
        assert not score("The capital is London.", "Paris", "contains").passed

    def test_expected_case_insensitive(self):
        assert score("PARIS is great", "paris", "contains").passed


class TestStartsWith:
    def test_pass(self):
        assert score("Paris is beautiful.", "Paris", "starts_with").passed

    def test_fail(self):
        assert not score("The city is Paris.", "Paris", "starts_with").passed

    def test_case_insensitive(self):
        assert score("paris is the capital", "Paris", "starts_with").passed


class TestRegex:
    def test_numeric_match(self):
        assert score("The answer is 42.", r"\d+", "regex").passed

    def test_no_match(self):
        assert not score("No numbers here.", r"\d+", "regex").passed

    def test_pattern_match(self):
        assert score("Result: YES", r"yes|no", "regex").passed

    def test_case_insensitive(self):
        assert score("Answer: Yes", "yes", "regex").passed


def test_unknown_scorer_raises():
    with pytest.raises(ValueError, match="Unknown scorer"):
        score("response", "expected", "nonexistent")  # type: ignore[arg-type]
