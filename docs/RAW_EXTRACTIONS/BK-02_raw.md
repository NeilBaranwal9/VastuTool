# Raw Atomic Rule Extractions — BK-02 (16-Zone Vastu Reference)

Source: `books/BK-02_16zone_vastu_reference.pdf` (`BK-02`)  
Tradition Profile: `BK-02:Modern_16Zone_32Entrance`  
Sample-Report Quarantine: Universal rules, formulas, lookup definitions, and remedy rules only (zero client names, addresses, property areas, or client-specific verdicts).

```yaml
- rule_id: "RULE-BK02-0001"
  title: "Plot centroid and True North via compass reading plus magnetic declination"
  domain: "ORIENTATION"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.polygon_vertices"
    - "orientation.compass_top_edge_deg"
    - "orientation.magnetic_declination_deg"
  condition_expression: "center = area_centroid(plot.polygon_vertices); true_north_bearing = (orientation.compass_top_edge_deg + orientation.magnetic_declination_deg) MOD 360.0"
  formula_expression: "center = centroid(boundary); true_north_deg = (compass_top_edge_deg + magnetic_declination_deg) % 360"
  evaluation:
    status: "FORMULA"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Computes plot centre as the centre of area of the boundary polygon and adjusts the plan top-edge compass bearing by magnetic declination to obtain true North (answers BK-01 OQ-014 in BK-02 profile only)."
  recommendations:
    allowed_values: ["area centroid of closed boundary", "true North with magnetic declination"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  conflicts_with: ["NONE"]
  source_page: 3
  citation: "[BK-02 | p.003]"
  verbatim_quote: "Centre: centre of area of the boundary Compass reading of the plan's top edge:"
  book_rationale: "BK-02 anchors Shakti Chakra rays at the polygon area centroid and explicitly applies magnetic declination for true North."

- rule_id: "RULE-BK02-0002"
  title: "Sixteen-zone ideal mean share (6.25%) and 8-direction 45-degree overlay"
  domain: "BAR_CHART"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "zone.all_16_area_shares_pct"
    - "engine_config.zone_model"
  condition_expression: "ideal_mean_pct = 100.0 / 16.0 (= 6.25); direction_8_arc_deg = 45.0; zone_16_count = 16"
  formula_expression: "ideal_mean_pct = 6.25%; direction_8_width = 45 deg"
  evaluation:
    status: "FORMULA"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Divides the 360-degree plot into 16 zones overlaid on eight 45-degree directions, defining 6.25% as the ideal mean area share per zone."
  recommendations:
    allowed_values: ["16 zones", "6.25% ideal mean"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  conflicts_with: ["NONE"]
  source_page: 3
  citation: "[BK-02 | p.003]"
  verbatim_quote: "Solid lines: the 16 zones. Dotted lines: the 8 directions, each 45° wide."
  book_rationale: "BK-02 overlays 16 equal angular zone lines onto the eight 45-degree cardinal and intercardinal directions."

- rule_id: "RULE-BK02-0003"
  title: "Lines of balance formula for 16-zone cut, balanced, and extension classification"
  domain: "BAR_CHART"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "zone.code_16"
    - "zone.area_share_pct"
    - "zone.all_16_area_shares_pct"
  condition_expression: "min_line = (6.25 + MIN(all_16_area_shares_pct)) / 2.0; max_line = (6.25 + MAX(all_16_area_shares_pct)) / 2.0; IF area_share_pct < min_line THEN 'CUT' ELSE IF area_share_pct > max_line THEN 'EXTENSION' ELSE 'BALANCED'"
  formula_expression: "min_line = (6.25 + min_share) / 2; max_line = (6.25 + max_share) / 2"
  evaluation:
    status: "FORMULA"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Sets lower and upper lines of balance halfway between the 6.25% ideal mean and the smallest/largest zone share; below lower line is a Cut, above upper line is an Extension."
  recommendations:
    allowed_values: ["BALANCED (min_line <= share <= max_line)"]
    forbidden_values: ["CUT (share < min_line)", "EXTENSION (share > max_line)"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  conflicts_with: ["NONE"]
  source_page: 4
  citation: "[BK-02 | p.004]"
  verbatim_quote: "Lines of balance: halfway between the average (6.25%) and the largest or smallest zone;"
  book_rationale: "BK-02 defines dynamic cut and extension thresholds halfway between 6.25% and the plot extrema."

- rule_id: "RULE-BK02-0004"
  title: "Sixteen-zone to five-element (Pancha Tattva) assignment table"
  domain: "ZONE_16"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "zone.code_16"
    - "zone.element_5"
  condition_expression: "Water:{NNW,N,NNE,NE}; Air:{ENE,E,ESE}; Fire:{SE,SSE,S}; Earth:{SSW,SW}; Space:{WSW,W,WNW,NW}"
  formula_expression: "element_5(zone_16) lookup across 16 zones (4 Water, 3 Air, 3 Fire, 2 Earth, 4 Space)"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Assigns each of the 16 zones to one of five elements: Water (NNW, N, NNE, NE), Air (ENE, E, ESE), Fire (SE, SSE, S), Earth (SSW, SW), and Space (WSW, W, WNW, NW)."
  recommendations:
    allowed_values: ["Water: NNW/N/NNE/NE", "Air: ENE/E/ESE", "Fire: SE/SSE/S", "Earth: SSW/SW", "Space: WSW/W/WNW/NW"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  conflicts_with: ["NONE"]
  source_page: 4
  citation: "[BK-02 | p.004]"
  verbatim_quote: "ZONE SHARE BALANCE MARKED HERE TRADITION SUITS N Water"
  book_rationale: "BK-02 Zone-by-zone table labels every one of the 16 zones with its governing five-element category."

- rule_id: "RULE-BK02-0005"
  title: "Sixteen-zone residential and commercial room suitability matrix (Tradition Suits)"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone_16"
    - "engine_config.tradition_profile"
  condition_expression: "Check membership of rooms.items[].type in the BK-02 p.004 TRADITION SUITS set for rooms.items[].zone_16 (ESE has no listed ideal rooms)"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Maps residential, office, industrial, and institutional rooms across all 16 zones (including Toilet in SSW/WNW, Kitchen in SE/SSE, Pooja in N/NNE/NE/ENE/E, Cash safe in N/W, Master bedroom in NNE/SSE/S/SW/WSW/W, and ESE none listed)."
  recommendations:
    allowed_values: ["See Table 2.10 for complete 16-zone suitability sets"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["ESE lists None listed in the Tradition Suits column on p.004"]
  conflicts_with: ["CONFLICT-001", "CONFLICT-002", "CONFLICT-003", "CONFLICT-004", "CONFLICT-005"]
  source_page: 4
  citation: "[BK-02 | p.004]"
  verbatim_quote: "Pooja, Living room, Dining, Study, Home office, Cash safe / locker, Borewell / boring, Mirror,"
  book_rationale: "BK-02 publishes the complete 16-zone Tradition Suits matrix governing room placement under the modern 16-zone profile."

- rule_id: "RULE-BK02-0006"
  title: "MV Shakti Chakra concentric structure (45 devtas, 32 padas, 16 zones, N4/N5 North)"
  domain: "ORIENTATION"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "engine_config.zone_model"
    - "orientation.compass_top_edge_deg"
    - "orientation.magnetic_declination_deg"
  condition_expression: "Concentric rings centered at plot centroid aligned to measured North: (1) Brahma + 44 devtas = 45 devtas, (2) 32 entrance padas with N4/N5 boundary at 0 deg (True North), (3) 16 zones, (4) degree ring"
  formula_expression: "boundary(N4, N5) = 0.0 deg (True North)"
  evaluation:
    status: "FORMULA"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Defines the concentric MV Shakti Chakra coordinate system anchoring N4 and N5 directly at True North (0 deg) from the plot centre."
  recommendations:
    allowed_values: ["45 devtas inner circle", "32 entrance padas (N4/N5 meet at North)", "16 zones", "degree ring"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  conflicts_with: ["NONE"]
  source_page: 5
  citation: "[BK-02 | p.005]"
  verbatim_quote: "Brahma and the 44 devtas with their MV roles inside the plot circle, then the 32 entrance padas"
  book_rationale: "BK-02 defines the MV Shakti Chakra ring hierarchy aligning 45 devtas, 32 padas (N4/N5 at North), and 16 zones."
```

