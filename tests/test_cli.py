import pytest
import yaml
from typer.testing import CliRunner

from evalbench.cli import app

runner = CliRunner()


@pytest.fixture
def suite_path(tmp_path):
    data = {
        "name": "CLI Test Suite",
        "provider": "anthropic",
        "model": "claude-haiku-4-5-20251001",
        "evals": [
            {
                "id": "t1",
                "prompt": "Say hi",
                "expected": "hi",
                "scorer": "contains",
                "tags": ["smoke"],
            },
            {"id": "t2", "prompt": "Say bye", "expected": "bye", "scorer": "contains"},
        ],
    }
    path = tmp_path / "test.yaml"
    path.write_text(yaml.dump(data))
    return str(path)


class TestValidate:
    def test_valid_suite_exits_zero(self, suite_path):
        result = runner.invoke(app, ["validate", suite_path])
        assert result.exit_code == 0

    def test_valid_suite_prints_name(self, suite_path):
        result = runner.invoke(app, ["validate", suite_path])
        assert "CLI Test Suite" in result.output

    def test_missing_file_exits_nonzero(self):
        result = runner.invoke(app, ["validate", "/no/such/file.yaml"])
        assert result.exit_code != 0

    def test_malformed_yaml_exits_nonzero(self, tmp_path):
        bad = tmp_path / "bad.yaml"
        bad.write_text("not: valid: yaml: [unclosed")
        result = runner.invoke(app, ["validate", str(bad)])
        assert result.exit_code != 0
