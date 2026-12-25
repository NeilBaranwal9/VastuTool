# VastuTool

Offline, deterministic Vastu Shastra calculation engine (`264` source-cited rules across `5` texts) and Obsidian-dark interactive Floor-Plan Studio, modeled after *Jagannatha Hora*'s multi-tradition calculation transparency.

![VastuTool Studio](assets/screenshots/studio_1440.png)

## Key Capabilities

- **Pure-Python 2D Computational Geometry (`src/vastu_core/geometry/`)**: Shoelace area and centroid (including concave-plot outside-centroid detection), Sutherland-Hodgman polygon-wedge clipping, True North wrap-around (`0°/360°` plus magnetic declination), `16`-zone equal-angle Shakti Chakra, `32`-entrance pada angular projections with boundary-straddle flags, and `81`-Padvinyaas unequal quadrant spans (`24.8°`, `22.7°`, `23.1°`, `19.4°`).
- **Ayadi Shadvarga Modular Arithmetic (`ADR-002` / `ADR-003`)**: Exact remainders for `Aya`, `Vyaya`, `Rksa`, `Yoni`, `Vara`, `Tithi`, and `Vayas`, comparing `ACHARYA_18IN` (`45.72 cm`) vs `MAYAMATA_72CM` (`72.0 cm`) (`1.57×` scale ratio) and configurable parameter `c` (`CIRCUMFERENCE`, `THICKNESS`, or `HEIGHT`).
- **Mahadwara 9-Division Walls (`ADR-005` / `ADR-006`)**: Clockwise vs counterclockwise perimeter wall counting and Chapter 16 canon vs Section V sample-plan precedence for classical `BK-01` entrances.
- **Explicit Multi-Tradition Resolution (`CONFLICT-001`..`019`)**: Every cross-book disagreement (e.g., `SW`/`NW`/`SSE` room rules, `WHITE`/`RED`/`BLUE` color precedence, `WELL` authority, `45`-Devta numbering, `6.25%` vs corner-weighted bar charts) is an explicit `EngineConfig` toggle with zero silent overrides.
- **Room Color & Remedy Planners**: Canonical color-family enum evaluation (`ADR-007`, isolated from RGB hex swatches) paired with prioritized zero-demolition and structural remedies plus cross-rule conflict annotations.
- **What-If Simulator & Multi-Tradition Compare**: Non-mutating room color/fixture/orientation mutations reporting resolved vs introduced defects, plus side-by-side comparison across `2` to `5` tradition presets.
- **Interactive CAD Floor-Plan Studio (`src/vastu_studio/`)**: Offline FastAPI + zero-CDN SVG drafting workbench with draggable plot/room vertex handles, `0.5`-unit snap-to-grid (`G`), `90°` ortho lock (`Shift`), `50`-step undo/redo (`Ctrl+Z` / `Ctrl+Y`), local blueprint image underlay, and multi-floor `.vastu.json` project envelopes.
- **Grounded Dual-Mode AI Explainer**: Offline deterministic plain-English overview, focused `rule`/`room`/`zone`/`ayadi` breakdowns, and grounded Q&A referencing `rules/rules_registry.json` and `docs/GLOSSARY.md` by default (`0` network calls), with opt-in BYOK OpenAI-compatible LLM support and graceful offline fallback.

## System Architecture

```mermaid
flowchart LR
    Input["property_input.json / SVG CAD"] --> Core["vastu_core (Geometry + Ayadi + 264-Rule Registry)"]
    Config["EngineConfig (CONFLICT-001..019, ADR-001..007)"] --> Core
    Core --> Planners["Colors / Remedies / Compare / What-If"]
    Planners --> Output["audit_report.json / CLI / Offline FastAPI Studio"]
    Output --> Explainer["Grounded Explainer (Offline Default / Optional BYOK)"]
```

`src/vastu_core/` is strictly isolated from web, socket, HTTP, and LLM libraries (`fastapi`, `starlette`, `uvicorn`, `httpx`, `urllib`, `requests`, `aiohttp`, `socket`). The browser frontend makes zero external CDN requests.

## Verification & Corpus Metrics

| Metric | Verified Value |
| --- | --- |
| Source Corpus | `5` sources (`BK-01`–`BK-05`), `295` extracted pages (`160 + 83 + 10 + 5 + 37`) |
| Registered Rules | `264 / 264` exact-quote rules (`0` deferred; `213` `FULLY_DETERMINISTIC`, `51` `NEEDS_QUANTIFICATION`) |
| Functional Requirements | `149` (`docs/SRS.md`, frozen at `v1.0-srs-freeze`) |
| Cross-Book Conflicts | `19` explicit toggles (`CONFLICT-001`–`CONFLICT-019`) |
| Architecture Decisions | `8` ADRs (`0` active blockers; `rules_registry.json` SHA-256 locked) |
| Schema Normalization | `408` raw rule inputs → `118` canonical leaves (`93` property input + `25` engine config) |
| Stress Benchmark (`50` rooms, `200` fixtures) | `25.18 ms` median (`MODERN_16ZONE_DEFAULT`) / `40.23 ms` median (`DUAL_GRID_COMPARE` + `MULTI_PROFILE_COMPARE`) — budget `< 200 ms` |
| External Network Requests | `0` (offline core & zero-CDN Studio) |

## Quickstart

### 1. Install

```powershell
pip install -e ".[studio]"
```

For development, tests, Playwright Chromium E2E, and CI verification:

```powershell
pip install -e ".[studio,dev]"
python -m playwright install chromium
```

### 2. Launch VastuTool Studio

```powershell
python -m vastu_studio --open
```

If port `8000` is occupied, the launcher automatically falls back to the first free port in `8000..8020` and prints the active URL. Pass `--strict-port` to fail instead of falling back, or `--port 8080` to pick a preferred port.