```yaml
- rule_id: "RULE-BK02-0007"
  title: "MV 16-zone life-area themes and strengthen/calm balance action"
  domain: "ZONE_16"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "zone.code_16"
    - "zone.balance_status"
    - "engine_config.allow_zero_demolition_remedies"
  condition_expression: "IF zone.balance_status == 'CUT' THEN remedy_action = 'STRENGTHEN_USING_FEEDING_ELEMENT'; ELSE IF zone.balance_status == 'EXTENSION' THEN remedy_action = 'CALM_USING_FED_ELEMENT'; ELSE remedy_action = 'NONE'"
  formula_expression: "NONE"
  evaluation:
    status: "REMEDY"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Assigns each of the 16 zones its MV theme (N: Opportunities ... NNW: Attraction) and prescribes strengthening Reduced zones with the feeding element or calming Extended zones with the element fed."
  recommendations:
    allowed_values: ["CUT: tape/strip of feeding element", "EXTENSION: tape/strip of fed element"]
    forbidden_values: ["NONE"]
    remedies: ["Apply element tape or metal strip matching balance status"]
  exceptions: ["Balanced zones require zero balance tape or strip"]
  conflicts_with: ["CONFLICT-006"]
  source_page: 6
  citation: "[BK-02 | p.006]"
  verbatim_quote: "Strengthen the zone: a tape or strip of the element that feeds it."
  book_rationale: "BK-02 pairs every 16-zone theme with a cyclic strengthen-or-calm balance intervention based on bar-chart status."

- rule_id: "RULE-BK02-0008"
  title: "Building Prakriti computation from Fire, Air, and Water zone-group sums"
  domain: "PRAKRITI"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "zone.all_16_area_shares_pct"
    - "building.prakriti"
  condition_expression: "fire_sum = SUM(E,ESE,SE,SSE,S,SSW); air_sum = SUM(SW,WSW,W,WNW,NW); water_sum = SUM(NNW,N,NNE,NE,ENE); building.prakriti = top_2_descending(fire_sum, air_sum, water_sum)"
  formula_expression: "fire = sum(E..SSW); air = sum(SW..NW); water = sum(NNW..ENE); prakriti = ordered_top_2(fire, air, water)"
  evaluation:
    status: "FORMULA"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Aggregates the 16 zone shares into three prakriti groups (Fire: E..SSW [6 zones], Air: SW..NW [5 zones], Water: NNW..ENE [5 zones]); the two strongest groups name the building nature."
  recommendations:
    allowed_values: ["FIRE_AIR", "AIR_FIRE", "FIRE_WATER", "WATER_FIRE", "AIR_WATER", "WATER_AIR"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["Exact tie-break rule for equal group sums is NOT_SPECIFIED_IN_BK02 (OQ-051)"]
  conflicts_with: ["NONE"]
  source_page: 6
  citation: "[BK-02 | p.006]"
  verbatim_quote: "The fire zones (E to SSW), air zones (SW to NW) and water zones (NNW to ENE) are added up;"
  book_rationale: "BK-02 classifies overall building prakriti from the two largest summed zone-element groups."

- rule_id: "RULE-BK02-0009"
  title: "MV 45-Devta outer-ring catalog (Devtas 1 to 32 roles and zone spans)"
  domain: "DEVTA_45"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "devta.name"
    - "zone.code_16"
  condition_expression: "Map Devtas 1..32 (Roga through Papayakshma) to their MV Role and spanning 16-zone set per Table 2.8"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Catalogues outer-ring Devtas 1 (Roga) through 32 (Papayakshma) with each Devta's exact MV role and overlapping 16-zone span."
  recommendations:
    allowed_values: ["See Table 2.8 Devtas 1-32"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  conflicts_with: ["NONE"]
  source_page: 7
  citation: "[BK-02 | p.007]"
  verbatim_quote: "NO. DEVTA MV ROLE ZONES ON THIS PLAN 1 Roga Weakener"
  book_rationale: "BK-02 defines the outer 32 Devta energy fields, their MV functional roles, and their mapped 16-zone spans."

- rule_id: "RULE-BK02-0010"
  title: "MV 45-Devta inner-ring catalog (Devtas 33 to 45) and zone-based treatment trigger"
  domain: "DEVTA_45"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "devta.name"
    - "zone.code_16"
    - "zone.balance_status"
    - "devta.element_clashes_with_zone"
    - "engine_config.allow_zero_demolition_remedies"
  condition_expression: "IF zone.balance_status IN ['CUT','EXTENSION'] OR devta.element_clashes_with_zone == true THEN devta_needs_care = true -> treat via zone colour, tape, or metal strip"
  formula_expression: "NONE"
  evaluation:
    status: "REMEDY"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Catalogues inner Devtas 33 (Prithvidhara) through 45 (Brahma, Centre) and triggers zone-level colour, tape, or metal-strip treatment when a Devta's zone is Reduced/Extended or contains an element-clashing item."
  recommendations:
    allowed_values: ["See Table 2.8 Devtas 33-45"]
    forbidden_values: ["NONE"]
    remedies: ["Treat affected Devta through its zone using colour, tape, or metal strip after checking bar graph"]
  exceptions: ["NONE"]
  conflicts_with: ["CONFLICT-006"]
  source_page: 8
  citation: "[BK-02 | p.008]"
  verbatim_quote: "A devta needs care where its zone is reduced or extended, or holds a room or item"
  book_rationale: "BK-02 completes the 45-Devta field table and specifies zone-mediated remedial care after bar-graph evaluation."

- rule_id: "RULE-BK02-0011"
  title: "Zone color, metal-strip, and symbolic object remedies (N, NNE, NE, ENE, ESE, SE, SSE, S)"
  domain: "COLOR"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "zone.code_16"
    - "remedy.strip_color"
    - "remedy.metal_type"
    - "remedy.object_name"
    - "engine_config.allow_zero_demolition_remedies"
  condition_expression: "Lookup recommended Use colors, Avoid colors, metal strip, and placement object per zone for {N, NNE, NE, ENE, ESE, SE, SSE, S} in Table 2.11"
  formula_expression: "NONE"
  evaluation:
    status: "REMEDY"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Specifies Use/Avoid color palettes, metal strips (Stainless Steel/Aluminum, Brass, Copper), and symbolic objects (Kuber, money plant, Dhanvantari, medicine container, sword/shield, charging bull, awards, red elephant) for N through S; RGB/hex codes NOT_SPECIFIED_IN_BK02 (OQ-052)."
  recommendations:
    allowed_values: ["See Table 2.11 for exact palettes, metals, and objects (N..S)"]
    forbidden_values: ["Avoid colors listed per zone in Table 2.11"]
    remedies: ["Apply zone-matched color, metal strip, and symbolic placement object"]
  exceptions: ["E is omitted on p.009 because it was balanced in the sample plan (OQ-050)"]
  conflicts_with: ["CONFLICT-006"]
  source_page: 9
  citation: "[BK-02 | p.009]"
  verbatim_quote: "Use: Emerald Green, Light Blue, Teal · Avoid: Red, Deep Yellow, Maroon"
  book_rationale: "BK-02 prescribes concrete zero-demolition color, metal-strip, and object remedies for imbalanced zones N through S."

- rule_id: "RULE-BK02-0012"
  title: "Zone color, metal-strip, SSW 3-inch tape, and object remedies (SSW, SW, WSW, WNW, NW, NNW)"
  domain: "REMEDY"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "zone.code_16"
    - "remedy.strip_color"
    - "remedy.metal_type"
    - "remedy.object_name"
    - "engine_config.allow_zero_demolition_remedies"
  condition_expression: "Lookup Use colors, Avoid colors, metal strip, and placement object per zone for {SSW, SW, WSW, WNW, NW, NNW} in Table 2.11; IF SSW has improper placement or entry door THEN paste 3-inch Yellow Tape or embed Brass Strip"
  formula_expression: "SSW_tape_width = 3.0 inches (Yellow Tape or Brass Strip)"
  evaluation:
    status: "REMEDY"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Specifies Use/Avoid palettes, metal strips (Brass, Iron/Lead, Stainless Steel/Aluminum), 3-inch Yellow Tape / Brass Strip for SSW defects, enclosed yellow/grey dustbin in SSW, and love birds/mandarin ducks in NNW; RGB/hex codes NOT_SPECIFIED_IN_BK02 (OQ-052)."
  recommendations:
    allowed_values: ["See Table 2.11 for exact palettes, metals, and objects (SSW..NNW)"]
    forbidden_values: ["Avoid colors listed per zone in Table 2.11"]
    remedies: ["Paste 3-inch Yellow Tape or embed Brass Strip for SSW improper placement", "Place enclosed waste bin in SSW", "Place pair of love birds/mandarin ducks in NNW"]
  exceptions: ["W is omitted on p.010 because it was balanced in the sample plan (OQ-050)"]
  conflicts_with: ["CONFLICT-006"]
  source_page: 10
  citation: "[BK-02 | p.010]"
  verbatim_quote: "If an entry door or improper placement exists in SSW, paste a 3-inch Yellow Tape or embed a Brass Strip."
  book_rationale: "BK-02 prescribes concrete zero-demolition tape, metal-strip, color, and object remedies for imbalanced zones SSW through NNW."
```

