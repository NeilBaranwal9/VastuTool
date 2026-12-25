# Architecture Decision Records (ADR) — VastuTool SRS v1.0 Freeze

Status: **FROZEN BASELINE (`v1.0-srs-freeze`)**  
Purpose: Close all `6` remaining active `BLOCKER` open questions (`OQ-003`, `OQ-013`, `OQ-021`, `OQ-025`, `OQ-031`, `OQ-047`) via explicit, transparent engineering configuration toggles modeled after Jagannatha Hora, define runtime semantics for the `51` `NEEDS_QUANTIFICATION` rules, and lock the Stage 7+ canonical schema and engine architecture.

Zero unverified Vastu rules are invented here; every decision exposes a user-configurable toggle with source-grounded defaults.

---

## `ADR-001` — Merit/Demerit Scoring Separation & Equality Tie-Break

- **Status:** `ACCEPTED`
- **Linked OQ / Conflicts:** `OQ-003` (`BLOCKER`); `SCORING_WEIGHTS_NOT_SPECIFIED_IN_BK01`–`BK05`
- **Context:** Manasara (`[BK-01 | p.017]`) evaluates total merit versus total demerit without publishing numeric rule weights or an equality tie-break (`merit == demerit`). `BK-02` (`[BK-02 | p.001]`) explicitly states its diagnostic report is not a numeric score. `BK-03`, `BK-04`, and `BK-05` likewise supply qualitative severity labels only.
- **Decision:** Decouple canonical rule evaluation from numeric scoring. Support two explicit modes:
  1. `"SEVERITY_TIER_ONLY"` (default): Emit exact counts per severity tier (`CRITICAL`, `HIGH`, `MEDIUM`, `LOW`, `INFO`) alongside `IDEAL` vs. `DEFECT` counts; when `merit_count == demerit_count`, emit `"verdict": "BALANCED_TIE"`.
  2. `"CONFIGURABLE_WEIGHTED"`: Compute a transparent weighted sum using explicit caller-provided weights (`engine_config.severity_weights`, default `{"CRITICAL": 4, "HIGH": 3, "MEDIUM": 2, "LOW": 1, "INFO": 0}`), labeled explicitly in `AuditReport` as an engineering heuristic rather than scripture.
- **Engine Config Flag & Default:**
  - `engine_config.scoring_mode`: `"SEVERITY_TIER_ONLY"` | `"CONFIGURABLE_WEIGHTED"` (default: `"SEVERITY_TIER_ONLY"`)
  - `engine_config.severity_weights`: object `{CRITICAL, HIGH, MEDIUM, LOW, INFO}` (default: `{"CRITICAL": 4, "HIGH": 3, "MEDIUM": 2, "LOW": 1, "INFO": 0}`)
- **Consequences & Edge Cases:** Zero fabricated scriptural weights exist in the default output. Equal counts yield `"BALANCED_TIE"` deterministically. Callers enabling `"CONFIGURABLE_WEIGHTED"` receive deterministic reproducible totals conditioned strictly on their recorded weight vector.

---

## `ADR-002` — `Angula` / `Hasta` Unit Standard Selection

- **Status:** `ACCEPTED`
- **Linked OQ / Conflicts:** `OQ-013` (`BLOCKER`, supersedes `OQ-001` / `OQ-002`)
- **Context:** `[BK-01 | p.045]` cites two conflicting physical definitions side by side:
  - P.K. Acharya (`Encyclopaedia of Architecture`): `1 angula = 3/4 in = 1.905 cm`, `1 hasta (kishku) = 24 angula = 18 in = 45.72 cm`, yielding `1 raju = 832 angula = 52 feet`.
  - Mayamata (`Fig 9.01`): `8 yava = 1 angula = 3.0 cm`, `1 hasta = 24 angula = 72.0 cm`.
  - `[BK-01 | p.053]`–`[BK-01 | p.054]` worked Ayadi example operates directly in `hasta` (`40 hasta × 27 hasta`) without mixing metric/imperial values, leaving the `1.57x` physical scale factor unresolved unless chosen explicitly.
