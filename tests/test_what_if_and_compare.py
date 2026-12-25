"""Tests for multi-tradition compare, What-If simulator, and new CLI subcommands."""

from __future__ import annotations

import copy
import hashlib
import json
import pathlib
import subprocess
import sys

from vastu_core.compare import compare_profiles
from vastu_core.simulator import run_what_if

FIXTURES = pathlib.Path(__file__).resolve().parent / "fixtures"


def _load(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def test_compare_profiles_surfaces_cross_tradition_conflicts() -> None:
    prop = _load("apartment_flat_bk05.json")
    cmp_res = compare_profiles(
        prop,
        ["MODERN_16ZONE_DEFAULT", "CLASSICAL_NIRANJAN_BABU", "APPLIEDVASTU_APARTMENT"],
    )
    assert len(cmp_res["presets_compared"]) == 3
    cids = {
        d.get("conflict_id")
        for d in cmp_res["divergent_verdicts"]
        if d["kind"] == "CROSS_BOOK_CONFLICT"
    }
    assert {"CONFLICT-001", "CONFLICT-003", "CONFLICT-006", "CONFLICT-013", "CONFLICT-018", "CONFLICT-019"}.issubset(cids)
    assert any(rc["differs_across_presets"] for rc in cmp_res["room_color_comparison"])


def test_what_if_resolves_color_defect_and_detects_regressions() -> None:
    prop = _load("square_10x10_north0.json")
    original_snapshot = copy.deepcopy(prop)

    # 1. Fix SE kitchen BLUE -> CREAM
    res_fix = run_what_if(
        prop,
        [{"op": "set_room_color", "room_id": "r_kitchen", "slot": "wall_colors", "value": ["CREAM"]}],
        preset="MODERN_16ZONE_DEFAULT",
    )
    assert prop == original_snapshot
    assert len(res_fix["resolved_defects"]) > 0
    assert res_fix["introduced_defects"] == []
    assert res_fix["net_improvement"] is True

    # 2. Move kitchen into NE -> regression detected!
    res_reg = run_what_if(
        prop,
        [{"op": "move_room_zone", "room_id": "r_kitchen", "zone_16": "NE"}],
        preset="CLASSICAL_NIRANJAN_BABU",
    )
    assert prop == original_snapshot
    assert len(res_reg["introduced_defects"]) > 0

    # 3. Change plot dimensions -> ayadi_delta recomputed
    res_dim = run_what_if(
        prop,
        [{"op": "set_plot_dimensions", "length": 40, "width": 27, "unit": "HASTA"}],
        preset="CLASSICAL_NIRANJAN_BABU",
    )
    assert res_dim["ayadi_delta"]["before"] != res_dim["ayadi_delta"]["after"]
    assert res_dim["ayadi_delta"]["after"]["aya"] == 8
    assert res_dim["ayadi_delta"]["after"]["yoni"] == 1


def test_cli_ayadi_compare_what_if_deterministic(tmp_path: pathlib.Path) -> None:
    cmds = [
        [
            sys.executable, "-m", "vastu_core", "ayadi",
            "--length", "40", "--width", "27", "--unit", "HASTA",
            "--c-param", "HEIGHT", "--height", "8",
        ],
        [
            sys.executable, "-m", "vastu_core", "compare",
            "--input", str(FIXTURES / "square_10x10_north0.json"),
            "--presets", "MODERN_16ZONE_DEFAULT", "CLASSICAL_NIRANJAN_BABU",
        ],
        [
            sys.executable, "-m", "vastu_core", "what-if",
            "--input", str(FIXTURES / "square_10x10_north0.json"),
            "--mutations", str(FIXTURES / "what_if_mutations_sample.json"),
            "--preset", "MODERN_16ZONE_DEFAULT",
        ],
    ]
    for idx, cmd in enumerate(cmds):
        o1 = tmp_path / f"cmd_{idx}_a.json"
        o2 = tmp_path / f"cmd_{idx}_b.json"
        p1 = subprocess.run([*cmd, "--output", str(o1)], capture_output=True, text=True, check=False)
        p2 = subprocess.run([*cmd, "--output", str(o2)], capture_output=True, text=True, check=False)
        assert p1.returncode == 0, p1.stderr
        assert p2.returncode == 0, p2.stderr
        assert hashlib.sha256(o1.read_bytes()).hexdigest() == hashlib.sha256(o2.read_bytes()).hexdigest()