```yaml
- rule_id: "RULE-BK02-0013"
  title: "Astro-Vastu 12 zodiac signs to 12 Vastu zones mapping"
  domain: "ZONE_16"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "astro.sign"
    - "zone.code_16"
  condition_expression: "ARIES->E; TAURUS->NW; GEMINI->NNW; CANCER->NNE; LEO->ENE; VIRGO->N; LIBRA->WSW; SCORPIO->SW; SAGITTARIUS->NE; CAPRICORN->S; AQUARIUS->W; PISCES->SE"
  formula_expression: "zone_16(sign) 12-entry lookup (ESE, SSE, SSW, WNW unmapped)"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Maps each of the 12 sidereal zodiac signs on a house cusp deterministically to one of 12 Vastu zones (leaving ESE, SSE, SSW, and WNW unmapped)."
  recommendations:
    allowed_values: ["Aries:E", "Taurus:NW", "Gemini:NNW", "Cancer:NNE", "Leo:ENE", "Virgo:N", "Libra:WSW", "Scorpio:SW", "Sagittarius:NE", "Capricorn:S", "Aquarius:W", "Pisces:SE"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["ESE, SSE, SSW, and WNW have no zodiac sign mapping on pp.011-013"]
  conflicts_with: ["NONE"]
  source_page: 11
  citation: "[BK-02 | p.011]"
  verbatim_quote: "Each house governs a life area and maps via its sign to a Vastu direction."
  book_rationale: "BK-02 links each astrological house to a Vastu zone through the zodiac sign occupying its cusp."

- rule_id: "RULE-BK02-0014"
  title: "Astro-Vastu supportive vs hard-hit aspect angles and orb (+/- 5 deg)"
  domain: "ZONE_16"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "astro.aspect_angle_deg"
    - "astro.caster_planet"
  condition_expression: "IF caster_planet IN ['RAHU','KETU'] THEN 'NO_CAST'; ELSE IF MIN(ABS(angle - t) for t in [30,60,120,150]) <= 5.0 THEN 'POSITIVE_FLOW'; ELSE IF MIN(ABS(angle - t) for t in [45,90,135,180]) <= 5.0 THEN 'HARD_HIT' ELSE 'NONE'"
  formula_expression: "positive_angles = {30,60,120,150} deg; hard_hit_angles = {45,90,135,180} deg; orb = ±5.0 deg"
  evaluation:
    status: "FORMULA"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Classifies green supportive angles (30°, 60°, 120°, 150°) and red hard-hit angles (45°, 90°, 135°, 180°) with ±5° orb; Rahu and Ketu receive hits but do not cast hits."
  recommendations:
    allowed_values: ["POSITIVE_FLOW: 30, 60, 120, 150 deg (±5°)", "HARD_HIT: 45, 90, 135, 180 deg (±5°)"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["Rahu and Ketu receive hits but do not cast hits"]
  conflicts_with: ["NONE"]
  source_page: 11
  citation: "[BK-02 | p.011]"
  verbatim_quote: "Positive angles: 30°, 60°, 120°, 150°. Hard Hit angles: 45°, 90°, 135°, 180° (orb +/- 5°)."
  book_rationale: "BK-02 defines exact Astro-Vastu aspect angles, the ±5° orb, and the nodal non-casting rule."

- rule_id: "RULE-BK02-0015"
  title: "Placidus sidereal (Lahiri) cusp occupancy and lordship rule"
  domain: "ORIENTATION"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "astro.house_system"
    - "astro.caster_planet"
  condition_expression: "Use Placidus house cusps in sidereal zodiac (Lahiri ayanamsa); planet occupies house whose cusp longitude it has passed; lordship = all houses whose cusp sign is ruled by the planet (Rahu/Ketu act for lord of occupied sign)"
  formula_expression: "house_system = PLACIDUS_SIDEREAL_LAHIRI"
  evaluation:
    status: "FORMULA"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Locks Astro-Vastu chart calculation to Placidus cusps with Lahiri sidereal ayanamsa, cusp-based occupancy, sign-ruler lordship, and Rahu/Ketu acting for their sign lord."
  recommendations:
    allowed_values: ["PLACIDUS_SIDEREAL_LAHIRI"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["Rahu and Ketu adopt lordship of the sign they occupy"]
  conflicts_with: ["NONE"]
  source_page: 14
  citation: "[BK-02 | p.014]"
  verbatim_quote: "Placidus cusps, sidereal (Lahiri). A planet occupies the house whose cusp it has passed;"
  book_rationale: "BK-02 specifies exact astronomical house and ayanamsa conventions for Astro-Vastu mapping."

- rule_id: "RULE-BK02-0016"
  title: "Directed forward zodiacal hit calculation within 5-degree orb"
  domain: "ZONE_16"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "astro.caster_planet"
    - "astro.caster_longitude_deg"
    - "astro.target_longitude_deg"
  condition_expression: "delta = (target_longitude_deg - caster_longitude_deg) MOD 360.0; IF caster_planet NOT IN ['RAHU','KETU'] AND EXISTS t IN [30,45,60,90,120,135,150,180] WITH ABS(delta - t) <= 5.0 THEN HIT(t)"
  formula_expression: "delta = (target_lon - caster_lon) % 360; hit if |delta - t| <= 5 for t in {30,45,60,90,120,135,150,180}"
  evaluation:
    status: "FORMULA"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Computes hits strictly forward along the zodiac from caster to target planet or house cusp within a 5° orb across {30, 45, 60, 90, 120, 135, 150, 180}°."
  recommendations:
    allowed_values: ["delta = (target - caster) mod 360"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["Rahu and Ketu receive hits but do not give them"]
  conflicts_with: ["NONE"]
  source_page: 15
  citation: "[BK-02 | p.015]"
  verbatim_quote: "A planet hits a planet or a house cusp lying 30, 45, 60, 90, 120, 135, 150, 180 degrees ahead"
  book_rationale: "BK-02 disambiguates Astro-Vastu aspects as directed forward arcs in sidereal longitude."
```

