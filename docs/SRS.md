# Software Requirements Specification (SRS) — VastuTool v1.1 (CORPUS EXPANSION CANDIDATE)

Standard: IEEE 830 / ISO/IEC/IEEE 29148  
Version: `v1.1 — CORPUS EXPANSION CANDIDATE (Stages 1–12A)`  
Source Material: *Handbook of Vastu* (`BK-01`, `BK-01:Classical_8Dir_NiranjanBabu`) + *16-Zone Vastu Shastra & Remedial Audit Reference (MahaVastu Method)* (`BK-02`, `BK-02:Modern_16Zone_32Entrance`) + *Elemental Balancing Through Colours in Vastu Shastra* (`BK-03`, `BK-03:Modern_16Zone_ElementalColor`) + *Correct Vastu Energy Zone Gridding Methodology* (`BK-04`, `BK-04:Geometric_Gridding_Methodology`) + *AppliedVastu Flat & Apartment Vastu Reference* (`BK-05`, `BK-05:Modern_Apartment_AppliedVastu`) + *The Vishwakarma Prakash Retold (Ancient Science of Vastu)* (`BK-06`, `BK-06:Classical_North_VishwakarmaPrakash`)  
Freeze Gate: [ADR.md](./ADR.md) (`ADR-001`–`ADR-008`+) | `schemas/*.schema.json` | `rules/rules_registry.json` | Branch `stage-12-bk06`

---

## 1. Introduction

### 1.1 Purpose
This Software Requirements Specification (SRS) defines requirements for Stage 1 (`v0.1`) of a deterministic Vastu Shastra evaluation engine modeled after Jagannatha Hora's calculation transparency. Every requirement, data field, formula, and rule trace in this version is strictly derived from `BK-01` (*Handbook of Vastu* by B. Niranjan Babu).

### 1.2 Version
`0.1 — Stage 1 (BK-01)`

### 1.3 Target Users
- Architects, civil engineers, and residential/commercial planners evaluating site and floor-plan compliance against `BK-01`.
- Software engineers implementing the deterministic geometry, Ayadi math, and rule-evaluation engine.
- Vastu practitioners and auditors requiring auditable, page-cited rule evaluations.

### 1.4 Reference Documents
- [GLOSSARY.md](./GLOSSARY.md) — Source-grounded Vastu domain glossary.
- [BOOK_INVENTORY.md](./BOOK_INVENTORY.md) — Source text inventory and extraction metadata.
- [VASTU_RULES_HANDBOOK.md](./VASTU_RULES_HANDBOOK.md) — Deterministic rules, formulas, and lookup tables from `BK-01`.
- [OPEN_QUESTIONS.md](./OPEN_QUESTIONS.md) — Unspecified logic, missing quantifications, and internal conflicts logged during extraction.
- [BK-01_raw.md](./RAW_EXTRACTIONS/BK-01_raw.md) — Raw sequential YAML rule extractions.

---

## 2. System Scope & Layered Architecture

### 2.1 Four-Layer Architecture
- **Layer A: Input Capture & Validation** — Captures structured property, plot, orientation, room, opening, fixture, color, surroundings, and dimension inputs; validates types, units, ranges, and required fields against Section 3 schemas.
- **Layer B: Computational Geometry & Ayadi Math Engine** — Performs unit conversions, compass/cardinal/intercardinal sector mapping, plot-shape classification, Brahmasthan/grid derivation, ratio checks, and Ayadi modular arithmetic strictly per `BK-01`.
- **Layer C: Deterministic Rule Engine** — Pure function `(PropertyInput, EngineConfig) -> DeterministicAuditReport` evaluating all `RULE-BK01-XXXX` entries under `BK-01:Classical_8Dir_NiranjanBabu` with zero randomness and zero external API calls.
- **Layer D: Report & Citation Renderer** — Produces structured, human- and machine-readable audit reports containing rule IDs, evaluations, severities, exact `[BK-01 | p.XXX]` citations, verbatim quotes, applied formulas, and linked open questions.

### 2.2 Stage 1 In-Scope
- Data models, validation rules, geometric definitions, Ayadi formulas, placement rules, color rules, fixture/water/fire rules, plot/road/slope rules, and remedies explicitly supported by `BK-01`.
- Source traceability from every `RULE-BK01-XXXX` to exact extracted OCR page text and `FR-BK01-XXX`.

### 2.3 Deferred to Later Stages
- Application code implementation (frontend, backend, API, database, engine implementation).
- Multi-book tradition merging and cross-book conflict resolution (beyond `BK-01`).
- Unspecified numerical scoring weights, RGB/hex color definitions, and unstated angular tolerances (tracked in `OPEN_QUESTIONS.md`).
- Visual CAD/floor-plan parsing and automated computer-vision room recognition.

---

## 3. Input Data Model & Validation Schemas

| Field Path | Type | Unit | Allowed Values / Range | Required | Used By Rules |
| --- | --- | --- | --- | --- | --- |
| `engine_config.tradition_profile` | `enum` | none | `["BK-01:Classical_8Dir_NiranjanBabu"]` | Yes | All `RULE-BK01-*` |
| `engine_config.measurement_unit` | `enum` | none | `["FEET", "INCHES", "METERS", "CM", "HASTA", "ANGULA"]` | Yes | Geometry / Ayadi rules |
| `surroundings.tree_type` | `enum` | none | `["PALM", "COCONUT", "OTHER", "NONE"]` | No | `RULE-BK01-0001` |
| `surroundings.tree_covered_with_anthills` | `boolean` | none | `true / false` | No | `RULE-BK01-0001` |
| `fixtures.water_tank.east_side_length` | `number` | `engine_config.measurement_unit` | `> 0` | No | `RULE-BK01-0002` |
| `fixtures.water_tank.west_side_length` | `number` | `engine_config.measurement_unit` | `> 0` | No | `RULE-BK01-0002` |
| `fixtures.water_tank.north_side_length` | `number` | `engine_config.measurement_unit` | `> 0` | No | `RULE-BK01-0002` |
| `fixtures.water_tank.south_side_length` | `number` | `engine_config.measurement_unit` | `> 0` | No | `RULE-BK01-0002` |
| `dimensions.length_angula` | `number` | `ANGULA` | `>= 0` | No | `RULE-BK01-0003` |
| `dimensions.length_hasta` | `number` | `HASTA` | `>= 0` | No | `RULE-BK01-0003` |
| `audit.total_merit_score` | `number` | `points` | `>= 0` | No | `RULE-BK01-0004` |
| `audit.total_demerit_score` | `number` | `points` | `>= 0` | No | `RULE-BK01-0004` |
| `fixtures.well.zone` | `enum` | none | `["N", "NE", "E", "SE", "S", "SW", "W", "NW", "CENTER"]` | No | `RULE-BK01-0005` |
| `remedies.applied_items` | `array<enum>` | none | Subset of `["PYRAMID", "MIRROR", "YANTRA", "OTHER"]` | No | `RULE-BK01-0006` |
| `calendar.lunar_month` | `enum` | none | `["CHAITRA", "VAISHAKA", "JYESHTA", "ASHADA", "SHRAVANA", "BHADRAPADA", "ASHWAYUJA", "KARTHIKA", "MARGASIRA", "PUSHYA", "MAGHA", "PHALGUNA"]` | No | `RULE-BK01-0007` |
| `mandala.vastu_mode` | `enum` | none | `["NITYA", "CHARA", "STHIRA"]` | Yes | `RULE-BK01-0008` |
| `plot.shape` | `enum` | none | `["SQUARE", "RECTANGLE", "IRREGULAR", "OTHER"]` | Yes | `RULE-BK01-0009` |
| `plot.corner_cuts` | `array<enum>` | none | Subset of `["NE", "SE", "SW", "NW"]` | No | `RULE-BK01-0010`, `RULE-BK01-0011`, `RULE-BK01-0012`, `RULE-BK01-0013` |
| `plot.polygon_vertices` | `array<{x: number, y: number}>` | `engine_config.measurement_unit` | Ordered closed ring, `>= 3` vertices, non-self-intersecting | Yes | `RULE-BK01-0014` |
| `plot.oriented_to_cardinal_directions` | `boolean` | none | `true / false` | Yes | `RULE-BK01-0015` |
| `plot.length` | `number` | `engine_config.measurement_unit` | `> 0` | Yes | `RULE-BK01-0016` |
| `plot.width` | `number` | `engine_config.measurement_unit` | `> 0` | Yes | `RULE-BK01-0016` |
| `plot.slope_direction` | `enum` | none | `["N", "NE", "E", "SE", "S", "SW", "W", "NW", "FLAT"]` | No | `RULE-BK01-0017` |
| `property.building_type` | `enum` | none | `["RESIDENTIAL", "TEMPLE", "COMMERCIAL", "INDUSTRIAL", "OTHER"]` | Yes | `RULE-BK01-0018` |
| `plot.elevated_side` | `enum` | none | `["N", "NE", "E", "SE", "S", "SW", "W", "NW", "NONE"]` | No | `RULE-BK01-0018`, `RULE-BK01-0021` |
| `surroundings.adjacent_landmarks` | `array<enum>` | none | Subset of `["TEMPLE", "BURIAL_GROUND", "FACTORY", "OTHER"]` | No | `RULE-BK01-0019` |
| `plot.facing_direction` | `enum` | none | `["N", "NE", "E", "SE", "S", "SW", "W", "NW"]` | Yes | `RULE-BK01-0020` |
| `plot.already_purchased` | `boolean` | none | `true / false` | No | `RULE-BK01-0021` |
| `plot.center_raised_tortoise` | `boolean` | none | `true / false` | No | `RULE-BK01-0023` |
| `plot.extensions` | `array<enum>` | none | Subset of `["N", "NE", "E", "SE", "S", "SW", "W", "NW"]` | No | `RULE-BK01-0024` |
| `plot.smaller_between_bigger_plots` | `boolean` | none | `true / false` | No | `RULE-BK01-0025` |
| `plot.expansion_direction` | `enum` | none | `["N", "NE", "E", "SE", "S", "SW", "W", "NW", "NONE"]` | No | `RULE-BK01-0026` |
| `plot.soil_texture` | `enum` | none | `["SOFT", "HARD", "ROCKY", "OTHER"]` | No | `RULE-BK01-0027` |
| `plot.soil_smell_and_taste` | `enum` | none | `["SWEET", "SOUR", "BITTER", "FOUL", "NEUTRAL"]` | No | `RULE-BK01-0027` |
| `plot.soil_hollow_underneath` | `boolean` | none | `true / false` | No | `RULE-BK01-0027` |
| `plot.soil_pit_refill_status` | `enum` | none | `["OVERFLOWS", "JUST_FILLS", "INSUFFICIENT"]` | No | `RULE-BK01-0028` |
| `plot.depressed_side` | `enum` | none | `["N", "NE", "E", "SE", "S", "SW", "W", "NW", "NONE"]` | No | `RULE-BK01-0029` |
| `plot.corner_elevations.ne` | `number` | `engine_config.measurement_unit` | any finite elevation | No | `RULE-BK01-0030` |
| `plot.corner_elevations.nw` | `number` | `engine_config.measurement_unit` | any finite elevation | No | `RULE-BK01-0030` |
| `plot.corner_elevations.se` | `number` | `engine_config.measurement_unit` | any finite elevation | No | `RULE-BK01-0030` |
| `plot.corner_elevations.sw` | `number` | `engine_config.measurement_unit` | any finite elevation | No | `RULE-BK01-0030` |
| `surroundings.veedhi_shoola_directions` | `array<enum>` | none | Subset of `["N_OF_NE", "E_OF_NE", "S_OF_SE", "E_OF_SE", "N_OF_NW", "W_OF_NW", "W_OF_SW", "S_OF_SW"]` | No | `RULE-BK01-0031`–`RULE-BK01-0039` |
| `plot.is_corner_plot` | `boolean` | none | `true / false` | Yes | `RULE-BK01-0040`, `RULE-BK01-0041` |
| `plot.corner_direction` | `enum` | none | `["NE", "SE", "SW", "NW", "NONE"]` | No | `RULE-BK01-0040`, `RULE-BK01-0041` |
| `plot.already_occupied` | `boolean` | none | `true / false` | No | `RULE-BK01-0041` |
| `plot.site_ploughed_and_levelled` | `boolean` | none | `true / false` | No | `RULE-BK01-0042` |
| `plot.debris_cleared` | `boolean` | none | `true / false` | No | `RULE-BK01-0042` |
| `building.cardinal_alignment_deg` | `number` | `degrees` | `[-180, 180]` | Yes | `RULE-BK01-0043` |
| `compound_wall.cardinal_alignment_deg` | `number` | `degrees` | `[-180, 180]` | No | `RULE-BK01-0043` |
| `orientation.sankhu_type` | `enum` | none | `["UTTAMA", "MADHYAMA", "ADHAMA"]` | No | `RULE-BK01-0044` |
| `orientation.sankhu_base_square_side_inches` | `number` | `INCHES` | `> 0` | No | `RULE-BK01-0044` |
| `orientation.sankhu_height` | `number` | `engine_config.measurement_unit` | `> 0` | No | `RULE-BK01-0045` |
| `orientation.forenoon_shadow_point` | `{x: number, y: number}` | `engine_config.measurement_unit` | finite 2D point on circle `R = 2h` | No | `RULE-BK01-0045` |
| `orientation.afternoon_shadow_point` | `{x: number, y: number}` | `engine_config.measurement_unit` | finite 2D point on circle `R = 2h` | No | `RULE-BK01-0045` |
| `orientation.measurement_solar_sign` | `enum` | none | 12 Rasis (`MESHA`..`MEENA`) | No | `RULE-BK01-0046` |
| `building.facing_direction` | `enum` | none | `["N", "NE", "E", "SE", "S", "SW", "W", "NW"]` | Yes | `RULE-BK01-0047` |
| `site_rituals.plot_deity_offerings_completed` | `boolean` | none | `true / false` | No | `RULE-BK01-0048` |
| `dimensions.object_type` | `enum` | none | `["IDOL", "RESIDENTIAL_BUILDING", "TEMPLE", "PALACE", "CONVEYANCE", "COUCH"]` | No | `RULE-BK01-0049` |
| `dimensions.length_value` | `number` | `engine_config.measurement_unit` | `> 0` | Yes | `RULE-BK01-0050` |
| `engine_config.angula_standard` | `enum` | none | `["ACHARYA_MANASARA", "MAYAMATA"]` | Yes | `RULE-BK01-0051` |
| `building.length_ayadi` | `integer` | `HASTA` (`[BK-01 | p.053]`) | `> 0` | Yes | `RULE-BK01-0052`, `RULE-BK01-0054`, `RULE-BK01-0055`, `RULE-BK01-0057`, `RULE-BK01-0061`, `RULE-BK01-0062` |
| `building.breadth_ayadi` | `integer` | `HASTA` (`[BK-01 | p.053]`) | `> 0` | Yes | `RULE-BK01-0053`, `RULE-BK01-0054`, `RULE-BK01-0056`–`RULE-BK01-0058`, `RULE-BK01-0061`, `RULE-BK01-0062` |
| `building.circumference_or_height_ayadi` | `integer` | `HASTA` (`OQ-021`) | `> 0` | No | `RULE-BK01-0059`, `RULE-BK01-0060` |
| `engine_config.tithi_pournima_mode` | `enum` | none | `["EXEMPT_POURNIMA", "STRICT_AMAVASYA"]` | No | `RULE-BK01-0060` |
| `engine_config.ayadi_target_entity` | `enum` | none | `["BUILDING", "SITE"]` | Yes | `RULE-BK01-0061` |
| `ayadi.aya_status` | `enum` | none | `["IDEAL", "ACCEPTABLE", "CONDITIONAL", "DEFECT"]` | Derived | `RULE-BK01-0063` |
| `ayadi.vyaya_status` | `enum` | none | `["IDEAL", "ACCEPTABLE", "CONDITIONAL", "DEFECT"]` | Derived | `RULE-BK01-0063` |
| `ayadi.yoni_status` | `enum` | none | `["IDEAL", "ACCEPTABLE", "CONDITIONAL", "DEFECT"]` | Derived | `RULE-BK01-0063` |
| `ayadi.rksa_status` | `enum` | none | `["IDEAL", "ACCEPTABLE", "CONDITIONAL", "DEFECT"]` | Derived | `RULE-BK01-0063` |
| `mandala.grid_size` | `enum` | none | `[8, 9]` (64-pada / 81-pada) | Yes | `RULE-BK01-0064` |
| `rooms.items[].type` | `enum` | none | Room type enum (starting with `"FAMILY_DEITY_TEMPLE"`; extended in later batches) | No | `RULE-BK01-0065` |
| `rooms.items[].zone` | `enum` | none | `["N", "NE", "E", "SE", "S", "SW", "W", "NW", "CENTER"]` | No | `RULE-BK01-0064`, `RULE-BK01-0065` |
| `brahmasthana.has_dirty_items_or_leftovers` | `boolean` | none | `true / false` | No | `RULE-BK01-0064` |
| `fixtures.heavy_or_structural_points` | `array<{kind: enum, x: number, y: number}>` | `engine_config.measurement_unit` | `kind` in `["NAIL", "PILLAR", "PEG", "HEAVY_OBJECT"]` | No | `RULE-BK01-0066` |
| `construction.pooja_corner` | `enum` | none | `["N", "NE", "E", "SE", "S", "SW", "W", "NW"]` | No | `RULE-BK01-0067` |
| `construction.priest_facing_direction` | `enum` | none | `["N", "NE", "E", "SE", "S", "SW", "W", "NW"]` | No | `RULE-BK01-0067` |
| `calendar.nakshatra` | `enum` | none | 27 Nakshatras | No | `RULE-BK01-0068` |
| `calendar.tithi_number` | `integer` | lunar day | `1..30` | No | `RULE-BK01-0068` |
| `calendar.weekday` | `enum` | none | `["SUNDAY".."SATURDAY"]` | No | `RULE-BK01-0068` |
| `calendar.is_adhika_masa` | `boolean` | none | `true / false` | No | `RULE-BK01-0068` |
| `muhurtha.sun_sign_modality` | `enum` | none | `["MOVABLE", "FIXED", "DUAL"]` | No | `RULE-BK01-0068` |
| `muhurtha.lagna_modality` | `enum` | none | `["MOVABLE", "FIXED", "DUAL"]` | No | `RULE-BK01-0068` |
| `muhurtha.malefics_in_3_6_11` | `boolean` | none | `true / false` | No | `RULE-BK01-0068` |
| `muhurtha.benefics_in_kendra_trikona` | `boolean` | none | `true / false` | No | `RULE-BK01-0068` |
| `muhurtha.eighth_house_vacant_unafflicted` | `boolean` | none | `true / false` | No | `RULE-BK01-0068` |
| `household.female_in_6th_pregnancy_month` | `boolean` | none | `true / false` | No | `RULE-BK01-0068` |
| `household.member_seriously_ill` | `boolean` | none | `true / false` | No | `RULE-BK01-0068` |
| `construction.digging_sequence` | `array<enum>` | none | Permutation of `["NE", "NW", "SE", "SW"]` | No | `RULE-BK01-0069` |
| `construction.foundation_laying_sequence` | `array<enum>` | none | Permutation of `["NE", "NW", "SE", "SW"]` | No | `RULE-BK01-0070` |
| `fixtures.well.is_first_excavation` | `boolean` | none | `true / false` | No | `RULE-BK01-0071` |
| `fixtures.well.water_found_in_n_or_ne` | `boolean` | none | `true / false` | No | `RULE-BK01-0071` |
| `fixtures.well.type` | `enum` | none | `["WELL", "SUMP", "NONE"]` | No | `RULE-BK01-0071` |
| `fixtures.well.intersects_marma_line` | `boolean` | none | `true / false` | No | `RULE-BK01-0072` |
| `fixtures.well.sub_zone` | `enum` | none | `["E_OF_NE", "N_OF_NE", "W_OF_NW", "N_OF_NW", "S_OF_SW", "W_OF_SW", "S_OF_SE", "E_OF_SE", "CENTER"]` | No | `RULE-BK01-0073` |
| `engine_config.well_authority` | `enum` | none | `["BK01_GENERAL", "BRIHAT_SAMHITA", "MAYAMATA"]` | Yes | `RULE-BK01-0074`, `RULE-BK01-0075` |
| `fixtures.sump.shape` | `enum` | none | `["SQUARE", "RECTANGLE", "IRREGULAR"]` | No | `RULE-BK01-0076` |
| `fixtures.sump.length` | `number` | `engine_config.measurement_unit` | `> 0` | No | `RULE-BK01-0076` |
| `fixtures.sump.breadth` | `number` | `engine_config.measurement_unit` | `> 0` | No | `RULE-BK01-0076` |
| `fixtures.sump.depth` | `number` | `engine_config.measurement_unit` | `> 0` | No | `RULE-BK01-0076` |
| `compound_wall.peg_sequence` | `array<enum>` | none | Permutation of `["NE", "NW", "SE", "SW"]` | No | `RULE-BK01-0077` |
| `compound_wall.sides_enclosed_count` | `integer` | count | `0..4` | No | `RULE-BK01-0077` |
| `compound_wall.road_side` | `enum` | none | `["N", "E", "S", "W"]` | No | `RULE-BK01-0078` |
| `compound_wall.gate_segment_index_1_to_9` | `integer` | segment (1/9 wall) | `1..9` | No | `RULE-BK01-0078` |
| `compound_wall.gate_reference_corner` | `enum` | none | `["N", "E", "S", "W"]` | No | `RULE-BK01-0078` |
| `compound_wall.height_n` | `number` | `engine_config.measurement_unit` | `>= 0` | No | `RULE-BK01-0079` |
| `compound_wall.height_e` | `number` | `engine_config.measurement_unit` | `>= 0` | No | `RULE-BK01-0079` |
| `compound_wall.height_s` | `number` | `engine_config.measurement_unit` | `>= 0` | No | `RULE-BK01-0079` |
| `compound_wall.height_w` | `number` | `engine_config.measurement_unit` | `>= 0` | No | `RULE-BK01-0079` |
| `compound_wall.thickness_n` | `number` | `engine_config.measurement_unit` | `>= 0` | No | `RULE-BK01-0079` |
| `compound_wall.thickness_e` | `number` | `engine_config.measurement_unit` | `>= 0` | No | `RULE-BK01-0079` |
| `compound_wall.thickness_s` | `number` | `engine_config.measurement_unit` | `>= 0` | No | `RULE-BK01-0079` |
| `compound_wall.thickness_w` | `number` | `engine_config.measurement_unit` | `>= 0` | No | `RULE-BK01-0079` |
| `building.touches_compound_wall` | `boolean` | none | `true / false` | No | `RULE-BK01-0080` |
| `building.setback_length_axis` | `number` | `engine_config.measurement_unit` | `>= 0` | No | `RULE-BK01-0081` |
| `building.setback_breadth_axis` | `number` | `engine_config.measurement_unit` | `>= 0` | No | `RULE-BK01-0081` |
| `rooms.items[].touches_compound_wall` | `boolean` | none | `true / false` | No | `RULE-BK01-0082` |
| `rooms.items[].touches_main_building` | `boolean` | none | `true / false` | No | `RULE-BK01-0082` |
| `building.setback_north` | `number` | `engine_config.measurement_unit` | `>= 0` | No | `RULE-BK01-0091` |
| `building.setback_south` | `number` | `engine_config.measurement_unit` | `>= 0` | No | `RULE-BK01-0091` |
| `building.setback_east` | `number` | `engine_config.measurement_unit` | `>= 0` | No | `RULE-BK01-0091` |
| `building.setback_west` | `number` | `engine_config.measurement_unit` | `>= 0` | No | `RULE-BK01-0091` |
| `mandala.paisacha_zone_clear` | `boolean` | none | `true / false` | No | `RULE-BK01-0092` |
| `building.has_split_levels` | `boolean` | none | `true / false` | Yes | `RULE-BK01-0093` |
| `building.floor_level_uniform` | `boolean` | none | `true / false` | Yes | `RULE-BK01-0093` |
| `openings.main_door.wall_side` | `enum` | none | `["N", "E", "S", "W"]` | Yes | `RULE-BK01-0094`, `RULE-BK01-0096`–`RULE-BK01-0098` |
| `openings.main_door.segment_index_1_to_9` | `integer` | segment (1/9 wall) | `1..9` | Yes | `RULE-BK01-0094`, `RULE-BK01-0096`–`RULE-BK01-0098` |
| `openings.main_door.is_centered_on_wall` | `boolean` | none | `true / false` | No | `RULE-BK01-0095` |
| `openings.doors_all_four_sides_in_4th_zone` | `boolean` | none | `true / false` | No | `RULE-BK01-0099` |
| `openings.main_door.area` | `number` | `sq(measurement_unit)` | `> 0` | No | `RULE-BK01-0100` |
| `openings.other_doors_max_area` | `number` | `sq(measurement_unit)` | `>= 0` | No | `RULE-BK01-0100` |
| `openings.main_door.height` | `number` | `engine_config.measurement_unit` | `> 0` | No | `RULE-BK01-0101` |
| `openings.main_door.width` | `number` | `engine_config.measurement_unit` | `> 0` | No | `RULE-BK01-0101` |
| `engine_config.door_ratio_authority` | `enum` | none | `["MANASARA", "BRIHAT_SAMHITA"]` | Yes | `RULE-BK01-0101` |
| `openings.main_door.decoration_motif` | `enum` | none | `["KULADEVATA", "LAKSHMI_ELEPHANTS", "COW_AND_CALF", "OM", "SWASTIKA", "OTHER", "NONE"]` | No | `RULE-BK01-0102` |
| `openings.main_door.decoration_height_inches` | `number` | `INCHES` | `>= 0` | No | `RULE-BK01-0102` |
| `openings.doors[].has_threshold` | `boolean` | none | `true / false` | No | `RULE-BK01-0103` |
| `openings.main_door.shaka_frame_count` | `integer` | count | `>= 0` | No | `RULE-BK01-0104` |
| `openings.main_door.has_steps` | `boolean` | none | `true / false` | No | `RULE-BK01-0106` |
| `openings.main_door.leaf_count` | `integer` | count | `1 or 2` | No | `RULE-BK01-0107` |
| `openings.main_door.right_leaf_width_angula` | `number` | `ANGULA` | `> 0` | No | `RULE-BK01-0107` |
| `openings.main_door.left_leaf_width_angula` | `number` | `ANGULA` | `>= 0` | No | `RULE-BK01-0107` |
| `fixtures.bed.room_type` | `enum` | none | `["MASTER_BEDROOM", "BEDROOM", "CHILDREN_ROOM", "GUEST_ROOM"]` | No | `RULE-BK01-0108` |
| `fixtures.bed.zone_in_room` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW","CENTER"]` | No | `RULE-BK01-0108` |
| `fixtures.bed.touches_wall` | `boolean` | none | `true / false` | No | `RULE-BK01-0108` |
| `fixtures.bed.head_direction` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0108` |
| `fixtures.safe.zone_in_room` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0109` |
| `fixtures.safe.facing_open_direction` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0109` |
| `fixtures.wardrobe.zone_in_room` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0109` |
| `openings.master_bedroom_door.wall_side` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0110` |
| `fixtures.dressing_table.zone_in_room` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0111` |
| `rooms.attached_toilet.zone_in_room` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0111` |
| `bathrooms.window_wall` | `enum` | none | `["N","E","S","W","NONE"]` | No | `RULE-BK01-0112` |
| `bathrooms.floor_slope_direction` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW","FLAT"]` | No | `RULE-BK01-0112` |
| `bathrooms.geyser_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0113` |
| `bathrooms.mirror_wall` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0114` |
| `bathrooms.tap_shower_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0114` |
| `bathrooms.drain_direction` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0114` |
| `bathrooms.bathtub_side` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0114` |
| `bathrooms.bathtub_head_direction` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0114` |
| `bathrooms.washing_stone_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0114` |
| `bathrooms.floor_material` | `enum` | none | `["STONE","TILE","OTHER"]` | No | `RULE-BK01-0114` |
| `bathrooms.door_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0115` |
| `children_room.bed_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0117` |
| `children_room.bed_touches_wall` | `boolean` | none | `true / false` | No | `RULE-BK01-0117` |
| `children_room.bed_head_direction` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0117` |
| `children_room.desk_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0117` |
| `children_room.study_facing_direction` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0117` |
| `children_room.door_wall` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0117` |
| `colors.children_room_bulb_color` | `enum` | none | `["GREEN","OTHER","NONE"]` | No | `RULE-BK01-0118` |
| `rooms.items[].primary_occupant_is_child` | `boolean` | none | `true / false` | No | `RULE-BK01-0119` |
| `guest_room.bed_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0120` |
| `guest_room.bed_touches_wall` | `boolean` | none | `true / false` | No | `RULE-BK01-0120` |
| `guest_room.bed_head_direction` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0120` |
| `guest_room.table_wall` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0120` |
| `kitchen.platform_wall` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0122` |
| `kitchen.platform_touches_e_or_s_wall` | `boolean` | none | `true / false` | No | `RULE-BK01-0122` |
| `kitchen.stove_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0122` |
| `kitchen.cook_facing_direction` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0122` |
| `kitchen.sink_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0122` |
| `kitchen.drinking_water_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0122` |
| `kitchen.large_window_wall` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0122` |
| `kitchen.small_window_wall` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0122` |
| `kitchen.exhaust_fan_wall` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0122` |
| `kitchen.door_sub_zone` | `enum` | none | `["N_OF_NE","E_OF_NE","W_OF_NW","N_OF_NW","OTHER"]` | No | `RULE-BK01-0122` |
| `kitchen.loft_walls` | `array<enum>` | none | Subset of `["N","E","S","W"]` | No | `RULE-BK01-0122` |
| `kitchen.mirror_wall` | `enum` | none | `["N","E","S","W","NONE"]` | No | `RULE-BK01-0122` |
| `kitchen.cleaning_materials_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0122` |
| `kitchen.heavy_grain_stock_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0122` |
| `colors.kitchen_wall_color` | `enum` | none | `["SOFT_PINK","ORANGE","CREAM","OTHER"]` | No | `RULE-BK01-0123` |
| `kitchen.room_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW","CENTER"]` | No | `RULE-BK01-0124` |
| `dining.table_shape` | `enum` | none | `["RECTANGLE","SQUARE","OVAL","EGG","CIRCLE","IRREGULAR"]` | No | `RULE-BK01-0125` |
| `dining.table_touches_wall` | `boolean` | none | `true / false` | No | `RULE-BK01-0125` |
| `dining.head_seat_sub_zone` | `enum` | none | `["S_OF_SW","W_OF_SW","OTHER"]` | No | `RULE-BK01-0125` |
| `dining.fridge_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0125` |
| `dining.wash_basin_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW","NONE"]` | No | `RULE-BK01-0125` |
| `dining.drain_direction` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0125` |
| `dining.mirror_wall` | `enum` | none | `["N","E","S","W","NONE"]` | No | `RULE-BK01-0125` |
| `colors.dining_wall_color` | `enum` | none | `["SOFT_PINK","ORANGE","CREAM","OTHER"]` | No | `RULE-BK01-0126` |
| `dining.wall_painting_subjects` | `array<enum>` | none | Subset of `["RISING_SUN","NATURE_CALM","WILD_ANIMALS","OTHER"]` | No | `RULE-BK01-0127` |
| `living_room.inner_wall_on_konasutra` | `boolean` | none | `true / false` | No | `RULE-BK01-0128` |
| `living_room.door_sub_zone` | `enum` | none | `["E_OF_NE","N_OF_NE","OTHER"]` | No | `RULE-BK01-0129` |
| `living_room.spacious_on_right_at_entry` | `boolean` | none | `true / false` | No | `RULE-BK01-0129` |
| `living_room.heavy_furniture_zones` | `array<enum>` | none | Subset of `["N","NE","E","SE","S","SW","W","NW","CENTER"]` | No | `RULE-BK01-0129` |
| `living_room.light_furniture_zones` | `array<enum>` | none | Subset of `["N","NE","E","SE","S","SW","W","NW","CENTER"]` | No | `RULE-BK01-0129` |
| `living_room.master_seat_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0129` |
| `living_room.master_seat_facing` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0129` |
| `living_room.mirror_and_scenery_walls` | `array<enum>` | none | Subset of `["N","E","S","W"]` | No | `RULE-BK01-0129` |
| `living_room.heavy_plants_zones` | `array<enum>` | none | Subset of `["N","NE","E","SE","S","SW","W","NW","CENTER"]` | No | `RULE-BK01-0129` |
| `living_room.deity_photo_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW","NONE"]` | No | `RULE-BK01-0129` |
| `living_room.center_has_heavy_loads` | `boolean` | none | `true / false` | No | `RULE-BK01-0129` |
| `colors.living_room_wall_color` | `enum` | none | `["WHITE","SOFT_BLUE","SOFT_GREEN","OTHER"]` | No | `RULE-BK01-0130` |
| `pooja.inside_bedroom` | `boolean` | none | `true / false` | No | `RULE-BK01-0131` |
| `pooja.inside_kitchen` | `boolean` | none | `true / false` | No | `RULE-BK01-0131` |
| `pooja.sub_zone_in_kitchen` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0131` |
| `pooja.deity_facing_direction` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0131` |
| `plot.is_very_big_plot` | `boolean` | none | `true / false` | No | `RULE-BK01-0131` |
| `pooja.deity_wall` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0132` |
| `pooja.worshipper_facing` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0132` |
| `pooja.roof_shape` | `enum` | none | `["PYRAMID","FLAT","SLOPED","OTHER"]` | No | `RULE-BK01-0132` |
| `pooja.has_east_window_above_deity` | `boolean` | none | `true / false` | No | `RULE-BK01-0132` |
| `pooja.cupboard_walls` | `array<enum>` | none | Subset of `["N","E","S","W"]` | No | `RULE-BK01-0132` |
| `pooja.has_deceased_photos` | `boolean` | none | `true / false` | No | `RULE-BK01-0132` |
| `pooja.has_unmaintained_sacred_relics` | `boolean` | none | `true / false` | No | `RULE-BK01-0132` |
| `pooja.is_clean` | `boolean` | none | `true / false` | No | `RULE-BK01-0132` |
| `colors.pooja_room_wall_color` | `enum` | none | `["WHITE","SOFT_BLUE","OTHER"]` | No | `RULE-BK01-0133` |
| `store_room.loft_walls` | `array<enum>` | none | Subset of `["N","E","S","W"]` | No | `RULE-BK01-0134` |
| `store_room.oils_dairy_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0134` |
| `store_room.heavy_provisions_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0134` |
| `store_room.daily_grains_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0134` |
| `store_room.north_window_area` | `number` | `sq(measurement_unit)` | `>= 0` | No | `RULE-BK01-0134` |
| `store_room.west_window_area` | `number` | `sq(measurement_unit)` | `>= 0` | No | `RULE-BK01-0134` |
| `toilets.detached_from_main_building` | `boolean` | none | `true / false` | No | `RULE-BK01-0135` |
| `toilets.north_window_area` | `number` | `sq(measurement_unit)` | `>= 0` | No | `RULE-BK01-0136` |
| `toilets.west_window_area` | `number` | `sq(measurement_unit)` | `>= 0` | No | `RULE-BK01-0136` |
| `toilets.seat_axis` | `enum` | none | `["N_S","E_W","OTHER"]` | No | `RULE-BK01-0136` |
| `toilets.mirror_walls` | `array<enum>` | none | Subset of `["N","E","S","W"]` | No | `RULE-BK01-0136` |
| `colors.toilet_wall_shade` | `enum` | none | `["LIGHT","MEDIUM","DARK"]` | No | `RULE-BK01-0137` |
| `rooms.general.bed_in_center` | `boolean` | none | `true / false` | No | `RULE-BK01-0139` |
| `rooms.general.door_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0139` |
| `rooms.general.sleep_head_direction` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0139` |
| `rooms.general.bed_under_beam` | `boolean` | none | `true / false` | No | `RULE-BK01-0139` |
| `rooms.general.storage_walls` | `array<enum>` | none | Subset of `["N","E","S","W"]` | No | `RULE-BK01-0139` |
| `colors.bedroom_bulb_color` | `enum` | none | `["TRUE_BLUE","OTHER","NONE"]` | No | `RULE-BK01-0140` |
| `colors.bedroom_wall_color` | `enum` | none | `["BLUE","OTHER"]` | No | `RULE-BK01-0140` |
| `colors.study_room_wall_color` | `enum` | none | `["SOFT_GREEN","OTHER"]` | No | `RULE-BK01-0140` |
| `rooms.items[].se_corner_appeasement_item` | `enum` | none | `["WICK_LAMP_UPWARD","SPOTLIGHT_UPWARD","LANTERN","MIRROR_EAST_OF_SE","ELECTRICAL_GADGET","NONE"]` | No | `RULE-BK01-0141` |
| `fixtures.septic_tank.zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW","CENTER"]` | No | `RULE-BK01-0142` |
| `fixtures.septic_tank.touches_compound_wall` | `boolean` | none | `true / false` | No | `RULE-BK01-0142` |
| `fixtures.septic_tank.touches_foundation` | `boolean` | none | `true / false` | No | `RULE-BK01-0142` |
| `parking.portico_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW","NONE"]` | No | `RULE-BK01-0143` |
| `parking.car_facing_direction` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0143` |
| `parking.portico_roof_drop_feet` | `number` | `FEET` | `>= 0` | No | `RULE-BK01-0143` |
| `parking.portico_touches_main_building` | `boolean` | none | `true / false` | No | `RULE-BK01-0143` |
| `basement.zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW","NONE"]` | No | `RULE-BK01-0144` |
| `basement.is_residential_use` | `boolean` | none | `true / false` | No | `RULE-BK01-0144` |
| `basement.height` | `number` | `engine_config.measurement_unit` | `> 0` | No | `RULE-BK01-0144` |
| `building.ground_floor_height` | `number` | `engine_config.measurement_unit` | `> 0` | No | `RULE-BK01-0144` |
| `staircase.start_direction` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0145` |
| `staircase.end_direction` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0145` |
| `staircase.rotation_direction` | `enum` | none | `["CLOCKWISE","ANTICLOCKWISE"]` | No | `RULE-BK01-0145` |
| `staircase.internal_opposite_entrance` | `boolean` | none | `true / false` | No | `RULE-BK01-0145` |
| `staircase.external_crosses_main_door` | `boolean` | none | `true / false` | No | `RULE-BK01-0145` |
| `staircase.under_space_occupied` | `boolean` | none | `true / false` | No | `RULE-BK01-0145` |
| `staircase.zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW","CENTER"]` | No | `RULE-BK01-0146` |
| `staircase.is_lightweight` | `boolean` | none | `true / false` | No | `RULE-BK01-0146` |
| `engine_config.floor_level_authority` | `enum` | none | `["CLASSICAL_BK01","MODERN_SW_RAISED"]` | Yes | `RULE-BK01-0147` |
| `building.sw_rooms_raised` | `boolean` | none | `true / false` | No | `RULE-BK01-0147` |
| `verandah.expanse_right_gt_left_at_entry` | `boolean` | none | `true / false` | No | `RULE-BK01-0149` |
| `verandah.mirror_walls` | `array<enum>` | none | Subset of `["N","E","S","W"]` | No | `RULE-BK01-0149` |
| `verandah.furniture_zones` | `array<enum>` | none | Subset of `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0149` |
| `verandah.shoe_rack_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW","NONE"]` | No | `RULE-BK01-0149` |
| `verandah.large_window_walls` | `array<enum>` | none | Subset of `["N","E","S","W"]` | No | `RULE-BK01-0149` |
| `compound_wall.gate_sub_zone` | `enum` | none | `["N_OF_NE","E_OF_NE","S_OF_SE","W_OF_NW","S_OF_SW","W_OF_SW","N_OF_NW","E_OF_SE","OTHER"]` | No | `RULE-BK01-0150` |
| `landscaping.heavy_trees_zones` | `array<enum>` | none | Subset of `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0151` |
| `landscaping.herbal_plants_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW","NONE"]` | No | `RULE-BK01-0151` |
| `landscaping.has_thorny_plants_indoors` | `boolean` | none | `true / false` | No | `RULE-BK01-0151` |
| `landscaping.tree_in_front_of_main_door` | `boolean` | none | `true / false` | No | `RULE-BK01-0151` |
| `landscaping.tree_roots_reach_foundation` | `boolean` | none | `true / false` | No | `RULE-BK01-0151` |
| `rooms.items[].door_sub_zone` | `enum` | none | `["E_OF_NE","N_OF_NE","S_OF_SE","W_OF_NW","S_OF_SW","W_OF_SW","N_OF_NW","E_OF_SE","OTHER"]` | No | `RULE-BK01-0153` |
| `openings.window_count` | `integer` | count | `>= 0` | No | `RULE-BK01-0154` |
| `openings.area_north` | `number` | `sq(measurement_unit)` | `>= 0` | No | `RULE-BK01-0154` |
| `openings.area_east` | `number` | `sq(measurement_unit)` | `>= 0` | No | `RULE-BK01-0154` |
| `openings.area_south` | `number` | `sq(measurement_unit)` | `>= 0` | No | `RULE-BK01-0154` |
| `openings.area_west` | `number` | `sq(measurement_unit)` | `>= 0` | No | `RULE-BK01-0154` |
| `rooms.general.ne_corner_has_loads` | `boolean` | none | `true / false` | No | `RULE-BK01-0155` |
| `rooms.general.guest_seating_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0155` |
| `rooms.general.master_seating_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0155` |
| `rooms.general.master_seating_facing` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0155` |
| `rooms.general.adult_sleep_head` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0155` |
| `rooms.general.child_sleep_head` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0155` |
| `balcony.zones` | `array<enum>` | none | Subset of `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0156` |
| `balcony.sw_has_grills_and_curtains` | `boolean` | none | `true / false` | No | `RULE-BK01-0156` |
| `building.terrace_zones` | `array<enum>` | none | Subset of `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0157` |
| `building.partial_upper_floor_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW","NONE"]` | No | `RULE-BK01-0157` |
| `building.floor_heights_bottom_to_top` | `array<number>` | `engine_config.measurement_unit` | Each element `> 0` | No | `RULE-BK01-0158`, `RULE-BK01-0160` |
| `fixtures.well.is_shared_between_plots` | `boolean` | none | `true / false` | No | `RULE-BK01-0159` |
| `fixtures.well.in_ne_of_both_plots` | `boolean` | none | `true / false` | No | `RULE-BK01-0159` |
| `engine_config.storey_height_formula` | `enum` | none | `["VEENA_SERIES","BRIHAT_MATSYA_1_12"]` | Yes | `RULE-BK01-0160` |
| `apartment.master_bedroom_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0161` |
| `apartment.kitchen_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0161` |
| `apartment.entry_sub_zone` | `enum` | none | `["E_OF_NE","N_OF_NE","OTHER"]` | No | `RULE-BK01-0161` |
| `apartment.openings_n_e_gt_s_w` | `boolean` | none | `true / false` | No | `RULE-BK01-0161` |
| `apartment.furniture_clears_n_e_and_brahmasthana` | `boolean` | none | `true / false` | No | `RULE-BK01-0162` |
| `apartment.n_e_wall_art_themes` | `array<enum>` | none | Subset of `["DEPTH_SCENERY","DISTANT_SEAS","DEEP_GARDENS","INFANTS","OTHER"]` | No | `RULE-BK01-0162` |
| `apartment.has_negative_wall_art` | `boolean` | none | `true / false` | No | `RULE-BK01-0162` |
| `landscaping.garden_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW","NONE"]` | No | `RULE-BK01-0163` |
| `landscaping.sapling_spacing_feet` | `number` | `FEET` | `> 0` | No | `RULE-BK01-0163` |
| `landscaping.rock_garden_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW","NONE"]` | No | `RULE-BK01-0164` |
| `landscaping.trees_protected_with_walls` | `boolean` | none | `true / false` | No | `RULE-BK01-0164` |
| `landscaping.plant_branch_stage` | `enum` | none | `["NO_BRANCHES","GROWN_BRANCHES","LARGE_BRANCHES"]` | No | `RULE-BK01-0165` |
| `landscaping.grafting_season` | `enum` | none | `["FEB_MAR","DEC_JAN","AUG_SEP","OTHER"]` | No | `RULE-BK01-0165` |
| `landscaping.trees_in_ne_count` | `integer` | count | `>= 0` | No | `RULE-BK01-0166` |
| `landscaping.tree_causes_vedha_to_main_door` | `boolean` | none | `true / false` | No | `RULE-BK01-0166` |
| `landscaping.tree_fall_direction` | `enum` | none | `["N","E","S","W","NONE"]` | No | `RULE-BK01-0166` |
| `building.length` | `number` | `engine_config.measurement_unit` | `> 0` | Yes | `RULE-BK01-0167` |
| `building.breadth` | `number` | `engine_config.measurement_unit` | `> 0` | Yes | `RULE-BK01-0167`, `RULE-BK01-0168` |
| `building.height` | `number` | `engine_config.measurement_unit` | `> 0` | No | `RULE-BK01-0168` |
| `property.construction_status` | `enum` | none | `["PLANNED","UNDER_CONSTRUCTION","EXISTING_FINISHED"]` | Yes | `RULE-BK01-0169` |
| `property.scale_class` | `enum` | none | `["STANDARD_HOME","MANSION","LARGE_BUNGALOW","PUBLIC_BUILDING"]` | Yes | `RULE-BK01-0169` |
| `fixtures.mirrors[].shape` | `enum` | none | `["SQUARE","RECTANGLE","CIRCLE","OVAL","IRREGULAR"]` | No | `RULE-BK01-0170` |
| `fixtures.mirrors[].wall_side` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0170` |
| `occupancy.is_partially_rented` | `boolean` | none | `true / false` | No | `RULE-BK01-0171` |
| `occupancy.owner_retained_zone` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW","NONE"]` | No | `RULE-BK01-0171` |
| `surroundings.terrain_type` | `enum` | none | `["PLAIN","HILL_STATION","COASTAL","OTHER"]` | No | `RULE-BK01-0172` |
| `surroundings.hill_mound_heavy_trees_side` | `array<enum>` | none | Subset of `["N","NE","E","SE","S","SW","W","NW"]` | No | `RULE-BK01-0172` |
| `surroundings.stream_or_river_side` | `enum` | none | `["N","NE","E","SE","S","SW","W","NW","NONE"]` | No | `RULE-BK01-0172` |
| `plot.compound_floor_above_road_feet` | `number` | `FEET` | any finite elevation | No | `RULE-BK01-0173` |
| `building.plinth_above_compound_feet` | `number` | `FEET` | any finite elevation | No | `RULE-BK01-0173` |
| `engine_config.main_door_authority` | `enum` | none | `["CLASSICAL_9_PART","MODERN_8_SUBZONE"]` | Yes | `RULE-BK01-0174` |
| `openings.main_door.sub_zone` | `enum` | none | `["N_OF_NE","E_OF_NE","S_OF_SE","W_OF_NW","E_OF_SE","W_OF_SW","S_OF_SW","N_OF_NW","OTHER"]` | No | `RULE-BK01-0174` |
| `openings.main_door.has_side_viewing_window` | `boolean` | none | `true / false` | No | `RULE-BK01-0175` |
| `parking.portico_has_ne_pillar` | `boolean` | none | `true / false` | No | `RULE-BK01-0176` |
| `parking.portico_touches_compound_wall` | `boolean` | none | `true / false` | No | `RULE-BK01-0176` |
| `parking.portico_is_cantilever` | `boolean` | none | `true / false` | No | `RULE-BK01-0176` |
| `openings.main_door.swing_direction_from_inside` | `enum` | none | `["LEFT_CLOCKWISE","RIGHT_ANTICLOCKWISE"]` | No | `RULE-BK01-0177` |
| `openings.doors[].swing_direction_from_inside` | `enum` | none | `["LEFT_CLOCKWISE","RIGHT_ANTICLOCKWISE"]` | No | `RULE-BK01-0177` |
| `rooms.general.master_seating_sub_zone` | `enum` | none | `["S_OF_SW","W_OF_SW","OTHER"]` | No | `RULE-BK01-0178` |
| `rooms.general.family_seating_facing` | `enum` | none | `["N","E","S","W"]` | No | `RULE-BK01-0178` |
| `drawing_room.n_e_art_subjects` | `array<enum>` | none | Subset of `["NATURAL_SCENERY","SMILING_CHILDREN","OTHER"]` | No | `RULE-BK01-0179` |
| `drawing_room.has_prohibited_art` | `boolean` | none | `true / false` | No | `RULE-BK01-0179` |
| `drawing_room.deceased_photos_wall` | `enum` | none | `["N","E","S","W","NONE"]` | No | `RULE-BK01-0179` |
| `plot.tilt_angle_deg` | `number` | `degrees` | `[-45, 45]` | No | `RULE-BK01-0180` |
| `building.east_wall_segment` | `{p1: {x: number, y: number}, p2: {x: number, y: number}}` | `engine_config.measurement_unit` | distinct endpoints | No | `RULE-BK01-0180` |
| `building.wall_material` | `enum` | none | `["BRICK","WOOD","STONE","CONCRETE","OTHER"]` | No | `RULE-BK01-0181` |
| `building.wall_thickness` | `number` | `engine_config.measurement_unit` | `> 0` | No | `RULE-BK01-0181` |
| `pathway.type` | `enum` | none | `["SOSNISA","SAAYAASRAYA","SAAVASTAMBA","SUSTHITA","NONE"]` | No | `RULE-BK01-0182` |
| `pathway.breadth` | `number` | `engine_config.measurement_unit` | `> 0` | No | `RULE-BK01-0182` |
| `living_room.breadth` | `number` | `engine_config.measurement_unit` | `> 0` | No | `RULE-BK01-0182` |
| `building.verandah_typology` | `enum` | none | `["SARVATOBHADRA","NANDYAVARTA","VARDHAMANA","SWASTIKA","RUCHAKA","OTHER"]` | No | `RULE-BK01-0183`, `RULE-BK01-0184` |
| `openings.door_sides` | `array<enum>` | none | Subset of `["N","E","S","W"]` | No | `RULE-BK01-0183`, `RULE-BK01-0184` |
| `openings.main_door.mandala_square` | `enum` | none | `["RAKSHASA","PUSHPADANTA","BHALLATA","MAHENDRA","OTHER"]` | No | `RULE-BK01-0186` |
| `furniture.cot.width` | `number` | `engine_config.measurement_unit` | `> 0` | No | `RULE-BK01-0187` |
| `furniture.cot.length` | `number` | `engine_config.measurement_unit` | `> 0` | No | `RULE-BK01-0187` |
| `furniture.cot.leg_height_inches` | `number` | `INCHES` | `> 0` | No | `RULE-BK01-0187` |
| `furniture.cot.legs_straight` | `boolean` | none | `true / false` | No | `RULE-BK01-0187` |
| `furniture.cot.foot_shape` | `enum` | none | `["TIGER_FOOT","DEER_FOOT","PLAIN","OTHER"]` | No | `RULE-BK01-0187` |
| `brahmasthana.has_beams_or_pillars` | `boolean` | none | `true / false` | No | `RULE-BK01-0189` |
| `brahmasthana.usage` | `enum` | none | `["OPEN","COURTYARD","LOUNGE","OTHER"]` | No | `RULE-BK01-0189` |
| `openings.main_door.reference_corner` | `enum` | none | `["N","E","S","W","NE","NW","SE","SW"]` | No | `RULE-BK01-0190` |
| `openings.exit_door.wall_side` | `enum` | none | `["N","E","S","W","NONE"]` | No | `RULE-BK01-0190` |
| `openings.exit_door.reference_corner` | `enum` | none | `["N","E","S","W","NE","NW","SE","SW"]` | No | `RULE-BK01-0190` |
| `openings.exit_door.segment_index_1_to_9` | `integer` | grid part | `1..9` | No | `RULE-BK01-0190` |
| `mandala.paisacha_free_all_round` | `boolean` | none | `true / false` | No | `RULE-BK01-0191` |
| `openings.exit_door.directly_opposite_main_door` | `boolean` | none | `true / false` | No | `RULE-BK01-0192` |
| `brahmasthana.has_skylight` | `boolean` | none | `true / false` | No | `RULE-BK01-0193` |
| `parking.in_cellar_ne` | `boolean` | none | `true / false` | No | `RULE-BK01-0194` |
| `staircase.shape` | `enum` | none | `["STRAIGHT","L_SHAPED","U_SHAPED","CIRCULAR","OTHER"]` | No | `RULE-BK01-0194` |
| `fixtures.sump.sub_zone` | `enum` | none | `["N_OF_NE","E_OF_NE","OTHER"]` | No | `RULE-BK01-0195`, `RULE-BK01-0198` |
| `rooms.items[].has_window` | `boolean` | none | `true / false` | No | `RULE-BK01-0196` |
| `rooms.items[].has_ventilator` | `boolean` | none | `true / false` | No | `RULE-BK01-0196` |
| `staircase.is_external` | `boolean` | none | `true / false` | No | `RULE-BK01-0197` |
| `staircase.touches_main_building` | `boolean` | none | `true / false` | No | `RULE-BK01-0197` |
| `staircase.width_feet` | `number` | `FEET` | `> 0` | No | `RULE-BK01-0197` |
| `fixtures.sump.is_inside_building` | `boolean` | none | `true / false` | No | `RULE-BK01-0198` |
| `engine_config.ayadi_variant` | `enum` | none | `["MANASARA", "BRIHAT_SAMHITA"]` | Yes | `RULE-BK01-0057` |