- **Decision:** Default to `"ACHARYA_18IN"` because `[BK-01 | p.045]` uses `0.75 in` to derive the printed `52 feet` rope length (`832 × 0.75 in = 624 in = 52 ft`) and states `"kishku cubit (24 angula - 18\") also known as hasta"` as the primary measuring unit. Provide `"MAYAMATA_72CM"` and `"CUSTOM_CM"` as one-click toggles.
- **Engine Config Flag & Default:**
  - `engine_config.hasta_standard`: `"ACHARYA_18IN"` | `"MAYAMATA_72CM"` | `"CUSTOM_CM"` (default: `"ACHARYA_18IN"`)
  - `engine_config.custom_hasta_cm`: `number | null` (required positive float when `hasta_standard == "CUSTOM_CM"`, default: `null`)
- **Consequences & Edge Cases:** Every Ayadi output records the active `hasta_standard`, exact `hasta_cm`, and converted `(length_hasta, breadth_hasta)`. Setting `hasta_standard == "CUSTOM_CM"` with `custom_hasta_cm == null` or `<= 0` fails Layer A validation deterministically.

---

## `ADR-003` — Ayadi Parameter `c` Definition in `Vara` & `Tithi`

- **Status:** `ACCEPTED`
- **Linked OQ / Conflicts:** `OQ-021` (`BLOCKER`)
- **Context:** `[BK-01 | p.051]`–`[BK-01 | p.052]` states that Manasara defines parameter `c` in `Vara = (c × 9) % 7` and `Tithi = (c × 9) % 30` ambiguously as circumference, thickness, or height, and explicitly asks scholars to clarify which physical measurement to substitute. The worked example (`[BK-01 | p.053]`) lists `height 13 hasta` in prose while computing with `8` (`8 × 9 = 72`).
- **Decision:** Require explicit selection of parameter `c` via `engine_config.ayadi_c_parameter`, defaulting to `"CIRCUMFERENCE"` (`2 × (length_hasta + breadth_hasta)` when perimeter is supplied or derived from length/breadth). Support `"THICKNESS"` and `"HEIGHT"` deterministically, tagging every emitted `Vara` and `Tithi` record with the active `c` parameter name, numeric input value, and citation `[BK-01 | p.051]`.
- **Engine Config Flag & Default:**
  - `engine_config.ayadi_c_parameter`: `"CIRCUMFERENCE"` | `"THICKNESS"` | `"HEIGHT"` (default: `"CIRCUMFERENCE"`)
- **Consequences & Edge Cases:** If the caller selects `"THICKNESS"` or `"HEIGHT"` without supplying that dimension on `building`, the engine marks `Vara` and `Tithi` as `"MISSING_OPTIONAL_INPUT"` rather than silently substituting another dimension.

---

## `ADR-004` — Well Placement Authority in `E` and `W`

- **Status:** `ACCEPTED`
- **Linked OQ / Conflicts:** `OQ-025` (`BLOCKER`)
- **Context:** `[BK-01 | p.018]` and `[BK-01 | p.065]` (`Fig 13.03`, Mayamata) approve wells in `E` (wealth) and `W` (success/happiness), whereas `[BK-01 | p.064]` (`Table 13.03`, Brihat Samhita) restricts wells strictly to `N` and `NE`, penalizing `E` (loss of children) and `W` (weakness of women).
- **Decision:** Expose authority selection via `engine_config.well_authority`, defaulting to `"BRIHAT_SAMHITA"` (conservative `N`/`NE` restriction shared by both authorities). Selecting `"MAYAMATA"` activates `E` and `W` acceptance per `Fig 13.03`. Reports attach the alternate authority's verdict as a conflict annotation whenever `well` lies in `E` or `W`.
- **Engine Config Flag & Default:**
  - `engine_config.well_authority`: `"BRIHAT_SAMHITA"` | `"MAYAMATA"` (default: `"BRIHAT_SAMHITA"`)
- **Consequences & Edge Cases:** Zero ambiguity exists when wells sit in `N`/`NE` (both approve) or `SE`/`S`/`SW`/`NW`/`CENTER` (both penalize). Only `E` and `W` depend on `engine_config.well_authority`.

---

## `ADR-005` — Mahadwara 9-Division Wall Counting Order

