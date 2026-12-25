# Vastu Rules Handbook — BK-01 through BK-06 (v1.1)

Source: *Handbook of Vastu* by B. Niranjan Babu (`BK-01`) + *16-Zone Vastu Shastra & Remedial Audit Reference (MahaVastu Method)* (`BK-02`) + *Elemental Balancing Through Colours in Vastu Shastra (Journal Paper)* (`BK-03`) + *Correct Vastu Energy Zone Gridding Methodology (IJSREM Paper)* (`BK-04`) + *AppliedVastu Flat & Apartment Vastu Reference* (`BK-05`) + *The Vishwakarma Prakash Retold (Ancient Science of Vastu)* by Siddharth Borad & Dr. Jayshree Om (`BK-06`)  
Tradition Profiles: `BK-01:Classical_8Dir_NiranjanBabu` | `BK-02:Modern_16Zone_32Entrance` | `BK-03:Modern_16Zone_ElementalColor` | `BK-04:Geometric_Gridding_Methodology` | `BK-05:Modern_Apartment_AppliedVastu` | `BK-06:Classical_North_VishwakarmaPrakash`  
Stage: Stage 12A (v1.1 — Stages 1–5 `BK-01`–`BK-05` preserved intact + `BK-06` diff-merge)

---

## 1. Mathematical & Geometric Foundations (BK-01)

*Populated strictly from extracted `workspace/bk01_pages/page_XXX.txt` batches.*

### 1.1 Compass & True North Alignment

- Compound wall and building must align directly to the four cardinal directions (`[BK-01 | p.039]`, `RULE-BK01-0043`).
- Gnomon (`Sankhu`) construction (`[BK-01 | p.039]`–`[BK-01 | p.040]`, `RULE-BK01-0044`, `RULE-BK01-0045`): circle radius `R = 2 * h` around gnomon; line between forenoon and afternoon shadow intercepts gives East-West line; two intersecting circles of radius `d = ||P_e - P_w||` ("fish") define North-South line.
- Valid Sankhu measurement windows (`RULE-BK01-0046`, `[BK-01 | p.040]`): `Kanya` (August–September) or `Vrishabha` (April–May) to limit `apachchhaya` (penumbra) error.
- East-facing buildings are highly auspicious (`RULE-BK01-0047`, `[BK-01 | p.041]`); compass is noted as a modern simpler instrument (magnetic declination handling logged in `OQ-014`).

### 1.2 Plot Center & Brahmasthan

- `Brahmasthana`: the central portion of the plot or the space around the navel of the Vastu Purusha (`[BK-01 | p.025]`).
- `Brahmanabhi` / `Brahmabindu`: the centre of gravity (geometric centroid) of the plot (`[BK-01 | p.025]`, `RULE-BK01-0014`).
- On the 81-pada (`9x9`) `Paramasayika padavinyasa` grid, `Brahmasthana` corresponds to the central `9` squares (`rows 3..5, cols 3..5`, 0-indexed; `9/81 = 1/9` of area) around the navel (`Nabhi`) (`[BK-01 | p.056]`, `RULE-BK01-0064`).
- `Marma` vulnerable lines and points (`[BK-01 | p.057]`–`[BK-01 | p.058]`, `RULE-BK01-0066`): `Nadi` (N-S line), `Vamsa` (E-W line), `Konasutra` (diagonals across `Brahmasthana`), and exact midpoints of squares; must remain free of nails, pillars, pegs, and heavy objects.

### 1.3 Vastu Purusha Mandala Grids

- `Vastu Purusha` is the presiding deity of the plot, laid face down and held down by `45` deities (`[BK-01 | p.020]`).
- `Paramasayika` diagram (Fig 2.01, `[BK-01 | p.021]`) lists the deities keeping Vastu Purusha on the plot (exact grid cell positions flagged in `OQ-004`).
- Three Vastu types referenced: `Nitya Vastu` (gaze changes every 3 hours in a day, `[BK-01 | p.021]`), `Chara Vastu` (seasonal gaze shifts across South/West/North/East by 3-month lunar groups, `[BK-01 | p.021]`–`[BK-01 | p.022]`), and `Sthira Vastu` (permanent building placement: head `NE`, right arm `SE`, left arm `NW`, feet `SW`, `[BK-01 | p.022]`).
- `Pitha` diagram (Mayamata, Fig 3.01, `[BK-01 | p.024]`–`[BK-01 | p.025]`): maps 8 directions plus `Brahmasthana`.
- `Pechaka` diagram (Fig 3.02, `[BK-01 | p.025]`): divides the plot into 4 corner sectors (`NW`, `NE`, `SE`, `SW`) around `Brahmanabhi`/`Brahmabindu`.

### 1.4 Units of Measurement & Conversions

- From Manasara reference (`[BK-01 | p.017]`): `1 hasta = 24 angulas`; `angula` is the breadth of a thumb (`roughly 3/4 of an inch`, tracked in `OQ-002` pending Chapter 9); `taala` is sculptural measure (span between tips of a fully stretched thumb and middle finger).
- Confirmed from Sankhu table (`[BK-01 | p.039]`): `24 angulas = 18"` (`1 angula = 0.75 in`), `18 angulas = 13.5"`, `5 angulas = 3.75"`, `2 cubits = 36"` (`1 cubit = 18 in = 24 angulas = 1 hasta`). OCR discrepancy on Uttama base `6 angulas (4")` logged in `OQ-012`.
- Six measurement dimensions (`[BK-01 | p.044]`): `Maana` (height/length), `Pramaana` (breadth), `Parimaana` (width/circumference), `Lambamaana` (plumbline), `Unmana` (thickness), `Upamana` (interspace); exterior `Ghanamana` vs interior `Aghanamana`; `Adimana` (primary/comparative); `Talamana` (sculptural).
- Manasara linear unit ladder (`RULE-BK01-0050`, `[BK-01 | p.045]`): `8 paramaanu = 1 ratha dhooli`; `8 ratha dhooli = 1 vaalagna`; `8 vaalagna = 1 liksha`; `8 liksha = 1 yooka`; `8 yooka = 1 yava`; `8 yava = 1 angula`; `12 angula = 1 vitasti`; `2 vitasti = 1 kishku (hasta = 24 angula)`; `25 angula = 1 praajaapatya`; `26 angula = 1 dhanurmushti`; `4 dhanurmushti = 1 dhanda`; `8 dhanda = 1 raju` (`832 angula = 52 ft` at `0.75 in/angula`).
- **INTERNAL_CONFLICT (`RULE-BK01-0051`, `OQ-013`, `[BK-01 | p.045]`):** P.K. Acharya gives `1 angula = 0.75 in` (`1.905 cm`), whereas Mayamata reference gives `8 yava = 3 cm` (`1 angula = 3.0 cm`). Engine configuration must explicitly select `engine_config.angula_standard`.

### 1.5 Ayadi Shadvarga Formulas

- The six formulae named `Ayadi Shadvarga` (`[BK-01 | p.019]`, `[BK-01 | p.046]`–`[BK-01 | p.047]`): (1) `Aya` (increase/profit), (2) `Vyaya` (decrease/loss), (3) `Rksa` / `Nakshatra`, (4) `Yoni` (source/orientation), (5) `Vara` (week/solar day), (6) `Tithi` (lunar day).
- **Manasara Equations (`[BK-01 | p.047]`–`[BK-01 | p.050]`):**
  - `Aya = (l * 8) % 12` (`RULE-BK01-0052`) — remainders `0, 3..11` positive; `1, 2` negative.
  - `Vyaya = (b * 9) % 10` (`RULE-BK01-0053`) — Table 10.02.
  - Balance rule (`RULE-BK01-0054`): `Aya > Vyaya` (prosperity), `Aya == Vyaya` (no defect), `Aya < Vyaya` (inauspicious).
  - `Rksa = (l * 8) % 27` (`RULE-BK01-0055`) — odd auspicious, even inauspicious (Manasara Ch. LXIV conflict logged in `OQ-018`).
  - `Yoni = (b * 3) % 8` (`RULE-BK01-0056`) — odd auspicious cardinal (`1` Dhwaja->E best, `3` Simha->S, `5` Vrishabha->W, `7` Gaja->N); even/0 bad (`2` Dhuma->SE, `4` Shwana->SW, `6` Khara->NW, `0/8` Kaaka->NE).
- **Brihat Samhita Yoni Variant (`RULE-BK01-0057`, `OQ-019`, `[BK-01 | p.050]`):** `Yoni = (l * b) % 8`.
- **Additional Shadvarga & Vayas Equations (`[BK-01 | p.051]`–`[BK-01 | p.054]`):**
  - `Vara = (c * 9) % 7` (`RULE-BK01-0059`, `c` definition flagged in `OQ-021`) — favourable: `2` Mon, `4` Wed, `5` Thu, `6` Fri; unfavourable: `1` Sun, `3` Tue, `0/7` Sat.
  - `Tithi = (c * 9) % 30` (`RULE-BK01-0060`, mod-15 wrap flagged in `OQ-022`) — Table 10.05; Pournima exception noted.
  - Input basis (`RULE-BK01-0061`, `[BK-01 | p.053]`): building dimensions (not site) in `hasta` (cubit). Worked example discrepancy (`h = 13` vs `8`) logged in `OQ-020`.
  - `Vayas (age in years) = ((l * b) * 27) % 100` (`RULE-BK01-0062`, `[BK-01 | p.054]`). Worked example: `((40 * 27) * 27) % 100 = 29160 % 100 = 60` years.
  - Core four priority (`RULE-BK01-0063`, `[BK-01 | p.054]`): `Aya`, `Vyaya`, `Yoni`, and `Rksa` (`Nakshatra`) are the four primary Shadvarga checks.

---

### 1.6 Modern 16-Zone, 32-Entrance, 45-Devta & Bar-Chart Math (BK-02)

- **Plot centre & True North (`RULE-BK02-0001`, `[BK-02 | p.003]`):** Plot centre = area centroid of the closed boundary polygon; True North bearing applies magnetic declination to the plan top-edge compass reading (`true_north_deg = (compass_top_edge_deg + magnetic_declination_deg) % 360`).
- **16-zone & 8-direction overlay (`RULE-BK02-0002`, `[BK-02 | p.003]`):** Solid radial lines define `16` zones overlaid on dotted `8` directions (`45°` each); ideal mean area share per zone is `100% / 16 = 6.25%`.
- **Lines of Balance (`RULE-BK02-0003`, `[BK-02 | p.004]`):** `min_line = (6.25 + MIN(shares)) / 2.0`, `max_line = (6.25 + MAX(shares)) / 2.0`; share `< min_line` → `CUT`, share `> max_line` → `EXTENSION`, else `BALANCED`.
- **MV Shakti Chakra (`RULE-BK02-0006`, `[BK-02 | p.005]`):** Concentric rings centred on plot centroid with measured North: `Brahma + 44 devtas` (`45` total), `32 entrance padas` with `N4` and `N5` meeting at True North (`0°`), `16 zones`, and the `360°` degree ring.
- **Building Prakriti (`RULE-BK02-0008`, `[BK-02 | p.006]`):** `fire_sum = SUM(E, ESE, SE, SSE, S, SSW)` (6 zones), `air_sum = SUM(SW, WSW, W, WNW, NW)` (5 zones), `water_sum = SUM(NNW, N, NNE, NE, ENE)` (5 zones); the top two groups define the building nature.
- **Balance Remedy Polarity (`RULE-BK02-0007`, `[BK-02 | p.006]`):** `Reduced`/`CUT` zones are strengthened with a tape or strip of the element that feeds them; `Extended`/`EXTENSION` zones are calmed with a tape or strip of the element they feed.
- **Astro-Vastu Coordinates & Directed Hits (`RULE-BK02-0013`–`RULE-BK02-0016`, `[BK-02 | p.011]`, `[BK-02 | p.014]`, `[BK-02 | p.015]`):** Placidus cusps, sidereal Lahiri ayanamsa; 12 zodiac signs map to 12 zones (`Aries→E`, `Taurus→NW`, `Gemini→NNW`, `Cancer→NNE`, `Leo→ENE`, `Virgo→N`, `Libra→WSW`, `Scorpio→SW`, `Sagittarius→NE`, `Capricorn→S`, `Aquarius→W`, `Pisces→SE`); forward zodiacal delta `delta = (target_lon - caster_lon) % 360`, orb `±5°`, positive `{30,60,120,150}°`, hard hit `{45,90,135,180}°`, Rahu/Ketu receive only.

### 1.7 Five-Element Interaction & Color Balancing Model (BK-03)

- **Core defect rule (`RULE-BK03-0001`, `[BK-03 | p.001]`):** Anti-color in any zone or anti-element in an anti-direction produces a Vastu defect.
- **Creation cycle (`RULE-BK03-0006`, `[BK-03 | p.003]`):** `SPACE → WATER → AIR → FIRE → EARTH → SPACE` (resolves creation cycle of `OQ-056`).
- **Destruction / Anti-Element pairs (`RULE-BK03-0007`, `[BK-03 | p.003]`):** Directed destruction edges `EARTH → WATER`, `WATER → FIRE`, `FIRE → SPACE`; symmetric anti-element pairs `{WATER, FIRE}`, `{WATER, EARTH}`, `{AIR, SPACE}`, `{FIRE, SPACE}` (ambiguity in `"so is earth"` after `Air-Space` logged in `OQ-057`).
- **32-entrance angular division (`RULE-BK03-0010`, `[BK-03 | p.004]`):** `32` entrance padas at `11.25°` each (`8` per cardinal direction; `32 × 11.25° = 360.0°`), resolving the `11.25°` literal arc width in `OQ-054`.

### 1.8 Comparative Gridding Geometry & Angular Projection Mathematics (BK-04)

- **Equal-Angle `Shakti Chakra` (`RULE-BK04-0001`, `[BK-04 | p.001]`):** `16 zones = 360° / 16 = 22.5°`; `32 entrances = 22.5° / 2 = 11.25°` (resolves literal `22.5°` and `11.25°` strings in `OQ-054`, while rejected by `BK-04` under `CONFLICT-014`).
- **True North Anchor (`RULE-BK04-0003`, `[BK-04 | p.002]`):** `0°` True North bisects `N5` (`Soma`) in half (`4` cells west, `4` cells east, center cell split in two), conflicting with `BK-02` `N4`/`N5` boundary at `0°` (`CONFLICT-015`).
- **Two-Step Rectangular Plot Gridding (`RULE-BK04-0004`, `[BK-04 | p.002]`):** Step 1: centered `9×9` square grid of side `MIN(plot.length, plot.width)`; Step 2: extend radial lines from center to cut plot corners (closed-form algebraic projection omitted, `OQ-061`).
- **Unequal `81-Padvinyaas` 16-Zone Angular Table (`RULE-BK04-0005`, `[BK-04 | p.003]`):** Repeating per `90°` quadrant: `N/E/S/W = 24.8°`, `NNE/ESE/SSW/WNW = 22.7°`, `NE/SE/SW/NW = 23.1°`, `ENE/SSE/WSW/NNW = 19.4°` (`4 × 90.0° = 360.0°`; unrounded CAD derivation omitted, `OQ-062`).

### 1.9 Apartment & Multi-Story Flat Boundary Rules (BK-05)

- **17-Zone Apartment Model (`RULE-BK05-0004`, `[BK-05 | p.011]`):** Evaluates `16` outer directional zones plus `Centre` as the 17th zone (`OPEN_AREA` at `Centre` = `Auspicious`).
- **32-Division Entrance Ring & 45-Devta Index (`RULE-BK05-0001`, `RULE-BK05-0002`, `[BK-05 | p.007]`, `[BK-05 | p.010]`):** Overlays 32 entrance padas (`Shosha`/`Papyashma` flagged inauspicious) and 45 Devtas starting at `1 = Surya` (`CONFLICT-017`, `OQ-065`).
- **Normalized Zonal Strength (`RULE-BK05-0005`, `[BK-05 | p.012]`):** Measures 16-zone area strength relative to `BalanceUnit = 1.00`, flagging zones `< LowerUnit` or `> UpperUnit` (`OQ-066`).
- **Unstated Multi-Story Rules:** Lift/elevator placement, corridor T-junctions, floor-number adjustments, shared walls, and flat-vs-tower centroid separation are `NOT_SPECIFIED_IN_BK05` (`OQ-069`).

### 1.10 North Indian Classical Proportions, Mandala & Ayadi Rules (BK-06)

- **Physical Unit Scale (`RULE-BK06-0049`, `[BK-06 | p.538]`, `CONFLICT-021`, `ADR-010`):** `8 yav = 1 ungal = 1.0 in`; `1 hasth = 24 ungal = 24 in = 60.96 cm`; `1 dand = 4 hasth = 96 in`; `1 vansh = 10 hasth`; `1 kosh = 2000 dand`; `1 yojan = 4 kosh`; `1 nivartan = 20 hasth`.
- **Area-Based 9-Parameter `Ayadi` (`Navapadartha`) (`RULE-BK06-0050`, `[BK-06 | p.300]`–`[BK-06 | p.305]`, `CONFLICT-020`, `ADR-009`):** Using `Pind = length_hasth * breadth_hasth`: `Aay = (Pind * 9) % 8` (internal variant `Pind % 8` on `p.282`), `Vaar = (Pind * 9) % 7`, `Ansh = (Pind * 6) % 9`, `Dravya = (Pind * 8) % 12`, `Rinh = (Pind * 3) % 8`, `Nakshatra = (Pind * 8) % 27`, `Tithi = (Pind * 8) % 15`, `Yog = (Pind * 4) % 27`, `Aayu = (Pind * 8) % 120`. Require `Aay > Rinh` and `Dravya > Vyay`. Applicable to `11 <= breadth_hasth <= 32` (`RULE-BK06-0051`, `[BK-06 | p.340]`).
- **Mandala Grid, `Marma`, `Vansh`, `Shira` & `Nabhi` (`RULE-BK06-0026`–`0030`, `[BK-06 | p.540]`, `p.582`, `p.589`–`591`, `p.367`):** `81` cells for homes (`64` temples/towns, `100` palaces, `196` reservoirs); `AC == BD` squareness test; `pad = dim / 9`, `marma = max(pad_l, pad_w) / 8`, `vansh_in = pad_hasth`, `shira_in = 1.5 * vansh_in` (`OQ-076`); vertical `nabhi = 2/5` height from base.
- **Architectural & Door Ratios (`RULE-BK06-0035`, `0037`, `0038`, `0052`, `0053`):** `length < 2 * breadth`; `wall_thickness = breadth / 16` (brick only); upper floor `H_n = H_{n-1} * (11 / 12)`; `door_height = (2 / 3) * house_height`; external `Dvar Vedh` clears at `distance > 2 * house_height`; `H:W` internal conflict `3:1` (`p.407`) vs `2:1` (`p.956`, `p.959`, `CONFLICT-027`).

---

## 2. Master Reference Lookup Tables (BK-01)

### 2.1 Eight Directions & Governing Attributes

| Direction | Sanskrit Name | Element | Deity / Planet (if stated) | Other Attributes (if stated) | Citation |
| --- | --- | --- | --- | --- | --- |
| `NW` | `vayuvya` | NOT_SPECIFIED_IN_BK01 | `Vayu` (wind-god) | Vastu Purusha left arm (`Sthira Vastu`); `Pechaka` sector A; Guest rooms | `[BK-01 | p.022]`, `[BK-01 | p.024]`, `[BK-01 | p.087]` |
| `N` | `uttara` | NOT_SPECIFIED_IN_BK01 | NOT_SPECIFIED_IN_BK01 | `Chara Vastu` gaze in Phalguna/Chaitra/Vaishaka | `[BK-01 | p.022]`, `[BK-01 | p.024]` |
| `NE` | `eashanya` | NOT_SPECIFIED_IN_BK01 | Confluence of `Kubera` and `Indra` | Vastu Purusha head (`Sthira Vastu`); `Pechaka` sector B; Pooja | `[BK-01 | p.022]`, `[BK-01 | p.024]`, `[BK-01 | p.098]` |
| `E` | `Poorva` | NOT_SPECIFIED_IN_BK01 | NOT_SPECIFIED_IN_BK01 | `Chara Vastu` gaze in Jyeshta/Ashada/Shravana | `[BK-01 | p.022]`, `[BK-01 | p.024]` |
| `SE` | `Agneya` | NOT_SPECIFIED_IN_BK01 | `Agni` (fire-god) | Vastu Purusha right arm (`Sthira Vastu`); `Pechaka` sector C; Kitchen | `[BK-01 | p.022]`, `[BK-01 | p.024]`, `[BK-01 | p.088]` |
| `S` | `dakshina` | NOT_SPECIFIED_IN_BK01 | NOT_SPECIFIED_IN_BK01 | `Chara Vastu` gaze in Bhadrapada/Ashwayuja/Karthika | `[BK-01 | p.021]`, `[BK-01 | p.025]` |
| `SW` | `nairutya` | NOT_SPECIFIED_IN_BK01 | NOT_SPECIFIED_IN_BK01 | Vastu Purusha feet (`Sthira Vastu`); `Pechaka` sector D | `[BK-01 | p.022]`, `[BK-01 | p.025]` |
| `W` | `paschima` | NOT_SPECIFIED_IN_BK01 | NOT_SPECIFIED_IN_BK01 | `Chara Vastu` gaze in Margasira/Pushya/Magha | `[BK-01 | p.021]`, `[BK-01 | p.025]` |
| `CENTER` | `Brahmasthana` (`Brahmanabhi` / `Brahmabindu`) | NOT_SPECIFIED_IN_BK01 | `BRAHMA` (Fig 2.01) | Central portion / navel / centre of gravity of the plot | `[BK-01 | p.021]`, `[BK-01 | p.025]` |

### 2.2 Room Placement Matrix

| Room Type | Ideal Directions | Acceptable Directions | Forbidden Directions | Rule IDs | Citations |
| --- | --- | --- | --- | --- | --- |
| Family deity temple | NOT_SPECIFIED_IN_BK01 | `CENTER` (`Brahmasthana`) | NOT_SPECIFIED_IN_BK01 | `RULE-BK01-0065` | `[BK-01 | p.057]` |
| Garage | `NW`, `SE` (touching compound wall only) | NOT_SPECIFIED_IN_BK01 | touching main building | `RULE-BK01-0082`, `RULE-BK01-0086`, `RULE-BK01-0090` | `[BK-01 | p.068]`, `[BK-01 | p.069]` |
| Treasury | `N` | NOT_SPECIFIED_IN_BK01 | NOT_SPECIFIED_IN_BK01 | `RULE-BK01-0083`, `RULE-BK01-0185` | `[BK-01 | p.069]`, `[BK-01 | p.138]` |
| Pooja / Verandah / Portico | Pooja: `NE` (`CENTER` big plot); Verandah: `E`/`N`/`NE`; Portico: `NE` (parking: `N`/`E`) | Kitchen `NE` facing `W` (pooja fallback) | Pooja inside bedroom; parking portico in `NE`/`SW` | `RULE-BK01-0084`, `RULE-BK01-0131`, `RULE-BK01-0132`, `RULE-BK01-0148`, `RULE-BK01-0149` | `[BK-01 | p.069]`, `[BK-01 | p.094]`, `[BK-01 | p.095]`, `[BK-01 | p.107]` |
| Living Room | `N`, `E`, `NE` | NOT_SPECIFIED_IN_BK01 | Inner walls on `Konasutra`; loads in center | `RULE-BK01-0128`, `RULE-BK01-0129` | `[BK-01 | p.092]`, `[BK-01 | p.093]` |
| Bath | `E` (`Aditi` block) | NOT_SPECIFIED_IN_BK01 | Door on `SW` | `RULE-BK01-0085`, `RULE-BK01-0112`–`RULE-BK01-0115` | `[BK-01 | p.069]`, `[BK-01 | p.084]`, `[BK-01 | p.085]` |
| Dining | `E` (with `SE` kitchen), `W` (with `NW` kitchen); `S` (`OQ-034`) | NOT_SPECIFIED_IN_BK01 | NOT_SPECIFIED_IN_BK01 | `RULE-BK01-0085`, `RULE-BK01-0087`, `RULE-BK01-0124`, `RULE-BK01-0125`, `RULE-BK01-0185` | `[BK-01 | p.069]`, `[BK-01 | p.090]`, `[BK-01 | p.138]` |
| Kitchen | `SE` (`Agni`) | `NW` (fallback) | `NE`, `SW`, `N`, `E`, `S`, `W`, `CENTER` | `RULE-BK01-0086`, `RULE-BK01-0121`, `RULE-BK01-0122` | `[BK-01 | p.069]`, `[BK-01 | p.088]`, `[BK-01 | p.089]` |
| Bedroom (general) | `S` | NOT_SPECIFIED_IN_BK01 | `SE` (especially for couples) | `RULE-BK01-0087`, `RULE-BK01-0138` | `[BK-01 | p.069]`, `[BK-01 | p.100]` |
| Master Bedroom / Dressing / Asset Store | `SW` | NOT_SPECIFIED_IN_BK01 | NOT_SPECIFIED_IN_BK01 | `RULE-BK01-0088`, `RULE-BK01-0108`–`RULE-BK01-0111` | `[BK-01 | p.069]`, `[BK-01 | p.082]`, `[BK-01 | p.083]` |
| Children's Room / Study Room | `W`, `N` | NOT_SPECIFIED_IN_BK01 | NOT_SPECIFIED_IN_BK01 | `RULE-BK01-0089`, `RULE-BK01-0116`, `RULE-BK01-0117` | `[BK-01 | p.069]`, `[BK-01 | p.086]` |
| Granary / Toilet / Animal Shed / Guest Room | `NW` (`Vayu`) | Toilet: `SE` (alternate) | Toilet: `NE`, `SW`, `CENTER`; young children in `NW` | `RULE-BK01-0090`, `RULE-BK01-0119`, `RULE-BK01-0120`, `RULE-BK01-0134`–`RULE-BK01-0136` | `[BK-01 | p.069]`, `[BK-01 | p.087]`, `[BK-01 | p.097]`–`[BK-01 | p.099]` |

### 2.3 Color Recommendations Table

| Room / Direction | Recommended Colors | Forbidden Colors | Rule IDs | Citations |
| --- | --- | --- | --- | --- |
| Children's / Study Room (bulb) | `GREEN` | NOT_SPECIFIED_IN_BK01 | `RULE-BK01-0118` | `[BK-01 | p.086]` |
| Kitchen (walls) | `SOFT_PINK`, `ORANGE` | NOT_SPECIFIED_IN_BK01 | `RULE-BK01-0123` | `[BK-01 | p.088]` |
| Dining Room (walls) | `SOFT_PINK`, `ORANGE`, `CREAM` | NOT_SPECIFIED_IN_BK01 | `RULE-BK01-0126` | `[BK-01 | p.090]` |
| Living Room (walls) | `WHITE`, `SOFT_BLUE`, `SOFT_GREEN` | NOT_SPECIFIED_IN_BK01 | `RULE-BK01-0130` | `[BK-01 | p.093]` |
| Prayer / Pooja Room (walls) | `WHITE`, `SOFT_BLUE` | NOT_SPECIFIED_IN_BK01 | `RULE-BK01-0133` | `[BK-01 | p.095]` |
| Toilet (walls) | `LIGHT` shades | NOT_SPECIFIED_IN_BK01 | `RULE-BK01-0137` | `[BK-01 | p.099]` |
| Master / Guest / Couple Bedrooms (bulb & walls) | `TRUE_BLUE` bulb; `BLUE` wall hues | NOT_SPECIFIED_IN_BK01 | `RULE-BK01-0140` | `[BK-01 | p.100]` |
| Study Room / Children's (walls) | `SOFT_GREEN` | NOT_SPECIFIED_IN_BK01 | `RULE-BK01-0140` | `[BK-01 | p.100]` |

### 2.4 Plot Shape, Slope, Roads & Water/Fire Matrix

| Feature / Category | Condition | Evaluation | Rule IDs | Citations |
| --- | --- | --- | --- | --- |
| Water-vein indicator | Palm or coconut tree covered with anthills -> southerly water-vein at distance `6 cubits`, depth `20 cubits` | `CONDITIONAL` (`INFO`) | `RULE-BK01-0001` | `[BK-01 | p.015]` |
| Water tank / sump sides | Eastern and western sides longer than southern and northern sides | `IDEAL` (`MEDIUM`) | `RULE-BK01-0002` | `[BK-01 | p.015]` |
| Well placement (Mayamata ref) | Plot zone in `N`, `NE`, or `E` | `IDEAL` (`HIGH`) | `RULE-BK01-0005` | `[BK-01 | p.018]` |
| Well/sump digging & Marma | Dig first in `N_OF_NE`; keep clear of Marma lines | `CONDITIONAL` / `DEFECT` (`HIGH`) | `RULE-BK01-0071`, `RULE-BK01-0072` | `[BK-01 | p.062]`, `[BK-01 | p.063]` |
| Well sub-zones (T13.01/13.02) | `N_OF_NE`, `E_OF_NE` ideal; `W_OF_NW`, `N_OF_NW`, `SW`, `SE`, `CENTER` defects | `CONDITIONAL` (`CRITICAL`) | `RULE-BK01-0073` | `[BK-01 | p.063]`, `[BK-01 | p.064]` |
| Well (Brihat Samhita T13.03) | `N`, `NE` ideal; `E`, `SE`, `S`, `SW`, `W`, `NW` defects (`OQ-025`) | `CONDITIONAL` (`HIGH`) | `RULE-BK01-0074` | `[BK-01 | p.064]` |
| Well (Mayamata Fig 13.03) | `N`, `NE`, `E`, `W` ideal; `NW`, `SE`, `S`, `SW`, `CENTER` defects (`OQ-025`) | `CONDITIONAL` (`HIGH`) | `RULE-BK01-0075` | `[BK-01 | p.065]` |
| Sump shape & proportion | Deep square OR plot-ratio (e.g., `40'x60'` -> `2:3`, depth `2` or `3`) | `CONDITIONAL` (`LOW`) | `RULE-BK01-0076` | `[BK-01 | p.064]`, `[BK-01 | p.065]` |
| Compound wall & pegs | 4 sides; pegs `NE -> NW -> SE -> SW`; detached from main building | `IDEAL` (`MEDIUM`) | `RULE-BK01-0077`, `RULE-BK01-0080` | `[BK-01 | p.066]`, `[BK-01 | p.067]` |
| Compound wall gate | 4th of 9 parts (`T14.01`) & `N_OF_NE`/`E_OF_NE`/`W_OF_NW`/`S_OF_SE`; forbid `S_OF_SW`/`W_OF_SW`/`N_OF_NW`/`E_OF_SE` | `IDEAL` / `DEFECT` (`CRITICAL`) | `RULE-BK01-0078`, `RULE-BK01-0150` | `[BK-01 | p.066]`, `[BK-01 | p.109]` |
| Compound wall height/thickness | `S`/`W` higher & thicker than `N`/`E` | `IDEAL` (`HIGH`) | `RULE-BK01-0079` | `[BK-01 | p.066]`, `[BK-01 | p.067]` |
| Building-to-compound setback | `>= 1/9` of length & breadth; building in `SW` (`N > S`, `E > W`) | `IDEAL` (`HIGH`) | `RULE-BK01-0081`, `RULE-BK01-0091` | `[BK-01 | p.068]`, `[BK-01 | p.070]` |
| Paisacha zone | Keep clear of construction (Fig 15.03, Fig C1.01) | `IDEAL` (`MEDIUM`) | `RULE-BK01-0092` | `[BK-01 | p.070]`, `[BK-01 | p.112]` |
| Landscaping & trees | Trees (`ashoka`, `neem`, `guava`, `coconut`, `banana`) `S`/`W`; herbs `NE`; no indoor thorny plants or door tree | `CONDITIONAL` / `DEFECT` (`MEDIUM`) | `RULE-BK01-0151` | `[BK-01 | p.112]`, `[BK-01 | p.113]` |
| Garden, spacing & rock garden | Garden `NW`; saplings `4 cubits (6 ft)` apart; rock garden `SW`; grafting seasonal map | `IDEAL` / `CONDITIONAL` (`LOW`) | `RULE-BK01-0163`–`RULE-BK01-0165` | `[BK-01 | p.121]`, `[BK-01 | p.122]` |
| Hill station site | Rocks/mounds/trees `S`/`W`; slope `N`/`E`; river `N`/`E`/`NE` | `IDEAL` (`HIGH`) | `RULE-BK01-0172` | `[BK-01 | p.130]` |
| Road-level clearance | Compound `>= road + 2 ft`; plinth `>= compound + 2-3 ft` | `IDEAL` (`HIGH`) | `RULE-BK01-0173` | `[BK-01 | p.131]` |
| Main door (modern 8-subzone) | Favour `N_OF_NE`/`E_OF_NE`/`S_OF_SE`/`W_OF_NW`; forbid `E_OF_SE`/`W_OF_SW`/`S_OF_SW`/`N_OF_NW` | `CONDITIONAL` / `DEFECT` (`HIGH`) | `RULE-BK01-0174` | `[BK-01 | p.132]` |
| Partial upper floor & terrace | Terrace `N`/`E`; partial upper floor `SW` (forbid `NE`/`SE`); decreasing floor heights | `CONDITIONAL` / `DEFECT` (`CRITICAL`) | `RULE-BK01-0157`, `RULE-BK01-0158` | `[BK-01 | p.115]` |
| Split-level floors | Disallowed (uniform floor elevation on all sides) | `DEFECT` (`HIGH`) | `RULE-BK01-0093` | `[BK-01 | p.073]` |
| Septic tank & Garage | Septic: `NW` detached from compound/foundation; Parking portico: `N`/`E` (never `NE`/`SW`) | `IDEAL` / `DEFECT` (`HIGH`) | `RULE-BK01-0142`, `RULE-BK01-0143` | `[BK-01 | p.102]` |
| Basement / Cellar | `N`/`E`/`NE` non-residential, height = ground floor; `SW` forbidden | `CONDITIONAL` / `DEFECT` (`CRITICAL`) | `RULE-BK01-0144` | `[BK-01 | p.103]` |
| Staircase | `S`/`W`/`SW` ideal; `NE`/`CENTER` forbidden; clockwise, `N`/`E` start, `S`/`W` end | `CONDITIONAL` / `DEFECT` (`CRITICAL`) | `RULE-BK01-0145`, `RULE-BK01-0146` | `[BK-01 | p.104]` |
| Mahadwara (9 parts/wall) | `E`: 2,3,4; `S`: 4; `W`: 4,5; `N`: 3,4,5; avoid exact middle (`OQ-030`, `OQ-031`) | `IDEAL` / `DEFECT` (`HIGH`) | `RULE-BK01-0094`–`RULE-BK01-0099` | `[BK-01 | p.074]`, `[BK-01 | p.075]` |
| Plot shape | Square or rectangle (Brihat Samhita) | `IDEAL` (`HIGH`) | `RULE-BK01-0009` | `[BK-01 | p.023]` |
| Corner cut: `SE` | Cut in South-East (loss of wealth, unhappiness through women) | `DEFECT` (`HIGH`) | `RULE-BK01-0010` | `[BK-01 | p.023]` |
| Corner cut: `NW` | Cut in North-West (loss of money and food) | `DEFECT` (`HIGH`) | `RULE-BK01-0011` | `[BK-01 | p.023]` |
| Corner cut: `NE` | Cut in North-East (fall from virtues) | `DEFECT` (`CRITICAL`) | `RULE-BK01-0012` | `[BK-01 | p.023]` |
| Corner cut: `SW` | Cut in South-West (problems through women, death of sons, servile attitude) | `DEFECT` (`CRITICAL`) | `RULE-BK01-0013` | `[BK-01 | p.023]` |
| Cardinal orientation | Plot oriented to cardinal directions | `ACCEPTABLE` / `DEFECT` (`HIGH`) | `RULE-BK01-0015` | `[BK-01 | p.026]` |
| Aspect ratio | Length/width `<= 2.0` (Mayamata `1:1.25`) | `CONDITIONAL` (`MEDIUM`) | `RULE-BK01-0016` | `[BK-01 | p.026]` |
| Slope direction | Slopes toward `N` or `E` | `IDEAL` (`HIGH`) | `RULE-BK01-0017` | `[BK-01 | p.027]` |
| Elevated side by purpose | Temple: elevated `S` (slope `N`); Residential: elevated `W` (slope `E`) | `CONDITIONAL` (`INFO`) | `RULE-BK01-0018` | `[BK-01 | p.027]` |
| Surrounding landmarks | Near temple, near/on burial ground, or near factory | `DEFECT` (`HIGH`) | `RULE-BK01-0019` | `[BK-01 | p.027]` |
| Plot facing | `E`/`N` good; `S`/`W` usable with extra Vastu strength | `CONDITIONAL` (`LOW`) | `RULE-BK01-0020` | `[BK-01 | p.027]` |
| Elevated N/E plot remedy | Already-purchased plot elevated on `N` and/or `E` -> level | `CONDITIONAL` (`MEDIUM`) | `RULE-BK01-0021` | `[BK-01 | p.027]` |
| Forbidden shapes | Triangle, circle, oval, or irregular shapes | `DEFECT` (`HIGH`) | `RULE-BK01-0022` | `[BK-01 | p.028]` |
| Center raised | Center raised like tortoise shell | `DEFECT` (`HIGH`) | `RULE-BK01-0023` | `[BK-01 | p.029]` |
| Plot extension | `NE` growth good; other sides require correction (Fig 4.08) | `IDEAL` (`MEDIUM`) | `RULE-BK01-0024` | `[BK-01 | p.029]` |
| Adjacent plot sizes | Smaller plot between two bigger plots | `DEFECT` (`MEDIUM`) | `RULE-BK01-0025` | `[BK-01 | p.030]` |
| Plot expansion purchase | Buy on `N`, `E`, `NE`; avoid `S`, `W`, `SW`, `SE`, `NW` | `IDEAL` / `DEFECT` (`HIGH`) | `RULE-BK01-0026` | `[BK-01 | p.031]` |
| Soil quality (qualitative) | Soft, sweet smell/taste, not hollow underneath | `IDEAL` (`MEDIUM`) | `RULE-BK01-0027` | `[BK-01 | p.031]` |
| Soil pit refill (24h) | `OVERFLOWS` = fit; `JUST_FILLS` = moderate; `INSUFFICIENT` = unfit | `CONDITIONAL` (`HIGH`) | `RULE-BK01-0028` | `[BK-01 | p.031]` |
| Cardinal elevation/depression | Elevated `S`/`W` or depressed `N`/`E` favorable; inverse adverse | `CONDITIONAL` (`HIGH`) | `RULE-BK01-0029` | `[BK-01 | p.032]` |
| Corner elevation order | `NE < NW < SE < SW` (lowest `NE`, highest `SW`) | `CONDITIONAL` (`HIGH`) | `RULE-BK01-0030` | `[BK-01 | p.033]` |
| Veedhi Shoola (favourable) | `N_OF_NE`, `E_OF_NE`, `S_OF_SE`, `W_OF_NW` | `IDEAL` (`INFO`) | `RULE-BK01-0031`, `RULE-BK01-0032`, `RULE-BK01-0033`, `RULE-BK01-0036` | `[BK-01 | p.034]` |
| Veedhi Shoola (unfavourable) | `E_OF_SE`, `N_OF_NW`, `W_OF_SW`, `S_OF_SW` | `DEFECT` (`HIGH`) | `RULE-BK01-0034`, `RULE-BK01-0035`, `RULE-BK01-0037`, `RULE-BK01-0038` | `[BK-01 | p.034]` |
| Veedhi Shoola tier ranking | Best: `N_OF_NE`, `E_OF_NE`; Moderate: `S_OF_SE`, `W_OF_NW` | `IDEAL` (`INFO`) | `RULE-BK01-0039` | `[BK-01 | p.036]` |
| Corner plot direction | `NE` best; avoid `SE`, `NW`, `SW` | `CONDITIONAL` (`HIGH`) | `RULE-BK01-0040` | `[BK-01 | p.037]` |
| Pre-construction site prep | Plough, level, clear nails/hair/bones/rubbish/litter | `ACCEPTABLE` (`MEDIUM`) | `RULE-BK01-0042` | `[BK-01 | p.038]` |

### 2.5 Ayadi Remainder Lookup Tables

| Parameter | Formula / Divisor | Remainder | Interpretation / Value | Rule IDs | Citations |
| --- | --- | --- | --- | --- | --- |
| `Aya` | `(l * 8) % 12` | `0` | Good for religious merits | `RULE-BK01-0052` | `[BK-01 | p.048]` |
| `Aya` | `(l * 8) % 12` | `1` | Becomes poor (negative) | `RULE-BK01-0052` | `[BK-01 | p.047]`, `[BK-01 | p.048]` |
| `Aya` | `(l * 8) % 12` | `2` | Ill health to wife (negative) | `RULE-BK01-0052` | `[BK-01 | p.047]`, `[BK-01 | p.048]` |
| `Aya` | `(l * 8) % 12` | `3` | Attraction of fortunes | `RULE-BK01-0052` | `[BK-01 | p.047]` |
| `Aya` | `(l * 8) % 12` | `4` | Victorious | `RULE-BK01-0052` | `[BK-01 | p.047]` |
| `Aya` | `(l * 8) % 12` | `5` | Sudden surprises (pleasant) | `RULE-BK01-0052` | `[BK-01 | p.047]` |
| `Aya` | `(l * 8) % 12` | `6` | Righteous desires become fruitful | `RULE-BK01-0052` | `[BK-01 | p.047]` |
| `Aya` | `(l * 8) % 12` | `7` | Becomes spiritually inclined | `RULE-BK01-0052` | `[BK-01 | p.047]` |
| `Aya` | `(l * 8) % 12` | `8` | Enjoys the good things of life | `RULE-BK01-0052` | `[BK-01 | p.047]` |
| `Aya` | `(l * 8) % 12` | `9` | Acquires much wealth | `RULE-BK01-0052` | `[BK-01 | p.047]` |
| `Aya` | `(l * 8) % 12` | `10` | Abundance of good | `RULE-BK01-0052` | `[BK-01 | p.047]` |
| `Aya` | `(l * 8) % 12` | `11` | Name and Fame | `RULE-BK01-0052` | `[BK-01 | p.047]` |
| `Vyaya` | `(b * 9) % 10` | `0` | Conducive to happiness | `RULE-BK01-0053` | `[BK-01 | p.048]` |
| `Vyaya` | `(b * 9) % 10` | `1` | Achieves Success | `RULE-BK01-0053` | `[BK-01 | p.048]` |
| `Vyaya` | `(b * 9) % 10` | `2` | Will be victorious | `RULE-BK01-0053` | `[BK-01 | p.048]` |
| `Vyaya` | `(b * 9) % 10` | `3` | Moderate | `RULE-BK01-0053` | `[BK-01 | p.048]` |
| `Vyaya` | `(b * 9) % 10` | `4` | Enjoys the good things of life | `RULE-BK01-0053` | `[BK-01 | p.048]` |
| `Vyaya` | `(b * 9) % 10` | `5` | Victorious over enemies | `RULE-BK01-0053` | `[BK-01 | p.048]` |
| `Vyaya` | `(b * 9) % 10` | `6` | Problems of the eye | `RULE-BK01-0053` | `[BK-01 | p.048]` |
| `Vyaya` | `(b * 9) % 10` | `7` | Acquires wealth | `RULE-BK01-0053` | `[BK-01 | p.048]` |
| `Vyaya` | `(b * 9) % 10` | `8` | Is happy (contented?) always | `RULE-BK01-0053` | `[BK-01 | p.048]` |
| `Vyaya` | `(b * 9) % 10` | `9` | Has good friends | `RULE-BK01-0053` | `[BK-01 | p.048]` |
| `Rksa` | `(l * 8) % 27` | `odd / even` | Odd auspicious; even inauspicious (see `OQ-018`) | `RULE-BK01-0055` | `[BK-01 | p.049]` |
| `Yoni` (Manasara) | `(b * 3) % 8` | `1` | `Dhwaja` -> East (Auspicious, Best) | `RULE-BK01-0056`, `RULE-BK01-0058` | `[BK-01 | p.050]` |
| `Yoni` (Manasara) | `(b * 3) % 8` | `2` | `Dhuma` -> South-East (Bad) | `RULE-BK01-0056` | `[BK-01 | p.050]` |
| `Yoni` (Manasara) | `(b * 3) % 8` | `3` | `Simha` -> South (Auspicious) | `RULE-BK01-0056` | `[BK-01 | p.050]` |
| `Yoni` (Manasara) | `(b * 3) % 8` | `4` | `Shwana` -> South-West (Bad) | `RULE-BK01-0056` | `[BK-01 | p.050]` |
| `Yoni` (Manasara) | `(b * 3) % 8` | `5` | `Vrishabha` -> West (Auspicious) | `RULE-BK01-0056` | `[BK-01 | p.050]` |
| `Yoni` (Manasara) | `(b * 3) % 8` | `6` | `Khara (Gandharva)` -> North-West (Bad) | `RULE-BK01-0056` | `[BK-01 | p.050]` |
| `Yoni` (Manasara) | `(b * 3) % 8` | `7` | `Gaja` -> North (Auspicious) | `RULE-BK01-0056` | `[BK-01 | p.050]` |
| `Yoni` (Manasara) | `(b * 3) % 8` | `0 (8)` | `Kaaka` -> North-East (Bad; alter breadth) | `RULE-BK01-0056` | `[BK-01 | p.050]` |
| `Yoni` (Brihat Samhita) | `(l * b) % 8` | `0..7` | Alternative Yoni calculation (`OQ-019`) | `RULE-BK01-0057` | `[BK-01 | p.050]` |
| `Vara` | `(c * 9) % 7` | `1` | Sunday — Not Favourable | `RULE-BK01-0059` | `[BK-01 | p.051]` |
| `Vara` | `(c * 9) % 7` | `2` | Monday — Favourable | `RULE-BK01-0059` | `[BK-01 | p.051]` |
| `Vara` | `(c * 9) % 7` | `3` | Tuesday — Not Favourable | `RULE-BK01-0059` | `[BK-01 | p.051]` |
| `Vara` | `(c * 9) % 7` | `4` | Wednesday — Favourable | `RULE-BK01-0059` | `[BK-01 | p.051]` |
| `Vara` | `(c * 9) % 7` | `5` | Thursday — Favourable | `RULE-BK01-0059` | `[BK-01 | p.051]` |
| `Vara` | `(c * 9) % 7` | `6` | Friday — Favourable | `RULE-BK01-0059` | `[BK-01 | p.051]` |
| `Vara` | `(c * 9) % 7` | `0 (7)` | Saturday — Not Favourable | `RULE-BK01-0059` | `[BK-01 | p.051]` |
| `Tithi` | `(c * 9) % 30` | `1` | Prathama — Not favourable | `RULE-BK01-0060` | `[BK-01 | p.052]` |
| `Tithi` | `(c * 9) % 30` | `2` | Dvitiya — Favourable | `RULE-BK01-0060` | `[BK-01 | p.052]` |
| `Tithi` | `(c * 9) % 30` | `3` | Tritiya — Favourable | `RULE-BK01-0060` | `[BK-01 | p.052]` |
| `Tithi` | `(c * 9) % 30` | `4` | Chaturthi — Not favourable | `RULE-BK01-0060` | `[BK-01 | p.052]` |
| `Tithi` | `(c * 9) % 30` | `5` | Panchami — Favourable | `RULE-BK01-0060` | `[BK-01 | p.052]` |
| `Tithi` | `(c * 9) % 30` | `6` | Sashti — Moderate | `RULE-BK01-0060` | `[BK-01 | p.052]` |
| `Tithi` | `(c * 9) % 30` | `7` | Saptami — Favourable | `RULE-BK01-0060` | `[BK-01 | p.052]` |
| `Tithi` | `(c * 9) % 30` | `8` | Ashtami — Not favourable | `RULE-BK01-0060` | `[BK-01 | p.052]` |
| `Tithi` | `(c * 9) % 30` | `9` | Navami — Not favourable | `RULE-BK01-0060` | `[BK-01 | p.052]` |
| `Tithi` | `(c * 9) % 30` | `10` | Dasami — Favourable | `RULE-BK01-0060` | `[BK-01 | p.052]` |
| `Tithi` | `(c * 9) % 30` | `11` | Ekadasi — Not favourable | `RULE-BK01-0060` | `[BK-01 | p.052]` |
| `Tithi` | `(c * 9) % 30` | `12` | Dvadasi — Favourable | `RULE-BK01-0060` | `[BK-01 | p.052]` |
| `Tithi` | `(c * 9) % 30` | `13` | Trayodasi — Favourable | `RULE-BK01-0060` | `[BK-01 | p.052]` |
| `Tithi` | `(c * 9) % 30` | `14` | Chaturdasi — Not favourable | `RULE-BK01-0060` | `[BK-01 | p.052]` |
| `Tithi` | `(c * 9) % 30` | `15` | Amavasya (Pournima exempt) — Not favourable | `RULE-BK01-0060` | `[BK-01 | p.052]` |
| `Vayas` | `((l * b) * 27) % 100` | `0..99` | Age of the building in years (example: `60`) | `RULE-BK01-0062` | `[BK-01 | p.054]` |

---

### 2.6 Sixteen Zones (22.5° Sectors), Elements, Colors & Attributes (BK-02)

| Zone Code | Zone Name | Degree Range | Governing Element | Key Colors / Shapes | Core Attributes | Rule IDs | Citations |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `N` | North | NOT_SPECIFIED_IN_BK02 | `Water` | Use: Emerald Green, Light Blue, Teal; Avoid: Red, Deep Yellow, Maroon | Customers and new opportunities | `RULE-BK02-0004`, `RULE-BK02-0007`, `RULE-BK02-0011` | `[BK-02 | p.004]`, `[BK-02 | p.006]`, `[BK-02 | p.009]` |
| `NNE` | North-North-East | NOT_SPECIFIED_IN_BK02 | `Water` | Use: Off-white, Cream, Light Sky Blue; Avoid: Red, Dark Orange, Charcoal | Immunity and healing | `RULE-BK02-0004`, `RULE-BK02-0007`, `RULE-BK02-0011` | `[BK-02 | p.004]`, `[BK-02 | p.006]`, `[BK-02 | p.009]` |
| `NE` | North-East | NOT_SPECIFIED_IN_BK02 | `Water` | Use: Pure White, Pearl, Pale Gold, Light Yellow; Avoid: Red, Black, Dark Grey, Rust | Motivation, insight and clarity | `RULE-BK02-0004`, `RULE-BK02-0007`, `RULE-BK02-0011` | `[BK-02 | p.004]`, `[BK-02 | p.006]`, `[BK-02 | p.009]` |
| `ENE` | East-North-East | NOT_SPECIFIED_IN_BK02 | `Air` | Use: Spring Green, Light Mint, Soft Blue; Avoid: Red, Charcoal, Dark Brown | Happiness, fun and recreation | `RULE-BK02-0004`, `RULE-BK02-0007`, `RULE-BK02-0011` | `[BK-02 | p.004]`, `[BK-02 | p.006]`, `[BK-02 | p.009]` |
| `E` | East | NOT_SPECIFIED_IN_BK02 | `Air` | NOT_SPECIFIED_IN_BK02 (`OQ-050`) | Networking and social links | `RULE-BK02-0004`, `RULE-BK02-0007` | `[BK-02 | p.004]`, `[BK-02 | p.006]` |
| `ESE` | East-South-East | NOT_SPECIFIED_IN_BK02 | `Air` | Use: Pastel Mint, Beige, Light Grey; Avoid: Dark Red, Bright Orange | Overthinking and churning | `RULE-BK02-0004`, `RULE-BK02-0007`, `RULE-BK02-0011` | `[BK-02 | p.004]`, `[BK-02 | p.006]`, `[BK-02 | p.009]` |
| `SE` | South-East | NOT_SPECIFIED_IN_BK02 | `Fire` | Use: Crimson Red, Coral, Orange, Blush Pink; Avoid: Navy Blue, Black, Dark Green | Money and cash flow | `RULE-BK02-0004`, `RULE-BK02-0007`, `RULE-BK02-0011` | `[BK-02 | p.004]`, `[BK-02 | p.006]`, `[BK-02 | p.009]` |
| `SSE` | South-South-East | NOT_SPECIFIED_IN_BK02 | `Fire` | Use: Terracotta, Warm Ochre, Rust Red; Avoid: Navy Blue, Black | Confidence and power | `RULE-BK02-0004`, `RULE-BK02-0007`, `RULE-BK02-0011` | `[BK-02 | p.004]`, `[BK-02 | p.006]`, `[BK-02 | p.009]` |
| `S` | South | NOT_SPECIFIED_IN_BK02 | `Fire` | Use: Deep Maroon, Brick Red, Warm Gold; Avoid: Water Blue, Black | Fame, relaxation and rest | `RULE-BK02-0004`, `RULE-BK02-0007`, `RULE-BK02-0011` | `[BK-02 | p.004]`, `[BK-02 | p.006]`, `[BK-02 | p.009]` |
| `SSW` | South-South-West | NOT_SPECIFIED_IN_BK02 | `Earth` | Use: Mustard Yellow, Warm Beige, Sand; Avoid: Blue, Green, Red | Disposal and expenses | `RULE-BK02-0004`, `RULE-BK02-0007`, `RULE-BK02-0012` | `[BK-02 | p.004]`, `[BK-02 | p.006]`, `[BK-02 | p.010]` |
| `SW` | South-West | NOT_SPECIFIED_IN_BK02 | `Earth` | Use: Golden Yellow, Earth Brown, Sandstone; Avoid: Sky Blue, Green, Red | Relationships and skills | `RULE-BK02-0004`, `RULE-BK02-0007`, `RULE-BK02-0012` | `[BK-02 | p.004]`, `[BK-02 | p.006]`, `[BK-02 | p.010]` |
| `WSW` | West-South-West | NOT_SPECIFIED_IN_BK02 | `Space` | Use: Silver White, Light Grey, Soft Cream; Avoid: Red, Bright Green | Studies and savings | `RULE-BK02-0004`, `RULE-BK02-0007`, `RULE-BK02-0012` | `[BK-02 | p.004]`, `[BK-02 | p.006]`, `[BK-02 | p.010]` |
| `W` | West | NOT_SPECIFIED_IN_BK02 | `Space` | NOT_SPECIFIED_IN_BK02 (`OQ-050`) | Gains and profits | `RULE-BK02-0004`, `RULE-BK02-0007` | `[BK-02 | p.004]`, `[BK-02 | p.006]` |
| `WNW` | West-North-West | NOT_SPECIFIED_IN_BK02 | `Space` | Use: Pure White, Off-white, Cream; Avoid: Red, Dark Brown | Depression and detox | `RULE-BK02-0004`, `RULE-BK02-0007`, `RULE-BK02-0012` | `[BK-02 | p.004]`, `[BK-02 | p.006]`, `[BK-02 | p.010]` |
| `NW` | North-West | NOT_SPECIFIED_IN_BK02 | `Space` | Use: Pearl White, Silver, Light Metallic; Avoid: Red, Deep Yellow | Support and banking | `RULE-BK02-0004`, `RULE-BK02-0007`, `RULE-BK02-0012` | `[BK-02 | p.004]`, `[BK-02 | p.006]`, `[BK-02 | p.010]` |
| `NNW` | North-North-West | NOT_SPECIFIED_IN_BK02 | `Water` | Use: Sea Blue, Light Indigo, Soft White; Avoid: Fire Red, Dark Yellow | Sexuality and attraction | `RULE-BK02-0004`, `RULE-BK02-0007`, `RULE-BK02-0012` | `[BK-02 | p.004]`, `[BK-02 | p.006]`, `[BK-02 | p.010]` |

### 2.7 Thirty-Two Entrance Padas (11.25° Sectors) & Effects (BK-02)

| Pada Code | Direction Band | Degree Range | Stated Effect | Evaluation | Rule IDs | Citations |
| --- | --- | --- | --- | --- | --- | --- |
| `E6` | `E` (`Aries`) | NOT_SPECIFIED_IN_BK02 | Linked to Aries on Astro-Vastu object sheet (see later pages for entrance verdict) | `CONDITIONAL` | `RULE-BK02-0022` | `[BK-02 | p.065]` |
| `E7` | `SE` (`Pisces`) | NOT_SPECIFIED_IN_BK02 | Linked to Pisces on Astro-Vastu object sheet | `CONDITIONAL` | `RULE-BK02-0022` | `[BK-02 | p.065]` |
| `S2` | `SE` (`Pisces`) | NOT_SPECIFIED_IN_BK02 | Linked to Pisces on Astro-Vastu object sheet | `CONDITIONAL` | `RULE-BK02-0022` | `[BK-02 | p.065]` |
| `S3` | `S` (`Capricorn`) | NOT_SPECIFIED_IN_BK02 | Linked to Capricorn on Astro-Vastu object sheet | `CONDITIONAL` | `RULE-BK02-0022` | `[BK-02 | p.065]` |
| `S6` | `S` (`Capricorn`) | NOT_SPECIFIED_IN_BK02 | Linked to Capricorn on Astro-Vastu object sheet | `CONDITIONAL` | `RULE-BK02-0022` | `[BK-02 | p.065]` |
| `S7` | `SW` (`Scorpio`) | NOT_SPECIFIED_IN_BK02 | Linked to Scorpio on Astro-Vastu object sheet | `CONDITIONAL` | `RULE-BK02-0022` | `[BK-02 | p.065]` |
| `W6` | `W` (`Aquarius`) | NOT_SPECIFIED_IN_BK02 | Linked to Aquarius on Astro-Vastu object sheet | `CONDITIONAL` | `RULE-BK02-0022` | `[BK-02 | p.065]` |
| `W7` | `NW` (`Taurus`) | NOT_SPECIFIED_IN_BK02 | Linked to Taurus on Astro-Vastu object sheet | `CONDITIONAL` | `RULE-BK02-0022` | `[BK-02 | p.065]` |

### 2.8 Forty-Five Devtas Energy Fields (BK-02)

| Devta Name | Ring / Location | Stated Attribute / Effect | Rule IDs | Citations |
| --- | --- | --- | --- | --- |
| `1. Roga` | Outer (`NW`) | Weakener | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `2. Naga` | Outer (`NW, NNW`) | Attacker | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `3. Mukhya` | Outer (`NNW`) | Designer | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `4. Bhallata` | Outer (`NNW, N`) | Merchandiser | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `5. Soma` | Outer (`N`) | Solutions | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `6. Bhujaga` | Outer (`N, NNE`) | Doctor | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `7. Aditi` | Outer (`NNE`) | Caretaker | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `8. Diti` | Outer (`NNE, NE`) | Restrainer | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `9. Shikhi` | Outer (`NE`) | Visionary | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `10. Parjanya` | Outer (`NE, ENE`) | Fertiliser | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `11. Jayanta` | Outer (`ENE`) | Go-getter | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `12. Mahendra` | Outer (`ENE, E`) | Manager | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `13. Surya` | Outer (`E`) | Regulator | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `14. Satya` | Outer (`E, ESE`) | Judge | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `15. Bhrisha` | Outer (`ESE`) | Grinder | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `16. Antariksha` | Outer (`ESE, SE`) | Expander | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `17. Agni` | Outer (`SE`) | Uplifter | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `18. Pusha` | Outer (`SE, SSE`) | Navigator | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `19. Vitatha` | Outer (`SSE`) | Cruncher | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `20. Grihakshata` | Outer (`SSE, S`) | Binder | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `21. Yama` | Outer (`S`) | Disciplinarian | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `22. Gandharva` | Outer (`S, SSW`) | Artist | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `23. Bhringaraja` | Outer (`SSW`) | Cleaner | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `24. Mriga` | Outer (`SSW, SW`) | Hunter | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `25. Pitru` | Outer (`SW`) | Ancestors | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `26. Dauvarika` | Outer (`SW, WSW`) | Guardian | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `27. Sugriva` | Outer (`WSW`) | Grasper | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `28. Pushpadanta` | Outer (`WSW, W`) | Guru | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `29. Varuna` | Outer (`W`) | Chief operator | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `30. Asura` | Outer (`W, WNW`) | Undercover | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `31. Shosha` | Outer (`WNW`) | Drier | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `32. Papayakshma` | Outer (`WNW, NW`) | Addiction | `RULE-BK02-0009` | `[BK-02 | p.007]` |
| `33. Prithvidhara` | Inner (`NNW, N, NNE`) | System architecture | `RULE-BK02-0010` | `[BK-02 | p.008]` |
| `34. Aryama` | Inner (`ENE, E, ESE`) | Liaison | `RULE-BK02-0010` | `[BK-02 | p.008]` |
| `35. Vivasvan` | Inner (`SSE, S, SSW`) | The king | `RULE-BK02-0010` | `[BK-02 | p.008]` |
| `36. Mitra` | Inner (`WSW, W, WNW`) | HR and people | `RULE-BK02-0010` | `[BK-02 | p.008]` |
| `37. Apa` | Inner (`NNE, NE`) | Nutrients | `RULE-BK02-0010` | `[BK-02 | p.008]` |
| `38. Apavatsa` | Inner (`NE, ENE`) | Vitamins | `RULE-BK02-0010` | `[BK-02 | p.008]` |
| `39. Savitra` | Inner (`ESE, SE`) | Distributor | `RULE-BK02-0010` | `[BK-02 | p.008]` |
| `40. Savita` | Inner (`SE, SSE`) | Sponsor | `RULE-BK02-0010` | `[BK-02 | p.008]` |
| `41. Indra` | Inner (`SSW, SW`) | Chief executor | `RULE-BK02-0010` | `[BK-02 | p.008]` |
| `42. Jaya` | Inner (`SW, WSW`) | Strategist | `RULE-BK02-0010` | `[BK-02 | p.008]` |
| `43. Rudra` | Inner (`WNW, NW`) | Controller | `RULE-BK02-0010` | `[BK-02 | p.008]` |
| `44. Rajayakshma` | Inner (`NW, NNW`) | Choker | `RULE-BK02-0010` | `[BK-02 | p.008]` |
| `45. Brahma` | Centre (`Centre`) | The goal | `RULE-BK02-0010` | `[BK-02 | p.008]` |

### 2.9 Pancha Tattva (Five Elements) Creation/Destruction & Color-Metal Cycle (BK-02)

| Element | Colors | Shapes | Metals | Creates / Controls | Destroyed / Controlled By | Rule IDs | Citations |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `Water` (`NNW`, `N`, `NNE`, `NE`) | Per-zone empirical palettes in Table 2.6 (`E`/`W` absent, `OQ-050`) | NOT_SPECIFIED_IN_BK02 | `Stainless Steel / Aluminum` (`N`, `NNE`, `NNW`); `Brass` (`NE` extended) | NOT_SPECIFIED_IN_BK02 (`OQ-056`) | NOT_SPECIFIED_IN_BK02 (`OQ-056`) | `RULE-BK02-0004`, `RULE-BK02-0007`, `RULE-BK02-0011`, `RULE-BK02-0012` | `[BK-02 | p.004]`, `[BK-02 | p.006]`, `[BK-02 | p.009]`, `[BK-02 | p.010]` |
| `Air` (`ENE`, `E`, `ESE`) | Per-zone empirical palettes in Table 2.6 (`E` absent, `OQ-050`) | NOT_SPECIFIED_IN_BK02 | `Stainless Steel / Aluminum` (`ENE`, `ESE` extended) | NOT_SPECIFIED_IN_BK02 (`OQ-056`) | NOT_SPECIFIED_IN_BK02 (`OQ-056`) | `RULE-BK02-0004`, `RULE-BK02-0007`, `RULE-BK02-0011` | `[BK-02 | p.004]`, `[BK-02 | p.006]`, `[BK-02 | p.009]` |
| `Fire` (`SE`, `SSE`, `S`) | Per-zone empirical palettes in Table 2.6 | NOT_SPECIFIED_IN_BK02 | `Copper` (`SE`, `SSE`, `S`) | NOT_SPECIFIED_IN_BK02 (`OQ-056`) | NOT_SPECIFIED_IN_BK02 (`OQ-056`) | `RULE-BK02-0004`, `RULE-BK02-0007`, `RULE-BK02-0011` | `[BK-02 | p.004]`, `[BK-02 | p.006]`, `[BK-02 | p.009]` |
| `Earth` (`SSW`, `SW`) | Per-zone empirical palettes in Table 2.6 | NOT_SPECIFIED_IN_BK02 | `Brass` (`SSW`, `SW`) | NOT_SPECIFIED_IN_BK02 (`OQ-056`) | NOT_SPECIFIED_IN_BK02 (`OQ-056`) | `RULE-BK02-0004`, `RULE-BK02-0007`, `RULE-BK02-0012` | `[BK-02 | p.004]`, `[BK-02 | p.006]`, `[BK-02 | p.010]` |
| `Space` (`WSW`, `W`, `WNW`, `NW`) | Per-zone empirical palettes in Table 2.6 (`W` absent, `OQ-050`) | NOT_SPECIFIED_IN_BK02 | `Iron / Lead` (`WSW` extended); `Stainless Steel / Aluminum` (`WNW`, `NW` extended) | NOT_SPECIFIED_IN_BK02 (`OQ-056`) | NOT_SPECIFIED_IN_BK02 (`OQ-056`) | `RULE-BK02-0004`, `RULE-BK02-0007`, `RULE-BK02-0012` | `[BK-02 | p.004]`, `[BK-02 | p.006]`, `[BK-02 | p.010]` |

### 2.10 Room, Activity & Fixture by 16-Zone Matrix (BK-02)

| Room / Activity / Fixture | Zone (16) | Evaluation | Stated Effect / Remedy | Rule IDs | Citations |
| --- | --- | --- | --- | --- | --- |
| Pooja, Living room, Dining, Study, Home office, Cash safe / locker, Borewell / boring, Mirror, Admin office, Accounts and cash, Security cabin, Vehicle parking, Open yard, CFO and finance head, Boardroom or conference, Reception and visitors, Laboratory or quality control, Cash counter, Display and showroom, Waiting area, Restaurant or dining hall, Pharmacy, Consultation room, Classroom, Library, Playground or open ground | `N` | `IDEAL` | Traditionally supportive (`TRADITION SUITS`) | `RULE-BK02-0005` | `[BK-02 | p.004]` |
| Master bedroom, Bedroom, Kids bedroom, Pooja, Living room, Dining, Study, Home office, Borewell / boring, Mirror | `NNE` | `IDEAL` | Traditionally supportive (`TRADITION SUITS`) | `RULE-BK02-0005` | `[BK-02 | p.004]` |
| Pooja, Living room, Study, Borewell / boring, Mirror, Admin office, Open yard, CTO, R&D and design head, Reception and visitors, Laboratory or quality control, Consultation room, Classroom, Playground or open ground | `NE` | `IDEAL` | Traditionally supportive (`TRADITION SUITS`) | `RULE-BK02-0005` | `[BK-02 | p.004]` |
| Pooja, Living room, Mirror | `ENE` | `IDEAL` | Traditionally supportive (`TRADITION SUITS`) | `RULE-BK02-0005` | `[BK-02 | p.004]` |
| Guest room, Pooja, Living room, Home office, Borewell / boring, Mirror, Admin office, Security cabin, Vehicle parking, Open yard, CMO, marketing and PR, Reception and visitors, Laboratory or quality control, Display and showroom, Waiting area, Restaurant or dining hall, Pharmacy, Consultation room, Classroom, Playground or open ground | `E` | `IDEAL` | Traditionally supportive (`TRADITION SUITS`) | `RULE-BK02-0005` | `[BK-02 | p.004]` |
| None listed | `ESE` | `CONDITIONAL` | No rooms listed under `TRADITION SUITS` | `RULE-BK02-0005` | `[BK-02 | p.004]` |
| Kitchen, Boiler, furnace or kiln, Transformer, generator or panel, Workers' quarters, Canteen, Server or electrical room, Chemical store, Diagnostics and X-ray | `SE` | `IDEAL` | Traditionally supportive (`TRADITION SUITS`) | `RULE-BK02-0005` | `[BK-02 | p.004]` |
| Kitchen, Master bedroom, Bedroom, Kids bedroom, Guest room, Living room, Dining, COO cabin | `SSE` | `IDEAL` | Traditionally supportive (`TRADITION SUITS`) | `RULE-BK02-0005` | `[BK-02 | p.004]` |
| Master bedroom, Bedroom, Kids bedroom, Living room, Dining, Staircase, Heavy machinery, COO cabin, Legal and compliance, Chemical store, Guest rooms, Wards, Auditorium or hall | `S` | `IDEAL` | Traditionally supportive (`TRADITION SUITS`) | `RULE-BK02-0005` | `[BK-02 | p.004]` |
| Toilet, Staircase, Raw material store | `SSW` | `IDEAL` | Traditionally supportive (`TRADITION SUITS`) | `RULE-BK02-0005` | `[BK-02 | p.004]` |
| Master bedroom, Bedroom, Kids bedroom, Guest room, Living room, Dining, Study, Home office, Staircase, Heavy machinery, Raw material store, Owner or MD cabin, CEO cabin, Owner's seat, Wards, Principal's office | `SW` | `IDEAL` | Traditionally supportive (`TRADITION SUITS`) | `RULE-BK02-0005` | `[BK-02 | p.004]` |
| Master bedroom, Bedroom, Kids bedroom, Living room, Study, Staircase, Raw material store, CTO, R&D and design head, Library | `WSW` | `IDEAL` | Traditionally supportive (`TRADITION SUITS`) | `RULE-BK02-0005` | `[BK-02 | p.004]` |
| Master bedroom, Bedroom, Kids bedroom, Living room, Dining, Study, Staircase, Cash safe / locker, Heavy machinery, Effluent and waste, Sales head, Purchase and stores office, Cold storage, Guest rooms, Restaurant or dining hall, Operation theatre, Wards, Library, Auditorium or hall | `W` | `IDEAL` | Traditionally supportive (`TRADITION SUITS`) | `RULE-BK02-0005` | `[BK-02 | p.004]` |
| Toilet, Guest room, Staircase, Finished goods and dispatch, Effluent and waste | `WNW` | `IDEAL` | Traditionally supportive (`TRADITION SUITS`) | `RULE-BK02-0005` | `[BK-02 | p.004]` |
| Living room, Dining, Staircase, Finished goods and dispatch, Security cabin, Workers' quarters, Loading bay or weighbridge, Vehicle parking, HR and people head, Purchase and stores office, Boardroom or conference, Cold storage, Display and showroom, Waiting area, Guest rooms, ICU, Staff room | `NW` | `IDEAL` | Traditionally supportive (`TRADITION SUITS`) | `RULE-BK02-0005` | `[BK-02 | p.004]` |
| Finished goods and dispatch | `NNW` | `IDEAL` | Traditionally supportive (`TRADITION SUITS`) | `RULE-BK02-0005` | `[BK-02 | p.004]` |

### 2.11 Zero-Demolition Remedies (Color Strips, Metals, Symbols & Objects) Table (BK-02)

| Defect / Target | Remedy Category | Exact Specification (Color/Metal/Symbol/Object) | Zone / Pada | Rule IDs | Citations |
| --- | --- | --- | --- | --- | --- |
| Reduced zone | Color/Metal/Object | Metal strip: `Stainless Steel / Aluminum`; Place: `Lord Kuber Idol` (brass/silver-plated, N wall shelf chest height facing S/E), `Green Money Plant` in green/blue glass vase, `Lush Green Forest Landscape Artwork` | `N` | `RULE-BK02-0011` | `[BK-02 | p.009]` |
| Reduced zone | Color/Metal/Object | Metal strip: `Stainless Steel / Aluminum`; Place: `Lord Dhanvantari Idol / Healing Image` (white/cream pedestal eye level), `Medicine Storage Sanctuary` (white/green container) | `NNE` | `RULE-BK02-0011` | `[BK-02 | p.009]` |
| Extended zone | Metal strip | `Brass` | `NE` | `RULE-BK02-0011` | `[BK-02 | p.009]` |
| Extended zone | Metal strip | `Stainless Steel / Aluminum` | `ENE` | `RULE-BK02-0011` | `[BK-02 | p.009]` |
| Extended zone | Metal strip | `Stainless Steel / Aluminum` | `ESE` | `RULE-BK02-0011` | `[BK-02 | p.009]` |
| Extended zone | Metal strip | `Copper` | `SE` | `RULE-BK02-0011` | `[BK-02 | p.009]` |
| Reduced zone | Metal/Object | Metal strip: `Copper`; Place: `Brass Sword (Talwar) / Shield` (horizontal shoulder height on SSE wall), `Charging Bull` (solid bronze/cast brass facing into room) | `SSE` | `RULE-BK02-0011` | `[BK-02 | p.009]` |
| Reduced zone | Metal/Object | Metal strip: `Copper`; Place: `Award Trophies & Brand Accreditations` (illuminated wall shelves), `Red Elephant` (painted brass/teak/red composite facing into room) | `S` | `RULE-BK02-0011` | `[BK-02 | p.009]` |
| Reduced / improper placement / entry door | Tape/Metal/Object | `3-inch Yellow Tape` or embedded `Brass` strip; Place: enclosed yellow/grey `Dustbin & Discarded Elimination` on floor | `SSW` | `RULE-BK02-0012` | `[BK-02 | p.010]` |
| Running dasha period (optional) | Symbol/Object | `Venus`→`SE` (Kamdhenu cow w/ calf, love birds); `Saturn`→`W` (Nandi bull, brass owl, weighing scale); `Mercury`→`N` (Kuber idol, green forest, dancing dolphins); `Jupiter`→`NE` (brass lion, wisdom books) | `SE`, `W`, `N`, `NE` | `RULE-BK02-0026` | `[BK-02 | p.076]`, `[BK-02 | p.078]`, `[BK-02 | p.080]` |
| Hit or Marma zone Devta marker | Wall marker (reversible) | Mount at `1.4 m to 1.6 m` (`4.5 ft to 5.5 ft`) above finished floor with removable picture-hanging strips, museum putty, or small shelf (no nails/screws) | Marked Devta pada | `RULE-BK02-0027` | `[BK-02 | p.082]`, `[BK-02 | p.083]` |
| Extended zone | Metal strip | `Brass` | `SW` | `RULE-BK02-0012` | `[BK-02 | p.010]` |
| Extended zone | Metal strip | `Iron / Lead` | `WSW` | `RULE-BK02-0012` | `[BK-02 | p.010]` |
| Extended zone | Metal strip | `Stainless Steel / Aluminum` | `WNW` | `RULE-BK02-0012` | `[BK-02 | p.010]` |
| Extended zone | Metal strip | `Stainless Steel / Aluminum` | `NW` | `RULE-BK02-0012` | `[BK-02 | p.010]` |
| Reduced zone | Metal/Object | Metal strip: `Stainless Steel / Aluminum`; Place: `Pair of Love Birds / Mandarin Ducks` (ceramic or cast white stone at eye level) | `NNW` | `RULE-BK02-0012` | `[BK-02 | p.010]` |

### 2.12 Pancha Tattva (Five Elements) Creation, Control & Anti-Element Matrix (BK-03)

| Element | Associated Colors | Shapes | Metals | Parent (Creates This) | Child (Created By This) | Enemy / Anti-Element (Destroys/Controls This) | Controls / Destroys | Rule IDs | Citations |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `Fire` | `RED` | `TRIANGLE` | NOT_SPECIFIED_IN_BK03 | `AIR` | `EARTH` | `WATER` | `SPACE` | `RULE-BK03-0002`, `RULE-BK03-0006`, `RULE-BK03-0007` | `[BK-03 | p.002]`, `[BK-03 | p.003]` |
| `Earth` | `YELLOW` (and hues) | `SQUARE` | NOT_SPECIFIED_IN_BK03 | `FIRE` | `SPACE` | `WATER` (`AIR` ambiguous, `OQ-057`) | `WATER` | `RULE-BK03-0003`, `RULE-BK03-0006`, `RULE-BK03-0007` | `[BK-03 | p.002]`, `[BK-03 | p.003]` |
| `Water` | `BLUE` | `WAVES` | NOT_SPECIFIED_IN_BK03 | `SPACE` | `AIR` | `EARTH`, `FIRE` (anti-pair) | `FIRE` | `RULE-BK03-0004`, `RULE-BK03-0006`, `RULE-BK03-0007` | `[BK-03 | p.002]`, `[BK-03 | p.003]` |
| `Space` | `WHITE` | `CIRCULAR` | NOT_SPECIFIED_IN_BK03 | `EARTH` | `WATER` | `FIRE`, `AIR` (anti-pair) | NOT_SPECIFIED_IN_BK03 | `RULE-BK03-0005`, `RULE-BK03-0006`, `RULE-BK03-0007` | `[BK-03 | p.003]` |
| `Air` | `GREEN` | `RECTANGULAR` | NOT_SPECIFIED_IN_BK03 | `WATER` | `FIRE` | `SPACE` (`EARTH` ambiguous, `OQ-057`) | NOT_SPECIFIED_IN_BK03 | `RULE-BK03-0005`, `RULE-BK03-0006`, `RULE-BK03-0007` | `[BK-03 | p.003]` |

### 2.13 Sixteen-Zone Element, Allowed Colors, Anti-Colors & Attributes Table (BK-03)

| Zone Code | Degree Range | Governing Element | Allowed / Supportive Colors | Anti-Colors (Avoid) | Core Attributes | Rule IDs | Citations |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `N` | NOT_SPECIFIED_IN_BK03 (`2×11.25°` derived, `OQ-054`) | `Water` | `BLUE`, `GREEN`, `WHITE`, `CREAM` | `RED`, `YELLOW` | Opportunity; fountain/aquarium/speculative corner | `RULE-BK03-0004`, `RULE-BK03-0007`, `RULE-BK03-0008`, `RULE-BK03-0016`–`RULE-BK03-0021` | `[BK-03 | p.002]`, `[BK-03 | p.003]`, `[BK-03 | p.007]`, `[BK-03 | p.008]` |
| `NNE` | NOT_SPECIFIED_IN_BK03 (`2×11.25°` derived, `OQ-054`) | `Water` | `BLUE`, `GREEN`, `WHITE`, `CREAM` | `RED`, `YELLOW` | Health, immunity, clarity (clean for chronic patients) | `RULE-BK03-0004`, `RULE-BK03-0007`, `RULE-BK03-0008`, `RULE-BK03-0016`–`RULE-BK03-0021` | `[BK-03 | p.002]`, `[BK-03 | p.003]`, `[BK-03 | p.007]`, `[BK-03 | p.008]` |
| `NE` | NOT_SPECIFIED_IN_BK03 (`2×11.25°` derived, `OQ-054`) | `Water` | `BLUE`, `GREEN`, `WHITE`, `CREAM` | `RED`, `YELLOW` | Clarity, wisdom, meditation, inspiration | `RULE-BK03-0004`, `RULE-BK03-0007`, `RULE-BK03-0008`, `RULE-BK03-0016`–`RULE-BK03-0021` | `[BK-03 | p.002]`, `[BK-03 | p.003]`, `[BK-03 | p.007]`, `[BK-03 | p.008]` |
| `ENE` | NOT_SPECIFIED_IN_BK03 (`2×11.25°` derived, `OQ-054`) | `Air` | `BLUE`, `GREEN`, `RED`, `CREAM` | `YELLOW`, `WHITE` | Fun and recreation; family lounge/play area | `RULE-BK03-0005`, `RULE-BK03-0007`, `RULE-BK03-0008`, `RULE-BK03-0016`–`RULE-BK03-0021` | `[BK-03 | p.003]`, `[BK-03 | p.007]`, `[BK-03 | p.008]` |
| `E` | NOT_SPECIFIED_IN_BK03 (`2×11.25°` derived, `OQ-054`) | `Air` | `BLUE`, `GREEN`, `RED`, `CREAM` (`OQ-050` answered for colors) | `YELLOW`, `WHITE` | Social connections; drawing room/plants | `RULE-BK03-0005`, `RULE-BK03-0007`, `RULE-BK03-0008`, `RULE-BK03-0016`–`RULE-BK03-0021` | `[BK-03 | p.003]`, `[BK-03 | p.007]`, `[BK-03 | p.008]` |
| `ESE` | NOT_SPECIFIED_IN_BK03 (`2×11.25°` derived, `OQ-054`) | `Air` | `BLUE`, `GREEN`, `RED`, `CREAM` | `YELLOW`, `WHITE` | Churning/over-analysing; washer/dishwasher/grinder | `RULE-BK03-0005`, `RULE-BK03-0007`, `RULE-BK03-0008`, `RULE-BK03-0016`–`RULE-BK03-0021` | `[BK-03 | p.003]`, `[BK-03 | p.007]`, `[BK-03 | p.008]` |
| `SE` | NOT_SPECIFIED_IN_BK03 (`2×11.25°` derived, `OQ-054`) | `Fire` | `GREEN`, `RED`, `YELLOW`, `CREAM` | `BLUE`, `WHITE`, `BLACK` (`WATER`) | Cash flow, wealth, prosperity | `RULE-BK03-0002`, `RULE-BK03-0007`, `RULE-BK03-0008`, `RULE-BK03-0016`–`RULE-BK03-0022` | `[BK-03 | p.002]`, `[BK-03 | p.003]`, `[BK-03 | p.007]`–`[BK-03 | p.009]` |
| `SSE` | NOT_SPECIFIED_IN_BK03 (`2×11.25°` derived, `OQ-054`) | `Fire` | `GREEN`, `RED`, `YELLOW`, `CREAM` | `BLUE`, `WHITE`, `BLACK` (`WATER`) | Confidence, physical and mental strength; candles/flowers | `RULE-BK03-0002`, `RULE-BK03-0007`, `RULE-BK03-0008`, `RULE-BK03-0016`–`RULE-BK03-0022` | `[BK-03 | p.002]`, `[BK-03 | p.003]`, `[BK-03 | p.007]`–`[BK-03 | p.009]` |
| `S` | NOT_SPECIFIED_IN_BK03 (`2×11.25°` derived, `OQ-054`) | `Fire` | `GREEN`, `RED`, `YELLOW`, `CREAM` | `BLUE`, `WHITE`, `BLACK` (`WATER`) | Fame, peace; sleep/meditation | `RULE-BK03-0002`, `RULE-BK03-0007`, `RULE-BK03-0009`, `RULE-BK03-0016`–`RULE-BK03-0022` | `[BK-03 | p.002]`, `[BK-03 | p.004]`, `[BK-03 | p.007]`–`[BK-03 | p.009]` |
| `SSW` (printed `SSE`, `OQ-058`) | NOT_SPECIFIED_IN_BK03 (`2×11.25°` derived, `OQ-054`) | `Earth` | `RED`, `YELLOW`, `CREAM` | `BLUE`, `GREEN`, `WHITE` | Expenditure, disposal; toilet/storage | `RULE-BK03-0003`, `RULE-BK03-0007`, `RULE-BK03-0009`, `RULE-BK03-0016`–`RULE-BK03-0021` | `[BK-03 | p.002]`, `[BK-03 | p.004]`, `[BK-03 | p.007]`, `[BK-03 | p.008]` |
| `SW` | NOT_SPECIFIED_IN_BK03 (`2×11.25°` derived, `OQ-054`) | `Earth` | `RED`, `WHITE`, `CREAM` (`YELLOW` omitted in list, `OQ-060`) | `BLUE`, `GREEN` | Relationships, skills, Pitra worship; bedroom/living (no disposal) | `RULE-BK03-0003`, `RULE-BK03-0007`, `RULE-BK03-0009`, `RULE-BK03-0016`–`RULE-BK03-0021` | `[BK-03 | p.002]`, `[BK-03 | p.004]`, `[BK-03 | p.007]`, `[BK-03 | p.008]` |
| `WSW` | NOT_SPECIFIED_IN_BK03 (`2×11.25°` derived, `OQ-054`) | `Space` | `BLUE`, `YELLOW`, `WHITE`, `CREAM` | `GREEN`, `RED` | Education, knowledge; books/journals/spiritual objects | `RULE-BK03-0005`, `RULE-BK03-0007`, `RULE-BK03-0009`, `RULE-BK03-0016`–`RULE-BK03-0021` | `[BK-03 | p.003]`, `[BK-03 | p.004]`, `[BK-03 | p.007]`, `[BK-03 | p.008]` |
| `W` | NOT_SPECIFIED_IN_BK03 (`2×11.25°` derived, `OQ-054`) | `Space` | `BLUE`, `YELLOW`, `WHITE`, `CREAM` (`OQ-050` answered for colors) | `GREEN`, `RED` | Gains and achievements (business, housework, education) | `RULE-BK03-0005`, `RULE-BK03-0007`, `RULE-BK03-0009`, `RULE-BK03-0016`–`RULE-BK03-0021` | `[BK-03 | p.003]`, `[BK-03 | p.004]`, `[BK-03 | p.007]`, `[BK-03 | p.008]` |
| `WNW` | NOT_SPECIFIED_IN_BK03 (`2×11.25°` derived, `OQ-054`) | `Space` | `BLUE`, `YELLOW`, `WHITE`, `CREAM` | `GREEN`, `RED` | Depression/crying; lightweight & aromatic plants | `RULE-BK03-0005`, `RULE-BK03-0007`, `RULE-BK03-0009`, `RULE-BK03-0016`–`RULE-BK03-0021` | `[BK-03 | p.003]`, `[BK-03 | p.004]`, `[BK-03 | p.007]`, `[BK-03 | p.008]` |
| `NW` | NOT_SPECIFIED_IN_BK03 (`2×11.25°` derived, `OQ-054`) | `Space` | `BLUE`, `YELLOW`, `WHITE`, `CREAM` | `GREEN`, `RED` | Financial, moral, emotional support; smiley faces/paintings | `RULE-BK03-0005`, `RULE-BK03-0007`, `RULE-BK03-0009`, `RULE-BK03-0016`–`RULE-BK03-0021` | `[BK-03 | p.003]`, `[BK-03 | p.004]`, `[BK-03 | p.007]`, `[BK-03 | p.008]` |
| `NNW` | NOT_SPECIFIED_IN_BK03 (`2×11.25°` derived, `OQ-054`) | `Water` | `BLUE`, `GREEN`, `WHITE`, `CREAM` | `RED`, `YELLOW` | Attraction; newlywed zone, certificates/awards | `RULE-BK03-0004`, `RULE-BK03-0007`, `RULE-BK03-0009`, `RULE-BK03-0016`–`RULE-BK03-0021` | `[BK-03 | p.002]`, `[BK-03 | p.004]`, `[BK-03 | p.007]`, `[BK-03 | p.008]` |

### 2.14 Room, Activity & Fixture Elemental Color Balancing Rules Table (BK-03)

| Room / Activity / Fixture | Zone / Element | Allowed / Remedy Colors | Forbidden / Anti-Colors | Evaluation | Rule IDs | Citations |
| --- | --- | --- | --- | --- | --- | --- |
| Any room wall (precedence rule) | Any of 16 zones (element governs) | Zone-element-compatible colors or `CREAM` | Room-function aesthetic color violating zone element (e.g., blood red bedroom outside Fire/allowed zones) | `DEFECT` (`HIGH`) | `RULE-BK03-0015` | `[BK-03 | p.007]` |
| Any room / wall (universal neutral) | All 16 zones | `CREAM` | `NONE` | `IDEAL` (`INFO`) | `RULE-BK03-0021` | `[BK-03 | p.008]` |
| White shade family (`[IMAGE_OCR #3]`) | White-compatible zones (`N`–`NE`, `SW`–`NNW`) | `white`, `pearl`, `alabaster`, `snow`, `ivory`, `cream`, `egg shell`, `cotton`, `chiffon`, `salt`, `lace`, `coconut`, `linen`, `bone`, `daisy`, `powder`, `frost`, `porcelain`, `parchment`, `rice` (RGB/hex `NOT_SPECIFIED_IN_BK03`, `OQ-052`) | `WHITE` in `ENE`, `E`, `ESE`, `SE`, `SSE`, `S`, `SSW` | `CONDITIONAL` (`HIGH`) | `RULE-BK03-0020` | `[BK-03 | p.008]` |
| Black window pane / black surface | `FIRE` zones (`SE`, `SSE`, `S`) | `NONE` (replace/cover) | `BLACK` (acts as `WATER` element) | `DEFECT` (`HIGH`) | `RULE-BK03-0022` | `[BK-03 | p.009]` |
| Washing machine, dishwasher, grinder | `ESE` (`AIR`, churning) | Zone-compatible (`BLUE`, `GREEN`, `RED`, `CREAM`) | `YELLOW`, `WHITE` | `IDEAL` (`CONFLICT-008`) | `RULE-BK03-0008` | `[BK-03 | p.003]` |
| Toilet / storage | `SSW` (`EARTH`, disposal) | Zone-compatible (`RED`, `YELLOW`, `CREAM`) | `BLUE`, `GREEN`, `WHITE` | `IDEAL` (`CONFLICT-001`) | `RULE-BK03-0009` | `[BK-03 | p.004]` |
| Certificates / awards | `NNW` (`WATER`, attraction) | Zone-compatible (`BLUE`, `GREEN`, `WHITE`, `CREAM`) | `RED`, `YELLOW` | `IDEAL` (`CONFLICT-009`) | `RULE-BK03-0009` | `[BK-03 | p.004]` |

### 2.15 Thirty-Two Entrance Pada Verdicts (BK-03, 11.25° Each)

| Pada | Side | Verdict | Book-Stated Effect Summary | Rule ID | Citation |
| --- | --- | --- | --- | --- | --- |
| `E1` | East | `DEFECT` | Fire, unexpected losses, and accidents | `RULE-BK03-0011` | `[BK-03 | p.005]` |
| `E2` | East | `CONDITIONAL` | Wasteful expenditure; higher probability of baby girls | `RULE-BK03-0011` | `[BK-03 | p.005]` |
| `E3` | East | `IDEAL` | Money, profits, cash flow, and work/life success | `RULE-BK03-0011` | `[BK-03 | p.005]` |
| `E4` | East | `IDEAL` | Support of government, officials, and authoritative figures | `RULE-BK03-0011` | `[BK-03 | p.005]` |
| `E5` | East | `DEFECT` | Mental strain, short-temper, and hot-headed behaviour | `RULE-BK03-0011` | `[BK-03 | p.005]` |
| `E6` | East | `DEFECT` | Unreliability; occupants fail to keep their word | `RULE-BK03-0011` | `[BK-03 | p.005]` |
| `E7` | East | `DEFECT` | Insensitivity towards others and creating nuisance | `RULE-BK03-0011` | `[BK-03 | p.005]` |
| `E8` | East | `DEFECT` | Financial losses, burglary, and finance problems | `RULE-BK03-0011` | `[BK-03 | p.005]` |
| `S1` | South | `DEFECT` | Boys/children prone to family discord and parent problems | `RULE-BK03-0012` | `[BK-03 | p.006]` |
| `S2` | South | `IDEAL` | Momentum and success; benefits public relations (PR) work | `RULE-BK03-0012` | `[BK-03 | p.006]` |
| `S3` | South | `IDEAL` | Prosperity, sharpness, and getting work done easily | `RULE-BK03-0012` | `[BK-03 | p.006]` |
| `S4` | South | `IDEAL` | Industrial work; families seeking more sons | `RULE-BK03-0012` | `[BK-03 | p.006]` |
| `S5` | South | `DEFECT` | Zero results from talks; loan tension, seldom debt-free | `RULE-BK03-0012` | `[BK-03 | p.006]` |
| `S6` | South | `DEFECT` | Absolute poverty | `RULE-BK03-0012` | `[BK-03 | p.006]` |
| `S7` | South | `DEFECT` | Disheartened attitude, wastage of resources, despair | `RULE-BK03-0012` | `[BK-03 | p.006]` |
| `S8` | South | `DEFECT` | Loss of emotional health and profitable relationships; isolation | `RULE-BK03-0012` | `[BK-03 | p.006]` |
| `W1` | West | `DEFECT` | Declining life span, finances, and cash flow | `RULE-BK03-0012` | `[BK-03 | p.006]` |
| `W2` | West | `DEFECT` | Emotional/mental/physical instability, paranoia, hypochondria | `RULE-BK03-0012` | `[BK-03 | p.006]` |
| `W3` | West | `IDEAL` | Growth, prosperity, and love | `RULE-BK03-0012` | `[BK-03 | p.006]` |
| `W4` | West | `ACCEPTABLE` | Neutral zone (neither prosperity nor losses) | `RULE-BK03-0012` | `[BK-03 | p.006]` |
| `W5` | West | `DEFECT` | Perfectionism leading to delusional/unrealistic gains | `RULE-BK03-0012` | `[BK-03 | p.006]` |
| `W6` | West | `DEFECT` | Depression, anxiety, and mental disorders | `RULE-BK03-0012` | `[BK-03 | p.006]` |
| `W7` | West | `DEFECT` | Addiction to harmful things and loss of happiness | `RULE-BK03-0012` | `[BK-03 | p.006]` |
| `W8` | West | `DEFECT` | Unfair means and illegal matters | `RULE-BK03-0012` | `[BK-03 | p.006]` |
| `N1` | North | `DEFECT` | Paranoia and apprehension toward everyone | `RULE-BK03-0013` | `[BK-03 | p.006]` |
| `N2` | North | `DEFECT` | Insecurity, fear of enemies, feeling of jealousy | `RULE-BK03-0013` | `[BK-03 | p.006]` |
| `N3` | North | `IDEAL` | Birth of boys and abundant money | `RULE-BK03-0013` | `[BK-03 | p.006]` |
| `N4` | North | `IDEAL` | Abundant money (earned, won, or inherited) | `RULE-BK03-0013` | `[BK-03 | p.006]` |
| `N5` | North | `IDEAL` | Religiousness with non-harming attitude | `RULE-BK03-0013` | `[BK-03 | p.006]` |
| `N6` | North | `DEFECT` | Poor social connection; obstinate and rude nature | `RULE-BK03-0013` | `[BK-03 | p.006]` |
| `N7` | North | `DEFECT` | Challenges for girls, unlawful/unfair means, dishonour | `RULE-BK03-0014` | `[BK-03 | p.007]` |
| `N8` | North | `IDEAL` | Higher bank balance | `RULE-BK03-0014` | `[BK-03 | p.007]` |

### 2.16 Gridding Methodology Comparison & Boundary Formulas Table (BK-04)

| Method Name | Geometry Type | Square (`1:1`) Behavior | Rectangular (`L != W`) Behavior | Centroid / Origin Definition | Entrance / Zone Assignment | Rule IDs | Citations |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `EQUAL_ANGLE_SHAKTI_CHAKRA` (critiqued in `BK-04`) | Polar equal-angle radial (`360/16 = 22.5°`, `360/32 = 11.25°`) | `BK-04` reports bar-chart distortion (`147` vs `207` on `0°` N square) | Unequal edge lengths; NOT_SPECIFIED_IN_BK04 beyond critique | Plot center; Fig 4 shows `N5` on `[0°, 11.25°]` (vs `BK-02` `N4`/`N5` edge at `0°`) | `16` equal `22.5°` zones, `32` equal `11.25°` padas (`CONFLICT-014`, `CONFLICT-015`) | `RULE-BK04-0001`, `RULE-BK04-0002`, `RULE-BK04-0003` | `[BK-04 | p.001]`, `[BK-04 | p.002]` |
| `UNEQUAL_81_PADVINYAAS` (`BK-04` recommended) | `9 × 9` (`81`-cell) grid with unequal radial spans (`24.8° / 22.7° / 23.1° / 19.4°` per quadrant) | `12` non-corner zones equal; `4` corner zones higher (2 energy fields each, `OQ-064`); balanced within `[Min.FlowLine, HighflowLine]` (`OQ-063`) | Step 1: centered square `MIN(L, W)`; Step 2: extend rays to plot corners (`OQ-061`) | Plot center; `0°` True North bisects `N5` (`Soma`) in half | `32` outer entrances; `16` unequal zones summing to `360.0°` (`CONFLICT-016`) | `RULE-BK04-0001`, `RULE-BK04-0003`–`RULE-BK04-0007` | `[BK-04 | p.001]`–`[BK-04 | p.004]` |

### 2.17 Apartment & Flat Placement, Balcony, Lift & Remedy Matrix (BK-05)

| Feature / Element | Allowed Zones / Condition | Forbidden Zones / Condition | Evaluation / Remedies | Rule IDs | Citations |
| --- | --- | --- | --- | --- | --- |
| Flat main entrance (`32-division`) | NOT_SPECIFIED_IN_BK05 (only sample hits printed) | `W6` (`Shosha`), `W7` (`Papyashma`) | `DEFECT` (`HIGH`, aligns with `RULE-BK03-0012`) | `RULE-BK05-0001` | `[BK-05 | p.007]` |
| Flat balcony (`17-zone`) | `E`, `N`, `NNE` | `ESE`, `SE`, `S` | Aligns with `RULE-BK01-0156` | `RULE-BK05-0003` | `[BK-05 | p.011]` |
| Flat rooms / `Centre` (`17-zone`) | `Centre` open area; `SW` master bedroom; `NE` worship (`ENE` okay); `WSW` study; `SSW` toilet; `NW` kitchen; `NNW` living; `S` bedroom; `E` bath-only; `N`/`NNE` dining | Toilet in `ENE/SE/SSE/SW/WSW/NW`; Bedroom in `SSE/SSW/NE`; Kitchen in `NNW`; Living in `WNW` | `CONFLICT-001`, `CONFLICT-018` | `RULE-BK05-0004` | `[BK-05 | p.011]` |
| 45 Devtas index | `1=Surya` .. `32=Indra` .. `36=Indra` .. `45=Brahma` | Duplicate `Indra` (`OQ-065`) | `CONFLICT-017` vs `BK-02` | `RULE-BK05-0002` | `[BK-05 | p.010]` |
| Zonal strength unit | `LowerUnit <= strength <= UpperUnit` (`BalanceUnit=1.00`) | `< LowerUnit` / `> UpperUnit` | Formula omitted (`OQ-066`) | `RULE-BK05-0005` | `[BK-05 | p.012]` |
| Neutral fallback wall color | `LIGHT_WHITE`, `OFF_WHITE` (unspecified zones) | NOT_SPECIFIED_IN_BK05 | `CONFLICT-019` vs `BK-03` `CREAM`-only; `OQ-052` | `RULE-BK05-0006` | `[BK-05 | p.013]` |
| Auspicious indoor plants | `Peace Lily`, `Money Plant`, `Lucky Bamboo`, `Jasmine`, `Neem` | NOT_SPECIFIED_IN_BK05 | Zone coordinates visual-only (`OQ-067`) | `RULE-BK05-0007` | `[BK-05 | p.019]` |

### 2.18 Vishwakarma Prakash Land, Soil, Slope & Surroundings Matrix (BK-06)

| Category / Test | Ideal / Auspicious | Defect / Avoid | Rule IDs | Citations |
| --- | --- | --- | --- | --- |
| Soil Genus (`Color/Smell/Taste`) | White/Pleasant/Sweet (all); matching Varna | Mismatched Varna profile | `RULE-BK06-0002` | `[BK-06 | p.118]` |
| Plot Shape | `SQUARE`, `RECTANGLE` (Elephant), `CIRCLE`, `BHADRA_PEETH`, `LION`, `BULL`, `FLAG`, `POT` | `TRIANGLE`, `CART`, `FAN`, `MURAJ`, `SNAKE`, `FROG`, `SUPADA`, `BOW`, `AXE` (also doors/frames) | `RULE-BK06-0003`, `RULE-BK06-0004` | `[BK-06 | p.119]`, `[BK-06 | p.121]` |
| 1-Arm Pit Refill & 100-Step Moisture | Earth overflows / water retained | Insufficient earth / rapid drain | `RULE-BK06-0007`, `RULE-BK06-0008` | `[BK-06 | p.145]`, `[BK-06 | p.146]` |
| 7-Seed Germination (`Jivantta`) | `<= 3` nights (5 mediocre) | `>= 7` nights / no sprouting | `RULE-BK06-0010` | `[BK-06 | p.149]` |
| 8-Dir Plot Slope | `E`, `N`, `NE` | `SE`, `S`, `SW`, `W`, `NW` (`death`), `UNEVEN`, `DIGMUD` (`CONFLICT-022`) | `RULE-BK06-0013` | `[BK-06 | p.236]` |
| Elevation & Buffer Distance | `SW` high, `NE` low; buffers `N>30`, `W>40`, `S>50` dand (`100` S / `25` other) | `UCHAVEDH`, `SANGHAT_VEDH`, shared common wall (`CONFLICT-031`) | `RULE-BK06-0020`, `RULE-BK06-0021`, `RULE-BK06-0024` | `[BK-06 | p.1267]`, `[BK-06 | p.1274]`, `[BK-06 | p.1280]` |

### 2.19 Vishwakarma Prakash Entrance, Door & Room Placement Matrix (BK-06)

| Feature / Room / Door | Ideal / Auspicious | Defect / Avoid | Rule IDs | Citations |
| --- | --- | --- | --- | --- |
| Plot-to-House Entry Alignment | `Utsang` (same side), `Purnabaahu` (clockwise right) | `Heenbaahu` (left), `Pratyakshaay` (opposite) | `RULE-BK06-0032` | `[BK-06 | p.870]` |
| 32-Pada North Indian Doors | `E2` Parjanya, `E3` Mahendra, `S4` Grihakshat, `W5` Pushpdant, `N3` Mukhya, `N4` Bhallat, `N5` Soma | Remaining `25` padas (incl. `N7` Aditi, `E4` Surya; `CONFLICT-026`) | `RULE-BK06-0033` | `[BK-06 | p.943]` |
| Centerline & Ratios | Left of center (inside-out); `H = 2W` (Ch.7) or `3W` (Ch.2); `H = 2/3` house height; odd `shakha` (`3,5,7,9`) | Centered residential door; `TRIANGLE`/`ROUND`/`BOW` door | `RULE-BK06-0034`, `0036`–`0039` | `[BK-06 | p.955]`, `p.958`–`965` |
| `Grihavinyas` Rooms | Pooja `NE`, Bath `E`, Kitchen `SE`, Milk `ESE`, Store `N`, Toilet `SSW`, Grief `WNW`, Ratighar `NNW`, Medicine `NNE`, Delivery `SW` | Toilet outside `SSW` (`CONFLICT-023`), Store conflict (`CONFLICT-024`) | `RULE-BK06-0041` | `[BK-06 | p.344]` |
| `Ekshaal` / `Chaarshaal` | `Dhruv`, `Dhanya`, `Jay`, `Kaant`, `Manoram`, `Dhanad`, `Vipul`, `Vijay`; `Sarvatobhadra` (no verandah, `CONFLICT-025`) | `Nand`, `Khar`, `Durmukh`, `Krur`, `Ripud`, `Kshay`, `Aakrand`, `Chulli`, `Pakshghan` | `RULE-BK06-0042`–`0044` | `[BK-06 | p.350]`, `p.432`, `p.435` |
| Sleeping Head & Bed Size | Head `E` (knowledge) / `S` (wealth); `81"` / `90"` bed (`W=L/2`, `H=L/4` or `L/3`, `ADR-011`) | Head `N` (death) or `W` at home (`CONFLICT-030`); bed `CONFLICT-029` | `RULE-BK06-0031`, `RULE-BK06-0053` | `[BK-06 | p.514]`, `[BK-06 | p.1093]` |

### 2.20 Vishwakarma Prakash Water, Trees, Defects & Classical Remedies Table (BK-06)

| Feature / Vedha Defect | Condition / Direction | Stated Effect / Remedy | Rule IDs | Citations |
| --- | --- | --- | --- | --- |
| Water Body Shapes | `TRIANGLE`, `SQUARE`, `CIRCLE` (supreme); `BOW`, `VASE`, `PITCHER` (medium) | `SNAKE`, `SERPENT`, `FLAG` poor (reshape) | `RULE-BK06-0046` | `[BK-06 | p.984]` |
| Water Body Direction | `N`, `NE` (both); `E`, `W` (`p.996` only vs `p.998` `CONFLICT-028`) | `CENTER`, `SE`, `S`, `SW`, `NW` forbidden | `RULE-BK06-0047` | `[BK-06 | p.998]` |
| Timber Species & Fall | `1` species ideal (`<=3`); fall `E`/`N`/`NE`; no reused old wood | Ban thorny/milky/fruit/graveyard/lightning wood | `RULE-BK06-0015`, `0016`, `0024` | `[BK-06 | p.1020]`, `p.1041`, `p.1274` |
| `Vriksha Vedh` & `Shubha Vriksha` | Auspicious: `Vat` `E`, `Gular` `S`, `Peepal` `W`, `Pilkhan` `N`; `Coconut`/`Bel`/`Pomegranate`/`Saffron` | Ban reversed figs, milky `NE`/`S`, thorny `SW`, fruit `E`/`NW` (`10` dand buffer) | `RULE-BK06-0022`, `RULE-BK06-0023` | `[BK-06 | p.1305]`, `[BK-06 | p.1315]` |
| `Dvar Vedh` & Natural Barriers | Clearance `> 2 * house_height` cancels front defect | Wall, wide road, river, lake, mountain, forest neutralize external Vedh | `RULE-BK06-0035`, `RULE-BK06-0055` | `[BK-06 | p.961]`, `[BK-06 | p.1311]` |
| `Shailya` Subterranean Clearing | Buried bones, coal, ash, hair, iron, wood | Excavate `>= 7 ft` (Agni Purana) or perform `Shailyodwar` | `RULE-BK06-0054` | `[BK-06 | p.1209]` |
| Directional Flag Colors | `E`: Yellow; `SE`/`N`/`ENE`: White; `S`: Black; `SW`: Bluish-black; `W`: Cream; `NW`: Green; `WSW`: Red | Traditional plot/ceremony banners (`ADR-007` enum) | `RULE-BK06-0048` | `[BK-06 | p.1317]` |

---

## 3. Atomic Deterministic Rules Catalog (BK-01)

### 3.1 Plot Selection, Shape, Soil & Surroundings

```yaml
- rule_id: "RULE-BK01-0009"
  title: "Square or rectangular plot shape preference (Brihat Samhita)"
  domain: "PLOT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.shape"
  condition_expression: "IF plot.shape IN ['SQUARE', 'RECTANGLE'] THEN IDEAL ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Plots shaped as square or rectangle preserve all limbs of Vastu Nara and confer happiness, wealth, and honour."
  recommendations:
    allowed_values: ["SQUARE", "RECTANGLE"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 23
  citation: "[BK-01 | p.023]"
  verbatim_quote: "Brihat Samhita clearly recommends a square or rectangle site with the following sloka."
  book_rationale: "BK-01 cites Brihat Samhita recommending square or rectangular sites so all limbs of Vastu Nara remain complete."

- rule_id: "RULE-BK01-0010"
  title: "South-East corner cut defect"
  domain: "PLOT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.corner_cuts"
  condition_expression: "IF 'SE' IN plot.corner_cuts THEN DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Plot cut in the South-East causes loss of wealth and unhappiness through women (missing right arm of Vastu Nara)."
  recommendations:
    allowed_values: ["NONE"]
    forbidden_values: ["SE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 23
  citation: "[BK-01 | p.023]"
  verbatim_quote: "South-east Loss of wealth, unhappiness through women"
  book_rationale: "BK-01 Table 2.01 links a South-East cut to the missing right arm of Vastu Nara."

- rule_id: "RULE-BK01-0011"
  title: "North-West corner cut defect"
  domain: "PLOT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.corner_cuts"
  condition_expression: "IF 'NW' IN plot.corner_cuts THEN DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Plot cut in the North-West causes loss of money and food (missing left arm of Vastu Nara)."
  recommendations:
    allowed_values: ["NONE"]
    forbidden_values: ["NW"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 23
  citation: "[BK-01 | p.023]"
  verbatim_quote: "North-west Loss of money and food"
  book_rationale: "BK-01 Table 2.01 links a North-West cut to the missing left arm of Vastu Nara."

- rule_id: "RULE-BK01-0012"
  title: "North-East corner cut defect"
  domain: "PLOT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.corner_cuts"
  condition_expression: "IF 'NE' IN plot.corner_cuts THEN DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "CRITICAL"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Plot cut in the North-East causes fall from virtues with no morals, scruples, or character (missing head of Vastu Nara)."
  recommendations:
    allowed_values: ["NONE"]
    forbidden_values: ["NE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 23
  citation: "[BK-01 | p.023]"
  verbatim_quote: "North-eas! Fall from virtues - no morals, scruples or character"
  book_rationale: "BK-01 Table 2.01 links a North-East cut to the missing head of Vastu Nara."

- rule_id: "RULE-BK01-0013"
  title: "South-West corner cut defect"
  domain: "PLOT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.corner_cuts"
  condition_expression: "IF 'SW' IN plot.corner_cuts THEN DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "CRITICAL"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Plot cut in the South-West causes problems through women, possible death of sons, and servile attitude (missing feet of Vastu Nara)."
  recommendations:
    allowed_values: ["NONE"]
    forbidden_values: ["SW"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 23
  citation: "[BK-01 | p.023]"
  verbatim_quote: "South-west Problems through women, likely death of sons and servile attitude."
  book_rationale: "BK-01 Table 2.01 links a South-West cut to the missing feet of Vastu Nara."

- rule_id: "RULE-BK01-0017"
  title: "Plot slope towards North or East"
  domain: "SLOPE_LEVEL"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.slope_direction"
  condition_expression: "IF plot.slope_direction IN ['N', 'E', 'NE'] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Sites sloping towards North and East support health, wealth, and success in life."
  recommendations:
    allowed_values: ["N", "E", "NE"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 27
  citation: "[BK-01 | p.027]"
  verbatim_quote: "Sites which slope towards north and east are said to be good for health, wealth and success"
  book_rationale: "BK-01 states that plots sloping towards North and East are favorable for health, wealth, and success."

- rule_id: "RULE-BK01-0018"
  title: "Manasara site elevation by building purpose"
  domain: "SLOPE_LEVEL"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "property.building_type"
    - "plot.elevated_side"
  condition_expression: "IF (property.building_type == 'TEMPLE' AND plot.elevated_side == 'S') OR (property.building_type == 'RESIDENTIAL' AND plot.elevated_side == 'W') THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Manasara assigns south-elevated (north-sloping) sites to temples/gods/thinkers and west-elevated (east-sloping) sites to human residences/others."
  recommendations:
    allowed_values: ["TEMPLE -> elevated S (slope N)", "RESIDENTIAL -> elevated W (slope E)"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 27
  citation: "[BK-01 | p.027]"
  verbatim_quote: "quadrangular ground elevated/ towards the south and west is suitable for gods and men respectively."
  book_rationale: "BK-01 cites Manasara linking South-elevated ground to gods/temples and West-elevated ground to men/salas."

- rule_id: "RULE-BK01-0019"
  title: "Avoid plots near temples, burial grounds, or factories"
  domain: "SURROUNDINGS"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "surroundings.adjacent_landmarks"
  condition_expression: "IF surroundings.adjacent_landmarks CONTAINS ANY OF ['TEMPLE', 'BURIAL_GROUND', 'FACTORY'] THEN DEFECT ELSE ACCEPTABLE"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Sites in the vicinity of temples, near or on burial grounds, or near factories must be avoided; exact distance threshold is NOT_SPECIFIED_IN_BK01."
  recommendations:
    allowed_values: ["NONE"]
    forbidden_values: ["TEMPLE", "BURIAL_GROUND", "FACTORY"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 27
  citation: "[BK-01 | p.027]"
  verbatim_quote: "Avoid sites in the vicinity of temples and near or on,burial grounds. Sites near factories should also be avoided."
  book_rationale: "BK-01 instructs avoiding sites near temples, burial grounds, or factories as places of disturbance."

- rule_id: "RULE-BK01-0022"
  title: "Avoid triangular, circular, oval, and irregular plot shapes"
  domain: "PLOT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.shape"
  condition_expression: "IF plot.shape IN ['TRIANGLE', 'CIRCLE', 'OVAL', 'IRREGULAR'] THEN DEFECT ELSE ACCEPTABLE"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Plots shaped as triangles, circles, ovals, or other irregular forms must be avoided."
  recommendations:
    allowed_values: ["SQUARE", "RECTANGLE"]
    forbidden_values: ["TRIANGLE", "CIRCLE", "OVAL", "IRREGULAR"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 28
  citation: "[BK-01 | p.028]"
  verbatim_quote: "Avoid plots in the shape of 1) Triangle Fig 4.03 2) Circle or Oval"
  book_rationale: "BK-01 explicitly instructs avoiding triangular, circular, oval, and other irregular plot shapes."

- rule_id: "RULE-BK01-0023"
  title: "Avoid tortoise-shell raised center plots"
  domain: "SLOPE_LEVEL"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.center_raised_tortoise"
  condition_expression: "IF plot.center_raised_tortoise == true THEN DEFECT ELSE ACCEPTABLE"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Sites whose centres are raised like a tortoise shell must be avoided."
  recommendations:
    allowed_values: ["center_raised_tortoise == false"]
    forbidden_values: ["center_raised_tortoise == true"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 29
  citation: "[BK-01 | p.029]"
  verbatim_quote: "Avoid sites whose centres are raised like a tortoise shell:"
  book_rationale: "BK-01 instructs avoiding sites with a raised center resembling a tortoise shell."

- rule_id: "RULE-BK01-0024"
  title: "Plot extension (growth) in North-East vs other sides"
  domain: "PLOT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "plot.extensions"
  condition_expression: "IF plot.extensions == ['NE'] THEN IDEAL ELSE IF plot.extensions CONTAINS ANY OF ['SE', 'SW', 'NW'] THEN CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "North-East growth is favorable; growth on other sides requires geometric correction per Fig 4.08 (diagram details NOT_SPECIFIED_IN_BK01 text)."
  recommendations:
    allowed_values: ["NE"]
    forbidden_values: ["NONE"]
    remedies: ["Correct non-NE plot growths per Fig 4.08 diagram"]
  exceptions: ["NONE"]
  source_page: 29
  citation: "[BK-01 | p.029]"
  verbatim_quote: "Sites with North-East growth are good."
  book_rationale: "BK-01 states North-East growth is good and notes other-side growths require correction shown in Fig 4.08."

- rule_id: "RULE-BK01-0025"
  title: "Avoid smaller plot between two bigger plots"
  domain: "SURROUNDINGS"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.smaller_between_bigger_plots"
  condition_expression: "IF plot.smaller_between_bigger_plots == true THEN DEFECT ELSE ACCEPTABLE"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Smaller plots located between two bigger plots must be avoided."
  recommendations:
    allowed_values: ["smaller_between_bigger_plots == false"]
    forbidden_values: ["smaller_between_bigger_plots == true"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 30
  citation: "[BK-01 | p.030]"
  verbatim_quote: "Avoid purchasing smaller plots in between two bigger plots"
  book_rationale: "BK-01 advises against purchasing a smaller plot sandwiched between two bigger plots."

- rule_id: "RULE-BK01-0026"
  title: "Additional adjacent land purchase directions"
  domain: "PLOT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.expansion_direction"
  condition_expression: "IF plot.expansion_direction IN ['N', 'E', 'NE'] THEN IDEAL ELSE IF plot.expansion_direction IN ['S', 'W', 'SW', 'SE', 'NW'] THEN DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "When expanding an existing plot, acquire adjacent land strictly on North, East, or North-East; avoid South, West, South-West, South-East, and North-West."
  recommendations:
    allowed_values: ["N", "E", "NE"]
    forbidden_values: ["S", "W", "SW", "SE", "NW"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 31
  citation: "[BK-01 | p.031]"
  verbatim_quote: "avoid buying land that is to south, west, south-west, south- east or north-west of your plot."
  book_rationale: "BK-01 restricts additional land purchase around an existing plot to North, East, or North-East."

- rule_id: "RULE-BK01-0027"
  title: "Qualitative soil inspection criteria (Brihat Samhita)"
  domain: "PLOT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "plot.soil_texture"
    - "plot.soil_smell_and_taste"
    - "plot.soil_hollow_underneath"
  condition_expression: "IF plot.soil_texture == 'SOFT' AND plot.soil_smell_and_taste == 'SWEET' AND plot.soil_hollow_underneath == false THEN IDEAL ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Soil must be soft, of sweet smell and taste, and not hollow underneath; objective lab thresholds are NOT_SPECIFIED_IN_BK01."
  recommendations:
    allowed_values: ["SOFT", "SWEET", "hollow_underneath == false"]
    forbidden_values: ["hollow_underneath == true"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 31
  citation: "[BK-01 | p.031]"
  verbatim_quote: "the soil should be soft, of sweet smell and taste and not hollow underneath."
  book_rationale: "BK-01 cites Brihat Samhita requiring soft, sweet-smelling/tasting, non-hollow soil."

- rule_id: "RULE-BK01-0028"
  title: "Soil pit refill suitability test"
  domain: "PLOT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.soil_pit_refill_status"
  condition_expression: "IF plot.soil_pit_refill_status == 'OVERFLOWS' THEN IDEAL ELSE IF plot.soil_pit_refill_status == 'JUST_FILLS' THEN ACCEPTABLE ELSE IF plot.soil_pit_refill_status == 'INSUFFICIENT' THEN DEFECT"
  formula_expression: "compare(refilled_soil_volume, excavated_pit_volume)"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "After 24-hour sunrise-to-sunrise pit refill: overflowing soil is fit (IDEAL), just-filled is moderate (ACCEPTABLE), and insufficiently filled is unfit for construction (DEFECT)."
  recommendations:
    allowed_values: ["OVERFLOWS", "JUST_FILLS"]
    forbidden_values: ["INSUFFICIENT"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 31
  citation: "[BK-01 | p.031]"
  verbatim_quote: "If the pit overflows, the soil is said to be fit for building."
  book_rationale: "BK-01 prescribes a 24-hour sunrise-to-sunrise pit refill test to classify soil suitability for construction."

- rule_id: "RULE-BK01-0029"
  title: "Main cardinal directions elevation and depression matrix (Table 4.01)"
  domain: "SLOPE_LEVEL"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.elevated_side"
    - "plot.depressed_side"
  condition_expression: "IF plot.elevated_side IN ['S', 'W'] OR plot.depressed_side IN ['N', 'E'] THEN IDEAL ELSE IF plot.elevated_side IN ['N', 'E'] OR plot.depressed_side IN ['S', 'W'] THEN DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Elevated S -> healthy/wealthy/prosperous; Elevated W -> good children and fame; Elevated N -> miserable monetary situation; Elevated E -> unhappiness from children; Depressed S -> severe health/money/reputation/medical bills; Depressed N -> prosperous and healthy; Depressed W -> education suffers and financial weakness; Depressed E -> fit health and prosperity."
  recommendations:
    allowed_values: ["elevated_side IN ['S', 'W']", "depressed_side IN ['N', 'E']"]
    forbidden_values: ["elevated_side IN ['N', 'E']", "depressed_side IN ['S', 'W']"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 32
  citation: "[BK-01 | p.032]"
  verbatim_quote: "Direction South North West East Elevation Healthy Creates Gives Unhappiness"
  book_rationale: "BK-01 Table 4.01 maps elevation and depression of the four cardinal directions to occupant outcomes."

- rule_id: "RULE-BK01-0030"
  title: "Intermediary directions relative elevation matrix (Table 4.02)"
  domain: "SLOPE_LEVEL"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "plot.corner_elevations.ne"
    - "plot.corner_elevations.nw"
    - "plot.corner_elevations.se"
    - "plot.corner_elevations.sw"
  condition_expression: "IF sw >= se AND se >= nw AND nw >= ne THEN IDEAL ELSE IF ne == MAX(ne, nw, se, sw) OR se == MIN(ne, nw, se, sw) OR nw < ne OR sw == MIN(ne, nw, se, sw) THEN DEFECT"
  formula_expression: "optimal_order: NE < NW < SE < SW"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "SW highest gives all-round prosperity and health (depressed weakens master/wife/eldest son); SE lowest gives fires, frauds, and extreme difference of opinions; NW higher than NE and lower than SW/SE gives welfare and contentment (lower than NE causes ill health); NE lowest gives all-round prosperity and health (highest drains health and wealth). SE elevation cell wording flagged in OQ-011."
  recommendations:
    allowed_values: ["NE lowest", "SW highest", "NE < NW < SE < SW"]
    forbidden_values: ["NE highest", "SE lowest", "NW < NE", "SW lowest"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 33
  citation: "[BK-01 | p.033]"
  verbatim_quote: "Direction South-west South-east North-west North-east Elevation All round"
  book_rationale: "BK-01 Table 4.02 specifies relative elevation and depression outcomes for the four intercardinal corners."

- rule_id: "RULE-BK01-0031"
  title: "Veedhi Shoola: North of North-East (favourable)"
  domain: "SURROUNDINGS"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "surroundings.veedhi_shoola_directions"
  condition_expression: "IF 'N_OF_NE' IN surroundings.veedhi_shoola_directions THEN IDEAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Dead-end road thrusting from North of North-East is favourable (Table 5.01: Yes)."
  recommendations:
    allowed_values: ["N_OF_NE"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 34
  citation: "[BK-01 | p.034]"
  verbatim_quote: "Veedhi shoolas Favourable North of north-east Yes"
  book_rationale: "BK-01 Table 5.01 classifies a North-of-North-East Veedhi Shoola as favourable."

- rule_id: "RULE-BK01-0032"
  title: "Veedhi Shoola: East of North-East (favourable)"
  domain: "SURROUNDINGS"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "surroundings.veedhi_shoola_directions"
  condition_expression: "IF 'E_OF_NE' IN surroundings.veedhi_shoola_directions THEN IDEAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Dead-end road thrusting from East of North-East is favourable (Table 5.01: Yes)."
  recommendations:
    allowed_values: ["E_OF_NE"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 34
  citation: "[BK-01 | p.034]"
  verbatim_quote: "North of north-east Yes East of north-east Yes"
  book_rationale: "BK-01 Table 5.01 classifies an East-of-North-East Veedhi Shoola as favourable."

- rule_id: "RULE-BK01-0033"
  title: "Veedhi Shoola: South of South-East (favourable)"
  domain: "SURROUNDINGS"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "surroundings.veedhi_shoola_directions"
  condition_expression: "IF 'S_OF_SE' IN surroundings.veedhi_shoola_directions THEN IDEAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Dead-end road thrusting from South of South-East is favourable (Table 5.01: Yes)."
  recommendations:
    allowed_values: ["S_OF_SE"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 34
  citation: "[BK-01 | p.034]"
  verbatim_quote: "East of north-east Yes South of south-east Yes"
  book_rationale: "BK-01 Table 5.01 classifies a South-of-South-East Veedhi Shoola as favourable."

- rule_id: "RULE-BK01-0034"
  title: "Veedhi Shoola: East of South-East (unfavourable)"
  domain: "SURROUNDINGS"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "surroundings.veedhi_shoola_directions"
  condition_expression: "IF 'E_OF_SE' IN surroundings.veedhi_shoola_directions THEN DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Dead-end road thrusting from East of South-East is unfavourable (Table 5.01: No)."
  recommendations:
    allowed_values: ["NONE"]
    forbidden_values: ["E_OF_SE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 34
  citation: "[BK-01 | p.034]"
  verbatim_quote: "South of south-east Yes East of south-east No"
  book_rationale: "BK-01 Table 5.01 classifies an East-of-South-East Veedhi Shoola as unfavourable."

- rule_id: "RULE-BK01-0035"
  title: "Veedhi Shoola: North of North-West (unfavourable)"
  domain: "SURROUNDINGS"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "surroundings.veedhi_shoola_directions"
  condition_expression: "IF 'N_OF_NW' IN surroundings.veedhi_shoola_directions THEN DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Dead-end road thrusting from North of North-West is unfavourable (Table 5.01: No)."
  recommendations:
    allowed_values: ["NONE"]
    forbidden_values: ["N_OF_NW"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 34
  citation: "[BK-01 | p.034]"
  verbatim_quote: "East of south-east No North of north-west No"
  book_rationale: "BK-01 Table 5.01 classifies a North-of-North-West Veedhi Shoola as unfavourable."

- rule_id: "RULE-BK01-0036"
  title: "Veedhi Shoola: West of North-West (favourable)"
  domain: "SURROUNDINGS"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "surroundings.veedhi_shoola_directions"
  condition_expression: "IF 'W_OF_NW' IN surroundings.veedhi_shoola_directions THEN IDEAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Dead-end road thrusting from West of North-West is favourable (Table 5.01: Yes)."
  recommendations:
    allowed_values: ["W_OF_NW"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 34
  citation: "[BK-01 | p.034]"
  verbatim_quote: "North of north-west No West of north-west Yes"
  book_rationale: "BK-01 Table 5.01 classifies a West-of-North-West Veedhi Shoola as favourable."

- rule_id: "RULE-BK01-0037"
  title: "Veedhi Shoola: West of South-West (unfavourable)"
  domain: "SURROUNDINGS"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "surroundings.veedhi_shoola_directions"
  condition_expression: "IF 'W_OF_SW' IN surroundings.veedhi_shoola_directions THEN DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Dead-end road thrusting from West of South-West is unfavourable (Table 5.01: No)."
  recommendations:
    allowed_values: ["NONE"]
    forbidden_values: ["W_OF_SW"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 34
  citation: "[BK-01 | p.034]"
  verbatim_quote: "West of north-west Yes West of south-west No"
  book_rationale: "BK-01 Table 5.01 classifies a West-of-South-West Veedhi Shoola as unfavourable."

- rule_id: "RULE-BK01-0038"
  title: "Veedhi Shoola: South of South-West (unfavourable)"
  domain: "SURROUNDINGS"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "surroundings.veedhi_shoola_directions"
  condition_expression: "IF 'S_OF_SW' IN surroundings.veedhi_shoola_directions THEN DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Dead-end road thrusting from South of South-West is unfavourable (Table 5.01: No)."
  recommendations:
    allowed_values: ["NONE"]
    forbidden_values: ["S_OF_SW"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 34
  citation: "[BK-01 | p.034]"
  verbatim_quote: "West of south-west No South of south-wcst No"
  book_rationale: "BK-01 Table 5.01 classifies a South-of-South-West Veedhi Shoola as unfavourable."

- rule_id: "RULE-BK01-0039"
  title: "Favourable Veedhi Shoola tier ranking (Best vs Moderate)"
  domain: "SURROUNDINGS"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "surroundings.veedhi_shoola_directions"
  condition_expression: "IF dir IN ['N_OF_NE', 'E_OF_NE'] THEN tier = 'BEST' ELSE IF dir IN ['S_OF_SE', 'W_OF_NW'] THEN tier = 'MODERATE'"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Classifies favourable Veedhi Shoolas into Best (N_OF_NE, E_OF_NE) and Moderate (S_OF_SE, W_OF_NW)."
  recommendations:
    allowed_values: ["N_OF_NE (Best)", "E_OF_NE (Best)", "S_OF_SE (Moderate)", "W_OF_NW (Moderate)"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 36
  citation: "[BK-01 | p.036]"
  verbatim_quote: "North of north-east Best 2. East of north-east Best 3. South of south-east Moderate"
  book_rationale: "BK-01 ranks favourable Veedhi Shoolas as Best for NE roads and Moderate for S_OF_SE and W_OF_NW."

- rule_id: "RULE-BK01-0040"
  title: "Corner plot direction evaluation matrix"
  domain: "PLOT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.is_corner_plot"
    - "plot.corner_direction"
  condition_expression: "IF plot.is_corner_plot == true THEN IF plot.corner_direction == 'NE' THEN IDEAL ELSE IF plot.corner_direction IN ['SE', 'NW', 'SW'] THEN DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "NE corner plot is best (healthy, prosperous, contented); SE yields tensions and monetary problems; NW yields addictions, bad thoughts, and mercurial thinking; SW weakens master and eldest son."
  recommendations:
    allowed_values: ["NE"]
    forbidden_values: ["SE", "NW", "SW"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 37
  citation: "[BK-01 | p.037]"
  verbatim_quote: "North-east corner plots are the best. As far as possible avoid the other corner plots"
  book_rationale: "BK-01 recommends NE corner plots and advises avoiding SE, NW, and SW corner plots."

- rule_id: "RULE-BK01-0042"
  title: "Pre-construction site ploughing, levelling, and debris removal"
  domain: "PLOT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.site_ploughed_and_levelled"
    - "plot.debris_cleared"
  condition_expression: "IF plot.site_ploughed_and_levelled == true AND plot.debris_cleared == true THEN ACCEPTABLE ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "ACCEPTABLE"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Selected site must be ploughed and levelled at an auspicious time with nails, hair, bones, rubbish, and litter removed."
  recommendations:
    allowed_values: ["site_ploughed_and_levelled == true", "debris_cleared == true"]
    forbidden_values: ["nails", "hair", "bones", "rubbish", "litter"]
    remedies: ["Plough, level, and clear nails, hair, bones, rubbish, and litter before construction"]
  exceptions: ["NONE"]
  source_page: 38
  citation: "[BK-01 | p.038]"
  verbatim_quote: "remove nails, hair, bones and other rubbish, litter etc."
  book_rationale: "BK-01 mandates ploughing, levelling, and removing foreign organic/metallic debris after site selection."

- rule_id: "RULE-BK01-0069"
  title: "Foundation soil digging sequence"
  domain: "PLOT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "construction.digging_sequence"
  condition_expression: "IF construction.digging_sequence == ['NE', 'NW', 'SE', 'SW'] THEN IDEAL ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Excavation for laying the foundation must proceed in exact order: NE -> NW -> SE -> SW."
  recommendations:
    allowed_values: ["['NE', 'NW', 'SE', 'SW']"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 60
  citation: "[BK-01 | p.060]"
  verbatim_quote: "Digging of the soil for laying the foundation should be in the following order. North-east Sector"
  book_rationale: "BK-01 specifies digging order 1. NE, 2. NW, 3. SE, 4. SW."

- rule_id: "RULE-BK01-0070"
  title: "Foundation laying sequence (reverse of digging)"
  domain: "PLOT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "construction.foundation_laying_sequence"
  condition_expression: "IF construction.foundation_laying_sequence == ['SW', 'SE', 'NW', 'NE'] THEN IDEAL ELSE DEFECT"
  formula_expression: "foundation_laying_sequence == REVERSE(['NE', 'NW', 'SE', 'SW'])"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Laying the foundation proceeds in reverse order of digging: SW -> SE -> NW -> NE."
  recommendations:
    allowed_values: ["['SW', 'SE', 'NW', 'NE']"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 60
  citation: "[BK-01 | p.060]"
  verbatim_quote: "Laying of the Foundation should be in the reverse of the above viz., 1. South-west 2. South-east"
  book_rationale: "BK-01 specifies foundation laying order 1. SW, 2. SE, 3. NW, 4. NE."

- rule_id: "RULE-BK01-0077"
  title: "Compound wall peg-laying sequence"
  domain: "PLOT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "compound_wall.peg_sequence"
    - "compound_wall.sides_enclosed_count"
  condition_expression: "IF compound_wall.sides_enclosed_count == 4 AND compound_wall.peg_sequence == ['NE', 'NW', 'SE', 'SW'] THEN IDEAL ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Compound walls enclose all four sides with layout pegs placed in order NE -> NW -> SE -> SW after directional alignment."
  recommendations:
    allowed_values: ["4 sides", "['NE', 'NW', 'SE', 'SW']"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 66
  citation: "[BK-01 | p.066]"
  verbatim_quote: "put pegs beginning from north-east, north-west, south- east and then south-west corners."
  book_rationale: "BK-01 instructs enclosing all four sides with compound walls and placing pegs in NE, NW, SE, SW order."

- rule_id: "RULE-BK01-0079"
  title: "Compound wall height and thickness asymmetry (S/W vs N/E)"
  domain: "PLOT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "compound_wall.height_n"
    - "compound_wall.height_e"
    - "compound_wall.height_s"
    - "compound_wall.height_w"
    - "compound_wall.thickness_n"
    - "compound_wall.thickness_e"
    - "compound_wall.thickness_s"
    - "compound_wall.thickness_w"
  condition_expression: "IF MIN(height_s, height_w) > MAX(height_n, height_e) AND MIN(thickness_s, thickness_w) > MAX(thickness_n, thickness_e) THEN IDEAL ELSE DEFECT"
  formula_expression: "min(h_S, h_W) > max(h_N, h_E) AND min(t_S, t_W) > max(t_N, t_E)"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "South and West compound walls must be higher and thicker than North and East walls; N/E may use fencing or brick walls while S/W use stone walls (pp. 066-067)."
  recommendations:
    allowed_values: ["S/W higher and thicker", "S/W stone wall", "N/E brick wall or fencing"]
    forbidden_values: ["N/E higher or thicker than S/W"]
    remedies: ["Raise or thicken South and West compound walls relative to North and East"]
  exceptions: ["NONE"]
  source_page: 66
  citation: "[BK-01 | p.066]"
  verbatim_quote: "compound walls on the south and west higher and thicker than the north and east walls."
  book_rationale: "BK-01 requires South and West compound walls to exceed North and East walls in both height and thickness."

- rule_id: "RULE-BK01-0080"
  title: "Main building structural independence from compound walls"
  domain: "PLOT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "building.touches_compound_wall"
  condition_expression: "IF building.touches_compound_wall == false THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Main building must remain independent and detached from the compound walls."
  recommendations:
    allowed_values: ["touches_compound_wall == false"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 67
  citation: "[BK-01 | p.067]"
  verbatim_quote: "The building to come up later may be totally independent of the compound walls."
  book_rationale: "BK-01 states the building can stand totally independent of the compound walls."

- rule_id: "RULE-BK01-0091"
  title: "Building footprint positioned in South-West with more open space in North and East"
  domain: "PLOT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "building.setback_north"
    - "building.setback_south"
    - "building.setback_east"
    - "building.setback_west"
  condition_expression: "IF building.setback_north > building.setback_south AND building.setback_east > building.setback_west THEN IDEAL ELSE DEFECT"
  formula_expression: "open_space_N > open_space_S AND open_space_E > open_space_W"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Position main structure in the South-West portion of the plot leaving greater open space on the North and East sides (Fig 15.02)."
  recommendations:
    allowed_values: ["setback_north > setback_south", "setback_east > setback_west"]
    forbidden_values: ["setback_south >= setback_north", "setback_west >= setback_east"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 70
  citation: "[BK-01 | p.070]"
  verbatim_quote: "have the structure or building constructed in south-west portion of the plot. More space on the north"
  book_rationale: "BK-01 Fig 15.02 advises situating the building toward SW with greater open margins on N and E."

- rule_id: "RULE-BK01-0151"
  title: "Compound landscaping: S/W trees, NE herbs, no thorny indoor plants, no door tree"
  domain: "SURROUNDINGS"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "landscaping.heavy_trees_zones"
    - "landscaping.herbal_plants_zone"
    - "landscaping.has_thorny_plants_indoors"
    - "landscaping.tree_in_front_of_main_door"
    - "landscaping.tree_roots_reach_foundation"
  condition_expression: "IF has_thorny_plants_indoors==true OR tree_in_front_of_main_door==true OR tree_roots_reach_foundation==true THEN DEFECT; ELSE IF heavy_trees_zones SUBSET ['S','W'] AND herbal_plants_zone=='NE' THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Leaf-bearing trees (ashoka, neem, guava, coconut, banana) go in S/W with roots clear of foundations; herbs/flowers (tulsi, thumbe, darbhe grass) go in NE leaving corner free; forbid indoor thorny plants (cactus) and trees directly in front of main door (pp. 112-113)."
  recommendations:
    allowed_values: ["S/W: ashoka, neem, guava, coconut, banana", "NE: tulsi, thumbe, darbhe grass"]
    forbidden_values: ["indoor thorny plants (cactus)", "tree in front of main door", "roots penetrating foundation"]
    remedies: ["Remove thorny plants such as cactus from inside the house"]
  exceptions: ["NONE"]
  source_page: 112
  citation: "[BK-01 | p.112]"
  verbatim_quote: "Leaf bearing trees like ashoka, neem, guava, coconut, banana can be planted on the South and West"
  book_rationale: "BK-01 Sec III Ch.1 assigns shading trees to S/W, healing herbs to NE, and bans indoor thorny plants and door-blocking trees (pp. 112-113)."

- rule_id: "RULE-BK01-0157"
  title: "Terrace (N/E) and partial upper-floor construction (SW only; forbid NE/SE)"
  domain: "PLOT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "building.terrace_zones"
    - "building.partial_upper_floor_zone"
  condition_expression: "IF terrace_zones SUBSET ['N','E'] AND (partial_upper_floor_zone == 'SW' OR partial_upper_floor_zone == 'NONE') THEN IDEAL ELSE IF partial_upper_floor_zone IN ['NE','SE'] THEN DEFECT (CRITICAL) ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "CRITICAL"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Terraces belong on N and E. Partial construction on first/second floor belongs strictly in SW; NE first construction harms health/finances, SE causes family bitterness/irritation/tensions."
  recommendations:
    allowed_values: ["terraces: N, E", "partial upper floor: SW"]
    forbidden_values: ["partial upper floor: NE, SE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 115
  citation: "[BK-01 | p.115]"
  verbatim_quote: "plan to have a part construction on the first floor or second floor, have it on the"
  book_rationale: "BK-01 Sec III Ch.1 assigns terraces to N/E and partial upper-floor construction exclusively to SW."

- rule_id: "RULE-BK01-0163"
  title: "Garden zone (NW), planting nakshatras, and 4-cubit (6 ft) sapling spacing"
  domain: "SURROUNDINGS"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "landscaping.garden_zone"
    - "landscaping.sapling_spacing_feet"
    - "calendar.nakshatra"
  condition_expression: "IF garden_zone == 'NW' AND ABS(sapling_spacing_feet - 6.0) <= 0.5 AND nakshatra IN ['ROHINI','UTTARAPHALGUNA','UTTARASHADA','UTTARABHADRAPADA','CHITRA','ANURADHA','MRIGASIRA','REVATI','MOOLA','VISAKHA','PUSHYA','SRAVANA','ASWINI','HASTA'] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "sapling_spacing = 4 cubits = 6.0 ft (1 cubit = 1.5 ft = 18 in)"
  evaluation:
    status: "IDEAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Places garden in NW, sets sapling spacing to 4 cubits (6 ft), lists 14 planting nakshatras (printed as 'months', OQ-042), and recommends bilva, ashoka, nimbaa (lemon), and champaka."
  recommendations:
    allowed_values: ["garden: NW", "spacing: 4 cubits (6 ft)", "trees: bilva, ashoka, lemon, champaka"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 121
  citation: "[BK-01 | p.121]"
  verbatim_quote: "Saplings can be planted at a fair distance from each other --- about 4 cubits (6ft.) apart."
  book_rationale: "BK-01 Sec III Ch.3 recommends NW gardens, 14 nakshatras, and 4-cubit (6 ft) spacing for saplings."

- rule_id: "RULE-BK01-0164"
  title: "SW heavy trees/rock garden and NE herbal garden rules (Brihat Samhita)"
  domain: "SURROUNDINGS"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "landscaping.rock_garden_zone"
    - "landscaping.heavy_trees_zones"
    - "landscaping.herbal_plants_zone"
    - "landscaping.trees_protected_with_walls"
  condition_expression: "IF rock_garden_zone == 'SW' AND heavy_trees_zones SUBSET ['SW','S','W'] AND herbal_plants_zone == 'NE' AND trees_protected_with_walls == true THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Heavy leaf-bearing trees (with fruit trees interspersed) and rock gardens belong in SW; tulsi/tumbe herbs belong in NE; soft soil and protective walls support trees (margosa/neem, ashoka, punnaga, sirisa)."
  recommendations:
    allowed_values: ["SW: heavy trees, fruit trees, rock garden", "NE: tulsi, tumbe", "protected tree walls"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 122
  citation: "[BK-01 | p.122]"
  verbatim_quote: "Heavy leaf bearing trees can be planted in the south west with fruit trees in between them."
  book_rationale: "BK-01 Sec III Ch.3 cites Brihat Samhita assigning heavy trees and rock gardens to SW and herbs to NE."

- rule_id: "RULE-BK01-0172"
  title: "Hill station site selection (elevations S/W, slope N/E, river N/E/NE)"
  domain: "SURROUNDINGS"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "surroundings.terrain_type"
    - "surroundings.hill_mound_heavy_trees_side"
    - "plot.slope_direction"
    - "surroundings.stream_or_river_side"
  condition_expression: "IF terrain_type == 'HILL_STATION' THEN IF hill_mound_heavy_trees_side SUBSET ['S','W','SW'] AND plot.slope_direction IN ['N','E','NE'] AND (stream_or_river_side IN ['N','E','NE','NONE']) THEN IDEAL ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "On hill stations, select sites with elevations, rocks, mounds, and heavy trees to S/W, slope toward N/E, and any stream/river on N, E, or NE."
  recommendations:
    allowed_values: ["hills/rocks/trees: S/W", "slope: N/E", "river/stream: N/E/NE"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 130
  citation: "[BK-01 | p.130]"
  verbatim_quote: "Select a site where you have all elevations, rocks, mounds, heavy trees to the south and the west."
  book_rationale: "BK-01 Sec IV Fig D1.04 defines ideal hill-station siting criteria."

- rule_id: "RULE-BK01-0093"
  title: "Prohibition of split-level construction (Brihat Samhita)"
  domain: "SLOPE_LEVEL"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "building.has_split_levels"
    - "building.floor_level_uniform"
  condition_expression: "IF building.has_split_levels == true OR building.floor_level_uniform == false THEN DEFECT ELSE IDEAL"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Brihat Samhita strictly disallows split-level constructions and prescribes raising the floor level uniformly on all sides."
  recommendations:
    allowed_values: ["has_split_levels == false", "floor_level_uniform == true"]
    forbidden_values: ["has_split_levels == true"]
    remedies: ["Raise floor levels uniformly across all sides"]
  exceptions: ["NONE"]
  source_page: 73
  citation: "[BK-01 | p.073]"
  verbatim_quote: "The Brihat Samhita categorically disallows split level con- structions."
  book_rationale: "BK-01 cites Brihat Samhita disallowing split-level buildings and requiring uniform elevation on all sides."

- rule_id: "RULE-BK01-0147"
  title: "Uniform floor level vs modern SW-raised rooms view"
  domain: "SLOPE_LEVEL"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "engine_config.floor_level_authority"
    - "building.sw_rooms_raised"
    - "building.floor_level_uniform"
  condition_expression: "IF engine_config.floor_level_authority == 'CLASSICAL_BK01' THEN IF floor_level_uniform == true AND sw_rooms_raised == false THEN IDEAL ELSE DEFECT ELSE IF engine_config.floor_level_authority == 'MODERN_SW_RAISED' THEN IF sw_rooms_raised == true THEN ACCEPTABLE ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Author affirms Brihat Samhita classical uniform floor level and explicitly rejects the modern scholarly view of raising SW rooms higher (INTERNAL_CONFLICT OQ-039)."
  recommendations:
    allowed_values: ["CLASSICAL_BK01: uniform floor level"]
    forbidden_values: ["CLASSICAL_BK01: raised SW split level"]
    remedies: ["NONE"]
  exceptions: ["Some modern scholars recommend raising SW rooms (explicitly rejected by BK-01 author)"]
  source_page: 106
  citation: "[BK-01 | p.106]"
  verbatim_quote: "However some scholars opine that to strengthen the niruti, the south-west rooms can be higher."
  book_rationale: "BK-01 Sec II Ch.17 documents and rejects the modern SW-raised floor view in favor of uniform floor levels."

- rule_id: "RULE-BK01-0173"
  title: "Compound floor and main building plinth height above road level"
  domain: "SLOPE_LEVEL"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.compound_floor_above_road_feet"
    - "building.plinth_above_compound_feet"
  condition_expression: "IF compound_floor_above_road_feet >= 2.0 AND building.plinth_above_compound_feet >= 2.0 THEN IDEAL ELSE DEFECT"
  formula_expression: "compound_elev >= road_elev + 2.0 ft; plinth_elev >= compound_elev + 2.0 ft (2-3 ft recommended)"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Compound floor foundation must be at least 2 ft above road level, and the main building plinth at least 2-3 ft above compound ground level to prevent rainwater ingress over a 50-year lifespan."
  recommendations:
    allowed_values: ["compound >= road + 2 ft", "plinth >= compound + 2 to 3 ft"]
    forbidden_values: ["compound < road + 2 ft", "plinth < compound + 2 ft"]
    remedies: ["Raise compound floor and plinth elevations above road level"]
  exceptions: ["NONE"]
  source_page: 131
  citation: "[BK-01 | p.131]"
  verbatim_quote: "Let the foundation for the com- pound floor be at least two feet above road level."
  book_rationale: "BK-01 Sec IV Fig D1.05 mandates compound floor >= 2 ft above road and building >= 2-3 ft above ground."

- rule_id: "RULE-BK01-0188"
  title: "Small plot (20 ft x 30 ft) asymmetric setback guideline"
  domain: "PLOT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.length"
    - "plot.width"
    - "building.setback_east"
    - "building.setback_north"
    - "building.setback_west"
    - "building.setback_south"
  condition_expression: "IF (plot.length * plot.width) <= 600 AND ((setback_east >= 3 AND setback_north >= 3 AND setback_west >= 2 AND setback_south >= 2) OR (setback_east == 0 AND setback_north == 0 AND setback_west == 0 AND setback_south == 0)) THEN ACCEPTABLE ELSE CONDITIONAL"
  formula_expression: "small_plot_setbacks_ft = {E: 3, N: 3, W: 2, S: 2}"
  evaluation:
    status: "ACCEPTABLE"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "On a 20' x 30' (600 sq.ft) plot, full-plot construction is tolerated when space is tight; preferred optional setbacks reserve 3 ft on E and N and 2 ft on W and S."
  recommendations:
    allowed_values: ["E >= 3 ft", "N >= 3 ft", "W >= 2 ft", "S >= 2 ft"]
    forbidden_values: ["NONE"]
    remedies: ["Reduce inner room dimensions to preserve E/N 3 ft and W/S 2 ft setbacks"]
  exceptions: ["Full-plot construction permitted when plot is too small (20' x 30' example)"]
  source_page: 144
  citation: "[BK-01 | p.144]"
  verbatim_quote: "you may allow 3' of space on the east and the northern sides and 2' of space"
  book_rationale: "BK-01 Sec V provides practical 3 ft E/N and 2 ft W/S setback guidance for a 20' x 30' plot."

- rule_id: "RULE-BK01-0191"
  title: "Paisacha zone outer free space around building (40 ft x 60 ft example)"
  domain: "PLOT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.length"
    - "plot.width"
    - "building.setback_north"
    - "building.setback_south"
    - "building.setback_east"
    - "building.setback_west"
    - "mandala.paisacha_free_all_round"
  condition_expression: "IF plot.length == 60 AND plot.width == 40 THEN IF setback_north >= 6.5 AND setback_south >= 6.5 AND setback_east >= (5 + 5/12) AND setback_west >= (5 + 5/12) AND paisacha_free_all_round == true THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "example_40x60_ft_paisacha_setbacks = {N: 6.5, S: 6.5, E: 5.417, W: 5.417} ft"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Classifies the peripheral free space surrounding the building as the Paisacha zone (6.5 ft N/S and 5'5\" E/W on the 40' x 60' sample plot; partially clarifies OQ-029)."
  recommendations:
    allowed_values: ["paisacha_free_all_round == true", "N/S >= 6.5 ft (40x60)", "E/W >= 5'5\" (40x60)"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 146
  citation: "[BK-01 | p.146]"
  verbatim_quote: "a minimum of 6 and a half feet on the north and south sides and 5 feet 5inches"
  book_rationale: "BK-01 Sec V explicitly identifies the perimeter free-space setbacks on the 40' x 60' plan as the Paisacha zone."

- rule_id: "RULE-BK01-0193"
  title: "1/9th plot setback applied per side (33 ft x 50 ft example) and center skylight"
  domain: "PLOT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.length"
    - "plot.width"
    - "building.setback_north"
    - "building.setback_south"
    - "building.setback_east"
    - "building.setback_west"
    - "brahmasthana.has_skylight"
  condition_expression: "IF MIN(setback_east, setback_west) >= (plot.width / 9.0) AND MIN(setback_north, setback_south) >= (plot.length / 9.0) THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "per_side_setback_width = plot.width / 9.0; per_side_setback_length = plot.length / 9.0 (33'/9 ≈ 3'9\", 50'/9 ≈ 5'6\")"
  evaluation:
    status: "FORMULA"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Demonstrates 1/9th setback applies per side (3'9\" and 5'6\" on 33' x 50' plot, resolving OQ-027) and permits a skylight at the building center (Brahmasthana) for sunlight."
  recommendations:
    allowed_values: ["per-side setback >= 1/9 of axis dimension", "center skylight permitted"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 148
  citation: "[BK-01 | p.148]"
  verbatim_quote: "is left open all around. The centre of the building has a skylight"
  book_rationale: "BK-01 Sec V operationalizes the 1/9th setback rule numerically on a 33' x 50' plot and features a central skylight."
```

#### BK-02 Rules


#### BK-06 Rules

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
```

### 3.2 Orientation, Mandala & Brahmasthan

#### BK-02 Rules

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
- rule_id: "RULE-BK01-0004"
  title: "Manasara merit-versus-demerit evaluation principle"
  domain: "MANDALA"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "audit.total_merit_score"
    - "audit.total_demerit_score"
  condition_expression: "IF audit.total_merit_score > audit.total_demerit_score THEN ACCEPTABLE ELSE IF audit.total_demerit_score > audit.total_merit_score THEN DEFECT ELSE CONDITIONAL"
  formula_expression: "net_balance = total_merit_score - total_demerit_score"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Property has no net defect when merit exceeds demerit and is completely defective when demerit exceeds merit; numeric weights and equality tie-break are NOT_SPECIFIED_IN_BK01."
  recommendations:
    allowed_values: ["total_merit_score > total_demerit_score"]
    forbidden_values: ["total_demerit_score > total_merit_score"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 17
  citation: "[BK-01 | p.017]"
  verbatim_quote: "when the merit is more than demerit, there is no defect in it; but if the demerit"
  book_rationale: "BK-01 cites a Manasara sloka evaluating overall building quality by comparing accumulated merits against demerits."

- rule_id: "RULE-BK01-0007"
  title: "Chara Vastu seasonal gaze direction by lunar month"
  domain: "ORIENTATION"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "calendar.lunar_month"
  condition_expression: "IF calendar.lunar_month IN ['BHADRAPADA', 'ASHWAYUJA', 'KARTHIKA'] THEN gaze_direction = 'S' ELSE IF calendar.lunar_month IN ['MARGASIRA', 'PUSHYA', 'MAGHA'] THEN gaze_direction = 'W' ELSE IF calendar.lunar_month IN ['PHALGUNA', 'CHAITRA', 'VAISHAKA'] THEN gaze_direction = 'N' ELSE IF calendar.lunar_month IN ['JYESHTA', 'ASHADA', 'SHRAVANA'] THEN gaze_direction = 'E'"
  formula_expression: "NONE"
  evaluation:
    status: "FORMULA"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Maps each Hindu lunar month to the seasonal gaze direction of Vastu Purusha (Chara Vastu)."
  recommendations:
    allowed_values: ["S", "W", "N", "E"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 21
  citation: "[BK-01 | p.021]"
  verbatim_quote: "gaze is directed towards South during Bhadrupada, Ashwayuju and Karthika"
  book_rationale: "BK-01 defines Chara Vastu gaze directions across the four 3-month lunar seasons (pp. 021-022)."

- rule_id: "RULE-BK01-0008"
  title: "Sthira Vastu anatomical direction mapping"
  domain: "MANDALA"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "mandala.vastu_mode"
  condition_expression: "IF mandala.vastu_mode == 'STHIRA' THEN head = 'NE', right_arm = 'SE', left_arm = 'NW', feet = 'SW'"
  formula_expression: "NONE"
  evaluation:
    status: "FORMULA"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Permanent building siting uses Sthira Vastu with head at NE, right arm at SE, left arm at NW, and feet at SW."
  recommendations:
    allowed_values: ["NE", "SE", "NW", "SW"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 22
  citation: "[BK-01 | p.022]"
  verbatim_quote: "his head on the North-east and his right arm on the South- east."
  book_rationale: "BK-01 defines the permanent Sthira Vastu orientation of Vastu Purusha across the four intercardinal corners."

- rule_id: "RULE-BK01-0014"
  title: "Plot center of gravity (Brahmanabhi / Brahmabindu) definition"
  domain: "MANDALA"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.polygon_vertices"
  condition_expression: "IF plot.polygon_vertices forms valid closed non-self-intersecting polygon THEN compute polygon centroid as brahmanabhi_brahmabindu"
  formula_expression: "C_x = (1 / (6A)) * SUM((x_i + x_{i+1}) * (x_i*y_{i+1} - x_{i+1}*y_i)); C_y = (1 / (6A)) * SUM((y_i + y_{i+1}) * (x_i*y_{i+1} - x_{i+1}*y_i))"
  evaluation:
    status: "FORMULA"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Defines Brahmanabhi / Brahmabindu as the centre of gravity (centroid) of the plot."
  recommendations:
    allowed_values: ["NONE"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 25
  citation: "[BK-01 | p.025]"
  verbatim_quote: "Brahmanabhi or Brahmabindu or the centre of gravity of the plot"
  book_rationale: "BK-01 defines Brahmanabhi or Brahmabindu in the Pechaka diagram as the centre of gravity of the plot."

- rule_id: "RULE-BK01-0015"
  title: "Cardinal orientation requirement for plot selection"
  domain: "ORIENTATION"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "plot.oriented_to_cardinal_directions"
  condition_expression: "IF plot.oriented_to_cardinal_directions == true THEN ACCEPTABLE ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Plots not oriented to the cardinal directions must be avoided; exact angular tolerance is NOT_SPECIFIED_IN_BK01."
  recommendations:
    allowed_values: ["oriented_to_cardinal_directions == true"]
    forbidden_values: ["oriented_to_cardinal_directions == false"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 26
  citation: "[BK-01 | p.026]"
  verbatim_quote: "Avoid buying plots which. are not oriented to cardinal directions."
  book_rationale: "BK-01 advises against purchasing plots that are not aligned to the cardinal directions."

- rule_id: "RULE-BK01-0020"
  title: "Plot facing direction preference (East/North vs South/West)"
  domain: "ORIENTATION"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.facing_direction"
  condition_expression: "IF plot.facing_direction IN ['E', 'N'] THEN IDEAL ELSE IF plot.facing_direction IN ['S', 'W'] THEN CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "East- and North-facing plots are favorable; South- and West-facing plots are not rejected and require extra Vastu strength."
  recommendations:
    allowed_values: ["E", "N", "S (with extra Vastu strength)", "W (with extra Vastu strength)"]
    forbidden_values: ["NONE"]
    remedies: ["Apply extra Vastu compliance measures for South- or West-facing plots rather than rejecting the plot"]
  exceptions: ["South- and West-facing plots need not be rejected"]
  source_page: 27
  citation: "[BK-01 | p.027]"
  verbatim_quote: "East and north facing plots are good. It however does not mean that south and west facing.plots are bad."
  book_rationale: "BK-01 clarifies that East and North facings are good while South and West facings are usable with extra Vastu strength."

- rule_id: "RULE-BK01-0043"
  title: "Compound wall and building cardinal alignment"
  domain: "ORIENTATION"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "building.cardinal_alignment_deg"
    - "compound_wall.cardinal_alignment_deg"
  condition_expression: "IF ABS(building.cardinal_alignment_deg) == 0 AND ABS(compound_wall.cardinal_alignment_deg) == 0 THEN IDEAL ELSE DEFECT"
  formula_expression: "deviation = ABS(measured_azimuth_deg - cardinal_axis_deg)"
  evaluation:
    status: "IDEAL"
    severity: "CRITICAL"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Both the compound wall and the building must align to the four cardinal directions; exact numeric tolerance is NOT_SPECIFIED_IN_BK01."
  recommendations:
    allowed_values: ["0° deviation from E/W/N/S"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 39
  citation: "[BK-01 | p.039]"
  verbatim_quote: "The compound wall and the building should perfectly orient themselves to the four cardinal directions"
  book_rationale: "BK-01 requires both compound wall and building to align directly with East, West, North, and South."

- rule_id: "RULE-BK01-0045"
  title: "Sankhu circle-and-fish cardinal axis construction method"
  domain: "ORIENTATION"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "orientation.sankhu_height"
    - "orientation.forenoon_shadow_point"
    - "orientation.afternoon_shadow_point"
  condition_expression: "Draw circle centered at Sankhu with radius R = 2 * sankhu_height; mark forenoon intercept P_w and afternoon intercept P_e; E-W axis = line(P_w, P_e); draw circles centered at P_w and P_e with radius d = distance(P_w, P_e); N-S axis = line joining their two intersections"
  formula_expression: "R = 2 * h; d = ||P_e - P_w||; N,S = intersect(Circle(P_w, d), Circle(P_e, d))"
  evaluation:
    status: "FORMULA"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Determines true East-West and North-South axes via gnomon shadow intercepts on radius 2h and perpendicular bisector circle intersections."
  recommendations:
    allowed_values: ["R = 2 * sankhu_height"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 40
  citation: "[BK-01 | p.040]"
  verbatim_quote: "The two intersecting points which are the head and tail of the fish are the north and south points."
  book_rationale: "BK-01 describes the geometric gnomon-and-fish construction for finding East-West and North-South lines."

- rule_id: "RULE-BK01-0046"
  title: "Valid calendar windows for Sankhu orientation measurement"
  domain: "ORIENTATION"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "orientation.measurement_solar_sign"
  condition_expression: "IF orientation.measurement_solar_sign IN ['KANYA', 'VRISHABHA'] THEN ACCEPTABLE ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "To minimize apachchhaya (penumbra) measurement error, perform Sankhu orientation during August-September (Kanya) or April-May (Vrishabha)."
  recommendations:
    allowed_values: ["KANYA (August-September)", "VRISHABHA (April-May)"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 40
  citation: "[BK-01 | p.040]"
  verbatim_quote: "sankhu can be used during the months of Au- gust and September corresponding to Kanya"
  book_rationale: "BK-01 limits Sankhu use to Kanya (Aug-Sep) or Vrishabha (Apr-May) due to penumbra/umbra demarcation difficulty."

- rule_id: "RULE-BK01-0047"
  title: "East-facing building orientation preference"
  domain: "ORIENTATION"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "building.facing_direction"
  condition_expression: "IF building.facing_direction == 'E' THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "An East-facing building is highly auspicious because morning sunlight enters the house."
  recommendations:
    allowed_values: ["E"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 41
  citation: "[BK-01 | p.041]"
  verbatim_quote: "The east facing building is considered to be highly auspicious."
  book_rationale: "BK-01 explains that an East-facing building admits morning solar rays beneficial for health."

- rule_id: "RULE-BK01-0058"
  title: "Dhwaja Yoni ranking and facing-direction alignment check"
  domain: "ORIENTATION"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "building.breadth_ayadi"
    - "building.facing_direction"
  condition_expression: "yoni = (building.breadth_ayadi * 3) MOD 8; IF yoni == 1 AND building.facing_direction == 'E' THEN IDEAL (BEST_YONI) ELSE IF yoni_direction(yoni) != building.facing_direction THEN DEFECT"
  formula_expression: "yoni_direction = {1:'E', 2:'SE', 3:'S', 4:'SW', 5:'W', 6:'NW', 7:'N', 0:'NE'}"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Dhwaja Yoni (remainder 1, East) is the best auspicious Yoni; building facing must align with the cardinal direction dictated by its auspicious Yoni."
  recommendations:
    allowed_values: ["Dhwaja (1, E)", "Simha (3, S)", "Vrishabha (5, W)", "Gaja (7, N)"]
    forbidden_values: ["yoni_direction != building.facing_direction"]
    remedies: ["Adjust breadth b so Yoni matches the cardinal facing direction (preferring Dhwaja for East)"]
  exceptions: ["NONE"]
  source_page: 50
  citation: "[BK-01 | p.050]"
  verbatim_quote: "The classical texts opine that Dhwaja Yoni is the best of all auspicious Yonis."
  book_rationale: "BK-01 states auspicious Yoni defines correct building orientation and names Dhwaja Yoni as the best."

- rule_id: "RULE-BK01-0064"
  title: "Brahmasthana 9-square definition on 81-pada grid and cleanliness rule"
  domain: "MANDALA"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "mandala.grid_size"
    - "rooms.items[].zone"
    - "brahmasthana.has_dirty_items_or_leftovers"
  condition_expression: "IF mandala.grid_size == 9 THEN brahmasthana_cells = {(r,c) | 3 <= r <= 5 AND 3 <= c <= 5} (9 of 81 cells); IF brahmasthana.has_dirty_items_or_leftovers == true THEN DEFECT"
  formula_expression: "brahmasthana_area_ratio = 9 / 81 = 1 / 9 (0.1111)"
  evaluation:
    status: "DEFECT"
    severity: "CRITICAL"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Central 9 squares of the 9x9 (81-pada) Paramasayika grid form the Brahmasthana; dirty things or leftovers inside harm the owner (Brihat Samhita Ch. LIII, Sl. 66)."
  recommendations:
    allowed_values: ["Clean open central courtyard", "Family deity temple"]
    forbidden_values: ["dirty items", "leftovers"]
    remedies: ["Remove dirty items and leftovers from the central 9 squares"]
  exceptions: ["NONE"]
  source_page: 56
  citation: "[BK-01 | p.056]"
  verbatim_quote: "The central portion called-the Brahmasthana corresponds to the nine squares of the 81 grid plan"
  book_rationale: "BK-01 defines the Brahmasthana as the central 9 squares of the 81-pada grid and warns against polluting it."

- rule_id: "RULE-BK01-0066"
  title: "Marma vulnerable lines and points obstruction prohibition"
  domain: "MANDALA"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "fixtures.heavy_or_structural_points"
    - "plot.polygon_vertices"
  condition_expression: "Compute Nadi (N-S centerline), Vamsa (E-W centerline), Konasutra (longer diagonals across Brahmasthana), and square midpoints; IF any nail, pillar, peg, or heavy object intersects these Marma points/lines THEN DEFECT"
  formula_expression: "Marma = {Nadi (x=C_x), Vamsa (y=C_y), Konasutra (plot diagonals), grid_cell_midpoints}"
  evaluation:
    status: "DEFECT"
    severity: "CRITICAL"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Hurting Marma points or Brahmasthana lines (Nadi, Vamsa, Konasutra) with nails, pillars, pegs, or heavy objects harms corresponding limbs of the owner (Brihat Samhita Ch. LIII, Sl. 58)."
  recommendations:
    allowed_values: ["Keep Marma lines and intersection points clear"]
    forbidden_values: ["nails", "pillars", "pegs", "heavy objects on Marma"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 58
  citation: "[BK-01 | p.058]"
  verbatim_quote: "if these, vulnerable points are 'hurt' by nails, pillars, pegs, heavy objects, the owner will be troubled"
  book_rationale: "BK-01 cites Mayamata and Brihat Samhita prohibiting structural penetrations or heavy loads on Marma lines and points (pp. 057-058)."

- rule_id: "RULE-BK01-0067"
  title: "Foundation pooja and first digging location (North-East)"
  domain: "ORIENTATION"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "construction.pooja_corner"
    - "construction.priest_facing_direction"
  condition_expression: "IF construction.pooja_corner == 'NE' AND construction.priest_facing_direction == 'E' THEN IDEAL ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Guddali / Bhumi pooja and first digging occur in the North-East corner with the purohit facing East."
  recommendations:
    allowed_values: ["pooja_corner == 'NE'", "priest_facing_direction == 'E'"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 59
  citation: "[BK-01 | p.059]"
  verbatim_quote: "the Guddali pooja or Bhumi pooja should be done in the North-east corner of the plot."
  book_rationale: "BK-01 prescribes performing Bhumi pooja and initial digging in the NE corner facing East."

- rule_id: "RULE-BK01-0068"
  title: "Foundation-laying Muhurtha and household eligibility criteria"
  domain: "ORIENTATION"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "calendar.lunar_month"
    - "calendar.nakshatra"
    - "calendar.tithi_number"
    - "calendar.weekday"
    - "calendar.is_adhika_masa"
    - "muhurtha.sun_sign_modality"
    - "muhurtha.lagna_modality"
    - "muhurtha.malefics_in_3_6_11"
    - "muhurtha.benefics_in_kendra_trikona"
    - "muhurtha.eighth_house_vacant_unafflicted"
    - "household.female_in_6th_pregnancy_month"
    - "household.member_seriously_ill"
  condition_expression: "IF lunar_month IN ['CHAITRA','VAISAKHA','SRAVANA','KARTIKA','MAGHA'] AND is_adhika_masa == false AND nakshatra IN ['ROHINI','MRIGASIRA','HASTA','CHITTA','UTTARA','JYESHTA','UTTARASHADA','SRAVANA'] AND (tithi_number IN [1,2,3,5,6,7,10,11,13,15]) AND weekday IN ['WEDNESDAY','THURSDAY','FRIDAY'] AND lagna_modality == 'FIXED' AND sun_sign_modality == 'FIXED' AND malefics_in_3_6_11 == true AND benefics_in_kendra_trikona == true AND eighth_house_vacant_unafflicted == true AND female_in_6th_pregnancy_month == false AND member_seriously_ill == false THEN IDEAL ELSE DEFECT"
  formula_expression: "allowed_tithis = {odd in 1..29 except 9} UNION {2, 6, 10}"
  evaluation:
    status: "CONDITIONAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Enumerates auspicious months, nakshatras, lunar days, weekdays (Wed/Thu/Fri), fixed lagna, planetary house placements, and household exclusions for starting construction (pp. 059-060)."
  recommendations:
    allowed_values: ["Chaitra/Vaisakha/Sravana/Kartika/Magha", "Wed/Thu/Fri", "Fixed Lagna"]
    forbidden_values: ["9th lunar day", "Adhika Masa", "6th month pregnancy", "serious household illness"]
    remedies: ["NONE"]
  exceptions: ["Monday appears in Ayadi Vara Table 10.04 (p.051) but not in Foundation weekdays (p.059) — logged in OQ-024"]
  source_page: 59
  citation: "[BK-01 | p.059]"
  verbatim_quote: "All odd lunar days except the 9th are good. The 2nd, 6th and 1Oth lunar days are also auspicious."
  book_rationale: "BK-01 lists astrological electional criteria and household constraints for starting foundation construction (pp. 059-060)."

- rule_id: "RULE-BK01-0092"
  title: "Keep Paisacha zone free of construction"
  domain: "MANDALA"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "mandala.paisacha_zone_clear"
  condition_expression: "IF mandala.paisacha_zone_clear == true THEN IDEAL ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Classical works prescribe keeping the outer Paisacha zone free; exact width/boundary ring is NOT_SPECIFIED_IN_BK01 text (Fig 15.03, OQ-029)."
  recommendations:
    allowed_values: ["paisacha_zone_clear == true"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 70
  citation: "[BK-01 | p.070]"
  verbatim_quote: "The classical works recommend the paisacha zone to be kept free."
  book_rationale: "BK-01 states classical texts recommend keeping the Paisacha zone (Fig 15.03) clear."

- rule_id: "RULE-BK01-0176"
  title: "No pillar or load in North-East portico corner (cantilever recommended)"
  domain: "MANDALA"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "parking.portico_has_ne_pillar"
    - "parking.portico_touches_compound_wall"
    - "parking.portico_is_cantilever"
  condition_expression: "IF parking.portico_has_ne_pillar == true THEN DEFECT (HIGH); ELSE IF portico_is_cantilever == true AND portico_touches_compound_wall == false THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Avoid placing a pillar or load on the NE corner (Vastu Purusha head / Konasutra); use a slightly lower cantilever roof clear of compound walls (pp. 132-133)."
  recommendations:
    allowed_values: ["cantilever roof lower than main roof", "clear of compound walls"]
    forbidden_values: ["pillar/load at NE corner", "portico roof touching compound wall"]
    remedies: ["Replace NE corner portico pillar with cantilever support clear of compound wall"]
  exceptions: ["NONE"]
  source_page: 133
  citation: "[BK-01 | p.133]"
  verbatim_quote: "a pillar or a load in this corner is better avoided."
  book_rationale: "BK-01 Sec IV Fig D1.07 forbids loading Vastu Purusha's head / Konasutra at the NE corner."

- rule_id: "RULE-BK01-0180"
  title: "Tilted-plot main-door 9-grid projection method (20° example)"
  domain: "ORIENTATION"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.tilt_angle_deg"
    - "building.east_wall_segment"
  condition_expression: "Find midpoint M of tilted East wall; construct true N-S line passing through M; divide projected N-S wall span into 9 equal parts; intersect grid boundary lines for parts 2, 3, and 4 with the tilted East wall to obtain exalted door zone"
  formula_expression: "exalted_segment = intersect(tilted_wall, true_NS_grid_lines[2..4])"
  evaluation:
    status: "FORMULA"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Determines exact main-door placement on sites tilted off the cardinal axes (e.g., 20°) by projecting 9 true-cardinal grid divisions through the wall midpoint (pp. 134-135)."
  recommendations:
    allowed_values: ["Parts 2, 3, 4 projected onto East wall"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 135
  citation: "[BK-01 | p.135]"
  verbatim_quote: "Find out the centre point of the eastern wall on the plan. Tilt the plan to the direction"
  book_rationale: "BK-01 Sec IV Fig D1.10 provides the geometric projection algorithm for main doors on tilted plots."

- rule_id: "RULE-BK01-0189"
  title: "Brahmasthana central 9-of-81 cells kept free of beams and pillars"
  domain: "MANDALA"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "mandala.grid_size"
    - "brahmasthana.has_beams_or_pillars"
    - "brahmasthana.usage"
  condition_expression: "IF mandala.grid_size == 9 AND brahmasthana.has_beams_or_pillars == false AND brahmasthana.usage IN ['OPEN','COURTYARD','LOUNGE'] THEN IDEAL ELSE DEFECT"
  formula_expression: "brahmasthana = central 9 cells of 9x9 (81-cell) grid"
  evaluation:
    status: "DEFECT"
    severity: "CRITICAL"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Divides building area into 81 cells with the central 9 cells as Brahmasthana (usable as a general lounge area) and prohibits beams and pillars inside those central 9 grids."
  recommendations:
    allowed_values: ["OPEN", "COURTYARD", "LOUNGE", "has_beams_or_pillars == false"]
    forbidden_values: ["beams in central 9 grids", "pillars in central 9 grids"]
    remedies: ["NONE"]
  exceptions: ["General lounge seating area permitted in Brahmasthana"]
  source_page: 144
  citation: "[BK-01 | p.144]"
  verbatim_quote: "No beams or pillars should come in the central nine grids."
  book_rationale: "BK-01 Sec V explicitly forbids beams and pillars inside the central 9 of 81 cells of the building."
```

#### BK-02 Rules


#### BK-06 Rules

```yaml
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
```

### 3.3 Entrances, Doors & Windows

```yaml
- rule_id: "RULE-BK01-0078"
  title: "Compound gate 4th-of-9-parts placement formula (Table 14.01)"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "compound_wall.road_side"
    - "compound_wall.gate_segment_index_1_to_9"
    - "compound_wall.gate_reference_corner"
  condition_expression: "IF (road_side=='N' AND gate_reference_corner=='W' AND idx==4) OR (road_side=='W' AND gate_reference_corner=='S' AND idx==4) OR (road_side=='S' AND gate_reference_corner=='E' AND idx==4) OR (road_side=='E' AND gate_reference_corner=='N' AND idx==4) THEN IDEAL ELSE DEFECT"
  formula_expression: "segment_span = [3 * wall_length / 9, 4 * wall_length / 9] measured from reference_corner"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Compound gate belongs in the 4th of 9 equal parts measured from W (North road), S (West road), E (South road), or N (East road)."
  recommendations:
    allowed_values: ["N road: 4th/9 from W", "W road: 4th/9 from S", "S road: 4th/9 from E", "E road: 4th/9 from N"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 66
  citation: "[BK-01 | p.066]"
  verbatim_quote: "North 4th part of nine parts from west West 4th part of nine parts from south"
  book_rationale: "BK-01 Table 14.01 locates the compound gate in the 4th of 9 parts from the specified reference corner."

- rule_id: "RULE-BK01-0094"
  title: "East wall Mahadwara exalted zones (parts 2, 3, 4 of 9)"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "openings.main_door.wall_side"
    - "openings.main_door.segment_index_1_to_9"
  condition_expression: "IF wall_side == 'E' AND segment_index_1_to_9 IN [2, 3, 4] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "2: Parjanya (daughters), 3: Jayanta (financial soundness), 4: Indra/Mahendra (royal favour)"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "On the East wall divided into 9 parts, parts 2 (Parjanya), 3 (Jayanta), and 4 (Indra) are exalted; counting direction from corner relies on visual Fig 16.01 (OQ-031)."
  recommendations:
    allowed_values: ["2 (Parjanya)", "3 (Jayanta)", "4 (Indra)"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 74
  citation: "[BK-01 | p.074]"
  verbatim_quote: "On the east, the second, third and fourth parts which are as- signed to Purjauya, Juyanta and Indra"
  book_rationale: "BK-01 defines East-wall main-door exalted zones as parts 2, 3, and 4 of 9 per Brihat Samhita."

- rule_id: "RULE-BK01-0095"
  title: "Avoid main door in exact middle of building wall"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "openings.main_door.is_centered_on_wall"
  condition_expression: "IF openings.main_door.is_centered_on_wall == true THEN DEFECT ELSE ACCEPTABLE"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Prohibits doors in the middle of a building wall; conflicts with 5th-of-9 part approvals on West and North walls (logged as INTERNAL_CONFLICT OQ-030)."
  recommendations:
    allowed_values: ["is_centered_on_wall == false"]
    forbidden_values: ["is_centered_on_wall == true"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 74
  citation: "[BK-01 | p.074]"
  verbatim_quote: "Avoid doors in the niddle of a building."
  book_rationale: "BK-01 Chapter 16 At-a-glance warns against placing doors in the middle of a building."

- rule_id: "RULE-BK01-0096"
  title: "South wall Mahadwara exalted zone (part 4 of 9)"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "openings.main_door.wall_side"
    - "openings.main_door.segment_index_1_to_9"
  condition_expression: "IF wall_side == 'S' AND segment_index_1_to_9 == 4 THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "4: Brihatakshata (increase of food and children)"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "On the South wall divided into 9 parts, part 4 (Brihatakshata) is exalted for increase of food and children; counting direction logged in OQ-031."
  recommendations:
    allowed_values: ["4 (Brihatakshata)"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 75
  citation: "[BK-01 | p.075]"
  verbatim_quote: "On the South, the fourth part assigned to Brihatakshata is the exalted zone."
  book_rationale: "BK-01 assigns South-wall main door exalted zone strictly to part 4 (Brihatakshata)."

- rule_id: "RULE-BK01-0097"
  title: "West wall Mahadwara exalted zones (parts 4 and 5 of 9)"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "openings.main_door.wall_side"
    - "openings.main_door.segment_index_1_to_9"
  condition_expression: "IF wall_side == 'W' AND segment_index_1_to_9 IN [4, 5] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "4: Kusumadanta (sons/wealth), 5: Varuna (wealth)"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "On the West wall divided into 9 parts, parts 4 (Kusumadanta) and 5 (Varuna) are exalted; part 5 conflict with middle-door prohibition logged in OQ-030 and counting origin in OQ-031."
  recommendations:
    allowed_values: ["4 (Kusumadanta)", "5 (Varuna)"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 75
  citation: "[BK-01 | p.075]"
  verbatim_quote: "On the West, the exalted zones are the fourth and fifth parts corresponding to the Kusumadanta and Varuna"
  book_rationale: "BK-01 designates parts 4 and 5 (Kusumadanta and Varuna) as exalted West-wall main door zones."

- rule_id: "RULE-BK01-0098"
  title: "North wall Mahadwara exalted zones (parts 3, 4, 5 of 9)"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "openings.main_door.wall_side"
    - "openings.main_door.segment_index_1_to_9"
  condition_expression: "IF wall_side == 'N' AND segment_index_1_to_9 IN [3, 4, 5] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "3: Mukhya (wealth/sons), 4: Bhallata (virtues), 5: Soma (children/wealth)"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "On the North wall divided into 9 parts, parts 3 (Mukhya), 4 (Bhallata), and 5 (Soma) are ideal; part 5 conflict logged in OQ-030 and counting origin in OQ-031."
  recommendations:
    allowed_values: ["3 (Mukhya)", "4 (Bhallata)", "5 (Soma)"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 75
  citation: "[BK-01 | p.075]"
  verbatim_quote: "On the North, the third, fourth and fifth parts represented by Mukhya, Bhallata and Soma"
  book_rationale: "BK-01 designates parts 3, 4, and 5 (Mukhya, Bhallata, Soma) as ideal North-wall main door zones."

- rule_id: "RULE-BK01-0099"
  title: "Ideal four-sided main door alignment in the 4th exalted zone"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "openings.doors_all_four_sides_in_4th_zone"
  condition_expression: "IF openings.doors_all_four_sides_in_4th_zone == true THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "4th_zones = {E: Indra/Mahendra, S: Brihatakshata, W: Kusumadanta, N: Bhallata}"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Mayamata and Samarangana Sutradhara recommend placing doors on all four sides in the 4th exalted zone (Indra, Brihatakshata, Kusumadanta, Bhallata)."
  recommendations:
    allowed_values: ["E: Indra (4)", "S: Brihatakshata (4)", "W: Kusumadanta (4)", "N: Bhallata (4)"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 75
  citation: "[BK-01 | p.075]"
  verbatim_quote: "Ideally the main building can have door on all the four sides in the fourth exalted zone."
  book_rationale: "BK-01 cites Mayamata and Samarangana Sutradhara preferring the 4th exalted zone on all four sides."

- rule_id: "RULE-BK01-0100"
  title: "Main door sized as largest door in the building"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "openings.main_door.area"
    - "openings.other_doors_max_area"
  condition_expression: "IF openings.main_door.area >= openings.other_doors_max_area THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "area(main_door) >= MAX(area(d) for d in other_doors)"
  evaluation:
    status: "IDEAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Main door is recommended to be the biggest door in the building."
  recommendations:
    allowed_values: ["area(main_door) >= MAX(area(other_doors))"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 76
  citation: "[BK-01 | p.076]"
  verbatim_quote: "The main door can be the biggest of all doors."
  book_rationale: "BK-01 allows and recommends making the main door the largest of all doors."

- rule_id: "RULE-BK01-0102"
  title: "Main door decorative emblem maximum size (< 1 hasta)"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "openings.main_door.decoration_motif"
    - "openings.main_door.decoration_height_inches"
  condition_expression: "IF decoration_motif IN ['KULADEVATA', 'LAKSHMI_ELEPHANTS', 'COW_AND_CALF', 'OM', 'SWASTIKA'] AND decoration_height_inches < 18 THEN IDEAL ELSE DEFECT"
  formula_expression: "decoration_height < 1 hasta (18 inches)"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Main door emblems (Kuladevata, Lakshmi with elephants, cow and calf, Om, Swastika) are placed at normal vision height and kept smaller than 1 hasta (18 in)."
  recommendations:
    allowed_values: ["KULADEVATA", "LAKSHMI_ELEPHANTS", "COW_AND_CALF", "OM", "SWASTIKA", "height < 18 in"]
    forbidden_values: ["height >= 18 in"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 77
  citation: "[BK-01 | p.077]"
  verbatim_quote: "Kuladevata or the family diety - the image being less than one Hasta (or cubit equal to 18\")"
  book_rationale: "BK-01 prescribes main door sacred motifs sized under 1 hasta (18 inches) at normal vision height."

- rule_id: "RULE-BK01-0103"
  title: "Threshold / sill presence on main and interior doors"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "openings.doors[].has_threshold"
  condition_expression: "IF ALL door.has_threshold == true THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Both main door and other doors are advised to include a sill or threshold."
  recommendations:
    allowed_values: ["has_threshold == true"]
    forbidden_values: ["NONE"]
    remedies: ["Install a threshold/sill on main and interior doors"]
  exceptions: ["NONE"]
  source_page: 77
  citation: "[BK-01 | p.077]"
  verbatim_quote: "advisable to have a sill or threshold not only for the main door but also the"
  book_rationale: "BK-01 advises thresholds on main and interior doors to block insects and regulate ground forces."

- rule_id: "RULE-BK01-0104"
  title: "Maximum five door frames (shakas) limit (Samarangana Sutradhara)"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "openings.main_door.shaka_frame_count"
  condition_expression: "IF openings.main_door.shaka_frame_count <= 5 THEN IDEAL ELSE DEFECT"
  formula_expression: "shaka_frame_count <= 5"
  evaluation:
    status: "DEFECT"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Samarangana Sutradhara prohibits more than 5 shakas (frames) on a door; the 5th horizontal frame (Nandini) forms a top ventilator (pp. 077-078)."
  recommendations:
    allowed_values: ["shaka_frame_count <= 5"]
    forbidden_values: ["shaka_frame_count > 5"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 77
  citation: "[BK-01 | p.077]"
  verbatim_quote: "The Samarangana Sutradhara does not recommend more than five shakas (frames) for a door."
  book_rationale: "BK-01 cites Samarangana Sutradhara capping door frames (shakas) at five."

- rule_id: "RULE-BK01-0105"
  title: "Samarangana Sutradhara prohibition of centered main door"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "openings.main_door.is_centered_on_wall"
  condition_expression: "IF openings.main_door.is_centered_on_wall == true THEN DEFECT ELSE ACCEPTABLE"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "CRITICAL"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Samarangana Sutradhara states a main door in the middle of the house indicates ruin of the family (reinforces RULE-BK01-0095; conflict with W/N 5th part logged in OQ-030)."
  recommendations:
    allowed_values: ["is_centered_on_wall == false"]
    forbidden_values: ["is_centered_on_wall == true"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 78
  citation: "[BK-01 | p.078]"
  verbatim_quote: "which broadly translated means, that a door in the middle indicates ruin of the fumily"
  book_rationale: "BK-01 quotes Samarangana Sutradhara warning against a centered main door."

- rule_id: "RULE-BK01-0106"
  title: "Flight of steps at main door"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "openings.main_door.has_steps"
  condition_expression: "IF openings.main_door.has_steps == true THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "A flight of steps is recommended for the main door (Fig 16.08)."
  recommendations:
    allowed_values: ["has_steps == true"]
    forbidden_values: ["NONE"]
    remedies: ["Provide entrance steps leading to the main door"]
  exceptions: ["NONE"]
  source_page: 79
  citation: "[BK-01 | p.079]"
  verbatim_quote: "A flight of steps is normally recommended for the main door."
  book_rationale: "BK-01 recommends a flight of steps at the main entrance."

- rule_id: "RULE-BK01-0107"
  title: "Two-leaf main door preference and Manasara right-leaf width differential"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "openings.main_door.leaf_count"
    - "openings.main_door.right_leaf_width_angula"
    - "openings.main_door.left_leaf_width_angula"
  condition_expression: "IF leaf_count == 2 AND (right_leaf_width_angula - left_leaf_width_angula) IN [1, 2, 3] THEN IDEAL ELSE IF leaf_count == 1 THEN ACCEPTABLE ELSE CONDITIONAL"
  formula_expression: "diff_angula = right_leaf_width_angula - left_leaf_width_angula IN {1, 2, 3} (0.75 in, 1.5 in, 2.25 in)"
  evaluation:
    status: "IDEAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Two-leaf shutters are preferred (single leaf not prohibited). Under Manasara, the right leaf is wider than the left leaf by 1, 2, or 3 angulas."
  recommendations:
    allowed_values: ["leaf_count == 2", "right_leaf - left_leaf IN [1, 2, 3] angulas", "leaf_count == 1 (permitted)"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["Single-leaf doors are not prohibited by classical texts"]
  source_page: 79
  citation: "[BK-01 | p.079]"
  verbatim_quote: "recommends the right leaf to be wider in breadth and the left leaf less by one, two or three"
  book_rationale: "BK-01 prefers two-leaf doors with the left leaf narrower than the right by 1, 2, or 3 angulas per Manasara."

- rule_id: "RULE-BK01-0110"
  title: "Master bedroom door direction (North or East)"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "openings.master_bedroom_door.wall_side"
  condition_expression: "IF openings.master_bedroom_door.wall_side IN ['N', 'E'] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Master bedroom door should be placed on the North or East wall."
  recommendations:
    allowed_values: ["N", "E"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 83
  citation: "[BK-01 | p.083]"
  verbatim_quote: "Cupboards for clothes can be in the north-west.(3) It is adviseable to have a north or east door"
  book_rationale: "BK-01 advises a North or East door for the master bedroom."

- rule_id: "RULE-BK01-0115"
  title: "Avoid bathroom door on South-West"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "bathrooms.door_zone"
  condition_expression: "IF bathrooms.door_zone == 'SW' THEN DEFECT ELSE ACCEPTABLE"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "A door on the South-West side of the bathroom must be avoided."
  recommendations:
    allowed_values: ["NONE"]
    forbidden_values: ["SW"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 85
  citation: "[BK-01 | p.085]"
  verbatim_quote: "Avoid a door on the south-west of the bathroom."
  book_rationale: "BK-01 explicitly warns against placing a bathroom door in the South-West."

- rule_id: "RULE-BK01-0150"
  title: "Compound gate sub-zone rules by plot facing direction"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.facing_direction"
    - "compound_wall.gate_sub_zone"
  condition_expression: "IF gate_sub_zone IN ['S_OF_SW', 'W_OF_SW', 'N_OF_NW', 'E_OF_SE'] THEN DEFECT (CRITICAL); ELSE IF (facing_direction=='N' AND gate_sub_zone=='N_OF_NE') OR (facing_direction=='E' AND gate_sub_zone=='E_OF_NE') OR (facing_direction=='W' AND gate_sub_zone=='W_OF_NW') OR (facing_direction=='S' AND gate_sub_zone=='S_OF_SE') THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "CRITICAL"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Exalted compound gates: N-facing -> N_OF_NE, E-facing -> E_OF_NE, W-facing -> W_OF_NW, S-facing -> S_OF_SE. Gates in S_OF_SW, W_OF_SW, N_OF_NW, and E_OF_SE are strictly forbidden (E_OF_SE: ill-health/burning problems; S/W_OF_SW: accidents, financial hardships, health setbacks)."
  recommendations:
    allowed_values: ["N facing: N_OF_NE", "E facing: E_OF_NE", "W facing: W_OF_NW", "S facing: S_OF_SE"]
    forbidden_values: ["S_OF_SW", "W_OF_SW", "N_OF_NW", "E_OF_SE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 109
  citation: "[BK-01 | p.109]"
  verbatim_quote: "never have your gates on the south or west of south-west, north of north-west and east of"
  book_rationale: "BK-01 Sec II Ch.19 maps favourable and forbidden compound gate sub-zones by plot facing direction."

- rule_id: "RULE-BK01-0153"
  title: "Interior room door sub-zone rules"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].door_sub_zone"
  condition_expression: "IF door_sub_zone IN ['E_OF_NE','N_OF_NE'] THEN IDEAL ELSE IF door_sub_zone IN ['S_OF_SE','W_OF_NW'] THEN ACCEPTABLE ELSE IF door_sub_zone IN ['S_OF_SW','W_OF_SW','N_OF_NW','E_OF_SE'] THEN DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Interior doors prefer E_OF_NE or N_OF_NE (acceptable: S_OF_SE, W_OF_NW); avoid S_OF_SW, W_OF_SW, N_OF_NW, and E_OF_SE (pp. 113-114)."
  recommendations:
    allowed_values: ["E_OF_NE", "N_OF_NE", "S_OF_SE (fallback)", "W_OF_NW (fallback)"]
    forbidden_values: ["S_OF_SW", "W_OF_SW", "N_OF_NW", "E_OF_SE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 114
  citation: "[BK-01 | p.114]"
  verbatim_quote: "Avoid doors in the south or west of south-west, north of north. west and east of south-east."
  book_rationale: "BK-01 Sec III Ch.1 applies the exalted/forbidden sub-zone grid to interior room doors (pp. 113-114)."

- rule_id: "RULE-BK01-0174"
  title: "Main door modern 8-sub-zone fallback table (Table D1.02)"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "engine_config.main_door_authority"
    - "openings.main_door.sub_zone"
  condition_expression: "IF engine_config.main_door_authority == 'MODERN_8_SUBZONE' THEN IF sub_zone IN ['N_OF_NE','E_OF_NE','S_OF_SE','W_OF_NW'] THEN IDEAL ELSE IF sub_zone IN ['E_OF_SE','W_OF_SW','S_OF_SW','N_OF_NW'] THEN DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Under building constraints, modern scholars accept N_OF_NE, E_OF_NE, S_OF_SE, and W_OF_NW for main doors, and forbid E_OF_SE, W_OF_SW, S_OF_SW, and N_OF_NW."
  recommendations:
    allowed_values: ["N_OF_NE", "E_OF_NE", "S_OF_SE", "W_OF_NW"]
    forbidden_values: ["E_OF_SE", "W_OF_SW", "S_OF_SW", "N_OF_NW"]
    remedies: ["NONE"]
  exceptions: ["Author prefers classical 9-part zones (Ch.16) when site allows"]
  source_page: 132
  citation: "[BK-01 | p.132]"
  verbatim_quote: "Favourable in N-NE E-NE S-SE W-Nw Unfavourable in E-SE w-sw s-sw N-NW"
  book_rationale: "BK-01 Sec IV Table D1.02 provides modern scholars' sub-zone guidelines when classical 9-part door rules are constrained."

- rule_id: "RULE-BK01-0175"
  title: "Viewing window beside main door (instead of peephole)"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "openings.main_door.has_side_viewing_window"
  condition_expression: "IF openings.main_door.has_side_viewing_window == true THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Provide a small viewing window between the main door and the wall to see visitors."
  recommendations:
    allowed_values: ["has_side_viewing_window == true"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 132
  citation: "[BK-01 | p.132]"
  verbatim_quote: "As a rule have a small window between the main door and the wall."
  book_rationale: "BK-01 Sec IV Fig D1.06 recommends a small side window adjacent to the main door."

- rule_id: "RULE-BK01-0177"
  title: "Door swing direction: clockwise / left when standing inside"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "openings.main_door.swing_direction_from_inside"
    - "openings.doors[].swing_direction_from_inside"
  condition_expression: "IF main_door.swing_direction_from_inside == 'LEFT_CLOCKWISE' THEN IDEAL ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Standing inside the house, the main door (and interior doors) must open to the left in the clockwise (pradakshina) direction."
  recommendations:
    allowed_values: ["LEFT_CLOCKWISE"]
    forbidden_values: ["RIGHT_ANTICLOCKWISE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 133
  citation: "[BK-01 | p.133]"
  verbatim_quote: "when you stand inside the house, the main door should open towards your left, in 'the clockwise direction."
  book_rationale: "BK-01 Sec IV Fig D1.08 aligns door opening swing with clockwise pradakshina."

- rule_id: "RULE-BK01-0183"
  title: "Classical verandah typologies: Sarvatobhadra, Nandyavarta, and Vardhamana"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "building.verandah_typology"
    - "openings.door_sides"
  condition_expression: "IF (verandah_typology=='SARVATOBHADRA' AND SET(door_sides)=={'N','E','S','W'}) OR (verandah_typology=='NANDYAVARTA' AND SET(door_sides)=={'N','E','S'}) OR (verandah_typology=='VARDHAMANA' AND 'S' NOT IN door_sides) THEN IDEAL ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Sarvatobhadra has unbroken all-round verandah with 4 doors; Nandyavarta has separate left-to-right verandahs with 3 doors (no West door, see OQ-045 for Fig D 1.11b OCR mismatch); Vardhamana has 3 left-to-right verandahs with no South entrance."
  recommendations:
    allowed_values: ["SARVATOBHADRA: N/E/S/W", "NANDYAVARTA: N/E/S", "VARDHAMANA: no S entrance"]
    forbidden_values: ["NANDYAVARTA: W entrance", "VARDHAMANA: S entrance"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 136
  citation: "[BK-01 | p.136]"
  verbatim_quote: "the classical works recommend an unbroken verandah all round the house provided they have 4 doors"
  book_rationale: "BK-01 Sec IV defines Sarvatobhadra, Nandyavarta, and Vardhamana verandah layouts and permitted entrance sides."

- rule_id: "RULE-BK01-0184"
  title: "Classical verandah typologies: Swastika, Ruchaka, and preference ranking"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "building.verandah_typology"
    - "openings.door_sides"
  condition_expression: "IF (verandah_typology=='SWASTIKA' AND SET(door_sides)=={'E'}) OR (verandah_typology=='RUCHAKA' AND 'N' NOT IN door_sides) THEN IDEAL ELSE DEFECT"
  formula_expression: "rank: {SARVATOBHADRA, NANDYAVARTA, VARDHAMANA} > {SWASTIKA, RUCHAKA}"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Swastika places its entrance in East; Ruchaka allows entrances in all directions except North; Nandyavarta and Vardhamana rank best apart from Sarvatobhadra."
  recommendations:
    allowed_values: ["SWASTIKA: E entrance", "RUCHAKA: E/S/W (no N)"]
    forbidden_values: ["RUCHAKA: N entrance"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 137
  citation: "[BK-01 | p.137]"
  verbatim_quote: "The Nandyavarta and Vardhamana are said to be the best apart from Sarvatobhadra."
  book_rationale: "BK-01 Sec IV completes Swastika and Ruchaka door rules and ranks Sarvatobhadra, Nandyavarta, and Vardhamana highest."

- rule_id: "RULE-BK01-0186"
  title: "Auspicious main entrance mandala squares (Fig D 1.13)"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "openings.main_door.mandala_square"
  condition_expression: "IF openings.main_door.mandala_square IN ['RAKSHASA','PUSHPADANTA','BHALLATA','MAHENDRA'] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Fig D 1.13 lists Rakshasa, Pushpadanta, Bhallata, and Mahendra as auspicious main-entrance squares; exact mapping vs Ch.16 Brihatakshata/Kusumadanta logged in OQ-044."
  recommendations:
    allowed_values: ["RAKSHASA", "PUSHPADANTA", "BHALLATA", "MAHENDRA"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 139
  citation: "[BK-01 | p.139]"
  verbatim_quote: "The main entrance of the house, to be auspicious, should be on the square of Rakshasa, Pushpadanta,"
  book_rationale: "BK-01 Sec IV Fig D 1.13 specifies four auspicious main-entrance squares on the mandala."

- rule_id: "RULE-BK01-0190"
  title: "East-facing plan entry (E grids 3-4 from N) and cross-ventilation exit (N grid 4 from W)"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "openings.main_door.wall_side"
    - "openings.main_door.reference_corner"
    - "openings.main_door.segment_index_1_to_9"
    - "openings.exit_door.wall_side"
    - "openings.exit_door.reference_corner"
    - "openings.exit_door.segment_index_1_to_9"
  condition_expression: "IF main_door.wall_side=='E' AND main_door.reference_corner=='N' AND main_door.segment_index_1_to_9 IN [3,4] AND exit_door.wall_side=='N' AND exit_door.reference_corner=='W' AND exit_door.segment_index_1_to_9==4 THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "E_entry = grids [3,4]/9 from N; N_exit = grid 4/9 from W"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Places East main entry on grids 3 and 4 counted from North side and North cross-ventilation exit door on grid 4 counted from West side (partially clarifies OQ-031 for E and N walls)."
  recommendations:
    allowed_values: ["E main entry: grids 3, 4 from N", "N exit door: grid 4 from W"]
    forbidden_values: ["NONE"]
    remedies: ["Provide cross-ventilation exit door in N grid 4 from W"]
  exceptions: ["NONE"]
  source_page: 144
  citation: "[BK-01 | p.144]"
  verbatim_quote: "The main entry in the east is given on the third and fourth grids from the north side."
  book_rationale: "BK-01 Sec V explicitly fixes counting origin N for the East wall and W for the North wall on the 81-cell plan."

- rule_id: "RULE-BK01-0192"
  title: "East main entry (4th grid from N) with directly opposite West exit door"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "openings.main_door.wall_side"
    - "openings.main_door.reference_corner"
    - "openings.main_door.segment_index_1_to_9"
    - "openings.exit_door.wall_side"
    - "openings.exit_door.directly_opposite_main_door"
  condition_expression: "IF main_door.wall_side=='E' AND main_door.reference_corner=='N' AND main_door.segment_index_1_to_9==4 AND exit_door.wall_side=='W' AND exit_door.directly_opposite_main_door==true THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "E_entry = grid 4/9 from N; W_exit aligned collinearly opposite E_entry"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Places East main entry on the 4th grid counted from North and aligns the West exit door directly opposite for cross ventilation (further confirming E counts from N in OQ-031)."
  recommendations:
    allowed_values: ["E grid 4 from N", "W exit directly opposite entry"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 146
  citation: "[BK-01 | p.146]"
  verbatim_quote: "The main entry in the east falls in the fourth grid from the north side. A corresponding exit door"
  book_rationale: "BK-01 Sec V pairs the East 4th-grid-from-North entry with a directly opposite West cross-ventilation exit."

- rule_id: "RULE-BK01-0199"
  title: "Sample plans citing Kusumadanta on the northern wall (INTERNAL_CONFLICT)"
  domain: "ENTRANCE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "openings.main_door.wall_side"
    - "openings.main_door.mandala_square"
  condition_expression: "IF openings.main_door.wall_side == 'N' AND openings.main_door.mandala_square == 'KUSUMADANTA' THEN FLAG_INTERNAL_CONFLICT('OQ-047')"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Sec V plans on pp.152, 154, and 155 place the North-wall entrance in Kusumadanta, conflicting with Ch.16 p.075 which assigns Kusumadanta to the West wall (Mukhya/Bhallata/Soma on North); logged in OQ-047."
  recommendations:
    allowed_values: ["Ch.16 N wall: Mukhya, Bhallata, Soma"]
    forbidden_values: ["NONE"]
    remedies: ["Resolve Kusumadanta wall assignment via human review (OQ-047)"]
  exceptions: ["Contradicts Ch.16 p.075 (OQ-047)"]
  source_page: 152
  citation: "[BK-01 | p.152]"
  verbatim_quote: "The entrance to the house is on the northern wall in the prescribed zone' viz., Kusumadanta."
  book_rationale: "BK-01 Sec V repeats Kusumadanta for North-wall entries on pp.152, 154, and 155 contrary to Ch.16 p.075."
```

#### BK-02 Rules

```yaml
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


#### BK-06 Rules

```yaml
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
```

### 3.4 Room Placements

```yaml
- rule_id: "RULE-BK01-0065"
  title: "Family deity temple permitted in Brahmasthana (Manasara)"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone"
  condition_expression: "IF room.type == 'FAMILY_DEITY_TEMPLE' AND room.zone == 'CENTER' THEN ACCEPTABLE"
  formula_expression: "NONE"
  evaluation:
    status: "ACCEPTABLE"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Manasara permits constructing the temple of the family deity inside the Brahmasthana."
  recommendations:
    allowed_values: ["CENTER (Brahmasthana)"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 57
  citation: "[BK-01 | p.057]"
  verbatim_quote: "The Manasara categorically states that in the Brahmasthana, the temple of the family.deity can be built."
  book_rationale: "BK-01 cites Manasara explicitly allowing a family deity temple inside the Brahmasthana."

- rule_id: "RULE-BK01-0082"
  title: "Garage placement touching compound wall only (NW or SE)"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone"
    - "rooms.items[].touches_compound_wall"
    - "rooms.items[].touches_main_building"
  condition_expression: "IF room.type == 'GARAGE' THEN IF room.zone IN ['NW', 'SE'] AND room.touches_compound_wall == true AND room.touches_main_building == false THEN IDEAL ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Garage belongs in NW or SE, touching the compound wall and detached from the main building."
  recommendations:
    allowed_values: ["NW", "SE", "touches_compound_wall == true", "touches_main_building == false"]
    forbidden_values: ["touches_main_building == true"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 68
  citation: "[BK-01 | p.068]"
  verbatim_quote: "a garage has to come it can be either in the north-west or in the south-east touching"
  book_rationale: "BK-01 restricts a detached garage to NW or SE touching only the compound wall."

- rule_id: "RULE-BK01-0083"
  title: "North zone room placement: Treasury"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone"
  condition_expression: "IF room.type == 'TREASURY' AND room.zone == 'N' THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "House overview places Treasury in North (Uttara)."
  recommendations:
    allowed_values: ["N"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 69
  citation: "[BK-01 | p.069]"
  verbatim_quote: "consists of a treasury in the North, prayer room in the North-east"
  book_rationale: "BK-01 Chapter 15 places the treasury in the North zone."

- rule_id: "RULE-BK01-0084"
  title: "North-East zone room placement: Prayer (Pooja), Verandah, Portico, no weights"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone"
  condition_expression: "IF room.type IN ['POOJA', 'VERANDAH', 'PORTICO'] AND room.zone == 'NE' THEN IDEAL; IF room.type == 'HEAVY_STORAGE' AND room.zone == 'NE' THEN DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "House overview places Pooja/prayer room, verandah, and portico in NE (Eashanya) and prohibits weights in NE."
  recommendations:
    allowed_values: ["NE: POOJA, VERANDAH, PORTICO"]
    forbidden_values: ["NE: heavy weights"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 69
  citation: "[BK-01 | p.069]"
  verbatim_quote: "prayer room in the North-east, bath, dining in the East"
  book_rationale: "BK-01 Chapter 15 and Fig 15.01 place prayer room, verandah, portico, and no weights in NE."

- rule_id: "RULE-BK01-0085"
  title: "East zone room placement: Bath and Dining"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone"
  condition_expression: "IF room.type IN ['BATHROOM', 'DINING'] AND room.zone == 'E' THEN IDEAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "House overview places Bath and Dining in East (Poorva); fluid storage (ghee/milk) placement near East/Center flagged in OQ-028."
  recommendations:
    allowed_values: ["E: BATHROOM, DINING"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 69
  citation: "[BK-01 | p.069]"
  verbatim_quote: "bath, dining in the East, kitchen in the South-east"
  book_rationale: "BK-01 Chapter 15 places bath and dining rooms in the East zone."

- rule_id: "RULE-BK01-0086"
  title: "South-East zone room placement: Kitchen and Garage"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone"
  condition_expression: "IF room.type IN ['KITCHEN', 'GARAGE'] AND room.zone == 'SE' THEN IDEAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "House overview places Kitchen (and Garage per Fig 15.01 / p.068) in South-East (Agneya)."
  recommendations:
    allowed_values: ["SE: KITCHEN, GARAGE"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 69
  citation: "[BK-01 | p.069]"
  verbatim_quote: "kitchen in the South-east, bedroom, dining in the South"
  book_rationale: "BK-01 Chapter 15 places the kitchen in South-East (Agneya)."

- rule_id: "RULE-BK01-0087"
  title: "South zone room placement: Bedroom and Dining"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone"
  condition_expression: "IF room.type IN ['BEDROOM', 'DINING'] AND room.zone == 'S' THEN IDEAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "House overview places Bedroom and Dining in South (Dakshina)."
  recommendations:
    allowed_values: ["S: BEDROOM, DINING"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 69
  citation: "[BK-01 | p.069]"
  verbatim_quote: "bedroom, dining in the South, master's room, store in the South-west"
  book_rationale: "BK-01 Chapter 15 places bedroom and dining in the South zone."

- rule_id: "RULE-BK01-0088"
  title: "South-West zone room placement: Master Bedroom, Dressing Room, Asset Store"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone"
  condition_expression: "IF room.type IN ['MASTER_BEDROOM', 'DRESSING_ROOM', 'STORE_ASSETS'] AND room.zone == 'SW' THEN IDEAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "House overview places Master Bedroom, Dressing Room, and Store for assets in South-West (Nairutya)."
  recommendations:
    allowed_values: ["SW: MASTER_BEDROOM, DRESSING_ROOM, STORE_ASSETS"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 69
  citation: "[BK-01 | p.069]"
  verbatim_quote: "master's room, store in the South-west, children room in West"
  book_rationale: "BK-01 Chapter 15 and Fig 15.01 place master bedroom, dressing room, and asset store in SW."

- rule_id: "RULE-BK01-0089"
  title: "West zone room placement: Children Room and Study Room"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone"
  condition_expression: "IF room.type IN ['CHILDREN_ROOM', 'STUDY_ROOM'] AND room.zone == 'W' THEN IDEAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "House overview places Children's Room and Study Room in West (Paschima)."
  recommendations:
    allowed_values: ["W: CHILDREN_ROOM, STUDY_ROOM"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 69
  citation: "[BK-01 | p.069]"
  verbatim_quote: "children room in West and granary, toilets, guest rooms in the North west."
  book_rationale: "BK-01 Chapter 15 and Fig 15.01 place children's room and study room in the West zone."

- rule_id: "RULE-BK01-0090"
  title: "North-West zone room placement: Granary, Toilets, Animal Sheds, Garage, Guest Rooms"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone"
  condition_expression: "IF room.type IN ['GRANARY', 'TOILET', 'ANIMAL_SHED', 'GARAGE', 'GUEST_ROOM'] AND room.zone == 'NW' THEN IDEAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "House overview places Granary, Toilets, Animal Sheds, Garage, and Guest Rooms in North-West (Vayuvya)."
  recommendations:
    allowed_values: ["NW: GRANARY, TOILET, ANIMAL_SHED, GARAGE, GUEST_ROOM"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 69
  citation: "[BK-01 | p.069]"
  verbatim_quote: "and granary, toilets, guest rooms in the North west."
  book_rationale: "BK-01 Chapter 15 and Fig 15.01 place granary, toilets, animal sheds, garage, and guest rooms in NW."

- rule_id: "RULE-BK01-0116"
  title: "Children's / study room placement in West or North"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone"
  condition_expression: "IF room.type IN ['CHILDREN_ROOM', 'STUDY_ROOM'] AND room.zone IN ['W', 'N'] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Children's / study rooms belong in the West or North sector of the building."
  recommendations:
    allowed_values: ["W", "N"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 86
  citation: "[BK-01 | p.086]"
  verbatim_quote: "Children's rooms can be in the west or north of the building."
  book_rationale: "BK-01 Sec II Ch.3 expands children's/study room placement to West or North."

- rule_id: "RULE-BK01-0119"
  title: "Guest room in North-West; exclude children in formative years"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone"
    - "rooms.items[].primary_occupant_is_child"
  condition_expression: "IF room.type IN ['GUEST_ROOM', 'NEWLYWEDS_ROOM'] AND room.zone == 'NW' THEN IDEAL; IF room.zone == 'NW' AND room.primary_occupant_is_child == true THEN DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "NW (ruled by Vayu) is ideal for guests and newly-weds; children in their formative years must not occupy NW rooms."
  recommendations:
    allowed_values: ["NW: GUEST_ROOM, NEWLYWEDS_ROOM"]
    forbidden_values: ["NW: primary occupant is child"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 87
  citation: "[BK-01 | p.087]"
  verbatim_quote: "North-west rooms are ideal for guests and newly weds."
  book_rationale: "BK-01 assigns NW (Vayu) to guests and newly-weds and advises keeping young children out of NW rooms."

- rule_id: "RULE-BK01-0121"
  title: "Kitchen placement: South-East ideal, North-West acceptable fallback"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone"
  condition_expression: "IF room.type == 'KITCHEN' THEN IF room.zone == 'SE' THEN IDEAL ELSE IF room.zone == 'NW' THEN ACCEPTABLE ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "CRITICAL"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Kitchen is best in South-East (ruled by Agni); North-West is an acceptable fallback if SE is unavailable, retaining the same internal fixture rules (pp. 088-089)."
  recommendations:
    allowed_values: ["SE (best)", "NW (fallback)"]
    forbidden_values: ["NE", "SW", "N", "E", "S", "W", "CENTER"]
    remedies: ["NONE"]
  exceptions: ["NW permitted when SE kitchen is not feasible"]
  source_page: 88
  citation: "[BK-01 | p.088]"
  verbatim_quote: "South-east portion of the building is the place for your kitchen."
  book_rationale: "BK-01 designates SE (Agni) as best for the kitchen and allows NW as a secondary alternative (pp. 088-089)."

- rule_id: "RULE-BK01-0124"
  title: "Dining room placement paired with kitchen (East or West)"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone"
    - "kitchen.room_zone"
  condition_expression: "IF room.type == 'DINING' THEN IF (kitchen.room_zone == 'SE' AND room.zone == 'E') OR (kitchen.room_zone == 'NW' AND room.zone == 'W') THEN IDEAL ELSE IF room.zone IN ['E', 'W'] THEN ACCEPTABLE ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Dining room belongs in East (paired with SE kitchen) or West (paired with NW kitchen). INTERNAL_CONFLICT with Ch.15 p.069 listing E/S logged in OQ-034."
  recommendations:
    allowed_values: ["E (with SE kitchen)", "W (with NW kitchen)"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["Ch.15 overview (p.069) also cites South for dining (OQ-034)"]
  source_page: 90
  citation: "[BK-01 | p.090]"
  verbatim_quote: "West or East rooms are for the dining hall."
  book_rationale: "BK-01 Sec II Ch.6 assigns dining to East (near SE kitchen) or West (near NW kitchen)."

- rule_id: "RULE-BK01-0128"
  title: "Living room placement (N, E, or NE) and Konasutra wall clearance"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone"
    - "living_room.inner_wall_on_konasutra"
  condition_expression: "IF room.type == 'LIVING_ROOM' AND room.zone IN ['N', 'E', 'NE'] AND living_room.inner_wall_on_konasutra == false THEN IDEAL ELSE IF living_room.inner_wall_on_konasutra == true THEN DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Living room belongs in North, East, or North-East; inner walls must not coincide with Konasutra diagonals."
  recommendations:
    allowed_values: ["N", "E", "NE", "inner_wall_on_konasutra == false"]
    forbidden_values: ["inner_wall_on_konasutra == true"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 92
  citation: "[BK-01 | p.092]"
  verbatim_quote: "These can be the north, east or north-east sector of the build- ing."
  book_rationale: "BK-01 Sec II Ch.7 places the living room in N, E, or NE and forbids placing its inner walls on Konasutras."

- rule_id: "RULE-BK01-0131"
  title: "Prayer (Pooja) room placement and bedroom prohibition"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone"
    - "pooja.inside_bedroom"
    - "pooja.inside_kitchen"
    - "pooja.sub_zone_in_kitchen"
    - "pooja.deity_facing_direction"
    - "plot.is_very_big_plot"
  condition_expression: "IF pooja.inside_bedroom == true THEN DEFECT (CRITICAL); ELSE IF pooja.inside_kitchen == true THEN IF sub_zone_in_kitchen == 'NE' AND deity_facing_direction == 'W' THEN ACCEPTABLE ELSE DEFECT; ELSE IF plot.is_very_big_plot == true AND room.zone == 'CENTER' THEN IDEAL; ELSE IF room.zone IN ['NE', 'E', 'N'] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "CRITICAL"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "NE (or slightly E/N) is best for normal houses; Brahmasthana (CENTER) allowed on very big plots (threshold NOT_SPECIFIED_IN_BK01, OQ-035); fallback in kitchen NE facing W; never inside a bedroom (pp. 094-095)."
  recommendations:
    allowed_values: ["NE (normal)", "CENTER (very big plot)", "Kitchen NE facing W (fallback)"]
    forbidden_values: ["inside bedroom"]
    remedies: ["NONE"]
  exceptions: ["Very big plot permits CENTER Brahmasthana pooja room; space constraint permits NE corner of kitchen facing West"]
  source_page: 95
  citation: "[BK-01 | p.095]"
  verbatim_quote: "Never have the puja room in the bedroom."
  book_rationale: "BK-01 forbids prayer rooms inside bedrooms and defines NE, CENTER (large plots), and kitchen NE fallback (pp. 094-095)."

- rule_id: "RULE-BK01-0135"
  title: "Toilet placement: NW ideal, SE alternate, NE/SW/CENTER forbidden"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone"
    - "toilets.detached_from_main_building"
  condition_expression: "IF room.type == 'TOILET' THEN IF room.zone IN ['NE', 'SW', 'CENTER'] THEN DEFECT (CRITICAL) ELSE IF room.zone == 'NW' THEN IDEAL ELSE IF room.zone == 'SE' THEN ACCEPTABLE ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "CRITICAL"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Toilets belong in NW (preferably detached outside main building); SE is an alternate; NE (Kubera-Indra confluence), SW, and CENTER (Brahmasthana) are strictly prohibited. Attached toilets use NW of room."
  recommendations:
    allowed_values: ["NW (best, detached preferred)", "SE (alternate)", "Attached toilet: NW of room"]
    forbidden_values: ["NE", "SW", "CENTER"]
    remedies: ["NONE"]
  exceptions: ["Inside-building NW toilet permitted under security or space constraints"]
  source_page: 98
  citation: "[BK-01 | p.098]"
  verbatim_quote: "The alternate place is the south-east, but avoid having the toilet either in the north-east or south-west."
  book_rationale: "BK-01 Sec II Ch.10 prescribes NW (or alternate SE) and prohibits toilets in NE, SW, and Brahmasthana."

- rule_id: "RULE-BK01-0138"
  title: "Avoid bedrooms in South-East"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone"
  condition_expression: "IF room.type IN ['BEDROOM', 'MASTER_BEDROOM'] AND room.zone == 'SE' THEN DEFECT ELSE ACCEPTABLE"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "South-East bedrooms must be avoided; when occupied by couples they link to constant quarrels and excessive expenditure."
  recommendations:
    allowed_values: ["NONE"]
    forbidden_values: ["SE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 100
  citation: "[BK-01 | p.100]"
  verbatim_quote: "Avoid bedrooms in the south-east. A south-east bedroom if occupied by couples"
  book_rationale: "BK-01 Sec II Ch.11 warns against South-East bedrooms, especially for couples."

- rule_id: "RULE-BK01-0143"
  title: "Parking portico (N/E only, never NE/SW) and detached garage check"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "parking.portico_zone"
    - "parking.car_facing_direction"
    - "parking.portico_roof_drop_feet"
    - "parking.portico_touches_main_building"
  condition_expression: "IF portico_zone IN ['NE', 'SW'] THEN DEFECT (HIGH); ELSE IF portico_zone IN ['N', 'E'] AND car_facing_direction IN ['N', 'E'] AND portico_roof_drop_feet >= 1 AND portico_roof_drop_feet <= 2 AND portico_touches_main_building == false THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "1.0 <= (main_roof_height - portico_roof_height) <= 2.0 ft"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Parking portico belongs on N or E (never NE or SW), car facing N or E, roof 1-2 ft below main roof, detached from main building; general portico note in OQ-037."
  recommendations:
    allowed_values: ["portico: N or E", "car facing: N or E", "roof drop: 1-2 ft", "detached from main building"]
    forbidden_values: ["parking portico in NE", "garage or portico in SW"]
    remedies: ["NONE"]
  exceptions: ["Ch.15 p.069 permits non-parking portico in NE (OQ-037)"]
  source_page: 102
  citation: "[BK-01 | p.102]"
  verbatim_quote: "used for parking let it be on the north or east of the plot, never in north-east."
  book_rationale: "BK-01 Sec II Ch.13 restricts parking porticos to N or E, forbids NE and SW, and sets 1-2 ft roof drop."

- rule_id: "RULE-BK01-0144"
  title: "Basement / cellar placement, height, and non-residential rule"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "basement.zone"
    - "basement.is_residential_use"
    - "basement.height"
    - "building.ground_floor_height"
  condition_expression: "IF basement.zone == 'SW' OR basement.is_residential_use == true THEN DEFECT (CRITICAL); ELSE IF basement.zone IN ['N', 'E', 'NE'] AND basement.height == building.ground_floor_height THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "basement.height == building.ground_floor_height"
  evaluation:
    status: "CONDITIONAL"
    severity: "CRITICAL"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Basements/cellars belong in N, E, or NE with height equal to ground floor height and are not meant for residing; SW cellars weaken master/eldest son and link to accidents."
  recommendations:
    allowed_values: ["N", "E", "NE", "height == ground_floor_height", "is_residential_use == false"]
    forbidden_values: ["SW", "is_residential_use == true"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 103
  citation: "[BK-01 | p.103]"
  verbatim_quote: "The North, east and north east are ideal for basements. Avoid cellars in the south west."
  book_rationale: "BK-01 Sec II Ch.14 assigns basements to N, E, or NE, forbids SW and residential use, and matches ground-floor height."

- rule_id: "RULE-BK01-0148"
  title: "Verandah (entry room) placement in East or North"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone"
  condition_expression: "IF room.type == 'VERANDAH' AND room.zone IN ['E', 'N'] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "The verandah (first room entered into the structure) belongs in the East or North of the building."
  recommendations:
    allowed_values: ["E", "N"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["Ch.15 overview p.069 also lists NE for verandah"]
  source_page: 107
  citation: "[BK-01 | p.107]"
  verbatim_quote: "This room is preferred in the east or north of the building."
  book_rationale: "BK-01 Sec II Ch.18 places the entry verandah on the East or North side of the building."

- rule_id: "RULE-BK01-0161"
  title: "Apartment selection priority hierarchy (4 ordered criteria)"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "apartment.master_bedroom_zone"
    - "apartment.kitchen_zone"
    - "apartment.entry_sub_zone"
    - "apartment.openings_n_e_gt_s_w"
  condition_expression: "Priority 1: master_bedroom_zone == 'SW'; Priority 2: kitchen_zone IN ['SE','NW']; Priority 3: entry_sub_zone == 'E_OF_NE'; Priority 4: openings_n_e_gt_s_w == true"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "CRITICAL"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Ordered apartment-selection hierarchy: (1) SW Master Bedroom, (2) SE or NW Kitchen, (3) E_OF_NE entry, (4) more openings on N and E."
  recommendations:
    allowed_values: ["1: SW Master Bedroom", "2: SE/NW Kitchen", "3: E_OF_NE Entry", "4: More N+E openings"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 119
  citation: "[BK-01 | p.119]"
  verbatim_quote: "South West Master Bedroom 2. South East or North West Kitchen 3. An East of"
  book_rationale: "BK-01 Sec III Ch.2 establishes an explicit four-step priority order for selecting pre-built apartments."

- rule_id: "RULE-BK01-0171"
  title: "Partial house rental rule: owner retains South-West, avoids retaining North-West"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "occupancy.is_partially_rented"
    - "occupancy.owner_retained_zone"
  condition_expression: "IF is_partially_rented == true THEN IF owner_retained_zone == 'SW' THEN IDEAL ELSE IF owner_retained_zone == 'NW' THEN DEFECT (HIGH) ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "When renting part of a house, the owner must retain SW and rent out the remainder; retaining NW while renting the rest risks bitter owner-tenant relations."
  recommendations:
    allowed_values: ["owner_retained_zone == 'SW'", "rent entire independent house"]
    forbidden_values: ["owner_retained_zone == 'NW'"]
    remedies: ["NONE"]
  exceptions: ["Entire independent house may be rented out as a whole"]
  source_page: 130
  citation: "[BK-01 | p.130]"
  verbatim_quote: "Retain the south-west portion of the house and rent out the rest."
  book_rationale: "BK-01 Sec IV prescribes retaining SW and never retaining only NW when partially renting out a house."

- rule_id: "RULE-BK01-0152"
  title: "Mezzanine floor placement in South or West"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone"
  condition_expression: "IF room.type == 'MEZZANINE' THEN IF room.zone IN ['S', 'W'] THEN IDEAL ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Mezzanine floors must be placed in the South or West sector of the building."
  recommendations:
    allowed_values: ["S", "W"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 113
  citation: "[BK-01 | p.113]"
  verbatim_quote: "Mezzanine floors if reguired should be in the south or west."
  book_rationale: "BK-01 Sec III Ch.1 restricts mezzanine floors to South or West."

- rule_id: "RULE-BK01-0185"
  title: "Summary general room arrangement (Fig D 1.12)"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone"
  condition_expression: "IF (type=='DINING' AND zone=='S') OR (type=='TREASURY' AND zone=='N') OR (type=='KITCHEN' AND zone=='SE') OR (type=='GRANARY' AND zone=='NW') OR (type IN ['POOJA','WELL'] AND zone=='NE') OR (type=='BATH' AND zone=='E') OR (type=='MASTER_BEDROOM' AND zone=='SW') OR (type=='CHILDREN_ROOM' AND zone=='W') OR (type=='HALL' AND zone=='CENTER') THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Fig D 1.12 assigns Central S Dining, Central N Money Store, SE Kitchen, NW Granary, NE Prayer+Well, E Baths, SW Master, W Children, and Center Hall (Dining S vs E/W tracked in OQ-034)."
  recommendations:
    allowed_values: ["S: Dining", "N: Treasury", "SE: Kitchen", "NW: Granary", "NE: Pooja+Well", "E: Bath", "SW: Master", "W: Children", "CENTER: Hall"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["Sec II Ch.6 p.090 assigns Dining to E or W (OQ-034)"]
  source_page: 138
  citation: "[BK-01 | p.138]"
  verbatim_quote: "The central South is for dining; the central North is for stor- ing money; the South-east corner"
  book_rationale: "BK-01 Sec IV Fig D 1.12 presents a consolidated nine-zone room placement diagram."

- rule_id: "RULE-BK01-0194"
  title: "Sample 33 ft x 50 ft plan: NE cellar car parking and NW circular staircase"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "parking.in_cellar_ne"
    - "staircase.zone"
    - "staircase.shape"
  condition_expression: "IF parking.in_cellar_ne == true THEN FLAG_INTERNAL_CONFLICT('OQ-046'); IF staircase.zone == 'NW' AND staircase.shape == 'CIRCULAR' THEN ACCEPTABLE"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Sample 33' x 50' north-road plan places a circular staircase in NW and car parking in the NE cellar below the verandah/living area (conflicts with RULE-BK01-0143 forbidding NE parking portico, logged as OQ-046)."
  recommendations:
    allowed_values: ["NW circular staircase (sample plan)", "NE cellar parking (conflicts with p.102)"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["Contradicts Sec II Ch.13 p.102 parking portico NE prohibition (OQ-046)"]
  source_page: 148
  citation: "[BK-01 | p.148]"
  verbatim_quote: "The car parking is in the cellar in the north-east sector (below the verandah and living)."
  book_rationale: "BK-01 Sec V sample plan places car parking in an NE cellar and a circular stair in NW."

- rule_id: "RULE-BK01-0195"
  title: "Sample 30 ft x 60 ft east-road plan: SE parking, SE internal stair, N_OF_NE sump"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "parking.portico_zone"
    - "staircase.zone"
    - "fixtures.sump.sub_zone"
  condition_expression: "IF parking.portico_zone == 'SE' AND staircase.zone == 'SE' AND fixtures.sump.sub_zone == 'N_OF_NE' THEN ACCEPTABLE ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "ACCEPTABLE"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Sample 30' x 60' east-road plan leaves 1/9th open space all around, places internal staircase and car parking in SE, and locates the sump in N_OF_NE."
  recommendations:
    allowed_values: ["SE parking", "SE internal staircase", "N_OF_NE sump"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 150
  citation: "[BK-01 | p.150]"
  verbatim_quote: "An internal staircase is provided in the south east. The car parking is in the south-east sector."
  book_rationale: "BK-01 Sec V sample plan exemplifies SE internal stair, SE parking, and N_OF_NE sump with 1/9th perimeter setback."

- rule_id: "RULE-BK01-0200"
  title: "Flexible northern room (treasury/study) and South music/dining room"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].zone"
  condition_expression: "IF (type IN ['TREASURY','STUDY_ROOM'] AND zone == 'N') OR (type IN ['MUSIC_ROOM','DINING'] AND zone == 'S') THEN ACCEPTABLE ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "ACCEPTABLE"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Sample 28' x 36' north-road plan pairs a small northern room as treasury or study room and places a dual-use music/dining room on the South side (Dining S vs E/W tracked in OQ-034)."
  recommendations:
    allowed_values: ["N: TREASURY or STUDY_ROOM", "S: MUSIC_ROOM or DINING"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["Sec II Ch.6 p.090 assigns Dining to E or W (OQ-034)"]
  source_page: 154
  citation: "[BK-01 | p.154]"
  verbatim_quote: "On the south you have a music room which'can also be your dining."
  book_rationale: "BK-01 Sec V 28' x 36' plan models dual-use northern treasury/study and southern music/dining rooms."

- rule_id: "RULE-BK01-0201"
  title: "Large 100 ft x 100 ft plot: central Brahmasthana prayer room and zoned layout"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.length"
    - "plot.width"
    - "rooms.items[].type"
    - "rooms.items[].zone"
  condition_expression: "IF (plot.length * plot.width) >= 10000 THEN IF (type=='POOJA' AND zone=='CENTER') AND (type=='MASTER_BEDROOM' AND zone=='SW') AND (type=='STUDY_ROOM' AND zone=='NE') AND (type=='GARAGE' AND zone=='NW') THEN IDEAL"
  formula_expression: "large_plot_example_area = 100 * 100 = 10000 sq.ft; house = 63 * 72 ft (per-side setback >= 1/9)"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Demonstrates the 'very big plot' allowance (100' x 100' = 10,000 sq.ft, exemplifying OQ-035) with prayer room in the central Brahmasthana, SW master, NE study, NW garage with store, and Brahatakshata backyard exit."
  recommendations:
    allowed_values: ["CENTER: Pooja (10,000 sq.ft plot)", "SW: Master", "NE: Study", "NW: Garage+Store", "Brahatakshata backyard exit"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["Central prayer room example uses a 100' x 100' plot (OQ-035)"]
  source_page: 155
  citation: "[BK-01 | p.155]"
  verbatim_quote: "The prayer room is situated in the centre (in the Brahmasthana)."
  book_rationale: "BK-01 Sec V provides the 100' x 100' plan placing the prayer room inside the Brahmasthana."
```

#### BK-02 Rules

```yaml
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
```


#### BK-06 Rules

```yaml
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
```

### 3.5 Colors & Aesthetics

```yaml
- rule_id: "RULE-BK01-0118"
  title: "Green bulb color recommendation in children's / study room"
  domain: "COLOR"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "colors.children_room_bulb_color"
  condition_expression: "IF colors.children_room_bulb_color == 'GREEN' THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "A green bulb is prescribed for the children's/study room; exact wavelength or RGB/hex code is NOT_SPECIFIED_IN_BK01 (OQ-033)."
  recommendations:
    allowed_values: ["GREEN"]
    forbidden_values: ["NONE"]
    remedies: ["Install a green bulb in the children's/study room"]
  exceptions: ["NONE"]
  source_page: 86
  citation: "[BK-01 | p.086]"
  verbatim_quote: "A green bulb will be effective in enhancing the intel- ligence of the child."
  book_rationale: "BK-01 recommends a green bulb in children's rooms to support learning."

- rule_id: "RULE-BK01-0123"
  title: "Kitchen wall color recommendation (soft pink or orange)"
  domain: "COLOR"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "colors.kitchen_wall_color"
  condition_expression: "IF colors.kitchen_wall_color IN ['SOFT_PINK', 'ORANGE'] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Kitchen walls painted soft pink or orange stimulate appetite; exact RGB/hex values are NOT_SPECIFIED_IN_BK01 (OQ-033)."
  recommendations:
    allowed_values: ["SOFT_PINK", "ORANGE"]
    forbidden_values: ["NONE"]
    remedies: ["Paint kitchen walls soft pink or orange"]
  exceptions: ["NONE"]
  source_page: 88
  citation: "[BK-01 | p.088]"
  verbatim_quote: "To stimulate appetite have your kitchen walls painted soft pink or orange."
  book_rationale: "BK-01 prescribes soft pink or orange kitchen walls to stimulate appetite."

- rule_id: "RULE-BK01-0126"
  title: "Dining room wall color recommendation (soft pink, orange, or cream)"
  domain: "COLOR"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "colors.dining_wall_color"
  condition_expression: "IF colors.dining_wall_color IN ['SOFT_PINK', 'ORANGE', 'CREAM'] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Dining room walls painted soft pink, orange, or cream stimulate appetite; exact RGB/hex values are NOT_SPECIFIED_IN_BK01 (OQ-033)."
  recommendations:
    allowed_values: ["SOFT_PINK", "ORANGE", "CREAM"]
    forbidden_values: ["NONE"]
    remedies: ["Paint dining room walls soft pink, orange, or cream"]
  exceptions: ["NONE"]
  source_page: 90
  citation: "[BK-01 | p.090]"
  verbatim_quote: "painting the walls soft pink or orange or cream and by installing a mirror on the east"
  book_rationale: "BK-01 prescribes soft pink, orange, or cream dining-room walls alongside an East/North mirror."

- rule_id: "RULE-BK01-0130"
  title: "Living room color recommendation (white, soft blue, soft green)"
  domain: "COLOR"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "colors.living_room_wall_color"
  condition_expression: "IF colors.living_room_wall_color IN ['WHITE', 'SOFT_BLUE', 'SOFT_GREEN'] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "White, soft blue, and soft green are recommended for living room walls; exact RGB/hex values are NOT_SPECIFIED_IN_BK01 (OQ-033)."
  recommendations:
    allowed_values: ["WHITE", "SOFT_BLUE", "SOFT_GREEN"]
    forbidden_values: ["NONE"]
    remedies: ["Paint living room walls white, soft blue, or soft green"]
  exceptions: ["NONE"]
  source_page: 93
  citation: "[BK-01 | p.093]"
  verbatim_quote: "White, soft blue and soft green are the colours recommended."
  book_rationale: "BK-01 prescribes white, soft blue, and soft green for the living room."

- rule_id: "RULE-BK01-0133"
  title: "Prayer room wall color recommendation (white or soft blue)"
  domain: "COLOR"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "colors.pooja_room_wall_color"
  condition_expression: "IF colors.pooja_room_wall_color IN ['WHITE', 'SOFT_BLUE'] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "White or soft shades of blue are recommended for prayer room walls; exact RGB/hex values are NOT_SPECIFIED_IN_BK01 (OQ-033)."
  recommendations:
    allowed_values: ["WHITE", "SOFT_BLUE"]
    forbidden_values: ["NONE"]
    remedies: ["Paint prayer room walls white or soft blue"]
  exceptions: ["NONE"]
  source_page: 95
  citation: "[BK-01 | p.095]"
  verbatim_quote: "White or soft shades of blue are recommended."
  book_rationale: "BK-01 prescribes white or soft shades of blue for the prayer room."

- rule_id: "RULE-BK01-0137"
  title: "Toilet wall color recommendation (light shades)"
  domain: "COLOR"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "colors.toilet_wall_shade"
  condition_expression: "IF colors.toilet_wall_shade == 'LIGHT' THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Light wall shades are recommended for toilets; exact luminance/RGB threshold is NOT_SPECIFIED_IN_BK01 (OQ-033)."
  recommendations:
    allowed_values: ["LIGHT"]
    forbidden_values: ["NONE"]
    remedies: ["Use light shades for toilet walls"]
  exceptions: ["NONE"]
  source_page: 99
  citation: "[BK-01 | p.099]"
  verbatim_quote: "Let the walls be coloured using light shades to make your stay in the toilet comfortable!"
  book_rationale: "BK-01 recommends light shades for toilet walls."

- rule_id: "RULE-BK01-0140"
  title: "General room color rules (blue sleep bulb/walls, soft green study walls)"
  domain: "COLOR"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "colors.bedroom_bulb_color"
    - "colors.bedroom_wall_color"
    - "colors.study_room_wall_color"
  condition_expression: "IF bedroom_bulb_color=='TRUE_BLUE' AND bedroom_wall_color=='BLUE' AND study_room_wall_color=='SOFT_GREEN' THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Prescribes a true-blue zero-candle night bulb and blue wall hues for master/guest/couple bedrooms, and soft green walls for children's study rooms; exact RGB/hex codes NOT_SPECIFIED_IN_BK01 (OQ-033)."
  recommendations:
    allowed_values: ["bedroom bulb: TRUE_BLUE", "bedroom walls: BLUE", "study walls: SOFT_GREEN"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 100
  citation: "[BK-01 | p.100]"
  verbatim_quote: "Get a good night's sleep by burning a true blue zero candle bulb in your room."
  book_rationale: "BK-01 links blue hues to sleep in bedrooms and soft green walls to concentration in study rooms."
```

#### BK-02 Rules

```yaml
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
```

### 3.6 Fixtures, Water, Fire, Stairs & Furniture

```yaml
- rule_id: "RULE-BK01-0001"
  title: "Southerly water-vein indicator at palm or coconut tree with anthills"
  domain: "WATER_FIRE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "surroundings.tree_type"
    - "surroundings.tree_covered_with_anthills"
  condition_expression: "IF surroundings.tree_type IN ['PALM', 'COCONUT'] AND surroundings.tree_covered_with_anthills == true THEN report southerly water_vein at distance = 6 cubits and depth = 20 cubits from tree"
  formula_expression: "water_vein.direction = 'SOUTH'; water_vein.distance_cubits = 6; water_vein.depth_cubits = 20"
  evaluation:
    status: "CONDITIONAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Indicates a southerly water-vein located 6 cubits from the tree at a depth of 20 cubits (Brihat Samhita stanza 40 cited in BK-01)."
  recommendations:
    allowed_values: ["NONE"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 15
  citation: "[BK-01 | p.015]"
  verbatim_quote: "a southerly water-vein is present at a depth of 20cubits/and at a distance of 6 cubits from the tree."
  book_rationale: "BK-01 cites Brihat Samhita stanza 40 stating that a palm or coconut tree covered with anthills indicates an underground southerly water-vein."

- rule_id: "RULE-BK01-0002"
  title: "Water tank or sump side-length orientation"
  domain: "WATER_FIRE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "fixtures.water_tank.east_side_length"
    - "fixtures.water_tank.west_side_length"
    - "fixtures.water_tank.north_side_length"
    - "fixtures.water_tank.south_side_length"
  condition_expression: "IF fixtures.water_tank.east_side_length > fixtures.water_tank.north_side_length AND fixtures.water_tank.east_side_length > fixtures.water_tank.south_side_length AND fixtures.water_tank.west_side_length > fixtures.water_tank.north_side_length AND fixtures.water_tank.west_side_length > fixtures.water_tank.south_side_length THEN IDEAL ELSE DEFECT"
  formula_expression: "MIN(east_side_length, west_side_length) > MAX(north_side_length, south_side_length)"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Water tanks or sumps satisfy the Brihat Samhita proportion cited in BK-01 when eastern and western sides are longer than southern and northern sides."
  recommendations:
    allowed_values: ["east_side_length > north_side_length", "east_side_length > south_side_length", "west_side_length > north_side_length", "west_side_length > south_side_length"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 15
  citation: "[BK-01 | p.015]"
  verbatim_quote: "recommends water tanks or sumps to have their eastern and western sides longer than the southern and northern sides."
  book_rationale: "BK-01 cites Brihat Samhita recommending water tanks or sumps have longer eastern and western sides than southern and northern sides."

- rule_id: "RULE-BK01-0005"
  title: "Well placement in North, North-East, or East (Mayamata reference)"
  domain: "WATER_FIRE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "fixtures.well.zone"
  condition_expression: "IF fixtures.well.zone IN ['N', 'NE', 'E'] THEN IDEAL ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Mayamata slokas cited in BK-01 prescribe placing wells in the North, North-East, or East zone of the plot."
  recommendations:
    allowed_values: ["N", "NE", "E"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 18
  citation: "[BK-01 | p.018]"
  verbatim_quote: "recommend the placement of wells either in the north, north east or east of the plot."
  book_rationale: "BK-01 cites Mayamata slokas that recommend placing wells in the North, North-East, or East of the plot."

- rule_id: "RULE-BK01-0071"
  title: "Excavate well or sump first; well vs sump selection in N/NE"
  domain: "WATER_FIRE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "fixtures.well.is_first_excavation"
    - "fixtures.well.water_found_in_n_or_ne"
    - "fixtures.well.type"
  condition_expression: "IF fixtures.well.water_found_in_n_or_ne == true THEN recommend 'WELL' ELSE recommend 'SUMP'; AND require fixtures.well.is_first_excavation == true"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Dig a well or sump immediately after site selection and poojas; dig a well only if water is found in N or NE, otherwise construct a sump (preferring N of NE, deep)."
  recommendations:
    allowed_values: ["N_OF_NE", "is_first_excavation == true", "deep well/sump"]
    forbidden_values: ["NONE"]
    remedies: ["Construct a sump in N or NE when groundwater is absent in N/NE"]
  exceptions: ["NONE"]
  source_page: 62
  citation: "[BK-01 | p.062]"
  verbatim_quote: "A well (or sump) should preferubly be placed in the North of North-eust. Deep wells are good."
  book_rationale: "BK-01 prescribes digging the well or sump first in N of NE, choosing a sump when water is unavailable in N or NE."

- rule_id: "RULE-BK01-0072"
  title: "Well or sump must not intersect Marma / energy lines"
  domain: "WATER_FIRE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "fixtures.well.intersects_marma_line"
  condition_expression: "IF fixtures.well.intersects_marma_line == true THEN DEFECT ELSE ACCEPTABLE"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Energy lines (Konasutra / centerlines per Fig 13.02) must not cross a well or sump."
  recommendations:
    allowed_values: ["intersects_marma_line == false"]
    forbidden_values: ["intersects_marma_line == true"]
    remedies: ["Offset well/sump away from diagonal and centerline energy axes"]
  exceptions: ["NONE"]
  source_page: 63
  citation: "[BK-01 | p.063]"
  verbatim_quote: "dig the well or sump in such a man- ner that the energy lines do not cross the well"
  book_rationale: "BK-01 prohibits placing a well or sump across the plot's energy lines (Fig 13.02)."

- rule_id: "RULE-BK01-0073"
  title: "Well / sump sub-zone outcomes (Tables 13.01 / 17.01 and 13.02)"
  domain: "WATER_FIRE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "fixtures.well.sub_zone"
  condition_expression: "IF fixtures.well.sub_zone IN ['E_OF_NE', 'N_OF_NE'] THEN IDEAL ELSE IF fixtures.well.sub_zone IN ['W_OF_NW', 'N_OF_NW', 'S_OF_SW', 'W_OF_SW', 'S_OF_SE', 'E_OF_SE', 'CENTER'] THEN DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "CRITICAL"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "E_OF_NE: good finances/education; N_OF_NE: increase of finances/prosperity; W_OF_NW: moderate finances/poverty/bitterness; N_OF_NW: litigation/finance quarrels; SW: death of eldest/head, financial ruin, quarrels with women; SE: child problems, crumbling finances, fire; CENTER: disintegration of family."
  recommendations:
    allowed_values: ["N_OF_NE", "E_OF_NE"]
    forbidden_values: ["W_OF_NW", "N_OF_NW", "S_OF_SW", "W_OF_SW", "S_OF_SE", "E_OF_SE", "CENTER"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 63
  citation: "[BK-01 | p.063]"
  verbatim_quote: "Well dug East of North of West of North of"
  book_rationale: "BK-01 Tables 13.01 (printed 17.01) and 13.02 (p.064) classify sub-zone placements for wells and sumps."

- rule_id: "RULE-BK01-0074"
  title: "Well placement 8-direction matrix (Brihat Samhita Table 13.03)"
  domain: "WATER_FIRE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "engine_config.well_authority"
    - "fixtures.well.zone"
  condition_expression: "IF engine_config.well_authority == 'BRIHAT_SAMHITA' THEN IF fixtures.well.zone IN ['N', 'NE'] THEN IDEAL ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Brihat Samhita Table 13.03: N (increase of wealth) and NE (prosperity of children) are auspicious; E (loss of children), SE (fire danger), S (fear of enemies), SW (quarrels among women), W (weakness of women), NW (poverty) are defects. Conflicts with Mayamata on E and W (OQ-025)."
  recommendations:
    allowed_values: ["N", "NE"]
    forbidden_values: ["E", "SE", "S", "SW", "W", "NW"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 64
  citation: "[BK-01 | p.064]"
  verbatim_quote: "The Brihat Samhita, however recommends wells or sumps in north and north east only"
  book_rationale: "BK-01 Table 13.03 restricts wells/sumps under Brihat Samhita strictly to North and North-East."

- rule_id: "RULE-BK01-0075"
  title: "Well placement 9-zone matrix (Mayamata Fig 13.03)"
  domain: "WATER_FIRE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "engine_config.well_authority"
    - "fixtures.well.zone"
  condition_expression: "IF engine_config.well_authority == 'MAYAMATA' THEN IF fixtures.well.zone IN ['N', 'NE', 'E', 'W'] THEN IDEAL ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Mayamata Fig 13.03: N (happiness), NE (prosperity), E (wealth), W (success and happiness) are positive; NW (injuries/loss), SE (likely loss of son), S (bad for wife), SW (misfortune/sickness/untold suffering), CENTER (extremely bad). Conflicts with Brihat Samhita on E and W (OQ-025)."
  recommendations:
    allowed_values: ["N", "NE", "E", "W"]
    forbidden_values: ["NW", "SE", "S", "SW", "CENTER"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 65
  citation: "[BK-01 | p.065]"
  verbatim_quote: "NORTH-WEST NORTH NORTH-EAST Injuries, loss Happiness Prosperity"
  book_rationale: "BK-01 reproduces Mayamata Fig 13.03 grading all eight directions and center for well placement."

- rule_id: "RULE-BK01-0076"
  title: "Sump shape and site-proportional sizing"
  domain: "WATER_FIRE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "fixtures.sump.shape"
    - "fixtures.sump.length"
    - "fixtures.sump.breadth"
    - "fixtures.sump.depth"
    - "plot.length"
    - "plot.width"
  condition_expression: "IF fixtures.sump.shape == 'SQUARE' OR (fixtures.sump.length / fixtures.sump.breadth == plot.width / plot.length OR fixtures.sump.length / fixtures.sump.breadth == plot.length / plot.width) THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "Example: plot 40 x 60 -> sump ratio 2:3, depth 2 or 3"
  evaluation:
    status: "CONDITIONAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Sumps should be square and as deep as possible, or proportioned to site dimensions (example 40x60 site -> 2:3 sump with depth 2 or 3); minimum depth threshold is NOT_SPECIFIED_IN_BK01 (OQ-026)."
  recommendations:
    allowed_values: ["SQUARE", "Proportional to plot length:width"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 65
  citation: "[BK-01 | p.065]"
  verbatim_quote: "for a 40' x 60' site have your sumpdug in 2:3 ratio with the depth either 2 or 3"
  book_rationale: "BK-01 recommends wide deep square sumps or sumps scaled proportionally to site dimensions (pp. 064-065)."

- rule_id: "RULE-BK01-0108"
  title: "Master bedroom bed placement and sleeping head direction"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "fixtures.bed.room_type"
    - "fixtures.bed.zone_in_room"
    - "fixtures.bed.touches_wall"
    - "fixtures.bed.head_direction"
  condition_expression: "IF room_type == 'MASTER_BEDROOM' AND zone_in_room == 'SW' AND touches_wall == false AND head_direction == 'S' THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "In the SW master bedroom (occupied by father or eldest son), place the bed toward SW away from walls with head directed South; rock garden optional outside window."
  recommendations:
    allowed_values: ["zone_in_room == 'SW'", "touches_wall == false", "head_direction == 'S'"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 82
  citation: "[BK-01 | p.082]"
  verbatim_quote: "Sleep with your head to the south."
  book_rationale: "BK-01 Ch.1 Section II prescribes sleeping with head South and placing the bed toward SW away from walls."

- rule_id: "RULE-BK01-0109"
  title: "Master bedroom valuables safe (SW opening N) and clothes cupboard (NW)"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "fixtures.safe.zone_in_room"
    - "fixtures.safe.facing_open_direction"
    - "fixtures.wardrobe.zone_in_room"
  condition_expression: "IF fixtures.safe.zone_in_room == 'SW' AND fixtures.safe.facing_open_direction == 'N' AND fixtures.wardrobe.zone_in_room == 'NW' THEN IDEAL ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Master cupboard for valuables/cash/jewellery sits in SW opening North (Kubera region; North room also usable); clothes cupboards sit in NW (pp. 082-083)."
  recommendations:
    allowed_values: ["safe: SW opening N", "alternate valuables room: N", "clothes cupboard: NW"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["North room of the house may also store valuables, property papers, cash, and jewellery"]
  source_page: 82
  citation: "[BK-01 | p.082]"
  verbatim_quote: "Master cupboards to contain valuable documents, cash, jewellery etc. should be in the South-west of the room"
  book_rationale: "BK-01 specifies SW valuables cupboard opening North and NW clothes cupboards (pp. 082-083)."

- rule_id: "RULE-BK01-0111"
  title: "Master bedroom dressing table (E/N) and attached toilet (NW/SE)"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "fixtures.dressing_table.zone_in_room"
    - "rooms.attached_toilet.zone_in_room"
  condition_expression: "IF fixtures.dressing_table.zone_in_room IN ['E', 'N'] AND rooms.attached_toilet.zone_in_room IN ['NW', 'SE'] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Master bedroom dressing table belongs in E or N; attached toilet belongs in NW or SE of the room."
  recommendations:
    allowed_values: ["dressing_table: E or N", "attached_toilet: NW or SE"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 83
  citation: "[BK-01 | p.083]"
  verbatim_quote: "dressing table can be in east or north of the room.(5) If you wish to have"
  book_rationale: "BK-01 places the dressing table in E/N and any attached toilet in NW/SE of the master bedroom."

- rule_id: "RULE-BK01-0112"
  title: "Bathroom East windows and N/E floor slope"
  domain: "SLOPE_LEVEL"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "bathrooms.window_wall"
    - "bathrooms.floor_slope_direction"
  condition_expression: "IF bathrooms.window_wall == 'E' AND bathrooms.floor_slope_direction IN ['N', 'E', 'NE'] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "East-sector bathroom (Aditi block per Manasara) takes windows on the East wall and floor slope toward North and East."
  recommendations:
    allowed_values: ["window_wall: E", "floor_slope_direction: N, E, or NE"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 84
  citation: "[BK-01 | p.084]"
  verbatim_quote: "The slopes within the bathroom can be towards north and east so"
  book_rationale: "BK-01 recommends East privacy windows and N/E floor slopes for the East bathroom."

- rule_id: "RULE-BK01-0113"
  title: "Bathroom geyser / boiler placement in South-East"
  domain: "WATER_FIRE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "bathrooms.geyser_zone"
  condition_expression: "IF bathrooms.geyser_zone == 'SE' THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Place bathroom geyser or water boiler in the South-East corner of the bathroom."
  recommendations:
    allowed_values: ["SE"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 85
  citation: "[BK-01 | p.085]"
  verbatim_quote: "ser or the boiler can be in the South-east of the bathroom."
  book_rationale: "BK-01 places the bathroom geyser or boiler in the South-East."

- rule_id: "RULE-BK01-0114"
  title: "Bathroom interior fixtures (mirrors, taps/shower, tub, washing stone, flooring)"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "bathrooms.mirror_wall"
    - "bathrooms.tap_shower_zone"
    - "bathrooms.drain_direction"
    - "bathrooms.bathtub_side"
    - "bathrooms.bathtub_head_direction"
    - "bathrooms.washing_stone_zone"
    - "bathrooms.floor_material"
  condition_expression: "IF mirror_wall IN ['E','N'] AND tap_shower_zone == 'N' AND drain_direction == 'NE' AND bathtub_side == 'W' AND bathtub_head_direction == 'S' AND washing_stone_zone == 'NW' AND floor_material == 'STONE' THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Mirrors on E/N walls, taps/shower in N draining to NE, bathtub on W with head S, washing stone in NW, and stone flooring for slip resistance."
  recommendations:
    allowed_values: ["mirror: E/N", "taps/shower: N", "drain: NE", "tub: W (head S)", "washing stone: NW", "floor: STONE"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 85
  citation: "[BK-01 | p.085]"
  verbatim_quote: "Taps and shower can be in north so that the water drains to the north-east."
  book_rationale: "BK-01 prescribes exact sub-zone locations for bathroom mirrors, taps, shower drain, bathtub, washing stone, and stone flooring."

- rule_id: "RULE-BK01-0117"
  title: "Children's / study room bed, desk, facing, and door placement"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "children_room.bed_zone"
    - "children_room.bed_touches_wall"
    - "children_room.bed_head_direction"
    - "children_room.desk_zone"
    - "children_room.study_facing_direction"
    - "children_room.door_wall"
  condition_expression: "IF bed_zone == 'SW' AND bed_touches_wall == false AND bed_head_direction == 'W' AND desk_zone IN ['E','N'] AND study_facing_direction == 'E' AND door_wall IN ['E','N'] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Children sleep in SW detached bed with head West; desk on East or North facing East while studying; door on East or North."
  recommendations:
    allowed_values: ["bed: SW detached head W", "desk: E or N", "study facing: E", "door: E or N"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 86
  citation: "[BK-01 | p.086]"
  verbatim_quote: "They can have their desks on the east or north and face east while studying."
  book_rationale: "BK-01 specifies bed, desk, study orientation, and door directions for children's/study rooms."

- rule_id: "RULE-BK01-0120"
  title: "Guest room bed and table placement"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "guest_room.bed_zone"
    - "guest_room.bed_touches_wall"
    - "guest_room.bed_head_direction"
    - "guest_room.table_wall"
  condition_expression: "IF bed_zone == 'SW' AND bed_touches_wall == false AND bed_head_direction == 'S' AND table_wall == 'E' THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "In the guest room, place cot(s) in SW detached from walls with head South and place table on the East wall."
  recommendations:
    allowed_values: ["bed: SW detached head S", "table: E wall"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 87
  citation: "[BK-01 | p.087]"
  verbatim_quote: "cot/s can be in the south-west of the room without touching the walls and with the head"
  book_rationale: "BK-01 specifies detached SW bed (head South) and East-wall table for guest rooms."

- rule_id: "RULE-BK01-0122"
  title: "Kitchen internal layout (stove, sink, platform, openings, storage, mirror)"
  domain: "WATER_FIRE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "kitchen.platform_wall"
    - "kitchen.platform_touches_e_or_s_wall"
    - "kitchen.stove_zone"
    - "kitchen.cook_facing_direction"
    - "kitchen.sink_zone"
    - "kitchen.drinking_water_zone"
    - "kitchen.large_window_wall"
    - "kitchen.small_window_wall"
    - "kitchen.exhaust_fan_wall"
    - "kitchen.door_sub_zone"
    - "kitchen.loft_walls"
    - "kitchen.mirror_wall"
    - "kitchen.cleaning_materials_zone"
    - "kitchen.heavy_grain_stock_zone"
  condition_expression: "IF platform_wall=='E' AND platform_touches_e_or_s_wall==false AND stove_zone=='SE' AND cook_facing_direction=='E' AND sink_zone=='NE' AND drinking_water_zone=='NE' AND large_window_wall=='E' AND small_window_wall=='S' AND exhaust_fan_wall=='E' AND door_sub_zone IN ['N_OF_NE','W_OF_NW'] AND loft_walls SUBSET ['S','W'] AND mirror_wall=='E' AND cleaning_materials_zone=='NW' AND heavy_grain_stock_zone=='SW' THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Prescribes complete kitchen ergonomics: East platform on supports clear of E/S walls, stove SE facing E, sink/drinking water NE, large E & small S windows, exhaust E toward SE, door N_OF_NE or W_OF_NW, lofts S/W, mirror E, brooms NW, heavy stocks SW (pp. 088-089)."
  recommendations:
    allowed_values: ["stove: SE facing E", "sink/water: NE", "door: N_OF_NE or W_OF_NW", "lofts: S/W", "brooms: NW", "heavy stocks: SW"]
    forbidden_values: ["platform touching E/S walls"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 88
  citation: "[BK-01 | p.088]"
  verbatim_quote: "The sink for washing can be in the north-east corner of the kitchen."
  book_rationale: "BK-01 specifies sub-zone placements for every functional fixture inside the kitchen (pp. 088-089)."

- rule_id: "RULE-BK01-0125"
  title: "Dining room table shape, seating, fridge, wash basin, and mirror"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "dining.table_shape"
    - "dining.table_touches_wall"
    - "dining.head_seat_sub_zone"
    - "dining.fridge_zone"
    - "dining.wash_basin_zone"
    - "dining.drain_direction"
    - "dining.mirror_wall"
  condition_expression: "IF table_shape=='RECTANGLE' AND table_touches_wall==false AND head_seat_sub_zone IN ['S_OF_SW','W_OF_SW'] AND fridge_zone=='SE' AND wash_basin_zone IN ['N','E'] AND drain_direction=='NE' AND mirror_wall IN ['E','N'] THEN IDEAL; IF table_shape IN ['OVAL','EGG','IRREGULAR'] THEN DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Rectangular dining table detached from walls (avoid egg/irregular); master/wife/eldest son sits at S_OF_SW or W_OF_SW; fridge SE; wash basin N/E draining NE; mirror E and/or N."
  recommendations:
    allowed_values: ["table: RECTANGLE detached", "head seat: S_OF_SW or W_OF_SW", "fridge: SE", "wash basin: N/E drain NE", "mirror: E/N"]
    forbidden_values: ["EGG", "OVAL", "IRREGULAR table"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 90
  citation: "[BK-01 | p.090]"
  verbatim_quote: "Odd shapes like egg shaped or other irregular shapes are best avoided for dining tables."
  book_rationale: "BK-01 specifies table shape, seating, fridge, wash basin, drainage, and mirror rules for the dining room."

- rule_id: "RULE-BK01-0127"
  title: "Dining room wall paintings theme"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "dining.wall_painting_subjects"
  condition_expression: "IF dining.wall_painting_subjects SUBSET ['RISING_SUN', 'NATURE_CALM'] THEN IDEAL ELSE IF 'WILD_ANIMALS' IN dining.wall_painting_subjects THEN DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Dining room paintings depicting rising Sun and calm nature are favoured; wild-animal imagery is excluded."
  recommendations:
    allowed_values: ["RISING_SUN", "NATURE_CALM"]
    forbidden_values: ["WILD_ANIMALS"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 91
  citation: "[BK-01 | p.091]"
  verbatim_quote: "Wall paintings depicting the rising Sun, and the beauty of nature (without its wild inhabitants)"
  book_rationale: "BK-01 recommends rising Sun and peaceful nature paintings in the dining room without wild animals."

- rule_id: "RULE-BK01-0129"
  title: "Living room door, furniture loads, master seat, mirrors, deity photo, center clearance"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "living_room.door_sub_zone"
    - "living_room.spacious_on_right_at_entry"
    - "living_room.heavy_furniture_zones"
    - "living_room.light_furniture_zones"
    - "living_room.master_seat_zone"
    - "living_room.master_seat_facing"
    - "living_room.mirror_and_scenery_walls"
    - "living_room.heavy_plants_zones"
    - "living_room.deity_photo_zone"
    - "living_room.center_has_heavy_loads"
  condition_expression: "IF door_sub_zone=='E_OF_NE' AND spacious_on_right_at_entry==true AND heavy_furniture_zones SUBSET ['S','W'] AND light_furniture_zones SUBSET ['E','N'] AND master_seat_zone=='SW' AND master_seat_facing IN ['E','N'] AND mirror_and_scenery_walls SUBSET ['N','E'] AND heavy_plants_zones SUBSET ['S','W'] AND deity_photo_zone=='NE' AND center_has_heavy_loads==false THEN IDEAL; IF center_has_heavy_loads==true THEN DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Prescribes E_OF_NE door, space on right on direct entry, heavy items/plants in S/W, light furniture in E/N, master sofa in SW facing E/N, mirrors/scenery on N/E, deity photo in NE, and no loads in center (pp. 092-093)."
  recommendations:
    allowed_values: ["door: E_OF_NE", "heavy furniture/plants: S/W", "light furniture: E/N", "master sofa: SW facing E/N", "mirrors: N/E", "deity photo: NE"]
    forbidden_values: ["heavy loads in center"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 92
  citation: "[BK-01 | p.092]"
  verbatim_quote: "The master can occupy the south-west corner sofa facing either the east or the north."
  book_rationale: "BK-01 specifies living-room seating, load distribution, mirrors, plants, deity picture, and central clearance (pp. 092-093)."

- rule_id: "RULE-BK01-0132"
  title: "Prayer room internal rules (deity wall, pyramid roof, window, cupboards, restricted items)"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "pooja.deity_wall"
    - "pooja.worshipper_facing"
    - "pooja.roof_shape"
    - "pooja.has_east_window_above_deity"
    - "pooja.cupboard_walls"
    - "pooja.has_deceased_photos"
    - "pooja.has_unmaintained_sacred_relics"
    - "pooja.is_clean"
  condition_expression: "IF deity_wall=='E' AND worshipper_facing=='E' AND roof_shape=='PYRAMID' AND has_east_window_above_deity==true AND cupboard_walls SUBSET ['S','W'] AND has_deceased_photos==false AND has_unmaintained_sacred_relics==false AND is_clean==true THEN IDEAL; IF has_deceased_photos==true OR is_clean==false THEN DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Deity on East wall (worshipper facing East), pyramid roof, big East window above deity, cupboards on S/W walls, strict cleanliness, no deceased photos, and omit Srichakra/Saligramas/ancient temple idols unless daily systematic puja is maintained (pp. 094-095)."
  recommendations:
    allowed_values: ["deity: E wall", "worshipper facing: E", "roof: PYRAMID", "window: E above deity", "cupboards: S/W"]
    forbidden_values: ["deceased photos alongside deity", "unclean puja room", "unmaintained Srichakra/Saligramas/ancient temple idols"]
    remedies: ["NONE"]
  exceptions: ["Srichakra, Saligramas, and ancient temple idols permitted only with systematic daily puja"]
  source_page: 95
  citation: "[BK-01 | p.095]"
  verbatim_quote: "All cupboards in the prayer room can be in the south and west walls."
  book_rationale: "BK-01 details prayer room orientation, roof shape, East window, cupboard placement, cleanliness, and prohibited items (pp. 094-095)."

- rule_id: "RULE-BK01-0134"
  title: "Store room / granary internal layout and window sizing"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "store_room.loft_walls"
    - "store_room.oils_dairy_zone"
    - "store_room.heavy_provisions_zone"
    - "store_room.daily_grains_zone"
    - "store_room.north_window_area"
    - "store_room.west_window_area"
  condition_expression: "IF loft_walls SUBSET ['S','W'] AND oils_dairy_zone=='SE' AND heavy_provisions_zone=='SW' AND daily_grains_zone=='NW' AND north_window_area > west_window_area THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "north_window_area > west_window_area > 0"
  evaluation:
    status: "IDEAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "In the NW store room: lofts/attics on S/W, oil/butter/milk in SE, heavy provisions in SW, daily grains in NW, and windows on N and W with N larger than W."
  recommendations:
    allowed_values: ["lofts: S/W", "oil/butter/milk: SE", "heavy provisions: SW", "daily grains: NW", "north_window > west_window"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 97
  citation: "[BK-01 | p.097]"
  verbatim_quote: "Oil, butter, milk, etc. can be kept in the south-east of the room."
  book_rationale: "BK-01 Sec II Ch.9 assigns sub-zones for lofts, oils/dairy, heavy provisions, daily grains, and windows inside the NW store room."

- rule_id: "RULE-BK01-0136"
  title: "Toilet interior fixtures (windows, seat axis, mirrors)"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "toilets.north_window_area"
    - "toilets.west_window_area"
    - "toilets.seat_axis"
    - "toilets.mirror_walls"
  condition_expression: "IF north_window_area > west_window_area AND seat_axis == 'N_S' AND mirror_walls SUBSET ['N','E'] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "north_window_area > west_window_area > 0"
  evaluation:
    status: "IDEAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Larger toilet window on North and smaller on West, toilet seat aligned North-South, and mirrors on North and East walls (pp. 098-099)."
  recommendations:
    allowed_values: ["north_window > west_window", "seat_axis: N_S", "mirror_walls: N/E"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 99
  citation: "[BK-01 | p.099]"
  verbatim_quote: "Toilet seats from north to south are generally approved. Mirrors in the toilet may be on"
  book_rationale: "BK-01 specifies N/W window sizing, N-S seat axis, and N/E mirrors inside toilets (pp. 098-099)."

- rule_id: "RULE-BK01-0139"
  title: "General room bed, door, beam, head direction, and storage rules"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.general.bed_in_center"
    - "rooms.general.door_zone"
    - "rooms.general.sleep_head_direction"
    - "rooms.general.bed_under_beam"
    - "rooms.general.storage_walls"
  condition_expression: "IF bed_in_center==true OR door_zone=='SW' OR sleep_head_direction=='N' OR bed_under_beam==true THEN DEFECT; IF storage_walls SUBSET ['S','W'] THEN IDEAL"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Prohibits beds in room center, room doors in SW, sleeping with head North, and beds under beams; places almirahs/lofts/wardrobes on S and W walls (NW wardrobe tension with p.083 logged in OQ-036)."
  recommendations:
    allowed_values: ["storage_walls: S/W", "sleep_head_direction != 'N'"]
    forbidden_values: ["bed in room center", "SW room door", "head facing N", "bed under beam"]
    remedies: ["Move bed out of center and away from overhead beams; avoid North head direction"]
  exceptions: ["Master bedroom clothes cupboard rule p.083 mentions NW (OQ-036)"]
  source_page: 100
  citation: "[BK-01 | p.100]"
  verbatim_quote: "avoid beds in the centre of the room; avoid a door in the south-west sector of the room;"
  book_rationale: "BK-01 Sec II Ch.11 sets universal room prohibitions and S/W placement for almirahs, lofts, and wardrobes."

- rule_id: "RULE-BK01-0142"
  title: "Septic tank placement in NW detached from compound walls and foundation"
  domain: "WATER_FIRE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "fixtures.septic_tank.zone"
    - "fixtures.septic_tank.touches_compound_wall"
    - "fixtures.septic_tank.touches_foundation"
  condition_expression: "IF zone == 'NW' AND touches_compound_wall == false AND touches_foundation == false THEN IDEAL ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Septic tank belongs in NW (Vayuvya) without touching compound walls or the building foundation."
  recommendations:
    allowed_values: ["NW", "touches_compound_wall == false", "touches_foundation == false"]
    forbidden_values: ["touches_compound_wall == true", "touches_foundation == true"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 102
  citation: "[BK-01 | p.102]"
  verbatim_quote: "The preferred place is north-west or vayuvya. Avoid touch- ing the compound walls or the foundation."
  book_rationale: "BK-01 Sec II Ch.13 specifies NW placement for septic tanks clear of compound walls and foundations."

- rule_id: "RULE-BK01-0159"
  title: "Avoid shared well between two plots (exception: NE of both plots)"
  domain: "WATER_FIRE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "fixtures.well.is_shared_between_plots"
    - "fixtures.well.in_ne_of_both_plots"
  condition_expression: "IF is_shared_between_plots == true THEN IF in_ne_of_both_plots == true THEN CONDITIONAL ELSE DEFECT (MEDIUM) ELSE ACCEPTABLE"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Sharing a well between two houses is discouraged because one plot receives an unfavourable zone; acceptable exception noted in Fig C1.06 when well sits in NE of both plots (pp. 116-117)."
  recommendations:
    allowed_values: ["is_shared_between_plots == false", "in_ne_of_both_plots == true (exception)"]
    forbidden_values: ["shared well outside NE of either plot"]
    remedies: ["NONE"]
  exceptions: ["Shared well situated in NE of both plots (Fig C1.06, p.117)"]
  source_page: 116
  citation: "[BK-01 | p.116]"
  verbatim_quote: "It is not adviseable to share a well between two houses."
  book_rationale: "BK-01 Sec III Ch.1 advises against sharing a well unless it falls in the NE corner of both plots (pp. 116-117)."

- rule_id: "RULE-BK01-0145"
  title: "Staircase rotation, start/end directions, entrance clearance, and under-stair use"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "staircase.start_direction"
    - "staircase.end_direction"
    - "staircase.rotation_direction"
    - "staircase.internal_opposite_entrance"
    - "staircase.external_crosses_main_door"
    - "staircase.under_space_occupied"
  condition_expression: "IF rotation_direction == 'CLOCKWISE' AND start_direction IN ['N', 'E'] AND end_direction IN ['S', 'W'] AND internal_opposite_entrance == false AND external_crosses_main_door == false AND under_space_occupied == false THEN IDEAL ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Staircase starts N or E, turns clockwise only, ends S or W, does not face/cross main entrance, and keeps under-stair space unoccupied (storage/lumber only)."
  recommendations:
    allowed_values: ["start: N or E", "rotation: CLOCKWISE", "end: S or W", "under-stair: LUMBER_STORAGE_ONLY"]
    forbidden_values: ["ANTICLOCKWISE", "opposite main entrance", "crossing main door", "occupied under-stair space"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 104
  citation: "[BK-01 | p.104]"
  verbatim_quote: "step should begin either from the north or east. The turn- ing of the staircase has to be clockwise"
  book_rationale: "BK-01 Sec II Ch.15 fixes clockwise rotation, N/E start, S/W end, entrance clearance, and unoccupied under-stair space."

- rule_id: "RULE-BK01-0146"
  title: "Staircase zone placement (S/W/SW ideal; NE and Brahmasthana forbidden)"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "staircase.zone"
    - "staircase.is_lightweight"
  condition_expression: "IF staircase.zone IN ['NE', 'CENTER'] THEN DEFECT (CRITICAL); ELSE IF staircase.zone IN ['S', 'W', 'SW'] THEN IDEAL ELSE IF staircase.zone IN ['NW', 'SE'] AND staircase.is_lightweight == true THEN ACCEPTABLE ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "CRITICAL"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Staircases belong in S, W, or SW; NE and Brahmasthana (CENTER) are strictly prohibited; mandatory NW or SE stairs must be lightweight."
  recommendations:
    allowed_values: ["S", "W", "SW", "NW/SE (lightweight only)"]
    forbidden_values: ["NE", "CENTER"]
    remedies: ["Keep mandatory NW/SE stairs as light as possible"]
  exceptions: ["Mandatory NW/SE staircases permitted when built lightweight with N/E start, S/W end, clockwise turn"]
  source_page: 104
  citation: "[BK-01 | p.104]"
  verbatim_quote: "Avoid placing the staircase in the centre of the house (in the Brahmasthana)."
  book_rationale: "BK-01 Sec II Ch.15 prefers S/W/SW stairs, bans NE and Brahmasthana, and requires lightweight NW/SE fallbacks."

- rule_id: "RULE-BK01-0149"
  title: "Verandah interior layout (right expanse, mirror, furniture, shoe rack, windows)"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "verandah.expanse_right_gt_left_at_entry"
    - "verandah.mirror_walls"
    - "verandah.furniture_zones"
    - "verandah.shoe_rack_zone"
    - "verandah.large_window_walls"
  condition_expression: "IF expanse_right_gt_left_at_entry==true AND mirror_walls SUBSET ['E','N'] AND furniture_zones SUBSET ['S','W'] AND shoe_rack_zone=='NW' AND large_window_walls SUBSET ['N','E'] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Verandah features more expanse on right than left at entry, mirror on E/N wall, furniture in S/W, shoe rack in NW, and large windows on N/E walls."
  recommendations:
    allowed_values: ["right expanse > left", "mirror: E/N", "furniture: S/W", "shoe rack: NW", "large windows: N/E"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 107
  citation: "[BK-01 | p.107]"
  verbatim_quote: "Let the shoe-rack be in the north-west of the verandah. Have large windows on the north and east"
  book_rationale: "BK-01 Sec II Ch.18 assigns verandah expanse, mirrors, furniture, shoe rack, and large windows."

- rule_id: "RULE-BK01-0155"
  title: "General seating, NE load ban, storage, sleeping head direction by age"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.general.ne_corner_has_loads"
    - "rooms.general.guest_seating_zone"
    - "rooms.general.master_seating_zone"
    - "rooms.general.master_seating_facing"
    - "rooms.general.adult_sleep_head"
    - "rooms.general.child_sleep_head"
  condition_expression: "IF ne_corner_has_loads==true THEN DEFECT (CRITICAL); IF guest_seating_zone=='NW' AND master_seating_zone IN ['S','W'] AND master_seating_facing IN ['N','E'] AND adult_sleep_head=='S' AND child_sleep_head=='W' THEN IDEAL"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "No loads in NE corners; seating/lofts/attics in S/W (light items only if placed elsewhere); guests seated NW; master seated S/W facing N/E; adults sleep head S, children head W (pp. 114-115)."
  recommendations:
    allowed_values: ["guests: NW", "master seat: S/W facing N/E", "adult head: S", "child head: W"]
    forbidden_values: ["loads in NE corners"]
    remedies: ["Move heavy loads out of NE corners of all rooms"]
  exceptions: ["Modern scholars place wardrobes/treasure chests in SW while classical texts place treasury room in N (noted p.114)"]
  source_page: 115
  citation: "[BK-01 | p.115]"
  verbatim_quote: "in them. Never put any loads in the north-east corners of the"
  book_rationale: "BK-01 Sec III Ch.1 consolidates room load, seating, storage, and age-specific sleep orientation rules (pp. 114-115)."

- rule_id: "RULE-BK01-0162"
  title: "Apartment interior strengthening (furniture clearance & wall artwork)"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "apartment.furniture_clears_n_e_and_brahmasthana"
    - "apartment.n_e_wall_art_themes"
    - "apartment.has_negative_wall_art"
  condition_expression: "IF furniture_clears_n_e_and_brahmasthana==true AND has_negative_wall_art==false AND n_e_wall_art_themes SUBSET ['DEPTH_SCENERY','DISTANT_SEAS','DEEP_GARDENS','INFANTS'] THEN IDEAL ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Keep N, E, and Brahmasthana of rooms free of furniture; place serene depth/garden/sea/infant scenery on N/E walls and exclude violence, terror, cruelty, stark poverty, or death scenes."
  recommendations:
    allowed_values: ["furniture clear of N/E/center", "N/E art: depth, distant seas, deep gardens, infants"]
    forbidden_values: ["art depicting violence, terror, cruelty, stark poverty, death"]
    remedies: ["Remove violence/terror/poverty/death artwork and clear furniture from N, E, and center"]
  exceptions: ["NONE"]
  source_page: 120
  citation: "[BK-01 | p.120]"
  verbatim_quote: "Arrange the furniture such that the north and east as well as the Brahmasthana of the rooms are free."
  book_rationale: "BK-01 Sec III Ch.2 prescribes furniture clearance and artwork themes to strengthen apartment interiors."

- rule_id: "RULE-BK01-0170"
  title: "Mirror shape and wall placement (square/rectangular on E and N)"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "fixtures.mirrors[].shape"
    - "fixtures.mirrors[].wall_side"
  condition_expression: "IF mirror.shape IN ['SQUARE', 'RECTANGLE'] AND mirror.wall_side IN ['E', 'N'] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "OCR literal '(l2b)' — likely l = 2b or l <= 2b (logged in OQ-043)"
  evaluation:
    status: "IDEAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Mirrors must be square or rectangular (OCR prints 'l2b', OQ-043) and mounted on East or North walls."
  recommendations:
    allowed_values: ["SQUARE", "RECTANGLE", "wall: E or N"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 129
  citation: "[BK-01 | p.129]"
  verbatim_quote: "Always go in for square or rectangular (l2b) mirrors. They can be hung on east and north walls"
  book_rationale: "BK-01 Sec IV recommends square or rectangular mirrors hung on East and North walls."

- rule_id: "RULE-BK01-0178"
  title: "Master and family seating sub-zones and facing direction"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.general.master_seating_sub_zone"
    - "rooms.general.family_seating_facing"
  condition_expression: "IF master_seating_sub_zone IN ['S_OF_SW', 'W_OF_SW'] AND family_seating_facing IN ['E', 'N'] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Master sits in S_OF_SW or W_OF_SW in living/kitchen/drawing rooms facing E or N; other family members also face E or N."
  recommendations:
    allowed_values: ["master: S_OF_SW or W_OF_SW", "all family facing: E or N"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 134
  citation: "[BK-01 | p.134]"
  verbatim_quote: "Always occupy the south or west of the south-west of any room--living, kitchen or drawing for your seating."
  book_rationale: "BK-01 Sec IV Fig D1.09 specifies S/W of SW master seating and E/N facing for family members."

- rule_id: "RULE-BK01-0179"
  title: "Drawing room artwork and departed-souls photo wall (South)"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "drawing_room.n_e_art_subjects"
    - "drawing_room.has_prohibited_art"
    - "drawing_room.deceased_photos_wall"
  condition_expression: "IF has_prohibited_art==true THEN DEFECT (LOW); IF deceased_photos_wall IN ['S','NONE'] AND n_e_art_subjects SUBSET ['NATURAL_SCENERY','SMILING_CHILDREN'] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Pleasing natural scenery and smiling children belong on N/E walls; photos of departed souls belong on South walls; avoid violence, wild beasts, sickly people, burning forests, or fires."
  recommendations:
    allowed_values: ["N/E: natural scenery, smiling children", "S: departed souls photos"]
    forbidden_values: ["violence", "wild beasts", "sickly people", "burning forests", "fires"]
    remedies: ["Relocate photos of departed souls to South wall and remove violent/fire artwork"]
  exceptions: ["NONE"]
  source_page: 134
  citation: "[BK-01 | p.134]"
  verbatim_quote: "Photos of departed souls can be hung on the south walls."
  book_rationale: "BK-01 Sec IV assigns pleasing art to N/E, deceased family photos to South walls, and bans distressing imagery."

- rule_id: "RULE-BK01-0196"
  title: "Bathrooms and toilets use ventilators instead of windows"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].type"
    - "rooms.items[].has_window"
    - "rooms.items[].has_ventilator"
  condition_expression: "IF room.type IN ['BATH','TOILET'] THEN IF has_window == false AND has_ventilator == true THEN IDEAL ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Plan annotation specifies avoiding windows in bathrooms and toilets and providing ventilators instead for privacy, light, and ventilation (interleaved diagram OCR logged in OQ-048)."
  recommendations:
    allowed_values: ["has_ventilator == true", "has_window == false"]
    forbidden_values: ["windows in bathrooms or toilets"]
    remedies: ["Replace bathroom/toilet windows with high ventilators"]
  exceptions: ["NONE"]
  source_page: 151
  citation: "[BK-01 | p.151]"
  verbatim_quote: "For bathroons Sleep with and toilet avoid D5"
  book_rationale: "BK-01 Sec V p.151 diagram callout advises ventilators rather than windows in bathrooms and toilets (adjacent column OCR interleaving noted in OQ-048)."

- rule_id: "RULE-BK01-0197"
  title: "Detached external staircase running North to South (2 ft 6 in width)"
  domain: "FIXTURE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "staircase.is_external"
    - "staircase.touches_main_building"
    - "staircase.start_direction"
    - "staircase.end_direction"
    - "staircase.width_feet"
  condition_expression: "IF is_external == true THEN IF touches_main_building == false AND start_direction == 'N' AND end_direction == 'S' AND width_feet >= 2.5 THEN ACCEPTABLE ELSE CONDITIONAL"
  formula_expression: "sample_external_stair_width = 2.5 ft (2'6\")"
  evaluation:
    status: "ACCEPTABLE"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Plan annotation places an external detached staircase running upwards N to S without touching the main building, width 2'6\" (interleaved diagram OCR logged in OQ-048)."
  recommendations:
    allowed_values: ["touches_main_building == false", "start: N, end: S", "width: 2.5 ft"]
    forbidden_values: ["external stair touching main building"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 151
  citation: "[BK-01 | p.151]"
  verbatim_quote: "privacy and at from north to the same time? south withou! gcod light and touching the"
  book_rationale: "BK-01 Sec V p.151 diagram callout specifies a detached N-to-S external stair of 2'6\" width (OCR interleaving noted in OQ-048)."

- rule_id: "RULE-BK01-0198"
  title: "Small-plot indoor underground sump exception in N_OF_NE"
  domain: "WATER_FIRE"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.length"
    - "plot.width"
    - "fixtures.sump.sub_zone"
    - "fixtures.sump.is_inside_building"
  condition_expression: "IF (plot.length * plot.width) <= 600 AND fixtures.sump.sub_zone == 'N_OF_NE' AND fixtures.sump.is_inside_building == true THEN ACCEPTABLE ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "ACCEPTABLE"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "On small plots (20' x 30' west-road plan, 600 sq.ft), an underground water sump (4' x 5' shown on p.151) is permitted inside the house in the N_OF_NE sector."
  recommendations:
    allowed_values: ["indoor N_OF_NE sump (small plots <= 600 sq.ft)"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["Applies only when plot dimensions are small (20' x 30' example)"]
  source_page: 152
  citation: "[BK-01 | p.152]"
  verbatim_quote: "a sump (underground) tank is provided in the north of north-east inside the house."
  book_rationale: "BK-01 Sec V allows placing an underground sump inside the N_OF_NE zone on small plots."
```

#### BK-02 Rules


#### BK-06 Rules

```yaml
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
```

### 3.7 Proportions, Units & Ayadi Mathematics

```yaml
- rule_id: "RULE-BK01-0003"
  title: "Manasara architectural units: angula and hasta"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "engine_config.measurement_unit"
    - "dimensions.length_angula"
    - "dimensions.length_hasta"
  condition_expression: "IF engine_config.measurement_unit == 'HASTA' THEN convert_to_angula = dimensions.length_hasta * 24; convert_to_inches_approx = dimensions.length_angula * 0.75"
  formula_expression: "1 hasta = 24 angulas; 1 angula = 0.75 inches (approximate per BK-01)"
  evaluation:
    status: "FORMULA"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Defines architectural unit conversion 1 hasta = 24 angulas and an approximate angula value of 3/4 inch; exact inch/cm factor requires Chapter 9 confirmation."
  recommendations:
    allowed_values: ["HASTA", "ANGULA"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 17
  citation: "[BK-01 | p.017]"
  verbatim_quote: "breadth of a thumb (roughly 3/4 of an inch and hasta (24 angulas) for architectural measure"
  book_rationale: "BK-01 cites Manasara defining angula as thumb breadth (roughly 3/4 inch) and hasta as 24 angulas for architectural measurement."

- rule_id: "RULE-BK01-0016"
  title: "Rectangular plot length-to-width ratio limits"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.length"
    - "plot.width"
  condition_expression: "IF plot.length / plot.width <= 1.25 THEN IDEAL ELSE IF plot.length / plot.width <= 2.0 THEN ACCEPTABLE ELSE DEFECT"
  formula_expression: "ratio = MAX(plot.length, plot.width) / MIN(plot.length, plot.width); max_allowed = 2.0; mayamata_ratio = 1.25"
  evaluation:
    status: "CONDITIONAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Rectangular site length must not exceed 2.0 times width; Mayamata prescribes a ratio of 1:1.25."
  recommendations:
    allowed_values: ["ratio <= 2.0", "ratio == 1.25 (Mayamata)"]
    forbidden_values: ["ratio > 2.0"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 26
  citation: "[BK-01 | p.026]"
  verbatim_quote: "let not the length be more than twice the width. Mayamata, however prescribes a ratio"
  book_rationale: "BK-01 limits rectangular length to at most twice the width and notes Mayamata prescribes a 1:1.25 ratio."

- rule_id: "RULE-BK01-0044"
  title: "Sankhu (gnomon) dimensions and 2-cubit levelled base"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "orientation.sankhu_type"
    - "orientation.sankhu_base_square_side_inches"
  condition_expression: "IF orientation.sankhu_type == 'UTTAMA' THEN height_angula = 24, base_angula = 6, top_angula = 2 ELSE IF orientation.sankhu_type == 'MADHYAMA' THEN height_angula = 18, base_angula = 5, top_angula = 1 ELSE IF orientation.sankhu_type == 'ADHAMA' THEN height_angula = 12, base_angula = 4, top_angula = 0.5; AND base_square_side = 2 cubits = 36 inches"
  formula_expression: "1 cubit = 18 inches; 1 angula = 0.75 inches (verified from 24 angulas = 18 in, 18 angulas = 13.5 in, 5 angulas = 3.75 in)"
  evaluation:
    status: "FORMULA"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Specifies Uttama (24/6/2 angulas), Madhyama (18/5/1 angulas), and Adhama (12/4/0.5 angulas) gnomon geometry on a levelled 2-cubit (36-inch) square."
  recommendations:
    allowed_values: ["UTTAMA", "MADHYAMA", "ADHAMA", "ivory", "sandalwood", "wood"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 39
  citation: "[BK-01 | p.039]"
  verbatim_quote: "Gno- mon or Sankhu is made of ivory, sandalwood or wood. Three types of Sankhu are mentioned:"
  book_rationale: "BK-01 gives classical Mayamata/Manasara gnomon specifications and inch equivalents (1 cubit = 18 in, 1 angula = 0.75 in)."

- rule_id: "RULE-BK01-0049"
  title: "Architectural unit assignment: angula vs hasta"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "dimensions.object_type"
    - "engine_config.measurement_unit"
  condition_expression: "IF dimensions.object_type == 'IDOL' THEN recommended_unit = 'ANGULA' ELSE IF dimensions.object_type IN ['RESIDENTIAL_BUILDING', 'TEMPLE', 'PALACE', 'CONVEYANCE', 'COUCH'] THEN recommended_unit = 'HASTA'"
  formula_expression: "1 hasta = 24 angulas = 18 inches (at 0.75 in/angula)"
  evaluation:
    status: "FORMULA"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Assigns angula for idols and hasta (24 angulas / 18 inches) for residential buildings, temples, palaces, conveyances, and couches."
  recommendations:
    allowed_values: ["IDOL -> ANGULA", "BUILDING/TEMPLE/PALACE -> HASTA"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 44
  citation: "[BK-01 | p.044]"
  verbatim_quote: "the Hasta (24 angulas or 18\") or cubit for measuring the residential buildings, temples and palaces."
  book_rationale: "BK-01 assigns angula to idols and hasta (24 angulas / 18 inches) to buildings and furniture."

- rule_id: "RULE-BK01-0050"
  title: "Manasara linear unit conversion hierarchy (paramaanu to raju)"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "engine_config.measurement_unit"
    - "dimensions.length_value"
  condition_expression: "Apply exact integer ratios: 8 paramaanu = 1 ratha_dhooli; 8 ratha_dhooli = 1 vaalagna; 8 vaalagna = 1 liksha; 8 liksha = 1 yooka; 8 yooka = 1 yava; 8 yava = 1 angula; 12 angula = 1 vitasti; 2 vitasti = 1 kishku (hasta = 24 angula); 25 angula = 1 praajaapatya; 26 angula = 1 dhanurmushti; 4 dhanurmushti = 1 dhanda; 8 dhanda = 1 raju"
  formula_expression: "1 raju = 8 * 4 * 26 angula = 832 angula; at 0.75 in/angula, 1 kishku = 18 in and 1 raju = 624 in = 52 ft"
  evaluation:
    status: "FORMULA"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Defines the complete Manasara traditional measurement ladder from paramaanu to raju (832 angulas / 52 feet)."
  recommendations:
    allowed_values: ["ANGULA", "VITASTI", "KISHKU", "HASTA", "PRAAJAAPATYA", "DHANURMUSHTI", "DHANDA", "RAJU"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 45
  citation: "[BK-01 | p.045]"
  verbatim_quote: "A raju is the standard length of a rope and works out to 26x4x8 angula or 832 angula"
  book_rationale: "BK-01 reproduces Manasara's unit conversion ladder and verifies 1 raju equals 832 angulas (roughly 52 feet)."

- rule_id: "RULE-BK01-0051"
  title: "Mayamata angula standard (3 cm) vs Acharya standard (0.75 in)"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "engine_config.angula_standard"
  condition_expression: "IF engine_config.angula_standard == 'ACHARYA_MANASARA' THEN angula_cm = 1.905 (0.75 in) ELSE IF engine_config.angula_standard == 'MAYAMATA' THEN angula_cm = 3.0"
  formula_expression: "ACHARYA: 1 hasta = 45.72 cm (18 in); MAYAMATA: 1 hasta = 72.0 cm (28.346 in)"
  evaluation:
    status: "CONDITIONAL"
    severity: "CRITICAL"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "BK-01 presents two conflicting angula definitions: 0.75 in (1.905 cm, P.K. Acharya) and 3.0 cm (Mayamata, 8 barley grains side by side). Logged as INTERNAL_CONFLICT OQ-013."
  recommendations:
    allowed_values: ["ACHARYA_MANASARA (0.75 in)", "MAYAMATA (3.0 cm)"]
    forbidden_values: ["NONE"]
    remedies: ["Expose engine_config.angula_standard explicitly so every Ayadi computation declares which angula basis is used"]
  exceptions: ["NONE"]
  source_page: 45
  citation: "[BK-01 | p.045]"
  verbatim_quote: "the yava measurement (8 bar- ley grains placed side by side) works out to 3 cms."
  book_rationale: "BK-01 quotes Mayamata defining 8 barley grains (angula) as 3 cm alongside P.K. Acharya's 3/4-inch angula."

- rule_id: "RULE-BK01-0052"
  title: "Ayadi Aya formula and remainder evaluation (Manasara)"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "building.length_ayadi"
  condition_expression: "aya = (building.length_ayadi * 8) MOD 12; IF aya IN [1, 2] THEN DEFECT ELSE IDEAL"
  formula_expression: "aya = (l * 8) % 12"
  evaluation:
    status: "FORMULA"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Remainders 1 (becomes poor) and 2 (ill health to wife) are unfavourable; remainders 0 and 3..11 indicate positive results (Table 10.01)."
  recommendations:
    allowed_values: ["aya IN [0, 3, 4, 5, 6, 7, 8, 9, 10, 11]"]
    forbidden_values: ["aya IN [1, 2]"]
    remedies: ["Adjust building length l so (l * 8) % 12 is not 1 or 2"]
  exceptions: ["NONE"]
  source_page: 47
  citation: "[BK-01 | p.047]"
  verbatim_quote: "When the length l is multiplied by 8 and then divided by 12, the remainder is known as aya."
  book_rationale: "BK-01 cites Manasara defining Aya as (l * 8) mod 12 with remainders 1 and 2 negative and 0, 3..11 positive (pp. 047-048)."

- rule_id: "RULE-BK01-0053"
  title: "Ayadi Vyaya formula and remainder table (Manasara)"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "building.breadth_ayadi"
  condition_expression: "vyaya = (building.breadth_ayadi * 9) MOD 10; lookup Table 10.02 (0..9)"
  formula_expression: "vyaya = (b * 9) % 10"
  evaluation:
    status: "FORMULA"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Computes Vyaya = (b * 9) % 10 and maps remainders 0..9 per Table 10.02 (remainder 6 indicates problems of the eye; remainder 0 is conducive to happiness)."
  recommendations:
    allowed_values: ["vyaya IN [0, 1, 2, 3, 4, 5, 7, 8, 9]"]
    forbidden_values: ["vyaya == 6"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 48
  citation: "[BK-01 | p.048]"
  verbatim_quote: "When the breadth (b) is multiplied by 9 and is divided by 10, the remainder is known as vyaya."
  book_rationale: "BK-01 cites Manasara defining Vyaya as (b * 9) mod 10 and lists outcomes in Table 10.02."

- rule_id: "RULE-BK01-0054"
  title: "Aya versus Vyaya balance rule"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "building.length_ayadi"
    - "building.breadth_ayadi"
  condition_expression: "IF aya > vyaya THEN IDEAL ELSE IF aya == vyaya THEN ACCEPTABLE ELSE DEFECT"
  formula_expression: "aya = (l * 8) % 12; vyaya = (b * 9) % 10; compare(aya, vyaya)"
  evaluation:
    status: "CONDITIONAL"
    severity: "CRITICAL"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "aya > vyaya yields all-round prosperity (IDEAL); aya == vyaya has no defect (ACCEPTABLE); aya < vyaya is inauspicious (DEFECT)."
  recommendations:
    allowed_values: ["aya > vyaya", "aya == vyaya"]
    forbidden_values: ["aya < vyaya"]
    remedies: ["Alter l or b until aya >= vyaya"]
  exceptions: ["NONE"]
  source_page: 48
  citation: "[BK-01 | p.048]"
  verbatim_quote: "If the aya is greater than the vyaya it is good for all round prosperity."
  book_rationale: "BK-01 prescribes that Aya must exceed Vyaya for prosperity, equals Vyaya with no defect, and must not fall below Vyaya."

- rule_id: "RULE-BK01-0055"
  title: "Ayadi Rksa (Nakshatra) formula and parity rule"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "building.length_ayadi"
  condition_expression: "rksa = (building.length_ayadi * 8) MOD 27; IF rksa MOD 2 == 1 THEN IDEAL ELSE DEFECT"
  formula_expression: "rksa = (l * 8) % 27"
  evaluation:
    status: "FORMULA"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Odd Rksa remainders are auspicious and even remainders are inauspicious; Manasara Ch. LXIV note introduces exception for 2nd, 4th, 9th, and birth star (logged in OQ-018)."
  recommendations:
    allowed_values: ["odd rksa (1, 3, 5, ..., 25)"]
    forbidden_values: ["even rksa (0, 2, 4, ..., 26)"]
    remedies: ["NONE"]
  exceptions: ["Manasara Ch. LXIV also cites 2nd, 4th, 9th, and owner birth star as auspicious (INTERNAL_CONFLICT OQ-018)"]
  source_page: 49
  citation: "[BK-01 | p.049]"
  verbatim_quote: "Multiply the length (l) by 8 and divide by 27: The remainder is called rksa or nakshatra."
  book_rationale: "BK-01 defines Rksa as (l * 8) mod 27 with odd remainders auspicious while noting Manasara Ch. LXIV ambiguity."

- rule_id: "RULE-BK01-0056"
  title: "Ayadi Yoni formula and Table 10.03 orientation mapping (Manasara)"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "building.breadth_ayadi"
  condition_expression: "yoni = (building.breadth_ayadi * 3) MOD 8; IF yoni IN [1, 3, 5, 7] THEN IDEAL ELSE DEFECT"
  formula_expression: "yoni = (b * 3) % 8"
  evaluation:
    status: "FORMULA"
    severity: "CRITICAL"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Maps odd remainders to cardinal auspicious Yonis (1 Dhwaja->E, 3 Simha->S, 5 Vrishabha->W, 7 Gaja->N) and even/0 remainders to bad intercardinal Yonis (2 Dhuma->SE, 4 Shwana->SW, 6 Khara->NW, 0/8 Kaaka->NE)."
  recommendations:
    allowed_values: ["1 (Dhwaja, E)", "3 (Simha, S)", "5 (Vrishabha, W)", "7 (Gaja, N)"]
    forbidden_values: ["2 (Dhuma, SE)", "4 (Shwana, SW)", "6 (Khara, NW)", "0/8 (Kaaka, NE)"]
    remedies: ["If yoni remainder is 0 or even, alter building breadth b"]
  exceptions: ["NONE"]
  source_page: 49
  citation: "[BK-01 | p.049]"
  verbatim_quote: "When the breadth (b) is multiplied by 3 and divided by 8, the remainder is known as yoni."
  book_rationale: "BK-01 defines Manasara Yoni as (b * 3) mod 8 and maps remainders to the 8 directions in Table 10.03 (p.050)."

- rule_id: "RULE-BK01-0057"
  title: "Ayadi Yoni alternative formula (Brihat Samhita)"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "engine_config.ayadi_variant"
    - "building.length_ayadi"
    - "building.breadth_ayadi"
  condition_expression: "IF engine_config.ayadi_variant == 'BRIHAT_SAMHITA' THEN yoni = (building.length_ayadi * building.breadth_ayadi) MOD 8"
  formula_expression: "yoni_brihat = (l * b) % 8"
  evaluation:
    status: "FORMULA"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Provides the Brihat Samhita alternative Yoni calculation (area modulo 8); differs from Manasara (b * 3) % 8 (logged as INTERNAL_CONFLICT OQ-019)."
  recommendations:
    allowed_values: ["MANASARA", "BRIHAT_SAMHITA"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 50
  citation: "[BK-01 | p.050]"
  verbatim_quote: "Brihat Samhita caiculates the yoni in a slightly different manner. The area (length x breadth) is divided by 8."
  book_rationale: "BK-01 notes Brihat Samhita computes Yoni as (length * breadth) mod 8 rather than (breadth * 3) mod 8."

- rule_id: "RULE-BK01-0059"
  title: "Ayadi Vara (solar day) formula and Table 10.04 evaluation"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "building.circumference_or_height_ayadi"
  condition_expression: "vara = (building.circumference_or_height_ayadi * 9) MOD 7; IF vara IN [2, 4, 5, 6] THEN IDEAL ELSE DEFECT"
  formula_expression: "vara = (c * 9) % 7"
  evaluation:
    status: "FORMULA"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Remainders 2 (Monday), 4 (Wednesday), 5 (Thursday), and 6 (Friday) are favourable for beginning construction; 1 (Sunday), 3 (Tuesday), and 0/7 (Saturday) are not favourable. Ambiguity over parameter c (circumference vs thickness vs height) is logged in OQ-021."
  recommendations:
    allowed_values: ["2 (Monday)", "4 (Wednesday)", "5 (Thursday)", "6 (Friday)"]
    forbidden_values: ["1 (Sunday)", "3 (Tuesday)", "0/7 (Saturday)"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 51
  citation: "[BK-01 | p.051]"
  verbatim_quote: "When the circumference is multiplied by nine and then di- vided by seven, the remainder is Vara."
  book_rationale: "BK-01 cites Manasara defining Vara as (c * 9) mod 7 and flags whether c means circumference, thickness, or height."

- rule_id: "RULE-BK01-0060"
  title: "Ayadi Tithi (lunar day) formula and Table 10.05 evaluation"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "building.circumference_or_height_ayadi"
    - "engine_config.tithi_pournima_mode"
  condition_expression: "tithi = (building.circumference_or_height_ayadi * 9) MOD 30; lookup Table 10.05 (favourable: 2, 3, 5, 7, 10, 12, 13; moderate: 6; unfavourable: 1, 4, 8, 9, 11, 14, 15 Amavasya)"
  formula_expression: "tithi = (c * 9) % 30"
  evaluation:
    status: "FORMULA"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Computes Tithi = (c * 9) % 30 to choose lunar day for starting construction; Pournima exception noted on p.052; mapping of remainders 16..29 and 0 logged in OQ-022."
  recommendations:
    allowed_values: ["2 (Dvitiya)", "3 (Tritiya)", "5 (Panchami)", "6 (Sashti, moderate)", "7 (Saptami)", "10 (Dasami)", "12 (Dvadasi)", "13 (Trayodasi)"]
    forbidden_values: ["1 (Prathama)", "4 (Chaturthi)", "8 (Ashtami)", "9 (Navami)", "11 (Ekadasi)", "14 (Chaturdasi)", "15 (Amavasya)"]
    remedies: ["NONE"]
  exceptions: ["Manasara does not consider Pournima (full moon) unfavourable"]
  source_page: 52
  citation: "[BK-01 | p.052]"
  verbatim_quote: "When the circumference is multiplied by 9 and then divided by 30, the remainder is Tithi."
  book_rationale: "BK-01 cites Manasara defining Tithi as (c * 9) mod 30 and tabulates favourable and unfavourable lunar days in Table 10.05."

- rule_id: "RULE-BK01-0061"
  title: "Ayadi calculations apply to the building footprint in hasta (not plot)"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "building.length_ayadi"
    - "building.breadth_ayadi"
    - "engine_config.ayadi_target_entity"
  condition_expression: "IF engine_config.ayadi_target_entity == 'BUILDING' AND input_unit == 'HASTA' THEN VALID ELSE REJECT"
  formula_expression: "Worked example: l = 40 hasta, b = 27 hasta -> Aya = 8, Vyaya = 3, Rksa = 23, Yoni = 1"
  evaluation:
    status: "FORMULA"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Practical worked example confirms Ayadi Shadvarga uses building dimensions (not site dimensions) expressed in hasta (cubits). Example discrepancy h=13 vs 8 logged in OQ-020."
  recommendations:
    allowed_values: ["BUILDING", "HASTA"]
    forbidden_values: ["SITE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 53
  citation: "[BK-01 | p.053]"
  verbatim_quote: "a building (not a site) of length 40 hasta(of cubit), breadth 27 hasta and height 13"
  book_rationale: "BK-01 clarifies through its worked example that Ayadi Shadvarga evaluates building dimensions in hasta rather than site dimensions."

- rule_id: "RULE-BK01-0062"
  title: "Vayas (age of the building) formula"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "building.length_ayadi"
    - "building.breadth_ayadi"
  condition_expression: "vayas_years = ((building.length_ayadi * building.breadth_ayadi) * 27) MOD 100"
  formula_expression: "vayas = ((l * b) * 27) % 100"
  evaluation:
    status: "FORMULA"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Computes Vayas (longevity/age of the building in years) from building area in hasta; worked example (40 * 27) * 27 % 100 = 60 years."
  recommendations:
    allowed_values: ["NONE"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 54
  citation: "[BK-01 | p.054]"
  verbatim_quote: "multiplying the area of the build- ing (l x b) by 27 and dividing by 100 is the Vayas"
  book_rationale: "BK-01 documents the Vayas formula yielding the building's expected age in years from (l * b * 27) mod 100."

- rule_id: "RULE-BK01-0063"
  title: "Priority hierarchy inside Ayadi Shadvarga (four core formulae)"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "ayadi.aya_status"
    - "ayadi.vyaya_status"
    - "ayadi.yoni_status"
    - "ayadi.rksa_status"
  condition_expression: "IF ayadi.aya_status != 'DEFECT' AND ayadi.vyaya_status != 'DEFECT' AND ayadi.yoni_status != 'DEFECT' AND ayadi.rksa_status != 'DEFECT' THEN ACCEPTABLE ELSE DEFECT"
  formula_expression: "core_pass = (aya_pass AND vyaya_pass AND aya_ge_vyaya AND yoni_pass AND rksa_pass)"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Marks Aya, Vyaya, Yoni, and Rksa (Nakshatra) as the four primary proportional checks within Ayadi Shadvarga."
  recommendations:
    allowed_values: ["Pass Aya, Vyaya, Yoni, and Rksa"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 54
  citation: "[BK-01 | p.054]"
  verbatim_quote: "Of all the Shadvarga Aya, Vyaya, Yoni and Nakshatra are extremeiy important."
  book_rationale: "BK-01 designates Aya, Vyaya, Yoni, and Nakshatra as the four core proportions defining structural proportionality."

- rule_id: "RULE-BK01-0081"
  title: "Minimum 1/9 setback between building and compound wall"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "building.setback_length_axis"
    - "building.setback_breadth_axis"
    - "plot.length"
    - "plot.width"
  condition_expression: "IF building.setback_length_axis >= plot.length / 9 AND building.setback_breadth_axis >= plot.width / 9 THEN IDEAL ELSE DEFECT"
  formula_expression: "setback_L >= L / 9; setback_B >= B / 9"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Open space between the building and the compound wall must be at least 1/9 of plot length and 1/9 of plot breadth (Fig 14.02; per-side vs combined ambiguity logged in OQ-027)."
  recommendations:
    allowed_values: ["setback_L >= L/9", "setback_B >= B/9"]
    forbidden_values: ["setback_L < L/9", "setback_B < B/9"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 68
  citation: "[BK-01 | p.068]"
  verbatim_quote: "The space to be left between the building and the compound wall should be atleast 1/9"
  book_rationale: "BK-01 sets a minimum 1/9 length and breadth setback between the building and compound wall (Fig 14.02)."

- rule_id: "RULE-BK01-0101"
  title: "Door height-to-width ratio (Manasara 2:1 vs Brihat Samhita 3:1)"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "openings.main_door.height"
    - "openings.main_door.width"
    - "engine_config.door_ratio_authority"
  condition_expression: "IF engine_config.door_ratio_authority == 'MANASARA' THEN height >= 2 * width ELSE IF engine_config.door_ratio_authority == 'BRIHAT_SAMHITA' THEN height == 3 * width"
  formula_expression: "ratio = height / width; MANASARA: ratio >= 2.0; BRIHAT_SAMHITA: ratio == 3.0"
  evaluation:
    status: "CONDITIONAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Manasara requires door height >= 2x width; Brihat Samhita and Viswakarma Prakasha prescribe 3x width (INTERNAL_CONFLICT OQ-032)."
  recommendations:
    allowed_values: ["MANASARA: height >= 2 * width", "BRIHAT_SAMHITA: height == 3 * width"]
    forbidden_values: ["height < 2 * width"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 76
  citation: "[BK-01 | p.076]"
  verbatim_quote: "height of a door has to be atleast twice its width. Brihat Samhita and Visvakarma Prakasha prescribe"
  book_rationale: "BK-01 cites conflicting door proportion standards between Manasara (at least 2:1) and Brihat Samhita / Viswakarma Prakasha (3:1)."

- rule_id: "RULE-BK01-0154"
  title: "Window count rule (even, non-multiple of 10) and N+E vs S+W opening area"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "openings.window_count"
    - "openings.area_north"
    - "openings.area_east"
    - "openings.area_south"
    - "openings.area_west"
  condition_expression: "IF (window_count MOD 2 == 0 AND window_count MOD 10 != 0) AND ((area_north + area_east) > (area_south + area_west)) THEN IDEAL ELSE DEFECT"
  formula_expression: "(window_count % 2 == 0) AND (window_count % 10 != 0) AND (A_N + A_E > A_S + A_W)"
  evaluation:
    status: "IDEAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Total windows must be even and not end in 0 (excluding multiples of 10 such as 10, 20, 30); combined surface area of North + East openings must exceed South + West openings."
  recommendations:
    allowed_values: ["even window_count not divisible by 10", "A_N + A_E > A_S + A_W"]
    forbidden_values: ["odd window_count", "window_count divisible by 10", "A_N + A_E <= A_S + A_W"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 114
  citation: "[BK-01 | p.114]"
  verbatim_quote: "See that the sur- face area of north+east openings are greater than surface area of south+west openings."
  book_rationale: "BK-01 Sec III Ch.1 mandates even non-decade window counts and larger N+E opening area than S+W."

- rule_id: "RULE-BK01-0158"
  title: "Progressive decrease in ceiling height on upper storeys"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "building.floor_heights_bottom_to_top"
  condition_expression: "IF FOR ALL i: floor_heights_bottom_to_top[i+1] < floor_heights_bottom_to_top[i] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "h_0 > h_1 > h_2 > ... > h_{k-1}"
  evaluation:
    status: "IDEAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Room heights on upper storeys should progressively decrease from lower to higher floors."
  recommendations:
    allowed_values: ["strictly decreasing heights bottom-to-top"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 115
  citation: "[BK-01 | p.115]"
  verbatim_quote: "Height of the rooms in the upper storeys can progressively decrease."
  book_rationale: "BK-01 Sec III Ch.1 states upper-storey room heights may progressively decrease."

- rule_id: "RULE-BK01-0160"
  title: "Multistoreyed building floor-height reduction formulas (Veena vs 1/12th)"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "engine_config.storey_height_formula"
    - "building.floor_heights_bottom_to_top"
  condition_expression: "IF storey_height_formula == 'VEENA_SERIES' THEN h[k] = ((4+k)/(5+k)) * h[k-1] (5/6, 6/7, 7/8, ...); ELSE IF storey_height_formula == 'BRIHAT_MATSYA_1_12' THEN h[k] = (11/12) * h[k-1]"
  formula_expression: "VEENA: h_1 = (5/6)*h_0, h_2 = (6/7)*h_1, h_3 = (7/8)*h_2; BRIHAT_MATSYA: h_k = (11/12)*h_{k-1}"
  evaluation:
    status: "FORMULA"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Two quantitative floor-height decay schedules: Veena series (5/6, 6/7, 7/8) and Brihat Samhita / Matsya Purana (-1/12 per floor). INTERNAL_CONFLICT logged in OQ-041."
  recommendations:
    allowed_values: ["VEENA_SERIES", "BRIHAT_MATSYA_1_12"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 119
  citation: "[BK-01 | p.119]"
  verbatim_quote: "First Floor 5/6 of Ground Floor Second Floor 6/7 of First Floor Third Floor 7/8 of Second Floor"
  book_rationale: "BK-01 Sec III Ch.2 provides both the Veena fractional height schedule and the 1/12th reduction rule from Brihat Samhita and Matsya Purana (pp. 118-119)."

- rule_id: "RULE-BK01-0167"
  title: "Building length-to-breadth 1.25:1 ideal and 2:1 max (Brihat Samhita Table D1.01)"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "building.length"
    - "building.breadth"
  condition_expression: "ratio = building.length / building.breadth; IF ratio == 1.0 OR ABS(ratio - 1.25) <= 0.01 THEN IDEAL ELSE IF ratio <= 2.0 THEN ACCEPTABLE ELSE DEFECT"
  formula_expression: "ideal: L = B OR L = 1.25 * B; max: L <= 2.0 * B (Table D1.01: 18x22.5, 20x25, 25x31.25, 30x37.5, 45x56.25, 50x62.5, 80x100, 100x125 ft)"
  evaluation:
    status: "CONDITIONAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Square (1:1) is best, Brihat Samhita rectangular ideal is 1.25:1 (length = 1.25 * breadth), and building length must not exceed 2 * breadth (pp. 127-128)."
  recommendations:
    allowed_values: ["L == B", "L == 1.25 * B", "L <= 2.0 * B"]
    forbidden_values: ["L > 2.0 * B"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 128
  citation: "[BK-01 | p.128]"
  verbatim_quote: "Brihat Samhita states that the length of a king's dwelling should be greater than its breadth by a quarter."
  book_rationale: "BK-01 Sec IV Table D1.01 sets 1.25:1 ideal building proportions and a strict 2:1 upper limit."

- rule_id: "RULE-BK01-0168"
  title: "Recommended building height equal to breadth (Brihat Samhita)"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "building.height"
    - "building.breadth"
  condition_expression: "IF ABS(building.height - building.breadth) <= 0.01 * building.breadth THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "building.height == building.breadth"
  evaluation:
    status: "IDEAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Brihat Samhita recommends total building height equal to its breadth."
  recommendations:
    allowed_values: ["height == breadth"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 128
  citation: "[BK-01 | p.128]"
  verbatim_quote: "The Brihat Samhita recommends the height to be equal to its breadth."
  book_rationale: "BK-01 Sec IV cites Brihat Samhita setting building height equal to breadth."

- rule_id: "RULE-BK01-0169"
  title: "Ayadi Shadvarga applicability scope (new large buildings vs finished homes)"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "property.construction_status"
    - "property.scale_class"
  condition_expression: "IF construction_status == 'EXISTING_FINISHED' AND scale_class == 'STANDARD_HOME' THEN mark Ayadi OPTIONAL ELSE IF scale_class IN ['MANSION','LARGE_BUNGALOW','PUBLIC_BUILDING'] THEN mark Ayadi REQUIRED"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Retrofitting Ayadi Shadvarga on already-built standard homes is unnecessary; apply Ayadi primarily to mansions, huge bungalows, and public places."
  recommendations:
    allowed_values: ["MANSION", "LARGE_BUNGALOW", "PUBLIC_BUILDING"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["Finished standard homes rely on overall merit > demerit balance (Manasara)"]
  source_page: 129
  citation: "[BK-01 | p.129]"
  verbatim_quote: "I would recommend the application of ayadi shadvarga for man- sions, huge bungalows and public places."
  book_rationale: "BK-01 Sec IV scopes Ayadi Shadvarga checks to mansions, huge bungalows, and public places rather than finished homes."

- rule_id: "RULE-BK01-0181"
  title: "Brick building wall thickness equal to 1/16th of breadth (Brihat Samhita)"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "building.wall_material"
    - "building.wall_thickness"
    - "building.breadth"
  condition_expression: "IF building.wall_material == 'BRICK' THEN IF ABS(building.wall_thickness - (building.breadth / 16.0)) <= 0.05 * (building.breadth / 16.0) THEN IDEAL ELSE CONDITIONAL ELSE IF building.wall_material == 'WOOD' THEN ACCEPTABLE"
  formula_expression: "wall_thickness_brick = building.breadth / 16.0"
  evaluation:
    status: "FORMULA"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Brihat Samhita prescribes brick building wall thickness equal to 1/16th of building breadth; no restriction applies to wooden houses."
  recommendations:
    allowed_values: ["BRICK: wall_thickness = breadth / 16", "WOOD: unrestricted"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["Wooden houses carry no thickness restriction"]
  source_page: 135
  citation: "[BK-01 | p.135]"
  verbatim_quote: "Brihat Samhita categorically mentions that the wall thick- ness should be 1/16th of the breadth of a building"
  book_rationale: "BK-01 Sec IV Fig D1.11 states Brihat Samhita's 1/16th breadth rule for brick wall thickness."

- rule_id: "RULE-BK01-0182"
  title: "Pathway around the house breadth (1/3 of hall breadth) and 4 Brihat Samhita types"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "pathway.type"
    - "pathway.breadth"
    - "living_room.breadth"
  condition_expression: "IF pathway.type IN ['SOSNISA','SAAYAASRAYA','SAAVASTAMBA','SUSTHITA'] AND ABS(pathway.breadth - (living_room.breadth / 3.0)) <= 0.05 * (living_room.breadth / 3.0) THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "pathway.breadth = living_room.breadth / 3.0"
  evaluation:
    status: "FORMULA"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Brihat Samhita prescribes pathway breadth equal to 1/3 of living room (hall) breadth; approves Sosnisa (front), Saayaasraya (behind), Saavastamba (two sides), and Susthita (all four sides)."
  recommendations:
    allowed_values: ["SOSNISA (front)", "SAAYAASRAYA (back)", "SAAVASTAMBA (two sides)", "SUSTHITA (all four sides)", "breadth = hall_breadth / 3"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 136
  citation: "[BK-01 | p.136]"
  verbatim_quote: "a pathway around the house and prescribes its breadth as.equal to one-third of the breadth"
  book_rationale: "BK-01 Sec IV cites Brihat Samhita approving four surrounding pathway layouts sized at one-third of the hall breadth."

- rule_id: "RULE-BK01-0187"
  title: "Cot width-to-length ratio (3:5) and leg height (1 to 1.5 hasta)"
  domain: "PROPORTION_AYADI"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "furniture.cot.width"
    - "furniture.cot.length"
    - "furniture.cot.leg_height_inches"
    - "furniture.cot.legs_straight"
    - "furniture.cot.foot_shape"
  condition_expression: "IF ABS((width / length) - (3.0 / 5.0)) <= 0.02 AND leg_height_inches > 18.0 AND leg_height_inches < 27.0 AND legs_straight == true AND foot_shape IN ['TIGER_FOOT','DEER_FOOT','PLAIN'] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "width / length = 3 / 5; 1 hasta (18 in) < leg_height < 1.5 hasta (27 in)"
  evaluation:
    status: "FORMULA"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Classical cot uses 3:5 width:length (book example: 4 ft wide -> 6.6 ft long, exact 6.667 ft); straight legs exceed 1 hasta (18 in) and stay under 1.5 hasta (27 in), with optional tiger-foot or deer-foot bases."
  recommendations:
    allowed_values: ["width:length = 3:5", "18 in < leg_height < 27 in", "straight legs", "foot_shape: TIGER_FOOT or DEER_FOOT"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["NONE"]
  source_page: 139
  citation: "[BK-01 | p.139]"
  verbatim_quote: "The ratio recommended for a cot is 3:5. Suppose the Width of the cot is 4 ft.,"
  book_rationale: "BK-01 Sec IV prescribes 3:5 cot proportions, 1 to 1.5 hasta straight legs, and tiger/deer-foot bases."
```

#### BK-02 Rules


#### BK-06 Rules

```yaml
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
```

### 3.8 Remedies & Corrections

```yaml
- rule_id: "RULE-BK01-0006"
  title: "Status of pyramids, mirrors, and yantras as non-integral aids"
  domain: "REMEDY"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "remedies.applied_items"
  condition_expression: "IF remedies.applied_items CONTAINS ANY OF ['PYRAMID', 'MIRROR', 'YANTRA'] THEN classify as OPTIONAL_AID (NOT_CORE_VASTU_FIX)"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Pyramids, mirrors, and yantras are classified as non-integral supplementary aids rather than core Vastu Shastra compliance remedies."
  recommendations:
    allowed_values: ["NONE"]
    forbidden_values: ["NONE"]
    remedies: ["Classify pyramids, mirrors, and yantras strictly as optional aids, not substitutes for core Vastu compliance"]
  exceptions: ["NONE"]
  source_page: 19
  citation: "[BK-01 | p.019]"
  verbatim_quote: "Pyramids, mirrors and yantras are not on integral part of Vastu"
  book_rationale: "BK-01 explicitly states that pyramids, mirrors, and yantras are not an integral part of Vastu and serve only as aids."

- rule_id: "RULE-BK01-0021"
  title: "Levelling remedy for North or East elevated plots"
  domain: "REMEDY"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "plot.elevated_side"
    - "plot.already_purchased"
  condition_expression: "IF plot.elevated_side IN ['N', 'E', 'NE'] AND plot.already_purchased == true THEN recommend levelling plot"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "An already-purchased site elevated on the North and/or East is rectified by levelling the plot."
  recommendations:
    allowed_values: ["LEVELLED_PLOT"]
    forbidden_values: ["NONE"]
    remedies: ["Rectify by levelling the plot so North and East are not elevated"]
  exceptions: ["NONE"]
  source_page: 27
  citation: "[BK-01 | p.027]"
  verbatim_quote: "North and/or east elevated has the plot. already been purchased. The plot can be rectified by levelling"
  book_rationale: "BK-01 provides levelling as the corrective measure for already-purchased plots elevated in the North or East."

- rule_id: "RULE-BK01-0041"
  title: "Mitigation for occupied non-NE corner plots"
  domain: "REMEDY"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "plot.is_corner_plot"
    - "plot.corner_direction"
    - "plot.already_occupied"
  condition_expression: "IF plot.is_corner_plot == true AND plot.corner_direction IN ['SE', 'NW', 'SW'] AND plot.already_occupied == true THEN flag REMEDIATION_REQUIRED"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Occupied SE, NW, or SW corner plots can reduce drawbacks by applying Vastu building principles; specific corrective checklist is NOT_SPECIFIED_IN_BK01 at p.038."
  recommendations:
    allowed_values: ["NONE"]
    forbidden_values: ["NONE"]
    remedies: ["Apply building-level Vastu principles to reduce corner-plot drawbacks"]
  exceptions: ["Applies to plots already occupied"]
  source_page: 38
  citation: "[BK-01 | p.038]"
  verbatim_quote: "by proper application of vastu principles to your building, you can minimise/eliminate the drawbacks."
  book_rationale: "BK-01 states drawbacks of non-recommended occupied corner plots are reduced by applying Vastu principles to the building."

- rule_id: "RULE-BK01-0048"
  title: "Pre-construction plot deity offerings (Manasara)"
  domain: "REMEDY"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "site_rituals.plot_deity_offerings_completed"
  condition_expression: "IF site_rituals.plot_deity_offerings_completed == true THEN ACCEPTABLE ELSE DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Offerings to plot deities starting from Brahma bring affluence, peace of mind, harmony, and well-being; omission yields unhappiness."
  recommendations:
    allowed_values: ["plot_deity_offerings_completed == true"]
    forbidden_values: ["NONE"]
    remedies: ["Clean plot, mark deity grid starting from Brahma, and complete offerings before construction"]
  exceptions: ["NONE"]
  source_page: 42
  citation: "[BK-01 | p.042]"
  verbatim_quote: "The Manasara says if the offerings are not made, there will be unhappiness."
  book_rationale: "BK-01 cites Manasara prescribing offerings to the plot deities beginning with Brahma."

- rule_id: "RULE-BK01-0141"
  title: "Agni (South-East corner) appeasement remedy"
  domain: "REMEDY"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "rooms.items[].se_corner_appeasement_item"
  condition_expression: "IF room.se_corner_appeasement_item IN ['WICK_LAMP_UPWARD', 'SPOTLIGHT_UPWARD', 'LANTERN', 'MIRROR_EAST_OF_SE', 'ELECTRICAL_GADGET'] THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Appease Agni in the SE corner of each room with an upward-pointing lamp/spotlight/lantern, a mirror on the eastern corner of SE, or an electrical gadget (TV, VCR, fridge, washing machine, radio)."
  recommendations:
    allowed_values: ["WICK_LAMP_UPWARD", "SPOTLIGHT_UPWARD", "LANTERN", "MIRROR_EAST_OF_SE", "ELECTRICAL_GADGET"]
    forbidden_values: ["NONE"]
    remedies: ["Place upward wick lamp/spotlight, east-of-SE mirror, or electrical appliance in the room SE corner"]
  exceptions: ["NONE"]
  source_page: 101
  citation: "[BK-01 | p.101]"
  verbatim_quote: "pacified by using a wick lamp or a spotlight or an electrical gadget or a mirror."
  book_rationale: "BK-01 Sec II Ch.12 prescribes lamps, spotlights, east-of-SE mirrors, or electrical gadgets to pacify Agni in SE corners."

- rule_id: "RULE-BK01-0156"
  title: "Balcony placement (N/E ideal; SW forbidden with grill/curtain remedy)"
  domain: "REMEDY"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "balcony.zones"
    - "balcony.sw_has_grills_and_curtains"
  condition_expression: "IF balcony.zones SUBSET ['N', 'E'] THEN IDEAL ELSE IF 'SW' IN balcony.zones THEN IF balcony.sw_has_grills_and_curtains == true THEN CONDITIONAL (MITIGATED) ELSE DEFECT (HIGH) ELSE DEFECT (MEDIUM)"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Balconies belong on N and E; avoid S and W, especially SW. Existing SW balcony must be enclosed with grills and curtains."
  recommendations:
    allowed_values: ["N", "E"]
    forbidden_values: ["S", "W", "SW (unscreened)"]
    remedies: ["Cover existing SW balcony with grills and curtains"]
  exceptions: ["Existing occupied SW balconies mitigated with grills and curtains"]
  source_page: 115
  citation: "[BK-01 | p.115]"
  verbatim_quote: "If you are residing in a house which already has a south-west bal- cony, get it covered with grills"
  book_rationale: "BK-01 Sec III Ch.1 prefers N/E balconies, forbids S/W/SW, and provides grill+curtain mitigation for existing SW balconies."

- rule_id: "RULE-BK01-0165"
  title: "Tree grafting seasonal schedule and horticultural remedies"
  domain: "REMEDY"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "landscaping.plant_branch_stage"
    - "landscaping.grafting_season"
  condition_expression: "IF (plant_branch_stage=='NO_BRANCHES' AND grafting_season=='FEB_MAR') OR (plant_branch_stage=='GROWN_BRANCHES' AND grafting_season=='DEC_JAN') OR (plant_branch_stage=='LARGE_BRANCHES' AND grafting_season=='AUG_SEP') THEN IDEAL ELSE CONDITIONAL"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "INFO"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "Matches plant branch stage to classical grafting season (no branches: Feb-Mar Sirisa; grown branches: Dec-Jan Hemanta; large branches: Aug-Sep Varsha), plus Vidanga/ghee/mud ulcer care and boiled-milk legume tonic for non-fruiting trees (pp. 122-123)."
  recommendations:
    allowed_values: ["NO_BRANCHES -> FEB_MAR", "GROWN_BRANCHES -> DEC_JAN", "LARGE_BRANCHES -> AUG_SEP"]
    forbidden_values: ["NONE"]
    remedies: ["Ulcer care: knife clean, Vidanga+ghee+mud paste, milk/water sprinkle", "Non-fruiting trees: cooled milk boiled with horse/black/green gram, barley, sesamum"]
  exceptions: ["NONE"]
  source_page: 122
  citation: "[BK-01 | p.122]"
  verbatim_quote: "Grafting is recommended for plants yet to grow branches in Sirisa (February-March), for plants that have grown branches"
  book_rationale: "BK-01 reproduces classical grafting seasons and tree remedies from Brihat Samhita (pp. 122-123)."

- rule_id: "RULE-BK01-0166"
  title: "Tree balance in NE/SW and ritual felling direction (East or North)"
  domain: "REMEDY"
  tradition_profile: "BK-01:Classical_8Dir_NiranjanBabu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "landscaping.trees_in_ne_count"
    - "landscaping.tree_causes_vedha_to_main_door"
    - "landscaping.tree_fall_direction"
  condition_expression: "IF tree_causes_vedha_to_main_door == true THEN recommend felling after pooja with tree_fall_direction IN ['E','N']; ELSE IF trees_in_ne_count IN [1, 2] THEN recommend balancing with 1-2 trees in SW"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK01"
    effect_summary: "One or two existing trees in N/E of NE can be balanced by adding 1-2 trees in SW; if a tree obstructs (Vedha) the main door, fell after pooja (previous night and morning) so it falls East or North."
  recommendations:
    allowed_values: ["SW counter-planting (1-2 trees)", "tree_fall_direction: E or N"]
    forbidden_values: ["NONE"]
    remedies: ["Perform pooja the night before and morning of felling, cutting tree to fall East or North"]
  exceptions: ["NONE"]
  source_page: 126
  citation: "[BK-01 | p.126]"
  verbatim_quote: "The tree may be so cut that it falls to its east or north."
  book_rationale: "BK-01 Sec IV permits retaining 1-2 NE trees balanced with SW trees and specifies East/North felling direction for door-obstructing trees."
```

#### BK-02 Rules

```yaml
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


#### BK-03 Rules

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


#### BK-06 Rules

```yaml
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

### 3.9 Building Prakriti & Zone-Area Bar Chart Rules (BK-02)

#### BK-02 Rules

```yaml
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

### 3.10 Comparative Gridding Geometry & 81-Padvinyaas Rules (BK-04)

#### BK-04 Rules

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

### 3.11 Apartment & Multi-Story Flat Rules (BK-05)

#### BK-05 Rules

```yaml
- rule_id: "RULE-BK05-0001"
  title: "Apartment main entrance in Shosha or Papayakshma pada is inauspicious"
  domain: "ENTRANCE_32"
  tradition_profile: "BK-05:Modern_Apartment_AppliedVastu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "entrance.pada_32"
    - "property.building_type"
  condition_expression: "IF property.building_type IN ['FLAT','APARTMENT'] AND entrance.pada_32 IN ['W6','W7'] THEN DEFECT (HIGH) (Shosha/Papyashma entrance inauspicious)"
  formula_expression: "NONE"
  evaluation:
    status: "DEFECT"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK05"
    effect_summary: "Marks flat main entrances falling in Shosha (W6) or Papyashma/Papayakshma (W7) as inauspicious; aligns with BK-03 W6/W7 DEFECT verdicts (RULE-BK03-0012)."
  recommendations:
    allowed_values: ["NONE"]
    forbidden_values: ["W6 (Shosha)", "W7 (Papyashma / Papayakshma)"]
    remedies: ["NONE"]
  exceptions: ["Sample flat overlay lines quarantined; other 30 padas checked on subsequent pages"]
  conflicts_with: ["NONE"]
  source_page: 7
  citation: "[BK-05 | p.007]"
  verbatim_quote: "MAIN ENTRANCE FALLS ON SHOSHA, THIS ENTRANCE IS INAUSPICIOUS."
  book_rationale: "BK-05 evaluates apartment main entrances on the 32-division ring and flags Shosha and Papyashma as inauspicious (aligning with RULE-BK03-0012)."

- rule_id: "RULE-BK05-0002"
  title: "45 Energy Fields / Devta ordered list in AppliedVastu flat profile"
  domain: "APARTMENT_FLAT"
  tradition_profile: "BK-05:Modern_Apartment_AppliedVastu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "devta.name"
    - "engine_config.tradition_profile"
  condition_expression: "Enumerate Devtas 1..45 starting at Surya (1=Surya .. 32=Indra .. 45=Brahma); numbering differs from BK-02 (1=Roga .. 45=Brahma)"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK05"
    effect_summary: "Lists 45 Devtas starting at Surya (1) through Brahma (45); prints 'Indra' twice (#32 outer and #36 inner, OQ-065) and uses a different starting index than BK-02 Table 2.8 (CONFLICT-017)."
  recommendations:
    allowed_values: ["45 Devtas indexed 1..45 starting at Surya"]
    forbidden_values: ["NONE"]
    remedies: ["NONE"]
  exceptions: ["Duplicate label 'Indra' at #32 and #36 logged in OQ-065"]
  conflicts_with: ["CONFLICT-017"]
  source_page: 10
  citation: "[BK-05 | p.010]"
  verbatim_quote: "DISTRIBUTION OF 45 ENERGY FIELDS / DEVTA"
  book_rationale: "BK-05 enumerates the 45 Devta energy fields overlaid on apartment layouts, starting at Surya rather than Roga."

- rule_id: "RULE-BK05-0003"
  title: "Apartment balcony directional suitability (17-zone evaluation)"
  domain: "BALCONY_CUT"
  tradition_profile: "BK-05:Modern_Apartment_AppliedVastu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "property.building_type"
    - "balcony.zones"
    - "zone.code_16"
  condition_expression: "IF property.building_type IN ['FLAT','APARTMENT'] THEN IF zone.code_16 IN ['E','N','NNE'] THEN IDEAL ELSE IF zone.code_16 IN ['ESE','SE','S'] THEN DEFECT (HIGH)"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK05"
    effect_summary: "Rates apartment balconies in E, N, and NNE as Auspicious, and balconies in ESE, SE, and S as Inauspicious; aligns with BK-01 balcony placement (RULE-BK01-0156)."
  recommendations:
    allowed_values: ["E", "N", "NNE"]
    forbidden_values: ["ESE", "SE", "S"]
    remedies: ["NONE"]
  exceptions: ["Remaining 10 zones not present in BK-05 p.011 balcony evaluation"]
  conflicts_with: ["NONE"]
  source_page: 11
  citation: "[BK-05 | p.011]"
  verbatim_quote: "Balcony, Bathroom (Only for Bath) Auspicious, Okay"
  book_rationale: "BK-05 confirms E/N/NNE balconies as auspicious and ESE/SE/S balconies as inauspicious in multi-story flats."

- rule_id: "RULE-BK05-0004"
  title: "17-zone apartment room and activity placement matrix"
  domain: "ROOM_PLACEMENT"
  tradition_profile: "BK-05:Modern_Apartment_AppliedVastu"
  determinism_status: "FULLY_DETERMINISTIC"
  inputs_required:
    - "property.building_type"
    - "rooms.items[].type"
    - "zone.code_16"
    - "brahmasthana.usage"
    - "engine_config.tradition_profile"
  condition_expression: "Centre: OPEN_AREA=IDEAL; SW: MASTER_BEDROOM=IDEAL, TOILET=DEFECT; S: BEDROOM=IDEAL; SSW: TOILET=IDEAL, BEDROOM=DEFECT; SSE: TOILET=DEFECT, BEDROOM=DEFECT; SE: TOILET=DEFECT; NE: POOJA=IDEAL (best), BEDROOM=DEFECT; ENE: POOJA=ACCEPTABLE, TOILET=DEFECT; WSW: STUDY=IDEAL, TOILET=DEFECT; NW: KITCHEN=IDEAL, TOILET=DEFECT; NNW: KITCHEN=DEFECT, LIVING_ROOM=IDEAL; N/NNE: DINING=ACCEPTABLE; E: BATH_ONLY=ACCEPTABLE; WNW: LIVING_ROOM=DEFECT"
  formula_expression: "NONE"
  evaluation:
    status: "CONDITIONAL"
    severity: "HIGH"
    score_delta: "NOT_SPECIFIED_IN_BK05"
    effect_summary: "Evaluates 16 outer zones plus Centre (17 zones total) for flats; conflicts with BK-01 NW/SE toilets (CONFLICT-001) and BK-02 SSE master bedroom / omitted NW kitchen (CONFLICT-018)."
  recommendations:
    allowed_values: ["SW: master bedroom", "NE: worship (best)", "WSW: study", "SSW: toilet", "NW: kitchen", "Centre: open area"]
    forbidden_values: ["Toilet in ENE/SE/SSE/SW/WSW/NW", "Bedroom in SSE/SSW/NE", "Kitchen in NNW", "Living room in WNW"]
    remedies: ["NONE"]
  exceptions: ["Sample 20th-floor room inventory includes only rooms present in the unit"]
  conflicts_with: ["CONFLICT-001", "CONFLICT-018"]
  source_page: 11
  citation: "[BK-05 | p.011]"
  verbatim_quote: "Bedroom, Toilet, Dressing room Auspicious, Inauspicious Place for master bedroom"
  book_rationale: "BK-05 defines a 17-zone apartment room evaluation combining 16 outer zones with Centre as the 17th zone."

- rule_id: "RULE-BK05-0005"
  title: "Normalized zonal strength balance unit thresholds (BalanceUnit = 1.00)"
  domain: "SCORING"
  tradition_profile: "BK-05:Modern_Apartment_AppliedVastu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "zone.all_16_area_shares_pct"
    - "zone.code_16"
    - "engine_config.tradition_profile"
  condition_expression: "Compare normalized zonal strength against BalanceUnit = 1.00; classify zone < LowerUnit as deficient and zone > UpperUnit as excessive"
  formula_expression: "BalanceUnit = 1.00 (exact LowerUnit/UpperUnit formula NOT_SPECIFIED_IN_BK05 prose, OQ-066)"
  evaluation:
    status: "FORMULA"
    severity: "MEDIUM"
    score_delta: "NOT_SPECIFIED_IN_BK05"
    effect_summary: "Expresses 16-zone area strength relative to BalanceUnit = 1.00 with dynamic LowerUnit and UpperUnit lines; sample flat values quarantined and algebraic formula omitted from prose (OQ-066)."
  recommendations:
    allowed_values: ["LowerUnit <= zone_strength <= UpperUnit"]
    forbidden_values: ["zone_strength < LowerUnit", "zone_strength > UpperUnit"]
    remedies: ["NONE"]
  exceptions: ["Sample flat metrics (0.65 / 1.34; E 0.46 .. ENE 1.68) quarantined as instance data"]
  conflicts_with: ["NONE"]
  source_page: 12
  citation: "[BK-05 | p.012]"
  verbatim_quote: "ZoneAnalysisSummary LowerUnit BalanceUnit UpperUnit 0.65 1.00 1.34"
  book_rationale: "BK-05 normalizes the 16-zone strength chart around BalanceUnit = 1.00, paralleling BK-02 Lines of Balance (RULE-BK02-0003)."

- rule_id: "RULE-BK05-0006"
  title: "Neutral white and off-white fallback for unspecified flat zones"
  domain: "COLOR"
  tradition_profile: "BK-05:Modern_Apartment_AppliedVastu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "zone.code_16"
    - "color.primary_family"
    - "engine_config.tradition_profile"
  condition_expression: "IF no specific color is assigned to zone.code_16 THEN recommend neutral light shades of WHITE or OFF_WHITE"
  formula_expression: "NONE"
  evaluation:
    status: "IDEAL"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK05"
    effect_summary: "Prescribes light shades of white and off-white as default neutral colors in unspecified flat zones (RGB/hex bounds unspecified, OQ-052); conflicts with BK-03 forbidding WHITE in ENE..SSW and prescribing CREAM as sole universal neutral (CONFLICT-019)."
  recommendations:
    allowed_values: ["LIGHT_WHITE", "OFF_WHITE"]
    forbidden_values: ["NONE"]
    remedies: ["Paint unspecified flat zones in light white or off-white"]
  exceptions: ["Exact RGB/hex ranges for light white and off-white NOT_SPECIFIED_IN_BK05 (OQ-052)"]
  conflicts_with: ["CONFLICT-019"]
  source_page: 13
  citation: "[BK-05 | p.013]"
  verbatim_quote: "Neutral colors refer to light shades of white and off-white."
  book_rationale: "BK-05 establishes light white and off-white as default neutral apartment colors, diverging from BK-03 Cream-only universal rule."

- rule_id: "RULE-BK05-0007"
  title: "Auspicious indoor plants catalog for apartments (zone mapping visual-only)"
  domain: "REMEDY"
  tradition_profile: "BK-05:Modern_Apartment_AppliedVastu"
  determinism_status: "NEEDS_QUANTIFICATION"
  inputs_required:
    - "property.building_type"
    - "remedy.object_name"
  condition_expression: "IF property.building_type IN ['FLAT','APARTMENT'] AND remedy.object_name IN ['PEACE_LILY','MONEY_PLANT','LUCKY_BAMBOO','JASMINE','NEEM'] THEN classify plant as AUSPICIOUS_INDOOR_PLANT (exact per-plant zone assignment NOT_SPECIFIED_IN_BK05 text, OQ-067)"
  formula_expression: "NONE"
  evaluation:
    status: "REMEDY"
    severity: "LOW"
    score_delta: "NOT_SPECIFIED_IN_BK05"
    effect_summary: "Names five auspicious apartment plants (Peace Lily / Spathiphyllum, Money Plant / Epipremnum aureum, Lucky Bamboo / Dracaena sanderiana, Jasmine / Jasminum, Neem / Azadirachta indica); directional placements are visual-only on the sample plan (OQ-067)."
  recommendations:
    allowed_values: ["Peace Lily (Spathiphyllum)", "Money Plant (Epipremnum aureum)", "Lucky Bamboo (Dracaena sanderiana)", "Jasmine (Jasminum)", "Neem (Azadirachta indica)"]
    forbidden_values: ["NONE"]
    remedies: ["Include listed auspicious indoor plants inside apartments"]
  exceptions: ["Directional zone placements require visual inspection of BK-05 p.019 diagram (OQ-067)"]
  conflicts_with: ["NONE"]
  source_page: 19
  citation: "[BK-05 | p.019]"
  verbatim_quote: "AUSPICIOUS INDOOR PLANT PEACE LILY PLANT Scientific Name : Spathiphyllum"
  book_rationale: "BK-05 recommends five named indoor plant species for apartment Vastu without printing text-level zone coordinates."
```

---

## 4. Scoring & Priority Hierarchy (BK-01)

- **Qualitative balance principle (`RULE-BK01-0004`, `[BK-01 | p.017]`):** Manasara sloka states that when merit exceeds demerit there is no defect, whereas when demerit exceeds merit the result is defective.
- **Ayadi internal priority (`RULE-BK01-0063`, `[BK-01 | p.054]`):** Within the six Shadvarga formulae, `Aya`, `Vyaya`, `Yoni`, and `Rksa` (`Nakshatra`) form the four primary proportional checks; `Vara` and `Tithi` govern construction start timing.
- **Apartment selection priority (`RULE-BK01-0161`, `[BK-01 | p.119]`):** (1) `SW` Master Bedroom, (2) `SE` or `NW` Kitchen, (3) `E_OF_NE` entry, (4) more openings on `N` and `E`.
- **Numeric weights:** `SCORING_WEIGHTS_NOT_SPECIFIED_IN_BK01` (tracked in `OQ-003`).


### 4.2 Scoring, Balancing & Priority Hierarchy (BK-02)

- **No numeric composite score (`[BK-02 | p.001]`):** `BK-02` explicitly disclaims numeric scoring (`"It is not a score and does not predict health, wealth or any other result."`) → `SCORING_WEIGHTS_NOT_SPECIFIED_IN_BK02`.
- **Diagnostic sequence (`RULE-BK02-0003`, `RULE-BK02-0007`, `RULE-BK02-0010`, `[BK-02 | p.004]`, `[BK-02 | p.006]`, `[BK-02 | p.008]`):** (1) Align `MV Shakti Chakra` at area centroid with magnetic declination, (2) evaluate 16-zone area-share bar graph against Lines of Balance (`CUT` / `BALANCED` / `EXTENSION`), (3) treat affected Devtas through their zone (`colour`, `tape`, or `metal strip`) strictly after checking the bar graph, (4) layer optional Astro-Vastu hit-object relocation and dasha-period suggestions (`[BK-02 | p.076]`).

### 4.3 Color & Element Conflict Precedence (BK-03)

- **No numeric composite score (`SCORING_WEIGHTS_NOT_SPECIFIED_IN_BK03`):** `BK-03` assigns qualitative severity (`IDEAL`, `ACCEPTABLE`, `CONDITIONAL`, `DEFECT`) without numeric point weights.
- **Evaluation precedence hierarchy:**
  1. **Entrance over interior layout (`RULE-BK03-0010`, `[BK-03 | p.004]`):** Evaluate the 32-entrance `11.25°` pada verdict (`Table 2.15`) prior to internal room placement and styling.
  2. **Zone governing element over room-function color preference (`RULE-BK03-0015`, `[BK-03 | p.007]`):** Elemental color suitability (`Table 2.13`) strictly overrides room-usage aesthetic palettes (`CONFLICT-013`).
  3. **Explicit zone matrix lookup over generic anti-element inference (`RULE-BK03-0016`–`RULE-BK03-0020`, `[BK-03 | p.007]`–`[BK-03 | p.008]`):** Evaluate explicit allowed/forbidden zone lists (`BLUE`, `GREEN`, `RED`, `YELLOW` [flagging `OQ-060` for `SW`], `WHITE`); map `BLACK` to `WATER` (`RULE-BK03-0022`).
  4. **Universal safe fallback (`RULE-BK03-0021`, `[BK-03 | p.008]`):** `CREAM` is `IDEAL` across all 16 zones and serves as the conflict-free neutral recommendation when rooms span multiple zones.

### 4.4 Gridding Algorithm Selection Precedence (BK-04)

- **No numeric composite score (`SCORING_WEIGHTS_NOT_SPECIFIED_IN_BK04`).**
- **Explicit calculation-mode selection:** Never silently blend equal-angle (`BK-02`/`BK-03`) and unequal `81-Padvinyaas` (`BK-04`) geometry. Select explicitly via `engine_config.gridding_method` (`UNEQUAL_81_PADVINYAAS` vs `EQUAL_ANGLE_SHAKTI_CHAKRA` vs `CLASSICAL_9X9_LINEAR`, `CONFLICT-014`) and `engine_config.north_anchor_mode` (`N5_SOMA_BISECTED_AT_0` vs `N4_N5_BOUNDARY_AT_0`, `CONFLICT-015`).

### 4.5 Apartment Evaluation & Scoring Rules (BK-05)

- **No numeric composite score (`SCORING_WEIGHTS_NOT_SPECIFIED_IN_BK05`).**
- **Qualitative verdicts (`RULE-BK05-0003`, `RULE-BK05-0004`, `[BK-05 | p.011]`):** Labels apartment rooms/balconies qualitatively (`Auspicious`, `Okay`, `Inauspicious`) across 17 zones (`16` outer + `Centre`).
- **Zonal strength thresholds (`RULE-BK05-0005`, `[BK-05 | p.012]`):** Evaluates each of the 16 zones against `BalanceUnit = 1.00` with `LowerUnit` and `UpperUnit` boundaries (prose formula omitted, `OQ-066`).

### 4.6 Vishwakarma Prakash Priority & Severity Hierarchy (BK-06)

- **No numeric composite score (`SCORING_WEIGHTS_NOT_SPECIFIED_IN_BK06`).**
- **Site & Defect Precedence (`RULE-BK06-0001`, `0028`, `0029`, `0054`):** Clear subterranean `Shailya` (`>= 7 ft`), protect `Brahmasthan` / `Marma` intersections from pillars/walls/metals, and resolve `Uchavedh` / `Sanghat Vedh` / `Dvar Vedh` before interior room styling.
- **Explicit Toggle Precedence (`ADR-009`–`ADR-011`, `CONFLICT-020`–`031`):** Select `VKP_24IN` vs `ACHARYA_18IN`/`MAYAMATA_72CM`, `vkp_aay_formula_mode` (`PIND_TIMES_9_MOD_8` vs `PIND_MOD_8`), `well_authority`, `door_ratio_authority`, and `vkp_bed_proportion_mode` explicitly; never blend North Indian `BK-06` and South Indian `BK-01` or Modern `BK-02`/`BK-03` silently.
