# VastuTool

Offline, deterministic Vastu Shastra calculation engine (`319` source-cited rules across `6` texts) and **Midnight Graphite + Champagne + Muted Teal** architectural CAD Floor-Plan Studio, modeled after *Jagannatha Hora*'s multi-tradition calculation transparency.

![VastuTool Studio](assets/screenshots/studio_1440.png)

## Key Capabilities

- **Pure-Python 2D Computational Geometry (`src/vastu_core/geometry/`)**: Shoelace area and centroid (including concave-plot outside-centroid detection), Sutherland-Hodgman polygon-wedge clipping, True North wrap-around (`0°/360°` plus magnetic declination), `16`-zone equal-angle Shakti Chakra, `32`-entrance pada angular projections with boundary-straddle flags, and `81`-Padvinyaas unequal quadrant spans (`24.8°`, `22.7°`, `23.1°`, `19.4°`).
- **Ayadi Shadvarga (`BK-01`) & Navapadartha (`BK-06`) Modular Arithmetic (`ADR-002` / `ADR-003` / `ADR-009` / `ADR-010`)**: Exact remainders for 6-parameter Shadvarga (`Aya`, `Vyaya`, `Rksa`, `Yoni`, `Vara`, `Tithi`, `Vayas`) and 9-parameter area-based (`Pind = L × B`) Navapadartha (`Aay`, `Vaar`, `Ansh`, `Dravya`, `Rinh`, `Nakshatra`, `Tithi`, `Yog`, `Aayu`), comparing `ACHARYA_18IN` (`45.72 cm`), `VKP_24IN` (`60.96 cm`), and `MAYAMATA_72CM` (`72.0 cm`) plus configurable parameter `c` and `vkp_aay_formula_mode`.
- **Vishwakarma Prakash North Indian Canon (`BK-06`, `CONFLICT-020`–`031`)**: Evaluates subterranean `Shailya` (7-ft clearing), `Sanghat`/`Chaya`/`Dand` Vedh buffers, timber checks, North Indian 32-pada entrances (`E2`, `E3`, `S4`, `W5`, `N3`, `N4`, `N5`), `SSW` toilet / `N` storeroom conventions, `Marma`/`Vansh`/`Shira` geometry, equal `81`-cell home grid, and `ADR-011` bed ratios (`STANDARD_HALF_QUARTER`, `HEIGHT_ONE_THIRD`, `ROYAL_MINUS_EIGHTH`).
- **Mahadwara 9-Division Walls (`ADR-005` / `ADR-006`)**: Clockwise vs counterclockwise perimeter wall counting and Chapter 16 canon vs Section V sample-plan precedence for classical `BK-01` entrances.
- **Explicit Multi-Tradition Resolution (`CONFLICT-001`..`031`)**: Every cross-book disagreement (e.g., `SW`/`NW`/`SSE`/`SSW`/`N` room rules, `WHITE`/`RED`/`BLUE` color precedence, `WELL` authority, `45`-Devta numbering, `6.25%` vs corner-weighted bar charts, North vs South entrance padas, `Shadvarga` vs `Navapadartha`) is an explicit `EngineConfig` toggle with zero silent overrides.
- **Room Color & Remedy Planners**: Canonical color-family enum evaluation (`ADR-007`, isolated from RGB hex swatches) paired with prioritized zero-demolition and structural remedies plus cross-rule conflict annotations.
- **What-If Simulator & Multi-Tradition Compare**: Non-mutating room color/fixture/orientation mutations reporting resolved vs introduced defects, plus side-by-side comparison across `2` to `5` tradition presets.
- **Interactive CAD Floor-Plan Studio (`src/vastu_studio/`)**: Offline FastAPI + zero-CDN SVG drafting workbench on Midnight Graphite (`#0D1117`/`#161D27`/`#202A36`), Champagne (`#C5A875`), and Muted Teal (`#79B8AD`), with `10%–16%` translucent directional wedges, neutral room fills + corner paint dots, named architectural paint swatches (`Recommended` / `Alternative` / `Incompatible`), draggable plot/room vertex handles, `0.5`-unit snap-to-grid (`G`), `90°` ortho lock (`Shift`), `50`-step undo/redo (`Ctrl+Z` / `Ctrl+Y`), local blueprint underlay, collapsible left dock, and multi-floor `.vastu.json` project envelopes.
- **Zero-Hardcoding Dual-Mode Explainer (`src/vastu_studio/explainer*.py`)**: Dynamically loads `rules/rules_registry.json` (`319` rules), `docs/GLOSSARY.md`, `docs/CONFLICTS_LOG.md` (`31` conflicts), and `docs/ADR.md` (`11` ADRs) into a deterministic, SHA-256-fingerprinted `EvidencePacket`. Mode 1 renders pure offline explanations (`0` network calls); Mode 2 adds opt-in OpenAI-compatible LLM narrative synthesis (Ollama, Groq, Gemini, OpenRouter, Custom) with post-generation citation verification, hallucination flagging, connection testing, and automatic fallback to Mode 1.
- **Consultant Pro Suite (`analytics.py`, `blueprint_pdf.py`, `charts_svg.js`, `entrance_compass.js`, `report_builder.js`)**: Offline multi-page PDF blueprint rasterization (`pymupdf`, `15 MB` cap), `3×3` / `64-Pada` / `81-Pada` / `Marmsthan` (`Vansh`/`Shira` + fixture impact detection) / `VPM` / `Dual Center` overlays, `8`/`16`/`32`-zone bar charts + `5-Element` SVG donut + searchable `45-Devta` energy table, interactive `32-Pada` entrance compass pinned with placed doors, 4-step workflow strip, and white-label branded PDF & standalone offline `.html` client report builder.

