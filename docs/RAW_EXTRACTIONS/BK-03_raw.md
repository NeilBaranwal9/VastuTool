# Raw Atomic Rule Extractions — BK-03 (Elemental Balancing Through Colours)

Source: `books/BK-03_elemental_color_balancing.pdf` (`BK-03`)  
Tradition Profile: `BK-03:Modern_16Zone_ElementalColor`  

```yaml
- rule_id: "RULE-BK03-0001"
  title: "Anti-color and anti-element placement creates a Vastu defect"
  domain: "COLOR"
  tradition_profile: "BK-03:Modern_16Zone_ElementalColor"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "zone.code_16"
    - "zone.element_5"
    - "element.secondary_element"
    - "color.primary_family"
  condition_expression: "IF is_anti_color(color.primary_family, zone.element_5) OR is_anti_element(element.secondary_element, zone.element_5) THEN DEFECT (HIGH)"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK03"
    effect_summary: "Placing an anti-color in any zone or placing an anti-element in an anti-direction produces a Vastu defect in that zone."
  recommendations:
    allowed_values: ["Element-compatible colors and friendly elements"]
    forbidden_values: ["Anti-color for zone element", "Anti-element in anti-direction"]
    remedies: ["Remove or replace anti-color/anti-element with zone-friendly element color"]
  exceptions: ["NONE"]
  conflicts_with: ["NONE"]
  source_page: 1
  citation: "[BK-03 | p.001]"
  verbatim_quote: "If we use anti color in any zone, then a defect is created in that Vastu."
  book_rationale: "BK-03 abstract defines the core elemental-color defect principle linking color, element, zone, and direction."

- rule_id: "RULE-BK03-0002"
  title: "Fire element primary color (Red), shape (Triangle), and heat indicators"
  domain: "ELEMENT_CYCLE"
  tradition_profile: "BK-03:Modern_16Zone_ElementalColor"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "zone.element_5"
    - "element.shape"
    - "color.primary_family"
    - "remedy.object_name"
  condition_expression: "IF zone.element_5 == 'FIRE' THEN primary_color = 'RED' AND shape = 'TRIANGLE'"
  formula_expression: "element_props[FIRE] = {color: RED, shape: TRIANGLE}"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK03"
    effect_summary: "Maps Fire to primary color Red, shape Triangle, and objects generating direct heat (sunlight, lamps, candles); RGB/hex bounds NOT_SPECIFIED_IN_BK03 (OQ-052)."
  recommendations:
    allowed_values: ["RED", "TRIANGLE", "sunlight", "lamps", "candles"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  conflicts_with: ["NONE"]
  source_page: 2
  citation: "[BK-03 | p.002]"
  verbatim_quote: "The element fire has the colour red as its primary shade and it is conferred triangle in shape."
  book_rationale: "BK-03 assigns Red, Triangle, and heat-generating objects to the Fire element."

- rule_id: "RULE-BK03-0003"
  title: "Earth element primary color (Yellow), shape (Square), and mineral indicators"
  domain: "ELEMENT_CYCLE"
  tradition_profile: "BK-03:Modern_16Zone_ElementalColor"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "zone.element_5"
    - "element.shape"
    - "color.primary_family"
    - "remedy.object_name"
  condition_expression: "IF zone.element_5 == 'EARTH' THEN primary_color = 'YELLOW' AND shape = 'SQUARE'"
  formula_expression: "element_props[EARTH] = {color: YELLOW, shape: SQUARE}"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK03"
    effect_summary: "Maps Earth to primary color Yellow (and its hues), shape Square, and rocks, crystals, clay, or sand; RGB/hex bounds NOT_SPECIFIED_IN_BK03 (OQ-052)."
  recommendations:
    allowed_values: ["YELLOW", "SQUARE", "rocks", "crystals", "clay", "sand"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  conflicts_with: ["NONE"]
  source_page: 2
  citation: "[BK-03 | p.002]"
  verbatim_quote: "The element earth has the colour yellow and its hues, as its beneficial shade and square as its shape."
  book_rationale: "BK-03 assigns Yellow, Square, and earth materials to the Earth element."

- rule_id: "RULE-BK03-0004"
  title: "Water element primary color (Blue), shape (Waves), and liquid/glass indicators"
  domain: "ELEMENT_CYCLE"
  tradition_profile: "BK-03:Modern_16Zone_ElementalColor"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "zone.element_5"
    - "element.shape"
    - "color.primary_family"
    - "remedy.object_name"
  condition_expression: "IF zone.element_5 == 'WATER' THEN primary_color = 'BLUE' AND shape = 'WAVES'"
  formula_expression: "element_props[WATER] = {color: BLUE, shape: WAVES}"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK03"
    effect_summary: "Maps Water to primary color Blue, shape Waves, and glass, curvy/winding forms, fountains, bird baths, or taps; RGB/hex bounds NOT_SPECIFIED_IN_BK03 (OQ-052)."
  recommendations:
    allowed_values: ["BLUE", "WAVES", "glass", "fountains", "bird baths", "taps"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  conflicts_with: ["NONE"]
  source_page: 2
  citation: "[BK-03 | p.002]"
  verbatim_quote: "The element itself explains the colour which is blue in shade along with the shape which is of course waves."
  book_rationale: "BK-03 assigns Blue, Waves, and glass/water-dispensing objects to the Water element."

- rule_id: "RULE-BK03-0005"
  title: "Space (White, Circular) and Air (Green, Rectangular) element specifications"
  domain: "ELEMENT_CYCLE"
  tradition_profile: "BK-03:Modern_16Zone_ElementalColor"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "zone.element_5"
    - "element.shape"
    - "color.primary_family"
    - "remedy.object_name"
  condition_expression: "IF zone.element_5 == 'SPACE' THEN primary_color = 'WHITE' AND shape = 'CIRCULAR'; ELSE IF zone.element_5 == 'AIR' THEN primary_color = 'GREEN' AND shape = 'RECTANGULAR'"
  formula_expression: "element_props[SPACE] = {color: WHITE, shape: CIRCULAR}; element_props[AIR] = {color: GREEN, shape: RECTANGULAR}"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK03"
    effect_summary: "Maps Space to White and Circular, and Air to Green, Rectangular, metal balls, and wind chimes; RGB/hex bounds NOT_SPECIFIED_IN_BK03 (OQ-052)."
  recommendations:
    allowed_values: ["SPACE: WHITE, CIRCULAR", "AIR: GREEN, RECTANGULAR, metal balls, wind chimes"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  conflicts_with: ["NONE"]
  source_page: 3
  citation: "[BK-03 | p.003]"
  verbatim_quote: "While being circular in shape, white is the primary colour of the element space."
  book_rationale: "BK-03 completes the five-element color and shape table with Space (White/Circular) and Air (Green/Rectangular)."

- rule_id: "RULE-BK03-0006"
  title: "Five-element creation cycle (Space -> Water -> Air -> Fire -> Earth -> Space)"
  domain: "ELEMENT_CYCLE"
  tradition_profile: "BK-03:Modern_16Zone_ElementalColor"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "zone.element_5"
    - "element.secondary_element"
  condition_expression: "creates = {SPACE:'WATER', WATER:'AIR', AIR:'FIRE', FIRE:'EARTH', EARTH:'SPACE'}; parent = {WATER:'SPACE', AIR:'WATER', FIRE:'AIR', EARTH:'FIRE', SPACE:'EARTH'}"
  formula_expression: "child(e) = creates[e]; parent(e) = creates^-1[e] (5-cycle)"
  evaluation:
    status: "FORMULA"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK03"
    effect_summary: "Explicitly defines the Pancha Tattva creation cycle: Space creates Water, Water creates Air, Air creates Fire, Fire creates Earth, Earth creates Space (resolves creation cycle of OQ-056)."
  recommendations:
    allowed_values: ["SPACE->WATER->AIR->FIRE->EARTH->SPACE"]
    forbidden_values: ["NONE"]
    remedies: ["Strengthen a reduced element using its parent; calm an extended element using its child (aligns with RULE-BK02-0007)"]
  exceptions: ["NONE"]
  conflicts_with: ["NONE"]
  source_page: 3
  citation: "[BK-03 | p.003]"
  verbatim_quote: "Whereas, space creates water, water creates air. Air, further, creates fire which creates earth. Earth creates space"
  book_rationale: "BK-03 explicitly states the complete 5-element creation cycle missing from BK-02 (OQ-056)."

- rule_id: "RULE-BK03-0007"
  title: "Five-element destruction and anti-element conflict pairs"
  domain: "ELEMENT_CYCLE"
  tradition_profile: "BK-03:Modern_16Zone_ElementalColor"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "zone.element_5"
    - "element.secondary_element"
  condition_expression: "destroys = {EARTH:['WATER'], WATER:['FIRE'], FIRE:['SPACE']}; anti_pairs = {(WATER,FIRE), (WATER,EARTH), (AIR,SPACE), (FIRE,SPACE)}"
  formula_expression: "is_anti(a, b) = ({a, b} IN anti_pairs); Earth-Air phrasing logged in OQ-057"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK03"
    effect_summary: "Defines directed destruction edges (Earth destroys Water, Water destroys Fire, Fire destroys Space) and symmetric anti-element pairs (Water-Fire, Water-Earth, Air-Space, Fire-Space); ambiguity of 'so is earth' after Air-Space logged in OQ-057."
  recommendations:
    allowed_values: ["Friendly parent/child element pairings"]
    forbidden_values: ["WATER+FIRE", "WATER+EARTH", "AIR+SPACE", "FIRE+SPACE"]
    remedies: ["NONE"]
  exceptions: ["Ambiguous 'so is earth' phrase after Air-Space logged in OQ-057"]
  conflicts_with: ["NONE"]
  source_page: 3
  citation: "[BK-03 | p.003]"
  verbatim_quote: "earth destroys water and water destroys fire in turn. Air creates fire and fire creates earth."
  book_rationale: "BK-03 specifies the anti-element/destruction relationships completing OQ-056 (with Earth-Air nuance logged in OQ-057)."

- rule_id: "RULE-BK03-0008"
  title: "Sixteen-zone attributes and recommended placements for N through SSE"
  domain: "ZONE_16"
  tradition_profile: "BK-03:Modern_16Zone_ElementalColor"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "zone.code_16"
    - "zone.element_5"
    - "rooms.items[].type"
    - "remedy.object_name"
  condition_expression: "N(Water):fountain/aquarium; NNE(Water):health/clean; NE(Water):meditation; ENE(Air):family lounge/play; E(Air):drawing room/plants; ESE(Air):washing machine/dishwasher/grinder; SE(Fire):clutter-free cash flow; SSE(Fire):candles/flowers"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK03"
    effect_summary: "Matches BK-02 element assignments for N through SSE (RULE-BK02-0004) and assigns specific rooms/objects (e.g., washing machine/dishwasher/grinder in ESE, contradicting BK-01 SE appliance rule logged as CONFLICT-008)."
  recommendations:
    allowed_values: ["N:fountain/aquarium", "NE:meditation", "ENE:lounge/play", "E:drawing room/plants", "ESE:washing machine/dishwasher/grinder", "SSE:candles/flowers"]
    forbidden_values: ["NONE"]
    remedies: ["Place zone-aligned functional objects (e.g., candles/flowers in SSE, greenery in E)"]
  exceptions: ["NONE"]
  conflicts_with: ["CONFLICT-008"]
  source_page: 3
  citation: "[BK-03 | p.003]"
  verbatim_quote: "Washing machine, dish washer or grinder can be kept and used here."
  book_rationale: "BK-03 maps N through SSE to governing elements (aligning with BK-02 RULE-BK02-0004) and recommended room/object placements."
```

