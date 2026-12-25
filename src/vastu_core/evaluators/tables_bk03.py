"""Source-grounded lookup tables for BK-03 (Tables 2.12, 2.13, 2.14, 2.15)."""

from __future__ import annotations

from typing import Mapping, Tuple

# Table 2.12 — Pancha Tattva element specifications (RULE-BK03-0002..0005)
BK03_ELEMENT_PROPS: Mapping[str, Mapping[str, str]] = {
    "FIRE": {"color": "RED", "shape": "TRIANGLE"},
    "EARTH": {"color": "YELLOW", "shape": "SQUARE"},
    "WATER": {"color": "BLUE", "shape": "WAVES"},
    "SPACE": {"color": "WHITE", "shape": "CIRCULAR"},
    "AIR": {"color": "GREEN", "shape": "RECTANGULAR"},
}

# RULE-BK03-0006 creation 5-cycle: SPACE -> WATER -> AIR -> FIRE -> EARTH -> SPACE
BK03_CREATES: Mapping[str, str] = {
    "SPACE": "WATER",
    "WATER": "AIR",
    "AIR": "FIRE",
    "FIRE": "EARTH",
    "EARTH": "SPACE",
}
BK03_PARENT: Mapping[str, str] = {v: k for k, v in BK03_CREATES.items()}

# RULE-BK03-0007 destruction & symmetric anti-element pairs
BK03_DESTROYS: Mapping[str, Tuple[str, ...]] = {
    "EARTH": ("WATER",),
    "WATER": ("FIRE",),
    "FIRE": ("SPACE",),
    "SPACE": (),
    "AIR": (),
}
BK03_ANTI_PAIRS: frozenset[frozenset[str]] = frozenset(
    {
        frozenset({"WATER", "FIRE"}),
        frozenset({"WATER", "EARTH"}),
        frozenset({"AIR", "SPACE"}),
        frozenset({"FIRE", "SPACE"}),
    }
)

# Color-family -> elemental mapping used by RULE-BK03-0001 and RULE-BK03-0022
COLOR_TO_ELEMENT_BK03: Mapping[str, str] = {
    "RED": "FIRE",
    "ORANGE": "FIRE",
    "PINK": "FIRE",
    "YELLOW": "EARTH",
    "BROWN": "EARTH",
    "BLUE": "WATER",
    "BLACK": "WATER",
    "INDIGO": "WATER",
    "WHITE": "SPACE",
    "OFF_WHITE": "SPACE",
    "GREY": "SPACE",
    "GREEN": "AIR",
}

# Explicit 16-zone suitability matrices (RULE-BK03-0016..RULE-BK03-0021, [BK-03 | p.007-008])
BK03_COLOR_MATRICES: Mapping[str, Mapping[str, frozenset[str]]] = {
    "BLUE": {
        "allow": frozenset({"N", "NNE", "NE", "ENE", "E", "ESE", "WSW", "W", "WNW", "NW", "NNW"}),
        "forbid": frozenset({"SE", "SSE", "S", "SSW", "SW"}),
    },
    "GREEN": {
        "allow": frozenset({"N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE", "S", "NNW"}),
        "forbid": frozenset({"SSW", "SW", "WSW", "W", "WNW", "NW"}),
    },
    "RED": {
        "allow": frozenset({"ENE", "E", "ESE", "SE", "SSE", "S", "SSW", "SW"}),
        "forbid": frozenset({"N", "NNE", "NE", "WSW", "W", "WNW", "NW", "NNW"}),
    },
    "YELLOW": {
        "allow": frozenset({"SE", "SSE", "S", "SSW", "WSW", "W", "WNW", "NW"}),
        "forbid": frozenset({"N", "NNE", "NE", "ENE", "E", "ESE", "NNW"}),
    },
    "WHITE": {
        "allow": frozenset({"N", "NNE", "NE", "SW", "WSW", "W", "WNW", "NW", "NNW"}),
        "forbid": frozenset({"ENE", "E", "ESE", "SE", "SSE", "S", "SSW"}),
    },
}

# Table 2.15 — Complete 32 entrance pada verdicts (RULE-BK03-0011..RULE-BK03-0014)
BK03_PADA_VERDICTS: Mapping[str, Tuple[str, str]] = {
    "E1": ("DEFECT", "Fire, unexpected losses, and accidents"),
    "E2": ("CONDITIONAL", "Wasteful expenditure; higher probability of baby girls"),
    "E3": ("IDEAL", "Money, profits, cash flow, and work/life success"),
    "E4": ("IDEAL", "Support of government, officials, and authoritative figures"),
    "E5": ("DEFECT", "Mental strain, short-temper, and hot-headed behaviour"),
    "E6": ("DEFECT", "Unreliability; occupants fail to keep their word"),
    "E7": ("DEFECT", "Insensitivity towards others and creating nuisance"),
    "E8": ("DEFECT", "Financial losses, burglary, and finance problems"),
    "S1": ("DEFECT", "Boys/children prone to family discord and parent problems"),
    "S2": ("IDEAL", "Momentum and success; benefits public relations (PR) work"),
    "S3": ("IDEAL", "Prosperity, sharpness, and getting work done easily"),
    "S4": ("IDEAL", "Industrial work; families seeking more sons"),
    "S5": ("DEFECT", "Zero results from talks; loan tension, seldom debt-free"),
    "S6": ("DEFECT", "Absolute poverty"),
    "S7": ("DEFECT", "Disheartened attitude, wastage of resources, despair"),
    "S8": ("DEFECT", "Loss of emotional health and profitable relationships; isolation"),
    "W1": ("DEFECT", "Declining life span, finances, and cash flow"),
    "W2": ("DEFECT", "Emotional/mental/physical instability, paranoia, hypochondria"),
    "W3": ("IDEAL", "Growth, prosperity, and love"),
    "W4": ("ACCEPTABLE", "Neutral zone (neither prosperity nor losses)"),
    "W5": ("DEFECT", "Perfectionism leading to delusional/unrealistic gains"),
    "W6": ("DEFECT", "Depression, anxiety, and mental disorders"),
    "W7": ("DEFECT", "Addiction to harmful things and loss of happiness"),
    "W8": ("DEFECT", "Unfair means and illegal matters"),
    "N1": ("DEFECT", "Paranoia and apprehension toward everyone"),
    "N2": ("DEFECT", "Insecurity, fear of enemies, feeling of jealousy"),
    "N3": ("IDEAL", "Birth of boys and abundant money"),
    "N4": ("IDEAL", "Abundant money (earned, won, or inherited)"),
    "N5": ("IDEAL", "Religiousness with non-harming attitude"),
    "N6": ("DEFECT", "Poor social connection; obstinate and rude nature"),
    "N7": ("DEFECT", "Challenges for girls, unlawful/unfair means, dishonour"),
    "N8": ("IDEAL", "Higher bank balance"),
}
