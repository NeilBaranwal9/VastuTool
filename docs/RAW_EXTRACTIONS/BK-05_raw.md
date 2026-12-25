# Raw Atomic Rule Extractions — BK-05 (AppliedVastu Flats & Apartments)

Source: `books/BK-05_appliedvastu_flats.pdf` (`37` pages, `native=26`, `native+image_ocr=11`, `ocr=0`)
Tradition Profile: `BK-05:Modern_Apartment_AppliedVastu`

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
