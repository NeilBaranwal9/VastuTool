# VastuTool Studio — User Guide

VastuTool Studio is a **100% offline, deterministic** architectural workbench for checking residential floor plans against **319 cited Vastu Shastra rules** across classical and modern references (`BK-01` through `BK-06`). Every calculation, zone share, color recommendation, and remedy comes strictly from the verified local Python core engine (`src/vastu_core/`).

---

## 1. Launching VastuTool Studio

```powershell
python -m vastu_studio
```

Useful flags:
- `--port 8000` — preferred local port (default `8000`). If port `8000` is busy, VastuTool Studio **automatically falls back to the next free port (`8001`–`8020`)** and prints the exact URL.
- `--strict-port` — fail instead of picking a fallback port.
- `--open` — launch your default web browser automatically.
- `--host 127.0.0.1` — bind locally (default, offline).

You can also run headless CLI audits:
```powershell
python -m vastu_core audit --input tests/fixtures/square_10x10_north0.json --preset MODERN_16ZONE_DEFAULT
python -m vastu_core ayadi --length 40 --width 27 --unit HASTA --c-param HEIGHT --height 8
```

---

## 2. Tracing a Floor Plan & Using CAD Tools

Use the **floating toolbar** centered over the drafting canvas:
- **Select** — click any room, door, or fixture to inspect/edit/delete; drag plot or selected room **corner vertex handles** directly to reshape the geometry.
- **Plot** — click points to trace the outer plot boundary, then double-click or press **Close Polygon**.
- **Room** — choose a room type and initial color in the left **Plan & Blueprint** accordion, then click polygon corners.
- **Door / Fixture** — click directly on the floor plan to place openings or fixtures (stove, WC, well, bed, safe, staircase, etc.).
- **Snap (`G`)** — toggles snapping vertices to `0.5` unit grid increments.
- **90° Ortho Lock (`Shift` hold or toggle)** — locks wall segments cleanly to horizontal/vertical axes with a live dashed preview line and segment length readout.
- **Undo / Redo (`Ctrl+Z` / `Ctrl+Y`)** — 50-step snapshot stack for every edit on the active floor.
- **Fit (`F`)** — recenters and zooms the floor plan cleanly into view.

### Drawing Walls, Windows, Labels & Using the 45-Object Catalog
- **Draw Tools (Left Dock):** `Wall` (2-click segment with `Thin`, `Normal`, `Thick`, `Bold` thickness presets), `Select`, `Label` (inline blueprint text popover), `Door`, and `Window` (snaps cleanly to outer plot or interior wall segments).
- **45-Object Architectural Catalog:** Searchable **RES (`33` residential)** and **COM (`12` commercial/industrial)** inline SVG icon grids. Selecting any tile renders a live translucent **Placement Guidance Heatmap** (`Ideal` / `Acceptable` / `Avoid`) plus a Champagne **Best Spot** crosshair grounded in the active tradition (`MODERN_16ZONE_DEFAULT`, `CLASSICAL_NIRANJAN_BABU`, or `CLASSICAL_NORTH_VISHWAKARMA`).
- **Auto-Place Best (`A`) & Auto-Layout Pack:** Click manually anywhere on the blueprint, press `A` / **Auto-Place Best** to snap to the highest-scoring collision-free coordinate, or open **Auto-Layout Pack** (`Essential Home Pack`, `Industrial / Office Pack`, or custom selection) to place multiple items deterministically with before/after defect delta and 1-click **Undo**.
- **High-Quality PNG Export:** Click **Export PNG** in the left dock to download a `2.5x` HiDPI Midnight Graphite `.png` of your blueprint and active overlays completely offline.
- **Delete (`Delete`/`Backspace`):** Removes any selected wall, label, room, door, window, or catalog object with full Undo/Redo support.

### Uploading a Blueprint Image or PDF
In the left **Plan & Blueprint** accordion, click **Blueprint** to load a `PNG`, `JPG`, `WebP`, or multi-page **`PDF`** (rasterized offline in memory up to `15 MB` via PyMuPDF, zero temp files, never uploaded to any cloud). Multi-page PDFs display a page selector (`PDF Page 1/N`). Use the opacity slider to fade it underneath the SVG Shakti Chakra, `3×3`, `64-Pada Manduka`, `81-Pada Paramasayika`, `Marmsthan & Vansh Lines`, `Vastu Purusha Mandala`, and `Dual Center Offset` overlays while you trace.