## System Architecture

```mermaid
flowchart LR
    Input["property_input.json / SVG CAD"] --> Core["vastu_core (Geometry + Ayadi + 319-Rule Registry)"]
    Config["EngineConfig (CONFLICT-001..031, ADR-001..011)"] --> Core
    Core --> Planners["Colors / Remedies / Compare / What-If"]
    Planners --> Output["audit_report.json / CLI / Offline FastAPI Studio"]
    Output --> Explainer["Grounded Explainer (Offline Default / Optional BYOK)"]
```

`src/vastu_core/` is strictly isolated from web, socket, HTTP, and LLM libraries (`fastapi`, `starlette`, `uvicorn`, `httpx`, `urllib`, `requests`, `aiohttp`, `socket`). The browser frontend makes zero external CDN requests.

## Verification & Corpus Metrics

| Metric | Verified Value |
| --- | --- |
| Source Corpus | `6` sources (`BK-01`–`BK-06`), `1,634` extracted pages (`160 + 83 + 10 + 5 + 37 + 1,339`) |
| Registered Rules | `319 / 319` exact-quote rules (`0` deferred; `262` `STRICT_DETERMINISTIC`, `57` `ADVISORY_NEEDS_QUANTIFICATION`) — `BK01: 201`, `BK02: 27`, `BK03: 22`, `BK04: 7`, `BK05: 7`, `BK06: 55` |
| Functional Requirements | `169` (`docs/SRS.md`, frozen at `v1.1-srs-freeze`) |
| Cross-Book Conflicts | `31` explicit toggles (`CONFLICT-001`–`CONFLICT-031`) |
| Architecture Decisions | `11` ADRs (`0` active blockers; `rules_registry.json` SHA-256 `e721bef74c4b6bb8d7bbca7e845d98d02cdd8c518addd9f802e43d618b87e67f`) |
| Schema Normalization | `451` raw rule inputs → `123` canonical leaves (`96` property input + `27` engine config) + `19` derived |
| Stress Benchmark (`50` rooms, `200` fixtures) | `24.28 ms` median (`MODERN_16ZONE_DEFAULT`) / `44.52 ms` median (`DUAL_GRID_COMPARE` + `MULTI_PROFILE_COMPARE`, all `319` rules) — budget `< 200 ms` |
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
python -m vastu_core ayadi --length 31 --width 21 --unit HASTA --hasta-standard VKP_24IN --method both
python -m vastu_core audit --input tests/fixtures/vishwakarma_house_bk06.json --preset CLASSICAL_NORTH_VISHWAKARMA
python -m vastu_core compare --input tests/fixtures/classical_house_bk01.json --presets MODERN_16ZONE_DEFAULT CLASSICAL_NIRANJAN_BABU CLASSICAL_NORTH_VISHWAKARMA
python -m vastu_core what-if --input tests/fixtures/square_10x10_north0.json --mutations tests/fixtures/what_if_mutations_sample.json --preset MODERN_16ZONE_DEFAULT
```

## Jagannatha-Hora Configuration Toggles

Every school disagreement and unresolved textual convention is exposed in `schemas/engine_config.schema.json` and the Studio **Settings** drawer:

| Control | Flag (`engine_config.*`) | Options | Default |
| --- | --- | --- | --- |
| Merit / Demerit Scoring (`ADR-001`) | `scoring_mode` | `SEVERITY_TIER_ONLY`, `CONFIGURABLE_WEIGHTED` | `SEVERITY_TIER_ONLY` |
| Hasta Unit Standard (`ADR-002` / `ADR-010`) | `hasta_standard` | `ACHARYA_18IN`, `VKP_24IN`, `MAYAMATA_72CM`, `CUSTOM_CM` | `ACHARYA_18IN` |
| Ayadi `c` Parameter (`ADR-003`) | `ayadi_c_parameter` | `CIRCUMFERENCE`, `THICKNESS`, `HEIGHT` | `CIRCUMFERENCE` |
| Well Authority (`ADR-004` / `CONFLICT-028`) | `well_authority` | `BRIHAT_SAMHITA`, `MAYAMATA` | `BRIHAT_SAMHITA` |
| Mahadwara Wall Order (`ADR-005`) | `mahadwara_counting_order` | `CLOCKWISE_PERIMETER`, `COUNTERCLOCKWISE_PERIMETER` | `CLOCKWISE_PERIMETER` |
| `BK-01` Ch.16 vs Sec.V (`ADR-006`) | `bk01_ch16_precedence` | `CHAPTER_16_CANON`, `SEC_V_SAMPLE_PLANS` | `CHAPTER_16_CANON` |
| Advisory Qualitative Rules (`ADR-007`) | `include_advisory_rules` | `true`, `false` | `true` |
| `BK-06` Navapadartha Aay (`ADR-009`) | `vkp_aay_formula_mode` | `PIND_TIMES_9_MOD_8`, `PIND_MOD_8` | `PIND_TIMES_9_MOD_8` |
| `BK-06` Bed Proportions (`ADR-011`) | `vkp_bed_proportion_mode` | `STANDARD_HALF_QUARTER`, `HEIGHT_ONE_THIRD`, `ROYAL_MINUS_EIGHTH` | `STANDARD_HALF_QUARTER` |
| Gridding Method (`CONFLICT-014`/`016`) | `gridding_method` | `SHAKTI_CHAKRA_EQUAL_ANGLE`, `PADVINYAAS_81_PROJECTED`, `COMPARE_BOTH` | `SHAKTI_CHAKRA_EQUAL_ANGLE` |
| North Anchor (`CONFLICT-015`) | `north_anchor_mode` | `BOUNDARY_N4_N5`, `BISECT_N5_SOMA` | `BOUNDARY_N4_N5` |
| Preset Profiles (`CONFLICT-001`–`031`) | `preset` | `MODERN_16ZONE_DEFAULT`, `CLASSICAL_NIRANJAN_BABU`, `CLASSICAL_NORTH_VISHWAKARMA`, `ELEMENTAL_COLOR_STRICT`, `APPLIEDVASTU_APARTMENT`, `DUAL_GRID_COMPARE`, `CUSTOM` | `MODERN_16ZONE_DEFAULT` |

## Interface Gallery

| Real Architectural Paint Swatches & What-If | Grounded AI Explainer |
| :---: | :---: |
| ![Colors & Paint Swatches](assets/screenshots/colors_swatches_1440.png) | ![Explain Tab](assets/screenshots/explain_tab.png) |

| Multi-Tradition Compare | Ayadi Shadvarga (`ADR-002` / `ADR-003`) |
| :---: | :---: |
| ![Compare View](assets/screenshots/compare_view.png) | ![Ayadi View](assets/screenshots/ayadi_view.png) |

| Settings & Conflict Toggles | |
| :---: | :---: |
| ![Settings Drawer](assets/screenshots/settings_drawer.png) | |

## Documentation & Governance

- [USER_GUIDE.md](USER_GUIDE.md) — Launching Studio, CAD tracing, multi-floor `.vastu.json`, and BYOK AI Explainer setup
- [docs/SRS.md](docs/SRS.md) — Frozen SRS v1.1 baseline (`v1.1-srs-freeze`)
- [docs/VASTU_RULES_HANDBOOK.md](docs/VASTU_RULES_HANDBOOK.md) — Immutable source-evidence archive for all `319` rules
- [docs/ADR.md](docs/ADR.md) — Architecture Decision Records (`ADR-001`–`ADR-011`)
- [docs/CONFLICTS_LOG.md](docs/CONFLICTS_LOG.md) — Cross-book conflict matrix (`CONFLICT-001`–`CONFLICT-031`)
- [docs/BOOK_INVENTORY.md](docs/BOOK_INVENTORY.md) — Source corpus inventory & extraction counts
- [docs/GLOSSARY.md](docs/GLOSSARY.md) — Source-grounded Vastu terminology (loaded live by `/api/glossary`)
- [schemas/](schemas/) — Canonical Draft 2020-12 JSON Schemas and field alias map

## Development & Verification

```powershell
pytest -v
python scripts/verify_stage15.py
```

`scripts/verify_stage15.py` enforces frozen `v1.1-srs-freeze` baseline integrity (`docs/`, `schemas/`, `rules/` SHA-256) and `v4.0-vishwakarma-canon` golden snapshot immutability (`tests/golden/`), `319 / 319` rule registration, core isolation (zero `fitz`/web/network/LLM imports in `src/vastu_core/`), zero external static URLs, pinned Midnight Graphite / Champagne / Muted Teal tokens with zero colored glow shadows and zero `innerHTML`/`outerHTML`/`insertAdjacentHTML` across `src/vastu_studio/static/js/*.js`, repo-wide modularity & complexity caps (`<= 280` lines/Python file, `<= 40` lines/Python function, `CC <= 8`, nesting `<= 3`, `<= 260` lines/JS file), valid README links and 6 curated assets, valid `.github/workflows/ci.yml`, `pytest` passing with `0` failures / `0` skipped / `0` warnings, triple performance benchmarks (`MODERN` & `COMPARE` `< 200 ms`, `compute_space_analytics` `< 100 ms`), and all 7 fresh Stage 15 Playwright E2E screenshots. GitHub Actions runs this exact gate on every push and pull request to `main`.
