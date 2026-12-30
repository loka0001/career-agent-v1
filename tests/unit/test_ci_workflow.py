from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[2]


def _workflow() -> dict[str, Any]:
    path = ROOT / ".github" / "workflows" / "ci.yml"
    with path.open("r", encoding="utf-8") as handle:
        value = yaml.safe_load(handle)
    assert isinstance(value, dict)
    return value


def _job_commands(job_name: str) -> list[str]:
    workflow = _workflow()
    job = workflow["jobs"][job_name]
    assert isinstance(job, dict)
    steps = job["steps"]
    assert isinstance(steps, list)
    commands: list[str] = []
    for step in steps:
        if isinstance(step, dict) and isinstance(step.get("run"), str):
            commands.append(step["run"])
    return commands


def test_secret_scan_job_keeps_the_release_gate() -> None:
    commands = _job_commands("secret-scan")

    assert "uv run python scripts/verify_release.py" in commands