- **Status:** `ACCEPTED`
- **Linked OQ / Conflicts:** `OQ-031` (`BLOCKER`)
- **Context:** Chapter 16 (`[BK-01 | p.074]`–`[BK-01 | p.075]`) omits starting corners for counting parts `1..9` on South and West walls. Sample plans verify two edges explicitly:
  - `[BK-01 | p.144]` (`20' × 30'` East road): `"The main entry in the east is given on the third and fourth grids from the north side."` (`East: N → S`) and `"fourth grid on the north side from the west side."` (`North: W → E`).
  - `[BK-01 | p.146]` (`40' × 60'` South road): `"The main entry in the east falls in the fourth grid from the north side."` (`East: N → S`).
  - Both verified edges traverse the perimeter clockwise (`North: W → E`, `East: N → S`). Subsequent sample plans (`[BK-01 | p.148]`, `p.150`, `p.152`, `p.154`, `p.155`) do not specify South or West starting corners.
- **Decision:** Set default counting order to `"CLOCKWISE_PERIMETER"` (`North: W→E`, `East: N→S`, `South: E→W`, `West: S→N`), matching both text-verified edges in `BK-01` Section V. Expose `"COUNTERCLOCKWISE_PERIMETER"` (`North: E→W`, `East: S→N`, `South: W→E`, `West: N→S`) as an explicit toggle.
- **Engine Config Flag & Default:**
  - `engine_config.mahadwara_counting_order`: `"CLOCKWISE_PERIMETER"` | `"COUNTERCLOCKWISE_PERIMETER"` (default: `"CLOCKWISE_PERIMETER"`)
- **Consequences & Edge Cases:** Reverses index `k` to `10 - k` cleanly under `"COUNTERCLOCKWISE_PERIMETER"`, with zero silent flipping of asymmetric wall segments (for example, `E` part 4 vs. part 6).

---

## `ADR-006` — `BK-01` `Kusumadanta` Chapter 16 vs. Section V Precedence

- **Status:** `ACCEPTED`
- **Linked OQ / Conflicts:** `OQ-047` (`BLOCKER`)
- **Context:** Chapter 16 (`[BK-01 | p.075]`) assigns `Kusumadanta` to the **West** wall (4th part) and `Mukhya`/`Bhallata`/`Soma` to the **North** wall (parts 3–5). By contrast, three Section V sample plans (`[BK-01 | p.152]`, `[BK-01 | p.154]`, `[BK-01 | p.155]`) place the **North**-wall entrance inside `Kusumadanta`.
- **Decision:** Default to `"CHAPTER_16_CANON"` (`Kusumadanta` on West wall part 4; aligns with `BK-02` and `BK-03` 32-pada canon where `Kusumadanta` / `Pushpadanta` sits on the West side). Provide `"SEC_V_SAMPLE_PLANS"` as a toggle solely to reproduce `BK-01` Section V sample layouts, always emitting an `INTERNAL_CONFLICT (OQ-047)` warning when active.
- **Engine Config Flag & Default:**
  - `engine_config.bk01_ch16_precedence`: `"CHAPTER_16_CANON"` | `"SEC_V_SAMPLE_PLANS"` (default: `"CHAPTER_16_CANON"`)
- **Consequences & Edge Cases:** Prevents silent misassignment of North entrances while preserving full audit fidelity to both sections of `BK-01`.

---

## `ADR-007` — Runtime Handling for `51` `NEEDS_QUANTIFICATION` Rules & Color Enum Isolation

- **Status:** `ACCEPTED`
- **Linked OQ / Conflicts:** `OQ-033`, `OQ-052`, and all `51` `NEEDS_QUANTIFICATION` rules across `BK-01`–`BK-05`
- **Context:** Out of `264` extracted corpus rules, `213` (`80.68%`) are `FULLY_DETERMINISTIC` and `51` (`19.32%`) depend on qualitative wording, missing RGB/hex shade definitions, visual-only diagrams, or unstated numeric cutoffs. Dropping these `51` rules loses source coverage; pretending they are closed-form math introduces fabricated constants.
- **Decision:**
  1. Execute all `213` `FULLY_DETERMINISTIC` rules under `"evaluation_mode": "STRICT_DETERMINISTIC"`.
  2. For the `51` `NEEDS_QUANTIFICATION` rules:
     - When the caller supplies an explicit boolean or enum assertion in `property_input`, evaluate deterministically and label `"evaluation_mode": "USER_ASSERTED_QUALITATIVE"`.
     - Otherwise, when `engine_config.include_advisory_rules == true` (default `true`), emit `"evaluation_mode": "ADVISORY_NEEDS_QUANTIFICATION"` with its linked `OQ-XXX` identifier and source citation.
  3. Isolate rule evaluation from RGB/hex values (`OQ-033`, `OQ-052`): rule evaluation operates strictly on canonical color-family enums (`RED`, `ORANGE`, `YELLOW`, `GREEN`, `BLUE`, `INDIGO`, `VIOLET`, `WHITE`, `CREAM`, `OFF_WHITE`, `BLACK`, `GREY`, `BROWN`, `PINK`, `METALLIC_GOLD`, `METALLIC_SILVER`, `METALLIC_COPPER`). Display swatches live exclusively in the presentation layer.