*(All 374 unique `inputs_required` fields across `RULE-BK01-0001` through `RULE-BK01-0201` are declared in Section 3.)*

### 3.2 Stage 2 — BK-02 Additional Canonical Input Fields

*(Stage 1 fields above are reused verbatim wherever concepts match; only genuinely new `BK-02` fields are added below.)*

| Field Path | Type | Unit | Allowed Values / Range | Required | Used By Rules |
| --- | --- | --- | --- | --- | --- |
| `engine_config.zone_model` | `enum` | none | `["CLASSICAL_8DIR", "MODERN_16ZONE_32ENTRANCE"]` | Yes | `RULE-BK02-0002`, `RULE-BK02-0006` |
| `orientation.compass_top_edge_deg` | `number` | `degrees` | `[0, 360)` | Yes | `RULE-BK02-0001`, `RULE-BK02-0006` |
| `orientation.magnetic_declination_deg` | `number` | `degrees` | `[-180, 180]` | Yes | `RULE-BK02-0001`, `RULE-BK02-0006` |
| `zone.code_16` | `enum` | none | `["N","NNE","NE","ENE","E","ESE","SE","SSE","S","SSW","SW","WSW","W","WNW","NW","NNW"]` | Yes | `RULE-BK02-0003`, `RULE-BK02-0004` |
| `zone.area_share_pct` | `number` | `percent` | `[0, 100]` | Yes | `RULE-BK02-0003` |
| `zone.all_16_area_shares_pct` | `array<number>` | `percent` | Length `16`, sum `100 ± 0.1` | Yes | `RULE-BK02-0002`, `RULE-BK02-0003` |
| `zone.element_5` | `enum` | none | `["WATER","AIR","FIRE","EARTH","SPACE"]` | Derived | `RULE-BK02-0004` |
| `rooms.items[].zone_16` | `enum` | none | `["N","NNE","NE","ENE","E","ESE","SE","SSE","S","SSW","SW","WSW","W","WNW","NW","NNW"]` | No | `RULE-BK02-0005` |
| `engine_config.allow_zero_demolition_remedies` | `boolean` | none | `true / false` | Yes | `RULE-BK02-0007`, `RULE-BK02-0010`–`RULE-BK02-0012` |
| `zone.balance_status` | `enum` | none | `["CUT","BALANCED","EXTENSION"]` | Derived | `RULE-BK02-0007`, `RULE-BK02-0010` |
| `building.prakriti` | `enum` | none | `["FIRE_AIR","AIR_FIRE","FIRE_WATER","WATER_FIRE","AIR_WATER","WATER_AIR"]` | Derived | `RULE-BK02-0008` |
| `devta.name` | `enum` | none | 45 MV Devtas (`ROGA`..`BRAHMA`, Table 2.8) | No | `RULE-BK02-0009`, `RULE-BK02-0010` |
| `devta.element_clashes_with_zone` | `boolean` | none | `true / false` | No | `RULE-BK02-0010` |
| `remedy.strip_color` | `string` | none | Palette name per Table 2.11 (`OQ-052`) | No | `RULE-BK02-0011`, `RULE-BK02-0012` |
| `remedy.metal_type` | `enum` | none | `["STAINLESS_STEEL_ALUMINUM","BRASS","COPPER","IRON_LEAD","NONE"]` | No | `RULE-BK02-0011`, `RULE-BK02-0012` |
| `remedy.object_name` | `string` | none | Placement object per Table 2.11 | No | `RULE-BK02-0011`, `RULE-BK02-0012` |
| `astro.sign` | `enum` | none | `["ARIES","TAURUS","GEMINI","CANCER","LEO","VIRGO","LIBRA","SCORPIO","SAGITTARIUS","CAPRICORN","AQUARIUS","PISCES"]` | No | `RULE-BK02-0013` |
| `astro.house_system` | `enum` | none | `["PLACIDUS_SIDEREAL_LAHIRI"]` | No | `RULE-BK02-0015` |
| `astro.aspect_angle_deg` | `number` | `degrees` | `[0, 360)` | No | `RULE-BK02-0014` |
| `astro.caster_planet` | `enum` | none | `["SUN","MOON","MARS","MERCURY","JUPITER","VENUS","SATURN","RAHU","KETU"]` | No | `RULE-BK02-0014`, `RULE-BK02-0015`, `RULE-BK02-0016` |
| `astro.caster_longitude_deg` | `number` | `degrees` | `[0, 360)` | No | `RULE-BK02-0016` |
| `astro.target_longitude_deg` | `number` | `degrees` | `[0, 360)` | No | `RULE-BK02-0016` |
| `astro.angular_distance_from_sun_deg` | `number` | `degrees` | `[0, 180]` | No | `RULE-BK02-0019` |
| `astro.distance_to_sign_boundary_deg` | `number` | `degrees` | `[0, 15]` | No | `RULE-BK02-0022` |
| `astro.house_number` | `integer` | house index | `1..12` | No | `RULE-BK02-0025` |
| `remedy.mount_height_m` | `number` | `METERS` | `> 0` | No | `RULE-BK02-0027` |
| `remedy.mounting_method` | `enum` | none | `["REMOVABLE_STRIP","MUSEUM_PUTTY","SHELF","NAIL_OR_SCREW"]` | No | `RULE-BK02-0027` |

### 3.3 Stage 3 — BK-03 Additional Canonical Input Fields

*(Stage 1 and Stage 2 fields above are reused verbatim wherever concepts match; only genuinely new `BK-03` fields are added below.)*

| Field Path | Type | Unit | Allowed Values / Range | Required | Used By Rules |
| --- | --- | --- | --- | --- | --- |
| `element.secondary_element` | `enum` | none | `["WATER","AIR","FIRE","EARTH","SPACE"]` | No | `RULE-BK03-0001`, `RULE-BK03-0006`, `RULE-BK03-0007` |
| `element.shape` | `enum` | none | `["TRIANGLE","SQUARE","WAVES","CIRCULAR","RECTANGULAR"]` | Derived | `RULE-BK03-0002`–`RULE-BK03-0005` |
| `color.primary_family` | `enum` | none | `["RED","YELLOW","BLUE","WHITE","GREEN","CREAM","BLACK","OTHER"]` | No | `RULE-BK03-0001`–`RULE-BK03-0005`, `RULE-BK03-0015`–`RULE-BK03-0022` |
| `entrance.pada_32` | `enum` | none | `["N1".."N8","E1".."E8","S1".."S8","W1".."W8"]` | No | `RULE-BK03-0010`–`RULE-BK03-0014` |

### 3.4 Stage 4 — BK-04 Input Extensions

| Field Path | Type | Unit | Allowed Values / Range | Required | Used By Rules |
| --- | --- | --- | --- | --- | --- |
| `engine_config.gridding_method` | `enum` | none | `["EQUAL_ANGLE_SHAKTI_CHAKRA","UNEQUAL_81_PADVINYAAS","CLASSICAL_9X9_LINEAR"]` | Yes | `RULE-BK04-0001`, `RULE-BK04-0002`, `RULE-BK04-0004`–`RULE-BK04-0006` |
| `engine_config.north_anchor_mode` | `enum` | none | `["N4_N5_BOUNDARY_AT_0","N5_SOMA_BISECTED_AT_0"]` | Yes | `RULE-BK04-0003` |

### 3.5 Stage 5 — BK-05 Input Extensions

| Field Path | Type | Unit | Allowed Values / Range | Required | Used By Rules |
| --- | --- | --- | --- | --- | --- |

### 3.6 Stage 12A — BK-06 Additional Canonical Input Fields

| Field Path | Type | Unit | Allowed Values / Range | Required | Used By Rules |
| --- | --- | --- | --- | --- | --- |
| `plot.shailya_profile` | `object` | none | `{excavation_depth_ft, detected_items, cleared, shailyodwar_completed}` | No | `RULE-BK06-0029`, `RULE-BK06-0054` |
| `plot.vedh_profile` | `object` | none | `{flaws_16, brahm_vedh_flags, common_wall_shared, adjacent_height_ratio, dist_dand, barrier_between}` | No | `RULE-BK06-0018`–`0021`, `0035`, `0055` |
| `plot.timber_profile` | `object` | none | `{wood_species_count, wood_sources, reused_old_house_wood}` | No | `RULE-BK06-0015`, `RULE-BK06-0024` |
| `engine_config.vkp_aay_formula_mode` | `enum` | none | `["PIND_TIMES_9_MOD_8", "PIND_MOD_8"]` | No | `RULE-BK06-0050` (`ADR-009`) |
| `engine_config.vkp_bed_proportion_mode` | `enum` | none | `["STANDARD_HALF_QUARTER", "HEIGHT_ONE_THIRD", "ROYAL_MINUS_EIGHTH"]` | No | `RULE-BK06-0053` (`ADR-011`) |
| `engine_config.hasta_standard` (extended) | `enum` | none | adds `"VKP_24IN"` (`60.96 cm`) | No | `RULE-BK06-0049` (`ADR-010`) |
| `derived.ayadi.navapadartha_9` | `object` | none | `{pind, aay, vaar, ansh, dravya, rinh, nakshatra, tithi, yog, aayu}` | Derived | `RULE-BK06-0050` |
| `derived.geometry.marma_size` | `number` | `plot.unit` | `max(pad_len, pad_wid) / 8` | Derived | `RULE-BK06-0028` |

---

## 4. Functional Requirements (FR)

### 4.1 FR-INP — Input Capture & Validation

#### `FR-BK01-122` — Property Input Schema, Unit & Range Validation
- **Priority:** `P0`
- **Exact Inputs:** `engine_config.measurement_unit`, `plot.polygon_vertices`, `plot.length`, `plot.width`, `building.length`, `building.breadth`, `building.height`, `rooms.items[].type`, `rooms.items[].zone`
- **Exact Deterministic Logic / Math:** Validate every supplied field in `PropertyInput` against the exact types, units, numeric ranges, and enums declared in Section 3. Reject missing required fields, non-finite numbers, negative dimensions, self-intersecting plot polygons, or unrecognized enum values with structured field-path errors (`code`, `field_path`, `message`) before Layer B executes.
- **Acceptance Tests:**
  - *Normal:* Given a `PropertyInput` payload whose fields satisfy Section 3 types, units, and enums, when validated, then return `VALID` with zero schema errors and pass payload to Layer B.
  - *Boundary/Edge:* Given `building.breadth = 0` or `rooms.items[0].zone = "INVALID_DIR"`, when validated, then halt audit before rule evaluation and return deterministic field-path validation error(s).
- **Linked Rules:** `NONE` (Layer A input gate supporting all `RULE-BK01-0001`–`RULE-BK01-0201`)

#### `FR-BK01-123` — EngineConfig Authority & Tradition-Profile Selector Validation
- **Priority:** `P0`
- **Exact Inputs:** `engine_config.tradition_profile`, `engine_config.ayadi_variant`, `engine_config.well_authority`, `engine_config.door_ratio_authority`, `engine_config.floor_level_authority`, `engine_config.storey_height_formula`, `engine_config.main_door_authority`
- **Exact Deterministic Logic / Math:** Verify `engine_config.tradition_profile` equals `"BK-01:Classical_8Dir_NiranjanBabu"` and every conflict-resolution selector belongs to its declared enum in Section 3. Reject implicit guessing when a selector required by an enabled conflict rule is absent.
- **Acceptance Tests:**
  - *Normal:* Given all required `engine_config.*` enums set to valid values, when validated, then accept configuration and lock authority branches for the run.
  - *Boundary/Edge:* Given `engine_config.ayadi_variant` omitted or set to an unknown string, when validated, then return `INVALID_CONFIG` identifying `engine_config.ayadi_variant`.
- **Linked Rules:** `[RULE-BK01-0057]`, `[RULE-BK01-0073]`, `[RULE-BK01-0074]`, `[RULE-BK01-0101]`, `[RULE-BK01-0147]`, `[RULE-BK01-0160]`, `[RULE-BK01-0174]`

### 4.2 FR-GEO — Computational Geometry & Orientation

#### `FR-BK01-007` — Chara Vastu Seasonal Gaze Lookup
- **Priority:** `P2`
- **Exact Inputs:** `calendar.lunar_month`
- **Exact Deterministic Logic / Math:** Map `BHADRAPADA`/`ASHWAYUJA`/`KARTHIKA` -> `S`; `MARGASIRA`/`PUSHYA`/`MAGHA` -> `W`; `PHALGUNA`/`CHAITRA`/`VAISHAKA` -> `N`; `JYESHTA`/`ASHADA`/`SHRAVANA` -> `E`.
- **Acceptance Tests:**
  - *Normal:* Given `calendar.lunar_month = "KARTHIKA"`, when evaluated, then `gaze_direction = "S"`.
  - *Boundary/Edge:* Given `calendar.lunar_month = "PHALGUNA"`, when evaluated, then `gaze_direction = "N"`.
- **Linked Rules:** `[RULE-BK01-0007]`

#### `FR-BK01-008` — Sthira Vastu Limb-to-Direction Mapping
- **Priority:** `P0`
- **Exact Inputs:** `mandala.vastu_mode`
- **Exact Deterministic Logic / Math:** When `mandala.vastu_mode == "STHIRA"`, return constant mapping `{head: "NE", right_arm: "SE", left_arm: "NW", feet: "SW"}`.
- **Acceptance Tests:**
  - *Normal:* Given `mandala.vastu_mode = "STHIRA"`, when queried, then `head = "NE"`, `right_arm = "SE"`, `left_arm = "NW"`, `feet = "SW"`.
  - *Boundary/Edge:* Given `mandala.vastu_mode = "CHARA"`, when queried, then `STHIRA` static limb map is not applied (`NOT_APPLICABLE`).
- **Linked Rules:** `[RULE-BK01-0008]`

#### `FR-BK01-009` — Brahmanabhi / Brahmabindu Centroid Computation
- **Priority:** `P0`
- **Exact Inputs:** `plot.polygon_vertices`
- **Exact Deterministic Logic / Math:** Validate polygon has `>= 3` vertices and non-zero signed area `A = 0.5 * SUM(x_i*y_{i+1} - x_{i+1}*y_i)`. Compute centroid `(C_x, C_y)` via shoelace formula within `±0.1%` area accuracy.
- **Acceptance Tests:**
  - *Normal:* Given square `[(0,0), (40,0), (40,40), (0,40)]`, when computed, then centroid is `(20.0, 20.0)`.
  - *Boundary/Edge:* Given collinear degenerate vertices `[(0,0), (10,0), (20,0)]` (`A == 0`), when computed, then emit validation error `INVALID_POLYGON_AREA`.
- **Linked Rules:** `[RULE-BK01-0014]`

#### `FR-BK01-012` — Plot Cardinal Alignment & Facing Check
- **Priority:** `P0`
- **Exact Inputs:** `plot.oriented_to_cardinal_directions`, `plot.facing_direction`
- **Exact Deterministic Logic / Math:** If `oriented_to_cardinal_directions == false`, emit `DEFECT` (`HIGH`, `RULE-BK01-0015`). For `plot.facing_direction`: `E` or `N` -> `IDEAL`; `S` or `W` -> `CONDITIONAL` (`LOW`, extra Vastu strength required, not rejected).
- **Acceptance Tests:**
  - *Normal:* Given `oriented_to_cardinal_directions = true` and `facing_direction = "E"`, when evaluated, then orientation passes and facing is `IDEAL`.
  - *Boundary/Edge:* Given `oriented_to_cardinal_directions = false` and `facing_direction = "S"`, when evaluated, then emit `DEFECT` (`RULE-BK01-0015`) and `CONDITIONAL` (`RULE-BK01-0020`).
- **Linked Rules:** `[RULE-BK01-0015]`, `[RULE-BK01-0020]`

#### `FR-BK01-023` — Building & Compound Wall Cardinal Alignment Check
- **Priority:** `P0`
- **Exact Inputs:** `building.cardinal_alignment_deg`, `compound_wall.cardinal_alignment_deg`
- **Exact Deterministic Logic / Math:** Compute absolute angular deviation from cardinal axes for building and compound wall. Exact equality (`0.00°`) emits `IDEAL`; non-zero emits `DEFECT` (`CRITICAL`) pending tolerance specification (`OQ-007`).
- **Acceptance Tests:**
  - *Normal:* Given `building.cardinal_alignment_deg = 0.0` and `compound_wall.cardinal_alignment_deg = 0.0`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `building.cardinal_alignment_deg = 12.5`, when evaluated, then emit `DEFECT` (`CRITICAL`).
- **Linked Rules:** `[RULE-BK01-0043]`

#### `FR-BK01-024` — Sankhu (Gnomon) Cardinal Axis Solver & Seasonal Window Check
- **Priority:** `P1`
- **Exact Inputs:** `orientation.sankhu_height`, `orientation.forenoon_shadow_point`, `orientation.afternoon_shadow_point`, `orientation.measurement_solar_sign`
- **Exact Deterministic Logic / Math:** Verify both shadow points lie at radius `R = 2 * sankhu_height` (within `±0.1%`). Compute East-West unit vector from `P_w` to `P_e`. Intersect circles of radius `d = ||P_e - P_w||` centered at `P_w` and `P_e` to compute North-South axis (accurate to `±0.01°`). Flag `ACCEPTABLE` if `measurement_solar_sign` in `["KANYA", "VRISHABHA"]`, else `CONDITIONAL` (`RULE-BK01-0046`).
- **Acceptance Tests:**
  - *Normal:* Given `sankhu_height = 18`, `P_w = (-36, 0)`, `P_e = (36, 0)`, `measurement_solar_sign = "KANYA"`, when computed, then East-West vector is `(1, 0)` and North-South intersections are `(0, ±62.35)` with `ACCEPTABLE` season flag.
  - *Boundary/Edge:* Given `P_w = (0, 0)` and `P_e = (0, 0)` (`d == 0`), when computed, then emit error `DEGENERATE_SHADOW_POINTS`.
- **Linked Rules:** `[RULE-BK01-0045]`, `[RULE-BK01-0046]`

#### `FR-BK01-035` — Yoni Orientation Alignment & Dhwaja Ranking
- **Priority:** `P0`
- **Exact Inputs:** `building.breadth_ayadi`, `building.facing_direction`
- **Exact Deterministic Logic / Math:** Compute `yoni = (breadth_ayadi * 3) % 8` and lookup facing direction `{1:'E', 2:'SE', 3:'S', 4:'SW', 5:'W', 6:'NW', 7:'N', 0:'NE'}`. Emit `IDEAL` (`BEST_YONI`) when `yoni == 1` and `facing_direction == "E"`. Emit `DEFECT` (`HIGH`) when `yoni_direction != building.facing_direction`.
- **Acceptance Tests:**
  - *Normal:* Given `breadth_ayadi = 3` (`yoni = 1`, Dhwaja -> `E`) and `facing_direction = "E"`, when evaluated, then emit `IDEAL` (`BEST_YONI`).
  - *Boundary/Edge:* Given `breadth_ayadi = 5` (`yoni = 7`, Gaja -> `N`) and `facing_direction = "E"`, when evaluated, then emit `DEFECT` (`HIGH`).
- **Linked Rules:** `[RULE-BK01-0058]`

#### `FR-BK01-040` — Brahmasthana 9-Square Grid & Marma Line Intersection Check
- **Priority:** `P0`
- **Exact Inputs:** `mandala.grid_size`, `plot.polygon_vertices`, `brahmasthana.has_dirty_items_or_leftovers`, `fixtures.heavy_or_structural_points`
- **Exact Deterministic Logic / Math:** On `9x9` (`81-pada`) grid, compute central `9` cells (`3 <= r <= 5`, `3 <= c <= 5`; area ratio `9/81 = 1/9`). Emit `DEFECT` (`CRITICAL`, `RULE-BK01-0064`) if `has_dirty_items_or_leftovers == true`. Derive `Nadi` (N-S centerline), `Vamsa` (E-W centerline), `Konasutra` (diagonals), and square midpoints; emit `DEFECT` (`CRITICAL`, `RULE-BK01-0066`) if any entry in `fixtures.heavy_or_structural_points` intersects those lines/points (tolerance `±0.01%` or exact geometry).
- **Acceptance Tests:**
  - *Normal:* Given a clean `9x9` plot with zero heavy/structural points on centerlines or diagonals, when evaluated, then emit zero Brahmasthana or Marma defects.
  - *Boundary/Edge:* Given a `PILLAR` placed at plot centroid `(C_x, C_y)`, when evaluated, then emit `DEFECT` (`CRITICAL`, `RULE-BK01-0066`).
- **Linked Rules:** `[RULE-BK01-0064]`, `[RULE-BK01-0066]`

#### `FR-BK01-029` — East-Facing Building Auspiciousness Check
- **Priority:** `P1`
- **Exact Inputs:** `building.facing_direction`
- **Exact Deterministic Logic / Math:** If `building.facing_direction == "E"`, emit `IDEAL` (`HIGH`); otherwise emit `CONDITIONAL`.
- **Acceptance Tests:**
  - *Normal:* Given `building.facing_direction = "E"`, when evaluated, then emit `IDEAL` (`HIGH`).
  - *Boundary/Edge:* Given `building.facing_direction = "W"`, when evaluated, then emit `CONDITIONAL`.
- **Linked Rules:** `[RULE-BK01-0047]`

### 4.3 FR-AYD — Proportions, Units & Ayadi Mathematics

#### `FR-BK01-003` — Angula and Hasta Unit Conversion
- **Priority:** `P0`
- **Exact Inputs:** `engine_config.measurement_unit`, `dimensions.length_angula`, `dimensions.length_hasta`
- **Exact Deterministic Logic / Math:** Convert `HASTA` to `ANGULA` using exact multiplier `24` (`length_angula = length_hasta * 24`). If an approximate inch conversion is requested under `[BK-01 | p.017]`, compute `inches_approx = length_angula * 0.75` and attach flag `APPROXIMATE_CONVERSION` (`OQ-002`).
- **Acceptance Tests:**
  - *Normal:* Given `dimensions.length_hasta = 5` and `engine_config.measurement_unit = "HASTA"`, when converted to `ANGULA`, then result equals `120` angulas.
  - *Boundary/Edge:* Given `dimensions.length_hasta = 0`, when converted, then result equals `0` angulas and `0.0` approximate inches.
- **Linked Rules:** `[RULE-BK01-0003]`

#### `FR-BK01-013` — Rectangular Plot Aspect Ratio Validation
- **Priority:** `P0`
- **Exact Inputs:** `plot.length`, `plot.width`
- **Exact Deterministic Logic / Math:** Validate `plot.length > 0` and `plot.width > 0`. Compute `ratio = MAX(length, width) / MIN(length, width)`. If `ratio <= 1.25`, return `IDEAL`; else if `ratio <= 2.0`, return `ACCEPTABLE`; else return `DEFECT` (`MEDIUM`).
- **Acceptance Tests:**
  - *Normal:* Given `length = 50`, `width = 40`, when computed, then `ratio = 1.25` and status is `IDEAL`.
  - *Boundary/Edge:* Given `length = 81`, `width = 40`, when computed, then `ratio = 2.025 > 2.0` and status is `DEFECT`.
- **Linked Rules:** `[RULE-BK01-0016]`

#### `FR-BK01-025` — Sankhu Dimension & Base Square Calculator
- **Priority:** `P2`
- **Exact Inputs:** `orientation.sankhu_type`, `orientation.sankhu_base_square_side_inches`
- **Exact Deterministic Logic / Math:** Map `UTTAMA` -> `(24, 6, 2)` angulas, `MADHYAMA` -> `(18, 5, 1)` angulas, `ADHAMA` -> `(12, 4, 0.5)` angulas. Apply `1 angula = 0.75 in` and `1 cubit = 18 in` (base square `2 cubits = 36 in`). Flag `OQ-012` for Uttama OCR print `"4\""` vs calculated `4.5"`.
- **Acceptance Tests:**
  - *Normal:* Given `sankhu_type = "MADHYAMA"`, when computed, then height is `18 angulas` (`13.5 in`), base is `5 angulas` (`3.75 in`), top is `1 angula` (`0.75 in`), base square is `36 in`.
  - *Boundary/Edge:* Given `sankhu_base_square_side_inches = 24` (`< 36`), when checked, then emit non-conforming base square warning.
- **Linked Rules:** `[RULE-BK01-0044]`

#### `FR-BK01-030` — Traditional Unit Ladder & Angula Standard Converter
- **Priority:** `P0`
- **Exact Inputs:** `dimensions.object_type`, `dimensions.length_value`, `engine_config.measurement_unit`, `engine_config.angula_standard`
- **Exact Deterministic Logic / Math:** Select recommended unit (`ANGULA` for `IDOL`, `HASTA` for buildings/furniture, `RULE-BK01-0049`). Apply exact Manasara integer ratios (`1 raju = 832 angula`, `1 kishku/hasta = 24 angula`, `RULE-BK01-0050`). Resolve `angula` to metric/imperial using `engine_config.angula_standard`: `ACHARYA_MANASARA` -> `0.75 in` (`1.905 cm`), `MAYAMATA` -> `3.0 cm` (`RULE-BK01-0051`, `OQ-013`).
- **Acceptance Tests:**
  - *Normal:* Given `length_value = 1`, `measurement_unit = "RAJU"`, `angula_standard = "ACHARYA_MANASARA"`, when converted to `ANGULA` and feet, then result equals `832 angula` and `52.0 ft`.
  - *Boundary/Edge:* Given `length_value = 24`, `measurement_unit = "ANGULA"`, `angula_standard = "MAYAMATA"`, when converted to cm, then result equals `72.0 cm` (`24 * 3.0 cm`), distinct from `45.72 cm` under `ACHARYA_MANASARA`.