```yaml
- rule_id: "RULE-BK03-0009"
  title: "Sixteen-zone attributes and placements for S through NNW"
  domain: "ZONE_16"
  tradition_profile: "BK-03:Modern_16Zone_ElementalColor"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "zone.code_16"
    - "zone.element_5"
    - "rooms.items[].type"
    - "remedy.object_name"
  condition_expression: "S(Fire):sleep/meditation; SSW[printed SSE,OQ-058](Earth):toilet/storage/disposal; SW(Earth):Pitra worship/bedroom/living (no disposal); WSW(Space):education/books; W(Space):gains; WNW(Space):lightweight/aromatic plants; NW(Space):smiley faces/paintings; NNW(Water):newlyweds/certificates/awards"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK03"
    effect_summary: "Completes BK-03 16-zone attributes (S through NNW, aligning with BK-02 RULE-BK02-0004 once SSW typo in OQ-058 is noted); toilet in SSW conflicts with BK-01 NW/SE (CONFLICT-001) and awards in NNW conflict with BK-02 S (CONFLICT-009)."
  recommendations:
    allowed_values: ["S:bedroom/meditation", "SSW:toilet/storage", "SW:bedroom/living/Pitra", "WSW:books/study", "WNW:aromatic plants", "NW:smiley faces", "NNW:newlyweds/awards"]
    forbidden_values: ["SW:disposal activity"]
    remedies: ["Place lightweight/aromatic plants in WNW, smiley faces in NW, certificates/awards in NNW"]
  exceptions: ["Item 10 prints SSE for South-South-West (OQ-058)"]
  conflicts_with: ["CONFLICT-001", "CONFLICT-009"]
  source_page: 4
  citation: "[BK-03 | p.004]"
  verbatim_quote: "If certificates or awards are kept herein then even in the career, the energies can help a lot."
  book_rationale: "BK-03 completes the 16-zone attribute and object catalog from S through NNW."

- rule_id: "RULE-BK03-0010"
  title: "32-entrance 11.25-degree angular division and entrance priority over interiors"
  domain: "ENTRANCE_32"
  tradition_profile: "BK-03:Modern_16Zone_ElementalColor"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "entrance.pada_32"
    - "engine_config.zone_model"
  condition_expression: "pada_arc_deg = 11.25; padas_per_cardinal_side = 8; total_padas = 32; audit_priority(ENTRANCE) > audit_priority(INTERIOR_STRUCTURE)"
  formula_expression: "pada_width_deg = 11.25 deg (32 * 11.25 = 360.0 deg)"
  evaluation:
    status: "FORMULA"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK03"
    effect_summary: "Divides 360° into 32 entrance padas of 11.25° each (8 per cardinal direction; resolves 11.25° literal arc in OQ-054) and places entrance evaluation as primary over internal room layout."
  recommendations:
    allowed_values: ["11.25° per pada", "8 padas per side", "entrance evaluated first"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  conflicts_with: ["CONFLICT-010"]
  source_page: 4
  citation: "[BK-03 | p.004]"
  verbatim_quote: "Every direction has an angular division of 11.25 degrees each with which an astounding number of 32 divisions are formed."
  book_rationale: "BK-03 explicitly states the 11.25° angular pada width and prioritizes entrance evaluation above interior layout."

- rule_id: "RULE-BK03-0011"
  title: "East entrance pada verdicts (E1 through E8)"
  domain: "ENTRANCE_32"
  tradition_profile: "BK-03:Modern_16Zone_ElementalColor"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "entrance.pada_32"
    - "engine_config.zone_model"
  condition_expression: "E3|E4: IDEAL; E2: CONDITIONAL (wasteful expense + baby girls); E1|E5|E6|E7|E8: DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK03"
    effect_summary: "Evaluates East padas: E1 (fire/accidents), E2 (wasteful spending + baby girls), E3 (money/profits/success), E4 (government/authority support), E5 (short temper/mental strain), E6 (unreliability), E7 (insensitivity/nuisance), E8 (losses/burglary); prose typo 'next five' logged in OQ-059."
  recommendations:
    allowed_values: ["E3", "E4"]
    forbidden_values: ["E1", "E5", "E6", "E7", "E8"]
    remedies: ["NONE"]
  exceptions: ["E2 carries mixed effect (wasteful expense alongside baby girl births)"]
  conflicts_with: ["CONFLICT-010"]
  source_page: 5
  citation: "[BK-03 | p.005]"
  verbatim_quote: "E3: Bringing in money, profits, flow of cash and overall success in work and life."
  book_rationale: "BK-03 defines explicit verdicts for all 8 East entrance padas (aligning E3/E4 with BK-01 Jayanta/Indra, p.074)."

- rule_id: "RULE-BK03-0012"
  title: "South (S1-S8) and West (W1-W8) entrance pada verdicts"
  domain: "ENTRANCE_32"
  tradition_profile: "BK-03:Modern_16Zone_ElementalColor"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "entrance.pada_32"
    - "engine_config.zone_model"
  condition_expression: "S2|S3|S4|W3: IDEAL; W4: ACCEPTABLE (neutral); S1|S5|S6|S7|S8|W1|W2|W5|W6|W7|W8: DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK03"
    effect_summary: "Evaluates S1-S8 (S2 PR/success, S3 prosperity, S4 industrial/sons; S1/S5/S6/S7/S8 adverse) and W1-W8 (W3 growth/prosperity/love, W4 neutral; W1/W2/W5/W6/W7/W8 adverse); S2/S3 and W3 conflict with BK-01 9-part wall zones (CONFLICT-010)."
  recommendations:
    allowed_values: ["S2", "S3", "S4", "W3", "W4 (neutral)"]
    forbidden_values: ["S1", "S5", "S6", "S7", "S8", "W1", "W2", "W5", "W6", "W7", "W8"]
    remedies: ["NONE"]
  exceptions: ["S4 noted for industrial work and families seeking more sons"]
  conflicts_with: ["CONFLICT-010"]
  source_page: 6
  citation: "[BK-03 | p.006]"
  verbatim_quote: "S3: While spreading and gaining prosperity, the occupants of a house with this entrance become smarter"
  book_rationale: "BK-03 supplies complete South and West 8-pada entrance verdicts (contributing toward OQ-055)."

- rule_id: "RULE-BK03-0013"
  title: "North entrance pada verdicts (N1 through N6)"
  domain: "ENTRANCE_32"
  tradition_profile: "BK-03:Modern_16Zone_ElementalColor"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "entrance.pada_32"
    - "engine_config.zone_model"
  condition_expression: "N3|N4|N5: IDEAL; N1|N2|N6: DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK03"
    effect_summary: "Evaluates N1 (paranoia), N2 (insecurity/fear of enemies), N3 (boys/money), N4 (abundant money/inheritance), N5 (religiousness), N6 (social disconnection/rudeness); N7-N8 continue in S3-B03."
  recommendations:
    allowed_values: ["N3", "N4", "N5"]
    forbidden_values: ["N1", "N2", "N6"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  conflicts_with: ["CONFLICT-010"]
  source_page: 6
  citation: "[BK-03 | p.006]"
  verbatim_quote: "N4: Infinite money whether earned, won or the occupants get it in inheritance but money is abundant."
  book_rationale: "BK-03 supplies North entrance verdicts N1-N6 (aligning N3-N5 with BK-01 Mukhya/Bhallata/Soma on p.075)."
```

