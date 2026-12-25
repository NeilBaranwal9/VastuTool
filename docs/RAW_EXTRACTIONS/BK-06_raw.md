# Raw Atomic Rule Extractions — BK-06 (The Vishwakarma Prakash Retold)

Source PDF: `books/BK-06_vishwakarma_prakash.pdf` (`1339` pages; `native=1255`, `native+image_ocr=61`, `ocr=23`, `low_text=37`).  
Authors: Siddharth Borad & Dr. Jayshree Om (`2020`).  
Tradition Profile: `BK-06:Classical_North_VishwakarmaPrakash`.

```yaml
- rule_id: RULE-BK06-0001
  title: Vastu Dosha Warning Symptoms on Existing Site
  domain: PLOT
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: NEEDS_QUANTIFICATION
  inputs_required:
  - plot.site_flags
  - surroundings.adjacent_landmarks
  condition_expression: IF lightning_strike OR fire_accident OR grave_wear OR snakes OR scorpions OR owls OR crows_7_nights OR pigeons OR honeycomb THEN DEFECT
  formula_expression: NONE
  evaluation:
    status: DEFECT
    severity: HIGH
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Properties exhibiting lightning damage, fire accidents, snakes, scorpions, owls, 7-night crow stays, pigeons, or honeycombs indicate Vastu Dosha.
  recommendations:
    allowed_values:
    - NONE
    forbidden_values:
    - LIGHTNING_DAMAGE
    - FIRE_ACCIDENT
    - SNAKES
    - SCORPIONS
    - OWLS
    - CROWS_7_NIGHTS
    - PIGEONS
    - HONEYCOMB
    remedies:
    - VASTU_SHANTI_PUJA
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 112
  citation: '[BK-06 | p.112]'
  verbatim_quote: Where crows stay for seven nights or more, habitat of deer,
  book_rationale: BK-06 lists observable infestation and damage indicators upfront as symptoms requiring Vastu Shanti remediation.
- rule_id: RULE-BK06-0002
  title: Soil Color, Smell, and Taste Classification by Varna
  domain: SOIL_SITE
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.soil_attributes
  - occupants.household_flags
  condition_expression: 'IF soil matches varna color/smell/taste (BRAHMIN: white/pleasant/sweet; KSHATRIYA: red/blood/bitter; VAISHYA: yellow/honey/sour; SHUDRA: black/alcohol/pungent) THEN IDEAL ELSE CONDITIONAL'
  formula_expression: NONE
  evaluation:
    status: CONDITIONAL
    severity: LOW
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Matches soil color, smell, and taste to the four classical occupational genera; white soil is auspicious for all.
  recommendations:
    allowed_values:
    - WHITE_PLEASANT_SWEET
    - RED_BLOOD_BITTER
    - YELLOW_HONEY_SOUR
    - BLACK_ALCOHOL_PUNGENT
    forbidden_values:
    - MISMATCHED_GENUS_SOIL
    remedies:
    - SELECT_WHITE_CLEAR_SOIL
  exceptions:
  - WHITE_COLORED_LAND_ALL
  conflicts_with:
  - NONE
  source_page: 118
  citation: '[BK-06 | p.118]'
  verbatim_quote: Genus Color Smell Taste Brahmin White Pleasant Sweet Kshatriya Red Blood Bitter
  book_rationale: BK-06 classifies site suitability across four sensory soil profiles aligned with traditional occupational groups.
- rule_id: RULE-BK06-0003
  title: Auspicious Land Plot Shapes
  domain: PLOT
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.shape
  condition_expression: IF plot.shape IN ['SQUARE', 'RECTANGLE', 'CIRCLE', 'BHADRA_PEETH', 'ELEPHANT', 'LION', 'BULL', 'HORSE', 'TRIDENT', 'LINGA', 'FLAG', 'POT'] THEN IDEAL
  formula_expression: NONE
  evaluation:
    status: IDEAL
    severity: HIGH
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Endorses square, rectangular (elephant), round, Bhadra Peeth, bull, lion, horse, trident, linga, flag, and pot plot shapes.
  recommendations:
    allowed_values:
    - SQUARE
    - RECTANGLE
    - CIRCLE
    - BHADRA_PEETH
    - LION
    - BULL
    - TRIDENT
    - FLAG
    - POT
    forbidden_values:
    - NONE
    remedies:
    - NONE
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 119
  citation: '[BK-06 | p.119]'
  verbatim_quote: Bhadra peeth, shaped like a trident, splendid linga shaped, Shaped like a royal flag
  book_rationale: BK-06 enumerates classical auspicious plot outlines led by square, round, and Bhadra Peeth forms.
- rule_id: RULE-BK06-0004
  title: Inauspicious Land Plot Shapes and Interior Frame Restriction
  domain: PLOT
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.shape
  - openings[].attributes
  condition_expression: IF plot.shape IN ['TRIANGLE', 'VEHICLE', 'FAN', 'MURAJ', 'SNAKE', 'FROG', 'DONKEY', 'PYTHON', 'HERON', 'TONG', 'CLUB', 'OWL', 'CROW', 'SWINE', 'CAMEL', 'GOAT', 'BOW', 'CHAMELEON', 'CORPSE', 'AXE', 'SUPADA'] THEN DEFECT
  formula_expression: NONE
  evaluation:
    status: DEFECT
    severity: HIGH
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Rejects triangular, cart, fan, drum (muraj), snake, frog, supada, bow, axe, and related shapes on plots, doors, windows, and frames.
  recommendations:
    allowed_values:
    - NONE
    forbidden_values:
    - TRIANGLE
    - BULLOCK_CART
    - FAN
    - MURAJ
    - SNAKE
    - FROG
    - SUPADA
    - BOW
    - AXE
    - CORPSE
    remedies:
    - EXCLUDE_PLOT_SHAPE
  exceptions:
  - TRIANGULAR_FIRE_ENHANCEMENT_APPLICATION
  conflicts_with:
  - NONE
  source_page: 121
  citation: '[BK-06 | p.121]'
  verbatim_quote: The shapes considered sinister should not appear inside the house as well.
  book_rationale: BK-06 extends plot-shape prohibitions to doors, windows, and photo frames while noting fire-element triangular exceptions.
- rule_id: RULE-BK06-0005
  title: Undesirable Surrounding Landforms and Proximity Sites
  domain: PLOT
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: NEEDS_QUANTIFICATION
  inputs_required:
  - surroundings.adjacent_landmarks
  - surroundings.terrain_type
  condition_expression: IF site AT river_scission OR boulders OR foothills OR deep_pit OR crossroads OR burial_site OR cremation_site OR termite_infested OR temple_vicinity THEN DEFECT
  formula_expression: NONE
  evaluation:
    status: DEFECT
    severity: HIGH
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Advises avoiding river forks, boulder-filled plots, pits, crossroads, termite mounds, cremation/burial sites, and temple adjacency.
  recommendations:
    allowed_values:
    - NONE
    forbidden_values:
    - RIVER_SCISSION
    - BOULDERS_CENTER
    - DEEP_PIT
    - CROSSROADS
    - TERMITE_INFESTED
    - BURIAL_CREMATION
    - TEMPLE_ADJACENT
    remedies:
    - AVOID_SITE
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 128
  citation: '[BK-06 | p.128]'
  verbatim_quote: At the scission of a river, having big boulders, at the foothills,
  book_rationale: BK-06 flags hazardous terrain and noisy or sacred neighboring sites (numeric proximity threshold logged in OQ-009/OQ-074).
- rule_id: RULE-BK06-0006
  title: Tortoise-Back Center-Raised Plot Defect
  domain: PLOT
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.site_flags
  condition_expression: IF plot.site_flags.center_raised_tortoise == true THEN DEFECT
  formula_expression: NONE
  evaluation:
    status: DEFECT
    severity: HIGH
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Land raised in the center like a tortoise back leads to loss of wealth and aligns with BK-01 tortoise-plot defect.
  recommendations:
    allowed_values:
    - FLAT_OR_LOW_CENTER
    forbidden_values:
    - CENTER_RAISED_TORTOISE
    remedies:
    - LEVEL_PLOT_SURFACE
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 143
  citation: '[BK-06 | p.143]'
  verbatim_quote: Land shaped like tortoise results in loss of riches.
  book_rationale: BK-06 equates center-raised terrain to a tortoise back and prohibits selecting it unlevelled.
- rule_id: RULE-BK06-0007
  title: One-Arm Cubical Pit Soil Refill Test
  domain: SOIL_SITE
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.soil_attributes
  condition_expression: IF pit_refill_status == 'OVERFLOWS' THEN IDEAL ELSE IF pit_refill_status == 'JUST_FILLS' THEN ACCEPTABLE ELSE DEFECT
  formula_expression: pit_volume = 1_arm * 1_arm * 1_arm
  evaluation:
    status: CONDITIONAL
    severity: MEDIUM
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Refilling a 1-arm cube pit with excavated earth yields surplus for excellent soil, exact fill for mediocre soil, and shortage for inferior soil.
  recommendations:
    allowed_values:
    - OVERFLOWS
    - JUST_FILLS
    forbidden_values:
    - INSUFFICIENT
    remedies:
    - COMPACT_OR_REPLACE_SOIL
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 145
  citation: '[BK-06 | p.145]'
  verbatim_quote: If the sand extracted exactly refills the pit, the land is mediocre.
  book_rationale: BK-06 prescribes the classical density check via leftover soil after backfilling a cubical test pit.
- rule_id: RULE-BK06-0008
  title: Hundred-Step Pit Water Moisture Test
  domain: SOIL_SITE
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.soil_attributes
  condition_expression: IF water_level_decreased_after_100_steps == false THEN IDEAL ELSE DEFECT
  formula_expression: NONE
  evaluation:
    status: CONDITIONAL
    severity: MEDIUM
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Filling the test pit with water and walking 100 steps checks moisture retention; retained water prevents dry-soil cracking.
  recommendations:
    allowed_values:
    - WATER_LEVEL_RETAINED
    forbidden_values:
    - WATER_LEVEL_DECREASED
    remedies:
    - SOIL_STABILIZATION
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 146
  citation: '[BK-06 | p.146]'
  verbatim_quote: If the water level doesn't decrease then the land is of superior quality.
  book_rationale: BK-06 links rapid percolation in overly dry soil to future structural cracks in columns and walls.
- rule_id: RULE-BK06-0009
  title: Four-Wick Clarified-Butter Lamp Direction Test
  domain: SOIL_SITE
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.soil_attributes
  - occupants.household_flags
  condition_expression: 'IF brightest_wick matches genus (BRAHMIN: E, KSHATRIYA: S, VAISHYA: W, SHUDRA: N) THEN IDEAL ELSE CONDITIONAL'
  formula_expression: NONE
  evaluation:
    status: CONDITIONAL
    severity: LOW
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Lighting four directional wicks in a ghee lamp placed inside the pit associates brightest cardinal flame with the matching genus.
  recommendations:
    allowed_values:
    - E_FOR_BRAHMIN
    - S_FOR_KSHATRIYA
    - W_FOR_VAISHYA
    - N_FOR_SHUDRA
    forbidden_values:
    - NONE
    remedies:
    - NONE
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 147
  citation: '[BK-06 | p.147]'
  verbatim_quote: 'Brahmin: If East wick has maximum illumination Kshatriya: If South wick has maximum illumination'
  book_rationale: BK-06 uses directional flame illumination inside the test pit to classify site suitability by genus.
- rule_id: RULE-BK06-0010
  title: Seven-Seed 3/5/7-Night Germination Test (Jivantta)
  domain: SOIL_SITE
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.soil_attributes
  condition_expression: IF germination_nights <= 3 THEN IDEAL ELSE IF germination_nights <= 5 THEN ACCEPTABLE ELSE DEFECT
  formula_expression: NONE
  evaluation:
    status: CONDITIONAL
    severity: MEDIUM
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: 'Sowing sapta-aushadhi seeds (brihi, shaal, coriander, wheat, mustard, sesame, barley) rates fertility: <=3 nights superior, 5 mediocre, >=7 inferior.'
  recommendations:
    allowed_values:
    - GERMINATION_3_NIGHTS
    - GERMINATION_5_NIGHTS
    forbidden_values:
    - GERMINATION_7_PLUS_NIGHTS
    - NO_GERMINATION
    remedies:
    - DISCARD_INFERTILE_PATCH
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 149
  citation: '[BK-06 | p.149]'
  verbatim_quote: If seeds germinate within three nights, Then the land is superior for living.
  book_rationale: BK-06 evaluates biological land fertility using sprouting duration of seven classical grain and herb seeds.
- rule_id: RULE-BK06-0011
  title: Four-Color Flower Freshness Radiation Test
  domain: SOIL_SITE
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: NEEDS_QUANTIFICATION
  inputs_required:
  - plot.soil_attributes
  - occupants.household_flags
  condition_expression: 'IF longest_fresh_flower matches genus (WHITE/E: Brahmin, RED/S: Kshatriya, YELLOW/W: Vaishya, BLACK/N: Shudra) THEN IDEAL ELSE CONDITIONAL'
  formula_expression: NONE
  evaluation:
    status: CONDITIONAL
    severity: LOW
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Comparing freshness duration of white, red, yellow, and black flowers around the test pit assesses directional suitability.
  recommendations:
    allowed_values:
    - WHITE_E_FRESH
    - RED_S_FRESH
    - YELLOW_W_FRESH
    - BLACK_N_FRESH
    forbidden_values:
    - NONE
    remedies:
    - NONE
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 152
  citation: '[BK-06 | p.152]'
  verbatim_quote: Place white (East), red (South), yellow (West), and black (North) colored flowers
  book_rationale: BK-06 presents flower-freshness longevity as an empirical check for site radiation across four genera.
- rule_id: RULE-BK06-0012
  title: Blown-Sand Air Transmission Inspection
  domain: SOIL_SITE
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: NEEDS_QUANTIFICATION
  inputs_required:
  - plot.soil_attributes
  condition_expression: IF blown_sand_behavior == 'RISES_UP' THEN IDEAL ELSE IF blown_sand_behavior == 'FALLS_DISTANCE' THEN ACCEPTABLE ELSE DEFECT
  formula_expression: NONE
  evaluation:
    status: CONDITIONAL
    severity: LOW
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: 'Blowing a fistful of soil rates site air flow: rising upward is superior, landing at a distance mediocre, dropping immediately inferior.'
  recommendations:
    allowed_values:
    - RISES_UP
    - FALLS_DISTANCE
    forbidden_values:
    - DROPS_SAME_PLACE
    remedies:
    - NONE
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 154
  citation: '[BK-06 | p.154]'
  verbatim_quote: Falls at the same place, then the land is inferior.
  book_rationale: BK-06 assesses soil grain lightness and ambient wind movement before land acquisition.
- rule_id: RULE-BK06-0013
  title: Eight-Direction Plot Slope Outcomes
  domain: SLOPE_LEVEL
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.slope_direction
  condition_expression: IF plot.slope_direction IN ['E', 'N', 'NE'] THEN IDEAL ELSE IF plot.slope_direction IN ['SE', 'S', 'SW', 'W', 'NW'] THEN DEFECT
  formula_expression: NONE
  evaluation:
    status: DEFECT
    severity: HIGH
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Slope toward E (riches), N (lineage), or NE (riches and gems) is auspicious; SE (grief), S (death), SW (grave grief), W (conflict), and NW (death) are defective.
  recommendations:
    allowed_values:
    - E
    - N
    - NE
    forbidden_values:
    - SE
    - S
    - SW
    - W
    - NW
    - UNEVEN
    - DIGMUD
    remedies:
    - REGRADE_SLOPE_TO_NE
  exceptions:
  - NONE
  conflicts_with:
  - CONFLICT-022
  source_page: 236
  citation: '[BK-06 | p.236]'
  verbatim_quote: If the land is tilted towards the Northwest, it causes death.
  book_rationale: BK-06 strictly penalizes West and Northwest slopes alongside S/SE/SW, contrasting with BK-01 corner-level ordering.
- rule_id: RULE-BK06-0014
  title: Eight-Direction Surrounding Alleyway Types
  domain: PLOT
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - surroundings.pathway_attributes
  - rooms[].dimensions
  condition_expression: IF pathway_width == (room_width / 3.0) THEN IDEAL; classify SOSHNEISH (E), SAAYAASHRYA (W), SAVASTMABH (both ends), SUSTHITH (all 4 sides)
  formula_expression: alleyway_width = room_width / 3
  evaluation:
    status: IDEAL
    severity: LOW
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Defines surrounding street width as one-third of room width and names E, W, two-sided, and four-sided alleyway layouts.
  recommendations:
    allowed_values:
    - SOSHNEISH_E
    - SAAYAASHRYA_W
    - SAVASTMABH_2_SIDES
    - SUSTHITH_4_SIDES
    forbidden_values:
    - NONE
    remedies:
    - NONE
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 399
  citation: '[BK-06 | p.399]'
  verbatim_quote: The alleyway (street) outside the house is one- third the width of the Room.
  book_rationale: BK-06 quantifies surrounding pathway proportion at one-third of room width across four layout names.
- rule_id: RULE-BK06-0015
  title: Timber Species Limit and Banned Wood Sources
  domain: TREES_SURROUNDINGS
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.timber_profile
  condition_expression: IF wood_species_count == 1 THEN IDEAL ELSE IF wood_species_count IN [2, 3] THEN CONDITIONAL ELSE DEFECT; IF thorny OR milky OR fruit_bearing OR graveyard OR lightning_struck THEN DEFECT
  formula_expression: NONE
  evaluation:
    status: CONDITIONAL
    severity: MEDIUM
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Prescribes a single wood species (2 average, 3 poor, >3 forbidden) and bans thorny, milky, fruit-bearing, graveyard, temple, and lightning-damaged wood.
  recommendations:
    allowed_values:
    - SINGLE_SPECIES
    forbidden_values:
    - MORE_THAN_3_SPECIES
    - THORNY_WOOD
    - MILKY_WOOD
    - FRUIT_BEARING_WOOD
    - GRAVEYARD_WOOD
    - LIGHTNING_STRUCK_WOOD
    remedies:
    - USE_APPROVED_SINGLE_SPECIES_TIMBER
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 1020
  citation: '[BK-06 | p.1020]'
  verbatim_quote: Don't mix more than three types of tree wood for a particular house.
  book_rationale: BK-06 restricts residential timber mixing to at most three species and disqualifies damaged or thorny wood sources.
- rule_id: RULE-BK06-0016
  title: Tree Felling Direction Outcomes
  domain: TREES_SURROUNDINGS
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - surroundings.trees_and_landscaping
  condition_expression: IF tree_fall_direction IN ['E', 'N', 'NE'] THEN IDEAL ELSE IF tree_fall_direction IN ['SE', 'S', 'SW', 'W', 'NW'] THEN DEFECT
  formula_expression: NONE
  evaluation:
    status: CONDITIONAL
    severity: LOW
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: When felling trees for timber, falling E, N, or NE is auspicious; SE (fire), S (fatal), SW (discord), and NW (thieves) are adverse.
  recommendations:
    allowed_values:
    - E
    - N
    - NE
    forbidden_values:
    - SE
    - S
    - SW
    - NW
    remedies:
    - CONTROL_FELLING_TO_E_N_NE
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 1041
  citation: '[BK-06 | p.1041]'
  verbatim_quote: If the tree plunges towards Southeast, it induces fear of fire,
  book_rationale: BK-06 interprets tree-fall direction as reflecting side nourishment and aligns E/N/NE with BK-01 felling rules.
- rule_id: RULE-BK06-0017
  title: Fortification Shape and Double Open-Space Ratio
  domain: PLOT
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.shape
  - plot.setbacks
  condition_expression: IF town_vacant_area >= 2 * town_constructed_area THEN IDEAL ELSE CONDITIONAL
  formula_expression: vacant_area >= 2 * constructed_area
  evaluation:
    status: CONDITIONAL
    severity: LOW
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Prescribes leaving twice as much open vacant area as constructed area at settlement scale and matching inner building shapes in fortified enclosures.
  recommendations:
    allowed_values:
    - VACANT_GE_2X_BUILT
    forbidden_values:
    - OVERCROWDED_SITE
    remedies:
    - EXPAND_OPEN_PERIPHERY
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 1295
  citation: '[BK-06 | p.1295]'
  verbatim_quote: A man who desires happiness must leave double the amount of land
  book_rationale: BK-06 establishes a 2:1 open-to-built area ratio alongside traditional city-belt (Mekhala) clearance.
- rule_id: RULE-BK06-0018
  title: Sixteen Classical Griha Vedh House Flaws
  domain: PLOT
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: NEEDS_QUANTIFICATION
  inputs_required:
  - plot.vedh_profile
  - openings[].kind
  - plot.level_profile
  condition_expression: IF any flaw IN ['ANDHAK','RUDHIR','KUBJ','KAAN','BADHIR','DIGVAKR','CHIPIT','VYANGH','MURAJ','KUTIL','KUTAK','SUPT','SHANKHPAL','VIKAT','KANK','KAINCAR'] THEN DEFECT
  formula_expression: NONE
  evaluation:
    status: DEFECT
    severity: HIGH
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Flags 16 structural house flaws including no openings (Andhak), basement door (Badhir), out-of-angle walls (Digvakr), low height (Chipit), and missing plinth (Shankhpal).
  recommendations:
    allowed_values:
    - NONE
    forbidden_values:
    - ANDHAK
    - RUDHIR
    - KUBJ
    - KAAN
    - BADHIR
    - DIGVAKR
    - CHIPIT
    - VYANGH
    - MURAJ
    - KUTIL
    - KUTAK
    - SUPT
    - SHANKHPAL
    - VIKAT
    - KANK
    - KAINCAR
    remedies:
    - SHAILYODWAR_OR_REBUILD
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 1246
  citation: '[BK-06 | p.1246]'
  verbatim_quote: A home without any openings is called Andhak defect,
  book_rationale: BK-06 Chapter 13 catalogs sixteen named structural house defects prohibiting unventilated, crooked, or plinth-less dwellings.
- rule_id: RULE-BK06-0019
  title: 'Brahm Vedh Defects: Kona, Draga, Chidr, Chaya, Riju, Vansh'
  domain: PLOT
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: NEEDS_QUANTIFICATION
  inputs_required:
  - plot.vedh_profile
  - surroundings.adjacent_landmarks
  condition_expression: IF kona_vedh OR draga_vedh OR chidr_vedh OR chaya_vedh_pahar_2_3 OR riju_vedh OR vansh_vedh THEN DEFECT
  formula_expression: NONE
  evaluation:
    status: DEFECT
    severity: HIGH
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Flags corner-overlap (Kona), larger opposite door (Draga), adjacent size mismatch (Chidr), 2nd/3rd-pahar shadow (Chaya), asymmetry (Riju), and front ridge (Vansh).
  recommendations:
    allowed_values:
    - NONE
    forbidden_values:
    - KONA_VEDH
    - DRAGA_VEDH
    - CHIDR_VEDH
    - CHAYA_VEDH
    - RIJU_VEDH
    - VANSH_VEDH
    remedies:
    - SHIELD_OR_SETBACK_SEPARATION
  exceptions:
  - NONE
  conflicts_with:
  - CONFLICT-031
  source_page: 1261
  citation: '[BK-06 | p.1261]'
  verbatim_quote: If a nearby house or a tree or a temple casts a shadow
  book_rationale: BK-06 defines six major external alignment flaws including daytime shadow casting between 3 and 9 hours after sunrise.
- rule_id: RULE-BK06-0020
  title: Uchavedh, Sanghat Vedh Common Wall, and Dant Vedh
  domain: PLOT
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.vedh_profile
  - plot.level_profile
  condition_expression: IF ne_elevated_above_norms OR (common_wall_shared AND adjacent_height_ratio == 0.5) OR front_mountain_rock THEN DEFECT
  formula_expression: NONE
  evaluation:
    status: DEFECT
    severity: CRITICAL
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Penalizes elevated NE (Uchavedh), shared boundary wall with half-height neighbor (Sanghat Vedh), and rock projection in front (Dant Vedh); also flags shared walls/columns.
  recommendations:
    allowed_values:
    - DETACHED_EQUAL_HEIGHT_WALLS
    forbidden_values:
    - UCHAVEDH
    - SANGHAT_VEDH
    - SHARED_COMMON_WALL
    - DANT_VEDH
    remedies:
    - SEPARATE_WALL_AND_LOWER_NE
  exceptions:
  - NONE
  conflicts_with:
  - CONFLICT-031
  source_page: 1267
  citation: '[BK-06 | p.1267]'
  verbatim_quote: If the two houses share a common boundary wall,
  book_rationale: BK-06 forbids shared walls and unequal adjoining house heights, contrasting with modern apartment gap OQ-069.
- rule_id: RULE-BK06-0021
  title: Directional Defect Clearance Buffers in Dand
  domain: PLOT
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.vedh_profile
  - surroundings.adjacent_landmarks
  condition_expression: IF (dir=='N' AND dist_dand>30) OR (dir=='W' AND dist_dand>40) OR (dir=='S' AND dist_dand>50) THEN ACCEPTABLE ELSE DEFECT
  formula_expression: 'safe_distance_dand = {''N'': 30, ''W'': 40, ''S'': 50, ''S_buffer'': 100, ''other_buffer'': 25}'
  evaluation:
    status: CONDITIONAL
    severity: HIGH
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Quantifies minimum clearance from nearby land defects at 30 dand (N), 40 dand (W), and 50 dand (S); notes 100 dand S and 25 dand other buffers.
  recommendations:
    allowed_values:
    - DIST_N_GT_30_DAND
    - DIST_W_GT_40_DAND
    - DIST_S_GT_50_DAND
    forbidden_values:
    - TRIKONE_VEDH_SE_NW
    remedies:
    - MAINTAIN_DIRECTIONAL_BUFFER
  exceptions:
  - OBSTRUCTION_ACROSS_RIVER_OR_WALL
  conflicts_with:
  - NONE
  source_page: 1280
  citation: '[BK-06 | p.1280]'
  verbatim_quote: North (of the house) should be thirty Dand away from any Imperfection
  book_rationale: BK-06 supplies explicit directional clearance thresholds in Dand, adding quantitative detail relevant to OQ-009.
- rule_id: RULE-BK06-0022
  title: Directional Vriksha Vedh (Inauspicious Trees by Side)
  domain: TREES_SURROUNDINGS
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - surroundings.trees_and_landscaping
  condition_expression: IF (dir=='E' AND tree IN ['PEEPAL','RAJVRIKSH','FRUIT_BEARING']) OR (dir=='S' AND tree IN ['PILKHAN','NEEM','MILK_SECRETING']) OR (dir=='W' AND tree IN ['BANYAN','MANGO','WATER_TREE']) OR (dir=='N' AND tree IN ['GULAR','BANANA']) OR (dir=='NE' AND tree=='MILK_SECRETING') OR (dir=='SE' AND tree=='KADAMB') OR (dir=='SW' AND tree=='THORNY') OR (dir=='NW' AND tree=='FRUIT_BEARING') THEN DEFECT
  formula_expression: NONE
  evaluation:
    status: DEFECT
    severity: MEDIUM
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Assigns Vat/Banyan E, Gular S, Peepal W, and Pilkhan N as auspicious; penalizes reversed fig placement, milky trees in NE/S, thorny in SW, and fruit-bearing in E/NW.
  recommendations:
    allowed_values:
    - VAT_E
    - GULAR_S
    - PEEPAL_W
    - PILKHAN_N
    forbidden_values:
    - MILK_IN_NE
    - THORNY_IN_SW
    - FRUIT_IN_E_OR_NW
    - PEEPAL_E
    - NEEM_S
    - MANGO_W
    - BANANA_N
    remedies:
    - KEEP_10_DAND_CLEARANCE
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 1305
  citation: '[BK-06 | p.1305]'
  verbatim_quote: These trees are auspicious only in certain directions, like Vat in East,
  book_rationale: BK-06 defines exact direction-by-species tree rules including a 10-dand settlement buffer.
- rule_id: RULE-BK06-0023
  title: Auspicious Trees (Shubha Vriksha) and Planting Timing
  domain: TREES_SURROUNDINGS
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - surroundings.trees_and_landscaping
  condition_expression: IF tree IN ['COCONUT', 'YELLOW_OLEANDER', 'FLOWERS', 'BEL', 'POMEGRANATE', 'SAFFRON'] AND planted_before_construction == true THEN IDEAL
  formula_expression: NONE
  evaluation:
    status: IDEAL
    severity: LOW
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Coconut, yellow oleander, flowering trees, Bengal quince (bel), pomegranate, and saffron along margins protect and bless the home when planted before construction.
  recommendations:
    allowed_values:
    - COCONUT
    - YELLOW_OLEANDER
    - BEL
    - POMEGRANATE
    - SAFFRON
    forbidden_values:
    - NONE
    remedies:
    - PLANT_BEL_POMEGRANATE_SAFFRON_MARGINS
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 1315
  citation: '[BK-06 | p.1315]'
  verbatim_quote: A house which has coconut trees and is ornamented By flowers and yellow oleander
  book_rationale: BK-06 recommends planting auspicious ornamental and border trees prior to building construction.
- rule_id: RULE-BK06-0024
  title: Directional Elevation Hierarchy and Reused-Wood Ban
  domain: SLOPE_LEVEL
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.level_profile
  - plot.timber_profile
  condition_expression: IF sw_elevated AND ne_lower THEN IDEAL; IF reused_old_house_wood == true THEN DEFECT
  formula_expression: NONE
  evaluation:
    status: DEFECT
    severity: HIGH
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Requires SW higher than NE (with S > W > N > E king-plot ratio 8:4:2:1) and strictly forbids reusing carved wood from an old house in a new house.
  recommendations:
    allowed_values:
    - SW_HIGH_NE_LOW
    - FRESH_WOOD_IN_REPAIR
    forbidden_values:
    - REUSED_OLD_WOOD_IN_NEW_HOUSE
    remedies:
    - USE_FRESH_TIMBER
  exceptions:
  - FRESH_WOOD_IN_DILAPIDATED_HOUSE_OK
  conflicts_with:
  - NONE
  source_page: 1274
  citation: '[BK-06 | p.1274]'
  verbatim_quote: The house should be elevated in the Southwest Direction, and low in the Northeast direction.
  book_rationale: BK-06 enforces SW-to-NE slope alongside banning salvage of previously carved timber into new dwellings.
- rule_id: RULE-BK06-0025
  title: Sankhu Gnomon Shadow Equinox Direction Method
  domain: ORIENTATION
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - orientation.sankhu_attributes
  - orientation.compass_top_edge_deg
  condition_expression: IF gnomon_height_inches IN [24, 14, 12, 9] AND circle_radius == 1_hasta THEN compute true E-W axis via shadow entry/exit with 1/3 day-2 drift split
  formula_expression: EW_correction = (p_day2_morning - p_day1_morning) / 3
  evaluation:
    status: FORMULA
    severity: HIGH
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Defines a 12-inch (or 24/14/9 by genus) tapered gnomon centered in a 1-hasta circle to establish magnetic-free True E-W and N-S axes.
  recommendations:
    allowed_values:
    - SANKHU_12IN
    - SANKHU_24IN
    - SANKHU_14IN
    - SANKHU_9IN
    forbidden_values:
    - MAGNETIC_ONLY_OVER_IRON_DEPOSIT
    remedies:
    - USE_SANKHU_TRUE_NORTH
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 935
  citation: '[BK-06 | p.935]'
  verbatim_quote: Divide the distance between these two points into three parts
  book_rationale: BK-06 adds a two-day shadow interpolation rule removing iron-induced magnetic distortion from compass readings.
- rule_id: RULE-BK06-0026
  title: Padvinyas Grid Count Selection (64 / 81 / 100 / 196)
  domain: MANDALA
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - property.building_type
  - brahmasthana.mandala_attributes
  condition_expression: IF building_type=='HOUSE' THEN grid=81 ELSE IF building_type=='TEMPLE' THEN grid=64 ELSE IF type=='PALACE' THEN grid=100 ELSE IF type=='WATER_BODY' THEN grid=196
  formula_expression: NONE
  evaluation:
    status: IDEAL
    severity: MEDIUM
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Assigns 81-pada (Paramshaayak) for homes, 64-pada (Chandit) for temples/mandaps/towns, 100 for palaces, and 196 for wells and reservoirs.
  recommendations:
    allowed_values:
    - GRID_81_HOME
    - GRID_64_TEMPLE_MANDAP
    - GRID_100_PALACE
    - GRID_196_WATER
    forbidden_values:
    - NONE
    remedies:
    - NONE
  exceptions:
  - 64_ALSO_LISTED_ON_P567_FOR_HOME
  conflicts_with:
  - CONFLICT-030
  source_page: 540
  citation: '[BK-06 | p.540]'
  verbatim_quote: For homes, use 81 cells or padvinyas and for towns, use 100 cells’ padvinyas.
  book_rationale: BK-06 maps specific cell counts to building classes (noting internal p.540 vs p.567 town/home variation in OQ-075).
- rule_id: RULE-BK06-0027
  title: Diagonal Equality Check for 90-Degree Squareness
  domain: MANDALA
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.polygon_vertices
  condition_expression: IF ABS(length(AC) - length(BD)) <= EPS AND corner_angles == 90_deg THEN IDEAL ELSE DEFECT
  formula_expression: diag_AC = dist(A, C); diag_BD = dist(B, D); square_ok = (diag_AC == diag_BD)
  evaluation:
    status: FORMULA
    severity: MEDIUM
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Verifies rectangularity and squareness of the marked mandala layout by confirming both corner-to-corner diagonals AC and BD are equal.
  recommendations:
    allowed_values:
    - EQUAL_DIAGONALS_90_DEG
    forbidden_values:
    - UNEQUAL_DIAGONALS
    remedies:
    - REALIGN_CORNER_PEGS_90_DEG
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 582
  citation: '[BK-06 | p.582]'
  verbatim_quote: equal then the plot is square. We can do this by using various architect software.
  book_rationale: BK-06 provides an exact Euclidean diagonal test to guarantee orthogonal layout before building.
- rule_id: RULE-BK06-0028
  title: Marma, Vansh, and Shira Grid Sizing & Load Prohibition
  domain: MANDALA
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.length
  - plot.width
  - brahmasthana.obstructions
  - derived.geometry.marma_size
  condition_expression: IF any column OR wall OR beam OR shoe_rack OR used_utensils ON marma/vansh/shira THEN DEFECT
  formula_expression: pad = dim / 9; marma = max(pad_l, pad_w) / 8; vansh_in = pad_hasta; shira_in = 1.5 * vansh_in
  evaluation:
    status: FORMULA
    severity: CRITICAL
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Computes pad, marma (1/8 pad), vansh, and shira sizes on the 9x9 grid and forbids pillars, walls, beams, shoes, or used utensils at intersections.
  recommendations:
    allowed_values:
    - CLEAR_MARMA_VANSH_SHIRA
    forbidden_values:
    - COLUMN_ON_MARMA
    - WALL_ON_MARMA
    - SHOES_ON_MARMA
    - USED_UTENSILS_ON_MARMA
    remedies:
    - PLACE_SMALL_GOLD_ON_COLUMN
    - RELOCATE_SHOES_OR_UTENSILS
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 589
  citation: '[BK-06 | p.589]'
  verbatim_quote: One-eighth part of length or breadth is the size of marma.
  book_rationale: BK-06 quantifies Marma width numerically at 1/8 of the larger cell dimension (see OQ-076 for p.591 shira 0.5x vs 1.5x wording).
- rule_id: RULE-BK06-0029
  title: Brahmasthan Zero-Obstruction and Zero-Metal Rule
  domain: MANDALA
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - brahmasthana.usage
  - brahmasthana.obstructions
  - plot.shailya_profile
  condition_expression: IF pillar OR wall OR metallic_screws_nails OR dirt OR ash OR water_body IN brahmasthana THEN DEFECT
  formula_expression: NONE
  evaluation:
    status: DEFECT
    severity: CRITICAL
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Prohibits pillars, walls, metallic screws/nails, dirt, ash, underground debris, or water bodies inside the central Brahmasthan.
  recommendations:
    allowed_values:
    - OPEN_CLEAN_BRAHMASTHAN
    forbidden_values:
    - PILLAR
    - WALL
    - METALLIC_SCREWS_NAILS
    - DIRT
    - ASH
    - WATER_BODY
    remedies:
    - CLEAR_DEBRIS_PERFORM_SHAILYODWAR
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 970
  citation: '[BK-06 | p.970]'
  verbatim_quote: No metallic objects like screws or nails are used in Brahmasthan.
  book_rationale: BK-06 extends classical Brahmasthan clearance explicitly to metallic fasteners and central water reservoirs.
- rule_id: RULE-BK06-0030
  title: House Vertical Navel (Nabhi) 3:2 Division
  domain: MANDALA
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.height
  - brahmasthana.mandala_attributes
  condition_expression: nabhi_height_from_top = 3/5 * total_parts; nabhi_height_from_bottom = 2/5 * total_parts
  formula_expression: 'nabhi_ratio = (3_top : 2_bottom)'
  evaluation:
    status: FORMULA
    severity: INFO
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Cites Saint Parasar dividing a house into five vertical parts to locate the Nabhi (navel) three parts from the top and two from the bottom.
  recommendations:
    allowed_values:
    - RATIO_3_TOP_2_BOTTOM
    forbidden_values:
    - NONE
    remedies:
    - NONE
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 367
  citation: '[BK-06 | p.367]'
  verbatim_quote: Leave two parts from the bottom, What we get in the center is the navel.
  book_rationale: BK-06 locates the vertical navel point at two-fifths height from the base prior to room arrangement.
- rule_id: RULE-BK06-0031
  title: Sleeping Head Orientation Rules
  domain: ORIENTATION
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - fixtures[].type
  - fixtures[].facing_direction
  - rooms[].attributes
  condition_expression: IF head_direction=='E' THEN IDEAL (knowledge) ELSE IF head_direction=='S' THEN IDEAL (pleasure/wealth) ELSE IF head_direction=='N' THEN DEFECT (death) ELSE IF head_direction=='W' AND NOT traveling THEN DEFECT (tension)
  formula_expression: NONE
  evaluation:
    status: DEFECT
    severity: HIGH
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Prescribes sleeping head E (home/knowledge) or S (in-laws/wealth); warns N causes loss/death and W causes tension (except while traveling).
  recommendations:
    allowed_values:
    - E
    - S
    forbidden_values:
    - N
    - W_AT_HOME
    remedies:
    - ALIGN_BED_HEAD_EAST_OR_SOUTH
  exceptions:
  - W_ALLOWED_WHILE_TRAVELING
  conflicts_with:
  - CONFLICT-030
  source_page: 1093
  citation: '[BK-06 | p.1093]'
  verbatim_quote: Sleeping with head in South direction blesses with Pleasure and wealth.
  book_rationale: BK-06 ranks E and S as auspicious sleeping orientations and distinguishes W at home vs traveling.
- rule_id: RULE-BK06-0032
  title: Plot-to-House Main Entrance Alignment (Utsang / Purnabaahu)
  domain: ENTRANCE
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - openings[].wall_side
  - plot.roads
  condition_expression: IF house_entry == plot_entry THEN IDEAL (Utsang) ELSE IF house_entry clockwise_right plot_entry THEN IDEAL (Purnabaahu) ELSE IF house_entry left plot_entry THEN DEFECT (Heenbaahu) ELSE IF house_entry opposite plot_entry THEN DEFECT (Pratyakshaay)
  formula_expression: NONE
  evaluation:
    status: CONDITIONAL
    severity: HIGH
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: 'Rates plot-vs-house door alignment: same side (Utsang) and clockwise right (Purnabaahu) are auspicious; left (Heenbaahu) and opposite (Pratyakshaay) are defective.'
  recommendations:
    allowed_values:
    - UTSANG_SAME_SIDE
    - PURNABAAHU_RIGHT
    forbidden_values:
    - HEENBAAHU_LEFT
    - PRATYAKSHAAY_OPPOSITE
    remedies:
    - ALIGN_HOUSE_DOOR_WITH_PLOT_ENTRY
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 870
  citation: '[BK-06 | p.870]'
  verbatim_quote: When the plot and entrance face the same direction.
  book_rationale: BK-06 cites Raj Vallabh's fourfold relative-alignment classification between outer plot gate and main house door.
- rule_id: RULE-BK06-0033
  title: 32-Pada North Indian Door Placement Verdicts
  domain: ENTRANCE
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - derived.geometry.entrance_pada_32
  - openings[].is_main_entrance
  condition_expression: IF pada IN ['Parjanya','Mahendra','Grihakshat','Pushpdant','Mukhya','Bhallat','Soma'] THEN IDEAL ELSE DEFECT
  formula_expression: NONE
  evaluation:
    status: CONDITIONAL
    severity: HIGH
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Approves Parjanya (E2), Mahendra (E3), Grihakshat (S4), Pushpdant (W5), Mukhya (N3), Bhallat (N4), and Soma (N5); penalizes remaining 25 padas (note Aditi N8 = blemish on women).
  recommendations:
    allowed_values:
    - E2_PARJANYA
    - E3_MAHENDRA
    - S4_GRIHAKSHAT
    - W5_PUSHPDANT
    - N3_MUKHYA
    - N4_BHALLAT
    - N5_SOMA
    forbidden_values:
    - E1_SHIKHI
    - E4_SURYA
    - E5_SATYA
    - E6_BHRISH
    - E7_ANTRIKSH
    - E8_VAYU
    - S1_PUSHA
    - S2_VITATH
    - S5_YAMA
    - S6_GANDHARVA
    - S7_BHRINGRAJ
    - S8_MRIGYA
    - W1_PITRA
    - W2_DWARIK
    - W3_SUGREEV
    - W4_VARUNA
    - W6_ASURA
    - W7_SHOKA
    - W8_PAAP
    - N1_ROG
    - N2_NAGA
    - N6_BHUJANG
    - N7_ADITI
    - N8_DITI
    remedies:
    - RELOCATE_DOOR_TO_AUSPICIOUS_PADA
  exceptions:
  - DUAL_PAD_MIXED_RESULTS
  conflicts_with:
  - CONFLICT-026
  source_page: 943
  citation: '[BK-06 | p.943]'
  verbatim_quote: Mukhya pad gives rise to wealth and progeny, Bhallat endows the man
  book_rationale: BK-06 assigns North Indian classical verdicts across all 32 padas, directly conflicting with BK-03 on E4, S2, S3, W3, W5, and N8.
- rule_id: RULE-BK06-0034
  title: Home Off-Center Main Door vs Centered Temple Door
  domain: ENTRANCE
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - property.building_type
  - openings[].is_main_entrance
  - openings[].wall_division_9
  condition_expression: IF building_type=='HOUSE' AND is_centered_on_wall == true THEN DEFECT ELSE IF building_type=='HOUSE' AND left_of_centerline_inside_out == true THEN IDEAL
  formula_expression: NONE
  evaluation:
    status: DEFECT
    severity: HIGH
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Forbids centering a house door on the wall axis and places residential doors left of center (viewed inside-out); temples use centered doors.
  recommendations:
    allowed_values:
    - LEFT_OF_CENTERLINE_INSIDE_OUT
    forbidden_values:
    - CENTERED_ON_WALL_RESIDENTIAL
    remedies:
    - SHIFT_DOOR_LEFT_OF_CENTERLINE
  exceptions:
  - TEMPLE_USES_CENTER
  - NORTH_5TH_DOOR_FAVORED
  conflicts_with:
  - NONE
  source_page: 955
  citation: '[BK-06 | p.955]'
  verbatim_quote: The door for homes must be to the left of the central line
  book_rationale: BK-06 separates residential off-center doorways from centered temple entrances while noting North 5th-pad favorability.
- rule_id: RULE-BK06-0035
  title: Door Obstruction (Dvar Vedh) and 2x House-Height Rule
  domain: ENTRANCE
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - openings[].obstructions
  - openings[].is_main_entrance
  - plot.height
  - plot.vedh_profile
  condition_expression: IF obstruction_in_front IN ['ROAD','TREE','WELL','POLE','DRAIN','TEMPLE','GRAVEYARD'] AND distance <= 2 * house_height THEN DEFECT ELSE ACCEPTABLE
  formula_expression: safe_vedha_distance = 2 * house_height
  evaluation:
    status: DEFECT
    severity: HIGH
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Flags road, tree (Taru Vedh), well, pole, drain, temple, or graveyard obstructions in front of the main door; cancels defect when distance > 2x house height.
  recommendations:
    allowed_values:
    - DISTANCE_GT_2X_HOUSE_HEIGHT
    forbidden_values:
    - ROAD_VEDH
    - TARU_VEDH
    - WELL_VEDH
    - TEMPLE_VEDH
    - SUBSURFACE_WATER_UNDER_DOOR
    remedies:
    - RELOCATE_DOOR_OR_EXCEED_2X_HEIGHT
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 961
  citation: '[BK-06 | p.961]'
  verbatim_quote: If the defect is outside and at a distance that is Greater than twice the height of the house,
  book_rationale: BK-06 provides a closed-form 2x-building-height attenuation distance canceling external doorway Vedh defects.
- rule_id: RULE-BK06-0036
  title: Door Leaf Swing, Clearance, and Shape Defects
  domain: ENTRANCE
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - openings[].obstructions
  - openings[].attributes
  condition_expression: IF door_opens_partially OR self_opening OR damaged_middle OR shape IN ['TRIANGLE','VEHICLE','SOOP','BOW','MURAJ','ROUND'] THEN DEFECT
  formula_expression: NONE
  evaluation:
    status: DEFECT
    severity: HIGH
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Requires main and back doors to open fully without obstruction or self-movement and bans triangular, vehicle, soop, bow, muraj, or circular doors.
  recommendations:
    allowed_values:
    - RECTANGULAR_UNOBSTRUCTED_FULL_OPEN
    forbidden_values:
    - PARTIAL_OPEN
    - SELF_MOVING_DOOR
    - TRIANGLE_DOOR
    - ROUND_DOOR
    - BOW_DOOR
    remedies:
    - CLEAR_OBSTRUCTION_AND_REPLACE_FRAME
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 964
  citation: '[BK-06 | p.964]'
  verbatim_quote: If there is a barrier at the opening of the door,
  book_rationale: BK-06 penalizes obstructed door arcs, spontaneous door movement, and six non-rectangular door shapes.
- rule_id: RULE-BK06-0037
  title: Door Height-to-Width Ratio (3:1 vs 2:1 Internal Conflict)
  domain: ENTRANCE
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - openings[].width
  - openings[].height
  - engine_config.door_ratio_authority
  condition_expression: IF door_ratio_authority=='RATIO_3_TO_1' THEN height == 3 * width ELSE height == 2 * width
  formula_expression: 'RATIO_3_TO_1: H = 3*W (p.407); RATIO_2_TO_1: H = 2*W (p.956, p.959)'
  evaluation:
    status: FORMULA
    severity: MEDIUM
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: 'Encodes BK-06 internal ratio conflict: Ch.2 uses H = 3W (27" x 81" Brahmin) whereas Ch.7 mandates H = 2W across all door classes.'
  recommendations:
    allowed_values:
    - HEIGHT_2X_WIDTH
    - HEIGHT_3X_WIDTH
    forbidden_values:
    - ARBITRARY_DOOR_RATIO
    remedies:
    - ALIGN_WITH_DOOR_RATIO_AUTHORITY
  exceptions:
  - NONE
  conflicts_with:
  - CONFLICT-027
  source_page: 959
  citation: '[BK-06 | p.959]'
  verbatim_quote: But the height is always twice the width. For a forty handlong house,
  book_rationale: BK-06 reinforces BK-01 OQ-032 by printing both 3:1 (Ch.2) and 2:1 (Ch.7) residential door proportions.
- rule_id: RULE-BK06-0038
  title: Door Height Equals Two-Thirds of House Height
  domain: ENTRANCE
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - openings[].height
  - plot.height
  condition_expression: IF ABS(main_door_height - (2.0 / 3.0) * house_height) <= EPS THEN IDEAL ELSE DEFECT
  formula_expression: door_height = (2 / 3) * house_height
  evaluation:
    status: FORMULA
    severity: MEDIUM
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Specifies that main door height should equal two-thirds of the house storey height; smaller or larger heights trigger wealth/authority defects.
  recommendations:
    allowed_values:
    - TWO_THIRDS_HOUSE_HEIGHT
    forbidden_values:
    - OVERSIZED_DOOR
    - UNDERSIZED_DOOR
    remedies:
    - RESIZE_DOOR_TO_TWO_THIRDS
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 965
  citation: '[BK-06 | p.965]'
  verbatim_quote: By default, the height of the door should be two-thirds the height of the house,
  book_rationale: BK-06 adds a storey-height coupling equation for the main entrance frame.
- rule_id: RULE-BK06-0039
  title: Door Branch (Shakha) Odd Count & Main-Door Dominance
  domain: ENTRANCE
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - openings[].attributes
  - openings[].width
  - openings[].height
  condition_expression: IF shakha_count IN [3, 5, 7, 9] AND main_door_area > other_doors_max_area THEN IDEAL ELSE DEFECT
  formula_expression: NONE
  evaluation:
    status: CONDITIONAL
    severity: LOW
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Requires door frame branches (shakhas) in odd counts (3, 5, 7, or 9) and mandates that the main entrance be larger than all secondary doors.
  recommendations:
    allowed_values:
    - SHAKHA_3_5_7_9
    - MAIN_DOOR_LARGEST
    forbidden_values:
    - EVEN_SHAKHA_COUNT
    - SECONDARY_GT_MAIN_DOOR
    remedies:
    - REFRAME_MAIN_DOOR
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 958
  citation: '[BK-06 | p.958]'
  verbatim_quote: A door with branches three, five, seven, nine is auspicious.
  book_rationale: BK-06 prescribes odd frame-branch counts alongside unornamented S/W rear doors and larger main doorway sizing.
- rule_id: RULE-BK06-0040
  title: Avoid Cutting New Doors Through Existing Walls & Door-Over-Door
  domain: ENTRANCE
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - openings[].attributes
  - plot.building_envelope
  condition_expression: IF unreinforced_cut_in_existing_wall OR door_stacked_directly_over_door THEN DEFECT
  formula_expression: NONE
  evaluation:
    status: CONDITIONAL
    severity: MEDIUM
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Warns against breaking new doors into existing unreinforced walls and cautions against stacking a door directly above another door.
  recommendations:
    allowed_values:
    - REINFORCED_OPENING_FRAME
    forbidden_values:
    - UNREINFORCED_WALL_CUT
    remedies:
    - REINFORCE_LINTEL_AND_FRAME
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 921
  citation: '[BK-06 | p.921]'
  verbatim_quote: It is advisable to reinforce the wall if one wishes to make a door through it.
  book_rationale: BK-06 highlights structural lintel weakening when carving doorways retroactively into load-bearing walls.
- rule_id: RULE-BK06-0041
  title: Grihavinyas Canonical Room Placement Map
  domain: ROOM_PLACEMENT
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - rooms[].type
  - rooms[].primary_direction_8
  - rooms[].primary_zone_16
  condition_expression: IF (POOJA->NE) AND (BATHROOM->E) AND (KITCHEN->SE) AND (MILK_PROCESSING->ESE) AND (STOREROOM->N) AND (TOILET->SSW) AND (STUDY->W) AND (GRIEF_ROOM->WNW) AND (RATIGHAR->NNW) AND (MEDICINE->NNE) AND (DELIVERY->SW) THEN IDEAL
  formula_expression: NONE
  evaluation:
    status: IDEAL
    severity: HIGH
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: 'Maps Grihavinyas rooms: worship NE, bath E, kitchen SE, milk ESE, store N, toilet S-SW, grief W-NW, couple room NW-N, medicine N-NE, delivery SW.'
  recommendations:
    allowed_values:
    - POOJA_NE
    - BATH_E
    - KITCHEN_SE
    - MILK_ESE
    - STORE_N
    - TOILET_SSW
    - GRIEF_WNW
    - RATIGHAR_NNW
    - MEDICINE_NNE
    - DELIVERY_SW
    forbidden_values:
    - NONE
    remedies:
    - ALIGN_ROOMS_TO_GRIHAVINYAS
  exceptions:
  - GHEE_ZONE_TRUNCATED_OQ073
  conflicts_with:
  - CONFLICT-023
  - CONFLICT-024
  source_page: 344
  citation: '[BK-06 | p.344]'
  verbatim_quote: A toilet is ideally placed between South and Southwest directions.
  book_rationale: BK-06 aligns toilet in S-SW with BK-02 (conflicting with BK-01 NW/SE) and places storeroom in N (conflicting with BK-01 NW).
- rule_id: RULE-BK06-0042
  title: Sixteen Ekshaal Verandah (Alind) Layouts
  domain: ROOM_PLACEMENT
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.building_envelope
  - rooms[].primary_direction_8
  condition_expression: Classify single-direction house into 16 Ekshaal types (Dhruv..Vijay) from clockwise E/S/W/N guru(^)/laghu(|) alind flags; favor Dhruv, Dhanya, Jay, Kaant, Manoram, Dhanad, Vipul, Vijay.
  formula_expression: NONE
  evaluation:
    status: CONDITIONAL
    severity: MEDIUM
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Maps 4-bit E/S/W/N verandah (alind) configurations into 16 Ekshaal typologies; marks Nand, Khar, Durmukh, Krur, Ripud, Kshay, and Aakrand adverse.
  recommendations:
    allowed_values:
    - DHRUV
    - DHANYA
    - JAY
    - KAANT
    - MANORAM
    - DHANAD
    - VIPUL
    - VIJAY
    forbidden_values:
    - NAND
    - KHAR
    - DURMUKH
    - KRUR
    - RIPUD
    - KSHAY
    - AAKRAND
    remedies:
    - ADD_OR_REMOVE_VERANDAH_TO_AUSPICIOUS_TYPE
  exceptions:
  - BALCONY_COUNTS_AS_ALIND_IN_APARTMENTS
  conflicts_with:
  - NONE
  source_page: 350
  citation: '[BK-06 | p.350]'
  verbatim_quote: Table showing Ekshaal (one-sided rooms) and their outcome.
  book_rationale: BK-06 maps binary verandah presence per cardinal edge (treating apartment balconies as alind) to 16 named outcomes.
- rule_id: RULE-BK06-0043
  title: Dwishaal, Trishaal & Construction Order (S -> W -> N -> E)
  domain: ROOM_PLACEMENT
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - rooms[].primary_direction_8
  - plot.building_envelope
  condition_expression: IF room_build_order starts S (1-room), S+W (2-room), S+W+N (3-room), S+W+N+E (4-room) THEN IDEAL; avoid Chulli (no S) and Pakshghan (no W)
  formula_expression: NONE
  evaluation:
    status: CONDITIONAL
    severity: MEDIUM
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: 'Prescribes sequential construction S -> W -> N -> E and labels Trishaal omissions: Hrinyanabh (no N), Sukshetra (no E, auspicious), Chulli (no S), Pakshghan (no W).'
  recommendations:
    allowed_values:
    - SUKSHETRA_NO_E
    - S_FIRST_W_SECOND_N_THIRD
    forbidden_values:
    - CHULLI_NO_S
    - PAKSHGHAN_NO_W
    - YAMSURYA
    - VAAT
    - DAND
    remedies:
    - BUILD_SOUTH_AND_WEST_BEFORE_NORTH
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 432
  citation: '[BK-06 | p.432]'
  verbatim_quote: A trishaal house where East is devoid of the room is known as Sukshetra.
  book_rationale: BK-06 defines Trishaal/Dwishaal combinations and forbids starting North construction prior to South.
- rule_id: RULE-BK06-0044
  title: Chaarshaal Typologies (Sarvatobhadra Without Verandah)
  domain: MANDALA
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.building_envelope
  - openings[].wall_side
  condition_expression: IF no_verandah AND doors_all_4_sides THEN SARVATOBHADRA; ELSE IF no_W_door THEN NANDYAVRAT; ELSE IF no_S_door THEN VARDHMAN; ELSE IF W+N+E_verandah AND E_door THEN SWASTIK
  formula_expression: NONE
  evaluation:
    status: IDEAL
    severity: MEDIUM
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Defines Sarvatobhadra as a four-door Chaarshaal with NO verandah (conflicting with BK-01 unbroken verandah), alongside Nandyavrat, Vardhman, Swastik, and Ruchak.
  recommendations:
    allowed_values:
    - SARVATOBHADRA_NO_VERANDAH
    - NANDYAVRAT
    - VARDHMAN
    - SWASTIK
    - RUCHAK
    forbidden_values:
    - NONE
    remedies:
    - NONE
  exceptions:
  - NONE
  conflicts_with:
  - CONFLICT-025
  source_page: 435
  citation: '[BK-06 | p.435]'
  verbatim_quote: A house which has no verandah in any direction and Has doors in all four directions is called Sarvatobhadr.
  book_rationale: BK-06 explicitly defines Sarvatobhadra without a verandah, directly contradicting BK-01 RULE-BK01-0183.
- rule_id: RULE-BK06-0045
  title: Fourteen House Construction Material Classes
  domain: ROOM_PLACEMENT
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.building_envelope
  condition_expression: IF wall_material == 'STRONG_BRICK' THEN IDEAL (Bhavan) ELSE IF wall_material == 'FEEBLE_BRICK' THEN CONDITIONAL (Suman)
  formula_expression: NONE
  evaluation:
    status: CONDITIONAL
    severity: INFO
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Classifies 14 dwelling types by construction material (stone=Mandir, strong brick=Bhavan, feeble brick=Suman, mortar=Sudhar, wood=Manasya, grass=Kaal).
  recommendations:
    allowed_values:
    - STRONG_BRICK_BHAVAN
    - STONE_MANDIR
    forbidden_values:
    - FEEBLE_BRICK_SUMAN
    remedies:
    - USE_UNIFORM_WELL_BAKED_BRICKS
  exceptions:
  - TEMPORARY_GRASS_WOOD_EXEMPT_MUHURAT
  conflicts_with:
  - NONE
  source_page: 521
  citation: '[BK-06 | p.521]'
  verbatim_quote: If strong bricks are utilized to assemble a house, it is called Bhavan,
  book_rationale: BK-06 categorizes structural materials and treats temporary grass/wood dwellings as exempt from strict Muhurat timing.
- rule_id: RULE-BK06-0046
  title: Water Body Shape Hierarchy (Supreme vs Medium vs Poor)
  domain: WATER_FIRE
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - fixtures[].type
  - fixtures[].attributes
  condition_expression: IF fixture.type IN ['WELL','SUMP','POND','RESERVOIR','WATER_TANK'] AND shape IN ['TRIANGLE','SQUARE','CIRCLE'] THEN IDEAL ELSE IF shape IN ['BOW','VASE','PITCHER'] THEN ACCEPTABLE ELSE DEFECT
  formula_expression: NONE
  evaluation:
    status: CONDITIONAL
    severity: MEDIUM
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Rates triangular, square, and round water-body shapes as supreme; bow/vase/pitcher as medium; snake/serpent/flag as poor (contrasting triangular plot ban).
  recommendations:
    allowed_values:
    - TRIANGLE
    - SQUARE
    - CIRCLE
    forbidden_values:
    - SNAKE
    - SERPENT
    - FLAG
    remedies:
    - RESHAPE_RESERVOIR_TO_SQUARE_OR_CIRCLE
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 984
  citation: '[BK-06 | p.984]'
  verbatim_quote: Triangular, square and round shapes are supreme.
  book_rationale: BK-06 permits triangular water bodies as supreme even while banning triangular house plots and doors.
- rule_id: RULE-BK06-0047
  title: Water Body Directional Authority (E/W Conflict & Center Ban)
  domain: WATER_FIRE
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - fixtures[].type
  - fixtures[].direction_8
  - engine_config.well_authority
  condition_expression: IF dir=='CENTER' OR dir IN ['SE','S','SW','NW'] THEN DEFECT; IF well_authority=='BRIHAT_SAMHITA' AND dir IN ['E','W'] THEN DEFECT ELSE IF dir IN ['N','NE','E','W'] THEN IDEAL
  formula_expression: NONE
  evaluation:
    status: DEFECT
    severity: CRITICAL
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Bans center, SE, S, SW, and NW water bodies; captures internal BK-06 conflict where p.996 permits E/W while Garg/Vashishtha p.998 restricts strictly to N and NE.
  recommendations:
    allowed_values:
    - N
    - NE
    forbidden_values:
    - CENTER
    - SE
    - S
    - SW
    - NW
    remedies:
    - RELOCATE_WATER_BODY_TO_N_OR_NE
  exceptions:
  - E_W_PERMITTED_UNDER_MAYAMATA_OR_P996
  conflicts_with:
  - CONFLICT-028
  source_page: 998
  citation: '[BK-06 | p.998]'
  verbatim_quote: West Fiendishness Northwest Loss of wealth North Gain in wealth Northeast Progress of kids
  book_rationale: 'BK-06 mirrors BK-01 ADR-004 internally: general text allows E/N/NE/W while the Garg/Vashishtha table marks E and W adverse.'
- rule_id: RULE-BK06-0048
  title: Directional Flag & Banner Color Assignment
  domain: COLOR
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - fixtures[].type
  - fixtures[].direction_8
  - fixtures[].color_family
  condition_expression: IF fixture.type=='FLAG' THEN map E:YELLOW, SE:WHITE, S:BLACK, SW:BLUE, W:CREAM, NW:GREEN, N:WHITE, ENE:WHITE, WSW:RED, CENTER:MULTICOLOR
  formula_expression: NONE
  evaluation:
    status: INFO
    severity: LOW
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Assigns traditional directional flag/banner colors (E yellow, SE/N/ENE white, S black, SW bluish-black, W bright white/cream, NW green, WSW blood red).
  recommendations:
    allowed_values:
    - E_YELLOW
    - SE_WHITE
    - S_BLACK
    - SW_BLUE_BLACK
    - W_WHITE_CREAM
    - NW_GREEN
    - N_WHITE
    - ENE_WHITE
    - WSW_RED
    forbidden_values:
    - NONE
    remedies:
    - NONE
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 1317
  citation: '[BK-06 | p.1317]'
  verbatim_quote: 'These verses explain flag/banner colors for all directions:'
  book_rationale: BK-06 provides directional banner colors for plot identification and ceremonies (isolated from RGB hex per ADR-007).
- rule_id: RULE-BK06-0049
  title: BK-06 Unit Scale (1 Ungal = 1 Inch, 24 Inch Hasth, 4 Hasth Dand)
  domain: PROPORTION_AYADI
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.unit
  - engine_config.hasta_standard
  condition_expression: IF hasta_standard=='VKP_24IN' THEN 8_yav=1_ungal=1_in; 1_hasth=24_ungal=24_in=60.96_cm; 1_dand=4_hasth=96_in; 1_vansh=10_hasth; 1_yojan=4_kosh
  formula_expression: 1_hasth = 24 * 2.54 cm = 60.96 cm; 1_dand = 4 * hasth = 96 in
  evaluation:
    status: FORMULA
    severity: HIGH
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Defines BK-06 physical scale (1 ungal = 1 inch, 1 hasth = 24 inches = 60.96 cm, 1 dand = 4 hasth), adding a third standard alongside Acharya (45.72 cm) and Mayamata (72 cm).
  recommendations:
    allowed_values:
    - VKP_24IN
    forbidden_values:
    - NONE
    remedies:
    - SELECT_HASTA_STANDARD_ADR002_ADR010
  exceptions:
  - NONE
  conflicts_with:
  - CONFLICT-021
  source_page: 538
  citation: '[BK-06 | p.538]'
  verbatim_quote: 1 Hasth = 24 Ungal 1 Dand = 4 Hasth 1 Kosh = 2000 Dand
  book_rationale: BK-06 creates a 3-way physical unit difference (45.72 cm vs 60.96 cm vs 72.0 cm) governed explicitly via ADR-010.
- rule_id: RULE-BK06-0050
  title: BK-06 Nine-Parameter Area-Based (Pind) Ayadi Formulas
  domain: PROPORTION_AYADI
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.length
  - plot.width
  - engine_config.vkp_aay_formula_mode
  - derived.ayadi.navapadartha_9
  condition_expression: Pind = L * B (in hasth); IF vkp_aay_formula_mode=='PIND_TIMES_9_MOD_8' THEN Aay=(Pind*9)%8 ELSE Aay=Pind%8; require Aay > Rinh AND Dravya > Vyay
  formula_expression: Pind=L*B; Aay=(Pind*9)%8 (alt Pind%8); Vaar=(Pind*9)%7; Ansh=(Pind*6)%9; Dravya=(Pind*8)%12; Rinh=(Pind*3)%8; Nak=(Pind*8)%27; Tithi=(Pind*8)%15; Yog=(Pind*4)%27; Aayu=(Pind*8)%120
  evaluation:
    status: FORMULA
    severity: CRITICAL
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Computes all nine Vishwakarma Prakash Ayadi remainders from area Pind = L*B, enforcing Aay > Rinh and Dravya > Vyay (with mod-15 Tithi and mod-120 Aayu).
  recommendations:
    allowed_values:
    - AAY_GT_RINH
    - ODD_AAY_1_3_5_7
    - DRAVYA_GT_VYAY
    forbidden_values:
    - RINH_GE_AAY
    - EVEN_AAY_2_4_6_8_0
    remedies:
    - ADJUST_LENGTH_BREADTH_TO_PASS_NAVAPADARTHA
  exceptions:
  - NONE
  conflicts_with:
  - CONFLICT-020
  source_page: 301
  citation: '[BK-06 | p.301]'
  verbatim_quote: Pind is multiplied by (in order) 9, 9, 6, 8, 3, 8, 8, 4, 8.
  book_rationale: BK-06 replaces BK-01 linear L/B Ayadi formulas with 9 area-based (Pind) equations and resolves mod-15 Tithi under VKP mode.
- rule_id: RULE-BK06-0051
  title: Ayadi Scope Restriction (11 <= Breadth <= 32 Hasta) & Old House Exemption
  domain: PROPORTION_AYADI
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.width
  - property.construction_status
  - engine_config.ayadi_variant
  condition_expression: IF breadth_hasta < 11 OR breadth_hasta > 32 OR construction_status=='OCCUPIED' THEN EXEMPT_FROM_AYADI_REBUILD
  formula_expression: 11 <= breadth_hasta <= 32
  evaluation:
    status: CONDITIONAL
    severity: MEDIUM
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Limits residential Ayadi applicability strictly to house breadths between 11 and 32 hasta and exempts already-built houses (Shilanyas remedy at center).
  recommendations:
    allowed_values:
    - BREADTH_11_TO_32_HASTA
    forbidden_values:
    - OUTSIDE_11_TO_32_HASTA
    remedies:
    - CENTRAL_SHILANYAS_FOR_EXISTING_HOUSE
  exceptions:
  - TOWNS_PLANNING_MAY_USE_AYADI
  conflicts_with:
  - NONE
  source_page: 340
  citation: '[BK-06 | p.340]'
  verbatim_quote: Aayadi formula can only be used for a house with Breadth between eleven to thirty-two hasth.
  book_rationale: BK-06 bounds Ayadi formula usage strictly to 11..32 hasta residential breadth and avoids forcing demolition on existing homes.
- rule_id: RULE-BK06-0052
  title: House Length < 2x Breadth, Wall Thickness = B/16, Floor Decay = 1/12
  domain: PROPORTION_AYADI
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.length
  - plot.width
  - plot.thickness
  - plot.level_profile
  - derived.geometry.plot_aspect_ratio
  condition_expression: IF length >= 2 * width THEN DEFECT; brick_wall_thickness = width / 16; floor_height_next = floor_height_prev * (11 / 12)
  formula_expression: aspect < 2.0; wall_t = B / 16; H_ground = B/16 + 4; H_n = H_{n-1} * (11/12)
  evaluation:
    status: FORMULA
    severity: HIGH
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Rejects length >= 2x breadth, computes brick wall thickness as breadth/16 (exempting wood houses), and reduces upper floor height by 1/12.
  recommendations:
    allowed_values:
    - LENGTH_LT_2X_BREADTH
    - WALL_B_DIV_16
    - FLOOR_DECAY_1_12
    forbidden_values:
    - LENGTH_GE_2X_BREADTH
    remedies:
    - ADJUST_ASPECT_OR_WALL_THICKNESS
  exceptions:
  - WOOD_HOUSE_EXEMPT_WALL_B_DIV_16
  conflicts_with:
  - NONE
  source_page: 358
  citation: '[BK-06 | p.358]'
  verbatim_quote: The length of the house should not be twice or more of its breadth.
  book_rationale: BK-06 confirms BK-01 aspect ratio < 2:1, brick wall B/16, and 1/12 upper-floor height reduction formulas.
- rule_id: RULE-BK06-0053
  title: Universal Bed & Chair Proportion Standards (ADR-011)
  domain: PROPORTION_AYADI
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - fixtures[].type
  - fixtures[].attributes
  - engine_config.vkp_bed_proportion_mode
  condition_expression: IF mode=='STANDARD_HALF_QUARTER' THEN W=L/2, H=L/4 ELSE IF mode=='HEIGHT_ONE_THIRD' THEN H=L/3 ELSE IF mode=='ROYAL_MINUS_EIGHTH' THEN W=L/2-(L/16); chair_width = bed_width / 4
  formula_expression: L_universal IN {81, 90} in; chair_w = W / 4
  evaluation:
    status: FORMULA
    severity: LOW
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Encodes 81"/90" bed standards and 1/4-bed chair width while toggling between BK-06 internal W=L/2, H=L/4 (p.514), H=L/3 (p.519), and royal W=L/2-L/16 (p.1102).
  recommendations:
    allowed_values:
    - BED_81IN
    - BED_90IN
    - CHAIR_QUARTER_BED_WIDTH
    forbidden_values:
    - MISMATCHED_BODY_PROPORTION
    remedies:
    - MATCH_ACTIVE_BED_PROPORTION_MODE
  exceptions:
  - NONE
  conflicts_with:
  - CONFLICT-029
  source_page: 514
  citation: '[BK-06 | p.514]'
  verbatim_quote: The width should be half the length, The height should be half the width.
  book_rationale: BK-06 defines explicit furniture ratios conflicting with BK-01 cot 3:5 proportions and internally across p.514/p.519/p.1102.
- rule_id: RULE-BK06-0054
  title: Subterranean Shailya 7-Foot Clearing Depth & Shailyodwar Remedy
  domain: REMEDY
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.shailya_profile
  - brahmasthana.obstructions
  condition_expression: IF buried_shailya IN ['BONES','SKULL','HAIR','COAL','ASH','IRON','WOOD','DRY_GRASS'] AND excavation_depth_ft < 7.0 THEN DEFECT ELSE IF shailyodwar_completed == true THEN REMEDY
  formula_expression: clearing_depth >= 7.0 ft (or until water stream / bedrock)
  evaluation:
    status: REMEDY
    severity: HIGH
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Cites Agni Purana recommending 7 ft excavation (or down to water/rock) to clear bones, coal, ash, hair, or iron; prescribes Shailyodwar for unknown/legacy Shailya.
  recommendations:
    allowed_values:
    - CLEARED_7_FT
    - SHAILYODWAR_COMPLETED
    forbidden_values:
    - BURIED_BONES
    - BURIED_COAL
    - BURIED_ASH
    - BURIED_IRON
    - BURIED_HAIR
    remedies:
    - EXCAVATE_7_FT_CLEAR_DEBRIS
    - PERFORM_SHAILYODWAR
  exceptions:
  - BELOW_7_FT_NO_IMPACT
  conflicts_with:
  - NONE
  source_page: 1209
  citation: '[BK-06 | p.1209]'
  verbatim_quote: Vedic Text Agni Puran mentions digging 7 feet deep below the surface to clear any shailya.
  book_rationale: BK-06 quantifies subterranean defect remediation depth at 7 ft and prescribes Shailyodwar for occupied structures.
- rule_id: RULE-BK06-0055
  title: Natural Barriers Canceling External Vedh Defects
  domain: REMEDY
  tradition_profile: BK-06:Classical_North_VishwakarmaPrakash
  determinism_status: FULLY_DETERMINISTIC
  inputs_required:
  - plot.vedh_profile
  - surroundings.adjacent_landmarks
  condition_expression: IF barrier_between_defect_and_house IN ['WALL','RIVER','LAKE','MOUNTAIN','WIDE_ROAD','RUGGED_PATH','DEEP_FOREST','LOTUS_COLONY'] OR defect_not_visible_across_river == true THEN ACCEPTABLE
  formula_expression: NONE
  evaluation:
    status: ACCEPTABLE
    severity: MEDIUM
    score_delta: NOT_SPECIFIED_IN_BK06
    effect_summary: Neutralizes external Vedh blemishes when separated by a wide road, wall, river, lake, mountain, deep forest, or elevation drop blocking direct line-of-sight.
  recommendations:
    allowed_values:
    - WIDE_ROAD_BUFFER
    - WALL_SCREEN
    - RIVER_OR_LAKE_BARRIER
    - BEL_POMEGRANATE_BORDER
    forbidden_values:
    - DIRECT_UNSCREENED_VEDH
    remedies:
    - ERECT_INTERVENING_SCREEN_WALL
    - PLANT_BEL_POMEGRANATE_SAFFRON
  exceptions:
  - NONE
  conflicts_with:
  - NONE
  source_page: 1311
  citation: '[BK-06 | p.1311]'
  verbatim_quote: Or there is a lake/river/mountain in between,
  book_rationale: BK-06 catalogs natural and constructed screening buffers that cancel external sight-line Vedh defects.
```
