"use strict";

/**
 * Activewear Knit & 4-Way Stretch Woven Fabric GSM, Roll Yield & Consumption Calculator
 * Aligned with the 41-style stocked catalog (23 circular knits + 18 stretch wovens NS312-NS329)
 * from Maoxing Textile & Dyeing.
 *
 * Live interactive tools (18 tools x 6 languages):
 * - EN: https://www.gzmaoxing.com/en/tools/
 * - ZH: https://www.gzmaoxing.com/fabric-tools/
 * - ES: https://www.gzmaoxing.com/es/tools/
 * - DE: https://www.gzmaoxing.com/de/tools/
 * - FR: https://www.gzmaoxing.com/fr/tools/
 * - PT: https://www.gzmaoxing.com/pt/tools/
 */
const GARMENT_BASE_METERS = {
  // Circular-knit activewear & swimwear presets (typical width 160-170 cm)
  leggings: 1.20,
  biker_shorts: 0.75,
  sports_bra: 0.55,
  swimsuit: 0.85,
  bikini: 0.50,
  sun_hoodie: 1.55,
  rash_guard: 1.45,
  active_tee: 0.95,
  // 4-way stretch woven outerwear & trousers presets (NS312-NS329, typical width 150-154 cm)
  hiking_pants: 1.35,
  commuter_trousers: 1.40,
  cargo_pants: 1.55,
  windbreaker: 1.65,
  softshell_jacket: 1.75,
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

function estimateRollShipping({ diameterCm = 25, lengthCm = 170, rollKg = 28, rolls = 10 } = {}) {
  const dm = diameterCm / 100;
  const lm = lengthCm / 100;
  const boxCbm = dm * dm * lm;
  const cylCbm = Math.PI * (dm / 2) * (dm / 2) * lm;
  const stackCbm = cylCbm / 0.9069;
  const courierVolKg = (diameterCm * diameterCm * lengthCm) / 5000;
  const airVolKg = (diameterCm * diameterCm * lengthCm) / 6000;
  const r20Lo = Math.max(1, Math.floor(28 / boxCbm));
  const r20Hi = Math.max(r20Lo, Math.floor(28 / (stackCbm * 1.03)));
  const r40Lo = Math.max(1, Math.floor(68 / boxCbm));
  const r40Hi = Math.max(r40Lo, Math.floor(68 / (stackCbm * 1.03)));
  return {
    diameterCm,
    lengthCm,
    rollKg,
    rolls,
    forwarderBoxCbmPerRoll: Number(boxCbm.toFixed(4)),
    cylinderNetCbmPerRoll: Number(cylCbm.toFixed(4)),
    batchLclCbm: Number((boxCbm * rolls).toFixed(2)),
    batchStaggeredCbm: Number((stackCbm * rolls).toFixed(2)),
    batchGrossKg: Number((rollKg * rolls).toFixed(1)),
    courierVolKgPerRoll: Number(courierVolKg.toFixed(2)),
    airVolKgPerRoll: Number(airVolKg.toFixed(2)),
    billableBasisCourier: rollKg >= courierVolKg ? "actual_weight" : "volumetric_weight",
    billableBasisAir: rollKg >= airVolKg ? "actual_weight" : "volumetric_weight",
    est20gpRolls: `${r20Lo}-${r20Hi}`,
    est40hqRolls: `${r40Lo}-${r40Hi}`,
  };
}

module.exports = { GARMENT_BASE_METERS, gsmToOz, metersPerKg, estimateBulkOrder, estimateRollShipping };