- **Linked Rules:** `[RULE-BK01-0049]`, `[RULE-BK01-0050]`, `[RULE-BK01-0051]`

#### `FR-BK01-032` — Ayadi Aya, Vyaya & Aya-vs-Vyaya Balance Calculator
- **Priority:** `P0`
- **Exact Inputs:** `building.length_ayadi`, `building.breadth_ayadi`
- **Exact Deterministic Logic / Math:** Compute `aya = (length_ayadi * 8) % 12` (Table 10.01; `DEFECT` for `1, 2`, `IDEAL` for `0, 3..11`) and `vyaya = (breadth_ayadi * 9) % 10` (Table 10.02; flag `6` as eye-problem defect). Compare `aya` vs `vyaya`: `>` -> `IDEAL`, `==` -> `ACCEPTABLE`, `<` -> `DEFECT` (`CRITICAL`).
- **Acceptance Tests:**
  - *Normal:* Given `length_ayadi = 11`, `breadth_ayadi = 10`, when computed, then `aya = 88 % 12 = 4` (Victorious), `vyaya = 90 % 10 = 0` (happiness), and `aya > vyaya` -> `IDEAL`.
  - *Boundary/Edge:* Given `length_ayadi = 10`, `breadth_ayadi = 7`, when computed, then `aya = 80 % 12 = 8`, `vyaya = 63 % 10 = 3` (`IDEAL`), while `length_ayadi = 2, breadth_ayadi = 1` gives `aya = 4, vyaya = 9` -> `DEFECT` (`CRITICAL`).
- **Linked Rules:** `[RULE-BK01-0052]`, `[RULE-BK01-0053]`, `[RULE-BK01-0054]`

#### `FR-BK01-033` — Ayadi Rksa (Nakshatra) Calculator
- **Priority:** `P0`
- **Exact Inputs:** `building.length_ayadi`
- **Exact Deterministic Logic / Math:** Compute `rksa = (length_ayadi * 8) % 27`. Emit `IDEAL` when `rksa % 2 == 1` (odd); emit `DEFECT` when `rksa % 2 == 0` (even), attaching `OQ-018` exception note from Manasara Ch. LXIV.
- **Acceptance Tests:**
  - *Normal:* Given `length_ayadi = 10`, when computed, then `rksa = 80 % 27 = 26` (even -> `DEFECT`).
  - *Boundary/Edge:* Given `length_ayadi = 7`, when computed, then `rksa = 56 % 27 = 2` (even -> `DEFECT` + `OQ-018` Manasara Ch. LXIV flag); `length_ayadi = 4` gives `rksa = 32 % 27 = 5` (odd -> `IDEAL`).
- **Linked Rules:** `[RULE-BK01-0055]`

#### `FR-BK01-034` — Ayadi Yoni Calculator (Manasara & Brihat Samhita Variants)
- **Priority:** `P0`
- **Exact Inputs:** `engine_config.ayadi_variant`, `building.length_ayadi`, `building.breadth_ayadi`
- **Exact Deterministic Logic / Math:** If `ayadi_variant == "MANASARA"`, compute `yoni = (breadth_ayadi * 3) % 8` and lookup Table 10.03 (`1, 3, 5, 7` -> `IDEAL`; `2, 4, 6, 0` -> `DEFECT`). If `ayadi_variant == "BRIHAT_SAMHITA"`, compute `yoni = (length_ayadi * breadth_ayadi) % 8` (`RULE-BK01-0057`, `OQ-019`).
- **Acceptance Tests:**
  - *Normal:* Given `ayadi_variant = "MANASARA"`, `breadth_ayadi = 11`, when computed, then `yoni = 33 % 8 = 1` (`Dhwaja`, East, `IDEAL`).
  - *Boundary/Edge:* Given `ayadi_variant = "MANASARA"`, `breadth_ayadi = 8`, when computed, then `yoni = 24 % 8 = 0` (`Kaaka`, NE, `DEFECT` — alter breadth).
- **Linked Rules:** `[RULE-BK01-0056]`, `[RULE-BK01-0057]`

#### `FR-BK01-036` — Ayadi Vara & Tithi Calculator
- **Priority:** `P1`
- **Exact Inputs:** `building.circumference_or_height_ayadi`, `engine_config.tithi_pournima_mode`
- **Exact Deterministic Logic / Math:** Compute `vara = (c * 9) % 7` (Table 10.04: `2, 4, 5, 6` -> `IDEAL`; `1, 3, 0` -> `DEFECT`) and `tithi = (c * 9) % 30` (Table 10.05: `2, 3, 5, 7, 10, 12, 13` -> `IDEAL`, `6` -> `ACCEPTABLE`, `1, 4, 8, 9, 11, 14, 15` -> `DEFECT` with Pournima exemption flag). Attach `OQ-021` (definition of `c`) and `OQ-022` (remainders `16..29, 0`).
- **Acceptance Tests:**
  - *Normal:* Given `circumference_or_height_ayadi = 8`, when computed, then `vara = 72 % 7 = 2` (Monday, `IDEAL`) and `tithi = 72 % 30 = 12` (Dvadasi, `IDEAL`), matching worked example `[BK-01 | p.053]`–`[BK-01 | p.054]`.
  - *Boundary/Edge:* Given `circumference_or_height_ayadi = 7`, when computed, then `vara = 63 % 7 = 0` (Saturday, `DEFECT`) and `tithi = 63 % 30 = 3` (Tritiya, `IDEAL`).
- **Linked Rules:** `[RULE-BK01-0059]`, `[RULE-BK01-0060]`

#### `FR-BK01-037` — Ayadi Entity & Hasta Unit Guard
- **Priority:** `P0`
- **Exact Inputs:** `engine_config.ayadi_target_entity`, `building.length_ayadi`, `building.breadth_ayadi`
- **Exact Deterministic Logic / Math:** Enforce `ayadi_target_entity == "BUILDING"` and positive integer `HASTA` inputs; emit validation error `INVALID_AYADI_TARGET` if `"SITE"` is passed.
- **Acceptance Tests:**
  - *Normal:* Given `ayadi_target_entity = "BUILDING"`, `length_ayadi = 40`, `breadth_ayadi = 27`, when validated, then pass and reproduce Table 10.06 (`Aya=8, Vyaya=3, Rksa=23, Yoni=1`).
  - *Boundary/Edge:* Given `ayadi_target_entity = "SITE"`, when validated, then reject with `INVALID_AYADI_TARGET`.
- **Linked Rules:** `[RULE-BK01-0061]`

#### `FR-BK01-038` — Building Vayas (Age) Formula
- **Priority:** `P2`
- **Exact Inputs:** `building.length_ayadi`, `building.breadth_ayadi`
- **Exact Deterministic Logic / Math:** Compute `vayas_years = ((length_ayadi * breadth_ayadi) * 27) % 100`.
- **Acceptance Tests:**
  - *Normal:* Given `length_ayadi = 40`, `breadth_ayadi = 27`, when computed, then `vayas_years = 29160 % 100 = 60`, matching `[BK-01 | p.054]`.
  - *Boundary/Edge:* Given `length_ayadi = 10`, `breadth_ayadi = 10`, when computed, then `vayas_years = 2700 % 100 = 0`.
- **Linked Rules:** `[RULE-BK01-0062]`

#### `FR-BK01-039` — Core Four Ayadi Shadvarga Gate
- **Priority:** `P0`
- **Exact Inputs:** `ayadi.aya_status`, `ayadi.vyaya_status`, `ayadi.yoni_status`, `ayadi.rksa_status`
- **Exact Deterministic Logic / Math:** Return `ACCEPTABLE` if none of the four core statuses (`aya`, `vyaya`, `yoni`, `rksa`) equals `DEFECT`; else return `DEFECT` (`HIGH`).
- **Acceptance Tests:**
  - *Normal:* Given all four core statuses `IDEAL` (as in worked example `40 x 27`), when evaluated, then gate passes (`ACCEPTABLE`).
  - *Boundary/Edge:* Given `aya_status = "IDEAL"`, `vyaya_status = "IDEAL"`, `rksa_status = "IDEAL"`, `yoni_status = "DEFECT"`, when evaluated, then gate fails (`DEFECT`).
- **Linked Rules:** `[RULE-BK01-0063]`

#### `FR-BK01-050` — Minimum 1/9 Building-to-Compound Setback Check
- **Priority:** `P0`
- **Exact Inputs:** `building.setback_length_axis`, `building.setback_breadth_axis`, `plot.length`, `plot.width`
- **Exact Deterministic Logic / Math:** Check `setback_length_axis >= plot.length / 9.0` and `setback_breadth_axis >= plot.width / 9.0`. Emit `IDEAL` when both hold, else `DEFECT` (`HIGH`). Attach `OQ-027` note.
- **Acceptance Tests:**
  - *Normal:* Given `plot.length = 90`, `plot.width = 45`, `setback_length_axis = 10`, `setback_breadth_axis = 5`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `plot.length = 90`, `setback_length_axis = 9.9`, when evaluated, then emit `DEFECT` (`HIGH`).
- **Linked Rules:** `[RULE-BK01-0081]`

#### `FR-BK01-057` — Main Door Aspect Ratio Multi-Authority Check
- **Priority:** `P1`
- **Exact Inputs:** `openings.main_door.height`, `openings.main_door.width`, `engine_config.door_ratio_authority`
- **Exact Deterministic Logic / Math:** Compute `ratio = height / width`. Under `MANASARA`, require `ratio >= 2.0` (`IDEAL`); under `BRIHAT_SAMHITA`, require `ABS(ratio - 3.0) <= 0.01`. Flag `OQ-032` conflict between `2:1` and `3:1`.
- **Acceptance Tests:**
  - *Normal:* Given `door_ratio_authority = "MANASARA"`, `height = 7.0`, `width = 3.5`, when evaluated, then `ratio = 2.0` -> `IDEAL`.
  - *Boundary/Edge:* Given `door_ratio_authority = "BRIHAT_SAMHITA"`, `height = 7.0`, `width = 3.5`, when evaluated, then `ratio = 2.0 != 3.0` -> `DEFECT`.
- **Linked Rules:** `[RULE-BK01-0101]`

#### `FR-BK01-083` — Window Count & Directional Opening Area Balance
- **Priority:** `P0`
- **Exact Inputs:** `openings.window_count`, `openings.area_north`, `openings.area_east`, `openings.area_south`, `openings.area_west`
- **Exact Deterministic Logic / Math:** Check `window_count % 2 == 0 AND window_count % 10 != 0` and `(area_north + area_east) > (area_south + area_west)`. Emit `IDEAL` when both hold, else `DEFECT` (`HIGH`).
- **Acceptance Tests:**
  - *Normal:* Given `window_count = 12`, `area_north = 40`, `area_east = 40`, `area_south = 25`, `area_west = 25`, when evaluated, then `80 > 50` and `12` passes -> `IDEAL`.
  - *Boundary/Edge:* Given `window_count = 10` (multiple of 10), when evaluated, then emit `DEFECT` (`HIGH`).
- **Linked Rules:** `[RULE-BK01-0154]`

#### `FR-BK01-084` — Upper-Storey Progressive Ceiling Height Check
- **Priority:** `P2`
- **Exact Inputs:** `building.floor_heights_bottom_to_top`
- **Exact Deterministic Logic / Math:** For every adjacent pair `(i, i+1)`, check `floor_heights_bottom_to_top[i+1] < floor_heights_bottom_to_top[i]`. Emit `IDEAL` if strictly decreasing, else `CONDITIONAL`.
- **Acceptance Tests:**
  - *Normal:* Given `[11.0, 10.0, 9.5]`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `[10.0, 10.5]`, when evaluated, then emit `CONDITIONAL`.
- **Linked Rules:** `[RULE-BK01-0158]`

#### `FR-BK01-088` — Multistorey Floor-Height Decay Formula Validator
- **Priority:** `P1`
- **Exact Inputs:** `engine_config.storey_height_formula`, `building.floor_heights_bottom_to_top`
- **Exact Deterministic Logic / Math:** Under `VEENA_SERIES`, compute target `h[k] = ((4+k)/(5+k)) * h[k-1]` (`5/6, 6/7, 7/8, ...`). Under `BRIHAT_MATSYA_1_12`, compute target `h[k] = (11/12) * h[k-1]`. Compare actual heights within `±0.5%` tolerance (`OQ-041`).
- **Acceptance Tests:**
  - *Normal:* Given `storey_height_formula = "VEENA_SERIES"`, `h_0 = 12.0`, `h_1 = 10.0`, `h_2 = 8.57`, when checked, then matches `12*(5/6)=10.0` and `10*(6/7)=8.57` -> `IDEAL`.
  - *Boundary/Edge:* Given `storey_height_formula = "BRIHAT_MATSYA_1_12"`, `h_0 = 12.0`, `h_1 = 11.0`, when checked, then matches `12*(11/12)=11.0` -> `IDEAL`.
- **Linked Rules:** `[RULE-BK01-0160]`

#### `FR-BK01-093` — Building L:B:H Proportion & Ayadi Scope Gate
- **Priority:** `P0`
- **Exact Inputs:** `building.length`, `building.breadth`, `building.height`, `property.construction_status`, `property.scale_class`
- **Exact Deterministic Logic / Math:** Check `L/B`: `1.0` or `1.25 ± 0.01` -> `IDEAL`, `<= 2.0` -> `ACCEPTABLE`, `> 2.0` -> `DEFECT` (`RULE-BK01-0167`). Check `height == breadth` within `±1%` (`RULE-BK01-0168`). Set Ayadi applicability `OPTIONAL` for `EXISTING_FINISHED` `STANDARD_HOME`, `REQUIRED` for `MANSION`, `LARGE_BUNGALOW`, `PUBLIC_BUILDING` (`RULE-BK01-0169`).
- **Acceptance Tests:**
  - *Normal:* Given `length = 50`, `breadth = 40`, `height = 40`, `construction_status = "PLANNED"`, `scale_class = "MANSION"`, when evaluated, then `L/B = 1.25` (`IDEAL`), `height == breadth` (`IDEAL`), Ayadi `REQUIRED`.
  - *Boundary/Edge:* Given `length = 81`, `breadth = 40`, `scale_class = "STANDARD_HOME"`, `construction_status = "EXISTING_FINISHED"`, when evaluated, then `L/B = 2.025 > 2.0` (`DEFECT`) and Ayadi `OPTIONAL`.
- **Linked Rules:** `[RULE-BK01-0167]`, `[RULE-BK01-0168]`, `[RULE-BK01-0169]`

#### `FR-BK01-099` — Brick Wall Thickness Proportion Calculator (1/16 Breadth)
- **Priority:** `P2`
- **Exact Inputs:** `building.wall_material`, `building.wall_thickness`, `building.breadth`
- **Exact Deterministic Logic / Math:** When `wall_material == "BRICK"`, compute target `t = breadth / 16.0` and emit `IDEAL` within `±5%`; else `CONDITIONAL`. When `wall_material == "WOOD"`, emit `ACCEPTABLE`.
- **Acceptance Tests:**
  - *Normal:* Given `wall_material = "BRICK"`, `breadth = 32`, `wall_thickness = 2.0`, when evaluated, then `2.0 == 32/16` -> `IDEAL`.
  - *Boundary/Edge:* Given `wall_material = "WOOD"`, `breadth = 32`, `wall_thickness = 0.5`, when evaluated, then emit `ACCEPTABLE`.
- **Linked Rules:** `[RULE-BK01-0181]`

#### `FR-BK01-104` — Surrounding Pathway Breadth & Layout Validator
- **Priority:** `P2`
- **Exact Inputs:** `pathway.type`, `pathway.breadth`, `living_room.breadth`
- **Exact Deterministic Logic / Math:** When `pathway.type` is in `["SOSNISA","SAAYAASRAYA","SAAVASTAMBA","SUSTHITA"]` and `ABS(pathway.breadth - living_room.breadth / 3.0) <= 0.05 * (living_room.breadth / 3.0)`, emit `IDEAL`; else `CONDITIONAL`.
- **Acceptance Tests:**
  - *Normal:* Given `type = "SUSTHITA"`, `living_room.breadth = 18`, `pathway.breadth = 6.0`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `type = "SOSNISA"`, `living_room.breadth = 18`, `pathway.breadth = 4.0`, when evaluated, then emit `CONDITIONAL`.
- **Linked Rules:** `[RULE-BK01-0182]`

#### `FR-BK01-108` — Classical Cot Ratio & Leg Height Validator
- **Priority:** `P2`
- **Exact Inputs:** `furniture.cot.width`, `furniture.cot.length`, `furniture.cot.leg_height_inches`, `furniture.cot.legs_straight`, `furniture.cot.foot_shape`
- **Exact Deterministic Logic / Math:** Emit `IDEAL` when `ABS(width/length - 0.6) <= 0.02`, `18.0 < leg_height_inches < 27.0`, `legs_straight == true`, and `foot_shape` is in `["TIGER_FOOT","DEER_FOOT","PLAIN"]`; else `CONDITIONAL`.
- **Acceptance Tests:**
  - *Normal:* Given `width = 4.0`, `length = 6.667`, `leg_height_inches = 22`, `legs_straight = true`, `foot_shape = "TIGER_FOOT"`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `leg_height_inches = 18.0` (boundary), when evaluated, then emit `CONDITIONAL` (strictly greater than 1 hasta required).
- **Linked Rules:** `[RULE-BK01-0187]`

### 4.4 FR-RUL — Plot, Mandala, Entrance, Room & Fixture Rules

#### `FR-BK01-001` — Water-Vein Indicator Evaluation (Tree & Anthills)
- **Priority:** `P2`
- **Exact Inputs:** `surroundings.tree_type`, `surroundings.tree_covered_with_anthills`
- **Exact Deterministic Logic / Math:** If `surroundings.tree_type` is `PALM` or `COCONUT` and `surroundings.tree_covered_with_anthills == true`, emit finding `CONDITIONAL` (`INFO`) reporting `water_vein.direction = 'SOUTH'`, `water_vein.distance_cubits = 6`, `water_vein.depth_cubits = 20`. Otherwise emit `NOT_APPLICABLE`.
- **Acceptance Tests:**
  - *Normal:* Given `surroundings.tree_type = "COCONUT"` and `surroundings.tree_covered_with_anthills = true`, when the rule engine executes, then it outputs `water_vein.direction = "SOUTH"`, `distance_cubits = 6`, `depth_cubits = 20`, citing `[BK-01 | p.015]`.
  - *Boundary/Edge:* Given `surroundings.tree_type = "PALM"` and `surroundings.tree_covered_with_anthills = false`, when the rule engine executes, then no water-vein indicator is triggered (`NOT_APPLICABLE`).
- **Linked Rules:** `[RULE-BK01-0001]`

#### `FR-BK01-002` — Water Tank / Sump Side-Length Orientation Check
- **Priority:** `P1`
- **Exact Inputs:** `fixtures.water_tank.east_side_length`, `fixtures.water_tank.west_side_length`, `fixtures.water_tank.north_side_length`, `fixtures.water_tank.south_side_length`
- **Exact Deterministic Logic / Math:** Validate all four side lengths are `> 0`. Evaluate `MIN(east_side_length, west_side_length) > MAX(north_side_length, south_side_length)`. If true, return status `IDEAL`; if false, return status `DEFECT` (`MEDIUM`).
- **Acceptance Tests:**
  - *Normal:* Given `east_side_length = 8`, `west_side_length = 8`, `north_side_length = 5`, `south_side_length = 5`, when evaluated, then status is `IDEAL`.
  - *Boundary/Edge:* Given `east_side_length = 6`, `west_side_length = 6`, `north_side_length = 6`, `south_side_length = 6` (equal square sides), when evaluated, then strict inequality fails and status is `DEFECT`.
- **Linked Rules:** `[RULE-BK01-0002]`

#### `FR-BK01-004` — Net Merit-vs-Demerit Balance Evaluation
- **Priority:** `P1`
- **Exact Inputs:** `audit.total_merit_score`, `audit.total_demerit_score`
- **Exact Deterministic Logic / Math:** Compute `net_balance = total_merit_score - total_demerit_score`. If `net_balance > 0`, return `ACCEPTABLE`; if `net_balance < 0`, return `DEFECT`; if `net_balance == 0`, return `CONDITIONAL` citing `OQ-003` (equality tie-break not specified in `BK-01`).
- **Acceptance Tests:**
  - *Normal:* Given `total_merit_score = 10` and `total_demerit_score = 4`, when evaluated, then `net_balance = 6` and status is `ACCEPTABLE`.
  - *Boundary/Edge:* Given `total_merit_score = 5` and `total_demerit_score = 5`, when evaluated, then `net_balance = 0` and status is `CONDITIONAL` (`OQ-003`).
- **Linked Rules:** `[RULE-BK01-0004]`

#### `FR-BK01-005` — Well Zone Evaluation (Mayamata Reference)
- **Priority:** `P1`
- **Exact Inputs:** `fixtures.well.zone`
- **Exact Deterministic Logic / Math:** If `fixtures.well.zone` is in `["N", "NE", "E"]`, return `IDEAL`. For any other valid zone (`SE`, `S`, `SW`, `W`, `NW`, `CENTER`), return `DEFECT` (`HIGH`).
- **Acceptance Tests:**
  - *Normal:* Given `fixtures.well.zone = "NE"`, when evaluated, then status is `IDEAL`.
  - *Boundary/Edge:* Given `fixtures.well.zone = "SW"`, when evaluated, then status is `DEFECT` (`HIGH`).
- **Linked Rules:** `[RULE-BK01-0005]`

#### `FR-BK01-010` — Plot Shape Classification (Square / Rectangle)
- **Priority:** `P0`
- **Exact Inputs:** `plot.shape`
- **Exact Deterministic Logic / Math:** If `plot.shape` is `SQUARE` or `RECTANGLE`, emit `IDEAL`; otherwise emit `DEFECT` (`HIGH`).
- **Acceptance Tests:**
  - *Normal:* Given `plot.shape = "RECTANGLE"`, when evaluated, then status is `IDEAL`.
  - *Boundary/Edge:* Given `plot.shape = "IRREGULAR"`, when evaluated, then status is `DEFECT` (`HIGH`).
- **Linked Rules:** `[RULE-BK01-0009]`

#### `FR-BK01-011` — Intercardinal Corner Cut Evaluation
- **Priority:** `P0`
- **Exact Inputs:** `plot.corner_cuts`
- **Exact Deterministic Logic / Math:** For each corner in `plot.corner_cuts`: emit `DEFECT` (`HIGH`) for `SE` (`RULE-BK01-0010`), `DEFECT` (`HIGH`) for `NW` (`RULE-BK01-0011`), `DEFECT` (`CRITICAL`) for `NE` (`RULE-BK01-0012`), and `DEFECT` (`CRITICAL`) for `SW` (`RULE-BK01-0013`).
- **Acceptance Tests:**
  - *Normal:* Given `plot.corner_cuts = ["NE"]`, when evaluated, then emit `RULE-BK01-0012` with `DEFECT` (`CRITICAL`).
  - *Boundary/Edge:* Given `plot.corner_cuts = []`, when evaluated, then zero corner-cut defects are emitted.
- **Linked Rules:** `[RULE-BK01-0010]`, `[RULE-BK01-0011]`, `[RULE-BK01-0012]`, `[RULE-BK01-0013]`

#### `FR-BK01-014` — Slope, Elevation & Tortoise-Center Evaluation
- **Priority:** `P0`
- **Exact Inputs:** `plot.slope_direction`, `property.building_type`, `plot.elevated_side`, `plot.center_raised_tortoise`
- **Exact Deterministic Logic / Math:** Emit `IDEAL` when `slope_direction` in `["N", "E", "NE"]` (`RULE-BK01-0017`). For Manasara purpose match (`RULE-BK01-0018`), emit `IDEAL` when `TEMPLE` with `elevated_side == "S"` or `RESIDENTIAL` with `elevated_side == "W"`. If `center_raised_tortoise == true`, emit `DEFECT` (`HIGH`, `RULE-BK01-0023`).
- **Acceptance Tests:**
  - *Normal:* Given `slope_direction = "NE"`, `building_type = "RESIDENTIAL"`, `elevated_side = "W"`, `center_raised_tortoise = false`, when evaluated, then emit `IDEAL` for slope and purpose match and zero center defects.
  - *Boundary/Edge:* Given `center_raised_tortoise = true`, when evaluated, then emit `DEFECT` (`HIGH`, `RULE-BK01-0023`).
- **Linked Rules:** `[RULE-BK01-0017]`, `[RULE-BK01-0018]`, `[RULE-BK01-0023]`

#### `FR-BK01-015` — Surroundings & Adjacent Plot Size Screening
- **Priority:** `P1`
- **Exact Inputs:** `surroundings.adjacent_landmarks`, `plot.smaller_between_bigger_plots`
- **Exact Deterministic Logic / Math:** If `adjacent_landmarks` contains `TEMPLE`, `BURIAL_GROUND`, or `FACTORY`, emit `DEFECT` (`HIGH`, `RULE-BK01-0019`). If `smaller_between_bigger_plots == true`, emit `DEFECT` (`MEDIUM`, `RULE-BK01-0025`).
- **Acceptance Tests:**
  - *Normal:* Given `adjacent_landmarks = ["BURIAL_GROUND"]` and `smaller_between_bigger_plots = false`, when evaluated, then emit `DEFECT` (`HIGH`, `RULE-BK01-0019`).
  - *Boundary/Edge:* Given `adjacent_landmarks = []` and `smaller_between_bigger_plots = true`, when evaluated, then emit `DEFECT` (`MEDIUM`, `RULE-BK01-0025`).
- **Linked Rules:** `[RULE-BK01-0019]`, `[RULE-BK01-0025]`

#### `FR-BK01-016` — Forbidden Plot Shapes & Growth (Extension) Check
- **Priority:** `P0`
- **Exact Inputs:** `plot.shape`, `plot.extensions`
- **Exact Deterministic Logic / Math:** If `plot.shape` in `["TRIANGLE", "CIRCLE", "OVAL", "IRREGULAR"]`, emit `DEFECT` (`HIGH`, `RULE-BK01-0022`). If `plot.extensions == ["NE"]`, emit `IDEAL` (`RULE-BK01-0024`); if `extensions` contains any of `["SE", "SW", "NW"]`, emit `CONDITIONAL` citing Fig 4.08 correction (`OQ-010`).
- **Acceptance Tests:**
  - *Normal:* Given `plot.shape = "RECTANGLE"` and `plot.extensions = ["NE"]`, when evaluated, then shape passes and `NE` growth emits `IDEAL`.
  - *Boundary/Edge:* Given `plot.shape = "TRIANGLE"` and `plot.extensions = ["SW"]`, when evaluated, then emit `DEFECT` (`HIGH`) and `CONDITIONAL` (`OQ-010`).
- **Linked Rules:** `[RULE-BK01-0022]`, `[RULE-BK01-0024]`

#### `FR-BK01-018` — Additional Adjacent Land Purchase Check
- **Priority:** `P1`
- **Exact Inputs:** `plot.expansion_direction`
- **Exact Deterministic Logic / Math:** If `expansion_direction` in `["N", "E", "NE"]`, emit `IDEAL`; if in `["S", "W", "SW", "SE", "NW"]`, emit `DEFECT` (`HIGH`).
- **Acceptance Tests:**
  - *Normal:* Given `expansion_direction = "E"`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `expansion_direction = "SW"`, when evaluated, then emit `DEFECT` (`HIGH`).
- **Linked Rules:** `[RULE-BK01-0026]`

#### `FR-BK01-019` — Soil Quality & 24-Hour Pit Refill Evaluation
- **Priority:** `P1`
- **Exact Inputs:** `plot.soil_texture`, `plot.soil_smell_and_taste`, `plot.soil_hollow_underneath`, `plot.soil_pit_refill_status`
- **Exact Deterministic Logic / Math:** For `RULE-BK01-0027`, emit `IDEAL` when `soil_texture == "SOFT"`, `soil_smell_and_taste == "SWEET"`, and `soil_hollow_underneath == false`; otherwise `DEFECT`. For `RULE-BK01-0028`, map `OVERFLOWS` -> `IDEAL`, `JUST_FILLS` -> `ACCEPTABLE`, `INSUFFICIENT` -> `DEFECT` (`HIGH`).
- **Acceptance Tests:**
  - *Normal:* Given `soil_pit_refill_status = "OVERFLOWS"`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `soil_pit_refill_status = "INSUFFICIENT"`, when evaluated, then emit `DEFECT` (`HIGH`).
- **Linked Rules:** `[RULE-BK01-0027]`, `[RULE-BK01-0028]`

#### `FR-BK01-020` — Cardinal Elevation & Depression Matrix (Table 4.01)
- **Priority:** `P0`
- **Exact Inputs:** `plot.elevated_side`, `plot.depressed_side`
- **Exact Deterministic Logic / Math:** Evaluate `elevated_side` and `depressed_side` against Table 4.01: elevated `S` or `W` -> `IDEAL`, elevated `N` or `E` -> `DEFECT`; depressed `N` or `E` -> `IDEAL`, depressed `S` or `W` -> `DEFECT` (`HIGH`). Attach exact Table 4.01 effect string.
- **Acceptance Tests:**
  - *Normal:* Given `elevated_side = "S"` and `depressed_side = "N"`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `elevated_side = "N"` and `depressed_side = "S"`, when evaluated, then emit `DEFECT` (`HIGH`).
- **Linked Rules:** `[RULE-BK01-0029]`

#### `FR-BK01-021` — Corner Relative Elevation Ordering Check (Table 4.02)
- **Priority:** `P0`
- **Exact Inputs:** `plot.corner_elevations.ne`, `plot.corner_elevations.nw`, `plot.corner_elevations.se`, `plot.corner_elevations.sw`
- **Exact Deterministic Logic / Math:** If `sw >= se >= nw >= ne` (with strict `sw > ne` when non-flat), emit `IDEAL`. If `ne` is strictly highest, `se` is strictly lowest, `nw < ne`, or `sw` is strictly lowest, emit `DEFECT` (`HIGH`). Attach `OQ-011` note for Table 4.02 `SE` OCR wording.
- **Acceptance Tests:**
  - *Normal:* Given `ne = 0, nw = 1, se = 2, sw = 3`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `ne = 3, nw = 1, se = 0, sw = 2`, when evaluated, then emit `DEFECT` (`HIGH`) for highest `NE` and lowest `SE`.
- **Linked Rules:** `[RULE-BK01-0030]`

#### `FR-BK01-022` — Veedhi Shoola (Dead-End Road Thrust) Classification
- **Priority:** `P0`
- **Exact Inputs:** `surroundings.veedhi_shoola_directions`
- **Exact Deterministic Logic / Math:** For each entry in `surroundings.veedhi_shoola_directions`: emit `IDEAL` (`INFO`) for `N_OF_NE` (`RULE-BK01-0031`), `E_OF_NE` (`RULE-BK01-0032`), `S_OF_SE` (`RULE-BK01-0033`), `W_OF_NW` (`RULE-BK01-0036`); emit `DEFECT` (`HIGH`) for `E_OF_SE` (`RULE-BK01-0034`), `N_OF_NW` (`RULE-BK01-0035`), `W_OF_SW` (`RULE-BK01-0037`), `S_OF_SW` (`RULE-BK01-0038`).
- **Acceptance Tests:**
  - *Normal:* Given `veedhi_shoola_directions = ["N_OF_NE", "S_OF_SE"]`, when evaluated, then emit two `IDEAL` findings (`RULE-BK01-0031`, `RULE-BK01-0033`).
  - *Boundary/Edge:* Given `veedhi_shoola_directions = ["E_OF_SE", "S_OF_SW"]`, when evaluated, then emit two `DEFECT` (`HIGH`) findings (`RULE-BK01-0034`, `RULE-BK01-0038`).
- **Linked Rules:** `[RULE-BK01-0031]`, `[RULE-BK01-0032]`, `[RULE-BK01-0033]`, `[RULE-BK01-0034]`, `[RULE-BK01-0035]`, `[RULE-BK01-0036]`, `[RULE-BK01-0037]`, `[RULE-BK01-0038]`

#### `FR-BK01-026` — Favourable Veedhi Shoola Tier Ranking
- **Priority:** `P1`
- **Exact Inputs:** `surroundings.veedhi_shoola_directions`
- **Exact Deterministic Logic / Math:** Assign tier `BEST` to `N_OF_NE` and `E_OF_NE`, and tier `MODERATE` to `S_OF_SE` and `W_OF_NW`.
- **Acceptance Tests:**
  - *Normal:* Given `veedhi_shoola_directions = ["E_OF_NE"]`, when evaluated, then tier is `BEST`.
  - *Boundary/Edge:* Given `veedhi_shoola_directions = ["W_OF_NW"]`, when evaluated, then tier is `MODERATE`.
- **Linked Rules:** `[RULE-BK01-0039]`

#### `FR-BK01-027` — Corner Plot Direction & Pre-Construction Site Prep
- **Priority:** `P0`
- **Exact Inputs:** `plot.is_corner_plot`, `plot.corner_direction`, `plot.site_ploughed_and_levelled`, `plot.debris_cleared`
- **Exact Deterministic Logic / Math:** If `is_corner_plot == true`: emit `IDEAL` for `NE`, `DEFECT` (`HIGH`) for `SE`, `NW`, or `SW` (`RULE-BK01-0040`). Emit `ACCEPTABLE` for `RULE-BK01-0042` when `site_ploughed_and_levelled == true` and `debris_cleared == true`, else `DEFECT` (`MEDIUM`).
- **Acceptance Tests:**
  - *Normal:* Given `is_corner_plot = true`, `corner_direction = "NE"`, `site_ploughed_and_levelled = true`, `debris_cleared = true`, when evaluated, then both emit favourable status.
  - *Boundary/Edge:* Given `is_corner_plot = true`, `corner_direction = "SW"`, `debris_cleared = false`, when evaluated, then emit `DEFECT` (`HIGH`, `RULE-BK01-0040`) and `DEFECT` (`MEDIUM`, `RULE-BK01-0042`).
- **Linked Rules:** `[RULE-BK01-0040]`, `[RULE-BK01-0042]`

#### `FR-BK01-041` — Family Deity Temple in Brahmasthana Allowance
- **Priority:** `P2`
- **Exact Inputs:** `rooms.items[].type`, `rooms.items[].zone`
- **Exact Deterministic Logic / Math:** If `room.type == "FAMILY_DEITY_TEMPLE"` and `room.zone == "CENTER"`, emit `ACCEPTABLE` (`INFO`).
- **Acceptance Tests:**
  - *Normal:* Given `type = "FAMILY_DEITY_TEMPLE"` and `zone = "CENTER"`, when evaluated, then emit `ACCEPTABLE` (`INFO`).
  - *Boundary/Edge:* Given `type = "FAMILY_DEITY_TEMPLE"` and `zone = "SW"`, when evaluated, then `RULE-BK01-0065` does not emit center allowance (`NOT_APPLICABLE`).
- **Linked Rules:** `[RULE-BK01-0065]`

#### `FR-BK01-042` — Foundation Pooja Location & Priest Orientation Check
- **Priority:** `P2`
- **Exact Inputs:** `construction.pooja_corner`, `construction.priest_facing_direction`
- **Exact Deterministic Logic / Math:** Emit `IDEAL` when `pooja_corner == "NE"` and `priest_facing_direction == "E"`; otherwise emit `DEFECT` (`MEDIUM`).
- **Acceptance Tests:**
  - *Normal:* Given `pooja_corner = "NE"` and `priest_facing_direction = "E"`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `pooja_corner = "SW"`, when evaluated, then emit `DEFECT` (`MEDIUM`).
- **Linked Rules:** `[RULE-BK01-0067]`

#### `FR-BK01-043` — Foundation-Laying Muhurtha & Household Eligibility Gate
- **Priority:** `P2`
- **Exact Inputs:** `calendar.lunar_month`, `calendar.nakshatra`, `calendar.tithi_number`, `calendar.weekday`, `calendar.is_adhika_masa`, `muhurtha.sun_sign_modality`, `muhurtha.lagna_modality`, `muhurtha.malefics_in_3_6_11`, `muhurtha.benefics_in_kendra_trikona`, `muhurtha.eighth_house_vacant_unafflicted`, `household.female_in_6th_pregnancy_month`, `household.member_seriously_ill`
- **Exact Deterministic Logic / Math:** Require all `RULE-BK01-0068` predicates true simultaneously (months `CHAITRA/VAISAKHA/SRAVANA/KARTIKA/MAGHA`, non-Adhika Masa, 8 enumerated nakshatras, odd tithis except 9 plus `{2, 6, 10}`, Wed/Thu/Fri, fixed Sun and Lagna, specified planetary house placements, and zero household exclusions). Emit `IDEAL` if all pass, else `DEFECT` (`MEDIUM`).
- **Acceptance Tests:**
  - *Normal:* Given `lunar_month = "VAISAKHA"`, `nakshatra = "ROHINI"`, `tithi_number = 5`, `weekday = "THURSDAY"`, fixed Sun/Lagna, planetary flags true, household flags false, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `tithi_number = 9` or `female_in_6th_pregnancy_month = true`, when evaluated, then emit `DEFECT` (`MEDIUM`).
- **Linked Rules:** `[RULE-BK01-0068]`

#### `FR-BK01-044` — Foundation Digging & Laying Sequence Validator
- **Priority:** `P1`
- **Exact Inputs:** `construction.digging_sequence`, `construction.foundation_laying_sequence`
- **Exact Deterministic Logic / Math:** Emit `IDEAL` for `RULE-BK01-0069` when `digging_sequence == ["NE", "NW", "SE", "SW"]`, else `DEFECT` (`HIGH`). Emit `IDEAL` for `RULE-BK01-0070` when `foundation_laying_sequence == ["SW", "SE", "NW", "NE"]`, else `DEFECT` (`HIGH`).
- **Acceptance Tests:**
  - *Normal:* Given `digging_sequence = ["NE","NW","SE","SW"]` and `foundation_laying_sequence = ["SW","SE","NW","NE"]`, when evaluated, then both emit `IDEAL`.
  - *Boundary/Edge:* Given `foundation_laying_sequence = ["NE","NW","SE","SW"]`, when evaluated, then emit `DEFECT` (`HIGH`, `RULE-BK01-0070`).
- **Linked Rules:** `[RULE-BK01-0069]`, `[RULE-BK01-0070]`

#### `FR-BK01-045` — Well vs Sump Pre-Construction & Marma Clearance Check
- **Priority:** `P1`
- **Exact Inputs:** `fixtures.well.is_first_excavation`, `fixtures.well.water_found_in_n_or_ne`, `fixtures.well.type`, `fixtures.well.intersects_marma_line`
- **Exact Deterministic Logic / Math:** If `water_found_in_n_or_ne == false`, recommend `SUMP`; require `is_first_excavation == true` (`RULE-BK01-0071`). Emit `DEFECT` (`HIGH`, `RULE-BK01-0072`) if `intersects_marma_line == true`.
- **Acceptance Tests:**
  - *Normal:* Given `water_found_in_n_or_ne = true`, `is_first_excavation = true`, `intersects_marma_line = false`, when evaluated, then recommend `WELL` with zero Marma defect.
  - *Boundary/Edge:* Given `intersects_marma_line = true`, when evaluated, then emit `DEFECT` (`HIGH`, `RULE-BK01-0072`).
- **Linked Rules:** `[RULE-BK01-0071]`, `[RULE-BK01-0072]`

