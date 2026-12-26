#!/usr/bin/env python3
"""Zero-dependency Activewear & Stretch Woven Fabric GSM, Roll Yield & CBM Calculator.

Aligned with the 41-style stocked roll fabric catalog (23 circular knits + 18 four-way
stretch wovens NS312-NS329) from Maoxing Textile & Dyeing.

Live interactive web tools (18 tools x 6 languages):
- EN: https://www.gzmaoxing.com/en/tools/
- ZH: https://www.gzmaoxing.com/fabric-tools/
- ES: https://www.gzmaoxing.com/es/tools/
- DE: https://www.gzmaoxing.com/de/tools/
- FR: https://www.gzmaoxing.com/fr/tools/
- PT: https://www.gzmaoxing.com/pt/tools/
"""
import argparse
import math

GARMENT_BASE_METERS_AT_160CM = {
    # Circular-knit activewear & swimwear presets (typical width 160-170 cm)
    "leggings": 1.20,
    "biker_shorts": 0.75,
    "sports_bra": 0.55,
    "swimsuit": 0.85,
    "bikini": 0.50,
    "sun_hoodie": 1.55,
    "rash_guard": 1.45,
    "active_tee": 0.95,
    # 4-way stretch woven outerwear & trousers presets (NS312-NS329, typical width 150-154 cm)
    "hiking_pants": 1.35,
    "commuter_trousers": 1.40,
    "cargo_pants": 1.55,
    "windbreaker": 1.65,
    "softshell_jacket": 1.75,
}


def gsm_to_oz(gsm: float) -> float:
    return round(gsm / 33.905747, 2)


def meters_per_kg(gsm: float, width_cm: float) -> float:
    g_per_m = gsm * (width_cm / 100.0)
    return round(1000.0 / g_per_m, 2)


def estimate_bulk(
    garment: str,
    qty: int,
    gsm: float,
    width_cm: float = 160.0,
    waste_pct: float = 8.0,
    roll_kg: float = 28.0,
) -> dict:
    base_m = GARMENT_BASE_METERS_AT_160CM[garment]
    unit_m = base_m * (160.0 / width_cm) * (1.0 + waste_pct / 100.0)
    total_m = unit_m * qty
    total_kg = total_m * (gsm * (width_cm / 100.0)) / 1000.0
    rolls = max(1, math.ceil(total_kg / roll_kg))
    return {
        "garment": garment,
        "qty": qty,
        "gsm": gsm,
        "oz_yd2": gsm_to_oz(gsm),
        "width_cm": width_cm,
        "theoretical_m_per_kg": meters_per_kg(gsm, width_cm),
        "meters_per_garment": round(unit_m, 2),
        "total_meters": round(total_m, 1),
        "total_kg": round(total_kg, 1),
        "estimated_rolls": rolls,
    }


def estimate_roll_shipping(
    diameter_cm: float = 25.0,
    length_cm: float = 170.0,
    roll_kg: float = 28.0,
    rolls: int = 10,
) -> dict:
    """Calculate cylindrical vs. bounding-box CBM, volumetric weight & container fit.

    Standard ~28 kg fabric roll packing uses a 25 cm nominal diameter (0.0834 CBM net
    cylinder / 0.1063 CBM forwarder box) and 30 cm volumetric ceiling at ~170 cm length
    (20GP ~260-295 rolls; 40HQ ~665-715 rolls).
    """
    dm = diameter_cm / 100.0
    lm = length_cm / 100.0
    box_cbm = dm * dm * lm
    cyl_cbm = math.pi * (dm / 2.0) ** 2 * lm
    stack_cbm = cyl_cbm / 0.9069
    courier_vol_kg = (diameter_cm * diameter_cm * length_cm) / 5000.0
    air_vol_kg = (diameter_cm * diameter_cm * length_cm) / 6000.0
    r20_lo = max(1, math.floor(28.0 / box_cbm))
    r20_hi = max(r20_lo, math.floor(28.0 / (stack_cbm * 1.03)))
    r40_lo = max(1, math.floor(68.0 / box_cbm))
    r40_hi = max(r40_lo, math.floor(68.0 / (stack_cbm * 1.03)))
    return {
        "diameter_cm": diameter_cm,
        "length_cm": length_cm,
        "roll_kg": roll_kg,
        "rolls": rolls,
        "forwarder_box_cbm_per_roll": round(box_cbm, 4),
        "cylinder_net_cbm_per_roll": round(cyl_cbm, 4),
        "batch_lcl_cbm": round(box_cbm * rolls, 2),
        "batch_staggered_cbm": round(stack_cbm * rolls, 2),
        "batch_gross_kg": round(roll_kg * rolls, 1),
        "courier_vol_kg_per_roll": round(courier_vol_kg, 2),
        "air_vol_kg_per_roll": round(air_vol_kg, 2),
        "billable_basis_courier": "actual_weight" if roll_kg >= courier_vol_kg else "volumetric_weight",
        "billable_basis_air": "actual_weight" if roll_kg >= air_vol_kg else "volumetric_weight",
        "est_20gp_rolls": f"{r20_lo}-{r20_hi}",
        "est_40hq_rolls": f"{r40_lo}-{r40_hi}",
    }


def main():
    p = argparse.ArgumentParser(
        description="Activewear Knit & 4-Way Stretch Woven Fabric GSM, Consumption & Roll CBM Calculator"
    )
    p.add_argument("--gsm", type=float, default=220)
    p.add_argument("--width", type=float, default=160)
    p.add_argument("--garment", choices=sorted(GARMENT_BASE_METERS_AT_160CM), default="leggings")
    p.add_argument("--qty", type=int, default=300)
    p.add_argument("--waste", type=float, default=8.0)
    p.add_argument("--roll-cbm", action="store_true", help="Calculate fabric roll CBM, volumetric weight & container fit")
    p.add_argument("--diameter", type=float, default=25.0, help="Roll diameter in cm (25 nominal, 30 volumetric ceiling)")
    p.add_argument("--length", type=float, default=170.0)
    p.add_argument("--roll-kg", type=float, default=28.0)
    p.add_argument("--rolls", type=int, default=10)
    a = p.parse_args()
    res = (
        estimate_roll_shipping(a.diameter, a.length, a.roll_kg, a.rolls)
        if a.roll_cbm
        else estimate_bulk(a.garment, a.qty, a.gsm, a.width, a.waste, a.roll_kg)
    )
    for k, v in res.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