- **Engine Config Flag & Default:**
  - `engine_config.include_advisory_rules`: `boolean` (default: `true`)
- **Consequences & Edge Cases:** Zero corpus rules are discarded, zero thresholds are fabricated, and every `AuditReport` distinguishes strict computation from user-asserted and advisory findings.

---

## `ADR-008` — Canonical Schema Normalization & Stage 7+ Implementation Architecture

- **Status:** `ACCEPTED`
- **Linked OQ / Conflicts:** `CONFLICT-001`–`CONFLICT-019`; Stage 6 schema normalization
- **Context:** Stages 1–5 extracted `408` raw `inputs_required` strings across five independent sources containing overlapping room-specific and directional naming patterns (`kitchen.room_zone`, `colors.kitchen_wall_color`, `apartment.kitchen_zone`, `zone.code_16`). Building application code directly against `408` unnormalized strings would create brittle, duplicated input payloads.
- **Decision:**
  1. Preserve `docs/VASTU_RULES_HANDBOOK.md` (`264` rules, `17` PyYAML fences) and `docs/RAW_EXTRACTIONS/` untouched as immutable source-evidence archives.
  2. Normalize all `408` raw strings deterministically via `schemas/field_alias_map.json` into three canonical targets:
     - `schemas/property_input.schema.json` (JSON Schema Draft 2020-12)
     - `schemas/engine_config.schema.json` (JSON Schema Draft 2020-12, encoding all presets and toggles for `CONFLICT-001`–`CONFLICT-019` and `ADR-001`–`ADR-007`)
     - `schemas/derived_fields.json` (computed intermediate geometry, Ayadi, and lookup fields)
  3. Compile `rules/rules_registry.json` deterministically via `scripts/compile_rules.py` (sorted keys, fixed `indent=2`, zero timestamps, `content_sha256` integrity digest).
  4. Lock Stage 7+ runtime architecture to a pure offline Python `3.12+` library (`src/vastu_core/`) with zero network, database, or LLM dependencies:
     - `vastu_core.geometry`: 2D polygon centroid, `0°/360°` North wrap-around, equal `22.5°`/`11.25°` Shakti Chakra, `81`-Padvinyaas projection, cuts/extensions bar chart
     - `vastu_core.ayadi`: exact modular arithmetic with configurable `hasta_standard` (`ADR-002`) and `ayadi_c_parameter` (`ADR-003`)
     - `vastu_core.evaluator`: pure function `(PropertyInput, EngineConfig) -> AuditReport` loading `rules/rules_registry.json`
     - `vastu_core.colors`: 5-element and room color evaluator honoring `color_precedence_mode`
     - `vastu_core.remedies`: structural vs. zero-demolition planner with cross-rule conflict annotation
     - Verification bar: `pytest` golden-file regression covering all `264` rules, `19` conflict toggles, `6` ADR toggles, `0°/360°` wrap-around, `1:1` square vs. `1:2` rectangular plots, and byte-identical JSON determinism.
- **Engine Config Flag & Default:** Governed by `engine_config.preset` (default: `"MODERN_16ZONE_DEFAULT"`).
- **Consequences & Edge Cases:** Zero rule evidence is lost; Stage 7 implements one cohesive, strongly typed engine interface while preserving full traceability back to all `408` raw extraction strings and `295` source pages.

---

## `ADR-009` — `BK-06` Internal `Aay` Formula (`(Pind*9)%8` vs `Pind%8`) & `Navapadartha` Scope

