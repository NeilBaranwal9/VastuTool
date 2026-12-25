// Presentation-only architectural paint catalog for canonical ColorFamily enums (ADR-007).
// Zero effect on vastu_core deterministic rule math or verdicts.

export const PAINT_CATALOG = {
  WHITE: { name: "Alabaster White", hex: "#F4F6F8" },
  OFF_WHITE: { name: "Soft Ivory", hex: "#ECE9E1" },
  CREAM: { name: "Warm Cream", hex: "#EFE6D5" },
  YELLOW: { name: "Sandstone Yellow", hex: "#D6B263" },
  ORANGE: { name: "Warm Ochre", hex: "#CC7A48" },
  RED: { name: "Terracotta Red", hex: "#B85450" },
  PINK: { name: "Dusty Rose", hex: "#C48B92" },
  GREEN: { name: "Muted Sage", hex: "#5F8B78" },
  BLUE: { name: "Slate Cobalt", hex: "#3B6285" },
  INDIGO: { name: "Deep Indigo", hex: "#3F4B7A" },
  VIOLET: { name: "Muted Plum", hex: "#7A5F8C" },
  BROWN: { name: "Walnut Earth", hex: "#7D5A44" },
  GREY: { name: "Stone Grey", hex: "#7B8794" },
  BLACK: { name: "Charcoal", hex: "#232830" },
  METALLIC_GOLD: { name: "Brushed Brass", hex: "#C5A875" },
  METALLIC_SILVER: { name: "Brushed Silver", hex: "#B8C2CC" },
  METALLIC_COPPER: { name: "Burnished Copper", hex: "#B87352" },
  OTHER: { name: "Neutral Putty", hex: "#8B867C" },
};

const NEUTRAL_ALTERNATIVES = new Set(["CREAM", "OFF_WHITE", "WHITE", "GREY", "BROWN"]);

export function getSwatchMeta(family) {
  const key = String(family || "OTHER").toUpperCase();
  const entry = PAINT_CATALOG[key] || PAINT_CATALOG.OTHER;
  return { code: key, name: entry.name, hex: entry.hex };
}

export function getSwatchHex(family) {
  return getSwatchMeta(family).hex;
}

export function classifyRoomSwatches(roomRec) {
  const allowedRaw = [...new Set((roomRec?.allowed_colors || []).map((c) => String(c).toUpperCase()))];
  const forbiddenRaw = [...new Set((roomRec?.forbidden_colors || []).map((c) => String(c).toUpperCase()))];
  const forbiddenSet = new Set(forbiddenRaw);

  const recommended = [];
  const alternative = [];
  allowedRaw.forEach((code, idx) => {
    if (forbiddenSet.has(code)) return;
    const item = getSwatchMeta(code);
    const isSecondary = idx >= 2 && NEUTRAL_ALTERNATIVES.has(code);
    if (isSecondary) alternative.push(item);
    else recommended.push(item);
  });

  if (alternative.length === 0) {
    for (const neutral of ["CREAM", "OFF_WHITE", "WHITE"]) {
      if (!forbiddenSet.has(neutral) && !recommended.some((r) => r.code === neutral)) {
        alternative.push(getSwatchMeta(neutral));
      }
    }
  }
  if (alternative.length === 0 && recommended.length > 1) {
    alternative.push(recommended.pop());
  }

  const incompatible = forbiddenRaw.map((code) => getSwatchMeta(code));
  return { recommended, alternative, incompatible };
}