### 3. Headless CLI Examples

```powershell
python -m vastu_core presets
python -m vastu_core validate --input tests/fixtures/square_10x10_north0.json
python -m vastu_core audit --input tests/fixtures/square_10x10_north0.json --preset MODERN_16ZONE_DEFAULT
python -m vastu_core ayadi --length 40 --width 27 --unit HASTA --c-param HEIGHT --height 8
python -m vastu_core compare --input tests/fixtures/classical_house_bk01.json --presets MODERN_16ZONE_DEFAULT CLASSICAL_NIRANJAN_BABU
python -m vastu_core what-if --input tests/fixtures/square_10x10_north0.json --mutations tests/fixtures/what_if_mutations_sample.json --preset MODERN_16ZONE_DEFAULT
```

## Jagannatha-Hora Configuration Toggles

Every school disagreement and unresolved textual convention is exposed in `schemas/engine_config.schema.json` and the Studio **Settings** drawer:

| Control | Flag (`engine_config.*`) | Options | Default |
| --- | --- | --- | --- |
| Merit / Demerit Scoring (`ADR-001`) | `scoring_mode` | `SEVERITY_TIER_ONLY`, `CONFIGURABLE_WEIGHTED` | `SEVERITY_TIER_ONLY` |
| Hasta Unit Standard (`ADR-002`) | `hasta_standard` | `ACHARYA_18IN`, `MAYAMATA_72CM`, `CUSTOM_CM` | `ACHARYA_18IN` |
| Ayadi `c` Parameter (`ADR-003`) | `ayadi_c_parameter` | `CIRCUMFERENCE`, `THICKNESS`, `HEIGHT` | `CIRCUMFERENCE` |
| Well Authority (`ADR-004`) | `well_authority` | `BRIHAT_SAMHITA`, `MAYAMATA` | `BRIHAT_SAMHITA` |
| Mahadwara Wall Order (`ADR-005`) | `mahadwara_counting_order` | `CLOCKWISE_PERIMETER`, `COUNTERCLOCKWISE_PERIMETER` | `CLOCKWISE_PERIMETER` |
| `BK-01` Ch.16 vs Sec.V (`ADR-006`) | `bk01_ch16_precedence` | `CHAPTER_16_CANON`, `SEC_V_SAMPLE_PLANS` | `CHAPTER_16_CANON` |
| Advisory Qualitative Rules (`ADR-007`) | `include_advisory_rules` | `true`, `false` | `true` |
| Gridding Method (`CONFLICT-014`/`016`) | `gridding_method` | `SHAKTI_CHAKRA_EQUAL_ANGLE`, `PADVINYAAS_81_PROJECTED`, `COMPARE_BOTH` | `SHAKTI_CHAKRA_EQUAL_ANGLE` |
| North Anchor (`CONFLICT-015`) | `north_anchor_mode` | `BOUNDARY_N4_N5`, `BISECT_N5_SOMA` | `BOUNDARY_N4_N5` |
| Preset Profiles (`CONFLICT-001`–`019`) | `preset` | `MODERN_16ZONE_DEFAULT`, `CLASSICAL_NIRANJAN_BABU`, `ELEMENTAL_COLOR_STRICT`, `APPLIEDVASTU_APARTMENT`, `DUAL_GRID_COMPARE`, `CUSTOM` | `MODERN_16ZONE_DEFAULT` |

## Interface Gallery

| Grounded AI Explainer | Multi-Tradition Compare |
| :---: | :---: |
| ![Explain Tab](assets/screenshots/explain_tab.png) | ![Compare View](assets/screenshots/compare_view.png) |

| Ayadi Shadvarga (`ADR-002` / `ADR-003`) | Settings & Conflict Toggles |
| :---: | :---: |
| ![Ayadi View](assets/screenshots/ayadi_view.png) | ![Settings Drawer](assets/screenshots/settings_drawer.png) |

## Documentation & Governance

- [USER_GUIDE.md](USER_GUIDE.md) — Launching Studio, CAD tracing, multi-floor `.vastu.json`, and BYOK AI Explainer setup
- [docs/SRS.md](docs/SRS.md) — Frozen SRS v1.0 baseline (`v1.0-srs-freeze`)
- [docs/VASTU_RULES_HANDBOOK.md](docs/VASTU_RULES_HANDBOOK.md) — Immutable source-evidence archive for all `264` rules
- [docs/ADR.md](docs/ADR.md) — Architecture Decision Records (`ADR-001`–`ADR-008`)
- [docs/CONFLICTS_LOG.md](docs/CONFLICTS_LOG.md) — Cross-book conflict matrix (`CONFLICT-001`–`CONFLICT-019`)
- [docs/BOOK_INVENTORY.md](docs/BOOK_INVENTORY.md) — Source corpus inventory & extraction counts
- [docs/GLOSSARY.md](docs/GLOSSARY.md) — Source-grounded Vastu terminology (loaded live by `/api/glossary`)
- [schemas/](schemas/) — Canonical Draft 2020-12 JSON Schemas and field alias map

## Development & Verification

```powershell
pytest -v
python scripts/verify_stage11.py
```

`scripts/verify_stage11.py` enforces frozen `v1.0-srs-freeze` baseline integrity (`docs/`, `schemas/`, `rules/` SHA-256), core isolation, zero external static URLs, modularity caps (`<= 380` lines/Python file, `<= 60` lines/Python function, `<= 400` lines/JS file), valid README links and curated assets, valid `.github/workflows/ci.yml`, `pytest` passing with `0` failures / `0` skipped / `0` warnings, dual `< 200 ms` stress benchmarks, and fresh Playwright E2E screenshots. GitHub Actions runs this exact gate on every push and pull request to `main`.