```yaml
- rule_id: "RULE-BK02-0017"
  title: "Zodiac sign lordship table for Astro-Vastu house lordship computation"
  domain: "ORIENTATION"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "astro.sign"
    - "astro.caster_planet"
  condition_expression: "ARIES:MARS; TAURUS:VENUS; GEMINI:MERCURY; CANCER:MOON; LEO:SUN; VIRGO:MERCURY; LIBRA:VENUS; SCORPIO:MARS; SAGITTARIUS:JUPITER; CAPRICORN:SATURN; AQUARIUS:SATURN; PISCES:JUPITER"
  formula_expression: "sign_lord(sign) 12-entry lookup"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Defines classical planetary rulers for all 12 zodiac signs used to compute Astro-Vastu house lordships (Rahu and Ketu adopt the lord of their occupied sign per RULE-BK02-0015)."
  recommendations:
    allowed_values: ["Ar/Sc:Ma", "Ta/Li:Ve", "Ge/Vi:Me", "Cn:Mo", "Le:Su", "Sg/Pi:Ju", "Cp/Aq:Sa"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  conflicts_with: ["NONE"]
  source_page: 16
  citation: "[BK-02 | p.016]"
  verbatim_quote: "Signs run anticlockwise from Aries at the top; the outer ring names each sign’s lord."
  book_rationale: "BK-02 outer wheel ring enumerates the exact sign-to-lord table supporting cusp-based house lordship."
```