- **Status:** `ACCEPTED`
- **Linked OQ / Conflicts:** `OQ-070` (`BLOCKER`); `CONFLICT-020`
- **Context:** In `BK-06`, `[BK-06 | p.282]` defines `Aay = (L * B) % 8` (`25 * 23 = 575 -> 7`), whereas `[BK-06 | p.300]`–`[BK-06 | p.305]` defines `Aay = (Pind * 9) % 8` (`651 * 9 % 8 = 3`) inside the 9-parameter `Navapadartha` worked example (`Aay`, `Vaar`, `Ansh`, `Dravya`, `Rinh`, `Nakshatra`, `Tithi mod 15`, `Yog`, `Aayu mod 120`).
- **Decision:** Expose explicit selection via `engine_config.vkp_aay_formula_mode`, defaulting to `"PIND_TIMES_9_MOD_8"` (matching the complete 9-parameter worked calculation at `[BK-06 | p.304]`) and supporting `"PIND_MOD_8"` (`[BK-06 | p.282]`). Keep `BK-01` linear 6-parameter Ayadi completely separate under `BK-01:Classical_8Dir_NiranjanBabu`.
- **Engine Config Flag & Default:** `engine_config.vkp_aay_formula_mode`: `"PIND_TIMES_9_MOD_8"` | `"PIND_MOD_8"` (default: `"PIND_TIMES_9_MOD_8"`).
- **Consequences & Edge Cases:** Both `BK-06` variants remain reproducible verbatim with zero silent mixing against `BK-01` Manasara formulas.

---

## `ADR-010` — `BK-06` `1 ungal = 1 in` (`24 in` / `60.96 cm` `Hasth`) Integration

- **Status:** `ACCEPTED`
- **Linked OQ / Conflicts:** `OQ-071` (`BLOCKER`); `CONFLICT-021` (extends `ADR-002`)
- **Context:** `BK-06` (`[BK-06 | p.513]`, `[BK-06 | p.538]`, `[BK-06 | p.1328]`) defines `1 ungal = 1.0 in` and `1 hasth = 24 ungal = 24 in = 60.96 cm` (`1 dand = 4 hasth = 96 in`), forming a third unit standard between `ACHARYA_18IN` (`45.72 cm`) and `MAYAMATA_72CM` (`72.0 cm`).
- **Decision:** Extend `engine_config.hasta_standard` enum with `"VKP_24IN"` (`60.96 cm`), preserving `"ACHARYA_18IN"` as the unchanged global default for `BK-01` and setting `"VKP_24IN"` as default on preset `"CLASSICAL_NORTH_VISHWAKARMA"`.
- **Engine Config Flag & Default:** `engine_config.hasta_standard` adds `"VKP_24IN"` (global default remains `"ACHARYA_18IN"`).
- **Consequences & Edge Cases:** Every Ayadi, Marma, and Dand computation records the active physical scale explicitly.

---

## `ADR-011` — `BK-06` Bed Proportion Formula Selector

- **Status:** `ACCEPTED`
- **Linked OQ / Conflicts:** `OQ-072` (`BLOCKER`); `CONFLICT-029`
- **Context:** Within `BK-06`, `[BK-06 | p.514]` prescribes `W = L/2` and `H = L/4` (`81 x 40.5 x 20.25 in`), `[BK-06 | p.519]` states `H = L/3`, and `[BK-06 | p.1102]` defines royal bed width as `W = L/2 - (L/2)/8`.
- **Decision:** Add `engine_config.vkp_bed_proportion_mode` defaulting to `"STANDARD_HALF_QUARTER"` (matching the printed diagram on `[BK-06 | p.515]`) with toggles `"HEIGHT_ONE_THIRD"` and `"ROYAL_MINUS_EIGHTH"`.
- **Engine Config Flag & Default:** `engine_config.vkp_bed_proportion_mode`: `"STANDARD_HALF_QUARTER"` | `"HEIGHT_ONE_THIRD"` | `"ROYAL_MINUS_EIGHTH"` (default: `"STANDARD_HALF_QUARTER"`).
- **Consequences & Edge Cases:** Preserves all three printed `BK-06` proportion formulas alongside `BK-01` `3:5` cot evaluation (`RULE-BK01-0187`).
