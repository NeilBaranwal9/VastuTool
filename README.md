# VastuTool

**Check any floor plan against 319 book-cited Vastu Shastra rules — 100% offline, with exact geometry and zero guesswork.** VastuTool is an architectural CAD floor-plan analyzer that calculates your rooms, zones, entrances, paint colors, and proportions deterministically on your own computer, showing exact book page numbers and verbatim quotes for every single finding.

![VastuTool Studio Walkthrough](assets/demo/vastutool_walkthrough.gif)

---

## What Problem Does This Solve? (Real Use Cases)

Most Vastu tools either give vague advice without sources or ask you to upload private home plans to a cloud chatbot. VastuTool runs locally, shows its math, and keeps every disagreement between classical and modern books out in the open.

1. **Homebuyers & Renters** — Upload a PDF, PNG, or JPG floor plan of a flat before signing a lease or purchase to spot major layout defects in under two minutes.
2. **Homeowners & Renovators** — Check wall and room colors with real named paint swatches and HEX codes, then preview safe **"What-If"** fixes before buying paint or breaking a wall.
3. **Architects & Vastu Consultants** — Compare North Indian (*Vishwakarma Prakash*), South Indian (*Niranjan Babu*), and Modern 16-zone schools side by side (like *Jagannatha Hora*), inspect `64`/`81`-Pada and *Marmsthan* overlays, and export white-label branded client PDF or offline HTML reports.
4. **Developers & Researchers** — Run a fast (`< 50 ms`), 100% offline, JSON-schema-validated Python rule engine and headless CLI with zero hallucinations and reproducible outputs.

---

## Get Started in 60 Seconds

Requires Python 3.11+ on Windows, macOS, or Linux.

```bash
git clone https://github.com/NeilBaranwal9/VastuTool.git && cd VastuTool
pip install -e ".[studio]"
python -m vastu_studio --open
```

Your browser opens **VastuTool Studio** automatically. If port `8000` is already busy, the launcher automatically picks the first free port in `8000..8020` and prints the active URL. Everything runs locally on `127.0.0.1` — your floor plans never leave your computer.

