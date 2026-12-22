from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

from typer.testing import CliRunner

from thesisound.cli_safety import COMMAND_SAFETY, registered_command_names
from thesisound.cli_with_audio import app


def test_every_registered_command_has_a_safety_classification() -> None:
    assert registered_command_names(app) == set(COMMAND_SAFETY)


def test_spending_commands_are_also_marked_writes_or_readonly() -> None:
    for name, flags in COMMAND_SAFETY.items():
        if "spends" in flags and name != "search-web":
            assert flags & {"writes", "readonly"}, name


def test_commands_table_renders_badges() -> None:
    result = CliRunner().invoke(app, ["commands"])

    assert result.exit_code == 0
    assert "⟦readonly⟧" in result.output
    assert "⟦writes⟧" in result.output
    assert "⟦spends⟧" in result.output


def test_help_renders_safety_badge() -> None:
    result = CliRunner().invoke(app, ["readiness", "--help"])

    assert result.exit_code == 0
    assert "⟦readonly⟧" in result.output


def test_entry_point_prints_non_latin_text_when_output_is_redirected() -> None:
    result = subprocess.run(
        [
            sys.executable,
            "-c",
            "from thesisound.cli_with_audio import main; main()",
            "eval",
            "--dry-run",
        ],
        cwd=Path(__file__).resolve().parents[1],
        env={**os.environ, "PYTHONIOENCODING": "cp1252", "PYTHONUTF8": "0"},
        capture_output=True,
        check=False,
    )

    assert result.returncode == 0, result.stderr.decode("utf-8", "replace")
    assert "→" in result.stdout.decode("utf-8")
