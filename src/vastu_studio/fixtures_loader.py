"""Safe, whitelist-validated discovery and loading of sample floor-plan fixtures."""

from __future__ import annotations

import json
import pathlib
import re
from typing import Any, Dict, List

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
FIXTURES_DIR = REPO_ROOT / "tests" / "fixtures"
_SAFE_NAME_RE = re.compile(r"^[a-zA-Z0-9_-]+$")

_FIXTURE_LABELS: Dict[str, Dict[str, Any]] = {
    "square_10x10_north0": {
        "label": "Square 10×10m (True North 0°)",
        "category": "SAMPLE",
        "description": "Balanced square house with SE kitchen (blue wall defect), NE toilet, and Astro-Vastu context.",
    },
    "classical_house_bk01": {
        "label": "Classical House 40×27 Hasta (BK-01)",
        "category": "SAMPLE",
        "description": "East-facing classical residence with Ayadi Table 10.06 dimensions, Mahadwara E4, and East well.",
    },
    "rotated_north_wraparound": {
        "label": "Rotated North Wrap-Around (350°/10°)",
        "category": "SAMPLE",
        "description": "Tests 0°/360° magnetic declination and rotated True North compass alignment.",
    },
    "rect_10x20_dual_grid": {
        "label": "Rectangular 10×20m (1:2 Dual Grid)",
        "category": "SAMPLE",
        "description": "Highlights Shakti Chakra equal-angle vs. 81-Padvinyaas unequal area distortion (CONFLICT-014/016).",
    },
    "l_shaped_concave_cut": {
        "label": "L-Shaped Concave Cut (NE)",
        "category": "SAMPLE",
        "description": "Concave polygon with major NE cut demonstrating centroid edge handling.",
    },
    "apartment_flat_bk05": {
        "label": "Apartment Flat (BK-05)",
        "category": "SAMPLE",
        "description": "Multi-story flat triggering W6 entrance, SSE bedroom, NW kitchen, and Devta numbering conflicts.",
    },
    "vishwakarma_house_bk06": {
        "label": "Vishwakarma House 31×21 (BK-06)",
        "category": "SAMPLE",
        "description": "North Indian Vishwakarma Prakash site exercising Shailya, Vedh, timber, E2/N4 doors, SSW toilet, well, trees, bed ratio, and Navapadartha.",
    },
    "stress_50_rooms_200_fixtures": {
        "label": "Stress Benchmark (50 Rooms / 200 Fixtures)",
        "category": "BENCHMARK",
        "description": "High-density performance benchmark fixture for NFR-PRF latency verification.",
    },
}


def discover_fixtures() -> Dict[str, pathlib.Path]:
    """Return whitelisted mapping of fixture basename -> path, excluding mutations files."""
    found: Dict[str, pathlib.Path] = {}
    if not FIXTURES_DIR.is_dir():
        return found
    for path in sorted(FIXTURES_DIR.glob("*.json")):
        stem = path.stem
        if "mutations" in stem or not _SAFE_NAME_RE.match(stem):
            continue
        found[stem] = path.resolve()
    return found


def list_fixtures() -> List[Dict[str, Any]]:
    """List canonical fixtures sorted with sample plans before benchmarks."""
    found = discover_fixtures()
    items: List[Dict[str, Any]] = []
    for name in sorted(found.keys(), key=lambda n: (1 if "stress" in n else 0, n)):
        meta = _FIXTURE_LABELS.get(name, {})
        items.append({
            "name": name,
            "label": meta.get("label", name.replace("_", " ").title()),
            "category": meta.get("category", "BENCHMARK" if "stress" in name else "SAMPLE"),
            "description": meta.get("description", "Canonical JSON floor-plan fixture."),
        })
    return items


def load_fixture(name: str) -> Dict[str, Any]:
    """Load a whitelisted fixture by basename, rejecting any path traversal attempt."""
    clean = name[:-5] if name.endswith(".json") else name
    if not _SAFE_NAME_RE.match(clean):
        raise ValueError(f"Invalid fixture name: {name}")
    allowed = discover_fixtures()
    if clean not in allowed:
        raise FileNotFoundError(f"Fixture not found: {clean}")
    target = allowed[clean]
    if target.parent != FIXTURES_DIR.resolve():
        raise ValueError(f"Forbidden fixture path: {name}")
    return json.loads(target.read_text(encoding="utf-8"))
