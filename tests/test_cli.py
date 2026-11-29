"""End-to-end tests for the command line interface."""

# pylint: disable=missing-function-docstring

import subprocess
import sys
from pathlib import Path

import pytest

from alcohol_calculator.main import main

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    """Run the calculator as ``python -m alcohol_calculator.main``."""
    return subprocess.run(
        [sys.executable, "-m", "alcohol_calculator.main", *args],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


def test_total_volume_output() -> None:
    completed = run_cli("--total_volume", "500")

    assert completed.returncode == 0
    assert "🍺 Alcohol 96% needed: 291.67 g, 364.58 ml" in completed.stdout
    assert "💧 Water needed: 135.42 g, 135.42 ml" in completed.stdout
    assert "Total is going to be: 427.08 g, 500.0 ml" in completed.stdout


def test_total_mass_output() -> None:
    completed = run_cli("--total_mass", "100")

    assert completed.returncode == 0
    assert "🍺 Alcohol 96% needed: 68.29 g, 85.37 ml" in completed.stdout
    assert "Total is going to be: 100.0 g, 117.07 ml" in completed.stdout


def test_missing_arguments_exit_with_usage_error() -> None:
    completed = run_cli()

    assert completed.returncode == 2
    assert "one of the arguments" in completed.stderr


def test_help_exits_successfully() -> None:
    completed = run_cli("--help")

    assert completed.returncode == 0
    assert "usage:" in completed.stdout
    assert "--total_volume" in completed.stdout


def test_main_entry_point(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setattr(sys, "argv", ["alcohol_calculator", "--total_volume", "500"])

    main()

    output = capsys.readouterr().out
    assert "🍺 Alcohol 96% needed: 291.67 g, 364.58 ml" in output
