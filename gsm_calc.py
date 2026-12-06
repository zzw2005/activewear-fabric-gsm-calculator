#!/usr/bin/env python3
"""Zero-dependency Activewear Fabric GSM, Roll Yield & Consumption Calculator.

Live interactive version: https://www.gzmaoxing.com/en/tools/gsm-to-oz-converter/
"""
import argparse
import math

GARMENT_BASE_METERS_AT_160CM = {
    "leggings": 1.20,
    "biker_shorts": 0.75,
    "sports_bra": 0.55,
    "swimsuit": 0.85,
    "bikini": 0.50,
    "sun_hoodie": 1.55,
    "rash_guard": 1.45,
    "active_tee": 0.95,
}


def gsm_to_oz(gsm: float) -> float:
    return round(gsm / 33.905747, 2)


def meters_per_kg(gsm: float, width_cm: float) -> float:
    g_per_m = gsm * (width_cm / 100.0)
    return round(1000.0 / g_per_m, 2)


def estimate_bulk(garment: str, qty: int, gsm: float, width_cm: float = 160.0, waste_pct: float = 8.0, roll_kg: float = 28.0) -> dict:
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


def main():
    p = argparse.ArgumentParser(description="Activewear Fabric GSM & Consumption Calculator")
    p.add_argument("--gsm", type=float, default=220)
    p.add_argument("--width", type=float, default=160)
    p.add_argument("--garment", choices=sorted(GARMENT_BASE_METERS_AT_160CM), default="leggings")
    p.add_argument("--qty", type=int, default=300)
    p.add_argument("--waste", type=float, default=8.0)
    a = p.parse_args()
    res = estimate_bulk(a.garment, a.qty, a.gsm, a.width, a.waste)
    for k, v in res.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