```yaml
- rule_id: "RULE-BK02-0018"
  title: "Rahu and Ketu four-source significator result rule"
  domain: "ORIENTATION"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "astro.caster_planet"
  condition_expression: "IF astro.caster_planet IN ['RAHU','KETU'] THEN result_sources = ['PLANETS_ASPECTING_NODE','PLANETS_AHEAD_IN_SAME_SIGN','STAR_LORD','SIGN_LORD']"
  formula_expression: "NONE"
  evaluation:
    status: "FORMULA"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Determines Rahu and Ketu house/result representations from four ordered inputs: aspecting planets, planets ahead in the same sign, nakshatra star lord, and occupied sign lord."
  recommendations:
    allowed_values: ["aspecting planets", "planets ahead in same sign", "star lord", "sign lord"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  conflicts_with: ["NONE"]
  source_page: 32
  citation: "[BK-02 | p.032]"
  verbatim_quote: "Rahu and Ketu give the results of the planets aspecting them, the planets ahead of them in their sign,"
  book_rationale: "BK-02 footnote specifies the four-part KP-style result hierarchy for Rahu and Ketu."

- rule_id: "RULE-BK02-0019"
  title: "Planetary combustion angular orbs relative to the Sun"
  domain: "ORIENTATION"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "astro.caster_planet"
    - "astro.angular_distance_from_sun_deg"
  condition_expression: "orb_map = {MOON:12, MARS:17, MERCURY:14, JUPITER:11, VENUS:10, SATURN:15}; IF caster_planet IN orb_map AND angular_distance_from_sun_deg <= orb_map[caster_planet] THEN COMBUST = true ELSE false"
  formula_expression: "is_combust(p) = (angular_sep(p, Sun) <= orb[p]) for orb={Mo:12, Ma:17, Me:14, Ju:11, Ve:10, Sa:15} deg"
  evaluation:
    status: "FORMULA"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Flags combustion when a planet lies within the Sun's angular orb: Moon 12°, Mars 17°, Mercury 14°, Jupiter 11°, Venus 10°, Saturn 15°."
  recommendations:
    allowed_values: ["Moon:12°", "Mars:17°", "Mercury:14°", "Jupiter:11°", "Venus:10°", "Saturn:15°"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["Rahu, Ketu, and Sun excluded from combustion orbs"]
  conflicts_with: ["NONE"]
  source_page: 33
  citation: "[BK-02 | p.033]"
  verbatim_quote: "within the Sun's orb (Moon 12°, Mars 17°, Mercury 14°, Jupiter 11°, Venus 10°, Saturn 15°)."
  book_rationale: "BK-02 footnote publishes exact planetary combustion orbs used in Astro-Vastu planet status tables."
```