> Want headless CLI usage or automated tests instead? See [Development & Verification](#for-engineers--technical-reviewers) below.

---

## How to Use It (4 Simple Steps)

1. **Load or draw a floor plan** — Pick a sample plan, upload a local **PNG / JPG / WebP / multi-page PDF** blueprint (rasterized offline up to `15 MB`), or draw walls (`Thin`/`Normal`/`Thick`/`Bold`), **Windows**, **Doors**, and **Labels** with `0.5`-unit **Snap (`G`)** and **90° Ortho Lock (`Shift`)**. Place from a **45-object Residential (`33`) & Commercial/Industrial (`12`) SVG icon catalog** with live **Ideal / Acceptable / Avoid** zone heatmaps, **Auto-Place Best**, **Auto-Layout Pack**, and `2.5x` offline **PNG Export**.
2. **Set True North** — Open **North & Compass** on the left rail and drag the gold reticle (or type exact degrees `0°–359.9°` plus magnetic declination). All 16 directional wedges and verdicts recalculate live.
3. **Read your results in plain English** —
   - **Explain** gives a plain-English summary of what is working, what needs attention, and why — in instant offline mode by default.
   - **Colors** displays real named paint swatches (`Recommended`, `Alternative`, `Incompatible`) with HEX codes. Click any swatch to run a **1-click What-If** preview before applying it.
   - **Zones** shows `8`-, `16`-, and `32`-zone bar charts, a **5-Element Donut Chart** (*Water, Air, Fire, Earth, Space*), and a searchable **45-Devta** table.
   - **Entrances** renders an interactive **32-Pada Entrance Compass** with gold dots marking your placed doors — click any wedge to see its verdict and exact book quote.
   - **Verdicts** lets you filter and search every rule evaluation with verbatim source text and computed evidence.
4. **Compare schools, check proportions, or export a report** — Switch to **Compare** (`2–5` traditions side by side), open **Ayadi** to check building dimensions, or click **4 Branded Report** to export a white-label PDF or standalone offline `.html` client report.

---

## Key Terms in Plain English

New to Vastu Shastra? You only need these five terms to navigate the whole app:

| Term | Plain-English Meaning |
| --- | --- |
| **Brahmasthan** | The geometric center of your home or plot. VastuTool checks both the *mass centroid* (center of weight) and *geometric center* and flags cuts or L-shaped offsets. |
| **Shakti Chakra / 16 Zones** | A 16-slice compass wheel (`22.5°` per slice) centered on the Brahmasthan that groups the home into five elements (*Water, Air, Fire, Earth, Space*) and checks balance (`CUT` / `EXTENDED` / `BALANCED`). |
| **32 Entrance Padas** | The 32 equal doorway segments around the perimeter (`N1..N8`, `E1..E8`, `S1..S8`, `W1..W8`). Moving a front door even one pada can change its traditional rating. |
| **Ayadi** | Classical remainder formulas based on length, width, and height (6-parameter *Shadvarga* and 9-parameter *Navapadartha*) used to test building proportions. |
| **What-If & Dual-Mode Explainer** | *What-If* tests a paint, orientation, or fixture change safely without altering your saved plan. The *Dual-Mode Explainer* summarizes your audit offline by default (`0` network calls), with an optional Bring-Your-Own-Key LLM mode that verifies every citation against the rule registry. |

---

## Interface Gallery

| Studio Floor Plan & 16-Zone Shakti Chakra | Paint Swatches & 1-Click What-If |
| :---: | :---: |
| ![VastuTool Studio](assets/screenshots/studio_1440.png) | ![Colors & Paint Swatches](assets/screenshots/colors_swatches_1440.png) |

| Plain-English Grounded Explainer | Multi-Tradition Compare |
| :---: | :---: |
| ![Explain Tab](assets/screenshots/explain_tab.png) | ![Compare View](assets/screenshots/compare_view.png) |

| Ayadi Shadvarga & Navapadartha | Settings & Conflict Toggles |
| :---: | :---: |
| ![Ayadi View](assets/screenshots/ayadi_view.png) | ![Settings Drawer](assets/screenshots/settings_drawer.png) |

---

## For Engineers & Technical Reviewers

### System Architecture

```mermaid
flowchart LR
    Input["property_input.json / SVG CAD / PDF"] --> Core["vastu_core (Geometry + Ayadi + 319-Rule Registry)"]
    Config["EngineConfig (CONFLICT-001..031, ADR-001..011)"] --> Core
    Core --> Planners["Colors / Remedies / Compare / What-If / Analytics"]
    Planners --> Output["audit_report.json / CLI / Offline FastAPI Studio"]
    Output --> Explainer["Dual-Mode Explainer (Offline Default / Opt-In BYOK)"]
```

`src/vastu_core/` is strictly isolated from web, socket, PDF, HTTP, and LLM imports (`fitz`, `fastapi`, `starlette`, `uvicorn`, `httpx`, `urllib`, `requests`, `aiohttp`, `socket`). The browser UI uses zero external CDNs and zero `innerHTML`/`outerHTML`/`insertAdjacentHTML`.

### Verified Corpus & Performance Metrics

| Metric | Verified Value |
| --- | --- |
| Source Corpus | `6` texts (`BK-01`–`BK-06`), `1,634` extracted pages (`160 + 83 + 10 + 5 + 37 + 1,339`) |
| Registered Rules | `319 / 319` exact-quote rules (`0` deferred; `262` `STRICT_DETERMINISTIC`, `57` `ADVISORY_NEEDS_QUANTIFICATION`) — `BK01: 201`, `BK02: 27`, `BK03: 22`, `BK04: 7`, `BK05: 7`, `BK06: 55` |
| Functional Requirements | `169` (`docs/SRS.md`, frozen at `v1.1-srs-freeze`) |
| Explicit School Conflicts | `31` toggleable disagreements (`CONFLICT-001`–`CONFLICT-031`) |
| Architecture Decisions | `11` ADRs (`0` active blockers; canonical `rules_registry.json` SHA-256 `e721bef74c4b6bb8d7bbca7e845d98d02cdd8c518addd9f802e43d618b87e67f`) |
| Schema Normalization | `451` raw rule inputs → `123` canonical leaves (`96` property input + `27` engine config) + `19` derived |
| Stress Benchmark (`50` rooms, `200` fixtures) | `25.68 ms` median (`MODERN_16ZONE_DEFAULT`) / `44.78 ms` median (`DUAL_GRID_COMPARE` + `MULTI_PROFILE_COMPARE`, all `319` rules) / `2.56 ms` median (`compute_space_analytics`) |
| External Network Requests | `0` (offline core & zero-CDN Studio) |

### Headless CLI Quick Reference

```bash
python -m vastu_core presets
python -m vastu_core validate --input tests/fixtures/square_10x10_north0.json
python -m vastu_core audit --input tests/fixtures/square_10x10_north0.json --preset MODERN_16ZONE_DEFAULT
python -m vastu_core audit --input tests/fixtures/vishwakarma_house_bk06.json --preset CLASSICAL_NORTH_VISHWAKARMA
python -m vastu_core ayadi --length 40 --width 27 --unit HASTA --c-param HEIGHT --height 8
python -m vastu_core ayadi --length 31 --width 21 --unit HASTA --hasta-standard VKP_24IN --method both
python -m vastu_core compare --input tests/fixtures/classical_house_bk01.json --presets MODERN_16ZONE_DEFAULT CLASSICAL_NIRANJAN_BABU CLASSICAL_NORTH_VISHWAKARMA
python -m vastu_core what-if --input tests/fixtures/square_10x10_north0.json --mutations tests/fixtures/what_if_mutations_sample.json --preset MODERN_16ZONE_DEFAULT
```

<details>
<summary><strong>Jagannatha-Hora Configuration Toggles (<code>engine_config.*</code>)</strong></summary>

| Control | Flag | Options | Default |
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

</details>

### Documentation & Governance

- [USER_GUIDE.md](USER_GUIDE.md) — Studio controls, CAD tracing, multi-floor `.vastu.json`, and optional BYOK AI Explainer setup
- [docs/SRS.md](docs/SRS.md) — Frozen SRS v1.1 baseline (`v1.1-srs-freeze`)
- [docs/VASTU_RULES_HANDBOOK.md](docs/VASTU_RULES_HANDBOOK.md) — Verbatim source-evidence archive for all `319` rules
- [docs/ADR.md](docs/ADR.md) — Architecture Decision Records (`ADR-001`–`ADR-011`)
- [docs/CONFLICTS_LOG.md](docs/CONFLICTS_LOG.md) — Cross-book conflict matrix (`CONFLICT-001`–`CONFLICT-031`)
- [docs/BOOK_INVENTORY.md](docs/BOOK_INVENTORY.md) — Source corpus inventory & extraction counts
- [docs/GLOSSARY.md](docs/GLOSSARY.md) — Source-grounded Vastu terminology (loaded live by `/api/glossary`)
- [schemas/](schemas/) — Draft 2020-12 JSON Schemas (`property_input`, `engine_config`, `audit_report`, alias map)

### Development & Verification

```bash
pip install -e ".[studio,dev]"
python -m playwright install chromium
pytest -v
python scripts/verify_stage16.py
```

`scripts/verify_stage16.py` runs on every push and pull request to `main` via `.github/workflows/ci.yml`, verifying frozen `v1.1-srs-freeze` / `v4.0-vishwakarma-canon` integrity, `319 / 319` rule registration, `45 / 45` CAD catalog (`33` RES + `12` COM), core isolation, zero external static URLs, design tokens, modularity caps, valid README links and curated screenshots, `pytest` with zero warnings, stress/analytics/placement benchmarks, and Playwright E2E screenshots.