---

## 3. Aligning True North

Open the **North & Compass** accordion on the left rail:
- Drag the cyan reticle on the rotary dial or type exact degrees (`0°–359.9°`).
- Add **Declination** if your reading came from a magnetic compass instead of True North.
- Every rotation updates the SVG Shakti Chakra, 32 entrance padas, and re-runs the deterministic audit live.

---

## 4. Multi-Floor Projects (`.vastu.json`)

- Use the **floor switcher pill** in the top header (`Ground Floor ▾`) to switch between floors.
- Click **`+`** to add a new floor copying the outer plot footprint cleanly from the active floor.
- Open **Export ▾ → Save Project (`.vastu.json`)** to save all floors plus your active tradition/ADR settings into one file.
- Import either a multi-floor `.vastu.json` project or a legacy single-floor `property_input.json` via **Plan & Blueprint → Import**.

---

## 5. Understanding the Audit Views

- **Explain (Default Right Tab):** Translates the current audit into plain English — headline health summary, what the engine just calculated, top defects with easiest next steps, and what is working. Click **Explain** on any verdict card, room color card, zone bar, or Ayadi output for a focused breakdown.
- **Verdicts:** Search and filter all active rule evaluations (`DEFECT`, `IDEAL`, `CONDITIONAL`, book, severity). Click a card to view its exact verbatim quote from the source text and computed evidence JSON.
- **Colors:** Shows allowed and forbidden color families per room under the active color precedence mode. Click any allowed color swatch to preview a **What-If** change (`Resolved` vs `Introduced` defect counts) before clicking **Apply** or **Revert**.
- **Zones:** Complete multi-resolution space analytics suite with **8-Zone**, **16-Zone**, **32-Pada** bar charts, **5-Element** SVG donut chart (`Water`/`Air`/`Fire`/`Earth`/`Space`), searchable **45-Devta** energy table (`BK-02` vs `BK-05` numbering), and **Dual Center (Brahmasthan)** mass-vs-geometric offset readout. Click any 16-zone row to explain it.
- **Entrances:** Interactive **32-Pada SVG Entrance Compass** (`N1`..`W8`) colored for the active school profile (`BK-03` vs `BK-06` North vs `BK-01`) with gold markers for placed doors. Click any pada wedge to inspect its status, area share, citation, verbatim quote, and jump directly to its rule in **Verdicts**.
- **Remedies:** Prioritized zero-demolition and structural remedies filtered by your Settings toggles.
- **Compare:** Side-by-side comparison across 2 to 5 presets highlighting `CONFLICT-001..031` disagreements, including North Indian `CLASSICAL_NORTH_VISHWAKARMA` (`BK-06`).
- **Ayadi:** Computes both Manasara / Brihat Samhita 6-parameter Shadvarga (`BK-01`: `Aya`, `Vyaya`, `Rksa`, `Yoni`, `Vara`, `Tithi`, `Vayas`) and Vishwakarma Prakash 9-parameter area-based (`Pind = L × B`) Navapadartha (`BK-06`: `Aay`, `Vaar`, `Ansh`, `Dravya`, `Rinh`, `Nakshatra`, `Tithi`, `Yog`, `Aayu`), contrasting `ACHARYA_18IN` (`45.72 cm`), `VKP_24IN` (`60.96 cm`), and `MAYAMATA_72CM` (`72.0 cm`) (`ADR-002` / `ADR-010`).
- **Guide:** Interactive 4-step walkthrough, keyboard shortcuts, and searchable source-grounded Glossary.

---

## 6. Using the Zero-Hardcoding Dual-Mode Explainer

Every explanation and Q&A response in **both** modes originates strictly from a deterministic, SHA-256-fingerprinted **`EvidencePacket`** assembled from your active `AuditReport`, `rules/rules_registry.json` (`319` rules), `docs/GLOSSARY.md`, `docs/CONFLICTS_LOG.md` (`31` conflicts), and `docs/ADR.md` (`11` ADRs).