#### `FR-BK01-046` — Multi-Authority Well / Sump Zone Evaluator
- **Priority:** `P0`
- **Exact Inputs:** `engine_config.well_authority`, `fixtures.well.zone`, `fixtures.well.sub_zone`
- **Exact Deterministic Logic / Math:** Evaluate sub-zone under Tables 13.01/13.02 (`RULE-BK01-0073`: `N_OF_NE`, `E_OF_NE` -> `IDEAL`; others -> `DEFECT`). When `well_authority == "BRIHAT_SAMHITA"`, allow strictly `["N", "NE"]` (`RULE-BK01-0074`). When `well_authority == "MAYAMATA"`, allow `["N", "NE", "E", "W"]` (`RULE-BK01-0075`). Flag `OQ-025` for `E`/`W` divergence.
- **Acceptance Tests:**
  - *Normal:* Given `well_authority = "BRIHAT_SAMHITA"` and `zone = "E"`, when evaluated, then emit `DEFECT` (`HIGH`, loss of children per Table 13.03).
  - *Boundary/Edge:* Given `well_authority = "MAYAMATA"` and `zone = "E"`, when evaluated, then emit `IDEAL` (wealth per Fig 13.03).
- **Linked Rules:** `[RULE-BK01-0073]`, `[RULE-BK01-0074]`, `[RULE-BK01-0075]`

#### `FR-BK01-047` — Sump Shape & Site-Ratio Check
- **Priority:** `P2`
- **Exact Inputs:** `fixtures.sump.shape`, `fixtures.sump.length`, `fixtures.sump.breadth`, `fixtures.sump.depth`, `plot.length`, `plot.width`
- **Exact Deterministic Logic / Math:** Emit `IDEAL` if `sump.shape == "SQUARE"` or if `ABS((sump.length / sump.breadth) - (plot.length / plot.width)) <= 0.01` (or reciprocal). Otherwise emit `CONDITIONAL`. Flag `OQ-026` for minimum depth specification.
- **Acceptance Tests:**
  - *Normal:* Given `plot = 40 x 60`, `sump = 2 x 3 x 2`, when evaluated, then aspect ratio matches `2:3` -> `IDEAL`.
  - *Boundary/Edge:* Given `plot = 40 x 60`, `sump = 2 x 8 x 2` (`shape = "RECTANGLE"`), when evaluated, then emit `CONDITIONAL`.
- **Linked Rules:** `[RULE-BK01-0076]`

#### `FR-BK01-048` — Compound Wall Enclosure, Pegs, Asymmetry & Building Setback Orientation
- **Priority:** `P0`
- **Exact Inputs:** `compound_wall.sides_enclosed_count`, `compound_wall.peg_sequence`, `compound_wall.height_n`, `compound_wall.height_e`, `compound_wall.height_s`, `compound_wall.height_w`, `compound_wall.thickness_n`, `compound_wall.thickness_e`, `compound_wall.thickness_s`, `compound_wall.thickness_w`, `building.touches_compound_wall`, `building.setback_north`, `building.setback_south`, `building.setback_east`, `building.setback_west`
- **Exact Deterministic Logic / Math:** Check `sides_enclosed_count == 4` and `peg_sequence == ["NE","NW","SE","SW"]` (`RULE-BK01-0077`); `MIN(h_s, h_w) > MAX(h_n, h_e)` and `MIN(t_s, t_w) > MAX(t_n, t_e)` (`RULE-BK01-0079`); `touches_compound_wall == false` (`RULE-BK01-0080`); `setback_north > setback_south` and `setback_east > setback_west` (`RULE-BK01-0091`).
- **Acceptance Tests:**
  - *Normal:* Given 4 walls, `h_s=h_w=7`, `h_n=h_e=5`, `t_s=t_w=12`, `t_n=t_e=9`, detached building, `setback_north=12 > setback_south=5`, `setback_east=10 > setback_west=4`, when evaluated, then all four emit `IDEAL`.
  - *Boundary/Edge:* Given `h_n = 7` and `h_s = 6`, when evaluated, then emit `DEFECT` (`HIGH`, `RULE-BK01-0079`).
- **Linked Rules:** `[RULE-BK01-0077]`, `[RULE-BK01-0079]`, `[RULE-BK01-0080]`, `[RULE-BK01-0091]`

#### `FR-BK01-049` — Compound Gate 4th-of-9-Parts Placement Validator
- **Priority:** `P0`
- **Exact Inputs:** `compound_wall.road_side`, `compound_wall.gate_segment_index_1_to_9`, `compound_wall.gate_reference_corner`
- **Exact Deterministic Logic / Math:** Validate `(road_side, reference_corner)` pair is `{N: W, W: S, S: E, E: N}` and `gate_segment_index_1_to_9 == 4`. Emit `IDEAL` when matching, else `DEFECT` (`HIGH`).
- **Acceptance Tests:**
  - *Normal:* Given `road_side = "E"`, `gate_reference_corner = "N"`, `gate_segment_index_1_to_9 = 4`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `road_side = "N"`, `gate_reference_corner = "W"`, `gate_segment_index_1_to_9 = 5`, when evaluated, then emit `DEFECT` (`HIGH`).
- **Linked Rules:** `[RULE-BK01-0078]`

#### `FR-BK01-051` — Detached Garage Placement Check (NW / SE)
- **Priority:** `P1`
- **Exact Inputs:** `rooms.items[].type`, `rooms.items[].zone`, `rooms.items[].touches_compound_wall`, `rooms.items[].touches_main_building`
- **Exact Deterministic Logic / Math:** For each room with `type == "GARAGE"`, emit `IDEAL` when `zone` in `["NW", "SE"]`, `touches_compound_wall == true`, and `touches_main_building == false`; otherwise emit `DEFECT` (`MEDIUM`).
- **Acceptance Tests:**
  - *Normal:* Given garage in `NW`, touching compound wall, detached from main building, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given garage in `NE` touching main building, when evaluated, then emit `DEFECT` (`MEDIUM`).
- **Linked Rules:** `[RULE-BK01-0082]`

#### `FR-BK01-052` — Chapter 15 Eight-Zone House Room Placement Matrix
- **Priority:** `P0`
- **Exact Inputs:** `rooms.items[].type`, `rooms.items[].zone`
- **Exact Deterministic Logic / Math:** Match each room against Chapter 15 matrix: `N` (`TREASURY`), `NE` (`POOJA`, `VERANDAH`, `PORTICO`; `DEFECT` for `HEAVY_STORAGE`), `E` (`BATHROOM`, `DINING`), `SE` (`KITCHEN`, `GARAGE`), `S` (`BEDROOM`, `DINING`), `SW` (`MASTER_BEDROOM`, `DRESSING_ROOM`, `STORE_ASSETS`), `W` (`CHILDREN_ROOM`, `STUDY_ROOM`), `NW` (`GRANARY`, `TOILET`, `ANIMAL_SHED`, `GARAGE`, `GUEST_ROOM`). Emit `IDEAL` on match (`RULE-BK01-0083`..`RULE-BK01-0090`).
- **Acceptance Tests:**
  - *Normal:* Given `KITCHEN` in `SE` and `MASTER_BEDROOM` in `SW`, when evaluated, then emit `IDEAL` (`RULE-BK01-0086`, `RULE-BK01-0088`).
  - *Boundary/Edge:* Given `HEAVY_STORAGE` in `NE`, when evaluated, then emit `DEFECT` (`HIGH`, `RULE-BK01-0084`).
- **Linked Rules:** `[RULE-BK01-0083]`, `[RULE-BK01-0084]`, `[RULE-BK01-0085]`, `[RULE-BK01-0086]`, `[RULE-BK01-0087]`, `[RULE-BK01-0088]`, `[RULE-BK01-0089]`, `[RULE-BK01-0090]`

#### `FR-BK01-053` — Paisacha Zone Clearance Check
- **Priority:** `P2`
- **Exact Inputs:** `mandala.paisacha_zone_clear`
- **Exact Deterministic Logic / Math:** If `paisacha_zone_clear == true`, emit `IDEAL`; else emit `DEFECT` (`MEDIUM`), attaching `OQ-029` (outer ring width unstated in text).
- **Acceptance Tests:**
  - *Normal:* Given `paisacha_zone_clear = true`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `paisacha_zone_clear = false`, when evaluated, then emit `DEFECT` (`MEDIUM`).
- **Linked Rules:** `[RULE-BK01-0092]`

#### `FR-BK01-054` — Split-Level Floor Prohibition Check
- **Priority:** `P0`
- **Exact Inputs:** `building.has_split_levels`, `building.floor_level_uniform`
- **Exact Deterministic Logic / Math:** If `has_split_levels == true` or `floor_level_uniform == false`, emit `DEFECT` (`HIGH`); else emit `IDEAL`.
- **Acceptance Tests:**
  - *Normal:* Given `has_split_levels = false` and `floor_level_uniform = true`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `has_split_levels = true`, when evaluated, then emit `DEFECT` (`HIGH`).
- **Linked Rules:** `[RULE-BK01-0093]`

#### `FR-BK01-055` — Mahadwara Exalted 9-Division Zone Validator
- **Priority:** `P0`
- **Exact Inputs:** `openings.main_door.wall_side`, `openings.main_door.segment_index_1_to_9`, `openings.doors_all_four_sides_in_4th_zone`
- **Exact Deterministic Logic / Math:** Evaluate `(wall_side, segment_index_1_to_9)`: `E` in `[2, 3, 4]` (`RULE-BK01-0094`), `S == 4` (`RULE-BK01-0096`), `W` in `[4, 5]` (`RULE-BK01-0097`), `N` in `[3, 4, 5]` (`RULE-BK01-0098`) -> `IDEAL`, else `CONDITIONAL`. Emit `IDEAL` (`MEDIUM`) if `doors_all_four_sides_in_4th_zone == true` (`RULE-BK01-0099`). Attach `OQ-031` (counting direction origin).
- **Acceptance Tests:**
  - *Normal:* Given `wall_side = "S"` and `segment_index_1_to_9 = 4`, when evaluated, then emit `IDEAL` (`Brihatakshata`).
  - *Boundary/Edge:* Given `wall_side = "S"` and `segment_index_1_to_9 = 3`, when evaluated, then emit `CONDITIONAL`.
- **Linked Rules:** `[RULE-BK01-0094]`, `[RULE-BK01-0096]`, `[RULE-BK01-0097]`, `[RULE-BK01-0098]`, `[RULE-BK01-0099]`

#### `FR-BK01-056` — Wall-Center Main Door Prohibition Check
- **Priority:** `P1`
- **Exact Inputs:** `openings.main_door.is_centered_on_wall`
- **Exact Deterministic Logic / Math:** If `is_centered_on_wall == true`, emit `DEFECT` (`HIGH`), attaching `OQ-030` conflict note regarding 5th-of-9 approvals on `W` and `N`.
- **Acceptance Tests:**
  - *Normal:* Given `is_centered_on_wall = false`, when evaluated, then emit `ACCEPTABLE`.
  - *Boundary/Edge:* Given `is_centered_on_wall = true`, when evaluated, then emit `DEFECT` (`HIGH`) with `OQ-030` flag.
- **Linked Rules:** `[RULE-BK01-0095]`

#### `FR-BK01-058` — Main Door Size, Threshold, Frames, Motif, Steps & Leaf Checks
- **Priority:** `P1`
- **Exact Inputs:** `openings.main_door.area`, `openings.other_doors_max_area`, `openings.main_door.decoration_motif`, `openings.main_door.decoration_height_inches`, `openings.doors[].has_threshold`, `openings.main_door.shaka_frame_count`, `openings.main_door.has_steps`, `openings.main_door.leaf_count`, `openings.main_door.right_leaf_width_angula`, `openings.main_door.left_leaf_width_angula`
- **Exact Deterministic Logic / Math:** Check `area >= other_doors_max_area` (`RULE-BK01-0100`); motif approved & height `< 18 in` (`RULE-BK01-0102`); all doors have threshold (`RULE-BK01-0103`); `shaka_frame_count <= 5` (`RULE-BK01-0104`); `has_steps == true` (`RULE-BK01-0106`); `leaf_count == 2` with `right_leaf - left_leaf IN {1, 2, 3}` angulas (single leaf `ACCEPTABLE`, `RULE-BK01-0107`).
- **Acceptance Tests:**
  - *Normal:* Given largest main door, `shaka_frame_count = 5`, `has_threshold = true`, `has_steps = true`, `leaf_count = 2`, `right_leaf_width_angula = 26`, `left_leaf_width_angula = 24`, when evaluated, then all checks emit `IDEAL`.
  - *Boundary/Edge:* Given `shaka_frame_count = 6` and `decoration_height_inches = 19`, when evaluated, then emit `DEFECT` (`RULE-BK01-0104`, `RULE-BK01-0102`).
- **Linked Rules:** `[RULE-BK01-0100]`, `[RULE-BK01-0102]`, `[RULE-BK01-0103]`, `[RULE-BK01-0104]`, `[RULE-BK01-0106]`, `[RULE-BK01-0107]`

#### `FR-BK01-059` — Samarangana Sutradhara Centered Main Door Escalation
- **Priority:** `P1`
- **Exact Inputs:** `openings.main_door.is_centered_on_wall`
- **Exact Deterministic Logic / Math:** When `is_centered_on_wall == true`, emit `DEFECT` (`CRITICAL`, `RULE-BK01-0105`) citing Samarangana Sutradhara alongside `OQ-030`.
- **Acceptance Tests:**
  - *Normal:* Given `is_centered_on_wall = false`, when evaluated, then emit `ACCEPTABLE`.
  - *Boundary/Edge:* Given `is_centered_on_wall = true`, when evaluated, then emit `DEFECT` (`CRITICAL`).
- **Linked Rules:** `[RULE-BK01-0105]`

#### `FR-BK01-060` — Master Bedroom Layout, Bed, Safe, Door & Fixtures
- **Priority:** `P1`
- **Exact Inputs:** `fixtures.bed.room_type`, `fixtures.bed.zone_in_room`, `fixtures.bed.touches_wall`, `fixtures.bed.head_direction`, `fixtures.safe.zone_in_room`, `fixtures.safe.facing_open_direction`, `fixtures.wardrobe.zone_in_room`, `openings.master_bedroom_door.wall_side`, `fixtures.dressing_table.zone_in_room`, `rooms.attached_toilet.zone_in_room`
- **Exact Deterministic Logic / Math:** Verify bed in `SW` detached from wall with head `S` (`RULE-BK01-0108`); safe in `SW` opening `N` and wardrobe in `NW` (`RULE-BK01-0109`); door on `N` or `E` (`RULE-BK01-0110`); dressing table in `E` or `N` and attached toilet in `NW` or `SE` (`RULE-BK01-0111`).
- **Acceptance Tests:**
  - *Normal:* Given bed `SW`/detached/head `S`, safe `SW`/open `N`, wardrobe `NW`, door `E`, dressing table `N`, attached toilet `NW`, when evaluated, then all four emit `IDEAL`.
  - *Boundary/Edge:* Given bed `head_direction = "N"` and safe opening `S`, when evaluated, then emit `CONDITIONAL` / `DEFECT`.
- **Linked Rules:** `[RULE-BK01-0108]`, `[RULE-BK01-0109]`, `[RULE-BK01-0110]`, `[RULE-BK01-0111]`

#### `FR-BK01-061` — Bathroom Slope, Windows, Geyser, Fixtures & SW Door Ban
- **Priority:** `P1`
- **Exact Inputs:** `bathrooms.window_wall`, `bathrooms.floor_slope_direction`, `bathrooms.geyser_zone`, `bathrooms.mirror_wall`, `bathrooms.tap_shower_zone`, `bathrooms.drain_direction`, `bathrooms.bathtub_side`, `bathrooms.bathtub_head_direction`, `bathrooms.washing_stone_zone`, `bathrooms.floor_material`, `bathrooms.door_zone`
- **Exact Deterministic Logic / Math:** Check East window & `N`/`E`/`NE` floor slope (`RULE-BK01-0112`); geyser in `SE` (`RULE-BK01-0113`); mirror `E`/`N`, taps `N`, drain `NE`, tub `W` head `S`, washing stone `NW`, stone flooring (`RULE-BK01-0114`); emit `DEFECT` (`MEDIUM`) if `door_zone == "SW"` (`RULE-BK01-0115`).
- **Acceptance Tests:**
  - *Normal:* Given window `E`, slope `NE`, geyser `SE`, mirror `N`, taps `N`, drain `NE`, tub `W`/head `S`, stone floor, door `E`, when evaluated, then all pass (`IDEAL` / `ACCEPTABLE`).
  - *Boundary/Edge:* Given `door_zone = "SW"`, when evaluated, then emit `DEFECT` (`MEDIUM`, `RULE-BK01-0115`).
- **Linked Rules:** `[RULE-BK01-0112]`, `[RULE-BK01-0113]`, `[RULE-BK01-0114]`, `[RULE-BK01-0115]`

#### `FR-BK01-062` — Children's / Study Room Placement & Ergonomics
- **Priority:** `P1`
- **Exact Inputs:** `rooms.items[].type`, `rooms.items[].zone`, `children_room.bed_zone`, `children_room.bed_touches_wall`, `children_room.bed_head_direction`, `children_room.desk_zone`, `children_room.study_facing_direction`, `children_room.door_wall`
- **Exact Deterministic Logic / Math:** Accept room zone in `["W", "N"]` (`RULE-BK01-0116`); verify bed `SW` detached head `W`, desk `E`/`N` facing `E`, door `E`/`N` (`RULE-BK01-0117`).
- **Acceptance Tests:**
  - *Normal:* Given `CHILDREN_ROOM` in `W`, bed `SW`/detached/head `W`, desk `E` facing `E`, door `N`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `CHILDREN_ROOM` in `SW` and `study_facing_direction = "S"`, when evaluated, then emit `CONDITIONAL`.
- **Linked Rules:** `[RULE-BK01-0116]`, `[RULE-BK01-0117]`

#### `FR-BK01-063` — Guest Room Placement, Child Exclusion & Fixtures
- **Priority:** `P1`
- **Exact Inputs:** `rooms.items[].type`, `rooms.items[].zone`, `rooms.items[].primary_occupant_is_child`, `guest_room.bed_zone`, `guest_room.bed_touches_wall`, `guest_room.bed_head_direction`, `guest_room.table_wall`
- **Exact Deterministic Logic / Math:** `GUEST_ROOM`/`NEWLYWEDS_ROOM` in `NW` -> `IDEAL`; emit `DEFECT` (`MEDIUM`) if `zone == "NW"` and `primary_occupant_is_child == true` (`RULE-BK01-0119`). Verify bed `SW` detached head `S`, table `E` (`RULE-BK01-0120`).
- **Acceptance Tests:**
  - *Normal:* Given `GUEST_ROOM` in `NW` with `primary_occupant_is_child = false`, bed `SW`/detached/head `S`, table `E`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `zone = "NW"` and `primary_occupant_is_child = true`, when evaluated, then emit `DEFECT` (`MEDIUM`, `RULE-BK01-0119`).
- **Linked Rules:** `[RULE-BK01-0119]`, `[RULE-BK01-0120]`

#### `FR-BK01-064` — Kitchen Zone & Internal Layout Validator
- **Priority:** `P0`
- **Exact Inputs:** `rooms.items[].type`, `rooms.items[].zone`, `kitchen.platform_wall`, `kitchen.platform_touches_e_or_s_wall`, `kitchen.stove_zone`, `kitchen.cook_facing_direction`, `kitchen.sink_zone`, `kitchen.drinking_water_zone`, `kitchen.large_window_wall`, `kitchen.small_window_wall`, `kitchen.exhaust_fan_wall`, `kitchen.door_sub_zone`, `kitchen.loft_walls`, `kitchen.mirror_wall`, `kitchen.cleaning_materials_zone`, `kitchen.heavy_grain_stock_zone`
- **Exact Deterministic Logic / Math:** Kitchen `SE` -> `IDEAL`, `NW` -> `ACCEPTABLE`, any other zone -> `DEFECT` (`CRITICAL`, `RULE-BK01-0121`). Check internal fixture rules (`RULE-BK01-0122`).
- **Acceptance Tests:**
  - *Normal:* Given `KITCHEN` in `SE`, platform `E`/detached, stove `SE` facing `E`, sink/water `NE`, door `N_OF_NE`, lofts `["S","W"]`, mirror `E`, brooms `NW`, grain `SW`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `KITCHEN` in `NE`, when evaluated, then emit `DEFECT` (`CRITICAL`, `RULE-BK01-0121`).
- **Linked Rules:** `[RULE-BK01-0121]`, `[RULE-BK01-0122]`

#### `FR-BK01-065` — Dining Room Pairing & Interior Fixtures
- **Priority:** `P1`
- **Exact Inputs:** `rooms.items[].type`, `rooms.items[].zone`, `kitchen.room_zone`, `dining.table_shape`, `dining.table_touches_wall`, `dining.head_seat_sub_zone`, `dining.fridge_zone`, `dining.wash_basin_zone`, `dining.drain_direction`, `dining.mirror_wall`
- **Exact Deterministic Logic / Math:** `E` paired with `SE` kitchen or `W` paired with `NW` kitchen -> `IDEAL` (`RULE-BK01-0124`, flag `OQ-034`). Emit `DEFECT` for `EGG`/`OVAL`/`IRREGULAR` dining table; verify `RECTANGLE`, detached, head seat `S_OF_SW`/`W_OF_SW`, fridge `SE`, basin `N`/`E` draining `NE`, mirror `E`/`N` (`RULE-BK01-0125`).
- **Acceptance Tests:**
  - *Normal:* Given `kitchen.room_zone = "SE"`, `DINING` in `E`, rectangular detached table, fridge `SE`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `dining.table_shape = "EGG"`, when evaluated, then emit `DEFECT` (`MEDIUM`, `RULE-BK01-0125`).
- **Linked Rules:** `[RULE-BK01-0124]`, `[RULE-BK01-0125]`

#### `FR-BK01-068` — Dining Wall Painting Theme Check
- **Priority:** `P2`
- **Exact Inputs:** `dining.wall_painting_subjects`
- **Exact Deterministic Logic / Math:** If `wall_painting_subjects` contains `WILD_ANIMALS`, emit `DEFECT` (`LOW`); if subset of `["RISING_SUN", "NATURE_CALM"]`, emit `IDEAL`.
- **Acceptance Tests:**
  - *Normal:* Given `wall_painting_subjects = ["RISING_SUN", "NATURE_CALM"]`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `wall_painting_subjects = ["WILD_ANIMALS"]`, when evaluated, then emit `DEFECT` (`LOW`).
- **Linked Rules:** `[RULE-BK01-0127]`

#### `FR-BK01-069` — Living Room Placement, Konasutra Clearance & Fixtures
- **Priority:** `P0`
- **Exact Inputs:** `rooms.items[].type`, `rooms.items[].zone`, `living_room.inner_wall_on_konasutra`, `living_room.door_sub_zone`, `living_room.spacious_on_right_at_entry`, `living_room.heavy_furniture_zones`, `living_room.light_furniture_zones`, `living_room.master_seat_zone`, `living_room.master_seat_facing`, `living_room.mirror_and_scenery_walls`, `living_room.heavy_plants_zones`, `living_room.deity_photo_zone`, `living_room.center_has_heavy_loads`
- **Exact Deterministic Logic / Math:** Require zone in `["N","E","NE"]` and `inner_wall_on_konasutra == false` (`RULE-BK01-0128`). Verify `RULE-BK01-0129` fixture zones and `center_has_heavy_loads == false` (`DEFECT` if true).
- **Acceptance Tests:**
  - *Normal:* Given `LIVING_ROOM` in `NE`, `inner_wall_on_konasutra = false`, `center_has_heavy_loads = false`, `master_seat_zone = "SW"`, `master_seat_facing = "E"`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `inner_wall_on_konasutra = true` or `center_has_heavy_loads = true`, when evaluated, then emit `DEFECT`.
- **Linked Rules:** `[RULE-BK01-0128]`, `[RULE-BK01-0129]`

#### `FR-BK01-070` — Prayer Room Placement, Bedroom Ban & Internal Fixtures
- **Priority:** `P0`
- **Exact Inputs:** `rooms.items[].type`, `rooms.items[].zone`, `pooja.inside_bedroom`, `pooja.inside_kitchen`, `pooja.sub_zone_in_kitchen`, `pooja.deity_facing_direction`, `plot.is_very_big_plot`, `pooja.deity_wall`, `pooja.worshipper_facing`, `pooja.roof_shape`, `pooja.has_east_window_above_deity`, `pooja.cupboard_walls`, `pooja.has_deceased_photos`, `pooja.has_unmaintained_sacred_relics`, `pooja.is_clean`
- **Exact Deterministic Logic / Math:** If `inside_bedroom == true`, emit `DEFECT` (`CRITICAL`, `RULE-BK01-0131`). Allow kitchen `NE` deity facing `W` (`ACCEPTABLE`), `CENTER` on very big plots (`OQ-035`), and `NE`/`E`/`N` on normal houses (`IDEAL`). Check `RULE-BK01-0132` fixtures, cleanliness, and prohibited items.
- **Acceptance Tests:**
  - *Normal:* Given `POOJA` in `NE`, `deity_wall = "E"`, `worshipper_facing = "E"`, `roof_shape = "PYRAMID"`, `has_east_window_above_deity = true`, `cupboard_walls = ["S","W"]`, `has_deceased_photos = false`, `is_clean = true`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `pooja.inside_bedroom = true`, when evaluated, then emit `DEFECT` (`CRITICAL`, `RULE-BK01-0131`).
- **Linked Rules:** `[RULE-BK01-0131]`, `[RULE-BK01-0132]`

#### `FR-BK01-072` — Store Room Internal Fixture & Window Layout
- **Priority:** `P2`
- **Exact Inputs:** `store_room.loft_walls`, `store_room.oils_dairy_zone`, `store_room.heavy_provisions_zone`, `store_room.daily_grains_zone`, `store_room.north_window_area`, `store_room.west_window_area`
- **Exact Deterministic Logic / Math:** Check lofts `["S","W"]`, oils/dairy `SE`, heavy provisions `SW`, daily grains `NW`, and `north_window_area > west_window_area`.
- **Acceptance Tests:**
  - *Normal:* Given all zones matching and `north_window_area = 6 > west_window_area = 3`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `north_window_area = 3 == west_window_area = 3`, when evaluated, then emit `CONDITIONAL`.
- **Linked Rules:** `[RULE-BK01-0134]`

#### `FR-BK01-073` — Toilet Zone & Prohibited Sector Validator
- **Priority:** `P0`
- **Exact Inputs:** `rooms.items[].type`, `rooms.items[].zone`, `toilets.detached_from_main_building`, `toilets.north_window_area`, `toilets.west_window_area`, `toilets.seat_axis`, `toilets.mirror_walls`
- **Exact Deterministic Logic / Math:** `TOILET` in `["NE","SW","CENTER"]` -> `DEFECT` (`CRITICAL`); `NW` -> `IDEAL`; `SE` -> `ACCEPTABLE` (`RULE-BK01-0135`). Verify `north_window_area > west_window_area`, `seat_axis == "N_S"`, and `mirror_walls` subset of `["N","E"]` (`RULE-BK01-0136`).
- **Acceptance Tests:**
  - *Normal:* Given `TOILET` in `NW`, detached, `seat_axis = "N_S"`, `north_window_area = 4 > west_window_area = 2`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `TOILET` in `NE`, when evaluated, then emit `DEFECT` (`CRITICAL`, `RULE-BK01-0135`).
- **Linked Rules:** `[RULE-BK01-0135]`, `[RULE-BK01-0136]`

#### `FR-BK01-074` — SE Bedroom Ban & Universal Room Rules
- **Priority:** `P0`
- **Exact Inputs:** `rooms.items[].type`, `rooms.items[].zone`, `rooms.general.bed_in_center`, `rooms.general.door_zone`, `rooms.general.sleep_head_direction`, `rooms.general.bed_under_beam`, `rooms.general.storage_walls`
- **Exact Deterministic Logic / Math:** Emit `DEFECT` (`HIGH`) for `BEDROOM` or `MASTER_BEDROOM` in `SE` (`RULE-BK01-0138`). Emit `DEFECT` (`HIGH`) for `bed_in_center == true`, `door_zone == "SW"`, `sleep_head_direction == "N"`, or `bed_under_beam == true`; emit `IDEAL` when `storage_walls` subset of `["S","W"]` (`RULE-BK01-0139`, note `OQ-036`).
- **Acceptance Tests:**
  - *Normal:* Given `BEDROOM` in `S`, `bed_in_center = false`, `door_zone = "E"`, `sleep_head_direction = "S"`, `bed_under_beam = false`, `storage_walls = ["S","W"]`, when evaluated, then pass (`IDEAL` / `ACCEPTABLE`).
  - *Boundary/Edge:* Given `sleep_head_direction = "N"` or `BEDROOM` in `SE`, when evaluated, then emit `DEFECT` (`HIGH`).
- **Linked Rules:** `[RULE-BK01-0138]`, `[RULE-BK01-0139]`

#### `FR-BK01-076` — Septic Tank & Parking Portico Validator
- **Priority:** `P0`
- **Exact Inputs:** `fixtures.septic_tank.zone`, `fixtures.septic_tank.touches_compound_wall`, `fixtures.septic_tank.touches_foundation`, `parking.portico_zone`, `parking.car_facing_direction`, `parking.portico_roof_drop_feet`, `parking.portico_touches_main_building`
- **Exact Deterministic Logic / Math:** Septic tank: `zone == "NW"` and detached from compound walls & foundation -> `IDEAL`, else `DEFECT` (`HIGH`, `RULE-BK01-0142`). Parking portico: `NE` or `SW` -> `DEFECT` (`HIGH`); `N`/`E`, car facing `N`/`E`, `1 <= roof_drop_feet <= 2`, detached -> `IDEAL` (`RULE-BK01-0143`, `OQ-037`).
- **Acceptance Tests:**
  - *Normal:* Given septic tank `NW` detached, parking portico `E`, car facing `E`, `roof_drop_feet = 1.5`, detached, when evaluated, then both emit `IDEAL`.
  - *Boundary/Edge:* Given `parking.portico_zone = "NE"` or `septic_tank.touches_foundation = true`, when evaluated, then emit `DEFECT` (`HIGH`).
- **Linked Rules:** `[RULE-BK01-0142]`, `[RULE-BK01-0143]`

#### `FR-BK01-077` — Basement / Cellar Placement & Height Validator
- **Priority:** `P0`
- **Exact Inputs:** `basement.zone`, `basement.is_residential_use`, `basement.height`, `building.ground_floor_height`
- **Exact Deterministic Logic / Math:** `zone == "SW"` or `is_residential_use == true` -> `DEFECT` (`CRITICAL`); `zone` in `["N","E","NE"]` and `ABS(height - ground_floor_height) <= 0.01` -> `IDEAL`; otherwise `CONDITIONAL`.
- **Acceptance Tests:**
  - *Normal:* Given `basement.zone = "N"`, `is_residential_use = false`, `height = 10`, `ground_floor_height = 10`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `basement.zone = "SW"` or `is_residential_use = true`, when evaluated, then emit `DEFECT` (`CRITICAL`).
- **Linked Rules:** `[RULE-BK01-0144]`

#### `FR-BK01-078` — Staircase Direction, Rotation & Zone Validator
- **Priority:** `P0`
- **Exact Inputs:** `staircase.start_direction`, `staircase.end_direction`, `staircase.rotation_direction`, `staircase.internal_opposite_entrance`, `staircase.external_crosses_main_door`, `staircase.under_space_occupied`, `staircase.zone`, `staircase.is_lightweight`
- **Exact Deterministic Logic / Math:** Check rotation `CLOCKWISE`, start `N`/`E`, end `S`/`W`, no entrance conflict, unoccupied under-stair (`RULE-BK01-0145`). Check zone: `NE`/`CENTER` -> `DEFECT` (`CRITICAL`); `S`/`W`/`SW` -> `IDEAL`; `NW`/`SE` with `is_lightweight == true` -> `ACCEPTABLE` (`RULE-BK01-0146`).
- **Acceptance Tests:**
  - *Normal:* Given `zone = "SW"`, `start = "N"`, `end = "S"`, `rotation = "CLOCKWISE"`, entrance/under-stair flags false, when evaluated, then both emit `IDEAL`.
  - *Boundary/Edge:* Given `zone = "CENTER"` or `rotation = "ANTICLOCKWISE"`, when evaluated, then emit `DEFECT`.
- **Linked Rules:** `[RULE-BK01-0145]`, `[RULE-BK01-0146]`

#### `FR-BK01-080` — Multi-View Floor Level Authority Check
- **Priority:** `P1`
- **Exact Inputs:** `engine_config.floor_level_authority`, `building.sw_rooms_raised`, `building.floor_level_uniform`
- **Exact Deterministic Logic / Math:** Under `CLASSICAL_BK01`, require `floor_level_uniform == true` and `sw_rooms_raised == false` (`IDEAL`), else `DEFECT`. Under `MODERN_SW_RAISED`, accept `sw_rooms_raised == true` with `OQ-039` note.
- **Acceptance Tests:**
  - *Normal:* Given `floor_level_authority = "CLASSICAL_BK01"`, `floor_level_uniform = true`, `sw_rooms_raised = false`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `floor_level_authority = "CLASSICAL_BK01"`, `sw_rooms_raised = true`, when evaluated, then emit `DEFECT`.
- **Linked Rules:** `[RULE-BK01-0147]`

#### `FR-BK01-098` — Tilted-Plot 9-Grid Main-Door Projection Solver
- **Priority:** `P1`
- **Exact Inputs:** `plot.tilt_angle_deg`, `building.east_wall_segment`
- **Exact Deterministic Logic / Math:** Compute midpoint `M = (p1 + p2) / 2` of `east_wall_segment`. Construct true `N-S` axis through `M`, divide projected wall span into `9` equal segments, and intersect grid boundary lines for parts `2, 3, 4` with `east_wall_segment` to output valid main-door coordinates (`±0.01°` precision).
- **Acceptance Tests:**
  - *Normal:* Given `tilt_angle_deg = 20` and a valid `east_wall_segment`, when projected, then return a contiguous sub-segment corresponding to parts `2, 3, 4` intersecting the tilted wall.
  - *Boundary/Edge:* Given `tilt_angle_deg = 0`, when projected, then output equals the unrotated 9-division parts `2, 3, 4` along the East wall.
- **Linked Rules:** `[RULE-BK01-0180]`

#### `FR-BK01-081` — Verandah Placement & Interior Fixture Check
- **Priority:** `P2`
- **Exact Inputs:** `rooms.items[].type`, `rooms.items[].zone`, `verandah.expanse_right_gt_left_at_entry`, `verandah.mirror_walls`, `verandah.furniture_zones`, `verandah.shoe_rack_zone`, `verandah.large_window_walls`
- **Exact Deterministic Logic / Math:** Accept `VERANDAH` in `["E","N"]` (`RULE-BK01-0148`); check right expanse > left, mirrors `["E","N"]`, furniture `["S","W"]`, shoe rack `NW`, large windows `["N","E"]` (`RULE-BK01-0149`).
- **Acceptance Tests:**
  - *Normal:* Given `VERANDAH` in `E`, right expanse > left, mirror `N`, furniture `["S","W"]`, shoe rack `NW`, large windows `["N","E"]`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `verandah.shoe_rack_zone = "NE"`, when evaluated, then emit `CONDITIONAL`.
- **Linked Rules:** `[RULE-BK01-0148]`, `[RULE-BK01-0149]`

#### `FR-BK01-082` — Compound Gate Sub-Zone Validator by Facing
- **Priority:** `P0`
- **Exact Inputs:** `plot.facing_direction`, `compound_wall.gate_sub_zone`
- **Exact Deterministic Logic / Math:** Emit `DEFECT` (`CRITICAL`) when `gate_sub_zone` in `["S_OF_SW","W_OF_SW","N_OF_NW","E_OF_SE"]`. Emit `IDEAL` when `(facing, gate_sub_zone)` matches `{N: N_OF_NE, E: E_OF_NE, W: W_OF_NW, S: S_OF_SE}`.
- **Acceptance Tests:**
  - *Normal:* Given `facing_direction = "S"` and `gate_sub_zone = "S_OF_SE"`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `facing_direction = "W"` and `gate_sub_zone = "W_OF_SW"`, when evaluated, then emit `DEFECT` (`CRITICAL`).
- **Linked Rules:** `[RULE-BK01-0150]`

#### `FR-BK01-085` — Landscaping, Thorny Plants & Door-Tree Screening
- **Priority:** `P1`
- **Exact Inputs:** `landscaping.heavy_trees_zones`, `landscaping.herbal_plants_zone`, `landscaping.has_thorny_plants_indoors`, `landscaping.tree_in_front_of_main_door`, `landscaping.tree_roots_reach_foundation`
- **Exact Deterministic Logic / Math:** Emit `DEFECT` (`MEDIUM`) if `has_thorny_plants_indoors == true`, `tree_in_front_of_main_door == true`, or `tree_roots_reach_foundation == true`. Emit `IDEAL` when `heavy_trees_zones` subset of `["S","W"]` and `herbal_plants_zone == "NE"`.
- **Acceptance Tests:**
  - *Normal:* Given heavy trees `["S","W"]`, herbs `"NE"`, zero indoor thorns, no door tree, no root risk, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `tree_in_front_of_main_door = true`, when evaluated, then emit `DEFECT` (`MEDIUM`).
- **Linked Rules:** `[RULE-BK01-0151]`

#### `FR-BK01-086` — Mezzanine, Interior Doors, Seating/NE Loads & Terraces
- **Priority:** `P0`
- **Exact Inputs:** `rooms.items[].type`, `rooms.items[].zone`, `rooms.items[].door_sub_zone`, `rooms.general.ne_corner_has_loads`, `rooms.general.guest_seating_zone`, `rooms.general.master_seating_zone`, `rooms.general.master_seating_facing`, `rooms.general.adult_sleep_head`, `rooms.general.child_sleep_head`, `building.terrace_zones`, `building.partial_upper_floor_zone`
- **Exact Deterministic Logic / Math:** Mezzanine `S`/`W` -> `IDEAL`, else `DEFECT` (`RULE-BK01-0152`). Interior doors `E_OF_NE`/`N_OF_NE` -> `IDEAL`, `S_OF_SE`/`W_OF_NW` -> `ACCEPTABLE`, `S_OF_SW`/`W_OF_SW`/`N_OF_NW`/`E_OF_SE` -> `DEFECT` (`RULE-BK01-0153`). Emit `DEFECT` (`CRITICAL`) for `ne_corner_has_loads == true` (`RULE-BK01-0155`) and for `partial_upper_floor_zone` in `["NE","SE"]` (`RULE-BK01-0157`).
- **Acceptance Tests:**
  - *Normal:* Given mezzanine `W`, door `E_OF_NE`, `ne_corner_has_loads = false`, terrace `["N","E"]`, `partial_upper_floor_zone = "SW"`, when evaluated, then all emit `IDEAL`.
  - *Boundary/Edge:* Given `partial_upper_floor_zone = "NE"` or `ne_corner_has_loads = true`, when evaluated, then emit `DEFECT` (`CRITICAL`).
- **Linked Rules:** `[RULE-BK01-0152]`, `[RULE-BK01-0153]`, `[RULE-BK01-0155]`, `[RULE-BK01-0157]`