```yaml
- rule_id: "RULE-BK02-0020"
  title: "Vimshottari mahadasha cycle durations and 365.25-day year basis"
  domain: "ORIENTATION"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "astro.caster_planet"
  condition_expression: "durations_years = {KETU:7, VENUS:20, SUN:6, MOON:10, MARS:7, RAHU:18, JUPITER:16, SATURN:19, MERCURY:17}; year_days = 365.25; total_cycle = 120"
  formula_expression: "antardasha_years(M, A) = (durations[M] * durations[A]) / 120.0; days = years * 365.25"
  evaluation:
    status: "FORMULA"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Defines the 9-planet Vimshottari mahadasha sequence (Ketu 7y, Venus 20y, Sun 6y, Moon 10y, Mars 7y, Rahu 18y, Jupiter 16y, Saturn 19y, Mercury 17y) with 9 antardashas per mahadasha on a 365.25-day year."
  recommendations:
    allowed_values: ["year = 365.25 days", "total cycle = 120 years"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["Periods ending before birth are omitted"]
  conflicts_with: ["NONE"]
  source_page: 38
  citation: "[BK-02 | p.038]"
  verbatim_quote: "Each mahadasha with its nine antardashas; periods that ended before birth are left blank. Year of 365.25 days."
  book_rationale: "BK-02 Vimshottari tables standardize exact planet durations and the 365.25-day year constant."
```

```yaml
- rule_id: "RULE-BK02-0021"
  title: "Nine-planet object family, metals, colors, and geometric traits catalog"
  domain: "ZONE_16"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "astro.caster_planet"
    - "astro.sign"
    - "zone.code_16"
    - "remedy.object_name"
  condition_expression: "Map each planet (Ketu, Venus, Sun, Moon, Mars, Rahu, Jupiter, Saturn, Mercury) to its physical object family, metal/material set, color traits, and shape traits; expect objects in the zone of the occupied sign and the zone of its house cusp sign"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Links all nine planets to tangible domestic objects, materials/metals, color families, and geometric forms used in Astro-Vastu object diagnostics (e.g., Ketu=disposal/toilet, Mars=stove/heating, Saturn=storage/fridge, Jupiter=temple/heavy books, Mercury=electronics/plants, Rahu=TV/clocks/CCTV, Sun=MCB/inverter, Moon=water dispenser/linen, Venus=decor/furniture)."
  recommendations:
    allowed_values: ["See p.065 planetary object-traits mapping"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["Rahu and Ketu adopt the occupied sign and act via the sign lord's house and aspecting planets"]
  conflicts_with: ["NONE"]
  source_page: 65
  citation: "[BK-02 | p.065]"
  verbatim_quote: "Each planet stands for a family of objects. They are found in the zone of the sign"
  book_rationale: "BK-02 maps each planet to concrete household object families, metals, colors, and shapes located by sign-to-zone mapping."

- rule_id: "RULE-BK02-0022"
  title: "Four-degree sign-boundary dual-sign rule and sign-to-pada mapping"
  domain: "ENTRANCE_32"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "astro.sign"
    - "astro.distance_to_sign_boundary_deg"
    - "zone.code_16"
  condition_expression: "IF astro.distance_to_sign_boundary_deg <= 4.0 THEN counts_in_both_adjacent_signs = true ELSE false; sign_padas = {ARIES:['E6'], TAURUS:['W7'], SCORPIO:['S7'], CAPRICORN:['S3','S6'], AQUARIUS:['W6'], PISCES:['E7','S2']}"
  formula_expression: "dual_sign = (dist_to_boundary_deg <= 4.0)"
  evaluation:
    status: "FORMULA"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Counts any cusp or planet within 4° of a zodiac sign boundary in both adjacent signs and maps six signs to eight entrance padas: Aries(E6), Taurus(W7), Scorpio(S7), Capricorn(S3,S6), Aquarius(W6), Pisces(E7,S2)."
  recommendations:
    allowed_values: ["dist_to_boundary <= 4° -> dual sign"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["Gemini, Cancer, Leo, Virgo, Libra, and Sagittarius list no entrance padas on p.065"]
  conflicts_with: ["NONE"]
  source_page: 65
  citation: "[BK-02 | p.065]"
  verbatim_quote: "A cusp or planet within 4° of a sign boundary counts in both signs."
  book_rationale: "BK-02 specifies an exact 4-degree boundary orb for dual-sign counting alongside sign-to-entrance-pada links."
```

