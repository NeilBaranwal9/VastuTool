# Stage 1 Extraction State — BK-01 (Handbook of Vastu)

Source PDF: `books/BK-01_handbook_of_vastu.pdf` (80 landscape PDF pages -> 160 split sequential pages via adaptive gutter detection at 216 DPI, `rapidocr-onnxruntime`).

| Batch | Page Range | Status | New Rules Count | New FR Count | Notes |
| --- | --- | --- | --- | --- | --- |
| Batch 01 | p.001-p.005 | DONE | 0 | 0 | NO_RULES (blank, title page, copyright 1997, dedication, blank) |
| Batch 02 | p.006-p.010 | DONE | 0 | 0 | NO_RULES (contents, blank, preface, foreword, Section I TOC; added `Vastu` glossary entry) |
| Batch 03 | p.011-p.015 | DONE | 2 | 2 | Ch.1 Introduction; blank p.011; extracted RULE-BK01-0001..0002 from Brihat Samhita refs on p.015 |
| Batch 04 | p.016-p.020 | DONE | 4 | 4 | End of Ch.1 + start of Ch.2 (Vastu Purusha); extracted RULE-BK01-0003..0006 |
| Batch 05 | p.021-p.025 | DONE | 8 | 5 | End of Ch.2 + Ch.3 (Understanding Directions); extracted RULE-BK01-0007..0014; fixed typo in RULE-BK01-0004 forbidden_values |
| Batch 06 | p.026-p.030 | DONE | 11 | 6 | Ch.4 Selection of Site; extracted RULE-BK01-0015..0025 |
| Batch 07 | p.031-p.035 | DONE | 13 | 5 | End of Ch.4 (expansion, soil test, Tables 4.01/4.02) + Ch.5 (Veedhi Shoola Table 5.01); extracted RULE-BK01-0026..0038 |
| Batch 08 | p.036-p.040 | DONE | 8 | 6 | Veedhi Shoola tiers, Ch.6 Corner Plots, Ch.7 Orientation (Sankhu); extracted RULE-BK01-0039..0046 |
| Batch 09 | p.041-p.045 | DONE | 5 | 3 | Compass/E-facing, Ch.8 Offerings, Ch.9 System of Measurement + INTERNAL_CONFLICT angula (OQ-013); extracted RULE-BK01-0047..0051 |
| Batch 10 | p.046-p.050 | DONE | 7 | 4 | Ch.10 Ayadi Shadvarga (Aya, Vyaya, Rksa, Yoni + Brihat Samhita variant); extracted RULE-BK01-0052..0058 |
| Batch 11 | p.051-p.055 | DONE | 5 | 4 | Ayadi Vara, Tithi, worked example (resolved OQ-016 to hasta), Vayas, core-4 priority; extracted RULE-BK01-0059..0063 |
| Batch 12 | p.056-p.060 | DONE | 7 | 5 | Ch.11 Brahmasthana & Marma + Ch.12 Laying Foundation; extracted RULE-BK01-0064..0070 |
| Batch 13 | p.061-p.065 | DONE | 6 | 3 | Ch.13 Digging the Well (3-authority matrix + INTERNAL_CONFLICT OQ-025); extracted RULE-BK01-0071..0076 |
| Batch 14 | p.066-p.070 | DONE | 16 | 6 | Ch.14 Compound Walls (gate 4th/9, S/W asymmetry, 1/9 setback, garage) + Ch.15 House (Fig 15.01..15.03); extracted RULE-BK01-0077..0092 |
| Batch 15 | p.071-p.075 | DONE | 7 | 3 | House types (Ekasala..Chatussala), split-level ban, Ch.16 Mahadwara 9-part zones (+ OQ-030, OQ-031); extracted RULE-BK01-0093..0099 |
| Batch 16 | p.076-p.080 | DONE | 8 | 3 | End of Ch.16 Mahadwara (ratios, motifs, thresholds, shakas, steps, leaves) + Section II TOC; extracted RULE-BK01-0100..0107 |
| Batch 17 | p.081-p.085 | DONE | 8 | 2 | Blank p.081, Sec II Ch.1 Master Bedroom & Ch.2 Bathroom; extracted RULE-BK01-0108..0115 |
| Batch 18 | p.086-p.090 | DONE | 11 | 6 | Sec II Ch.3 Children/Study, Ch.4 Guest, Ch.5 Kitchen, Ch.6 Dining (+ colors + OQ-033, OQ-034); extracted RULE-BK01-0116..0126 |
| Batch 19 | p.091-p.095 | DONE | 7 | 4 | Dining paintings, Sec II Ch.7 Living Room, Ch.8 Prayer Room (+ colors, OQ-035); extracted RULE-BK01-0127..0133 |
| Batch 20 | p.096-p.100 | DONE | 7 | 4 | Sec II Ch.9 Store Room, Ch.10 Toilets, Ch.11 Rooms in general (+ colors, OQ-036); extracted RULE-BK01-0134..0140 |
| Batch 21 | p.101-p.105 | DONE | 6 | 4 | Sec II Ch.12 Agni, Ch.13 Septic/Garage/Portico, Ch.14 Basements, Ch.15 Staircases (+ OQ-037); extracted RULE-BK01-0141..0146 |
| Batch 22 | p.106-p.110 | DONE | 4 | 3 | Sec II Ch.17 Floor Levels (OQ-039), Ch.18 Verandah, Ch.19 Compound Gates (+ OQ-038 missing OHT p.97-98); Sec III TOC; extracted RULE-BK01-0147..0150 |
| Batch 23 | p.111-p.115 | DONE | 8 | 5 | Blank p.111, Sec III Ch.1 Generally Speaking (trees, mezzanine, doors, windows N+E>S+W, balcony, terraces, heights); extracted RULE-BK01-0151..0158 |
| Batch 24 | p.116-p.120 | DONE | 4 | 3 | Shared well, Sec III Ch.2 Apartments & Multistoreyed (Veena vs 1/12 OQ-041, priority hierarchy); extracted RULE-BK01-0159..0162 |
| Batch 25 | p.121-p.125 | DONE | 3 | 2 | Sec III Ch.3 Landscaping (NW garden, 4-cubit/6ft spacing, SW rock garden, grafting), Sec IV divider, blank p.125; extracted RULE-BK01-0163..0165 |
| Batch 26 | p.126-p.130 | DONE | 7 | 5 | Sec IV Q&A (tree felling, L:B=1.25:1 Table D1.01, H=B, Ayadi scope, mirrors, rental, hill station); extracted RULE-BK01-0166..0172 |
| Batch 27 | p.131-p.135 | DONE | 9 | 6 | Sec IV Q&A (plinth +2ft, Table D1.02 doors, NE cantilever, clockwise swing, seating, art, tilted-plot 9-grid, brick wall B/16); extracted RULE-BK01-0173..0181 |
| Batch 28 | p.136-p.140 | DONE | 6 | 5 | Sec IV Q&A (pathways 1/3 hall, Sarvatobhadra/Nandyavarta/Vardhamana/Swastika/Ruchaka, Fig D 1.12 room grid, Fig D 1.13 doors, cot 3:5 & legs) + Conclusion (p.140 philosophical NO_RULES); extracted RULE-BK01-0182..0187 |
| Batch 29 | p.141-p.145 | DONE | 3 | 3 | Conclusion end (p.141 NO_RULES), Sec V divider (p.142), 20x30 E-facing plan (p.143-144: setbacks 3'/2', Brahmasthana beam/pillar ban, E entry grids 3-4 from N & N exit grid 4 from W), 40x60 plan diagram (p.145); extracted RULE-BK01-0188..0190 |
| Batch 30 | p.146-p.150 | DONE | 5 | 4 | Sec V plans: 40x60 S-road (p.146: Paisacha free space, E grid 4 from N + W opposite exit), 33x50 N-road (p.147-148: 1/9 per-side setback resolves OQ-027, center skylight, NW circular stair, NE cellar parking OQ-046), 30x60 E-road (p.149-150: SE stair/parking, N_OF_NE sump); extracted RULE-BK01-0191..0195 |
| Batch 31 | p.151-p.155 | DONE | 6 | 6 | Sec V plans: 20x30 W-road (p.151-152: bath ventilators, external N-S 2'6" stair, indoor N_OF_NE sump, OQ-048), 28x36 N-road (p.153-154: N treasury/study, S music/dining), 100x100 N-road (p.155: central pooja OQ-035); INTERNAL_CONFLICT Kusumadanta N vs W (OQ-047); extracted RULE-BK01-0196..0201 |
| Batch 32 | p.156-p.160 | DONE | 0 | 0 | NO_RULES (Index p.156-157 confirming Overhead tank printed p.97 missing from PDF, References p.158, publisher catalog p.159, blank back cover p.160; logged truncated p.155 end in OQ-049) |


## Stage 2 Batches — BK-02

Source PDF: `books/BK-02_16zone_vastu_reference.pdf` (83 portrait A4 PDF pages -> 83 sequential native-text pages, `ocr=0`, `low_text=0`).

| Batch | Page Range | Status | New Rules Count | New Conflicts | New FR Count | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| S2-B01 | p.001-p.005 | DONE | 6 | 5 | 5 | p.001-002 SAMPLE_INSTANCE_ONLY; p.003-005 centroid+declination (OQ-014 answered in BK-02), 6.25% mean + Lines of Balance formula, 16-zone 5-element map, 16-zone Tradition Suits matrix, MV Shakti Chakra (N4/N5 at North); RULE-BK02-0001..0006, CONFLICT-001..005 |
| S2-B02 | p.006-p.010 | DONE | 6 | 1 | 3 | p.006 16 MV themes + balance action + Building Prakriti formula; p.007-008 complete 45 Devtas (1..45) + care trigger; p.009-010 zone Use/Avoid palettes, metal strips, SSW 3-in tape, object remedies (OQ-050 E/W, OQ-051 tie, OQ-052 RGB); RULE-BK02-0007..0012, CONFLICT-006 |
| S2-B03 | p.011-p.015 | DONE | 4 | 0 | 1 | Astro-Vastu universal rules (client charts quarantined): 12 sign->zone map, positive/hard-hit angles ±5° orb, Placidus Lahiri rule, directed forward hit formula (p.012-013 SAMPLE_INSTANCE_ONLY repeating p.011); RULE-BK02-0013..0016 |
| S2-B04 | p.016-p.020 | DONE | 1 | 0 | 0 | p.016 sign-lordship wheel lookup (reusing astro.sign/caster_planet & FR-BK02-009); p.017-020 SAMPLE_INSTANCE_ONLY (sample owner/spouse hit tables); RULE-BK02-0017 |
| S2-B05 | p.021-p.025 | DONE | 0 | 0 | 0 | SAMPLE_INSTANCE_ONLY (Sample Spouse Astro Script and planetary hit wheels; repeats RULE-BK02-0014..0017) |
| S2-B06 | p.026-p.030 | DONE | 0 | 0 | 0 | SAMPLE_INSTANCE_ONLY (Sample Child cusp chart, Astro Script, and hit wheels; repeats RULE-BK02-0014..0017) |
| S2-B07 | p.031-p.035 | DONE | 2 | 0 | 1 | p.032 Rahu/Ketu 4-source footnote + p.033 combustion orbs footnote; p.031/034/035 SAMPLE_INSTANCE_ONLY; RULE-BK02-0018..0019 |
| S2-B08 | p.036-p.040 | DONE | 1 | 0 | 0 | p.038 Vimshottari mahadasha durations + 365.25-day year constant (client dates quarantined); p.036-037/039-040 SAMPLE_INSTANCE_ONLY; RULE-BK02-0020 |
| S2-B09 | p.041-p.045 | DONE | 0 | 0 | 0 | SAMPLE_INSTANCE_ONLY (pratyantardasha/sookshma tables and sample aspect matrices; repeats RULE-BK02-0014..0016 & RULE-BK02-0020) |
| S2-B10 | p.046-p.050 | DONE | 0 | 0 | 0 | SAMPLE_INSTANCE_ONLY (Sample Child aspects + Sample Owner house detailing 1-8; repeats RULE-BK02-0014..0016) |
| S2-B11 | p.051-p.055 | DONE | 0 | 0 | 0 | SAMPLE_INSTANCE_ONLY (Sample Owner houses 9-12 + Sample Spouse houses 1-6; repeats RULE-BK02-0014..0016) |
| S2-B12 | p.056-p.060 | DONE | 0 | 0 | 0 | SAMPLE_INSTANCE_ONLY (Sample Spouse houses 7-12 + Sample Child houses 1-4; repeats RULE-BK02-0014..0016) |
| S2-B13 | p.061-p.065 | DONE | 2 | 0 | 1 | p.061-064 SAMPLE_INSTANCE_ONLY (Sample Child houses 5-12); p.065 universal 9-planet object/trait catalog + 4° sign-boundary dual-sign rule & 8 sign->pada links (E6,E7,S2,S3,S6,S7,W6,W7); RULE-BK02-0021..0022 |
| S2-B14 | p.066-p.070 | DONE | 1 | 0 | 0 | p.066 6-tier hit-angle action semantics (assisting/supportive/very essential/pausing/stopping/blocking); p.067-070 SAMPLE_INSTANCE_ONLY (client object checklists); RULE-BK02-0023 |
| S2-B15 | p.071-p.075 | DONE | 0 | 0 | 0 | SAMPLE_INSTANCE_ONLY (Sample Child object identification & zone checklists; repeats RULE-BK02-0021..0023) |
| S2-B16 | p.076-p.080 | DONE | 3 | 1 | 1 | Universal dasha planet->direction map + 90°/180° shift rule, owned-property H1..H12 room/floor map (CONFLICT-007), optional symbols for Ve/Sa/Me/Ju (OQ-053); client periods quarantined; RULE-BK02-0024..0026 |
| S2-B17 | p.081-p.083 | DONE | 1 | 0 | 1 | p.081 SAMPLE_INSTANCE_ONLY (Child H1-H12 rooms); p.082-083 universal reversible Devta marker guide (1.4-1.6 m, no nails/screws); logged missing 32-pada verdicts (OQ-055), 5-element cycle (OQ-056), arc derivations (OQ-054); RULE-BK02-0027 |


## Stage 3 Batches — BK-03

Source PDF: `books/BK-03_elemental_color_balancing.pdf` (10 portrait A4 pages -> 10 sequential pages, `native=3`, `native+image_ocr=7`, `ocr=0`, `low_text=0`).

| Batch | Page Range | Status | New Rules Count | New Conflicts | OQs Answered | New FR Count | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S3-B01 | p.001-p.003 | DONE | 8 | 1 | 1 | Core anti-color rule, 5-element colors/shapes, creation cycle + anti-element pairs (ANSWERS OQ-056! OQ-057 for Earth-Air wording), zones N..SSE (CONFLICT-008 ESE washer vs BK-01 SE); RULE-BK03-0001..0008 |
| S3-B02 | p.004-p.006 | DONE | 5 | 2 | 1 | Zones S..NNW (OQ-058 SSE typo, CONFLICT-009 NNW awards vs BK-02 S), 11.25° 32-pada rule (PARTIALLY ANSWERS OQ-054!), entrance verdicts E1-E8/S1-S8/W1-W8/N1-N6 (CONFLICT-010 vs BK-01 9-part walls, OQ-059); RULE-BK03-0009..0013 |
| S3-B03 | p.007-p.009 | DONE | 9 | 3 | 2 | N7/N8 (COMPLETELY ANSWERS OQ-055!), element color precedence, full Blue/Green/Red/Yellow/White/Cream/Black matrices incl. E/W (ANSWERS OQ-050 colors! OQ-052 still open, OQ-060 SW Yellow), CONFLICT-011..013, p.009 case-study quarantined; RULE-BK03-0014..0022 |
| S3-B04 | p.010-p.010 | DONE | 0 | 0 | 0 | 0 | NO_RULES (bibliographic References 1-5 on journal p.126) |

## Stage 4 Batches — BK-04

Source PDF: `books/BK-04_gridding_methodology.pdf` (5 PDF pages -> 5 sequential pages, `native=0`, `native+image_ocr=5`, `ocr=0`, `low_text=0`).

| Batch | Page Range | Status | New Rules Count | New Conflicts | OQs Answered | New FR Count | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S4-B01 | p.001-p.003 | DONE | 6 | 2 | 1 | 2 | 81-Padvinyaas vs Shakti Chakra (ANSWERS OQ-054 literal 22.5/11.25 text!), square-plot bar-chart distortion, N5 bisected at 0 deg, rectangular 2-step construction, unequal CAD degree table {24.8,22.7,23.1,19.4}; CONFLICT-014..015; OQ-061..063; RULE-BK04-0001..0006 |
| S4-B02 | p.004-p.005 | DONE | 1 | 1 | 0 | 1 | 12 equal non-corner vs 4 elevated corner zones (2 fields each, CONFLICT-016, OQ-064); p.004 conclusions/refs/bios + p.005 blank/footer NO_RULES; RULE-BK04-0007 |

## Stage 5 Batches — BK-05

Source PDF: `books/BK-05_appliedvastu_flats.pdf` (37 PDF pages -> 37 sequential pages, `native=26`, `native+image_ocr=11`, `ocr=0`, `low_text=0`).

| Batch | Page Range | Status | New Rules Count | New Conflicts | OQs Answered | New FR Count | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S5-B01 | p.001-p.004 | DONE | 0 | 0 | 0 | 0 | NO_RULES / SAMPLE_INSTANCE_ONLY (cover/contact, 6-step consultancy workflow, TOC, sample 15-deg satellite direction sheet quarantined) |
| S5-B02 | p.005-p.008 | DONE | 1 | 0 | 0 | 1 | p.005-006 SAMPLE_INSTANCE_ONLY; p.007 Shosha/Papyashma inauspicious flat entrance (RULE-BK05-0001, aligns w/ BK-03 W6/W7); p.008 client Dasha-Disha chart quarantined |
| S5-B03 | p.009-p.012 | DONE | 4 | 2 | 0 | 1 | p.009 wife Dasha-Disha quarantined; p.010 45-Devta list starting Surya (CONFLICT-017, OQ-065); p.011 17-zone room+balcony matrix (CONFLICT-001, CONFLICT-018); p.012 BalanceUnit=1.00 chart (OQ-066); RULE-BK05-0002..0005 |
| S5-B04 | p.013-p.016 | DONE | 1 | 1 | 0 | 1 | p.013 universal white/off-white neutral fallback (RULE-BK05-0006, CONFLICT-019 vs BK-03 Cream-only); p.014-016 visual-only overlays/therapy stickers quarantined (SAMPLE_INSTANCE_ONLY) |
| S5-B05 | p.017-p.020 | DONE | 1 | 0 | 0 | 1 | p.017/018/020 visual-only plan overlays quarantined; p.019 5 auspicious indoor plants (RULE-BK05-0007, OQ-067) |
| S5-B06 | p.021-p.024 | DONE | 0 | 0 | 0 | 0 | SAMPLE_INSTANCE_ONLY (owner horoscope, planetary longitudes, hit tables quarantined; noted 185.757 deg hit > 5 deg orb vs BK-02) |
| S5-B07 | p.025-p.028 | DONE | 0 | 0 | 0 | 0 | SAMPLE_INSTANCE_ONLY (owner numerology + wife horoscope/longitudes/hit table quarantined; 125.403 deg hit > 5 deg orb noted) |
| S5-B08 | p.029-p.032 | DONE | 0 | 0 | 0 | 0 | SAMPLE_INSTANCE_ONLY (wife hit table, wife numerology, child horoscope/longitudes quarantined; logged OQ-068 for observed >5 deg hits up to 173 deg) |
| S5-B09 | p.033-p.036 | DONE | 0 | 0 | 0 | 0 | SAMPLE_INSTANCE_ONLY / NO_RULES (p.033-035 child hit tables & numerology quarantined, 112.146 deg hit added to OQ-068; p.036 services/founders marketing page quarantined) |
| S5-B10 | p.037-p.037 | DONE | 0 | 0 | 0 | 0 | NO_RULES (personal consultation marketing page quarantined) |