#### `FR-BK01-089` — Shared Well Between Two Plots Check
- **Priority:** `P1`
- **Exact Inputs:** `fixtures.well.is_shared_between_plots`, `fixtures.well.in_ne_of_both_plots`
- **Exact Deterministic Logic / Math:** If `is_shared_between_plots == true` and `in_ne_of_both_plots == false`, emit `DEFECT` (`MEDIUM`); if both `true`, emit `CONDITIONAL` (Fig C1.06 exception); otherwise `ACCEPTABLE`.
- **Acceptance Tests:**
  - *Normal:* Given `is_shared_between_plots = false`, when evaluated, then emit `ACCEPTABLE`.
  - *Boundary/Edge:* Given `is_shared_between_plots = true` and `in_ne_of_both_plots = false`, when evaluated, then emit `DEFECT` (`MEDIUM`).
- **Linked Rules:** `[RULE-BK01-0159]`

#### `FR-BK01-090` — Apartment Selection Priority & Interior Strengthening Evaluator
- **Priority:** `P0`
- **Exact Inputs:** `apartment.master_bedroom_zone`, `apartment.kitchen_zone`, `apartment.entry_sub_zone`, `apartment.openings_n_e_gt_s_w`, `apartment.furniture_clears_n_e_and_brahmasthana`, `apartment.n_e_wall_art_themes`, `apartment.has_negative_wall_art`
- **Exact Deterministic Logic / Math:** Evaluate ordered checklist (`RULE-BK01-0161`): P1 `master_bedroom_zone == "SW"`, P2 `kitchen_zone` in `["SE","NW"]`, P3 `entry_sub_zone == "E_OF_NE"`, P4 `openings_n_e_gt_s_w == true`. Evaluate interior clearance and artwork (`RULE-BK01-0162`): emit `DEFECT` if `has_negative_wall_art == true` or N/E/Brahmasthana obstructed.
- **Acceptance Tests:**
  - *Normal:* Given all 4 priority checks true, furniture clear, `has_negative_wall_art = false`, `n_e_wall_art_themes = ["DISTANT_SEAS"]`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `has_negative_wall_art = true`, when evaluated, then emit `DEFECT` (`RULE-BK01-0162`).
- **Linked Rules:** `[RULE-BK01-0161]`, `[RULE-BK01-0162]`

#### `FR-BK01-091` — Landscaping Garden, Spacing, Rock Garden & Planting Nakshatras
- **Priority:** `P2`
- **Exact Inputs:** `landscaping.garden_zone`, `landscaping.sapling_spacing_feet`, `calendar.nakshatra`, `landscaping.rock_garden_zone`, `landscaping.heavy_trees_zones`, `landscaping.herbal_plants_zone`, `landscaping.trees_protected_with_walls`
- **Exact Deterministic Logic / Math:** Check garden `NW`, spacing `6.0 ft ± 0.5 ft` (`4 cubits`), and 14 planting nakshatras (`RULE-BK01-0163`, `OQ-042`). Check rock garden `SW`, heavy trees `SW`/`S`/`W`, herbs `NE`, and tree protection walls (`RULE-BK01-0164`).
- **Acceptance Tests:**
  - *Normal:* Given `garden_zone = "NW"`, `sapling_spacing_feet = 6.0`, `nakshatra = "ROHINI"`, `rock_garden_zone = "SW"`, `trees_protected_with_walls = true`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `sapling_spacing_feet = 2.0`, when evaluated, then emit `CONDITIONAL`.
- **Linked Rules:** `[RULE-BK01-0163]`, `[RULE-BK01-0164]`

#### `FR-BK01-094` — Mirror Geometry & Wall Placement Validator
- **Priority:** `P2`
- **Exact Inputs:** `fixtures.mirrors[].shape`, `fixtures.mirrors[].wall_side`
- **Exact Deterministic Logic / Math:** If `mirror.shape` in `["SQUARE","RECTANGLE"]` and `mirror.wall_side` in `["E","N"]`, emit `IDEAL`, else `CONDITIONAL` (attach `OQ-043` for OCR `'l2b'`).
- **Acceptance Tests:**
  - *Normal:* Given `shape = "RECTANGLE"`, `wall_side = "N"`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `shape = "CIRCLE"`, `wall_side = "S"`, when evaluated, then emit `CONDITIONAL`.
- **Linked Rules:** `[RULE-BK01-0170]`

#### `FR-BK01-095` — Partial Rental Owner Retention Zone Check
- **Priority:** `P1`
- **Exact Inputs:** `occupancy.is_partially_rented`, `occupancy.owner_retained_zone`
- **Exact Deterministic Logic / Math:** When `is_partially_rented == true`, `owner_retained_zone == "SW"` -> `IDEAL`, `"NW"` -> `DEFECT` (`HIGH`), other zones -> `CONDITIONAL`.
- **Acceptance Tests:**
  - *Normal:* Given `is_partially_rented = true`, `owner_retained_zone = "SW"`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `is_partially_rented = true`, `owner_retained_zone = "NW"`, when evaluated, then emit `DEFECT` (`HIGH`).
- **Linked Rules:** `[RULE-BK01-0171]`

#### `FR-BK01-096` — Hill Station Site Evaluation
- **Priority:** `P1`
- **Exact Inputs:** `surroundings.terrain_type`, `surroundings.hill_mound_heavy_trees_side`, `plot.slope_direction`, `surroundings.stream_or_river_side`
- **Exact Deterministic Logic / Math:** When `terrain_type == "HILL_STATION"`, require `hill_mound_heavy_trees_side` subset of `["S","W","SW"]`, `slope_direction` in `["N","E","NE"]`, and `stream_or_river_side` in `["N","E","NE","NONE"]` (`IDEAL`), else `DEFECT`.
- **Acceptance Tests:**
  - *Normal:* Given `terrain_type = "HILL_STATION"`, hills `["S","W"]`, slope `"NE"`, river `"N"`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given hills `["NE"]`, slope `"S"`, when evaluated, then emit `DEFECT`.
- **Linked Rules:** `[RULE-BK01-0172]`

#### `FR-BK01-100` — Road-Level Compound & Plinth Elevation Check
- **Priority:** `P0`
- **Exact Inputs:** `plot.compound_floor_above_road_feet`, `building.plinth_above_compound_feet`
- **Exact Deterministic Logic / Math:** Require `compound_floor_above_road_feet >= 2.0` and `plinth_above_compound_feet >= 2.0` (`IDEAL`), else emit `DEFECT` (`HIGH`).
- **Acceptance Tests:**
  - *Normal:* Given `compound_floor_above_road_feet = 2.0` and `plinth_above_compound_feet = 2.5`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `compound_floor_above_road_feet = 0.5`, when evaluated, then emit `DEFECT` (`HIGH`).
- **Linked Rules:** `[RULE-BK01-0173]`

#### `FR-BK01-101` — Modern 8-Subzone Door Fallback, Peep-Window & Clockwise Swing
- **Priority:** `P1`
- **Exact Inputs:** `engine_config.main_door_authority`, `openings.main_door.sub_zone`, `openings.main_door.has_side_viewing_window`, `openings.main_door.swing_direction_from_inside`, `openings.doors[].swing_direction_from_inside`
- **Exact Deterministic Logic / Math:** Under `MODERN_8_SUBZONE`, `N_OF_NE`/`E_OF_NE`/`S_OF_SE`/`W_OF_NW` -> `IDEAL`, `E_OF_SE`/`W_OF_SW`/`S_OF_SW`/`N_OF_NW` -> `DEFECT` (`HIGH`, `RULE-BK01-0174`). Check `has_side_viewing_window == true` (`RULE-BK01-0175`) and `swing_direction_from_inside == "LEFT_CLOCKWISE"` (`RULE-BK01-0177`).
- **Acceptance Tests:**
  - *Normal:* Given `MODERN_8_SUBZONE`, `sub_zone = "E_OF_NE"`, `has_side_viewing_window = true`, `swing_direction_from_inside = "LEFT_CLOCKWISE"`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `sub_zone = "E_OF_SE"` or `swing_direction_from_inside = "RIGHT_ANTICLOCKWISE"`, when evaluated, then emit `DEFECT`.
- **Linked Rules:** `[RULE-BK01-0174]`, `[RULE-BK01-0175]`, `[RULE-BK01-0177]`

#### `FR-BK01-102` — NE Portico Pillar Ban & Cantilever Check
- **Priority:** `P1`
- **Exact Inputs:** `parking.portico_has_ne_pillar`, `parking.portico_touches_compound_wall`, `parking.portico_is_cantilever`
- **Exact Deterministic Logic / Math:** Emit `DEFECT` (`HIGH`) if `portico_has_ne_pillar == true`. Emit `IDEAL` if `portico_is_cantilever == true` and `portico_touches_compound_wall == false`.
- **Acceptance Tests:**
  - *Normal:* Given `portico_has_ne_pillar = false`, `portico_is_cantilever = true`, `portico_touches_compound_wall = false`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `portico_has_ne_pillar = true`, when evaluated, then emit `DEFECT` (`HIGH`).
- **Linked Rules:** `[RULE-BK01-0176]`

#### `FR-BK01-103` — Master Seating Sub-Zone & Drawing Room Artwork / Deceased Photos
- **Priority:** `P2`
- **Exact Inputs:** `rooms.general.master_seating_sub_zone`, `rooms.general.family_seating_facing`, `drawing_room.n_e_art_subjects`, `drawing_room.has_prohibited_art`, `drawing_room.deceased_photos_wall`
- **Exact Deterministic Logic / Math:** Master seating in `["S_OF_SW","W_OF_SW"]` and family facing `["E","N"]` -> `IDEAL` (`RULE-BK01-0178`). Deceased photos on `S` (or `NONE`), serene N/E art, zero prohibited art -> `IDEAL`; `has_prohibited_art == true` -> `DEFECT` (`LOW`, `RULE-BK01-0179`).
- **Acceptance Tests:**
  - *Normal:* Given `master_seating_sub_zone = "W_OF_SW"`, `family_seating_facing = "N"`, `deceased_photos_wall = "S"`, `has_prohibited_art = false`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `has_prohibited_art = true`, when evaluated, then emit `DEFECT` (`LOW`).
- **Linked Rules:** `[RULE-BK01-0178]`, `[RULE-BK01-0179]`

#### `FR-BK01-105` — Classical Verandah House Typology & Entrance Side Check
- **Priority:** `P2`
- **Exact Inputs:** `building.verandah_typology`, `openings.door_sides`
- **Exact Deterministic Logic / Math:** Validate permitted door sides: `SARVATOBHADRA` requires `{'N','E','S','W'}`; `NANDYAVARTA` requires `{'N','E','S'}` (`OQ-045` attached); `VARDHAMANA` forbids `'S'`; `SWASTIKA` requires `{'E'}`; `RUCHAKA` forbids `'N'`. Output typology rank `SARVATOBHADRA/NANDYAVARTA/VARDHAMANA > SWASTIKA/RUCHAKA`.
- **Acceptance Tests:**
  - *Normal:* Given `verandah_typology = "VARDHAMANA"`, `door_sides = ["N","E","W"]`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `verandah_typology = "RUCHAKA"`, `door_sides = ["N","E","S"]`, when evaluated, then emit `DEFECT`.
- **Linked Rules:** `[RULE-BK01-0183]`, `[RULE-BK01-0184]`

#### `FR-BK01-106` — Summary Nine-Zone Room Arrangement Cross-Check (Fig D 1.12)
- **Priority:** `P1`
- **Exact Inputs:** `rooms.items[].type`, `rooms.items[].zone`
- **Exact Deterministic Logic / Math:** Compare room zones against Fig D 1.12: `DINING->S` (`OQ-034`), `TREASURY->N`, `KITCHEN->SE`, `GRANARY->NW`, `POOJA/WELL->NE`, `BATH->E`, `MASTER_BEDROOM->SW`, `CHILDREN_ROOM->W`, `HALL->CENTER`.
- **Acceptance Tests:**
  - *Normal:* Given `type = "GRANARY"`, `zone = "NW"`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `type = "DINING"`, `zone = "S"`, when evaluated, then emit `IDEAL` and attach `OQ-034`.
- **Linked Rules:** `[RULE-BK01-0185]`

#### `FR-BK01-107` — Auspicious Main-Entrance Mandala Square Check (Fig D 1.13)
- **Priority:** `P1`
- **Exact Inputs:** `openings.main_door.mandala_square`
- **Exact Deterministic Logic / Math:** Emit `IDEAL` when `mandala_square` is in `["RAKSHASA","PUSHPADANTA","BHALLATA","MAHENDRA"]`; else `CONDITIONAL`. Attach `OQ-044` noting naming mismatch against Ch.16.
- **Acceptance Tests:**
  - *Normal:* Given `mandala_square = "MAHENDRA"`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `mandala_square = "OTHER"`, when evaluated, then emit `CONDITIONAL` with `OQ-044`.
- **Linked Rules:** `[RULE-BK01-0186]`

#### `FR-BK01-109` — Small-Plot Asymmetric Setback Check (20 ft x 30 ft)
- **Priority:** `P2`
- **Exact Inputs:** `plot.length`, `plot.width`, `building.setback_east`, `building.setback_north`, `building.setback_west`, `building.setback_south`
- **Exact Deterministic Logic / Math:** When `plot.length * plot.width <= 600` (sq.ft), emit `ACCEPTABLE` if setbacks meet `E>=3, N>=3, W>=2, S>=2` or are all `0` (full-plot allowance); else `CONDITIONAL`.
- **Acceptance Tests:**
  - *Normal:* Given `length=30, width=20, setback_east=3, setback_north=3, setback_west=2, setback_south=2`, when evaluated, then emit `ACCEPTABLE`.
  - *Boundary/Edge:* Given `length=30, width=20, setback_east=1, setback_north=1, setback_west=2, setback_south=2`, when evaluated, then emit `CONDITIONAL`.
- **Linked Rules:** `[RULE-BK01-0188]`

#### `FR-BK01-110` — Brahmasthana Beam/Pillar Ban & Lounge Allowance (81-Cell Plan)
- **Priority:** `P0`
- **Exact Inputs:** `mandala.grid_size`, `brahmasthana.has_beams_or_pillars`, `brahmasthana.usage`
- **Exact Deterministic Logic / Math:** Emit `DEFECT` (`CRITICAL`) if `has_beams_or_pillars == true` inside the central 9 cells of the `9x9` grid; emit `IDEAL` when `grid_size == 9`, `has_beams_or_pillars == false`, and `usage` is in `["OPEN","COURTYARD","LOUNGE"]`.
- **Acceptance Tests:**
  - *Normal:* Given `grid_size=9, has_beams_or_pillars=false, usage="LOUNGE"`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `grid_size=9, has_beams_or_pillars=true, usage="LOUNGE"`, when evaluated, then emit `DEFECT` (`CRITICAL`).
- **Linked Rules:** `[RULE-BK01-0189]`

#### `FR-BK01-111` — East-Facing Plan Entry & Cross-Ventilation Exit Grid Check
- **Priority:** `P1`
- **Exact Inputs:** `openings.main_door.wall_side`, `openings.main_door.reference_corner`, `openings.main_door.segment_index_1_to_9`, `openings.exit_door.wall_side`, `openings.exit_door.reference_corner`, `openings.exit_door.segment_index_1_to_9`
- **Exact Deterministic Logic / Math:** For an East-facing `81`-cell plan, emit `IDEAL` when main door is on `E`, counted from `N`, in `[3, 4]` and exit door is on `N`, counted from `W`, at `4`; else `CONDITIONAL`.
- **Acceptance Tests:**
  - *Normal:* Given `main_door={E, N, 3}` and `exit_door={N, W, 4}`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `main_door={E, N, 6}` and `exit_door={N, W, 4}`, when evaluated, then emit `CONDITIONAL`.
- **Linked Rules:** `[RULE-BK01-0190]`

#### `FR-BK01-112` — Per-Side 1/9 Paisacha Setback & Center Skylight Check
- **Priority:** `P1`
- **Exact Inputs:** `plot.length`, `plot.width`, `building.setback_north`, `building.setback_south`, `building.setback_east`, `building.setback_west`, `mandala.paisacha_free_all_round`, `brahmasthana.has_skylight`
- **Exact Deterministic Logic / Math:** Check per-side `1/9` open setback: `MIN(setback_east, setback_west) >= plot.width / 9.0` and `MIN(setback_north, setback_south) >= plot.length / 9.0` (`RULE-BK01-0193`, resolving `OQ-027`); verify 40'x60' `Paisacha` example (`N/S >= 6.5 ft`, `E/W >= 5'5"`) and `paisacha_free_all_round == true` (`RULE-BK01-0191`). Permit `brahmasthana.has_skylight == true`.
- **Acceptance Tests:**
  - *Normal:* Given `width=33, length=50, setback_east=3.75, setback_west=3.75, setback_north=5.56, setback_south=5.56, paisacha_free_all_round=true`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `width=33, setback_east=3.0`, when evaluated, then emit `CONDITIONAL` (below `33/9 = 3.67 ft`).
- **Linked Rules:** `[RULE-BK01-0191]`, `[RULE-BK01-0193]`

#### `FR-BK01-113` — Opposite-Wall Cross-Ventilation Exit Alignment Check
- **Priority:** `P1`
- **Exact Inputs:** `openings.main_door.wall_side`, `openings.main_door.reference_corner`, `openings.main_door.segment_index_1_to_9`, `openings.exit_door.wall_side`, `openings.exit_door.directly_opposite_main_door`
- **Exact Deterministic Logic / Math:** For the 81-cell sample plan, emit `IDEAL` when `main_door == {E, N, 4}`, `exit_door.wall_side == "W"`, and `directly_opposite_main_door == true`; else `CONDITIONAL`.
- **Acceptance Tests:**
  - *Normal:* Given `main_door={E, N, 4}`, `exit_door.wall_side="W"`, `directly_opposite_main_door=true`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `directly_opposite_main_door=false`, when evaluated, then emit `CONDITIONAL`.
- **Linked Rules:** `[RULE-BK01-0192]`

#### `FR-BK01-114` — Sample Plan NE Cellar Parking & NW Circular Stair Check
- **Priority:** `P2`
- **Exact Inputs:** `parking.in_cellar_ne`, `staircase.zone`, `staircase.shape`
- **Exact Deterministic Logic / Math:** Flag `INTERNAL_CONFLICT` (`OQ-046`) if `parking.in_cellar_ne == true` (conflicts with `RULE-BK01-0143` forbidding NE parking portico). Emit `ACCEPTABLE` for `staircase.zone == "NW"` and `shape == "CIRCULAR"` in sample plan mode.
- **Acceptance Tests:**
  - *Normal:* Given `parking.in_cellar_ne=false, staircase.zone="NW", staircase.shape="CIRCULAR"`, when evaluated, then emit `ACCEPTABLE`.
  - *Boundary/Edge:* Given `parking.in_cellar_ne=true`, when evaluated, then emit `CONDITIONAL` with `OQ-046`.
- **Linked Rules:** `[RULE-BK01-0194]`

#### `FR-BK01-115` — East-Road Sample Plan SE Parking/Stair & N_OF_NE Sump Check
- **Priority:** `P2`
- **Exact Inputs:** `parking.portico_zone`, `staircase.zone`, `fixtures.sump.sub_zone`
- **Exact Deterministic Logic / Math:** Emit `ACCEPTABLE` when `parking.portico_zone == "SE"`, `staircase.zone == "SE"`, and `fixtures.sump.sub_zone == "N_OF_NE"`; else `CONDITIONAL`.
- **Acceptance Tests:**
  - *Normal:* Given `portico_zone="SE", staircase.zone="SE", sump.sub_zone="N_OF_NE"`, when evaluated, then emit `ACCEPTABLE`.
  - *Boundary/Edge:* Given `sump.sub_zone="OTHER"`, when evaluated, then emit `CONDITIONAL`.
- **Linked Rules:** `[RULE-BK01-0195]`

#### `FR-BK01-116` — Bathroom & Toilet Ventilator vs Window Check
- **Priority:** `P2`
- **Exact Inputs:** `rooms.items[].type`, `rooms.items[].has_window`, `rooms.items[].has_ventilator`
- **Exact Deterministic Logic / Math:** For `type` in `["BATH","TOILET"]`, emit `IDEAL` when `has_window == false` and `has_ventilator == true`; else `DEFECT` (`LOW`).
- **Acceptance Tests:**
  - *Normal:* Given `type="BATH", has_window=false, has_ventilator=true`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `type="TOILET", has_window=true, has_ventilator=true`, when evaluated, then emit `DEFECT`.
- **Linked Rules:** `[RULE-BK01-0196]`

#### `FR-BK01-117` — Detached External Staircase (N-to-S, 2.5 ft) Check
- **Priority:** `P2`
- **Exact Inputs:** `staircase.is_external`, `staircase.touches_main_building`, `staircase.start_direction`, `staircase.end_direction`, `staircase.width_feet`
- **Exact Deterministic Logic / Math:** When `is_external == true`, emit `ACCEPTABLE` if `touches_main_building == false`, `start_direction == "N"`, `end_direction == "S"`, and `width_feet >= 2.5`; else `CONDITIONAL`.
- **Acceptance Tests:**
  - *Normal:* Given `is_external=true, touches_main_building=false, start="N", end="S", width_feet=2.5`, when evaluated, then emit `ACCEPTABLE`.
  - *Boundary/Edge:* Given `is_external=true, touches_main_building=true`, when evaluated, then emit `CONDITIONAL`.
- **Linked Rules:** `[RULE-BK01-0197]`

#### `FR-BK01-118` — Small-Plot Indoor Underground Sump Exception (N_OF_NE)
- **Priority:** `P1`
- **Exact Inputs:** `plot.length`, `plot.width`, `fixtures.sump.sub_zone`, `fixtures.sump.is_inside_building`
- **Exact Deterministic Logic / Math:** When `plot.length * plot.width <= 600` (sq.ft), `sump.sub_zone == "N_OF_NE"`, and `sump.is_inside_building == true`, emit `ACCEPTABLE`; else `CONDITIONAL`.
- **Acceptance Tests:**
  - *Normal:* Given `length=30, width=20, sub_zone="N_OF_NE", is_inside_building=true`, when evaluated, then emit `ACCEPTABLE`.
  - *Boundary/Edge:* Given `length=50, width=30, is_inside_building=true`, when evaluated, then emit `CONDITIONAL` (exceeds 600 sq.ft small-plot allowance).
- **Linked Rules:** `[RULE-BK01-0198]`

#### `FR-BK01-119` — North-Wall Kusumadanta Sample Plan Conflict Flag
- **Priority:** `P1`
- **Exact Inputs:** `openings.main_door.wall_side`, `openings.main_door.mandala_square`
- **Exact Deterministic Logic / Math:** If `wall_side == "N"` and `mandala_square == "KUSUMADANTA"`, emit `CONDITIONAL` and attach `INTERNAL_CONFLICT` `OQ-047` citing Ch.16 `[BK-01 | p.075]` vs Sec V `p.152`/`p.154`/`p.155`.
- **Acceptance Tests:**
  - *Normal:* Given `wall_side="N", mandala_square="BHALLATA"`, when evaluated, then do not raise `OQ-047`.
  - *Boundary/Edge:* Given `wall_side="N", mandala_square="KUSUMADANTA"`, when evaluated, then emit `CONDITIONAL` with `OQ-047`.
- **Linked Rules:** `[RULE-BK01-0199]`

#### `FR-BK01-120` — Flexible Northern Room & South Music/Dining Check
- **Priority:** `P2`
- **Exact Inputs:** `rooms.items[].type`, `rooms.items[].zone`
- **Exact Deterministic Logic / Math:** Emit `ACCEPTABLE` for `N` `TREASURY`/`STUDY_ROOM` and `S` `MUSIC_ROOM`/`DINING` (attach `OQ-034` on `S` `DINING`).
- **Acceptance Tests:**
  - *Normal:* Given `type="STUDY_ROOM", zone="N"`, when evaluated, then emit `ACCEPTABLE`.
  - *Boundary/Edge:* Given `type="MUSIC_ROOM", zone="S"`, when evaluated, then emit `ACCEPTABLE`.
- **Linked Rules:** `[RULE-BK01-0200]`

#### `FR-BK01-121` — Large 100 ft x 100 ft Plot Central Pooja & Zoned Layout Check
- **Priority:** `P1`
- **Exact Inputs:** `plot.length`, `plot.width`, `rooms.items[].type`, `rooms.items[].zone`
- **Exact Deterministic Logic / Math:** When `plot.length * plot.width >= 10000` (sq.ft), allow `POOJA` in `CENTER` (`Brahmasthana`, exemplifying `OQ-035`) alongside `SW` master bedroom, `NE` study room, and `NW` garage.
- **Acceptance Tests:**
  - *Normal:* Given `length=100, width=100` with `POOJA` in `CENTER`, `MASTER_BEDROOM` in `SW`, `STUDY_ROOM` in `NE`, `GARAGE` in `NW`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `length=60, width=40` with `POOJA` in `CENTER`, when evaluated, then do not apply the `10,000 sq.ft` allowance.
- **Linked Rules:** `[RULE-BK01-0201]`

### 4.5 FR-CLR — Colors & Aesthetics

#### `FR-BK01-066` — Children's / Study Room Green Bulb Recommendation
- **Priority:** `P2`
- **Exact Inputs:** `colors.children_room_bulb_color`
- **Exact Deterministic Logic / Math:** If `children_room_bulb_color == "GREEN"`, emit `IDEAL` (`INFO`); otherwise emit `CONDITIONAL`. Attach `OQ-033` (RGB/wavelength unspecified).
- **Acceptance Tests:**
  - *Normal:* Given `children_room_bulb_color = "GREEN"`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `children_room_bulb_color = "NONE"`, when evaluated, then emit `CONDITIONAL`.
- **Linked Rules:** `[RULE-BK01-0118]`

#### `FR-BK01-067` — Kitchen & Dining Wall Color Recommendations
- **Priority:** `P2`
- **Exact Inputs:** `colors.kitchen_wall_color`, `colors.dining_wall_color`
- **Exact Deterministic Logic / Math:** Kitchen walls in `["SOFT_PINK", "ORANGE"]` -> `IDEAL` (`RULE-BK01-0123`); dining walls in `["SOFT_PINK", "ORANGE", "CREAM"]` -> `IDEAL` (`RULE-BK01-0126`). Attach `OQ-033` (exact RGB/hex unspecified).
- **Acceptance Tests:**
  - *Normal:* Given `kitchen_wall_color = "SOFT_PINK"` and `dining_wall_color = "CREAM"`, when evaluated, then both emit `IDEAL`.
  - *Boundary/Edge:* Given `kitchen_wall_color = "OTHER"`, when evaluated, then emit `CONDITIONAL`.
- **Linked Rules:** `[RULE-BK01-0123]`, `[RULE-BK01-0126]`

#### `FR-BK01-071` — Living Room & Prayer Room Wall Color Recommendations
- **Priority:** `P2`
- **Exact Inputs:** `colors.living_room_wall_color`, `colors.pooja_room_wall_color`
- **Exact Deterministic Logic / Math:** Living room walls in `["WHITE","SOFT_BLUE","SOFT_GREEN"]` -> `IDEAL` (`RULE-BK01-0130`); prayer room walls in `["WHITE","SOFT_BLUE"]` -> `IDEAL` (`RULE-BK01-0133`). Attach `OQ-033`.
- **Acceptance Tests:**
  - *Normal:* Given `living_room_wall_color = "SOFT_GREEN"` and `pooja_room_wall_color = "WHITE"`, when evaluated, then both emit `IDEAL`.
  - *Boundary/Edge:* Given `pooja_room_wall_color = "OTHER"`, when evaluated, then emit `CONDITIONAL`.
- **Linked Rules:** `[RULE-BK01-0130]`, `[RULE-BK01-0133]`

#### `FR-BK01-075` — Toilet, Bedroom & Study Color Recommendations
- **Priority:** `P2`
- **Exact Inputs:** `colors.toilet_wall_shade`, `colors.bedroom_bulb_color`, `colors.bedroom_wall_color`, `colors.study_room_wall_color`
- **Exact Deterministic Logic / Math:** Toilet walls `LIGHT` -> `IDEAL` (`RULE-BK01-0137`). Bedroom `TRUE_BLUE` bulb & `BLUE` walls, study `SOFT_GREEN` walls -> `IDEAL` (`RULE-BK01-0140`). Attach `OQ-033`.
- **Acceptance Tests:**
  - *Normal:* Given `toilet_wall_shade = "LIGHT"`, `bedroom_bulb_color = "TRUE_BLUE"`, `bedroom_wall_color = "BLUE"`, `study_room_wall_color = "SOFT_GREEN"`, when evaluated, then all emit `IDEAL`.
  - *Boundary/Edge:* Given `toilet_wall_shade = "DARK"`, when evaluated, then emit `CONDITIONAL`.
- **Linked Rules:** `[RULE-BK01-0137]`, `[RULE-BK01-0140]`

### 4.6 FR-REM — Remedies & Corrections

#### `FR-BK01-006` — Non-Integral Aid Classification (Pyramids, Mirrors, Yantras)
- **Priority:** `P2`
- **Exact Inputs:** `remedies.applied_items`
- **Exact Deterministic Logic / Math:** For every item in `remedies.applied_items` matching `PYRAMID`, `MIRROR`, or `YANTRA`, tag the item as `OPTIONAL_AID` with `integral_vastu_remedy = false`. Never suppress a structural `DEFECT` finding based solely on presence of these items.
- **Acceptance Tests:**
  - *Normal:* Given `remedies.applied_items = ["PYRAMID", "MIRROR"]`, when evaluated, then both items are flagged `OPTIONAL_AID` and `integral_vastu_remedy = false`.
  - *Boundary/Edge:* Given `remedies.applied_items = []`, when evaluated, then zero optional-aid tags are emitted.
- **Linked Rules:** `[RULE-BK01-0006]`

#### `FR-BK01-017` — Levelling Remedy for Purchased N/E-Elevated Plot
- **Priority:** `P1`
- **Exact Inputs:** `plot.elevated_side`, `plot.already_purchased`
- **Exact Deterministic Logic / Math:** If `plot.elevated_side` in `["N", "E", "NE"]` and `plot.already_purchased == true`, emit remedy recommendation `LEVELLED_PLOT` (`RULE-BK01-0021`).
- **Acceptance Tests:**
  - *Normal:* Given `elevated_side = "NE"` and `already_purchased = true`, when evaluated, then emit levelling remedy citing `[BK-01 | p.027]`.
  - *Boundary/Edge:* Given `elevated_side = "S"` and `already_purchased = true`, when evaluated, then do not trigger N/E levelling remedy.
- **Linked Rules:** `[RULE-BK01-0021]`

#### `FR-BK01-028` — Occupied Non-NE Corner Plot Mitigation Flag
- **Priority:** `P2`
- **Exact Inputs:** `plot.is_corner_plot`, `plot.corner_direction`, `plot.already_occupied`
- **Exact Deterministic Logic / Math:** If `is_corner_plot == true`, `corner_direction` in `["SE", "NW", "SW"]`, and `already_occupied == true`, emit `CONDITIONAL` flag `REMEDIATION_REQUIRED` recommending building-level Vastu adjustments.
- **Acceptance Tests:**
  - *Normal:* Given `is_corner_plot = true`, `corner_direction = "SE"`, `already_occupied = true`, when evaluated, then emit `REMEDIATION_REQUIRED`.
  - *Boundary/Edge:* Given `is_corner_plot = true`, `corner_direction = "NE"`, `already_occupied = true`, when evaluated, then emit zero mitigation flags.
- **Linked Rules:** `[RULE-BK01-0041]`

#### `FR-BK01-031` — Pre-Construction Plot Deity Offering Check
- **Priority:** `P2`
- **Exact Inputs:** `site_rituals.plot_deity_offerings_completed`
- **Exact Deterministic Logic / Math:** If `plot_deity_offerings_completed == true`, emit `ACCEPTABLE`; otherwise emit `DEFECT` (`LOW`) recommending offerings beginning with `Brahma`.
- **Acceptance Tests:**
  - *Normal:* Given `plot_deity_offerings_completed = true`, when evaluated, then emit `ACCEPTABLE`.
  - *Boundary/Edge:* Given `plot_deity_offerings_completed = false`, when evaluated, then emit `DEFECT` (`LOW`).
- **Linked Rules:** `[RULE-BK01-0048]`

#### `FR-BK01-079` — Agni (Room SE Corner) Appeasement Check
- **Priority:** `P2`
- **Exact Inputs:** `rooms.items[].se_corner_appeasement_item`
- **Exact Deterministic Logic / Math:** If `se_corner_appeasement_item` is in `["WICK_LAMP_UPWARD","SPOTLIGHT_UPWARD","LANTERN","MIRROR_EAST_OF_SE","ELECTRICAL_GADGET"]`, emit `IDEAL`; otherwise emit `CONDITIONAL`.
- **Acceptance Tests:**
  - *Normal:* Given `se_corner_appeasement_item = "ELECTRICAL_GADGET"`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `se_corner_appeasement_item = "NONE"`, when evaluated, then emit `CONDITIONAL`.
- **Linked Rules:** `[RULE-BK01-0141]`

#### `FR-BK01-087` — Balcony Placement & SW Grill/Curtain Remedy
- **Priority:** `P1`
- **Exact Inputs:** `balcony.zones`, `balcony.sw_has_grills_and_curtains`
- **Exact Deterministic Logic / Math:** `zones` subset of `["N","E"]` -> `IDEAL`. If `"SW"` in `zones` and `sw_has_grills_and_curtains == false`, emit `DEFECT` (`HIGH`); if `true`, emit `CONDITIONAL` (`MITIGATED`). Other `S`/`W` zones emit `DEFECT` (`MEDIUM`).
- **Acceptance Tests:**
  - *Normal:* Given `balcony.zones = ["N","E"]`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `balcony.zones = ["SW"]` and `sw_has_grills_and_curtains = false`, when evaluated, then emit `DEFECT` (`HIGH`).
- **Linked Rules:** `[RULE-BK01-0156]`

#### `FR-BK01-092` — Horticultural Grafting Season & Tree Tonic Remedies
- **Priority:** `P2`
- **Exact Inputs:** `landscaping.plant_branch_stage`, `landscaping.grafting_season`
- **Exact Deterministic Logic / Math:** Match `NO_BRANCHES` -> `FEB_MAR`, `GROWN_BRANCHES` -> `DEC_JAN`, `LARGE_BRANCHES` -> `AUG_SEP` (`IDEAL`), else `CONDITIONAL`. Attach Vidanga/ghee/mud and boiled-milk tonic guidance from `[BK-01 | p.122]`–`[BK-01 | p.123]`.
- **Acceptance Tests:**
  - *Normal:* Given `plant_branch_stage = "LARGE_BRANCHES"` and `grafting_season = "AUG_SEP"`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `plant_branch_stage = "NO_BRANCHES"` and `grafting_season = "AUG_SEP"`, when evaluated, then emit `CONDITIONAL`.
- **Linked Rules:** `[RULE-BK01-0165]`

#### `FR-BK01-097` — NE Tree Balancing & Ritual Felling Direction
- **Priority:** `P2`
- **Exact Inputs:** `landscaping.trees_in_ne_count`, `landscaping.tree_causes_vedha_to_main_door`, `landscaping.tree_fall_direction`
- **Exact Deterministic Logic / Math:** If `tree_causes_vedha_to_main_door == true`, recommend pooja and felling toward `E` or `N`. Else if `trees_in_ne_count` in `[1, 2]`, emit SW counter-planting remedy (1-2 trees).
- **Acceptance Tests:**
  - *Normal:* Given `tree_causes_vedha_to_main_door = true` and `tree_fall_direction = "E"`, when evaluated, then felling direction conforms.
  - *Boundary/Edge:* Given `tree_causes_vedha_to_main_door = false` and `trees_in_ne_count = 2`, when evaluated, then emit SW counter-planting recommendation.
- **Linked Rules:** `[RULE-BK01-0166]`

### 4.7 FR-OUT — Audit Report & Citation Rendering

#### `FR-BK01-124` — Deterministic Audit Report & Verbatim Citation Renderer
- **Priority:** `P0`
- **Exact Inputs:** `engine_config.tradition_profile`
- **Exact Deterministic Logic / Math:** Render every executed rule evaluation in canonical sorted order by `rule_id` (`RULE-BK01-0001` through `RULE-BK01-0201`), emitting `rule_id`, `domain`, `determinism_status`, `evaluation.status`, `evaluation.severity`, `evaluation.effect_summary`, exact `formula_expression` (when mathematical), `citation` (`[BK-01 | p.XXX]`), and unedited `verbatim_quote` from `VASTU_RULES_HANDBOOK.md`. Omit aggregate numeric scores because `BK-01` specifies no rule weights (`OQ-003`).
- **Acceptance Tests:**
  - *Normal:* Given an evaluated rule set containing `RULE-BK01-0052` and `RULE-BK01-0144`, when rendered, then output entries sorted strictly by `rule_id` with exact `[BK-01 | p.XXX]` citations and verbatim quotes.
  - *Boundary/Edge:* Given a request for a numeric total Vastu score under `BK-01`, when rendered, then emit `score: "NOT_SPECIFIED_IN_BK01"` referencing `OQ-003`.
- **Linked Rules:** `NONE` (Layer D citation renderer covering all `RULE-BK01-0001`–`RULE-BK01-0201`)

#### `FR-BK01-125` — Open-Question Attachment & Byte-Identical Serialization
- **Priority:** `P1`
- **Exact Inputs:** `engine_config.tradition_profile`
- **Exact Deterministic Logic / Math:** Attach matching `OPEN_QUESTIONS.md` IDs (`OQ-001` through `OQ-049`) to any evaluated rule marked `NEEDS_QUANTIFICATION` or flagged with `INTERNAL_CONFLICT`. Serialize canonical report JSON with lexicographically sorted keys, UTF-8 encoding, `\n` line endings, and zero wall-clock timestamps inside the canonical payload so repeated identical runs produce byte-identical SHA-256 hashes (`NFR-001`, `NFR-007`).
- **Acceptance Tests:**
  - *Normal:* Given the same `(PropertyInput, EngineConfig)` executed twice sequentially, when serialized to canonical JSON, then the SHA-256 digests of both outputs are identical.
  - *Boundary/Edge:* Given an audit triggering `RULE-BK01-0199` (`Kusumadanta` on North wall), when serialized, then include `open_questions: ["OQ-047"]` inside that rule record.
- **Linked Rules:** `[RULE-BK01-0004]`, `[RULE-BK01-0194]`, `[RULE-BK01-0199]`

### 4.8 Stage 2 — BK-02 Functional Requirements (`FR-CFG`, `FR-Z16`, `FR-E32`, `FR-D45`, `FR-BAR`, `FR-ELM`, `FR-REM2`)

#### `FR-BK02-001` — Multi-Tradition Profile & Zone-Model Selector (`FR-CFG`)
- **Priority:** `P0`
- **Exact Inputs:** `engine_config.tradition_profile`, `engine_config.zone_model`
- **Exact Deterministic Logic / Math:** Gate rule dispatch strictly by `engine_config.tradition_profile` (`BK-01:Classical_8Dir_NiranjanBabu` vs `BK-02:Modern_16Zone_32Entrance`) and `engine_config.zone_model` (`CLASSICAL_8DIR` vs `MODERN_16ZONE_32ENTRANCE`). Emit cross-book conflict annotations (`CONFLICT-001`, `CONFLICT-002`, `CONFLICT-003`, `CONFLICT-004`, `CONFLICT-005`) whenever evaluated rooms diverge between `BK-01` and `BK-02`, without silently overwriting either tradition.
- **Acceptance Tests:**
  - *Normal:* Given `tradition_profile = "BK-02:Modern_16Zone_32Entrance"` and `zone_model = "MODERN_16ZONE_32ENTRANCE"`, when evaluated, then execute `RULE-BK02-*` rules exclusively and attach applicable `CONFLICT-*` IDs.
  - *Boundary/Edge:* Given `tradition_profile = "BK-01:Classical_8Dir_NiranjanBabu"`, when evaluated, then `BK-02` rules are not active in scoring or defects.
