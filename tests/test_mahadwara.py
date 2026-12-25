"""Tests for classical Mahadwara 9-division wall mapping (ADR-005 & ADR-006)."""

from __future__ import annotations

from vastu_core.geometry.mahadwara import (
    azimuth_to_dir_8,
    brahmasthana_ratio,
    classical_grid_cell,
    evaluate_mahadwara_division,
    is_in_brahmasthana,
    normalized_wall_pos_to_div9,
    zone_16_to_dir_8,
)


def test_adr005_clockwise_vs_counterclockwise_all_walls() -> None:
    # East part 4 (Indra, exalted CW) flips to 6 (non-exalted CCW)
    cw_e = evaluate_mahadwara_division("E", 4, counting_order="CLOCKWISE_PERIMETER")
    ccw_e = evaluate_mahadwara_division("E", 4, counting_order="COUNTERCLOCKWISE_PERIMETER")
    assert cw_e["effective_division_9"] == 4 and cw_e["deity"] == "Indra" and cw_e["exalted"] is True
    assert ccw_e["effective_division_9"] == 6 and ccw_e["exalted"] is False

    # South part 4 (Brihatakshata) flips to 6
    cw_s = evaluate_mahadwara_division("S", 4, counting_order="CLOCKWISE_PERIMETER")
    ccw_s = evaluate_mahadwara_division("S", 4, counting_order="COUNTERCLOCKWISE_PERIMETER")
    assert cw_s["deity"] == "Brihatakshata" and cw_s["exalted"] is True
    assert ccw_s["effective_division_9"] == 6 and ccw_s["exalted"] is False

    # West part 4 (Kusumadanta) & 5 (Varuna); reversal maps 1->9, 9->1
    assert evaluate_mahadwara_division("W", 4)["deity"] == "Kusumadanta"
    assert evaluate_mahadwara_division("W", 5)["deity"] == "Varuna"
    assert evaluate_mahadwara_division("W", 1, counting_order="COUNTERCLOCKWISE_PERIMETER")["effective_division_9"] == 9

    # North parts 3,4,5 (Mukhya, Bhallata, Soma)
    assert [evaluate_mahadwara_division("N", k)["deity"] for k in (3, 4, 5)] == ["Mukhya", "Bhallata", "Soma"]
    assert normalized_wall_pos_to_div9(0.35, "E", "CLOCKWISE_PERIMETER") == 4
    assert normalized_wall_pos_to_div9(0.35, "E", "COUNTERCLOCKWISE_PERIMETER") == 6


def test_adr006_kusumadanta_ch16_vs_sec_v_precedence() -> None:
    ch16 = evaluate_mahadwara_division(
        "N", 4, ch16_precedence="CHAPTER_16_CANON", asserted_square="KUSUMADANTA"
    )
    sec5 = evaluate_mahadwara_division(
        "N", 4, ch16_precedence="SEC_V_SAMPLE_PLANS", asserted_square="KUSUMADANTA"
    )
    assert ch16["verdict"] == "DEFECT" and ch16["exalted"] is False and ch16["internal_conflict"] == "OQ-047"
    assert sec5["verdict"] == "CONDITIONAL" and sec5["deity"] == "Kusumadanta" and sec5["internal_conflict"] == "OQ-047"


def test_classical_grid_and_dir8_helpers() -> None:
    verts = [(0.0, 0.0), (9.0, 0.0), (9.0, 9.0), (0.0, 9.0)]
    r, c = classical_grid_cell((4.5, 4.5), verts, grid_size=9)
    assert (r, c) == (4, 4)
    assert is_in_brahmasthana(r, c, 9) is True
    assert brahmasthana_ratio(9) == 9.0 / 81.0
    assert brahmasthana_ratio(8) == 4.0 / 64.0
    assert zone_16_to_dir_8("SSE") == "SE"
    assert zone_16_to_dir_8("NNW") == "N"
    assert azimuth_to_dir_8(355.0) == "N"
    assert azimuth_to_dir_8(135.0) == "SE"
