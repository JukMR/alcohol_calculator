"""Quality gates: every static analysis tool must pass on this repository."""

# pylint: disable=missing-function-docstring

import json
import statistics
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
PACKAGE = "alcohol_calculator"
TEST_DIR = "tests"
TIMEOUT_SECONDS = 300

# Radon thresholds: no block worse than grade B, and an average grade A.
MAX_COMPLEXITY = 10
MAX_AVERAGE_COMPLEXITY = 5.0
# Maintainability index of 20 or more is grade A.
MIN_MAINTAINABILITY = 20.0


def run_tool(module: str, *args: str) -> subprocess.CompletedProcess[str]:
    """Run a static analysis tool from the project root and capture its output."""
    return subprocess.run(
        [sys.executable, "-m", module, *args],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        check=False,
        timeout=TIMEOUT_SECONDS,
    )


def assert_tool_passes(module: str, *args: str) -> subprocess.CompletedProcess[str]:
    """Fail the test when a static analysis tool reports an issue."""
    completed = run_tool(module, *args)
    assert completed.returncode == 0, (
        f"{module} {' '.join(args)} failed with exit code {completed.returncode}\n"
        f"stdout:\n{completed.stdout}\n"
        f"stderr:\n{completed.stderr}"
    )
    return completed


def test_ruff_lint() -> None:
    assert_tool_passes("ruff", "check", ".")


def test_ruff_formatting() -> None:
    assert_tool_passes("ruff", "format", "--check", ".")


def test_mypy() -> None:
    assert_tool_passes("mypy", ".")


def test_pylint() -> None:
    assert_tool_passes("pylint", PACKAGE, TEST_DIR)


def test_bandit() -> None:
    assert_tool_passes("bandit", "-c", "pyproject.toml", "-r", PACKAGE)


def test_radon_cyclomatic_complexity() -> None:
    completed = assert_tool_passes("radon", "cc", "-j", PACKAGE)
    data: dict[str, list[dict[str, object]]] = json.loads(completed.stdout)

    complexities: list[int] = []
    for blocks in data.values():
        for block in blocks:
            # Classes aggregate their methods, which are reported separately.
            if block["type"] == "class":
                continue
            complexity = block["complexity"]
            assert isinstance(complexity, int), f"Unexpected radon complexity: {complexity!r}"
            complexities.append(complexity)

    assert complexities, "Radon did not report any functions or methods"
    assert max(complexities) <= MAX_COMPLEXITY, (
        f"Maximum cyclomatic complexity {max(complexities)} exceeds {MAX_COMPLEXITY}"
    )

    average = statistics.fmean(complexities)
    assert average <= MAX_AVERAGE_COMPLEXITY, (
        f"Average cyclomatic complexity {average:.2f} exceeds {MAX_AVERAGE_COMPLEXITY}"
    )


def test_radon_maintainability_index() -> None:
    completed = assert_tool_passes("radon", "mi", "-j", PACKAGE)
    data: dict[str, dict[str, object]] = json.loads(completed.stdout)

    assert data, "Radon did not report any modules"
    for filename, metrics in data.items():
        score = metrics["mi"]
        assert isinstance(score, int | float), f"Unexpected maintainability index: {score!r}"
        assert score >= MIN_MAINTAINABILITY, (
            f"{filename} has maintainability index {score}, below {MIN_MAINTAINABILITY}"
        )
        assert metrics["rank"] == "A", f"{filename} has maintainability rank {metrics['rank']}, expected A"