- **Linked Rules:** `[RULE-BK02-0002]`, `[RULE-BK02-0005]`, `[RULE-BK02-0006]`

#### `FR-BK02-002` — True-North Declination & Shakti Chakra Alignment (`FR-Z16`)
- **Priority:** `P0`
- **Exact Inputs:** `plot.polygon_vertices`, `orientation.compass_top_edge_deg`, `orientation.magnetic_declination_deg`, `engine_config.zone_model`
- **Exact Deterministic Logic / Math:** Compute polygon area centroid and `true_north_deg = (compass_top_edge_deg + magnetic_declination_deg) % 360.0` (`RULE-BK02-0001`). Anchor `MV Shakti Chakra` concentric rings (`45` devtas, `32` entrance padas with `N4`/`N5` meeting at `0.0°`, `16` zones, `360°` ring) at the centroid (`RULE-BK02-0006`).
- **Acceptance Tests:**
  - *Normal:* Given `compass_top_edge_deg = 12.5`, `magnetic_declination_deg = -1.5`, when computed, then `true_north_deg = 11.0°`.
  - *Boundary/Edge:* Given `compass_top_edge_deg = 359.0`, `magnetic_declination_deg = 2.0`, when computed, then wrap to `true_north_deg = 1.0°`.
- **Linked Rules:** `[RULE-BK02-0001]`, `[RULE-BK02-0006]`

#### `FR-BK02-003` — Sixteen-Zone Lines-of-Balance Cut/Extension Bar Chart (`FR-BAR`)
- **Priority:** `P0`
- **Exact Inputs:** `zone.code_16`, `zone.area_share_pct`, `zone.all_16_area_shares_pct`, `engine_config.zone_model`
- **Exact Deterministic Logic / Math:** Verify ideal mean `6.25%` (`RULE-BK02-0002`), compute `min_line = (6.25 + MIN(all_16_area_shares_pct)) / 2.0` and `max_line = (6.25 + MAX(all_16_area_shares_pct)) / 2.0`; classify `area_share_pct < min_line` as `CUT`, `> max_line` as `EXTENSION`, and remaining values as `BALANCED` (`RULE-BK02-0003`).
- **Acceptance Tests:**
  - *Normal:* Given synthetic shares with `MIN = 4.0`, `MAX = 8.0`, when computed, then `min_line = 5.125%`, `max_line = 7.125%`, `4.0%` -> `CUT`, `7.5%` -> `EXTENSION`, `6.5%` -> `BALANCED`.
  - *Boundary/Edge:* Given all 16 zones equal `6.25%`, when computed, then `min_line = max_line = 6.25%` and every zone is `BALANCED`.
- **Linked Rules:** `[RULE-BK02-0002]`, `[RULE-BK02-0003]`

#### `FR-BK02-004` — Sixteen-Zone to Five-Element Assignment (`FR-ELM`)
- **Priority:** `P0`
- **Exact Inputs:** `zone.code_16`, `zone.element_5`
- **Exact Deterministic Logic / Math:** Map `NNW`/`N`/`NNE`/`NE` -> `WATER`, `ENE`/`E`/`ESE` -> `AIR`, `SE`/`SSE`/`S` -> `FIRE`, `SSW`/`SW` -> `EARTH`, `WSW`/`W`/`WNW`/`NW` -> `SPACE`.
- **Acceptance Tests:**
  - *Normal:* Given `zone.code_16 = "SE"`, when mapped, then `zone.element_5 = "FIRE"`.
  - *Boundary/Edge:* Given `zone.code_16 = "NNW"`, when mapped, then `zone.element_5 = "WATER"`.
- **Linked Rules:** `[RULE-BK02-0004]`

#### `FR-BK02-005` — Sixteen-Zone Tradition Suits Room Suitability Check (`FR-Z16`)
- **Priority:** `P0`
- **Exact Inputs:** `rooms.items[].type`, `rooms.items[].zone_16`, `engine_config.tradition_profile`
- **Exact Deterministic Logic / Math:** Check membership of `rooms.items[].type` in the `BK-02` `p.004` `TRADITION SUITS` lookup table (Table 2.10) for `rooms.items[].zone_16`. Attach `CONFLICT-001`..`CONFLICT-005` when active rule diverges from `BK-01`.
- **Acceptance Tests:**
  - *Normal:* Given `type = "TOILET"`, `zone_16 = "SSW"`, when evaluated, then emit `IDEAL` with `CONFLICT-001`.
  - *Boundary/Edge:* Given `zone_16 = "ESE"` and any room type, when evaluated, then emit `CONDITIONAL` (no listed ideal rooms).
- **Linked Rules:** `[RULE-BK02-0005]`

#### `FR-BK02-006` — Building Prakriti Classifier (`FR-BAR`)
- **Priority:** `P1`
- **Exact Inputs:** `zone.all_16_area_shares_pct`, `building.prakriti`
- **Exact Deterministic Logic / Math:** Sum `fire = SUM(E,ESE,SE,SSE,S,SSW)`, `air = SUM(SW,WSW,W,WNW,NW)`, `water = SUM(NNW,N,NNE,NE,ENE)`. Rank descending and output the ordered top two groups (`OQ-051` attached on exact tie).
- **Acceptance Tests:**
  - *Normal:* Given `fire=34.0, air=38.0, water=28.0`, when computed, then `building.prakriti = "AIR_FIRE"`.
  - *Boundary/Edge:* Given `fire=35.0, air=35.0, water=30.0`, when computed, then attach `OQ-051` tie-break notice.
- **Linked Rules:** `[RULE-BK02-0008]`

#### `FR-BK02-007` — 45-Devta Field Mapping & Imbalance Care Trigger (`FR-D45`)
- **Priority:** `P1`
- **Exact Inputs:** `devta.name`, `zone.code_16`, `zone.balance_status`, `devta.element_clashes_with_zone`, `engine_config.allow_zero_demolition_remedies`
- **Exact Deterministic Logic / Math:** Map every Devta `1..45` to its exact `MV ROLE` and zone span (`Table 2.8`). Flag `devta_needs_care = true` whenever any spanned zone has `balance_status` in `["CUT","EXTENSION"]` or `element_clashes_with_zone == true`.
- **Acceptance Tests:**
  - *Normal:* Given `devta.name = "BRAHMA"`, when looked up, then return role `"The goal"` at `"Centre"`.
  - *Boundary/Edge:* Given `devta.name = "BHRINGARAJA"` (`SSW`) and `zone.balance_status = "CUT"`, when evaluated, then flag `devta_needs_care = true` (`CONFLICT-006` gated by `allow_zero_demolition_remedies`).
- **Linked Rules:** `[RULE-BK02-0009]`, `[RULE-BK02-0010]`

#### `FR-BK02-008` — Zero-Demolition Balance Tape, Metal-Strip & Color Palette Engine (`FR-REM2`)
- **Priority:** `P1`
- **Exact Inputs:** `zone.code_16`, `zone.balance_status`, `remedy.strip_color`, `remedy.metal_type`, `remedy.object_name`, `engine_config.allow_zero_demolition_remedies`
- **Exact Deterministic Logic / Math:** Execute only when `engine_config.allow_zero_demolition_remedies == true` (`CONFLICT-006`). For `CUT`, select strengthen action (feeding element); for `EXTENSION`, select calm action (fed element). Return zone palette, metal strip, 3-inch Yellow Tape / Brass Strip for `SSW` defects, and placement objects from `Table 2.11` (attaching `OQ-050` for `E`/`W` and `OQ-052` for RGB codes).
- **Acceptance Tests:**
  - *Normal:* Given `allow_zero_demolition_remedies = true`, `zone.code_16 = "SSW"`, `balance_status = "CUT"`, when evaluated, then return `3-inch Yellow Tape` / `Brass` strip and `Mustard Yellow, Warm Beige, Sand`.
  - *Boundary/Edge:* Given `allow_zero_demolition_remedies = false`, when evaluated, then suppress all tape, metal-strip, and symbolic object remedies and emit `CONFLICT-006`.
- **Linked Rules:** `[RULE-BK02-0007]`, `[RULE-BK02-0011]`, `[RULE-BK02-0012]`

#### `FR-BK02-009` — Astro-Vastu Sign-to-Zone Mapping & Directed Hit Engine (`FR-Z16`)
- **Priority:** `P2`
- **Exact Inputs:** `astro.sign`, `zone.code_16`, `astro.house_system`, `astro.aspect_angle_deg`, `astro.caster_planet`, `astro.caster_longitude_deg`, `astro.target_longitude_deg`
- **Exact Deterministic Logic / Math:** Compute Placidus cusps in sidereal Lahiri zodiac (`RULE-BK02-0015`), map each sign to its Vastu zone (`RULE-BK02-0013`), and evaluate forward zodiacal angle `delta = (target_longitude_deg - caster_longitude_deg) % 360.0` within `±5.0°` orb (`POSITIVE_FLOW` for `{30,60,120,150}°`, `HARD_HIT` for `{45,90,135,180}°`; `RAHU`/`KETU` receive only, `RULE-BK02-0014`, `RULE-BK02-0016`).
- **Acceptance Tests:**
  - *Normal:* Given `caster_planet = "MARS"`, `caster_longitude_deg = 100.0`, `target_longitude_deg = 282.0`, when evaluated, then `delta = 182.0°` -> `HARD_HIT` (`180°` within `±5°`).
  - *Boundary/Edge:* Given `caster_planet = "RAHU"`, when evaluated, then return `NO_CAST` regardless of angle.
- **Linked Rules:** `[RULE-BK02-0013]`, `[RULE-BK02-0014]`, `[RULE-BK02-0015]`, `[RULE-BK02-0016]`, `[RULE-BK02-0017]`, `[RULE-BK02-0023]`

#### `FR-BK02-010` — Rahu/Ketu Result Hierarchy & Combustion Orb Check (`FR-Z16`)
- **Priority:** `P2`
- **Exact Inputs:** `astro.caster_planet`, `astro.angular_distance_from_sun_deg`
- **Exact Deterministic Logic / Math:** For `RAHU`/`KETU`, emit the four result sources (`PLANETS_ASPECTING_NODE`, `PLANETS_AHEAD_IN_SAME_SIGN`, `STAR_LORD`, `SIGN_LORD`, `RULE-BK02-0018`). For `MOON`..`SATURN`, evaluate combustion against exact orbs (`Moon 12°`, `Mars 17°`, `Mercury 14°`, `Jupiter 11°`, `Venus 10°`, `Saturn 15°`, `RULE-BK02-0019`).
- **Acceptance Tests:**
  - *Normal:* Given `caster_planet = "VENUS"`, `angular_distance_from_sun_deg = 9.5`, when evaluated, then `COMBUST = true`.
  - *Boundary/Edge:* Given `caster_planet = "VENUS"`, `angular_distance_from_sun_deg = 10.5`, when evaluated, then `COMBUST = false`.
- **Linked Rules:** `[RULE-BK02-0018]`, `[RULE-BK02-0019]`, `[RULE-BK02-0020]`

#### `FR-BK02-011` — Planetary Object Catalog & 4° Dual-Sign Boundary Rule (`FR-Z16`)
- **Priority:** `P2`
- **Exact Inputs:** `astro.caster_planet`, `astro.sign`, `astro.distance_to_sign_boundary_deg`, `zone.code_16`, `remedy.object_name`
- **Exact Deterministic Logic / Math:** Map each of the 9 planets to its object family, material/metal, color, and geometric shape traits (`RULE-BK02-0021`). Flag dual-sign inclusion whenever `distance_to_sign_boundary_deg <= 4.0°` and map sign-to-pada links (`E6`, `E7`, `S2`, `S3`, `S6`, `S7`, `W6`, `W7`, `RULE-BK02-0022`).
- **Acceptance Tests:**
  - *Normal:* Given `distance_to_sign_boundary_deg = 3.5`, when evaluated, then `counts_in_both_adjacent_signs = true`.
  - *Boundary/Edge:* Given `distance_to_sign_boundary_deg = 4.1`, when evaluated, then `counts_in_both_adjacent_signs = false`.
- **Linked Rules:** `[RULE-BK02-0021]`, `[RULE-BK02-0022]`

#### `FR-BK02-012` — Dasha Planetary Remedies & Owned-Property 12-House Room Mapper (`FR-REM2`)
- **Priority:** `P2`
- **Exact Inputs:** `astro.caster_planet`, `astro.aspect_angle_deg`, `astro.house_number`, `rooms.items[].type`, `zone.code_16`, `remedy.object_name`, `engine_config.allow_zero_demolition_remedies`, `engine_config.tradition_profile`
- **Exact Deterministic Logic / Math:** Map running dasha planets to directions (`RULE-BK02-0024`), emit optional symbols when `allow_zero_demolition_remedies == true` (`RULE-BK02-0026`, `OQ-053` attached for unlisted planets), and assign owned-property rooms/floors from `H4` onward (`RULE-BK02-0025`, flagging `CONFLICT-007` against `BK-01` fixed rooms).
- **Acceptance Tests:**
  - *Normal:* Given `caster_planet = "JUPITER"`, `allow_zero_demolition_remedies = true`, when evaluated, then map direction `NE` and include optional `Brass Lion` / wisdom books suggestion.
  - *Boundary/Edge:* Given `astro.house_number = 9` in owned-property mode, when evaluated, then map room family `KITCHEN` and attach `CONFLICT-007`.
- **Linked Rules:** `[RULE-BK02-0024]`, `[RULE-BK02-0025]`, `[RULE-BK02-0026]`

#### `FR-BK02-013` — Reversible Devta Wall-Marker Installation Validator (`FR-REM2`)
- **Priority:** `P2`
- **Exact Inputs:** `devta.name`, `remedy.mount_height_m`, `remedy.mounting_method`, `engine_config.allow_zero_demolition_remedies`
- **Exact Deterministic Logic / Math:** When `allow_zero_demolition_remedies == true`, verify `1.4 <= mount_height_m <= 1.6` (`4.5 ft` to `5.5 ft`) and `mounting_method` in `["REMOVABLE_STRIP","MUSEUM_PUTTY","SHELF"]`; emit `DEFECT` on `NAIL_OR_SCREW` (no-nails rule aligns with `RULE-BK01-0066`).
- **Acceptance Tests:**
  - *Normal:* Given `allow_zero_demolition_remedies = true`, `mount_height_m = 1.5`, `mounting_method = "REMOVABLE_STRIP"`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `allow_zero_demolition_remedies = true`, `mount_height_m = 1.5`, `mounting_method = "NAIL_OR_SCREW"`, when evaluated, then emit `DEFECT`.
- **Linked Rules:** `[RULE-BK02-0027]`

### 4.9 Stage 3 — BK-03 Functional Requirements (`FR-ELM2`, `FR-CLR2`)

#### `FR-BK03-001` — Five-Element Properties, Creation Cycle & Anti-Element Engine (`FR-ELM2`)
- **Priority:** `P0`
- **Exact Inputs:** `zone.element_5`, `element.secondary_element`, `element.shape`, `color.primary_family`, `remedy.object_name`
- **Exact Deterministic Logic / Math:** Map canonical element colors and shapes (`FIRE->{RED,TRIANGLE}`, `EARTH->{YELLOW,SQUARE}`, `WATER->{BLUE,WAVES}`, `SPACE->{WHITE,CIRCULAR}`, `AIR->{GREEN,RECTANGULAR}`, `RULE-BK03-0002`–`RULE-BK03-0005`). Compute 5-element creation cycle `SPACE->WATER->AIR->FIRE->EARTH->SPACE` (`RULE-BK03-0006`, resolving `OQ-056`) and flag `DEFECT` (`HIGH`) for destructive/anti-element pairings `{(WATER,FIRE), (WATER,EARTH), (AIR,SPACE), (FIRE,SPACE)}` (`RULE-BK03-0007`, attaching `OQ-057` for `Earth-Air` phrasing).
- **Acceptance Tests:**
  - *Normal:* Given `zone.element_5 = "WATER"`, `element.secondary_element = "SPACE"`, when evaluated, then identify `SPACE` as parent creating `WATER` (friendly).
  - *Boundary/Edge:* Given `zone.element_5 = "FIRE"`, `element.secondary_element = "WATER"`, when evaluated, then emit `DEFECT` (`HIGH`, anti-element pair).
- **Linked Rules:** `[RULE-BK03-0002]`, `[RULE-BK03-0003]`, `[RULE-BK03-0004]`, `[RULE-BK03-0005]`, `[RULE-BK03-0006]`, `[RULE-BK03-0007]`

#### `FR-BK03-002` — Zone Anti-Color Defect Detector & N–SSE Placement Check (`FR-CLR2`)
- **Priority:** `P0`
- **Exact Inputs:** `zone.code_16`, `zone.element_5`, `element.secondary_element`, `color.primary_family`, `rooms.items[].type`, `remedy.object_name`
- **Exact Deterministic Logic / Math:** Derive zone element and anti-color set via `RULE-BK03-0006`–`RULE-BK03-0007`; emit `DEFECT` (`HIGH`) whenever `color.primary_family` or `element.secondary_element` conflicts with `zone.element_5` (`RULE-BK03-0001`). Check `N` through `SSE` placements (attaching `CONFLICT-008` on `ESE` washing machine/grinder vs `BK-01` `SE`, `RULE-BK03-0008`).
- **Acceptance Tests:**
  - *Normal:* Given `zone.code_16 = "SE"`, `zone.element_5 = "FIRE"`, `color.primary_family = "RED"`, when evaluated, then emit `IDEAL`.
  - *Boundary/Edge:* Given `zone.code_16 = "ESE"`, `rooms.items[].type = "WASHING_MACHINE"`, when evaluated under `BK-03`, then emit `IDEAL` and attach `CONFLICT-008`.
- **Linked Rules:** `[RULE-BK03-0001]`, `[RULE-BK03-0008]`

#### `FR-BK03-003` — S–NNW Zone Attribute Check & 32-Entrance Pada Evaluator (`FR-E32`)
- **Priority:** `P0`
- **Exact Inputs:** `zone.code_16`, `zone.element_5`, `rooms.items[].type`, `remedy.object_name`, `entrance.pada_32`, `engine_config.zone_model`
- **Exact Deterministic Logic / Math:** Evaluate `S` through `NNW` zone attributes/objects (`RULE-BK03-0009`, flagging `CONFLICT-001` on `SSW` toilet and `CONFLICT-009` on `NNW` awards). Divide `360°` into `32` padas of `11.25°` (`RULE-BK03-0010`, prioritizing entrance checks over interiors) and evaluate `E1`–`E8` (`RULE-BK03-0011`), `S1`–`S8` & `W1`–`W8` (`RULE-BK03-0012`), `N1`–`N6` (`RULE-BK03-0013`), and `N7`–`N8` (`RULE-BK03-0014`), attaching `CONFLICT-010` against `BK-01` 9-part linear wall entrances.
- **Acceptance Tests:**
  - *Normal:* Given `entrance.pada_32 = "N4"` and `engine_config.zone_model = "MODERN_16ZONE_32ENTRANCE"`, when evaluated, then emit `IDEAL` with `CONFLICT-010`.
  - *Boundary/Edge:* Given `entrance.pada_32 = "S6"`, when evaluated, then emit `DEFECT` (`HIGH`).
- **Linked Rules:** `[RULE-BK03-0009]`, `[RULE-BK03-0010]`, `[RULE-BK03-0011]`, `[RULE-BK03-0012]`, `[RULE-BK03-0013]`, `[RULE-BK03-0014]`

#### `FR-BK03-004` — Deterministic 16-Zone Color Suitability & Element Precedence Engine (`FR-CLR2`)
- **Priority:** `P0`
- **Exact Inputs:** `zone.code_16`, `zone.element_5`, `rooms.items[].type`, `color.primary_family`
- **Exact Deterministic Logic / Math:** Enforce `BK-03` element color precedence over room-function color preference (`RULE-BK03-0015`). Evaluate `color.primary_family` against the exact `BK-03` 16-zone suitability matrices (`BLUE`, `GREEN`, `RED`, `YELLOW` [attaching `OQ-060` on `SW`], `WHITE`, `RULE-BK03-0016`–`RULE-BK03-0020`), treat `CREAM` as `IDEAL` across all 16 zones (`RULE-BK03-0021`), and map `BLACK` to `WATER` triggering `DEFECT` (`HIGH`) in `FIRE` zones (`RULE-BK03-0022`). Attach `CONFLICT-011`, `CONFLICT-012`, and `CONFLICT-013` when diverging from `BK-01` or `BK-02`.
- **Acceptance Tests:**
  - *Normal:* Given `zone.code_16 = "NNW"`, `color.primary_family = "CREAM"`, when evaluated, then emit `IDEAL` across all 16 zones.
  - *Boundary/Edge:* Given `zone.code_16 = "S"`, `zone.element_5 = "FIRE"`, `color.primary_family = "BLACK"`, when evaluated, then emit `DEFECT` (`HIGH`, `WATER` vs `FIRE`).
- **Linked Rules:** `[RULE-BK03-0015]`, `[RULE-BK03-0016]`, `[RULE-BK03-0017]`, `[RULE-BK03-0018]`, `[RULE-BK03-0019]`, `[RULE-BK03-0020]`, `[RULE-BK03-0021]`, `[RULE-BK03-0022]`

### 4.10 Stage 4 — BK-04 Functional Requirements (`FR-GRD`)

#### `FR-BK04-001` — Selectable Gridding Algorithm & North-Anchor Calculation Mode (`FR-GRD`)
- **Priority:** `P0`
- **Exact Inputs:** `engine_config.gridding_method`, `engine_config.north_anchor_mode`, `engine_config.zone_model`, `plot.polygon_vertices`, `entrance.pada_32`, `orientation.compass_top_edge_deg`, `zone.code_16`
- **Exact Deterministic Logic / Math:** Switch deterministically between `EQUAL_ANGLE_SHAKTI_CHAKRA` (`16 × 22.5°`, `32 × 11.25°`), `UNEQUAL_81_PADVINYAAS` (`{N:24.8, NNE:22.7, NE:23.1, ENE:19.4}` repeated every `90°`, summing to `360.0°`, `RULE-BK04-0001`, `RULE-BK04-0005`), and `CLASSICAL_9X9_LINEAR`. Apply `engine_config.north_anchor_mode`: `N5_SOMA_BISECTED_AT_0` centers `N5` (`Soma`) on `0.0°` (`RULE-BK04-0003`), whereas `N4_N5_BOUNDARY_AT_0` places the `N4`/`N5` edge on `0.0°` (`RULE-BK02-0006`). Emit `CONFLICT-014` and `CONFLICT-015` when modes diverge across traditions.
- **Acceptance Tests:**
  - *Normal (square 1:1 plot):* Given `plot.length = 40`, `plot.width = 40`, `compass_top_edge_deg = 0.0`, `gridding_method = "UNEQUAL_81_PADVINYAAS"`, `north_anchor_mode = "N5_SOMA_BISECTED_AT_0"`, when evaluated, then assign quadrant spans `[24.8, 22.7, 23.1, 19.4]` summing to `90.0°` (`360.0°` total), bisect `N5` at `0.0°`, and attach `CONFLICT-014` and `CONFLICT-015`.
  - *Boundary/Edge (rectangular 1:2 plot):* Given `plot.length = 60`, `plot.width = 30`, `gridding_method = "EQUAL_ANGLE_SHAKTI_CHAKRA"`, when compared against `UNEQUAL_81_PADVINYAAS`, then emit `22.5°` vs `{24.8, 22.7, 23.1, 19.4}` angular diff and attach `CONFLICT-014`.
- **Linked Rules:** `[RULE-BK04-0001]`, `[RULE-BK04-0003]`, `[RULE-BK04-0005]`

#### `FR-BK04-002` — Rectangular Plot Two-Step 81-Padvinyaas Construction & Bar-Chart Distortion Check (`FR-GRD`)
- **Priority:** `P0`
- **Exact Inputs:** `plot.length`, `plot.width`, `plot.polygon_vertices`, `orientation.compass_top_edge_deg`, `zone.all_16_area_shares_pct`, `engine_config.gridding_method`
- **Exact Deterministic Logic / Math:** On a square plot at `0°` North, flag `BAR_CHART_DISTORTION_WARNING` if `gridding_method == "EQUAL_ANGLE_SHAKTI_CHAKRA"` (`RULE-BK04-0002`, `CONFLICT-014`). On rectangular plots (`plot.length != plot.width`) under `UNEQUAL_81_PADVINYAAS`, execute step 1 (`inner_square_side = MIN(plot.length, plot.width)` centered at plot centroid) and step 2 (extend rays from center to cut outer corners, `RULE-BK04-0004`, attaching `OQ-061` for closed-form equation), then evaluate the 16-zone area flow chart (`RULE-BK04-0006`, attaching `OQ-063` for Fig 9 flow-line equations).
- **Acceptance Tests:**
  - *Normal (square 1:1 plot):* Given `plot.length = 50`, `plot.width = 50`, `compass_top_edge_deg = 0.0`, `gridding_method = "EQUAL_ANGLE_SHAKTI_CHAKRA"`, when evaluated, then emit `BAR_CHART_DISTORTION_WARNING` citing `RULE-BK04-0002` and `CONFLICT-014`.
  - *Boundary/Edge (rectangular 1:2 plot):* Given `plot.length = 60`, `plot.width = 30`, `gridding_method = "UNEQUAL_81_PADVINYAAS"`, when constructed, then set `inner_square_side = 30` (lower dimension), flag ray-extension step with `OQ-061`, and emit `OQ-063` on Fig 9 flow-line thresholds.
- **Linked Rules:** `[RULE-BK04-0002]`, `[RULE-BK04-0004]`, `[RULE-BK04-0006]`

#### `FR-BK04-003` — Dual-Mode Corner-Zone Baseline & 12-vs-4 Energy-Field Check (`FR-GRD`)
- **Priority:** `P1`
- **Exact Inputs:** `zone.code_16`, `zone.all_16_area_shares_pct`, `plot.length`, `plot.width`, `engine_config.gridding_method`
- **Exact Deterministic Logic / Math:** Under `UNEQUAL_81_PADVINYAAS` on a square plot, separate the `12` non-corner zones (expected equal share) from the `4` corner zones (`NE`, `SE`, `SW`, `NW`, governed by `2` energy fields each, `RULE-BK04-0007`, attaching `OQ-064` because exact multiplier is absent). Flag `CONFLICT-016` when comparing against `BK-02`'s uniform `6.25%` ideal mean (`RULE-BK02-0002`).
- **Acceptance Tests:**
  - *Normal (square 1:1 plot):* Given `plot.length = 40`, `plot.width = 40`, `gridding_method = "UNEQUAL_81_PADVINYAAS"`, when evaluated, then partition zones into `12` non-corner and `4` corner zones (`NE`, `SE`, `SW`, `NW`), emit `CONFLICT-016`, and attach `OQ-064`.
  - *Boundary/Edge (rectangular 1:2 plot):* Given `plot.length = 60`, `plot.width = 30`, `gridding_method = "UNEQUAL_81_PADVINYAAS"`, when evaluated, then skip the square-plot equality assumption and require Step-1/Step-2 rectangular gridding (`FR-BK04-002`).
- **Linked Rules:** `[RULE-BK04-0007]`

### 4.11 Stage 5 — BK-05 Functional Requirements (`FR-APT`)

#### `FR-BK05-001` — Apartment Main-Entrance 32-Pada Screening (`FR-APT`)
- **Priority:** `P0`
- **Exact Inputs:** `property.building_type`, `entrance.pada_32`
- **Exact Deterministic Logic / Math:** When `property.building_type` is `FLAT` or `APARTMENT` under `BK-05:Modern_Apartment_AppliedVastu`, evaluate the entrance pada against `BK-05` verdicts (`W6`/`Shosha` and `W7`/`Papyashma` -> `DEFECT`, `HIGH`, `RULE-BK05-0001`, aligning with `RULE-BK03-0012`).
- **Acceptance Tests:**
  - *Normal (apartment):* Given `property.building_type = "FLAT"`, `entrance.pada_32 = "W6"`, when evaluated, then emit `DEFECT` (`HIGH`).
  - *Boundary/Edge (non-apartment):* Given `property.building_type = "HOUSE"`, when evaluated under `BK-05` apartment gate, then mark `FR-BK05-001` `NOT_APPLICABLE`.
- **Linked Rules:** `[RULE-BK05-0001]`

#### `FR-BK05-002` — Apartment 17-Zone Room/Balcony Matrix, 45-Devta Index & Normalized Strength (`FR-APT`)
- **Priority:** `P0`
- **Exact Inputs:** `property.building_type`, `devta.name`, `balcony.zones`, `rooms.items[].type`, `zone.code_16`, `brahmasthana.usage`, `zone.all_16_area_shares_pct`, `engine_config.tradition_profile`
- **Exact Deterministic Logic / Math:** Under `BK-05:Modern_Apartment_AppliedVastu`, index the 45 Devtas starting at `Surya` (`RULE-BK05-0002`, attaching `CONFLICT-017` and `OQ-065`), evaluate flat balconies (`E/N/NNE` `IDEAL`, `ESE/SE/S` `DEFECT`, `RULE-BK05-0003`), evaluate the 17-zone activity matrix (`16` outer zones + `Centre`, `RULE-BK05-0004`, attaching `CONFLICT-001` and `CONFLICT-018`), and classify normalized zonal strengths relative to `BalanceUnit = 1.00` (`RULE-BK05-0005`, attaching `OQ-066`).
- **Acceptance Tests:**
  - *Normal (apartment balcony & room):* Given `property.building_type = "FLAT"`, `balcony.zones = ["NNE"]`, `rooms.items[0] = {type: "KITCHEN", zone_16: "NW"}`, when evaluated, then return balcony `IDEAL` and kitchen `IDEAL` with `CONFLICT-018`.
  - *Boundary/Edge (defect case):* Given `property.building_type = "FLAT"`, `balcony.zones = ["SE"]`, `rooms.items[0] = {type: "BEDROOM", zone_16: "SSE"}`, when evaluated, then emit `DEFECT` (`HIGH`) for both with `CONFLICT-018`.
- **Linked Rules:** `[RULE-BK05-0002]`, `[RULE-BK05-0003]`, `[RULE-BK05-0004]`, `[RULE-BK05-0005]`

#### `FR-BK05-003` — Apartment Neutral White/Off-White Color Fallback (`FR-APT`)
- **Priority:** `P1`
- **Exact Inputs:** `zone.code_16`, `color.primary_family`, `engine_config.tradition_profile`
- **Exact Deterministic Logic / Math:** Under `BK-05:Modern_Apartment_AppliedVastu`, when no specific zone color is mandated, return `LIGHT_WHITE` / `OFF_WHITE` as the default neutral recommendation (`RULE-BK05-0006`), attaching `CONFLICT-019` (diverges from `BK-03` forbidding `WHITE` in `ENE`–`SSW`) and `OQ-052` (no RGB/hex bounds).
- **Acceptance Tests:**
  - *Normal (apartment default):* Given `zone.code_16 = "E"` with no specific assigned color under `BK-05`, when evaluated, then return `LIGHT_WHITE` / `OFF_WHITE` with `CONFLICT-019`.
  - *Boundary/Edge (profile isolation):* Given `tradition_profile = "BK-03:Modern_16Zone_ElementalColor"`, when evaluated on `"E"`, then return `CREAM` instead of `WHITE` (`RULE-BK03-0021`).
- **Linked Rules:** `[RULE-BK05-0006]`

#### `FR-BK05-004` — Apartment Auspicious Indoor Plant Whitelist Check (`FR-APT`)
- **Priority:** `P2`
- **Exact Inputs:** `property.building_type`, `remedy.object_name`
- **Exact Deterministic Logic / Math:** When `property.building_type` is `FLAT` or `APARTMENT`, recognize `PEACE_LILY`, `MONEY_PLANT`, `LUCKY_BAMBOO`, `JASMINE`, and `NEEM` as auspicious indoor plants (`RULE-BK05-0007`), attaching `OQ-067` (per-zone mapping visual-only on `p.019`).
- **Acceptance Tests:**
  - *Normal (apartment):* Given `property.building_type = "APARTMENT"`, `remedy.object_name = "PEACE_LILY"`, when evaluated, then emit `REMEDY` (`LOW`, auspicious indoor plant) with `OQ-067`.
  - *Boundary/Edge (unlisted plant):* Given `remedy.object_name = "CACTUS"`, when checked against the `BK-05` whitelist, then return `NOT_IN_WHITELIST`.
- **Linked Rules:** `[RULE-BK05-0007]`

### 4.12 Stage 12A — BK-06 Functional Requirements (`FR-VKP`)

#### `FR-BK06-001` — Site Symptoms & Warning Indicators
- **Priority:** `P1`
- **Exact Inputs:** `plot.site_flags, surroundings.adjacent_landmarks`
- **Exact Deterministic Logic / Math:** Emit DEFECT for lightning damage, fire, snakes, scorpions, owls, 7-night crows, pigeons, or honeycombs.
- **Acceptance Tests:**
  - *Normal:* Given honeycomb present, when audited, then DEFECT (HIGH) citing RULE-BK06-0001.
  - *Boundary/Edge:* Given clean site flags, when audited, then zero symptom defect.
- **Linked Rules:** `[RULE-BK06-0001]`

#### `FR-BK06-002` — Soil Genus Sensory Classification & 1-Arm Pit Tests
- **Priority:** `P2`
- **Exact Inputs:** `plot.soil_attributes, occupants.household_flags`
- **Exact Deterministic Logic / Math:** Evaluate varna color/smell/taste, 1-arm pit refill (OVERFLOWS/JUST_FILLS/INSUFFICIENT), and 100-step moisture retention.
- **Acceptance Tests:**
  - *Normal:* Given pit_refill_status='OVERFLOWS' and water retained, when evaluated, then IDEAL.
  - *Boundary/Edge:* Given pit_refill_status='INSUFFICIENT', when evaluated, then DEFECT recommending compaction/replacement.
- **Linked Rules:** `[RULE-BK06-0002, RULE-BK06-0007, RULE-BK06-0008]`

#### `FR-BK06-003` — Plot Shape Auspicious/Inauspicious & Tortoise Check
- **Priority:** `P1`
- **Exact Inputs:** `plot.shape, openings[].attributes, plot.site_flags`
- **Exact Deterministic Logic / Math:** Accept SQUARE/RECTANGLE/CIRCLE/BHADRA_PEETH; reject TRIANGLE/CART/FAN/MURAJ/SNAKE/FROG/SUPADA on plots/doors/frames and center-raised tortoise plots.
- **Acceptance Tests:**
  - *Normal:* Given plot.shape='SQUARE', when checked, then IDEAL.
  - *Boundary/Edge:* Given plot.shape='TRIANGLE', when checked, then DEFECT (HIGH) noting fire-element exception.
- **Linked Rules:** `[RULE-BK06-0003, RULE-BK06-0004, RULE-BK06-0006]`

#### `FR-BK06-004` — Undesirable Landforms & Surrounding Buffers in Dand
- **Priority:** `P1`
- **Exact Inputs:** `surroundings.adjacent_landmarks, surroundings.terrain_type, plot.vedh_profile`
- **Exact Deterministic Logic / Math:** Reject river forks, boulders, deep pits, crossroads, burial/cremation, termite mounds; clear N>30, W>40, S>50 dand.
- **Acceptance Tests:**
  - *Normal:* Given dir='S' and dist_dand=60, when evaluated, then ACCEPTABLE.
  - *Boundary/Edge:* Given dir='S' and dist_dand=25, when evaluated, then DEFECT (HIGH).
- **Linked Rules:** `[RULE-BK06-0005, RULE-BK06-0021]`

#### `FR-BK06-005` — Soil Lamp, 7-Seed Germination, Flower & Sand Tests
- **Priority:** `P2`
- **Exact Inputs:** `plot.soil_attributes, occupants.household_flags`
- **Exact Deterministic Logic / Math:** Evaluate 4-wick flame, Jivantta germination (<=3 IDEAL, <=5 ACCEPTABLE, >=7 DEFECT), flower freshness, and blown-sand behavior.
- **Acceptance Tests:**
  - *Normal:* Given germination_nights=3, when evaluated, then IDEAL.
  - *Boundary/Edge:* Given germination_nights=7, when evaluated, then DEFECT.
- **Linked Rules:** `[RULE-BK06-0009, RULE-BK06-0010, RULE-BK06-0011, RULE-BK06-0012]`

#### `FR-BK06-006` — 8-Direction Plot Slope & SW-to-NE Elevation Order
- **Priority:** `P0`
- **Exact Inputs:** `plot.slope_direction, plot.level_profile, plot.timber_profile`
- **Exact Deterministic Logic / Math:** Approve E/N/NE slopes; flag SE/S/SW/W/NW (CONFLICT-022); enforce SW higher than NE and ban reused carved wood.
- **Acceptance Tests:**
  - *Normal:* Given plot.slope_direction='NE', when evaluated, then IDEAL.
  - *Boundary/Edge:* Given plot.slope_direction='NW', when evaluated, then DEFECT (HIGH) citing CONFLICT-022.
- **Linked Rules:** `[RULE-BK06-0013, RULE-BK06-0024]`

#### `FR-BK06-007` — Alleyway 1/3 Width & 2:1 Open-to-Built Ratio
- **Priority:** `P2`
- **Exact Inputs:** `surroundings.pathway_attributes, rooms[].dimensions, plot.shape, plot.setbacks`
- **Exact Deterministic Logic / Math:** Check alleyway width == room_width/3 (Soshneish/Saayaashrya/Savastmabh/Susthith) and town vacant_area >= 2*constructed_area.
- **Acceptance Tests:**
  - *Normal:* Given vacant_area=200 and built=100, when checked, then IDEAL.
  - *Boundary/Edge:* Given vacant_area=120 and built=100, when checked, then CONDITIONAL.
- **Linked Rules:** `[RULE-BK06-0014, RULE-BK06-0017]`

#### `FR-BK06-008` — Timber Species Limit & Tree Felling Direction
- **Priority:** `P1`
- **Exact Inputs:** `plot.timber_profile, surroundings.trees_and_landscaping`
- **Exact Deterministic Logic / Math:** Enforce 1 wood species ideal (<=3 max) banning thorny/milky/fruit/graveyard/lightning wood; rate felling E/N/NE ideal.
- **Acceptance Tests:**
  - *Normal:* Given wood_species_count=1 and fall='E', when checked, then IDEAL.
  - *Boundary/Edge:* Given wood_species_count=4, when checked, then DEFECT.
- **Linked Rules:** `[RULE-BK06-0015, RULE-BK06-0016]`

#### `FR-BK06-009` — Sixteen Griha Vedh, Brahm Vedh & Shared-Wall Checks
- **Priority:** `P1`
- **Exact Inputs:** `plot.vedh_profile, openings[].kind, plot.level_profile, surroundings.adjacent_landmarks`
- **Exact Deterministic Logic / Math:** Detect 16 named flaws, Kona/Draga/Chidr/Chaya/Riju/Vansh Vedh, Uchavedh, Sanghat Vedh common wall, and Dant Vedh (CONFLICT-031).
- **Acceptance Tests:**
  - *Normal:* Given common_wall_shared=true and adjacent_height_ratio=0.5, when evaluated, then DEFECT (CRITICAL).
  - *Boundary/Edge:* Given detached equal-height walls and normal NE, when evaluated, then zero Vedh defect.
