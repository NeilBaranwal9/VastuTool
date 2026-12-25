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

## Stage 12A Batches — BK-06

Source PDF: `books/BK-06_vishwakarma_prakash.pdf` (1339 PDF pages -> 1339 sequential pages, `native=1255`, `native+image_ocr=61`, `ocr=23`, `low_text=37` [2.76%]).

| Batch | Page Range | Status | New Rules Count | New Conflicts | OQs Answered | New FR Count | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S12-B01 | p.001-p.005 | DONE | 0 | 0 | 0 | 0 | NO_RULES (front matter/TOC/preface/foreword/bios) |
| S12-B02 | p.006-p.010 | DONE | 0 | 0 | 0 | 0 | NO_RULES (front matter/TOC/preface/foreword/bios) |
| S12-B03 | p.011-p.015 | DONE | 0 | 0 | 0 | 0 | NO_RULES (front matter/TOC/preface/foreword/bios) |
| S12-B04 | p.016-p.020 | DONE | 0 | 0 | 0 | 0 | NO_RULES (front matter/TOC/preface/foreword/bios) |
| S12-B05 | p.021-p.025 | DONE | 0 | 0 | 0 | 0 | NO_RULES (front matter/TOC/preface/foreword/bios) |
| S12-B06 | p.026-p.030 | DONE | 0 | 0 | 0 | 0 | NO_RULES (front matter/TOC/preface/foreword/bios) |
| S12-B07 | p.031-p.035 | DONE | 0 | 0 | 0 | 0 | NO_RULES (front matter/TOC/preface/foreword/bios) |
| S12-B08 | p.036-p.040 | DONE | 0 | 0 | 0 | 0 | NO_RULES (front matter/TOC/preface/foreword/bios) |
| S12-B09 | p.041-p.045 | DONE | 0 | 0 | 0 | 0 | NO_RULES (front matter/TOC/preface/foreword/bios) |
| S12-B10 | p.046-p.050 | DONE | 0 | 0 | 0 | 0 | NO_RULES (front matter/TOC/preface/foreword/bios) |
| S12-B11 | p.051-p.055 | DONE | 0 | 0 | 0 | 0 | NO_RULES (front matter/TOC/preface/foreword/bios) |
| S12-B12 | p.056-p.060 | DONE | 0 | 0 | 0 | 0 | NO_RULES (front matter/TOC/preface/foreword/bios) |
| S12-B13 | p.061-p.065 | DONE | 0 | 0 | 0 | 0 | NO_RULES (front matter/TOC/preface/foreword/bios) |
| S12-B14 | p.066-p.070 | DONE | 0 | 0 | 0 | 0 | NO_RULES (front matter/TOC/preface/foreword/bios) |
| S12-B15 | p.071-p.075 | DONE | 0 | 0 | 0 | 0 | NO_RULES (front matter/TOC/preface/foreword/bios) |
| S12-B16 | p.076-p.080 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Glossary & Disclaimer) |
| S12-B17 | p.081-p.085 | DONE | 0 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined) |
| S12-B18 | p.086-p.090 | DONE | 0 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined) |
| S12-B19 | p.091-p.095 | DONE | 0 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined) |
| S12-B20 | p.096-p.100 | DONE | 0 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined) |
| S12-B21 | p.101-p.105 | DONE | 0 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined) |
| S12-B22 | p.106-p.110 | DONE | 0 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined) |
| S12-B23 | p.111-p.115 | DONE | 1 | 0 | 0 | 1 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined); RULE-BK06-0001 |
| S12-B24 | p.116-p.120 | DONE | 2 | 0 | 0 | 2 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined); RULE-BK06-0002, RULE-BK06-0003 |
| S12-B25 | p.121-p.125 | DONE | 1 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined); RULE-BK06-0004 |
| S12-B26 | p.126-p.130 | DONE | 1 | 0 | 0 | 1 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined); RULE-BK06-0005 |
| S12-B27 | p.131-p.135 | DONE | 0 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined) |
| S12-B28 | p.136-p.140 | DONE | 0 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined) |
| S12-B29 | p.141-p.145 | DONE | 2 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined); RULE-BK06-0006, RULE-BK06-0007 |
| S12-B30 | p.146-p.150 | DONE | 3 | 0 | 0 | 1 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined); RULE-BK06-0008, RULE-BK06-0009, RULE-BK06-0010 |
| S12-B31 | p.151-p.155 | DONE | 2 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined); RULE-BK06-0011, RULE-BK06-0012 |
| S12-B32 | p.156-p.160 | DONE | 0 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined) |
| S12-B33 | p.161-p.165 | DONE | 0 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined) |
| S12-B34 | p.166-p.170 | DONE | 0 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined) |
| S12-B35 | p.171-p.175 | DONE | 0 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined) |
| S12-B36 | p.176-p.180 | DONE | 0 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined) |
| S12-B37 | p.181-p.185 | DONE | 0 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined) |
| S12-B38 | p.186-p.190 | DONE | 0 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined) |
| S12-B39 | p.191-p.195 | DONE | 0 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined) |
| S12-B40 | p.196-p.200 | DONE | 0 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined) |
| S12-B41 | p.201-p.205 | DONE | 0 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined) |
| S12-B42 | p.206-p.210 | DONE | 0 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined) |
| S12-B43 | p.211-p.215 | DONE | 0 | 0 | 0 | 0 | Ch.1 Bhumi Lakshan (land/soil/shapes; invocation & rituals quarantined) |
| S12-B44 | p.216-p.220 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Glossary & Disclaimer) |
| S12-B45 | p.221-p.225 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B46 | p.226-p.230 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B47 | p.231-p.235 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B48 | p.236-p.240 | DONE | 1 | 1 | 0 | 1 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined); RULE-BK06-0013 |
| S12-B49 | p.241-p.245 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B50 | p.246-p.250 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B51 | p.251-p.255 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B52 | p.256-p.260 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B53 | p.261-p.265 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B54 | p.266-p.270 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B55 | p.271-p.275 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B56 | p.276-p.280 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B57 | p.281-p.285 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B58 | p.286-p.290 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B59 | p.291-p.295 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B60 | p.296-p.300 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B61 | p.301-p.305 | DONE | 1 | 1 | 1 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined); RULE-BK06-0050 |
| S12-B62 | p.306-p.310 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B63 | p.311-p.315 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B64 | p.316-p.320 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B65 | p.321-p.325 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B66 | p.326-p.330 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B67 | p.331-p.335 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B68 | p.336-p.340 | DONE | 1 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined); RULE-BK06-0051 |
| S12-B69 | p.341-p.345 | DONE | 1 | 2 | 0 | 1 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined); RULE-BK06-0041 |
| S12-B70 | p.346-p.350 | DONE | 1 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined); RULE-BK06-0042 |
| S12-B71 | p.351-p.355 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B72 | p.356-p.360 | DONE | 1 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined); RULE-BK06-0052 |
| S12-B73 | p.361-p.365 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B74 | p.366-p.370 | DONE | 1 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined); RULE-BK06-0030 |
| S12-B75 | p.371-p.375 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B76 | p.376-p.380 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B77 | p.381-p.385 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B78 | p.386-p.390 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B79 | p.391-p.395 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B80 | p.396-p.400 | DONE | 1 | 0 | 0 | 1 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined); RULE-BK06-0014 |
| S12-B81 | p.401-p.405 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B82 | p.406-p.410 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B83 | p.411-p.415 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B84 | p.416-p.420 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B85 | p.421-p.425 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B86 | p.426-p.430 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B87 | p.431-p.435 | DONE | 2 | 1 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined); RULE-BK06-0043, RULE-BK06-0044 |
| S12-B88 | p.436-p.440 | DONE | 0 | 0 | 0 | 0 | Ch.2 Grihadi Vichar (slope/Ayadi/Grihavinyas/Ekshaal-Chaarshaal; astrology quarantined) |
| S12-B89 | p.441-p.445 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Glossary & Disclaimer) |
| S12-B90 | p.446-p.450 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.3 Griha Arambh Muhurat astrology quarantined) |
| S12-B91 | p.451-p.455 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.3 Griha Arambh Muhurat astrology quarantined) |
| S12-B92 | p.456-p.460 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.3 Griha Arambh Muhurat astrology quarantined) |
| S12-B93 | p.461-p.465 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.3 Griha Arambh Muhurat astrology quarantined) |
| S12-B94 | p.466-p.470 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.3 Griha Arambh Muhurat astrology quarantined) |
| S12-B95 | p.471-p.475 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.3 Griha Arambh Muhurat astrology quarantined) |
| S12-B96 | p.476-p.480 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.3 Griha Arambh Muhurat astrology quarantined) |
| S12-B97 | p.481-p.485 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.3 Griha Arambh Muhurat astrology quarantined) |
| S12-B98 | p.486-p.490 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.3 Griha Arambh Muhurat astrology quarantined) |
| S12-B99 | p.491-p.495 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.3 Griha Arambh Muhurat astrology quarantined) |
| S12-B100 | p.496-p.500 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.3 Griha Arambh Muhurat astrology quarantined) |
| S12-B101 | p.501-p.505 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.3 Griha Arambh Muhurat astrology quarantined) |
| S12-B102 | p.506-p.510 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.3 Griha Arambh Muhurat astrology quarantined) |
| S12-B103 | p.511-p.515 | DONE | 1 | 1 | 0 | 0 | Ch.4 Griha Vhah Shayan Vichar (bed/material/unit/Padvinyas; shila ritual quarantined); RULE-BK06-0053 |
| S12-B104 | p.516-p.520 | DONE | 0 | 0 | 0 | 0 | Ch.4 Griha Vhah Shayan Vichar (bed/material/unit/Padvinyas; shila ritual quarantined) |
| S12-B105 | p.521-p.525 | DONE | 1 | 0 | 0 | 0 | Ch.4 Griha Vhah Shayan Vichar (bed/material/unit/Padvinyas; shila ritual quarantined); RULE-BK06-0045 |
| S12-B106 | p.526-p.530 | DONE | 0 | 0 | 0 | 0 | Ch.4 Griha Vhah Shayan Vichar (bed/material/unit/Padvinyas; shila ritual quarantined) |
| S12-B107 | p.531-p.535 | DONE | 0 | 0 | 0 | 0 | Ch.4 Griha Vhah Shayan Vichar (bed/material/unit/Padvinyas; shila ritual quarantined) |
| S12-B108 | p.536-p.540 | DONE | 2 | 2 | 0 | 2 | Ch.4 Griha Vhah Shayan Vichar (bed/material/unit/Padvinyas; shila ritual quarantined); RULE-BK06-0026, RULE-BK06-0049 |
| S12-B109 | p.541-p.545 | DONE | 0 | 0 | 0 | 0 | Ch.4 Griha Vhah Shayan Vichar (bed/material/unit/Padvinyas; shila ritual quarantined) |
| S12-B110 | p.546-p.550 | DONE | 0 | 0 | 0 | 0 | Ch.4 Griha Vhah Shayan Vichar (bed/material/unit/Padvinyas; shila ritual quarantined) |
| S12-B111 | p.551-p.555 | DONE | 0 | 0 | 0 | 0 | Ch.4 Griha Vhah Shayan Vichar (bed/material/unit/Padvinyas; shila ritual quarantined) |
| S12-B112 | p.556-p.560 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Glossary & Disclaimer) |
| S12-B113 | p.561-p.565 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B114 | p.566-p.570 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B115 | p.571-p.575 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B116 | p.576-p.580 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B117 | p.581-p.585 | DONE | 1 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined); RULE-BK06-0027 |
| S12-B118 | p.586-p.590 | DONE | 1 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined); RULE-BK06-0028 |
| S12-B119 | p.591-p.595 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B120 | p.596-p.600 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B121 | p.601-p.605 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B122 | p.606-p.610 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B123 | p.611-p.615 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B124 | p.616-p.620 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B125 | p.621-p.625 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B126 | p.626-p.630 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B127 | p.631-p.635 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B128 | p.636-p.640 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B129 | p.641-p.645 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B130 | p.646-p.650 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B131 | p.651-p.655 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B132 | p.656-p.660 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B133 | p.661-p.665 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B134 | p.666-p.670 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B135 | p.671-p.675 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B136 | p.676-p.680 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B137 | p.681-p.685 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B138 | p.686-p.690 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B139 | p.691-p.695 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B140 | p.696-p.700 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B141 | p.701-p.705 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B142 | p.706-p.710 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B143 | p.711-p.715 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B144 | p.716-p.720 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B145 | p.721-p.725 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B146 | p.726-p.730 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B147 | p.731-p.735 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B148 | p.736-p.740 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B149 | p.741-p.745 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B150 | p.746-p.750 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B151 | p.751-p.755 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B152 | p.756-p.760 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B153 | p.761-p.765 | DONE | 0 | 0 | 0 | 0 | Ch.5 Vastupadvinyas (grids/Marma/Vansh/Shira; mantras/yagna quarantined) |
| S12-B154 | p.766-p.770 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Glossary & Disclaimer) |
| S12-B155 | p.771-p.775 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.6 Prasad Vidhaan temple-only rules quarantined) |
| S12-B156 | p.776-p.780 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.6 Prasad Vidhaan temple-only rules quarantined) |
| S12-B157 | p.781-p.785 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.6 Prasad Vidhaan temple-only rules quarantined) |
| S12-B158 | p.786-p.790 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.6 Prasad Vidhaan temple-only rules quarantined) |
| S12-B159 | p.791-p.795 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.6 Prasad Vidhaan temple-only rules quarantined) |
| S12-B160 | p.796-p.800 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.6 Prasad Vidhaan temple-only rules quarantined) |
| S12-B161 | p.801-p.805 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.6 Prasad Vidhaan temple-only rules quarantined) |
| S12-B162 | p.806-p.810 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.6 Prasad Vidhaan temple-only rules quarantined) |
| S12-B163 | p.811-p.815 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.6 Prasad Vidhaan temple-only rules quarantined) |
| S12-B164 | p.816-p.820 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.6 Prasad Vidhaan temple-only rules quarantined) |
| S12-B165 | p.821-p.825 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.6 Prasad Vidhaan temple-only rules quarantined) |
| S12-B166 | p.826-p.830 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.6 Prasad Vidhaan temple-only rules quarantined) |
| S12-B167 | p.831-p.835 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.6 Prasad Vidhaan temple-only rules quarantined) |
| S12-B168 | p.836-p.840 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.6 Prasad Vidhaan temple-only rules quarantined) |
| S12-B169 | p.841-p.845 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.6 Prasad Vidhaan temple-only rules quarantined) |
| S12-B170 | p.846-p.850 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.6 Prasad Vidhaan temple-only rules quarantined) |
| S12-B171 | p.851-p.855 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.6 Prasad Vidhaan temple-only rules quarantined) |
| S12-B172 | p.856-p.860 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.6 Prasad Vidhaan temple-only rules quarantined) |
| S12-B173 | p.861-p.865 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.6 Prasad Vidhaan temple-only rules quarantined) |
| S12-B174 | p.866-p.870 | DONE | 1 | 0 | 0 | 1 | NO_RULES (Glossary & Disclaimer); RULE-BK06-0032 |
| S12-B175 | p.871-p.875 | DONE | 0 | 0 | 0 | 0 | Ch.7 Dwar Nirman (alignment/32-pada/ratios/Dvar Vedh; muhurat quarantined) |
| S12-B176 | p.876-p.880 | DONE | 0 | 0 | 0 | 0 | Ch.7 Dwar Nirman (alignment/32-pada/ratios/Dvar Vedh; muhurat quarantined) |
| S12-B177 | p.881-p.885 | DONE | 0 | 0 | 0 | 0 | Ch.7 Dwar Nirman (alignment/32-pada/ratios/Dvar Vedh; muhurat quarantined) |
| S12-B178 | p.886-p.890 | DONE | 0 | 0 | 0 | 0 | Ch.7 Dwar Nirman (alignment/32-pada/ratios/Dvar Vedh; muhurat quarantined) |
| S12-B179 | p.891-p.895 | DONE | 0 | 0 | 0 | 0 | Ch.7 Dwar Nirman (alignment/32-pada/ratios/Dvar Vedh; muhurat quarantined) |
| S12-B180 | p.896-p.900 | DONE | 0 | 0 | 0 | 0 | Ch.7 Dwar Nirman (alignment/32-pada/ratios/Dvar Vedh; muhurat quarantined) |
| S12-B181 | p.901-p.905 | DONE | 0 | 0 | 0 | 0 | Ch.7 Dwar Nirman (alignment/32-pada/ratios/Dvar Vedh; muhurat quarantined) |
| S12-B182 | p.906-p.910 | DONE | 0 | 0 | 0 | 0 | Ch.7 Dwar Nirman (alignment/32-pada/ratios/Dvar Vedh; muhurat quarantined) |
| S12-B183 | p.911-p.915 | DONE | 0 | 0 | 0 | 0 | Ch.7 Dwar Nirman (alignment/32-pada/ratios/Dvar Vedh; muhurat quarantined) |
| S12-B184 | p.916-p.920 | DONE | 0 | 0 | 0 | 0 | Ch.7 Dwar Nirman (alignment/32-pada/ratios/Dvar Vedh; muhurat quarantined) |
| S12-B185 | p.921-p.925 | DONE | 1 | 0 | 0 | 0 | Ch.7 Dwar Nirman (alignment/32-pada/ratios/Dvar Vedh; muhurat quarantined); RULE-BK06-0040 |
| S12-B186 | p.926-p.930 | DONE | 0 | 0 | 0 | 0 | Ch.7 Dwar Nirman (alignment/32-pada/ratios/Dvar Vedh; muhurat quarantined) |
| S12-B187 | p.931-p.935 | DONE | 1 | 0 | 0 | 1 | Ch.7 Dwar Nirman (alignment/32-pada/ratios/Dvar Vedh; muhurat quarantined); RULE-BK06-0025 |
| S12-B188 | p.936-p.940 | DONE | 0 | 0 | 0 | 0 | Ch.7 Dwar Nirman (alignment/32-pada/ratios/Dvar Vedh; muhurat quarantined) |
| S12-B189 | p.941-p.945 | DONE | 1 | 1 | 0 | 0 | Ch.7 Dwar Nirman (alignment/32-pada/ratios/Dvar Vedh; muhurat quarantined); RULE-BK06-0033 |
| S12-B190 | p.946-p.950 | DONE | 0 | 0 | 0 | 0 | Ch.7 Dwar Nirman (alignment/32-pada/ratios/Dvar Vedh; muhurat quarantined) |
| S12-B191 | p.951-p.955 | DONE | 1 | 0 | 0 | 1 | Ch.7 Dwar Nirman (alignment/32-pada/ratios/Dvar Vedh; muhurat quarantined); RULE-BK06-0034 |
| S12-B192 | p.956-p.960 | DONE | 2 | 1 | 0 | 1 | Ch.7 Dwar Nirman (alignment/32-pada/ratios/Dvar Vedh; muhurat quarantined); RULE-BK06-0037, RULE-BK06-0039 |
| S12-B193 | p.961-p.965 | DONE | 3 | 0 | 1 | 0 | Ch.7 Dwar Nirman (alignment/32-pada/ratios/Dvar Vedh; muhurat quarantined); RULE-BK06-0035, RULE-BK06-0036, RULE-BK06-0038 |
| S12-B194 | p.966-p.970 | DONE | 1 | 0 | 0 | 1 | Ch.7 Dwar Nirman (alignment/32-pada/ratios/Dvar Vedh; muhurat quarantined); RULE-BK06-0029 |
| S12-B195 | p.971-p.975 | DONE | 0 | 0 | 0 | 0 | Ch.7 Dwar Nirman (alignment/32-pada/ratios/Dvar Vedh; muhurat quarantined) |
| S12-B196 | p.976-p.980 | DONE | 0 | 0 | 0 | 0 | Ch.7 Dwar Nirman (alignment/32-pada/ratios/Dvar Vedh; muhurat quarantined) |
| S12-B197 | p.981-p.985 | DONE | 1 | 0 | 0 | 1 | NO_RULES (Glossary & Disclaimer); RULE-BK06-0046 |
| S12-B198 | p.986-p.990 | DONE | 0 | 0 | 0 | 0 | Ch.8 Jalashay Vichar (reservoir shapes/direction conflict; muhurat quarantined) |
| S12-B199 | p.991-p.995 | DONE | 0 | 0 | 0 | 0 | Ch.8 Jalashay Vichar (reservoir shapes/direction conflict; muhurat quarantined) |
| S12-B200 | p.996-p.1000 | DONE | 1 | 1 | 0 | 0 | Ch.8 Jalashay Vichar (reservoir shapes/direction conflict; muhurat quarantined); RULE-BK06-0047 |
| S12-B201 | p.1001-p.1005 | DONE | 0 | 0 | 0 | 0 | Ch.8 Jalashay Vichar (reservoir shapes/direction conflict; muhurat quarantined) |
| S12-B202 | p.1006-p.1010 | DONE | 0 | 0 | 0 | 0 | Ch.8 Jalashay Vichar (reservoir shapes/direction conflict; muhurat quarantined) |
| S12-B203 | p.1011-p.1015 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Glossary & Disclaimer) |
| S12-B204 | p.1016-p.1020 | DONE | 1 | 0 | 0 | 1 | Ch.9 Vriksh Chedan Vidi (timber limit/felling direction; rituals quarantined); RULE-BK06-0015 |
| S12-B205 | p.1021-p.1025 | DONE | 0 | 0 | 0 | 0 | Ch.9 Vriksh Chedan Vidi (timber limit/felling direction; rituals quarantined) |
| S12-B206 | p.1026-p.1030 | DONE | 0 | 0 | 0 | 0 | Ch.9 Vriksh Chedan Vidi (timber limit/felling direction; rituals quarantined) |
| S12-B207 | p.1031-p.1035 | DONE | 0 | 0 | 0 | 0 | Ch.9 Vriksh Chedan Vidi (timber limit/felling direction; rituals quarantined) |
| S12-B208 | p.1036-p.1040 | DONE | 0 | 0 | 0 | 0 | Ch.9 Vriksh Chedan Vidi (timber limit/felling direction; rituals quarantined) |
| S12-B209 | p.1041-p.1045 | DONE | 1 | 0 | 0 | 0 | Ch.9 Vriksh Chedan Vidi (timber limit/felling direction; rituals quarantined); RULE-BK06-0016 |
| S12-B210 | p.1046-p.1050 | DONE | 0 | 0 | 0 | 0 | Ch.9 Vriksh Chedan Vidi (timber limit/felling direction; rituals quarantined) |
| S12-B211 | p.1051-p.1055 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Glossary & Disclaimer) |
| S12-B212 | p.1056-p.1060 | DONE | 0 | 0 | 0 | 0 | Ch.10 Griha Pravesh (sleep head directions/bed ratios; ceremony/muhurat quarantined) |
| S12-B213 | p.1061-p.1065 | DONE | 0 | 0 | 0 | 0 | Ch.10 Griha Pravesh (sleep head directions/bed ratios; ceremony/muhurat quarantined) |
| S12-B214 | p.1066-p.1070 | DONE | 0 | 0 | 0 | 0 | Ch.10 Griha Pravesh (sleep head directions/bed ratios; ceremony/muhurat quarantined) |
| S12-B215 | p.1071-p.1075 | DONE | 0 | 0 | 0 | 0 | Ch.10 Griha Pravesh (sleep head directions/bed ratios; ceremony/muhurat quarantined) |
| S12-B216 | p.1076-p.1080 | DONE | 0 | 0 | 0 | 0 | Ch.10 Griha Pravesh (sleep head directions/bed ratios; ceremony/muhurat quarantined) |
| S12-B217 | p.1081-p.1085 | DONE | 0 | 0 | 0 | 0 | Ch.10 Griha Pravesh (sleep head directions/bed ratios; ceremony/muhurat quarantined) |
| S12-B218 | p.1086-p.1090 | DONE | 0 | 0 | 0 | 0 | Ch.10 Griha Pravesh (sleep head directions/bed ratios; ceremony/muhurat quarantined) |
| S12-B219 | p.1091-p.1095 | DONE | 1 | 1 | 0 | 0 | Ch.10 Griha Pravesh (sleep head directions/bed ratios; ceremony/muhurat quarantined); RULE-BK06-0031 |
| S12-B220 | p.1096-p.1100 | DONE | 0 | 0 | 0 | 0 | Ch.10 Griha Pravesh (sleep head directions/bed ratios; ceremony/muhurat quarantined) |
| S12-B221 | p.1101-p.1105 | DONE | 0 | 0 | 0 | 0 | Ch.10 Griha Pravesh (sleep head directions/bed ratios; ceremony/muhurat quarantined) |
| S12-B222 | p.1106-p.1110 | DONE | 0 | 0 | 0 | 0 | Ch.10 Griha Pravesh (sleep head directions/bed ratios; ceremony/muhurat quarantined) |
| S12-B223 | p.1111-p.1115 | DONE | 0 | 0 | 0 | 0 | Ch.10 Griha Pravesh (sleep head directions/bed ratios; ceremony/muhurat quarantined) |
| S12-B224 | p.1116-p.1120 | DONE | 0 | 0 | 0 | 0 | Ch.10 Griha Pravesh (sleep head directions/bed ratios; ceremony/muhurat quarantined) |
| S12-B225 | p.1121-p.1125 | DONE | 0 | 0 | 0 | 0 | Ch.10 Griha Pravesh (sleep head directions/bed ratios; ceremony/muhurat quarantined) |
| S12-B226 | p.1126-p.1130 | DONE | 0 | 0 | 0 | 0 | Ch.10 Griha Pravesh (sleep head directions/bed ratios; ceremony/muhurat quarantined) |
| S12-B227 | p.1131-p.1135 | DONE | 0 | 0 | 0 | 0 | Ch.10 Griha Pravesh (sleep head directions/bed ratios; ceremony/muhurat quarantined) |
| S12-B228 | p.1136-p.1140 | DONE | 0 | 0 | 0 | 0 | Ch.10 Griha Pravesh (sleep head directions/bed ratios; ceremony/muhurat quarantined) |
| S12-B229 | p.1141-p.1145 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Glossary & Disclaimer) |
| S12-B230 | p.1146-p.1150 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.11 Durglakshan fort-only rules/rituals quarantined) |
| S12-B231 | p.1151-p.1155 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.11 Durglakshan fort-only rules/rituals quarantined) |
| S12-B232 | p.1156-p.1160 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.11 Durglakshan fort-only rules/rituals quarantined) |
| S12-B233 | p.1161-p.1165 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.11 Durglakshan fort-only rules/rituals quarantined) |
| S12-B234 | p.1166-p.1170 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.11 Durglakshan fort-only rules/rituals quarantined) |
| S12-B235 | p.1171-p.1175 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.11 Durglakshan fort-only rules/rituals quarantined) |
| S12-B236 | p.1176-p.1180 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.11 Durglakshan fort-only rules/rituals quarantined) |
| S12-B237 | p.1181-p.1185 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Ch.11 Durglakshan fort-only rules/rituals quarantined) |
| S12-B238 | p.1186-p.1190 | DONE | 0 | 0 | 0 | 0 | Ch.12 Shailyodwar (7-ft clearing/remedy; ritual prose quarantined) |
| S12-B239 | p.1191-p.1195 | DONE | 0 | 0 | 0 | 0 | Ch.12 Shailyodwar (7-ft clearing/remedy; ritual prose quarantined) |
| S12-B240 | p.1196-p.1200 | DONE | 0 | 0 | 0 | 0 | Ch.12 Shailyodwar (7-ft clearing/remedy; ritual prose quarantined) |
| S12-B241 | p.1201-p.1205 | DONE | 0 | 0 | 0 | 0 | Ch.12 Shailyodwar (7-ft clearing/remedy; ritual prose quarantined) |
| S12-B242 | p.1206-p.1210 | DONE | 1 | 0 | 0 | 1 | Ch.12 Shailyodwar (7-ft clearing/remedy; ritual prose quarantined); RULE-BK06-0054 |
| S12-B243 | p.1211-p.1215 | DONE | 0 | 0 | 0 | 0 | Ch.12 Shailyodwar (7-ft clearing/remedy; ritual prose quarantined) |
| S12-B244 | p.1216-p.1220 | DONE | 0 | 0 | 0 | 0 | Ch.12 Shailyodwar (7-ft clearing/remedy; ritual prose quarantined) |
| S12-B245 | p.1221-p.1225 | DONE | 0 | 0 | 0 | 0 | Ch.12 Shailyodwar (7-ft clearing/remedy; ritual prose quarantined) |
| S12-B246 | p.1226-p.1230 | DONE | 0 | 0 | 0 | 0 | Ch.12 Shailyodwar (7-ft clearing/remedy; ritual prose quarantined) |
| S12-B247 | p.1231-p.1235 | DONE | 0 | 0 | 0 | 0 | Ch.12 Shailyodwar (7-ft clearing/remedy; ritual prose quarantined) |
| S12-B248 | p.1236-p.1240 | DONE | 0 | 0 | 0 | 0 | Ch.12 Shailyodwar (7-ft clearing/remedy; ritual prose quarantined) |
| S12-B249 | p.1241-p.1245 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Glossary & Disclaimer) |
| S12-B250 | p.1246-p.1250 | DONE | 1 | 0 | 0 | 1 | Ch.13 Griha Vedh Vichar (16 flaws/Brahm Vedh/buffers/trees/flags); RULE-BK06-0018 |
| S12-B251 | p.1251-p.1255 | DONE | 0 | 0 | 0 | 0 | Ch.13 Griha Vedh Vichar (16 flaws/Brahm Vedh/buffers/trees/flags) |
| S12-B252 | p.1256-p.1260 | DONE | 0 | 0 | 0 | 0 | Ch.13 Griha Vedh Vichar (16 flaws/Brahm Vedh/buffers/trees/flags) |
| S12-B253 | p.1261-p.1265 | DONE | 1 | 1 | 0 | 0 | Ch.13 Griha Vedh Vichar (16 flaws/Brahm Vedh/buffers/trees/flags); RULE-BK06-0019 |
| S12-B254 | p.1266-p.1270 | DONE | 1 | 1 | 0 | 0 | Ch.13 Griha Vedh Vichar (16 flaws/Brahm Vedh/buffers/trees/flags); RULE-BK06-0020 |
| S12-B255 | p.1271-p.1275 | DONE | 1 | 0 | 0 | 0 | Ch.13 Griha Vedh Vichar (16 flaws/Brahm Vedh/buffers/trees/flags); RULE-BK06-0024 |
| S12-B256 | p.1276-p.1280 | DONE | 1 | 0 | 1 | 0 | Ch.13 Griha Vedh Vichar (16 flaws/Brahm Vedh/buffers/trees/flags); RULE-BK06-0021 |
| S12-B257 | p.1281-p.1285 | DONE | 0 | 0 | 0 | 0 | Ch.13 Griha Vedh Vichar (16 flaws/Brahm Vedh/buffers/trees/flags) |
| S12-B258 | p.1286-p.1290 | DONE | 0 | 0 | 0 | 0 | Ch.13 Griha Vedh Vichar (16 flaws/Brahm Vedh/buffers/trees/flags) |
| S12-B259 | p.1291-p.1295 | DONE | 1 | 0 | 0 | 0 | Ch.13 Griha Vedh Vichar (16 flaws/Brahm Vedh/buffers/trees/flags); RULE-BK06-0017 |
| S12-B260 | p.1296-p.1300 | DONE | 0 | 0 | 0 | 0 | Ch.13 Griha Vedh Vichar (16 flaws/Brahm Vedh/buffers/trees/flags) |
| S12-B261 | p.1301-p.1305 | DONE | 1 | 0 | 0 | 1 | Ch.13 Griha Vedh Vichar (16 flaws/Brahm Vedh/buffers/trees/flags); RULE-BK06-0022 |
| S12-B262 | p.1306-p.1310 | DONE | 0 | 0 | 0 | 0 | Ch.13 Griha Vedh Vichar (16 flaws/Brahm Vedh/buffers/trees/flags) |
| S12-B263 | p.1311-p.1315 | DONE | 2 | 0 | 0 | 0 | Ch.13 Griha Vedh Vichar (16 flaws/Brahm Vedh/buffers/trees/flags); RULE-BK06-0023, RULE-BK06-0055 |
| S12-B264 | p.1316-p.1320 | DONE | 1 | 0 | 0 | 0 | Ch.13 Griha Vedh Vichar (16 flaws/Brahm Vedh/buffers/trees/flags); RULE-BK06-0048 |
| S12-B265 | p.1321-p.1325 | DONE | 0 | 0 | 0 | 0 | Ch.13 Griha Vedh Vichar (16 flaws/Brahm Vedh/buffers/trees/flags) |
| S12-B266 | p.1326-p.1330 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Glossary & Disclaimer) |
| S12-B267 | p.1331-p.1335 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Glossary & Disclaimer) |
| S12-B268 | p.1336-p.1339 | DONE | 0 | 0 | 0 | 0 | NO_RULES (Glossary & Disclaimer) |