```yaml
- rule_id: "RULE-BK03-0014"
  title: "North entrance pada verdicts (N7 and N8) completing all 32 padas"
  domain: "ENTRANCE_32"
  tradition_profile: "BK-03:Modern_16Zone_ElementalColor"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "entrance.pada_32"
    - "engine_config.zone_model"
  condition_expression: "N7: DEFECT; N8: IDEAL"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK03"
    effect_summary: "Completes the 32-entrance pada table: N7 (challenges for girls, unlawful/dishonour) is adverse; N8 (higher bank balance) is favourable (resolves OQ-055 together with RULE-BK03-0011..0013; N8 conflicts with BK-01 N 3-5 under CONFLICT-010)."
  recommendations:
    allowed_values: ["N8"]
    forbidden_values: ["N7"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  conflicts_with: ["CONFLICT-010"]
  source_page: 7
  citation: "[BK-03 | p.007]"
  verbatim_quote: "N7: The family of the occupants face challenges for the girls in the house,"
  book_rationale: "BK-03 completes all 32 entrance verdicts with N7 and N8 (resolving BK-02 OQ-055)."

- rule_id: "RULE-BK03-0015"
  title: "Element color precedence strictly overrides room-function color preference"
  domain: "COLOR"
  tradition_profile: "BK-03:Modern_16Zone_ElementalColor"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "zone.code_16"
    - "zone.element_5"
    - "rooms.items[].type"
    - "color.primary_family"
  condition_expression: "precedence(zone.element_5 color rules) > precedence(rooms.items[].type aesthetic color preference)"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK03"
    effect_summary: "Mandates choosing colors strictly by the zone's governing element rather than room usage aesthetics (e.g., painting a bedroom blood red violates element rules; conflicts with BK-01 room-global color rules in CONFLICT-013)."
  recommendations:
    allowed_values: ["Zone-element-compatible colors"]
    forbidden_values: ["Room-function color violating zone element"]
    remedies: ["Repaint room walls to match the zone's governing element or Cream"]
  exceptions: ["NONE"]
  conflicts_with: ["CONFLICT-013"]
  source_page: 7
  citation: "[BK-03 | p.007]"
  verbatim_quote: "however the colours must be chosen as per the elements without fail."
  book_rationale: "BK-03 sets strict precedence of zone elemental colors over functional/aesthetic room colors."

- rule_id: "RULE-BK03-0016"
  title: "Blue color zone suitability matrix (11 favourable, 5 unfavourable)"
  domain: "COLOR"
  tradition_profile: "BK-03:Modern_16Zone_ElementalColor"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "zone.code_16"
    - "color.primary_family"
  condition_expression: "IF color.primary_family == 'BLUE' THEN IF zone.code_16 IN ['N','NNE','NE','ENE','E','ESE','WSW','W','WNW','NW','NNW'] THEN IDEAL ELSE IF zone.code_16 IN ['SE','SSE','S','SSW','SW'] THEN DEFECT (HIGH)"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK03"
    effect_summary: "Allows Blue in 11 zones (N..ESE and WSW..NNW, supplying E and W for OQ-050) and forbids Blue in SE, SSE, S, SSW, and SW; conflicts with BK-01 SW/general bedroom blue (CONFLICT-013) and BK-02 WSW/WNW/NW blue limits (CONFLICT-012)."
  recommendations:
    allowed_values: ["N", "NNE", "NE", "ENE", "E", "ESE", "WSW", "W", "WNW", "NW", "NNW"]
    forbidden_values: ["SE", "SSE", "S", "SSW", "SW"]
    remedies: ["Replace Blue in SE/SSE/S/SSW/SW with zone-compatible color or Cream"]
  exceptions: ["NONE"]
  conflicts_with: ["CONFLICT-012", "CONFLICT-013"]
  source_page: 7
  citation: "[BK-03 | p.007]"
  verbatim_quote: "blue colour is considered as denigrating due to many reasons such as less immunity, increased level of stress"
  book_rationale: "BK-03 explicitly enumerates favourable and unfavourable zones for Blue (covering E and W for OQ-050)."

- rule_id: "RULE-BK03-0017"
  title: "Green color zone suitability matrix (10 favourable, 6 unfavourable)"
  domain: "COLOR"
  tradition_profile: "BK-03:Modern_16Zone_ElementalColor"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "zone.code_16"
    - "color.primary_family"
  condition_expression: "IF color.primary_family == 'GREEN' THEN IF zone.code_16 IN ['N','NNE','NE','ENE','E','ESE','SE','SSE','S','NNW'] THEN IDEAL ELSE IF zone.code_16 IN ['SSW','SW','WSW','W','WNW','NW'] THEN DEFECT (HIGH)"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK03"
    effect_summary: "Allows Green in 10 zones (N..S and NNW, supplying E for OQ-050) and forbids Green in SSW, SW, WSW, W, WNW, and NW (supplying W for OQ-050); SE green conflicts with BK-02 Avoid Dark Green in SE (CONFLICT-012)."
  recommendations:
    allowed_values: ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE", "S", "NNW"]
    forbidden_values: ["SSW", "SW", "WSW", "W", "WNW", "NW"]
    remedies: ["Replace Green in SSW..NW with zone-compatible color or Cream"]
  exceptions: ["NONE"]
  conflicts_with: ["CONFLICT-012"]
  source_page: 7
  citation: "[BK-03 | p.007]"
  verbatim_quote: "green colour can generate ample benefits in ways unimagined. In some zones it helps in wealth generation"
  book_rationale: "BK-03 explicitly enumerates favourable and unfavourable zones for Green."

- rule_id: "RULE-BK03-0018"
  title: "Red color zone suitability matrix (8 favourable, 8 unfavourable)"
  domain: "COLOR"
  tradition_profile: "BK-03:Modern_16Zone_ElementalColor"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "zone.code_16"
    - "color.primary_family"
  condition_expression: "IF color.primary_family == 'RED' THEN IF zone.code_16 IN ['ENE','E','ESE','SE','SSE','S','SSW','SW'] THEN IDEAL ELSE IF zone.code_16 IN ['N','NNE','NE','WSW','W','WNW','NW','NNW'] THEN DEFECT (HIGH)"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK03"
    effect_summary: "Allows Red in ENE..SW (8 zones, including E) and forbids Red in N, NNE, NE, WSW, W, WNW, NW, and NNW; ENE/ESE/SSW/SW Red allowance conflicts directly with BK-02 Avoid Red (CONFLICT-011)."
  recommendations:
    allowed_values: ["ENE", "E", "ESE", "SE", "SSE", "S", "SSW", "SW"]
    forbidden_values: ["N", "NNE", "NE", "WSW", "W", "WNW", "NW", "NNW"]
    remedies: ["Replace Red in N..NE and WSW..NNW with zone-compatible color or Cream"]
  exceptions: ["NONE"]
  conflicts_with: ["CONFLICT-011"]
  source_page: 8
  citation: "[BK-03 | p.008]"
  verbatim_quote: "Red colour is considered unfavourable in the zones such as North, North-North-East, North-East, West-South-West, West,"
  book_rationale: "BK-03 enumerates the 8 favourable and 8 unfavourable zones for Red."

- rule_id: "RULE-BK03-0019"
  title: "Yellow color zone suitability matrix (8 favourable, 7 unfavourable; SW omitted)"
  domain: "COLOR"
  tradition_profile: "BK-03:Modern_16Zone_ElementalColor"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "zone.code_16"
    - "color.primary_family"
  condition_expression: "IF color.primary_family == 'YELLOW' THEN IF zone.code_16 IN ['SE','SSE','S','SSW','WSW','W','WNW','NW'] THEN IDEAL ELSE IF zone.code_16 IN ['N','NNE','NE','ENE','E','ESE','NNW'] THEN DEFECT (HIGH) ELSE CONDITIONAL (SW omitted, OQ-060)"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK03"
    effect_summary: "Allows Yellow in SE, SSE, S, SSW, WSW, W, WNW, and NW (forbids N, NNE, NE, ENE, E, ESE, NNW); SW is omitted from both lists (OQ-060); NW Yellow conflicts with BK-02 Avoid Deep Yellow in NW (CONFLICT-012)."
  recommendations:
    allowed_values: ["SE", "SSE", "S", "SSW", "WSW", "W", "WNW", "NW"]
    forbidden_values: ["N", "NNE", "NE", "ENE", "E", "ESE", "NNW"]
    remedies: ["Replace Yellow in N..ESE and NNW with zone-compatible color or Cream"]
  exceptions: ["SW is absent from both favourable and unfavourable Yellow lists (OQ-060)"]
  conflicts_with: ["CONFLICT-012"]
  source_page: 8
  citation: "[BK-03 | p.008]"
  verbatim_quote: "North-West are the zones in which yellow can create massive positive returns."
  book_rationale: "BK-03 lists 8 favourable and 7 unfavourable zones for Yellow (noting SW omission in OQ-060)."

- rule_id: "RULE-BK03-0020"
  title: "White color zone suitability matrix (9 favourable, 7 unfavourable) and 20 shade names"
  domain: "COLOR"
  tradition_profile: "BK-03:Modern_16Zone_ElementalColor"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "zone.code_16"
    - "color.primary_family"
  condition_expression: "IF color.primary_family == 'WHITE' THEN IF zone.code_16 IN ['N','NNE','NE','SW','WSW','W','WNW','NW','NNW'] THEN IDEAL ELSE IF zone.code_16 IN ['ENE','E','ESE','SE','SSE','S','SSW'] THEN DEFECT (HIGH)"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK03"
    effect_summary: "Allows White in N, NNE, NE, SW, WSW, W, WNW, NW, and NNW (forbids ENE, E, ESE, SE, SSE, S, SSW); diagram lists 20 named white shades without RGB/hex (OQ-052); conflicts with BK-01 E living room White (CONFLICT-013) and BK-02 ENE/ESE/SSW neutral tints (CONFLICT-011)."
  recommendations:
    allowed_values: ["N", "NNE", "NE", "SW", "WSW", "W", "WNW", "NW", "NNW"]
    forbidden_values: ["ENE", "E", "ESE", "SE", "SSE", "S", "SSW"]
    remedies: ["Replace White in ENE..SSW with zone-compatible color or Cream"]
  exceptions: ["NONE"]
  conflicts_with: ["CONFLICT-011", "CONFLICT-013"]
  source_page: 8
  citation: "[BK-03 | p.008]"
  verbatim_quote: "White is a colour of peace, yet the zones East-North-East, East, East-South-East, South-East, South-South-East, South,"
  book_rationale: "BK-03 lists 9 favourable and 7 unfavourable zones for White plus 20 named shades in its embedded diagram."

- rule_id: "RULE-BK03-0021"
  title: "Cream is universally beneficial across all 16 zones"
  domain: "COLOR"
  tradition_profile: "BK-03:Modern_16Zone_ElementalColor"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "zone.code_16"
    - "color.primary_family"
  condition_expression: "IF color.primary_family == 'CREAM' THEN IDEAL FOR ALL zone.code_16 IN 16_ZONES"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK03"
    effect_summary: "Establishes Cream as the single universal neutral wall/surface color beneficial in all 16 zones (serves as the universal safe fallback color; aligns with BK-01 dining Cream p.090)."
  recommendations:
    allowed_values: ["CREAM (all 16 zones)"]
    forbidden_values: ["NONE"]
    remedies: ["Use Cream when uncertain or resolving multi-zone wall color clashes"]
  exceptions: ["RGB/hex range NOT_SPECIFIED_IN_BK03 (OQ-052)"]
  conflicts_with: ["NONE"]
  source_page: 8
  citation: "[BK-03 | p.008]"
  verbatim_quote: "Cream is the only colour which is beneficial in all the zones."
  book_rationale: "BK-03 explicitly designates Cream as universally safe across all 16 zones."

- rule_id: "RULE-BK03-0022"
  title: "Black mapped to Water element (forbidden in Fire/South zones)"
  domain: "COLOR"
  tradition_profile: "BK-03:Modern_16Zone_ElementalColor"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "zone.code_16"
    - "zone.element_5"
    - "color.primary_family"
  condition_expression: "IF color.primary_family == 'BLACK' THEN inferred_element = 'WATER'; IF zone.element_5 == 'FIRE' THEN DEFECT (HIGH)"
  formula_expression: "element_of(BLACK) = WATER"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK03"
    effect_summary: "Treats Black surfaces (e.g., black window panes) as Water element, clashing with Fire zones such as South (aligns with BK-02 Avoid Black in SE/SSE/S)."
  recommendations:
    allowed_values: ["NONE"]
    forbidden_values: ["BLACK in FIRE zones (SE, SSE, S)"]
    remedies: ["Remove or cover Black surfaces in Fire zones"]
  exceptions: ["Case-study household narrative on p.009 quarantined"]
  conflicts_with: ["NONE"]
  source_page: 9
  citation: "[BK-03 | p.009]"
  verbatim_quote: "black window pane has been installed in the South of their bedrooms which plays the role of the water element"
  book_rationale: "BK-03 maps Black to Water element, creating a Fire-vs-Water clash inside South/Fire zones."
```