- **Linked Rules:** `[RULE-BK06-0018, RULE-BK06-0019, RULE-BK06-0020]`

#### `FR-BK06-010` — Vriksha Vedh Directional Tree Rules & Shubha Vriksha
- **Priority:** `P1`
- **Exact Inputs:** `surroundings.trees_and_landscaping`
- **Exact Deterministic Logic / Math:** Approve Vat E, Gular S, Peepal W, Pilkhan N, Coconut/Bel/Pomegranate/Saffron; penalize reversed figs, milky NE/S, thorny SW, fruit E/NW.
- **Acceptance Tests:**
  - *Normal:* Given Vat in E and Coconut planted pre-build, when checked, then IDEAL.
  - *Boundary/Edge:* Given thorny tree in SW or Peepal in E, when checked, then DEFECT.
- **Linked Rules:** `[RULE-BK06-0022, RULE-BK06-0023]`

#### `FR-BK06-011` — Sankhu Two-Day Shadow Axis & Diagonal Squareness
- **Priority:** `P1`
- **Exact Inputs:** `orientation.sankhu_attributes, orientation.compass_top_edge_deg, plot.polygon_vertices`
- **Exact Deterministic Logic / Math:** Compute 1/3 morning-shadow interpolation for E-W axis and check diagonal equality AC == BD at 90 degrees.
- **Acceptance Tests:**
  - *Normal:* Given |AC - BD| == 0.0, when checked, then IDEAL squareness.
  - *Boundary/Edge:* Given |AC - BD| > EPS, when checked, then DEFECT recommending peg realignment.
- **Linked Rules:** `[RULE-BK06-0025, RULE-BK06-0027]`

#### `FR-BK06-012` — Padvinyas Grid Count, Marma/Vansh/Shira & Nabhi
- **Priority:** `P0`
- **Exact Inputs:** `property.building_type, brahmasthana.mandala_attributes, plot.length, plot.width, plot.height, brahmasthana.obstructions, derived.geometry.marma_size`
- **Exact Deterministic Logic / Math:** Assign 81 home / 64 temple / 100 palace / 196 water; compute marma=max(pad)/8, vansh_in=pad_hasta, shira=1.5*vansh, nabhi=2/5 height; forbid loads on intersections.
- **Acceptance Tests:**
  - *Normal:* Given 54x54 hasta plot, when computed, then pad=6 hasta and marma=18 in.
  - *Boundary/Edge:* Given column placed on Marma intersection, when checked, then DEFECT (CRITICAL).
- **Linked Rules:** `[RULE-BK06-0026, RULE-BK06-0028, RULE-BK06-0030]`

#### `FR-BK06-013` — Brahmasthan Zero-Obstruction / Zero-Metal & Sleeping Head
- **Priority:** `P0`
- **Exact Inputs:** `brahmasthana.usage, brahmasthana.obstructions, plot.shailya_profile, fixtures[].type, fixtures[].facing_direction, rooms[].attributes`
- **Exact Deterministic Logic / Math:** Ban pillars, walls, screws/nails, dirt, ash, and water in Brahmasthan; rate sleep head E/S ideal, N death, W tension at home (CONFLICT-030).
- **Acceptance Tests:**
  - *Normal:* Given metallic_screws_nails in Brahmasthan, when checked, then DEFECT (CRITICAL).
  - *Boundary/Edge:* Given sleep head='S' at home, when checked, then IDEAL; head='N' yields DEFECT.
- **Linked Rules:** `[RULE-BK06-0029, RULE-BK06-0031]`

#### `FR-BK06-014` — Plot-to-House Entry Alignment & 32-Pada North Verdicts
- **Priority:** `P0`
- **Exact Inputs:** `openings[].wall_side, plot.roads, derived.geometry.entrance_pada_32, openings[].is_main_entrance`
- **Exact Deterministic Logic / Math:** Score Utsang/Purnabaahu vs Heenbaahu/Pratyakshaay and evaluate 32 padas (approving E2/E3/S4/W5/N3/N4/N5; CONFLICT-026).
- **Acceptance Tests:**
  - *Normal:* Given main door in Mukhya (N3), when evaluated, then IDEAL.
  - *Boundary/Edge:* Given main door in Aditi (N7/N8), when evaluated under BK-06, then DEFECT (CONFLICT-026).
- **Linked Rules:** `[RULE-BK06-0032, RULE-BK06-0033]`

#### `FR-BK06-015` — Off-Center Door, Dvar Vedh 2x Height & Door Defects
- **Priority:** `P1`
- **Exact Inputs:** `property.building_type, openings[].is_main_entrance, openings[].wall_division_9, openings[].obstructions, openings[].attributes, plot.height, plot.building_envelope`
- **Exact Deterministic Logic / Math:** Enforce off-center left door for houses, cancel front Vedh when distance > 2*house_height, check full swing/rectangular shape/odd shakhas/no unreinforced wall cut.
- **Acceptance Tests:**
  - *Normal:* Given road obstruction at 2.5*house_height, when evaluated, then ACCEPTABLE.
  - *Boundary/Edge:* Given centered house door or partial opening, when evaluated, then DEFECT.
- **Linked Rules:** `[RULE-BK06-0034, RULE-BK06-0035, RULE-BK06-0036, RULE-BK06-0039, RULE-BK06-0040]`

#### `FR-BK06-016` — Door Ratios (3:1 vs 2:1 & 2/3 House Height)
- **Priority:** `P1`
- **Exact Inputs:** `openings[].width, openings[].height, plot.height, engine_config.door_ratio_authority`
- **Exact Deterministic Logic / Math:** Check H=3*W (Ch.2) or H=2*W (Ch.7) per door_ratio_authority (CONFLICT-027) and main door height == 2/3 house height.
- **Acceptance Tests:**
  - *Normal:* Given door_ratio_authority='RATIO_2_TO_1', W=3, H=6, when checked, then IDEAL.
  - *Boundary/Edge:* Given door_ratio_authority='RATIO_3_TO_1', W=3, H=6, when checked, then DEFECT.
- **Linked Rules:** `[RULE-BK06-0037, RULE-BK06-0038]`

#### `FR-BK06-017` — Grihavinyas Rooms, Ekshaal, Trishaal & Chaarshaal
- **Priority:** `P0`
- **Exact Inputs:** `rooms[].type, rooms[].primary_direction_8, rooms[].primary_zone_16, plot.building_envelope, openings[].wall_side`
- **Exact Deterministic Logic / Math:** Evaluate Grihavinyas room zones (toilet SSW, store N; CONFLICT-023/024), 16 Ekshaal alind types, S->W->N->E build order, and Sarvatobhadra without verandah (CONFLICT-025), plus 14 material classes.
- **Acceptance Tests:**
  - *Normal:* Given toilet in SSW and pooja in NE, when evaluated under BK-06, then IDEAL.
  - *Boundary/Edge:* Given 4-door Chaarshaal with no verandah, when classified under BK-06, then SARVATOBHADRA.
- **Linked Rules:** `[RULE-BK06-0041, RULE-BK06-0042, RULE-BK06-0043, RULE-BK06-0044, RULE-BK06-0045]`

#### `FR-BK06-018` — Water Body Shapes, E/W Authority & Flag Colors
- **Priority:** `P0`
- **Exact Inputs:** `fixtures[].type, fixtures[].attributes, fixtures[].direction_8, fixtures[].color_family, engine_config.well_authority`
- **Exact Deterministic Logic / Math:** Approve triangle/square/circle reservoirs; ban center/SE/S/SW/NW and toggle E/W via well_authority (CONFLICT-028); map directional flag colors.
- **Acceptance Tests:**
  - *Normal:* Given well in NE, when evaluated, then IDEAL regardless of well_authority.
  - *Boundary/Edge:* Given well in E and well_authority='BRIHAT_SAMHITA', when evaluated, then DEFECT.
- **Linked Rules:** `[RULE-BK06-0046, RULE-BK06-0047, RULE-BK06-0048]`

#### `FR-BK06-019` — BK-06 Units, Pind 9-Param Ayadi, Bounds & Bed Ratios
- **Priority:** `P0`
- **Exact Inputs:** `plot.unit, plot.length, plot.width, plot.thickness, plot.level_profile, property.construction_status, fixtures[].type, fixtures[].attributes, engine_config.hasta_standard, engine_config.vkp_aay_formula_mode, engine_config.ayadi_variant, engine_config.vkp_bed_proportion_mode, derived.ayadi.navapadartha_9, derived.geometry.plot_aspect_ratio`
- **Exact Deterministic Logic / Math:** Compute VKP_24IN scale (ADR-010), 9-param Pind Ayadi with ADR-009 Aay toggle, 11..32 hasta scope, L<2B, wall=B/16, floor decay 1/12, and ADR-011 bed ratios.
- **Acceptance Tests:**
  - *Normal:* Given 31x21 hasta (Pind=651) and PIND_TIMES_9_MOD_8, when computed, then Aay=3, Vaar=0, Nakshatra=24, Tithi=3, Yog=12, Aayu=48.
  - *Boundary/Edge:* Given breadth_hasta=40, when checked, then flagged EXEMPT_FROM_AYADI_REBUILD.
- **Linked Rules:** `[RULE-BK06-0049, RULE-BK06-0050, RULE-BK06-0051, RULE-BK06-0052, RULE-BK06-0053]`

#### `FR-BK06-020` — Shailya 7-Ft Clearing & External Vedh Natural Barriers
- **Priority:** `P1`
- **Exact Inputs:** `plot.shailya_profile, brahmasthana.obstructions, plot.vedh_profile, surroundings.adjacent_landmarks`
- **Exact Deterministic Logic / Math:** Enforce >= 7 ft subterranean clearing (or Shailyodwar) and neutralize external Vedh when separated by wall, wide road, river, lake, or mountain.
- **Acceptance Tests:**
  - *Normal:* Given excavation_depth_ft=7.5, when checked, then CLEARED_7_FT.
  - *Boundary/Edge:* Given barrier_between_defect_and_house='RIVER', when checked, then ACCEPTABLE.
- **Linked Rules:** `[RULE-BK06-0054, RULE-BK06-0055]`

---

## 5. Non-Functional Requirements (NFR)

| NFR ID | Category | Metric / Requirement | Verification Method |
| --- | --- | --- | --- |
| `NFR-001` | Determinism | `100%` reproducible output: identical `(PropertyInput, EngineConfig)` inputs produce byte-identical `DeterministicAuditReport` outputs across repeated executions and platforms. | Repeated-run hash equality test across golden fixtures. |
| `NFR-002` | Traceability | `100%` of evaluated rules carry a unique `rule_id`, `[BK-01 | p.XXX]` citation, and verbatim source quote verified against extracted page text. | Automated audit verification script. |
| `NFR-003` | Geometric Precision | Angular calculations accurate to `±0.01°`; area calculations accurate to `±0.1%` relative error. | Analytical reference geometry test suite. |
| `NFR-004` | Performance | Single property audit completes in `<200ms` (p95) on standard desktop CPU hardware. | Micro-benchmark harness over representative inputs. |
| `NFR-005` | Offline Execution | `0` external network or API calls required during calculation or report rendering. | Execution inside network-isolated environment. |
| `NFR-006` | Schema Extensibility | Input schema and rule catalog support adding future tradition profiles (e.g., `BK-02:*`) via namespaced `tradition_profile` keys without breaking `BK-01` records. | Backward-compatibility schema validation test. |
| `NFR-007` | Golden-File Testability | Every `FR-BK01-XXX` maps to deterministic JSON input/output golden fixtures with zero nondeterministic timestamps or unsorted maps inside canonical report payloads. | CI golden-file diff check. |

---

## 6. Edge Cases & Known Gaps

