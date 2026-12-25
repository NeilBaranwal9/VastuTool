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
