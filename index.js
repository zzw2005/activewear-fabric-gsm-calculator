"use strict";

/**
 * Activewear Fabric GSM, Roll Yield & Consumption Calculator
 * Live interactive tools: https://www.gzmaoxing.com/en/tools/
 */
const GARMENT_BASE_METERS = {
  leggings: 1.20,
  biker_shorts: 0.75,
  sports_bra: 0.55,
  swimsuit: 0.85,
  bikini: 0.50,
  sun_hoodie: 1.55,
  rash_guard: 1.45,
  active_tee: 0.95,
};

function gsmToOz(gsm) {
  return Number((gsm / 33.905747).toFixed(2));
}

function metersPerKg(gsm, widthCm = 160) {
  return Number((1000 / (gsm * (widthCm / 100))).toFixed(2));
}

function estimateBulkOrder({ garment = "leggings", qty = 300, gsm = 220, widthCm = 160, wastePct = 8, rollKg = 28 } = {}) {
  const base = GARMENT_BASE_METERS[garment] || 1.20;
  const unitM = base * (160 / widthCm) * (1 + wastePct / 100);
  const totalM = unitM * qty;
  const totalKg = (totalM * (gsm * (widthCm / 100))) / 1000;
  return {
    garment,
    qty,
    gsm,
    ozYd2: gsmToOz(gsm),
    widthCm,
    theoreticalMPerKg: metersPerKg(gsm, widthCm),
    metersPerGarment: Number(unitM.toFixed(2)),
    totalMeters: Math.round(totalM),
    totalKg: Math.round(totalKg),
    estimatedRolls: Math.max(1, Math.ceil(totalKg / rollKg)),
  };
}

module.exports = { GARMENT_BASE_METERS, gsmToOz, metersPerKg, estimateBulkOrder };