All gaps and internal contradictions below are grounded strictly in `BK-01` and tracked in [OPEN_QUESTIONS.md](file:///c:/Users/Neil%20baranwal/OneDrive/Desktop/projects/VastuTool/docs/OPEN_QUESTIONS.md) (`49` entries total: `6` active `BLOCKER`, `1` resolved `BLOCKER`, `23` `MEDIUM`, `19` `LOW`).

1. **Active `BLOCKER` Items Requiring Human/Domain Resolution Before Production Engine Freeze (`6`):**
   - `OQ-003` (`p.017`): Numeric merit/demerit rule weights and equality tie-break (`merit == demerit`) are unspecified (`SCORING_WEIGHTS_NOT_SPECIFIED_IN_BK01`).
   - `OQ-013` (`p.045`): `INTERNAL_CONFLICT` — `angula` = `0.75 in` (`1.905 cm`, Acharya/Manasara) vs `3.0 cm` (Mayamata, `8 yava = 3 cm`), creating a `1.57x` linear scale divergence across Ayadi formulas.
   - `OQ-021` (`p.051`–`p.052`): Ayadi parameter `c` in `Vara` and `Tithi` is ambiguously defined as circumference, thickness, or height.
   - `OQ-025` (`p.018`, `p.064`, `p.065`): `INTERNAL_CONFLICT` — Well placement in `E` and `W` permitted by Mayamata (`Fig 13.03`) yet penalized by Brihat Samhita (`Table 13.03`).
   - `OQ-031` (`p.074`–`p.075`, `p.144`): Mahadwara 9-division wall counting direction omits South and West starting corners in OCR text (East from North and North from West confirmed at `p.144` and `p.146`).
   - `OQ-047` (`p.075`, `p.152`, `p.154`, `p.155`): `INTERNAL_CONFLICT` — Sec V sample plans repeatedly assign `Kusumadanta` to the **North** wall, contradicting Ch.16 (`p.075`) which assigns `Kusumadanta` to the **West** wall (`Mukhya`/`Bhallata`/`Soma` on North).
   - *(Note: `OQ-016` was originally `BLOCKER` for Ayadi `l`/`b` input unit and is resolved to `HASTA` via the worked example on `p.053`.)*
2. **Additional Internal Conflicts Handled via `EngineConfig` or Dual-Rule Flagging:**
   - `OQ-018` (`Rksa` parity vs Manasara Ch. LXIV), `OQ-019` (`Yoni`: `(b*3)%8` vs `(l*b)%8`), `OQ-030` (middle-door ban vs 5th-of-9 W/N), `OQ-032` (door ratio `2:1` vs `3:1`), `OQ-034` (dining `E`/`S` vs `W`/`E`), `OQ-036` (master wardrobe `NW` vs general `S`/`W`), `OQ-037` (general `NE` portico vs parking portico `N`/`E`), `OQ-039` (uniform floor vs modern SW-raised), `OQ-041` (Veena `5/6, 6/7, 7/8` vs `1/12` floor height decay), `OQ-044` (`Rakshasa`/`Pushpadanta` vs `Brihatakshata`/`Kusumadanta`), and `OQ-046` (`NE` cellar car parking on `p.148` vs `NE` parking ban on `p.102`).
3. **Geometric & Boundary Edge Cases:**
   - **Tilted plots:** Off-cardinal sites use the `9`-grid projection algorithm through wall midpoint `M` (`RULE-BK01-0180`), while exact cardinal tilt tolerance remains unquantified (`OQ-007`) and magnetic declination is absent (`OQ-014`).
   - **Irregular plots & boundary angles:** Degree boundaries for `Pitha` (8 directions) and `Pechaka` (4 intercardinal sectors) are unstated (`OQ-006`); corner-cut/growth diagrams (`Fig 4.08`, `p.030`) are visual-only (`OQ-010`).
   - **Multi-zone rooms / scale thresholds:** `BK-01` gives concrete sample plots (`20'x30'` small-plot exemptions on `p.144`/`p.152`, `33'x50'` `1/9` per-side confirmation on `p.148` resolving `OQ-027`, `100'x100'` central-pooja example on `p.155` illustrating `OQ-035`), without generalizing exact cutoff thresholds for arbitrary intermediate plot areas.
   - **Colors:** Color names (`GREEN`, `TRUE_BLUE`, `SOFT_PINK`, `ORANGE`, `CREAM`, `WHITE`, `SOFT_BLUE`, `SOFT_GREEN`, `LIGHT`) lack RGB/hex/HSV bounds (`OQ-033`).
4. **Source Scan & OCR Limitations:**
   - Missing source-PDF scans: Overhead Water Tank prose (`pdf p.53` / printed `p.97`–`98`, `OQ-038`, corroborated by Index entry `Overhead tank 97` on `p.157`) and truncated continuation of the `100'x100'` plan (`p.155`→`p.156`, `OQ-049`).
   - OCR-flattened tables/callouts requiring visual spot-check: `Fig 2.01` (`OQ-004`), `Table 4.02` (`OQ-011`), `Uttama Sankhu` `4"` vs `4.5"` (`OQ-012`), `Fig 8.01` (`OQ-015`), `Tables 10.01–10.03` dropped left-column digits (`OQ-017`), `l2b` mirror ratio (`OQ-043`), `Fig D 1.11b` Nandyavarta caption (`OQ-045`), and `page_151.txt` interleaved diagram callouts (`OQ-048`).
   - Arithmetic discrepancies in source text: `Tithi` mod-30 vs 15-row table (`OQ-022`), worked example `h=13` vs `8` (`OQ-020`), and Manasara Ch. LXIV translation polarity (`OQ-023`).

### 6.2 Stage 2 — BK-02 Edge Cases & Known Gaps

1. **Angular Boundaries & `0°/360°` Wrap-Around:**
   - `MV Shakti Chakra` anchors `N4` and `N5` directly at True North (`0.0°` / `360.0°`, `RULE-BK02-0006`); compass top-edge + magnetic declination wraps modulo `360.0°` (`RULE-BK02-0001`, answering `BK-01` `OQ-014` in the `BK-02` profile only).
   - Literal arc strings (`22.5°`, `11.25°`) are absent from `BK-02` prose (`OQ-054`); uniform division (`360/16`, `360/32`) requires confirmation before freezing `FR-Z16` / `FR-E32`.
2. **Bar-Chart Cut/Extension & `Building Prakriti` Boundaries:**
   - When all 16 zone shares equal `6.25%`, `min_line = max_line = 6.25%` and every zone classifies as `BALANCED` (`RULE-BK02-0003`).
   - Equal group sums in `Building Prakriti` (`Fire`, `Air`, `Water`) lack a tie-break rule (`OQ-051`).
3. **Astro-Vastu Orbs & Boundary Rules:**
   - Cusps or planets within `4.0°` of a zodiac sign boundary count in both adjacent signs (`RULE-BK02-0022`).
   - Planetary hits use forward directed delta `(target_lon - caster_lon) % 360.0` within a `±5.0°` orb; `Rahu` and `Ketu` receive hits without casting (`RULE-BK02-0014`, `RULE-BK02-0016`).
4. **Multi-Tradition Conflict Handling (`CONFLICT-001`–`CONFLICT-007`):**
   - No cross-book conflict is silently resolved. Dual-profile execution gates `BK-01` vs `BK-02` via `engine_config.tradition_profile`, `engine_config.zone_model`, and `engine_config.allow_zero_demolition_remedies`, logging every applicable `CONFLICT-XXX` ID ([CONFLICTS_LOG.md](./CONFLICTS_LOG.md)).
5. **Active `BK-02` `BLOCKER` Gaps (`2` added; `8` active total):**
   - `OQ-055` (`BLOCKER`): `BK-02` omits 24 of the 32 entrance padas and omits entrance effect verdicts for all 8 sign-linked padas (`E6`, `E7`, `S2`, `S3`, `S6`, `S7`, `W6`, `W7`).
   - `OQ-056` (`BLOCKER`): `BK-02` invokes the element-feeding cycle (`"element that feeds it"`) without publishing the explicit 5-element creation/destruction matrix or canonical element shapes/colors.
   - Additional `BK-02` gaps: missing `E`/`W` color-and-metal remedy rows (`OQ-050`), missing RGB/hex codes (`OQ-052`), and missing dasha-period symbols for 5 planets (`Sun`, `Moon`, `Mars`, `Rahu`, `Ketu`, `OQ-053`).

### 6.3 Stage 3 — BK-03 Edge Cases & Known Gaps

1. **Element Color vs. Room-Function Conflicts (`CONFLICT-013`):**
   - `BK-03` mandates that zone governing-element colors strictly override functional room aesthetics (`RULE-BK03-0015`). Under `BK-03:Modern_16Zone_ElementalColor`, `BLUE` bedrooms inside `SE`–`SW` and `WHITE` living rooms inside `ENE`–`SSW` trigger `DEFECT` (`HIGH`), diverging from `BK-01` room-global palettes (`RULE-BK01-0130`, `RULE-BK01-0140`). Dual-profile isolation uses `engine_config.tradition_profile`.
2. **Multi-Zone Room Color Resolution:**
   - When a single room spans multiple 16-zone sectors (as illustrated in the `p.009` case study, e.g., Living Room across `WNW`–`NE`), compute the intersection of allowed color sets across occupied zones. Whenever the intersection conflicts with the desired color (or is empty), recommend `CREAM` as the universal `IDEAL` fallback across all 16 zones (`RULE-BK03-0021`).
3. **Missing Shade & Color-Space Specifications (`OQ-052`):**
   - `[BK-03 | p.008]` `[IMAGE_OCR #3]` adds 20 named white shades (`white`, `pearl`, `alabaster`, `snow`, `ivory`, `cream`, `egg shell`, `cotton`, `chiffon`, `salt`, `lace`, `coconut`, `linen`, `bone`, `daisy`, `powder`, `frost`, `porcelain`, `parchment`, `rice`) with zero RGB, hex, or HSV ranges. Implementation cannot classify arbitrary RGB inputs into `color.primary_family` without an approved lookup table (`OQ-052`).
4. **Source Omissions, Phrasing Ambiguities & Typos (`OQ-054`, `OQ-057`–`OQ-060`):**
   - `OQ-060`: `SW` is omitted from both favourable and unfavourable `YELLOW` lists (`RULE-BK03-0019`, `[BK-03 | p.008]`); treat `YELLOW` in `SW` as `CONDITIONAL` rather than inferring from `EARTH` color.
   - `OQ-057`: `"Air is an anti-element for space and vice versa so is earth."` (`[BK-03 | p.003]`) leaves the `Earth`–`Air` / `Earth`–`Space` pairing ambiguous.
   - `OQ-058`: Item `10.` on `p.004` prints `SSE` for `South-South-West`; canonical code is mapped to `SSW`.
   - `OQ-059`: East entrance prose (`p.005`) says `"next five directions"` before listing four padas (`E5`–`E8`).
   - `OQ-054`: `BK-03` explicitly confirms `11.25°` per pada (`32 * 11.25° = 360°`, `RULE-BK03-0010`); literal `22.5°` text for 16 zones remains `2 * 11.25°` derived.
5. **Cross-Book Conflicts (`CONFLICT-008`–`CONFLICT-013`):**
   - All six new conflicts (`CONFLICT-008` `ESE` appliances vs `BK-01` `SE`, `CONFLICT-009` `NNW` awards vs `BK-02` `S`, `CONFLICT-010` 32-pada `11.25°` vs 9-part linear walls, `CONFLICT-011` `RED`/`WHITE` across `ENE`–`SW` vs `BK-02`, `CONFLICT-012` `GREEN` `SE` / `YELLOW` `NW` vs `BK-02`, `CONFLICT-013` element precedence vs `BK-01` room colors) remain tracked dual-profile via `engine_config.tradition_profile` and `engine_config.zone_model` without silent overrides.

### 6.4 Stage 4 — BK-04 Edge Cases & Known Gaps

1. **Rectangular Aspect-Ratio Distortion & Dual-Mode Gridding (`CONFLICT-014`):**
   - Equal-angle `Shakti Chakra` slicing (`16 × 22.5°`, `32 × 11.25°`, `BK-02`/`BK-03`) differs fundamentally from `BK-04` unequal `81-Padvinyaas` quadrant spans (`{24.8°, 22.7°, 23.1°, 19.4°}`). On non-square plots (`plot.length != plot.width`), `BK-04` prescribes centering a square grid of `MIN(plot.length, plot.width)` and extending corner rays (`RULE-BK04-0004`), without printing the closed-form ray-intersection equation (`OQ-061`).
2. **Rotated-North Anchor & Bounding-Box vs. Centroid Behavior (`CONFLICT-015`):**
   - `BK-02` anchors the `N4`/`N5` boundary at `0.0°` (`RULE-BK02-0006`), whereas `BK-04` bisects `N5` (`Soma`) in half at `0.0°` (`RULE-BK04-0003`) — shifting every pada sector by half a pada (`5.625°` on the `11.25°` grid). Both `BK-02` and `BK-04` center the grid on the plot center/area centroid rather than an axis-aligned bounding box; explicit `engine_config.gridding_method` and `engine_config.north_anchor_mode` toggles prevent silent mixing.
3. **Dual-Mode Diff Reporting (`CONFLICT-016`):**
   - On a `0°` North square plot, `BK-02` assigns a uniform `6.25%` ideal mean to all 16 zones (`RULE-BK02-0002`), whereas `BK-04` expects `12` equal non-corner zones and `4` elevated corner zones (`NE`, `SE`, `SW`, `NW`; `RULE-BK04-0007`). Audit reports emit the active mode output plus explicit conflict tags (`CONFLICT-014`–`CONFLICT-016`) when comparing traditions.
4. **Unquantified `BK-04` Details (`OQ-061`–`OQ-064`):**
   - Missing closed-form rectangular ray-extension algebra (`OQ-061`), unrounded CAD derivation for `{24.8, 22.7, 23.1, 19.4}` vs Fig 8 `22.73°` (`OQ-062`), Fig 9 flow-line threshold equations (`OQ-063`), and exact corner-to-non-corner energy multiplier (`OQ-064`). Note that `BK-01`'s `6` active `BLOCKER`s (`OQ-003`, `OQ-013`, `OQ-021`, `OQ-025`, `OQ-031`, `OQ-047`) remain open after `BK-04`.

### 6.5 Stage 5 — BK-05 Apartment & Multi-Story Flat Edge Cases

1. **Flat-Only Polygon vs. Building-Tower Polygon:**
   - `BK-05` overlays its `Vastu Chakra`, `32`-division entrance ring, `45`-Devta grid, and `17`-zone evaluation directly onto the single flat interior boundary (`[BK-05 | p.005]`–`[BK-05 | p.011]`). It does not specify when to switch to the whole-tower polygon (`OQ-069`).
2. **Cantilevered / Recessed Balconies as Cuts vs. Extensions:**
   - Balconies in `E`, `N`, and `NNE` rate `IDEAL`, whereas `ESE`, `SE`, and `S` rate `DEFECT` (`RULE-BK05-0003`); whether balconies are included inside the flat polygon boundary when computing `BalanceUnit = 1.00` area shares (`RULE-BK05-0005`) is unstated (`OQ-066`, `OQ-069`).
3. **Shared Walls, Lifts, Corridors & Basement Parking:**
   - `BK-05` omits deterministic rules for shared neighboring-flat walls, lift/elevator proximity, corridor T-junctions, floor-number effects, and basement parking beneath ground-floor flats (`NOT_SPECIFIED_IN_BK05`, `OQ-069`).
4. **Cross-Book Conflicts & Sample-Report Quarantine (`CONFLICT-017`–`CONFLICT-019`, `OQ-065`–`OQ-068`):**
   - `CONFLICT-017` (`45`-Devta indexing starting `Surya` vs `BK-02` `Roga`, duplicate `Indra` in `OQ-065`), `CONFLICT-018` (`SSE` bedroom `DEFECT` and `NW` kitchen `IDEAL` vs `BK-02`), and `CONFLICT-019` (`WHITE`/`OFF_WHITE` neutral fallback vs `BK-03` `CREAM`-only) remain isolated via `engine_config.tradition_profile`.
   - All client horoscopes, numerology Lo Shu grids, satellite tilt measurements, visual-only therapy/gadget stickers (`OQ-067`), wider unstated Astro-Vastu orbs up to `173°` / `112.146°` (`OQ-068`), and marketing/consultation pages (`p.001`–`p.003`, `p.008`–`p.009`, `p.014`–`p.018`, `p.020`–`p.037`) were quarantined and excluded from deterministic rules.

---

### 6.6 Stage 12A — BK-06 Classical North Indian Edge Cases

- **Unit Scale Tri-Fork (`ADR-002` / `ADR-010`):** Physical `hasth` varies across `45.72 cm` (`ACHARYA_18IN`), `60.96 cm` (`VKP_24IN`), and `72.0 cm` (`MAYAMATA_72CM`).
- **Dual `Pind` `Aay` Formula (`ADR-009`):** `BK-06` prints both `Pind % 8` (`p.282`) and `(Pind * 9) % 8` (`p.300`); never blend silently.
- **Truncated Prose & Typo Gaps:** Ghee storage pair (`OQ-073`), qualitative landform/flaw counts (`OQ-074`), `64`/`81`/`100` grid table variation (`OQ-075`), and `shira` `0.5x` vs `1.5x` wording (`OQ-076`) remain explicitly tagged.
- **Quarantined Material:** Pure Muhurat astrology (`Ch.3`), temple idol sanctum rules (`Ch.6`), housewarming rituals (`Ch.10`), animal sacrifices, and ivory references (`p.1338–1339` disclaimer) are excluded from residential evaluation.

## 7. Stage 1 Scope & Feasibility Assessment

Verified metrics computed directly by `python scripts/verify_stage1.py` across all `160 / 160` split sequential pages of `BK-01` (`Handbook of Vastu`, B. Niranjan Babu):

| Metric | Verified Value |
| --- | --- |
| Split pages extracted & reviewed | `160 / 160` (`80` landscape PDF spreads; `9` low-text/blank pages = `5.63%`, OCR guard passed) |
| Atomic rules extracted (`RULE-BK01-0001`–`RULE-BK01-0201`) | `201` (`0` duplicates, `0` gaps, `100%` RAW↔Handbook parity) |
| `FULLY_DETERMINISTIC` rules | `167` (`83.08%`) |
| `NEEDS_QUANTIFICATION` rules | `34` (`16.92%`) |
| Verbatim quote verification | `201 / 201` exact matches (`0` mismatches) |
| Unique `inputs_required` schema fields (Section 3) | `374` (`100%` covered) |
| Functional Requirements (`FR-BK01-001`–`FR-BK01-125`) | `125` (`0` duplicates, `0` gaps) |
| Open Questions (`OPEN_QUESTIONS.md`) | `49` total (`6` active `BLOCKER`, `1` resolved `BLOCKER`, `23` `MEDIUM`, `19` `LOW`) |

| Architecture Module | Feasibility Rating | Concrete Justification |
| --- | --- | --- |
| Layer A: Input Capture & Validation (`FR-INP`) | `HIGH` | All `374` fields carry exact types, units, ranges, and enums in Section 3; zero external dependencies required. |
| Layer B: Computational Geometry & Orientation (`FR-GEO`) | `MEDIUM` | Centroid (`Brahmanabhi`), `9x9` grid, per-side `1/9` setbacks (`OQ-027` resolved), and tilted-plot `9`-grid projection (`RULE-BK01-0180`) are exact geometry; blocked on cardinal tilt tolerance (`OQ-007`), `Pitha`/`Pechaka` angular boundaries (`OQ-006`), and magnetic declination (`OQ-014`). |
| Layer B: Ayadi Shadvarga Math Engine (`FR-AYD`) | `MEDIUM` | Modulo equations for `Aya`, `Vyaya`, `Rksa`, `Yoni`, `Vara`, `Tithi`, and `Vayas` are trivial integer arithmetic, but unit scale conflict (`OQ-013`: `angula = 0.75 in` vs `3.0 cm`), parameter `c` ambiguity (`OQ-021`), and `Tithi` mod-30 folding (`OQ-022`) block production sign-off without explicit config defaults. |
| Layer C: Deterministic Rule Engine (`FR-RUL`, `FR-CLR`, `FR-REM`) | `MEDIUM` | `167 / 201` rules execute cleanly as pure boolean/lookup predicates, with explicit `EngineConfig` switches for major text conflicts; `34` rules need quantification (color RGB/hex `OQ-033`, distance/area thresholds `OQ-009`/`OQ-035`, missing OHT prose `OQ-038`), and numeric scoring cannot be enabled until `OQ-003` weights are supplied. |
| Layer D: Audit Report & Citation Renderer (`FR-OUT`) | `HIGH` | Every rule carries `[BK-01 | p.XXX]`, exact verbatim evidence, and linked `OQ-*` identifiers; canonical sorted JSON guarantees byte-identical offline rendering (`NFR-001`, `NFR-007`). |

### 7.2 Stage 2 — Combined Scope & Feasibility Audit (`BK-01 + BK-02`)

Verified metrics computed by `python scripts/verify_stage2.py` across `BK-01` (`160` split OCR pages) and `BK-02` (`83` native-text pages):

| Metric | Stage 1 (`BK-01`) | Stage 2 (`BK-02`) | Combined Total |
| --- | --- | --- | --- |
| Pages extracted & reviewed | `160 / 160` (OCR) | `83 / 83` (`native=83`, `ocr=0`) | `243 / 243` |
| Atomic rules extracted | `201` (`0001`–`0201`) | `27` (`0001`–`0027`) | `228` |
| `FULLY_DETERMINISTIC` rules | `167` (`83.08%`) | `24` (`88.89%`) | `191` (`83.77%`) |
| `NEEDS_QUANTIFICATION` rules | `34` (`16.92%`) | `3` (`11.11%`) | `37` (`16.23%`) |
| Verbatim quote verification | `201 / 201` exact | `27 / 27` exact | `228 / 228` exact |
| Functional Requirements (`FR-*`) | `125` (`FR-BK01-001`–`125`) | `13` (`FR-BK02-001`–`013`) | `138` |
| Cross-book conflicts (`CONFLICTS_LOG.md`) | — | `7` (`CONFLICT-001`–`007`) | `7` |
| Unique `inputs_required` fields | `374` | `28` new (`2` reused + `engine_config.tradition_profile`) | `402` (`403` Sec 3 rows) |
| Active `BLOCKER` open questions | `6` (+`1` resolved `OQ-016`) | `2` (`OQ-055`, `OQ-056`) | `8` active (`56` OQs total) |

| Stage 2 Module | Feasibility Rating | Concrete Justification |
| --- | --- | --- |
| Profile Dispatch & Conflict Engine (`FR-CFG`) | `HIGH` | Explicit `engine_config.tradition_profile`, `engine_config.zone_model`, and `engine_config.allow_zero_demolition_remedies` flags isolate all `7` conflicts cleanly with zero silent overrides. |
| 16-Zone Geometry, Bar Chart & Prakriti (`FR-Z16`, `FR-BAR`) | `HIGH` | Area centroid + magnetic declination, `6.25%` mean, halfway Lines of Balance, and Fire/Air/Water sums are exact closed-form math; pending minor confirmation of `22.5°` literal arc (`OQ-054`) and Prakriti ties (`OQ-051`). |
| 45-Devta Field Mapping (`FR-D45`) | `HIGH` | All `45` Devtas (`1..45`), roles, and zone spans are completely specified in `BK-02` `p.007`–`p.008` with zero gaps. |
| 32-Entrance Pada Verdicts (`FR-E32`) | `LOW` | Blocked by `OQ-055` (`BK-02` lacks 24 padas and entrance verdicts for all 8 listed padas); requires `BK-03` before coding verdict logic. |
| 5-Element Cycle & Balance Remedies (`FR-ELM`, `FR-REM2`) | `MEDIUM` | Element assignments (`16` zones), metal strips (`14` zones), and reversible Devta markers (`1.4–1.6 m`, no nails) are deterministic; blocked on missing element creation/destruction cycle (`OQ-056`), missing `E`/`W` palettes (`OQ-050`), and RGB/hex bounds (`OQ-052`). |
| Astro-Vastu Cusp & Hit Engine (`FR-Z16`, `FR-REM2`) | `HIGH` | Placidus sidereal Lahiri, sign→zone lookup, `4°` dual-sign orb, `±5°` directed forward hits, combustion orbs, and 12-house room mapping are 100% deterministic (requires local ephemeris integration during implementation). |

### 7.3 Stage 3 — Combined Scope & Feasibility Audit (`BK-01 + BK-02 + BK-03`)

Verified metrics computed by `python scripts/verify_stage3.py` across `BK-01` (`160` split OCR pages), `BK-02` (`83` native-text pages), and `BK-03` (`10` journal pages: `native=3`, `native+image_ocr=7`, `ocr=0`):

| Metric | Stage 1 (`BK-01`) | Stage 2 (`BK-02`) | Stage 3 (`BK-03`) | Combined Total |
| --- | --- | --- | --- | --- |
| Pages extracted & reviewed | `160 / 160` (OCR) | `83 / 83` (native) | `10 / 10` (`native=3`, `native+image_ocr=7`) | `253 / 253` |
| Atomic rules extracted | `201` (`0001`–`0201`) | `27` (`0001`–`0027`) | `22` (`0001`–`0022`) | `250` |
| `FULLY_DETERMINISTIC` rules | `167` (`83.08%`) | `24` (`88.89%`) | `16` (`72.73%`) | `207` (`82.80%`) |
| `NEEDS_QUANTIFICATION` rules | `34` (`16.92%`) | `3` (`11.11%`) | `6` (`27.27%`) | `43` (`17.20%`) |
| Verbatim quote verification | `201 / 201` exact | `27 / 27` exact | `22 / 22` exact | `250 / 250` exact |
| Functional Requirements (`FR-*`) | `125` (`FR-BK01-001`–`125`) | `13` (`FR-BK02-001`–`013`) | `4` (`FR-BK03-001`–`004`) | `142` |
| Cross-book conflicts (`CONFLICTS_LOG.md`) | — | `7` (`CONFLICT-001`–`007`) | `6` (`CONFLICT-008`–`013`) | `13` |
| Unique `inputs_required` fields | `374` | `28` new (`2` reused) | `4` new (`5` reused) | `406` (`406` Sec 3 rows) |
| Open Questions (`OPEN_QUESTIONS.md`) | `49` (`6` active, `1` resolved `BLOCKER`) | `7` (`2` `BLOCKER` -> both resolved by `BK-03`) | `4` (`0` `BLOCKER`, `4` `LOW`) | `60` (`6` active, `3` resolved `BLOCKER`; `26` `MEDIUM`; `25` `LOW`) |

| Stage 3 Module | Feasibility Rating | Concrete Justification |
| --- | --- | --- |
| Five-Element Cycle & Anti-Element Engine (`FR-ELM2`) | `HIGH` | `OQ-056` resolved in `BK-03` profile: full creation cycle (`SPACE -> WATER -> AIR -> FIRE -> EARTH -> SPACE`), element colors/shapes, and anti-element pairings are specified; only the `"so is earth"` wording (`OQ-057`) needs clarification. |
| 32-Entrance Pada Verdicts (`FR-E32`) | `HIGH` | Upgraded from `LOW` (Stage 2) to `HIGH`: `OQ-055` resolved in `BK-03` profile with all 32 verdicts (`E1`–`E8`, `S1`–`S8`, `W1`–`W8`, `N1`–`N8`) and explicit `11.25°` pada width (`OQ-054` partially resolved); dual-profile conflict against `BK-01` 9-part linear walls is isolated via `CONFLICT-010`. |
| Elemental Color Engine (`FR-CLR2`) | `MEDIUM` | Explicit zone suitability matrices cover `BLUE`, `GREEN`, `RED`, `YELLOW`, `WHITE`, universal `CREAM`, and `BLACK`=`WATER` (`OQ-050` resolved for `E`/`W` colors); held at `MEDIUM` pending RGB/hex/HSV definitions (`OQ-052`), `SW` omission in `YELLOW` (`OQ-060`), and `BK-01`/`BK-02` conflict isolation (`CONFLICT-011`–`013`). |

### 7.4 Stage 4 — Combined Scope & Feasibility Audit (`BK-01 + BK-02 + BK-03 + BK-04`)

Verified metrics computed by `python scripts/verify_stage4.py` across `BK-01` (`160` split OCR pages), `BK-02` (`83` native pages), `BK-03` (`10` journal pages), and `BK-04` (`5` pages, `native=0`, `native+image_ocr=5`, `ocr=0`):

| Metric | Stage 1 (`BK-01`) | Stage 2 (`BK-02`) | Stage 3 (`BK-03`) | Stage 4 (`BK-04`) | Combined Total |
| --- | --- | --- | --- | --- | --- |
| Pages extracted & reviewed | `160 / 160` | `83 / 83` | `10 / 10` | `5 / 5` (`native+image_ocr=5`) | `258 / 258` |
| Atomic rules extracted | `201` (`0001`–`0201`) | `27` (`0001`–`0027`) | `22` (`0001`–`0022`) | `7` (`0001`–`0007`) | `257` |
| `FULLY_DETERMINISTIC` rules | `167` (`83.08%`) | `24` (`88.89%`) | `16` (`72.73%`) | `3` (`42.86%`) | `210` (`81.71%`) |
| `NEEDS_QUANTIFICATION` rules | `34` (`16.92%`) | `3` (`11.11%`) | `6` (`27.27%`) | `4` (`57.14%`) | `47` (`18.29%`) |
| Verbatim quote verification | `201 / 201` exact | `27 / 27` exact | `22 / 22` exact | `7 / 7` exact | `257 / 257` exact |
| Functional Requirements (`FR-*`) | `125` | `13` | `4` | `3` (`FR-BK04-001`–`003`) | `145` |
| Cross-book conflicts (`CONFLICTS_LOG.md`) | — | `7` (`001`–`007`) | `6` (`008`–`013`) | `3` (`014`–`016`) | `16` |
| Unique `inputs_required` fields | `374` | `28` new (`2` reused) | `4` new (`5` reused) | `2` new (`8` reused) | `408` |
| Open Questions (`OPEN_QUESTIONS.md`) | `49` | `7` | `4` | `4` (`1` `MEDIUM`, `3` `LOW`) | `64` (`6` active, `3` resolved `BLOCKER`; `27` `MEDIUM`; `28` `LOW`) |

| Stage 4 Module | Feasibility Rating | Concrete Justification |
| --- | --- | --- |
| Calculation-Mode Toggle & North Anchor (`FR-GRD`) | `HIGH` | `engine_config.gridding_method` (`EQUAL_ANGLE_SHAKTI_CHAKRA`, `UNEQUAL_81_PADVINYAAS`, `CLASSICAL_9X9_LINEAR`) and `engine_config.north_anchor_mode` (`N4_N5_BOUNDARY_AT_0`, `N5_SOMA_BISECTED_AT_0`) cleanly isolate `CONFLICT-014`–`016` with exact angular lookup tables (`OQ-054` resolved). |
| Computational Geometry Engine — Square Plot (`FR-GRD`) | `HIGH` | Equal-angle (`22.5°`/`11.25°`) and unequal `81-Padvinyaas` (`24.8°`/`22.7°`/`23.1°`/`19.4°`, summing to `360.0°`) radial partitions execute in closed-form `O(1)` geometry; pending unrounded CAD formula note (`OQ-062`), Fig 9 threshold formula (`OQ-063`), and corner-zone multiplier (`OQ-064`). |
| Computational Geometry Engine — Rectangular/Arbitrary Plot (`FR-GRD`) | `MEDIUM` | Centered inner square `MIN(L, W)` is exact; Step-2 radial corner-extension projection lacks a published closed-form vector equation in `BK-04` (`OQ-061`). |

### 7.5 Stage 5 — Corpus-Complete Feasibility Audit (`BK-01` through `BK-05`)

Verified metrics computed by `python scripts/verify_stage5.py` across all five corpus sources (`295 / 295` pages):

| Metric | `BK-01` | `BK-02` | `BK-03` | `BK-04` | `BK-05` | Combined Corpus |
| --- | --- | --- | --- | --- | --- | --- |
| Pages extracted & reviewed | `160 / 160` | `83 / 83` | `10 / 10` | `5 / 5` | `37 / 37` (`native=26`, `native+image_ocr=11`) | `295 / 295` |
| Atomic rules extracted | `201` | `27` | `22` | `7` | `7` (`0001`–`0007`) | `264` |
| `FULLY_DETERMINISTIC` rules | `167` (`83.08%`) | `24` (`88.89%`) | `16` (`72.73%`) | `3` (`42.86%`) | `3` (`42.86%`) | `213` (`80.68%`) |
| `NEEDS_QUANTIFICATION` rules | `34` (`16.92%`) | `3` (`11.11%`) | `6` (`27.27%`) | `4` (`57.14%`) | `4` (`57.14%`) | `51` (`19.32%`) |
| Verbatim quote verification | `201 / 201` | `27 / 27` | `22 / 22` | `7 / 7` | `7 / 7` | `264 / 264` exact |
| Functional Requirements (`FR-*`) | `125` | `13` | `4` | `3` | `4` (`FR-BK05-001`–`004`) | `149` |
| Cross-book conflicts (`CONFLICTS_LOG.md`) | — | `7` (`001`–`007`) | `6` (`008`–`013`) | `3` (`014`–`016`) | `3` (`017`–`019`) | `19` |
| Unique `inputs_required` fields | `374` | `28` new (`2` reused) | `4` new (`5` reused) | `2` new (`8` reused) | `0` new (`11` reused) | `408` |
| Open Questions (`OPEN_QUESTIONS.md`) | `49` | `7` | `4` | `4` | `5` (`2` `MEDIUM`, `3` `LOW`) | `69` (`6` active, `3` resolved `BLOCKER`; `29` `MEDIUM`; `31` `LOW`) |

| Stage 5 Readiness Area | Rating | Concrete Justification |
| --- | --- | --- |
| Apartment Flat Profile (`FR-APT`) | `MEDIUM` | `17`-zone room/balcony matrix (`RULE-BK05-0003`, `0004`), `W6`/`W7` entrance check (`0001`), neutral white/off-white fallback (`0006`), and 5-plant whitelist (`0007`) execute cleanly with `0` new schema fields; lift, shared-wall, corridor T-junction, floor-number, and flat-vs-tower centroid rules are absent (`OQ-069`). |
| Stage 6 (`SRS v1.0` Freeze & Schema Canonicalization) | `FROZEN_READY_FOR_BUILD` | All `5` corpus books (`295` pages, `264` rules, `149` FRs, `19` conflicts, `17` PyYAML-verified fences) are compiled into `rules/rules_registry.json`. All `9` `BLOCKER` OQs are resolved (`3` by corpus sources, `6` by `ADR-001`–`ADR-006`). Active `BLOCKER` count is `0`. |

### 7.6 Stage 6 — SRS v1.0 Freeze Sign-Off

- **Status:** `FROZEN_READY_FOR_BUILD` (Git tag `v1.0-srs-freeze`)
- **Active `BLOCKER` Open Questions:** `0` (`9 / 9` closed: `OQ-016`, `OQ-055`, `OQ-056` by corpus sources; `OQ-003` [`ADR-001`], `OQ-013` [`ADR-002`], `OQ-021` [`ADR-003`], `OQ-025` [`ADR-004`], `OQ-031` [`ADR-005`], `OQ-047` [`ADR-006`] by ADRs).
- **Schema Normalization & Compression:** `408` raw `inputs_required` strings mapped `100%` via `schemas/field_alias_map.json` into **`93`** leaf fields in `schemas/property_input.schema.json`, **`25`** leaf fields in `schemas/engine_config.schema.json` (**`118`** total canonical input/config leaves, meeting `<= 120`), and **`17`** computed intermediate entries in `schemas/derived_fields.json`.
- **Compiled Rule Registry (`rules/rules_registry.json`):** `264` deterministic entries (`213` `STRICT_DETERMINISTIC` + `51` `ADVISORY_NEEDS_QUANTIFICATION`), sorted by `rule_id`, `content_sha256`: `fe7ed992b2a02173cd3b02d5585f779bc4fc1376acd5f681ab162b72a5be6ea1` (byte-identical across repeated runs).

---

### 7.7 Stage 12A — Corpus v1.1 Freeze Sign-Off (`BK-01` through `BK-06`)

- **Combined Corpus:** `6` sources (`BK-01`–`BK-06`), `1634` extracted pages (`295 + 1339`), **`319` rules** (`264` prior + `55` `BK-06`: `49` `FULLY_DETERMINISTIC`, `6` `NEEDS_QUANTIFICATION`).
- **Functional Requirements:** `169` total (`149` prior + `20` `FR-BK06-001`–`FR-BK06-020`).
- **Conflicts & ADRs:** `31` tracked cross-book conflicts (`CONFLICT-001`–`CONFLICT-031`), `11` ADRs (`ADR-001`–`ADR-011`), **`0` active `BLOCKER` OQs**.
- **Canonical Schema:** `96` `property_input` leaves (`93 + 3`), `27` `engine_config` leaves (`25 + 2`), `19` `derived_fields` entries (`17 + 2`).
- **Feasibility Rating:** `HIGH` across `BK-06` geometry, `Pind` Ayadi math, doors, `Grihavinyas`, water/trees, `Shailya`, and `Vedh` checks; Stage 12B implements all `RULE-BK06-*` evaluators and Studio preset `CLASSICAL_NORTH_VISHWAKARMA`.

## 8. Traceability Matrix

| Domain | FR IDs | Rule IDs | Source Page Citations |
| --- | --- | --- | --- |
| `WATER_FIRE` | `FR-BK01-001`, `FR-BK01-002`, `FR-BK01-005`, `FR-BK01-045`–`FR-BK01-047`, `FR-BK01-061`, `FR-BK01-064`, `FR-BK01-076`, `FR-BK01-089`, `FR-BK01-118` | `RULE-BK01-0001`, `RULE-BK01-0002`, `RULE-BK01-0005`, `RULE-BK01-0071`–`RULE-BK01-0076`, `RULE-BK01-0113`, `RULE-BK01-0122`, `RULE-BK01-0142`, `RULE-BK01-0159`, `RULE-BK01-0198` | `[BK-01 | p.015]`, `[BK-01 | p.018]`, `[BK-01 | p.062]`–`[BK-01 | p.065]`, `[BK-01 | p.085]`, `[BK-01 | p.088]`, `[BK-01 | p.089]`, `[BK-01 | p.102]`, `[BK-01 | p.116]`, `[BK-01 | p.117]`, `[BK-01 | p.152]` |
| `PROPORTION_AYADI` | `FR-BK01-003`, `FR-BK01-013`, `FR-BK01-025`, `FR-BK01-030`, `FR-BK01-032`–`FR-BK01-034`, `FR-BK01-036`–`FR-BK01-039`, `FR-BK01-050`, `FR-BK01-057`, `FR-BK01-083`, `FR-BK01-084`, `FR-BK01-088`, `FR-BK01-093`, `FR-BK01-099`, `FR-BK01-104`, `FR-BK01-108` | `RULE-BK01-0003`, `RULE-BK01-0016`, `RULE-BK01-0044`, `RULE-BK01-0049`–`RULE-BK01-0057`, `RULE-BK01-0059`–`RULE-BK01-0063`, `RULE-BK01-0081`, `RULE-BK01-0101`, `RULE-BK01-0154`, `RULE-BK01-0158`, `RULE-BK01-0160`, `RULE-BK01-0167`–`RULE-BK01-0169`, `RULE-BK01-0181`, `RULE-BK01-0182`, `RULE-BK01-0187` | `[BK-01 | p.017]`, `[BK-01 | p.026]`, `[BK-01 | p.039]`, `[BK-01 | p.044]`, `[BK-01 | p.045]`, `[BK-01 | p.047]`–`[BK-01 | p.054]`, `[BK-01 | p.068]`, `[BK-01 | p.076]`, `[BK-01 | p.114]`, `[BK-01 | p.115]`, `[BK-01 | p.118]`, `[BK-01 | p.119]`, `[BK-01 | p.128]`, `[BK-01 | p.129]`, `[BK-01 | p.135]`, `[BK-01 | p.136]`, `[BK-01 | p.139]` |
| `MANDALA` | `FR-BK01-004`, `FR-BK01-008`, `FR-BK01-009`, `FR-BK01-040`, `FR-BK01-053`, `FR-BK01-102`, `FR-BK01-110` | `RULE-BK01-0004`, `RULE-BK01-0008`, `RULE-BK01-0014`, `RULE-BK01-0064`, `RULE-BK01-0066`, `RULE-BK01-0092`, `RULE-BK01-0176`, `RULE-BK01-0189` | `[BK-01 | p.017]`, `[BK-01 | p.022]`, `[BK-01 | p.025]`, `[BK-01 | p.056]`, `[BK-01 | p.058]`, `[BK-01 | p.070]`, `[BK-01 | p.133]`, `[BK-01 | p.144]` |
| `ORIENTATION` | `FR-BK01-007`, `FR-BK01-012`, `FR-BK01-023`, `FR-BK01-024`, `FR-BK01-029`, `FR-BK01-035`, `FR-BK01-042`, `FR-BK01-043`, `FR-BK01-098` | `RULE-BK01-0007`, `RULE-BK01-0015`, `RULE-BK01-0020`, `RULE-BK01-0043`, `RULE-BK01-0045`–`RULE-BK01-0047`, `RULE-BK01-0058`, `RULE-BK01-0067`, `RULE-BK01-0068`, `RULE-BK01-0180` | `[BK-01 | p.021]`, `[BK-01 | p.022]`, `[BK-01 | p.026]`, `[BK-01 | p.027]`, `[BK-01 | p.039]`–`[BK-01 | p.041]`, `[BK-01 | p.050]`, `[BK-01 | p.059]`, `[BK-01 | p.060]`, `[BK-01 | p.134]`, `[BK-01 | p.135]` |
| `PLOT` | `FR-BK01-010`, `FR-BK01-011`, `FR-BK01-016`, `FR-BK01-018`, `FR-BK01-019`, `FR-BK01-027`, `FR-BK01-044`, `FR-BK01-048`, `FR-BK01-086`, `FR-BK01-109`, `FR-BK01-112` | `RULE-BK01-0009`–`RULE-BK01-0013`, `RULE-BK01-0022`, `RULE-BK01-0024`, `RULE-BK01-0026`–`RULE-BK01-0028`, `RULE-BK01-0040`, `RULE-BK01-0042`, `RULE-BK01-0069`, `RULE-BK01-0070`, `RULE-BK01-0077`, `RULE-BK01-0079`, `RULE-BK01-0080`, `RULE-BK01-0091`, `RULE-BK01-0157`, `RULE-BK01-0188`, `RULE-BK01-0191`, `RULE-BK01-0193` | `[BK-01 | p.023]`, `[BK-01 | p.028]`, `[BK-01 | p.029]`, `[BK-01 | p.031]`, `[BK-01 | p.037]`, `[BK-01 | p.038]`, `[BK-01 | p.060]`, `[BK-01 | p.066]`, `[BK-01 | p.067]`, `[BK-01 | p.070]`, `[BK-01 | p.115]`, `[BK-01 | p.144]`, `[BK-01 | p.146]`, `[BK-01 | p.148]` |
| `ENTRANCE` | `FR-BK01-049`, `FR-BK01-055`, `FR-BK01-056`, `FR-BK01-058`–`FR-BK01-061`, `FR-BK01-082`, `FR-BK01-086`, `FR-BK01-101`, `FR-BK01-105`, `FR-BK01-107`, `FR-BK01-111`, `FR-BK01-113`, `FR-BK01-119` | `RULE-BK01-0078`, `RULE-BK01-0094`–`RULE-BK01-0100`, `RULE-BK01-0102`–`RULE-BK01-0107`, `RULE-BK01-0110`, `RULE-BK01-0115`, `RULE-BK01-0150`, `RULE-BK01-0153`, `RULE-BK01-0174`, `RULE-BK01-0175`, `RULE-BK01-0177`, `RULE-BK01-0183`, `RULE-BK01-0184`, `RULE-BK01-0186`, `RULE-BK01-0190`, `RULE-BK01-0192`, `RULE-BK01-0199` | `[BK-01 | p.066]`, `[BK-01 | p.074]`–`[BK-01 | p.079]`, `[BK-01 | p.083]`, `[BK-01 | p.085]`, `[BK-01 | p.109]`, `[BK-01 | p.114]`, `[BK-01 | p.132]`, `[BK-01 | p.133]`, `[BK-01 | p.136]`, `[BK-01 | p.137]`, `[BK-01 | p.139]`, `[BK-01 | p.144]`, `[BK-01 | p.146]`, `[BK-01 | p.152]` |
| `ROOM_PLACEMENT` | `FR-BK01-041`, `FR-BK01-051`, `FR-BK01-052`, `FR-BK01-062`–`FR-BK01-065`, `FR-BK01-069`, `FR-BK01-070`, `FR-BK01-073`, `FR-BK01-074`, `FR-BK01-076`, `FR-BK01-077`, `FR-BK01-081`, `FR-BK01-086`, `FR-BK01-090`, `FR-BK01-095`, `FR-BK01-106`, `FR-BK01-114`, `FR-BK01-115`, `FR-BK01-120`, `FR-BK01-121` | `RULE-BK01-0065`, `RULE-BK01-0082`–`RULE-BK01-0090`, `RULE-BK01-0116`, `RULE-BK01-0119`, `RULE-BK01-0121`, `RULE-BK01-0124`, `RULE-BK01-0128`, `RULE-BK01-0131`, `RULE-BK01-0135`, `RULE-BK01-0138`, `RULE-BK01-0143`, `RULE-BK01-0144`, `RULE-BK01-0148`, `RULE-BK01-0152`, `RULE-BK01-0161`, `RULE-BK01-0171`, `RULE-BK01-0185`, `RULE-BK01-0194`, `RULE-BK01-0195`, `RULE-BK01-0200`, `RULE-BK01-0201` | `[BK-01 | p.057]`, `[BK-01 | p.068]`, `[BK-01 | p.069]`, `[BK-01 | p.086]`–`[BK-01 | p.090]`, `[BK-01 | p.092]`, `[BK-01 | p.094]`, `[BK-01 | p.095]`, `[BK-01 | p.098]`, `[BK-01 | p.100]`, `[BK-01 | p.102]`, `[BK-01 | p.103]`, `[BK-01 | p.107]`, `[BK-01 | p.113]`, `[BK-01 | p.119]`, `[BK-01 | p.130]`, `[BK-01 | p.138]`, `[BK-01 | p.148]`, `[BK-01 | p.150]`, `[BK-01 | p.154]`, `[BK-01 | p.155]` |
| `FIXTURE` | `FR-BK01-060`–`FR-BK01-063`, `FR-BK01-065`, `FR-BK01-068`–`FR-BK01-070`, `FR-BK01-072`–`FR-BK01-074`, `FR-BK01-078`, `FR-BK01-081`, `FR-BK01-086`, `FR-BK01-090`, `FR-BK01-094`, `FR-BK01-103`, `FR-BK01-116`, `FR-BK01-117` | `RULE-BK01-0108`, `RULE-BK01-0109`, `RULE-BK01-0111`, `RULE-BK01-0114`, `RULE-BK01-0117`, `RULE-BK01-0120`, `RULE-BK01-0125`, `RULE-BK01-0127`, `RULE-BK01-0129`, `RULE-BK01-0132`, `RULE-BK01-0134`, `RULE-BK01-0136`, `RULE-BK01-0139`, `RULE-BK01-0145`, `RULE-BK01-0146`, `RULE-BK01-0149`, `RULE-BK01-0155`, `RULE-BK01-0162`, `RULE-BK01-0170`, `RULE-BK01-0178`, `RULE-BK01-0179`, `RULE-BK01-0196`, `RULE-BK01-0197` | `[BK-01 | p.082]`, `[BK-01 | p.083]`, `[BK-01 | p.085]`–`[BK-01 | p.087]`, `[BK-01 | p.090]`–`[BK-01 | p.095]`, `[BK-01 | p.097]`, `[BK-01 | p.099]`, `[BK-01 | p.100]`, `[BK-01 | p.104]`, `[BK-01 | p.107]`, `[BK-01 | p.115]`, `[BK-01 | p.120]`, `[BK-01 | p.129]`, `[BK-01 | p.134]`, `[BK-01 | p.151]` |
| `COLOR` | `FR-BK01-066`, `FR-BK01-067`, `FR-BK01-071`, `FR-BK01-075` | `RULE-BK01-0118`, `RULE-BK01-0123`, `RULE-BK01-0126`, `RULE-BK01-0130`, `RULE-BK01-0133`, `RULE-BK01-0137`, `RULE-BK01-0140` | `[BK-01 | p.086]`, `[BK-01 | p.088]`, `[BK-01 | p.090]`, `[BK-01 | p.093]`, `[BK-01 | p.095]`, `[BK-01 | p.099]`, `[BK-01 | p.100]` |
| `SLOPE_LEVEL` | `FR-BK01-014`, `FR-BK01-020`, `FR-BK01-021`, `FR-BK01-054`, `FR-BK01-061`, `FR-BK01-080`, `FR-BK01-100` | `RULE-BK01-0017`, `RULE-BK01-0018`, `RULE-BK01-0023`, `RULE-BK01-0029`, `RULE-BK01-0030`, `RULE-BK01-0093`, `RULE-BK01-0112`, `RULE-BK01-0147`, `RULE-BK01-0173` | `[BK-01 | p.027]`, `[BK-01 | p.029]`, `[BK-01 | p.032]`, `[BK-01 | p.033]`, `[BK-01 | p.073]`, `[BK-01 | p.084]`, `[BK-01 | p.106]`, `[BK-01 | p.131]` |
| `SURROUNDINGS` | `FR-BK01-015`, `FR-BK01-022`, `FR-BK01-026`, `FR-BK01-085`, `FR-BK01-091`, `FR-BK01-096` | `RULE-BK01-0019`, `RULE-BK01-0025`, `RULE-BK01-0031`–`RULE-BK01-0039`, `RULE-BK01-0151`, `RULE-BK01-0163`, `RULE-BK01-0164`, `RULE-BK01-0172` | `[BK-01 | p.027]`, `[BK-01 | p.030]`, `[BK-01 | p.034]`, `[BK-01 | p.036]`, `[BK-01 | p.112]`, `[BK-01 | p.113]`, `[BK-01 | p.121]`, `[BK-01 | p.122]`, `[BK-01 | p.130]` |
| `REMEDY` | `FR-BK01-006`, `FR-BK01-017`, `FR-BK01-028`, `FR-BK01-031`, `FR-BK01-079`, `FR-BK01-087`, `FR-BK01-092`, `FR-BK01-097` | `RULE-BK01-0006`, `RULE-BK01-0021`, `RULE-BK01-0041`, `RULE-BK01-0048`, `RULE-BK01-0141`, `RULE-BK01-0156`, `RULE-BK01-0165`, `RULE-BK01-0166` | `[BK-01 | p.019]`, `[BK-01 | p.027]`, `[BK-01 | p.038]`, `[BK-01 | p.042]`, `[BK-01 | p.101]`, `[BK-01 | p.115]`, `[BK-01 | p.122]`, `[BK-01 | p.126]` |

### 8.2 Stage 2 — BK-02 Traceability Matrix

| Domain | FR IDs | Rule IDs | Conflicts | Source Pages |
| --- | --- | --- | --- | --- |
| `ORIENTATION` | `FR-BK02-001`, `FR-BK02-002`, `FR-BK02-009`, `FR-BK02-010` | `RULE-BK02-0001`, `RULE-BK02-0006`, `RULE-BK02-0015`, `RULE-BK02-0017`, `RULE-BK02-0018`, `RULE-BK02-0019`, `RULE-BK02-0020` | `NONE` | `[BK-02 | p.003]`, `[BK-02 | p.005]`, `[BK-02 | p.014]`, `[BK-02 | p.016]`, `[BK-02 | p.032]`, `[BK-02 | p.033]`, `[BK-02 | p.038]` |
| `BAR_CHART` | `FR-BK02-001`, `FR-BK02-003` | `RULE-BK02-0002`, `RULE-BK02-0003` | `NONE` | `[BK-02 | p.003]`, `[BK-02 | p.004]` |
| `PRAKRITI` | `FR-BK02-006` | `RULE-BK02-0008` | `NONE` | `[BK-02 | p.006]` |
| `ZONE_16` | `FR-BK02-004`, `FR-BK02-008`, `FR-BK02-009`, `FR-BK02-011` | `RULE-BK02-0004`, `RULE-BK02-0007`, `RULE-BK02-0013`, `RULE-BK02-0014`, `RULE-BK02-0016`, `RULE-BK02-0021`, `RULE-BK02-0023` | `CONFLICT-006` | `[BK-02 | p.004]`, `[BK-02 | p.006]`, `[BK-02 | p.011]`, `[BK-02 | p.015]`, `[BK-02 | p.065]`, `[BK-02 | p.066]` |
| `ENTRANCE_32` | `FR-BK02-011` | `RULE-BK02-0022` | `NONE` | `[BK-02 | p.065]` |
| `DEVTA_45` | `FR-BK02-007` | `RULE-BK02-0009`, `RULE-BK02-0010` | `CONFLICT-006` | `[BK-02 | p.007]`, `[BK-02 | p.008]` |
| `ROOM_PLACEMENT` | `FR-BK02-001`, `FR-BK02-005`, `FR-BK02-012` | `RULE-BK02-0005`, `RULE-BK02-0025` | `CONFLICT-001`, `CONFLICT-002`, `CONFLICT-003`, `CONFLICT-004`, `CONFLICT-005`, `CONFLICT-007` | `[BK-02 | p.004]`, `[BK-02 | p.077]` |
| `COLOR` | `FR-BK02-008` | `RULE-BK02-0011` | `CONFLICT-006` | `[BK-02 | p.009]` |
| `REMEDY` | `FR-BK02-008`, `FR-BK02-012`, `FR-BK02-013` | `RULE-BK02-0012`, `RULE-BK02-0024`, `RULE-BK02-0026`, `RULE-BK02-0027` | `CONFLICT-006` | `[BK-02 | p.010]`, `[BK-02 | p.076]`, `[BK-02 | p.082]` |

### 8.3 Stage 3 — BK-03 Traceability Matrix

| Domain | FR IDs | Rule IDs | Conflicts | Source Pages |
| --- | --- | --- | --- | --- |
| `ELEMENT_CYCLE` | `FR-BK03-001` | `RULE-BK03-0002`, `RULE-BK03-0003`, `RULE-BK03-0004`, `RULE-BK03-0005`, `RULE-BK03-0006`, `RULE-BK03-0007` | `NONE` | `[BK-03 | p.002]`, `[BK-03 | p.003]` |
| `ZONE_16` | `FR-BK03-002`, `FR-BK03-003` | `RULE-BK03-0008`, `RULE-BK03-0009` | `CONFLICT-001`, `CONFLICT-008`, `CONFLICT-009` | `[BK-03 | p.003]`, `[BK-03 | p.004]` |
| `ENTRANCE_32` | `FR-BK03-003` | `RULE-BK03-0010`, `RULE-BK03-0011`, `RULE-BK03-0012`, `RULE-BK03-0013`, `RULE-BK03-0014` | `CONFLICT-010` | `[BK-03 | p.004]`, `[BK-03 | p.005]`, `[BK-03 | p.006]`, `[BK-03 | p.007]` |
| `COLOR` | `FR-BK03-002`, `FR-BK03-004` | `RULE-BK03-0001`, `RULE-BK03-0015`, `RULE-BK03-0016`, `RULE-BK03-0017`, `RULE-BK03-0018`, `RULE-BK03-0019`, `RULE-BK03-0020`, `RULE-BK03-0021`, `RULE-BK03-0022` | `CONFLICT-011`, `CONFLICT-012`, `CONFLICT-013` | `[BK-03 | p.001]`, `[BK-03 | p.007]`, `[BK-03 | p.008]`, `[BK-03 | p.009]` |

### 8.4 Stage 4 — BK-04 Traceability Matrix

| Domain | FR IDs | Rule IDs | Conflicts | Source Pages |
| --- | --- | --- | --- | --- |
| `GRIDDING_GEOMETRY` | `FR-BK04-001`, `FR-BK04-002` | `RULE-BK04-0001`, `RULE-BK04-0004` | `CONFLICT-014` | `[BK-04 | p.001]`, `[BK-04 | p.002]` |
| `ORIENTATION` | `FR-BK04-001` | `RULE-BK04-0003` | `CONFLICT-015` | `[BK-04 | p.002]` |
| `ZONE_16` | `FR-BK04-001` | `RULE-BK04-0005` | `CONFLICT-014` | `[BK-04 | p.003]` |
| `BAR_CHART` | `FR-BK04-002`, `FR-BK04-003` | `RULE-BK04-0002`, `RULE-BK04-0006`, `RULE-BK04-0007` | `CONFLICT-014`, `CONFLICT-016` | `[BK-04 | p.002]`, `[BK-04 | p.003]`, `[BK-04 | p.004]` |

### 8.5 Stage 5 — BK-05 Traceability Matrix

| Domain | FR IDs | Rule IDs | Conflicts | Source Pages |
| --- | --- | --- | --- | --- |
| `ENTRANCE_32` | `FR-BK05-001` | `RULE-BK05-0001` | `NONE` | `[BK-05 | p.007]` |
| `APARTMENT_FLAT` | `FR-BK05-002` | `RULE-BK05-0002` | `CONFLICT-017` | `[BK-05 | p.010]` |
| `BALCONY_CUT` | `FR-BK05-002` | `RULE-BK05-0003` | `NONE` | `[BK-05 | p.011]` |
| `ROOM_PLACEMENT` | `FR-BK05-002` | `RULE-BK05-0004` | `CONFLICT-001`, `CONFLICT-018` | `[BK-05 | p.011]` |
| `SCORING` | `FR-BK05-002` | `RULE-BK05-0005` | `NONE` | `[BK-05 | p.012]` |
| `COLOR` | `FR-BK05-003` | `RULE-BK05-0006` | `CONFLICT-019` | `[BK-05 | p.013]` |
| `REMEDY` | `FR-BK05-004` | `RULE-BK05-0007` | `NONE` | `[BK-05 | p.019]` |

---

### 8.6 Stage 12A — BK-06 Traceability Matrix

| Domain | FR IDs | Rule IDs | Conflicts | Source Pages |
| --- | --- | --- | --- | --- |
| `COLOR` | `FR-BK06-018` | `RULE-BK06-0048` | `NONE` | `[BK-06 | p.1317]` |
| `ENTRANCE` | `FR-BK06-014`, `FR-BK06-015`, `FR-BK06-016` | `RULE-BK06-0032`, `RULE-BK06-0033`, `RULE-BK06-0034`, `RULE-BK06-0035`, `RULE-BK06-0036`, `RULE-BK06-0037`, `RULE-BK06-0038`, `RULE-BK06-0039`, `RULE-BK06-0040` | `CONFLICT-026`, `CONFLICT-027` | `[BK-06 | p.870]`, `[BK-06 | p.921]`, `[BK-06 | p.943]`, `[BK-06 | p.955]`, `[BK-06 | p.958]`, `[BK-06 | p.959]`, `[BK-06 | p.961]`, `[BK-06 | p.964]`, `[BK-06 | p.965]` |
| `MANDALA` | `FR-BK06-011`, `FR-BK06-012`, `FR-BK06-013`, `FR-BK06-017` | `RULE-BK06-0026`, `RULE-BK06-0027`, `RULE-BK06-0028`, `RULE-BK06-0029`, `RULE-BK06-0030`, `RULE-BK06-0044` | `CONFLICT-025`, `CONFLICT-030` | `[BK-06 | p.367]`, `[BK-06 | p.435]`, `[BK-06 | p.540]`, `[BK-06 | p.582]`, `[BK-06 | p.589]`, `[BK-06 | p.970]` |
| `ORIENTATION` | `FR-BK06-011`, `FR-BK06-013` | `RULE-BK06-0025`, `RULE-BK06-0031` | `CONFLICT-030` | `[BK-06 | p.1093]`, `[BK-06 | p.935]` |
| `PLOT` | `FR-BK06-001`, `FR-BK06-003`, `FR-BK06-004`, `FR-BK06-007`, `FR-BK06-009` | `RULE-BK06-0001`, `RULE-BK06-0003`, `RULE-BK06-0004`, `RULE-BK06-0005`, `RULE-BK06-0006`, `RULE-BK06-0014`, `RULE-BK06-0017`, `RULE-BK06-0018`, `RULE-BK06-0019`, `RULE-BK06-0020`, `RULE-BK06-0021` | `CONFLICT-031` | `[BK-06 | p.112]`, `[BK-06 | p.119]`, `[BK-06 | p.121]`, `[BK-06 | p.1246]`, `[BK-06 | p.1261]`, `[BK-06 | p.1267]`, `[BK-06 | p.1280]`, `[BK-06 | p.128]`, `[BK-06 | p.1295]`, `[BK-06 | p.143]`, `[BK-06 | p.399]` |
| `PROPORTION_AYADI` | `FR-BK06-019` | `RULE-BK06-0049`, `RULE-BK06-0050`, `RULE-BK06-0051`, `RULE-BK06-0052`, `RULE-BK06-0053` | `CONFLICT-020`, `CONFLICT-021`, `CONFLICT-029` | `[BK-06 | p.301]`, `[BK-06 | p.340]`, `[BK-06 | p.358]`, `[BK-06 | p.514]`, `[BK-06 | p.538]` |
| `REMEDY` | `FR-BK06-020` | `RULE-BK06-0054`, `RULE-BK06-0055` | `NONE` | `[BK-06 | p.1209]`, `[BK-06 | p.1311]` |
| `ROOM_PLACEMENT` | `FR-BK06-017` | `RULE-BK06-0041`, `RULE-BK06-0042`, `RULE-BK06-0043`, `RULE-BK06-0045` | `CONFLICT-023`, `CONFLICT-024` | `[BK-06 | p.344]`, `[BK-06 | p.350]`, `[BK-06 | p.432]`, `[BK-06 | p.521]` |
| `SLOPE_LEVEL` | `FR-BK06-006` | `RULE-BK06-0013`, `RULE-BK06-0024` | `CONFLICT-022` | `[BK-06 | p.1274]`, `[BK-06 | p.236]` |
| `SOIL_SITE` | `FR-BK06-002`, `FR-BK06-005` | `RULE-BK06-0002`, `RULE-BK06-0007`, `RULE-BK06-0008`, `RULE-BK06-0009`, `RULE-BK06-0010`, `RULE-BK06-0011`, `RULE-BK06-0012` | `NONE` | `[BK-06 | p.118]`, `[BK-06 | p.145]`, `[BK-06 | p.146]`, `[BK-06 | p.147]`, `[BK-06 | p.149]`, `[BK-06 | p.152]`, `[BK-06 | p.154]` |
| `TREES_SURROUNDINGS` | `FR-BK06-008`, `FR-BK06-010` | `RULE-BK06-0015`, `RULE-BK06-0016`, `RULE-BK06-0022`, `RULE-BK06-0023` | `NONE` | `[BK-06 | p.1020]`, `[BK-06 | p.1041]`, `[BK-06 | p.1305]`, `[BK-06 | p.1315]` |
| `WATER_FIRE` | `FR-BK06-018` | `RULE-BK06-0046`, `RULE-BK06-0047` | `CONFLICT-028` | `[BK-06 | p.984]`, `[BK-06 | p.998]` |

---

## 9. Frozen Engineering Architecture & Implementation Roadmap (Stage 7+)

### 9.1 Locked Reference Repository Layout (Stage 7+)

Application code begins strictly in Stage 7 under this pure offline Python `3.12+` architecture (`ADR-008`, zero network, database, or LLM dependencies inside `vastu_core`):

```text
src/vastu_core/
  geometry/          # Polygon centroid, True North wrap (0/360), Shakti Chakra (22.5/11.25), 81-Padvinyaas projection, cuts/extensions bar chart
  ayadi/             # Exact integer modulo Ayadi Shadvarga & Vayas calculator (ADR-002 hasta_standard, ADR-003 ayadi_c_parameter)
  rules/             # Registry loader (rules/rules_registry.json) & pure predicate evaluator (PropertyInput, EngineConfig) -> AuditReport
  colors/            # 5-element cycle, 16-zone suitability matrices, room-vs-element precedence (CONFLICT-011..013, CONFLICT-019)
  remedies/          # Structural vs zero-demolition remedy planner with cross-rule conflict flagging (CONFLICT-006)
  cli.py             # Offline JSON-in / JSON-out runner validating against schemas/*.schema.json
tests/
  golden/            # Golden-file pytest fixtures covering all 264 rules, 19 conflict toggles, 6 ADR toggles, 0/360 wrap, 1:1 vs 1:2 plots
```

### 9.2 Frozen Canonical Contracts

- **Input Payload:** [property_input.schema.json](../schemas/property_input.schema.json) (JSON Schema Draft 2020-12, `93` leaf fields)
- **Configuration & Presets:** [engine_config.schema.json](../schemas/engine_config.schema.json) (JSON Schema Draft 2020-12, `25` leaf fields; presets: `MODERN_16ZONE_DEFAULT`, `CLASSICAL_NIRANJAN_BABU`, `ELEMENTAL_COLOR_STRICT`, `APPLIEDVASTU_APARTMENT`, `DUAL_GRID_COMPARE`, `CUSTOM`)
- **Output Contract:** [audit_report.schema.json](../schemas/audit_report.schema.json) (JSON Schema Draft 2020-12)
- **Intermediate Fields:** [derived_fields.json](../schemas/derived_fields.json) (`17` computed fields)
- **Alias Normalization:** [field_alias_map.json](../schemas/field_alias_map.json) (`408 / 408` raw inputs mapped)
- **Compiled Rule Registry:** [rules_registry.json](../rules/rules_registry.json) (`264` rules, `content_sha256: fe7ed992b2a02173cd3b02d5585f779bc4fc1376acd5f681ab162b72a5be6ea1`)
- **Architecture Decisions:** [ADR.md](./ADR.md) (`ADR-001`–`ADR-008`)

### 9.3 Phased Build Milestones (Stage 7–9)

1. **Stage 7 — Milestone 1 (Core Geometry + 16-Zone/32-Entrance + Color Engine):** Implement `src/vastu_core/` geometry, color, evaluator, and CLI validating against `property_input.schema.json`, `engine_config.schema.json`, and `audit_report.schema.json`; ship `pytest` golden-file regression suite verifying byte-identical determinism (`NFR-001`, `NFR-007`).
2. **Stage 8 — Milestone 2 (Classical 8-Dir, Ayadi Math, Multi-Tradition Diff & What-If Simulator):** Complete all `264`-rule evaluators, `BK-01` Ayadi module (`ADR-002`, `ADR-003`), `81`-Padvinyaas vs. Shakti Chakra side-by-side comparison (`CONFLICT-014`–`CONFLICT-016`), and What-If remedy delta simulation.
3. **Stage 9 — Milestone 3 (Interactive Floor-Plan Studio UI):** Build a dark, minimal interactive studio supporting floor-plan upload, polygon/room tracing, True North compass alignment, live 16-zone / 32-entrance Shakti Chakra overlay, room color swatches (presentation layer isolated per `ADR-007`), and deterministic PDF/JSON consultant export.