```yaml
- rule_id: "RULE-BK02-0023"
  title: "Six-tier Astro-Vastu hit-angle action semantics (within 5-degree orb)"
  domain: "ZONE_16"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "astro.aspect_angle_deg"
  condition_expression: "30|150 (±5°): ASSISTING; 60 (±5°): SUPPORTIVE; 120 (±5°): VERY_ESSENTIAL; 45|135 (±5°): PAUSING; 90 (±5°): STOPPING; 180 (±5°): BLOCKING"
  formula_expression: "action(angle) within ±5° orb: {30,150}->ASSISTING, 60->SUPPORTIVE, 120->VERY_ESSENTIAL, {45,135}->PAUSING, 90->STOPPING, 180->BLOCKING"
  evaluation:
    status: "FORMULA"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Refines hit-angle polarity into six functional labels (assisting, supportive, very essential, pausing, stopping, blocking) describing how objects linked to a hitting planet affect a house's activity in its cusp-sign zone."
  recommendations:
    allowed_values: ["ASSISTING (30,150)", "SUPPORTIVE (60)", "VERY_ESSENTIAL (120)", "PAUSING (45,135)", "STOPPING (90)", "BLOCKING (180)"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  conflicts_with: ["NONE"]
  source_page: 66
  citation: "[BK-02 | p.066]"
  verbatim_quote: "Hits: 30° and 150° assisting, 45° and 135° pausing, 60° supportive, 90° stopping, 120° very essential, 180° blocking (within 5°)."
  book_rationale: "BK-02 assigns concrete functional verbs to every supported and holding Astro-Vastu aspect angle."
```

