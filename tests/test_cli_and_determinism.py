"""CLI, golden-file regression, and byte-identical determinism tests."""

from __future__ import annotations

import hashlib
import json
import pathlib
import subprocess
import sys

FIXTURES = pathlib.Path(__file__).resolve().parent / "fixtures"
GOLDEN = pathlib.Path(__file__).resolve().parent / "golden"


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def test_cli_presets_and_validate() -> None:
    p_pre = subprocess.run([sys.executable, "-m", "vastu_core", "presets"], capture_output=True, text=True, check=False)
    assert p_pre.returncode == 0
    presets = json.loads(p_pre.stdout)
    assert "MODERN_16ZONE_DEFAULT" in presets

    p_val = subprocess.run(
        [sys.executable, "-m", "vastu_core", "validate", "--input", str(FIXTURES / "square_10x10_north0.json")],
        capture_output=True, text=True, check=False,
    )
    assert p_val.returncode == 0
    assert "VALID" in p_val.stdout


def test_cli_audit_determinism_and_golden_snapshot(tmp_path: pathlib.Path) -> None:
    out1 = tmp_path / "run1.json"
    out2 = tmp_path / "run2.json"
    for out in (out1, out2):
        proc = subprocess.run(
            [
                sys.executable, "-m", "vastu_core", "audit",
                "--input", str(FIXTURES / "square_10x10_north0.json"),
                "--preset", "MODERN_16ZONE_DEFAULT",
                "--output", str(out),
            ],
            capture_output=True, text=True, check=False,
        )
        assert proc.returncode == 0, proc.stderr

    b1 = out1.read_bytes()
    b2 = out2.read_bytes()
    assert _sha256_bytes(b1) == _sha256_bytes(b2)

    golden_path = GOLDEN / "square_10x10_north0_default.json"
    assert golden_path.exists(), "Golden snapshot missing; generate before running regression"
    assert b1 == golden_path.read_bytes()
