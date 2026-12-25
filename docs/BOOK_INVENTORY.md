# Source Book Inventory

| Book ID | Title | Author | Source PDF | PDF Pages | Split OCR Pages | OCR Engine | Low-Text Pages | Tradition Profile | Stage |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `BK-01` | *Handbook of Vastu* | B. Niranjan Babu | `books/BK-01_handbook_of_vastu.pdf` | 80 (all landscape spreads) | 160 (`page_001.txt`–`page_160.txt`) | `rapidocr-onnxruntime` (216 DPI, adaptive gutter split) | 9 (`1, 5, 7, 11, 81, 111, 125, 142, 160`; `5.63%`) | `BK-01:Classical_8Dir_NiranjanBabu` | Stage 1 |

| `BK-02` | *16-Zone Vastu Shastra & Remedial Audit Reference (MahaVastu Method)* | Sample Audit Reference (`BK-02`) | `books/BK-02_16zone_vastu_reference.pdf` | 83 (all portrait A4 native text) | 83 (`page_001.txt`–`page_083.txt`, unsplit `FULL`) | Native PyMuPDF (`ocr=0`) | 0 (`0.00%`) | `BK-02:Modern_16Zone_32Entrance` | Stage 2 |

| `BK-03` | *Elemental Balancing Through Colours in Vastu Shastra (Journal Paper)* | Journal Paper (`BK-03`) | `books/BK-03_elemental_color_balancing.pdf` | 10 (portrait A4 journal paper) | 10 (`page_001.txt`–`page_010.txt`, `FULL`) | Native PyMuPDF + embedded image RapidOCR (`native=3`, `native+image_ocr=7`, `ocr=0`) | 0 (`0.00%`) | `BK-03:Modern_16Zone_ElementalColor` | Stage 3 |
| `BK-04` | *Correct Vastu Energy Zone Gridding Methodology (IJSREM Paper)* | IJSREM Paper (`BK-04`) | `books/BK-04_gridding_methodology.pdf` | 5 | 5 (`page_001.txt`–`page_005.txt`, `FULL`) | Native PyMuPDF + embedded image RapidOCR (`native=0`, `native+image_ocr=5`, `ocr=0`) | 0 (`0.00%`) | `BK-04:Geometric_Gridding_Methodology` | Stage 4 |
| `BK-05` | *AppliedVastu Flat & Apartment Vastu Reference* | AppliedVastu (`BK-05`) | `books/BK-05_appliedvastu_flats.pdf` | 37 | 37 (`page_001.txt`–`page_037.txt`, `FULL`) | Native PyMuPDF + embedded image RapidOCR (`native=26`, `native+image_ocr=11`, `ocr=0`) | 0 (`0.00%`) | `BK-05:Modern_Apartment_AppliedVastu` | Stage 5 |