```yaml
- rule_id: "RULE-BK02-0024"
  title: "Running dasha planetary directions and blocking/stopping object removal rule"
  domain: "REMEDY"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "astro.caster_planet"
    - "astro.aspect_angle_deg"
    - "zone.code_16"
    - "remedy.object_name"
    - "engine_config.allow_zero_demolition_remedies"
  condition_expression: "planet_dir = {MERCURY:'N', JUPITER:'NE', SUN:'E', VENUS:'SE', MARS:'S', RAHU:'SW', SATURN:'W', MOON:'NW', KETU:'CENTER'}; IF aspect_angle_deg IN [90, 180] (±5°) THEN remove_or_shift_objects(caster_planet, house_cusp_zone)"
  formula_expression: "9-planet directional lookup + remove/shift for 90° (stopping) and 180° (blocking) hits"
  evaluation:
    status: "REMEDY"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Maps each running mahadasha/antardasha lord to its planetary direction (Mercury N, Jupiter NE, Sun E, Venus SE, Mars S, Rahu SW, Saturn W, Moon NW, Ketu Centre) and recommends removing/shifting objects of planets casting 90° or 180° hits from the impacted house-cusp zone."
  recommendations:
    allowed_values: ["Mercury:N", "Jupiter:NE", "Sun:E", "Venus:SE", "Mars:S", "Rahu:SW", "Saturn:W", "Moon:NW", "Ketu:CENTER"]
    forbidden_values: ["NONE"]
    remedies: ["Remove or shift objects of planets casting 90° (stopping) or 180° (blocking) hits"]
  exceptions: ["90° and 180° relationships are interpretive labels within this model, not causal guarantees (p.076 disclaimer)"]
  conflicts_with: ["CONFLICT-006"]
  source_page: 76
  citation: "[BK-02 | p.076]"
  verbatim_quote: "associates the running mahadasha and antardasha with planetary directions: Mercury N, Jupiter NE, Sun E,"
  book_rationale: "BK-02 links running Vimshottari period lords to planetary directions and advises shifting 90°/180°-hit objects."

- rule_id: "RULE-BK02-0025"
  title: "Owned-property Astro-Vastu 12-house to room and floor mapping"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "astro.house_number"
    - "rooms.items[].type"
    - "zone.code_16"
    - "engine_config.tradition_profile"
  condition_expression: "H4:Entrance/Ground; H5:Elevation/Gate; H6:Foyer/Drawing; H7:FirstFloor/Dining/Lounge/Parents; H8:Play/Children/Hobby/Gym; H9:Kitchen; H10:SecondFloor/Bedroom/Meetings; H11:Toilet/Dressing; H12:Meditation/Study/Grandparents; H1:TopFloor/HomeOffice; H2:Party/Guest; H3:IsolatedStorage"
  formula_expression: "room_zone(room_type) = zone_16(cusp_sign(house_number))"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Assigns rooms and floors for owned properties dynamically from the 4th-house entrance onward using each house's cusp sign zone (floors: H4 ground, H7 first, H10 second, H1 top); pausing/stopping/blocking hit planets' objects should be kept out."
  recommendations:
    allowed_values: ["H4:Ground/Entrance", "H7:First", "H10:Second", "H1:Top", "H9:Kitchen", "H11:Toilet"]
    forbidden_values: ["Objects of planets casting 45/90/135/180° hits inside that house's room zone"]
    remedies: ["Keep hitting planet objects outside the room's zone"]
  exceptions: ["Cusps within 4° of a sign boundary count in both adjacent zones"]
  conflicts_with: ["CONFLICT-007"]
  source_page: 77
  citation: "[BK-02 | p.077]"
  verbatim_quote: "For a property the family owns, the 4th house is the entrance and each room follows from it."
  book_rationale: "BK-02 derives personalized room and floor locations from the natal 4th-house cusp onward."

- rule_id: "RULE-BK02-0026"
  title: "Optional planetary dasha symbolic remedies (Venus, Saturn, Mercury, Jupiter)"
  domain: "REMEDY"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "astro.caster_planet"
    - "zone.code_16"
    - "remedy.object_name"
    - "engine_config.allow_zero_demolition_remedies"
  condition_expression: "Venus->SE(Kamdhenu cow w/ calf, love birds); Saturn->W(Nandi bull, brass owl, weighing scale); Mercury->N(Kuber idol, green forest, dancing dolphins); Jupiter->NE(brass lion, wisdom books)"
  formula_expression: "NONE"
  evaluation:
    status: "REMEDY"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Documents optional traditional dasha-period symbols, colors, and devotional practices for Venus (p.076), Saturn (p.076, p.080), Mercury (p.078), and Jupiter (p.078); symbols for Sun, Moon, Mars, Rahu, and Ketu are NOT_SPECIFIED_IN_BK02 (OQ-053)."
  recommendations:
    allowed_values: ["Venus:SE", "Saturn:W", "Mercury:N", "Jupiter:NE"]
    forbidden_values: ["NONE"]
    remedies: ["Optional symbols listed in Table 2.11; Blue Sapphire requires consultant confirmation"]
  exceptions: ["Optional traditional suggestions; gemstones excluded from automated prescribing"]
  conflicts_with: ["CONFLICT-006"]
  source_page: 76
  citation: "[BK-02 | p.076]"
  verbatim_quote: "Symbols, colours and devotional practices are optional traditional suggestions."
  book_rationale: "BK-02 labels planetary dasha symbols, colours, and practices explicitly as optional traditional suggestions."
```

```yaml
- rule_id: "RULE-BK02-0027"
  title: "Reversible Devta wall-marker installation height (1.4-1.6 m) and no-nails rule"
  domain: "REMEDY"
  tradition_profile: "BK-02:Modern_16Zone_32Entrance"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "devta.name"
    - "remedy.mount_height_m"
    - "remedy.mounting_method"
    - "engine_config.allow_zero_demolition_remedies"
  condition_expression: "IF engine_config.allow_zero_demolition_remedies == true THEN IF mount_height_m >= 1.4 AND mount_height_m <= 1.6 AND mounting_method IN ['REMOVABLE_STRIP','MUSEUM_PUTTY','SHELF'] THEN IDEAL ELSE DEFECT"
  formula_expression: "1.4 m <= mount_height_m <= 1.6 m (4.5 ft to 5.5 ft)"
  evaluation:
    status: "REMEDY"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK02"
    effect_summary: "Specifies mounting Devta markers on Hit or Marma zones at 1.4 m to 1.6 m (4.5 ft to 5.5 ft) above the finished floor using removable picture-hanging strips, museum putty, or a small shelf (no nails or screws, keeping spot tidy and well lit); no-nails aspect aligns with BK-01 Marma protection (RULE-BK01-0066), while the marker itself is governed by CONFLICT-006."
  recommendations:
    allowed_values: ["1.4 m to 1.6 m (4.5 ft to 5.5 ft)", "REMOVABLE_STRIP", "MUSEUM_PUTTY", "SHELF"]
    forbidden_values: ["NAIL_OR_SCREW"]
    remedies: ["Mount reversible Devta marker cleanly at 1.4-1.6 m without nails or screws"]
  exceptions: ["NONE"]
  conflicts_with: ["CONFLICT-006"]
  source_page: 82
  citation: "[BK-02 | p.082]"
  verbatim_quote: "Measure 1.4 m to 1.6 m (4.5 ft to 5.5 ft) up from the finished floor for a wall marker."
  book_rationale: "BK-02 installation guide prescribes reversible no-nail mounting at 1.4-1.6 m for Devta markers in Hit/Marma zones."
```
