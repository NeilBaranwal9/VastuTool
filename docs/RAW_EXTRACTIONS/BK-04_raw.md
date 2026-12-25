# Raw Atomic Rule Extractions — BK-04 (Gridding Methodology)

Source: `books/BK-04_gridding_methodology.pdf` (`5` pages, `native=0`, `native+image_ocr=5`, `ocr=0`)
Tradition Profile: `BK-04:Geometric_Gridding_Methodology`

```yaml
- rule_id: "RULE-BK04-0001"
  title: "81-Padvinyaas unequal gridding principle vs equal 22.5/11.25 Shakti Chakra"
  domain: "GRIDDING_GEOMETRY"
  tradition_profile: "BK-04:Geometric_Gridding_Methodology"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "engine_config.gridding_method"
    - "engine_config.zone_model"
    - "plot.polygon_vertices"
  condition_expression: "IF engine_config.gridding_method == 'UNEQUAL_81_PADVINYAAS' THEN use 9x9 (81-cell, 32-outer-entrance) unequal angular division ELSE IF engine_config.gridding_method == 'EQUAL_ANGLE_SHAKTI_CHAKRA' THEN use 360/16 = 22.5 deg (16 zones) and 22.5/2 = 11.25 deg (32 entrances)"
  formula_expression: "equal_zone_deg = 360 / 16 = 22.5; equal_pada_deg = 22.5 / 2 = 11.25; padvinyaas_cells = 9 * 9 = 81; outer_entrances = 32"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK04"
    effect_summary: "Defines the equal-angle Shakti Chakra (22.5 deg / 11.25 deg) explicitly (answering OQ-054 literal arc text) and flags it as non-compliant in BK-04 in favor of unequal 81-Padvinyaas gridding (CONFLICT-014)."
  recommendations:
    allowed_values: ["UNEQUAL_81_PADVINYAAS"]
    forbidden_values: ["EQUAL_ANGLE_SHAKTI_CHAKRA (under BK-04 profile)"]
    remedies: ["Switch engine_config.gridding_method to UNEQUAL_81_PADVINYAAS"]
  exceptions: ["EQUAL_ANGLE_SHAKTI_CHAKRA remains selectable under BK-02 and BK-03 profiles"]
  conflicts_with: ["CONFLICT-014"]
  source_page: 1
  citation: "[BK-04 | p.001]"
  verbatim_quote: "divide the Entire Circle of 360 degree into 16 Zones = 360/16 = 22.5"
  book_rationale: "BK-04 rejects equal 22.5/11.25 Shakti Chakra division and prescribes 81-Padvinyaas unequal gridding based on a 9x9 grid."

- rule_id: "RULE-BK04-0002"
  title: "Equal-angle square-plot bar-chart imbalance defect at 0 deg North"
  domain: "BAR_CHART"
  tradition_profile: "BK-04:Geometric_Gridding_Methodology"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.length"
    - "plot.width"
    - "orientation.compass_top_edge_deg"
    - "zone.all_16_area_shares_pct"
    - "engine_config.gridding_method"
  condition_expression: "IF plot.length == plot.width AND orientation.compass_top_edge_deg == 0 AND engine_config.gridding_method == 'EQUAL_ANGLE_SHAKTI_CHAKRA' THEN emit BAR_CHART_DISTORTION_WARNING (zones fall outside balanced range)"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK04"
    effect_summary: "Demonstrates on a 0 deg North square plot that equal-angle slicing produces unequal zone areas falling below the minimum and above the maximum energy flow lines (Fig 3: 147 vs 207); conflicts with BK-02 equal-angle Shakti Chakra baseline (CONFLICT-014)."
  recommendations:
    allowed_values: ["UNEQUAL_81_PADVINYAAS (balanced square-plot reference)"]
    forbidden_values: ["EQUAL_ANGLE_SHAKTI_CHAKRA for square-plot balance baseline"]
    remedies: ["Apply unequal 81-Padvinyaas sector angles"]
  exceptions: ["NONE"]
  conflicts_with: ["CONFLICT-014"]
  source_page: 2
  citation: "[BK-04 | p.002]"
  verbatim_quote: "by equal division of zones, some areas will always be below min. energy flow line"
  book_rationale: "BK-04 validates gridding correctness by requiring a 0 deg North square plot to stay balanced on the 16-zone area bar chart."

- rule_id: "RULE-BK04-0003"
  title: "True North (0 deg) bisects N5 (Soma) energy field in half"
  domain: "ORIENTATION"
  tradition_profile: "BK-04:Geometric_Gridding_Methodology"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "entrance.pada_32"
    - "orientation.compass_top_edge_deg"
    - "engine_config.north_anchor_mode"
  condition_expression: "IF engine_config.north_anchor_mode == 'N5_SOMA_BISECTED_AT_0' THEN True North (0 deg) bisects N5 (Soma) with 4 cells west and 4 cells east; ELSE IF 'N4_N5_BOUNDARY_AT_0' THEN 0 deg sits between N4 and N5"
  formula_expression: "north_offset(N5_center) = 0.0 deg (4 outer cells left + 0.5 N5 | 0.5 N5 + 4 outer cells right)"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK04"
    effect_summary: "Requires 0 deg True North to bisect the center cell N5 (Soma) in half rather than placing N5 wholly east of 0 deg (0 to 11.25 deg) or placing the boundary between N4 and N5 at 0 deg as in BK-02 (CONFLICT-015)."
  recommendations:
    allowed_values: ["N5_SOMA_BISECTED_AT_0 (BK-04 profile)"]
    forbidden_values: ["N5 wholly within [0, 11.25] deg"]
    remedies: ["Select engine_config.north_anchor_mode explicitly for profile transparency"]
  exceptions: ["N4_N5_BOUNDARY_AT_0 remains active under BK-02 profile (RULE-BK02-0006)"]
  conflicts_with: ["CONFLICT-015"]
  source_page: 2
  citation: "[BK-04 | p.002]"
  verbatim_quote: "0 Degree should divide N5 into 2 parts, whereas in above circular grid, we see N5"
  book_rationale: "BK-04 aligns True North through the midpoint of N5 (Soma), contrasting directly with BK-02 anchoring N4/N5 at 0 deg."

- rule_id: "RULE-BK04-0004"
  title: "Two-step rectangular plot (0 deg North) 81-Padvinyaas gridding construction"
  domain: "GRIDDING_GEOMETRY"
  tradition_profile: "BK-04:Geometric_Gridding_Methodology"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "plot.length"
    - "plot.width"
    - "plot.polygon_vertices"
    - "engine_config.gridding_method"
  condition_expression: "IF plot.length != plot.width AND engine_config.gridding_method == 'UNEQUAL_81_PADVINYAAS' THEN step_1: build centered 9x9 square grid of side = MIN(plot.length, plot.width); step_2: extend radial lines from center through square grid vertices to outer plot perimeter corners/edges"
  formula_expression: "inner_square_side = MIN(plot.length, plot.width) (step-2 radial intersection closed-form equation NOT_SPECIFIED_IN_BK04, OQ-061)"
  evaluation:
    status: "FORMULA"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK04"
    effect_summary: "Prescribes centering an inner square grid sized to the smaller plot side and extending lines from plot center to cut rectangular corners, rescaling outer cells such as E3 (Fig 7); exact vector-projection formula for arbitrary aspect ratios is omitted (OQ-061)."
  recommendations:
    allowed_values: ["Centered square of side MIN(length, width) + radial corner extension"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["Exact ray-intersection algebra not printed in BK-04 prose (OQ-061)"]
  conflicts_with: ["CONFLICT-014"]
  source_page: 2
  citation: "[BK-04 | p.002]"
  verbatim_quote: "Find the center of rectangular plot & create square grid taking into account lower dimension"
  book_rationale: "BK-04 generalizes the 9x9 square 81-Padvinyaas grid to rectangular plots via an inscribed square and corner-extending rays."

- rule_id: "RULE-BK04-0005"
  title: "Unequal 16-zone angular spans table (81-Padvinyaas CAD degrees)"
  domain: "ZONE_16"
  tradition_profile: "BK-04:Geometric_Gridding_Methodology"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "zone.code_16"
    - "engine_config.gridding_method"
  condition_expression: "IF engine_config.gridding_method == 'UNEQUAL_81_PADVINYAAS' THEN sector_span_deg = {N:24.8, NNE:22.7, NE:23.1, ENE:19.4, E:24.8, ESE:22.7, SE:23.1, SSE:19.4, S:24.8, SSW:22.7, SW:23.1, WSW:19.4, W:24.8, WNW:22.7, NW:23.1, NNW:19.4}"
  formula_expression: "quadrant_sum = 24.8 + 22.7 + 23.1 + 19.4 = 90.0 deg; total = 4 * 90.0 = 360.0 deg"
  evaluation:
    status: "FORMULA"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK04"
    effect_summary: "Publishes exact CAD-plotted unequal 16-zone widths repeating symmetrically every 90 deg (summing to 360.0 deg) instead of 22.5 deg; Fig 8 OCR also displays 22.73 deg without publishing the exact trigonometric derivation formula (OQ-062)."
  recommendations:
    allowed_values: ["24.8 / 22.7 / 23.1 / 19.4 deg quadrant pattern"]
    forbidden_values: ["22.5 deg uniform width (under BK-04 profile)"]
    remedies: ["NONE"]
  exceptions: ["Exact unrounded CAD derivation formula NOT_SPECIFIED_IN_BK04 (OQ-062)"]
  conflicts_with: ["CONFLICT-014"]
  source_page: 3
  citation: "[BK-04 | p.003]"
  verbatim_quote: "These angles are not equal and definately not 360/16 = 22.5"
  book_rationale: "BK-04 supplies the concrete 16-zone angular degree table for unequal 81-Padvinyaas gridding."

- rule_id: "RULE-BK04-0006"
  title: "Square-plot energy flow chart validation using unequal 16-zone spans"
  domain: "BAR_CHART"
  tradition_profile: "BK-04:Geometric_Gridding_Methodology"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "zone.all_16_area_shares_pct"
    - "engine_config.gridding_method"
  condition_expression: "IF engine_config.gridding_method == 'UNEQUAL_81_PADVINYAAS' AND plot.length == plot.width THEN evaluate 16-zone areas against Min.FlowLine, BalancedflowLine, and HighflowLine (all zones expected within balanced band)"
  formula_expression: "Flow-line threshold equations NOT_SPECIFIED_IN_BK04 (OQ-063; BK-02 Lines of Balance defined in RULE-BK02-0003)"
  evaluation:
    status: "CONDITIONAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK04"
    effect_summary: "Re-tests the same square plot from Section 2 using the unequal angles (Fig 9), asserting balanced flow between min and high lines; exact algebraic definitions of BalancedflowLine, HighflowLine, and Min.FlowLine are not printed in text (OQ-063)."
  recommendations:
    allowed_values: ["All 16 square-plot zones within [Min.FlowLine, HighflowLine]"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["Fig 9 OCR displays numeric ticks (93.9, 104.35, 138, 207, 228.8) without prose equations (OQ-063)"]
  conflicts_with: ["CONFLICT-014"]
  source_page: 3
  citation: "[BK-04 | p.003]"
  verbatim_quote: "Now to test, we will take the above degrees and create bar chart:"
  book_rationale: "BK-04 uses the balanced square-plot bar chart as its empirical check that unequal sector spans outperform equal 22.5 deg slicing."

- rule_id: "RULE-BK04-0007"
  title: "Square-plot 12 equal non-corner zones vs 4 elevated double-field corner zones"
  domain: "BAR_CHART"
  tradition_profile: "BK-04:Geometric_Gridding_Methodology"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "zone.code_16"
    - "zone.all_16_area_shares_pct"
    - "plot.length"
    - "plot.width"
    - "engine_config.gridding_method"
  condition_expression: "IF engine_config.gridding_method == 'UNEQUAL_81_PADVINYAAS' AND plot.length == plot.width THEN expect 12 non-corner zones equal and 4 corner zones (NE, SE, SW, NW) higher (2 energy fields per corner zone)"
  formula_expression: "non_corner_count = 12 (equal expected share); corner_count = 4 (2 energy fields each; exact ratio NOT_SPECIFIED_IN_BK04, OQ-064)"
  evaluation:
    status: "CONDITIONAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK04"
    effect_summary: "States that on a balanced 0 deg North square plot under 81-Padvinyaas, 12 non-corner zones share equal values while the 4 corner zones carry higher energy because 2 energy fields govern each corner; contrasts with BK-02 uniform 6.25% mean across all 16 zones (CONFLICT-016)."
  recommendations:
    allowed_values: ["12 equal non-corner zones + 4 elevated corner zones (NE, SE, SW, NW)"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["Exact corner-to-non-corner multiplier NOT_SPECIFIED_IN_BK04 (OQ-064)"]
  conflicts_with: ["CONFLICT-016"]
  source_page: 4
  citation: "[BK-04 | p.004]"
  verbatim_quote: "The reason for 4 zones having more energy is these are corner zones."
  book_rationale: "BK-04 attributes higher square-plot bar-chart readings in the 4 corner zones to dual energy-field governance per corner."
```