1. **Deterministic Mode (Default — Offline, Instant, Zero API Key):**
   - Zero network calls, byte-identical output, and dynamic quick-prompt chips derived from the actual defective rooms, zones, and conflicts on the active floor.
   - Expand **Inspect Deterministic Evidence Packet** on any card or chat reply to inspect `packet_sha256` and exact proof IDs.
2. **LLM Grounded Mode (Opt-In — OpenAI-Compatible / Local Ollama):**
   - Open **Settings → AI Explainer Provider**, choose a quick-fill preset (`Ollama Local`, `Groq`, `Gemini`, `OpenRouter`, or `Custom`), enter `Base URL`, `Model`, optional `API Key` (stored only in browser `localStorage`, never exported in `.vastu.json`), and `Temperature (0.0–0.3)`.
   - Click **Test Connection** to verify endpoint reachability and latency without exposing your API key.
   - Switch the toggle at the top of the **Explain** tab to **LLM Grounded**. Every response runs through a deterministic post-generation citation verifier (`RULE-BK*`, `CONFLICT-*`, `ADR-*`); hallucinated citations are flagged explicitly, and unreachable endpoints fall back cleanly to Deterministic Mode. Click any verified `RULE-BK*` citation pill to jump directly to that rule in **Verdicts**.
   - Environment variables (`VASTU_AI_BASE_URL`, `VASTU_AI_MODEL`, `VASTU_AI_API_KEY`) are also supported as server defaults.

---

## 7. Vishwakarma Prakash North Indian Canon (`BK-06`)

Select the **`CLASSICAL_NORTH_VISHWAKARMA`** preset in **Settings** (or via CLI `--preset CLASSICAL_NORTH_VISHWAKARMA`) to evaluate the 55 rules from *The Vishwakarma Prakash Retold*:
- **`VKP_24IN` (`ADR-010`, `CONFLICT-021`)**: `1 ungal = 1.0 in = 2.54 cm`, `1 hasth = 24 in = 60.96 cm`.
- **9-Parameter Navapadartha Ayadi (`ADR-009`, `CONFLICT-020`)**: Uses area `Pind = L × B` (in Hasta) with `vkp_aay_formula_mode` (`PIND_TIMES_9_MOD_8` vs `PIND_MOD_8`). Run headless via `python -m vastu_core ayadi --length 31 --width 21 --unit HASTA --hasta-standard VKP_24IN --method both`.
- **Bed Proportions (`ADR-011`, `CONFLICT-029`)**: Toggle `vkp_bed_proportion_mode` between `STANDARD_HALF_QUARTER`, `HEIGHT_ONE_THIRD`, and `ROYAL_MINUS_EIGHTH`.
- **Site, Vedh, Shailya & Grihavinyas Checks**: Evaluates subterranean `Shailya` (7-ft clearing), `Sanghat`/`Chaya`/`Dand` Vedh buffers, North Indian 32-pada ideal entrances (`E2`, `E3`, `S4`, `W5`, `N3`, `N4`, `N5`), `SSW` toilet, and `N` storeroom conventions (`CONFLICT-022..031`).

---

## 8. Settings & Exporting Reports

- Open **Settings** to switch presets (`MODERN_16ZONE_DEFAULT`, `CLASSICAL_NIRANJAN_BABU`, `CLASSICAL_NORTH_VISHWAKARMA`, `ELEMENTAL_COLOR_STRICT`, `APPLIEDVASTU_APARTMENT`, `DUAL_GRID_COMPARE`) or individually toggle every `CONFLICT-001..031` and `ADR-001..011` control (gridding method, North anchor, color precedence, well authority, Hasta standard, Ayadi `c` parameter, Navapadartha `Aay` mode, bed proportion mode, advisory rules, scoring mode).
- Use **Export ▾ → Branded PDF Report** (or Step `4 Branded Report` in the Studio workflow strip) to open the **White-Label Branded Consultant Report Builder** (practice logo upload, consultant/client metadata saved solely in browser `localStorage`, 10 selectable report modules, print-ready PDF, and standalone offline `.html` client report download). You can also download `.vastu.json` projects, raw floor input JSON, or schema-valid audit JSON.
