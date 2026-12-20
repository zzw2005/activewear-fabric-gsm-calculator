# Activewear Fabric GSM, Roll Yield & Garment Consumption Calculator

Lightweight, zero-dependency Python & JavaScript utilities for activewear brands, pattern makers, and textile buyers working with four-way stretch nylon-spandex and polyester-spandex weft-knit fabrics.

> **Interactive Web Page (`index.html`, GitHub Pages-ready):** [https://zzw2005.github.io/activewear-fabric-gsm-calculator/](https://zzw2005.github.io/activewear-fabric-gsm-calculator/)
>
> **Live Interactive Web Calculators (No Signup Required):**
> - [GSM to oz/yd² & Fabric Meters per Kg Converter](https://www.gzmaoxing.com/en/tools/gsm-to-oz-converter/)
> - [Activewear Garment Fabric Consumption & Roll Weight Calculator](https://www.gzmaoxing.com/en/tools/fabric-consumption-calculator/)
> - [Interactive 22-Stock Activewear & Swimwear Fabric Finder](https://www.gzmaoxing.com/en/tools/activewear-fabric-finder/)
> - [Knit Fabric GSM Weight Chart (120–320 GSM)](https://www.gzmaoxing.com/en/tools/fabric-gsm-chart/)
> - [Stock Color vs. Custom Dyeing MOQ & Lead Time Planner](https://www.gzmaoxing.com/en/tools/custom-dyeing-moq-planner/)
> - [Fabric Roll Volume (CBM), Volumetric Weight & 20GP/40HQ Container Calculator](https://www.gzmaoxing.com/en/tools/fabric-roll-cbm-calculator/)
> - [4-Way Stretch % & Negative Ease Pattern Calculator](https://www.gzmaoxing.com/en/tools/stretch-percentage-negative-ease-calculator/)
> - [Fabric Shrinkage % & Pattern Cutting Allowance Calculator](https://www.gzmaoxing.com/en/tools/fabric-shrinkage-calculator/)
> - [4-Point Fabric Inspection Score Calculator (ASTM D5430)](https://www.gzmaoxing.com/en/tools/fabric-4-point-inspection-calculator/)
> - [DTF & Sublimation Heat Press Settings Calculator for Nylon-Spandex](https://www.gzmaoxing.com/en/tools/heat-press-sublimation-calculator/)
> - [Squat-Proof Legging Opacity & Shade Sheer-Risk Calculator](https://www.gzmaoxing.com/en/tools/squat-proof-opacity-calculator/)
> - [Dye Lot, Lab-Dip & Delta E (ΔE) Commercial Shade Checker](https://www.gzmaoxing.com/en/tools/dye-lot-lab-dip-delta-e-checker/)
> - [Swimwear, Chlorine-Resistance & UPF 50+ Fabric Selector](https://www.gzmaoxing.com/en/tools/swimwear-chlorine-uv-fabric-selector/)
> - [Garments-Per-Roll & Marker Yield Calculator for Activewear](https://www.gzmaoxing.com/en/tools/marker-yield-size-run-calculator/)
> - [Activewear Compression Level & Elastane Recovery Selector](https://www.gzmaoxing.com/en/tools/compression-level-gsm-selector/)
> - [Fabric GSM Tolerance (±5%) & Roll Weight QC Checker](https://www.gzmaoxing.com/en/tools/fabric-gsm-tolerance-roll-weight-checker/)
> - [Stretch Fabric Needle, Thread & Stitch Selector](https://www.gzmaoxing.com/en/tools/stretch-fabric-needle-stitch-selector/)
> - [Pilling, Snagging & Martindale Abrasion Selector](https://www.gzmaoxing.com/en/tools/fabric-pilling-snagging-abrasion-selector/)
> - [All 18 Free Activewear & Swimwear Fabric Tools (6 Languages)](https://www.gzmaoxing.com/en/tools/)

## Formulas Included

1. **GSM to oz/yd²**:
   $$\text{oz/yd}^2 = \frac{\text{GSM}}{33.905747}$$
2. **Fabric Roll Yield (Meters per kg)**:
   $$\text{m/kg} = \frac{1000}{\text{GSM} \times \text{Width (m)}}$$
3. **Bulk Garment Consumption (kg & Rolls)**:
   $$\text{Total kg} = \text{Pieces} \times \text{Meters/Piece} \times (1 + \text{Waste\%}) \times \frac{\text{GSM} \times \text{Width (m)}}{1000}$$
4. **Fabric Roll Shipping Volume (CBM) & Volumetric Weight**:
   - Freight-forwarder bounding box (LCL): $\text{CBM}_{\text{box}} = D(\text{m})^2 \times L(\text{m})$ (standard $25 \times 170\text{ cm}$ roll = `0.1063 CBM`)
   - True cylindrical volume: $\text{CBM}_{\text{cyl}} = \pi \left(\frac{D}{2}\right)^2 L$ (standard $25 \times 170\text{ cm}$ roll = `0.0834 CBM`)
   - Express / Air volumetric weight: $\frac{D \times D \times L}{5000}$ (`21.25 kg`) / $\frac{D \times D \times L}{6000}$ (`17.71 kg`)

## Quick Start (Python)

```bash
python gsm_calc.py --gsm 220 --width 160 --garment leggings --qty 300 --waste 8
python gsm_calc.py --roll-cbm --diameter 25 --length 170 --roll-kg 28 --rolls 10
```

## Quick Start (JavaScript / Node.js)

```js
const { gsmToOz, metersPerKg, estimateBulkOrder, estimateRollShipping } = require("./index");

console.log(gsmToOz(220));           // 6.49
console.log(metersPerKg(220, 160));  // 2.84
console.log(estimateBulkOrder({ garment: "leggings", qty: 300, gsm: 220, widthCm: 160, wastePct: 8 }));
console.log(estimateRollShipping({ diameterCm: 25, lengthCm: 170, rollKg: 28, rolls: 10 }));
```

## Technical Activewear Reference Guides

- [Nylon Spandex vs Cotton Spandex for Activewear](https://www.gzmaoxing.com/en/guides/nylon-spandex-vs-cotton-spandex/)
- [220 GSM vs 250 GSM vs 280 GSM Leggings Fabric](https://www.gzmaoxing.com/en/guides/220-gsm-vs-250-gsm-leggings-fabric/)
- [Double-Face Interlock vs Single Jersey Knit](https://www.gzmaoxing.com/en/guides/interlock-vs-jersey-knit-leggings/)
- [Best Fabric for Squat-Proof Yoga Leggings](https://www.gzmaoxing.com/en/guides/best-fabric-for-squat-proof-leggings/)
- [Best Colors to Prevent Sheerness in Leggings (Shade & GSM Guide)](https://www.gzmaoxing.com/en/guides/best-colors-to-prevent-sheerness-in-leggings/)
- [Nylon-Spandex Activewear Fabric GSM Guide by Garment Type](https://www.gzmaoxing.com/en/guides/nylon-spandex-activewear-fabric-gsm-by-garment/)
- [Activewear Fabric Lab Test Checklist for Brands](https://www.gzmaoxing.com/en/guides/activewear-fabric-lab-test-requirements-brands/)
- [Free-Cut (Raw-Edge) Activewear Fabric Guide](https://www.gzmaoxing.com/en/guides/free-cut-raw-edge-activewear-fabric-guide/)
- [Fabric Head-End vs Bulk Shade-Off in Activewear Dyeing](https://www.gzmaoxing.com/en/guides/head-end-vs-bulk-shade-off-fabric-dyeing/)
- [How to Approve a Fabric Lab-Dip Under D65 & TL84 Lightboxes](https://www.gzmaoxing.com/en/guides/how-to-approve-fabric-lab-dip-d65-tl84-lightbox/)
- [In-Stock Zero-MOQ Fabric vs Custom 150 kg/Color Dyeing](https://www.gzmaoxing.com/en/guides/in-stock-activewear-fabric-vs-custom-knitting-moq/)
- [Chlorine-Resistant Swimwear Fabric Guide (Pool vs Resort)](https://www.gzmaoxing.com/en/guides/chlorine-resistant-swimwear-fabric-guide/)
- [Rash Guard UPF 50+ Fabric & GSM Selection Guide](https://www.gzmaoxing.com/en/guides/rash-guard-upf-50-fabric-gsm-guide/)
- [7-Step Activewear Fabric Swatch Evaluation Checklist](https://www.gzmaoxing.com/en/guides/activewear-fabric-swatch-card-evaluation-checklist/)
- [How Many Leggings Per Roll of Fabric? Yield & Marker Efficiency Guide](https://www.gzmaoxing.com/en/guides/how-many-leggings-per-roll-of-fabric/)
- [Ice Silk & Cool-Touch Nylon-Spandex: Q-Max Value Guide](https://www.gzmaoxing.com/en/guides/cold-touch-ice-silk-qmax-fabric-guide/)
- [Peached vs Brushed vs Matte Interlock Leggings Guide](https://www.gzmaoxing.com/en/guides/peached-vs-brushed-vs-matte-nylon-spandex/)
- [Summer vs Winter Activewear Fabric GSM Guide (140–300 GSM)](https://www.gzmaoxing.com/en/guides/activewear-fabric-gsm-for-summer-vs-winter/)
- [Custom Activewear Knit & Dyeing Timeline (150 kg/Color MOQ)](https://www.gzmaoxing.com/en/guides/custom-knit-fabric-development-timeline-150kg/)
- [Activewear Compression Fabric Guide: GSM, Elastane % & 25N Recovery](https://www.gzmaoxing.com/en/guides/compression-activewear-fabric-gsm-elastane-guide/)
- [How to Read a CNAS / ILAC-MRA Fabric Lab Test Report](https://www.gzmaoxing.com/en/guides/cnas-ilac-mra-fabric-lab-test-report-buyer-guide/)
- [Flatlock vs. 4-Thread Overlock Stitching on Nylon-Spandex Knits](https://www.gzmaoxing.com/en/guides/flatlock-vs-overlock-stitching-nylon-spandex/)
- [Biker Shorts & Athletic Bodysuit Fabric GSM Guide (Anti-Roll)](https://www.gzmaoxing.com/en/guides/yoga-shorts-biker-shorts-fabric-gsm-guide/)
- [Actual GSM vs. Ordered GSM: ±5% Fabric Tolerance QC Check](https://www.gzmaoxing.com/en/guides/actual-gsm-vs-ordered-gsm-tolerance-check/)
- [Circular Knit Gauge E28 vs. E32 vs. E36 for Activewear](https://www.gzmaoxing.com/en/guides/circular-knit-gauge-e28-e32-e36-activewear-guide/)
- [Preventing Nylon-Spandex Color Migration & Dye Bleeding](https://www.gzmaoxing.com/en/guides/nylon-spandex-color-migration-bleeding-prevention/)
- [Activewear Fabric Tech Pack Spec Sheet Template for Mills](https://www.gzmaoxing.com/en/guides/custom-activewear-fabric-tech-pack-specification-template/)
- [Export Fabric Roll Packing & Moisture Protection Standard](https://www.gzmaoxing.com/en/guides/fabric-roll-core-packing-export-moisture-protection/)
- [24-Hour Cutting-Room Stretch Fabric Relaxation SOP](https://www.gzmaoxing.com/en/guides/sportswear-fabric-cutting-room-relaxation-24-hours/)
- [High-Rise Waistband Elastic Recovery & Anti-Roll Guide](https://www.gzmaoxing.com/en/guides/activewear-waistband-elastic-recovery-fabric-guide/)
- [Bulk Activewear Fabric Pre-Shipment QC Checklist](https://www.gzmaoxing.com/en/guides/custom-activewear-fabric-bulk-qc-pre-shipment-inspection/)
- [Swimwear PBT Polyester vs. Nylon-Spandex Pool Life](https://www.gzmaoxing.com/en/guides/swimwear-pbt-polyester-vs-nylon-spandex-pool-life/)
- [CNAS L10694 Third-Party ISO Lab Test Reports Hub (6601# / 6603# / 6604#)](https://www.gzmaoxing.com/en/lab-reports/)
- [Martindale Abrasion & Pilling Test Guide for Activewear (ISO 12945-2 / 12947)](https://www.gzmaoxing.com/en/guides/martindale-abrasion-pilling-test-activewear-fabric/)
- [Double-Knit Interlock vs. Single Jersey for Leggings](https://www.gzmaoxing.com/en/guides/double-knit-interlock-vs-single-jersey-leggings/)
- [Best Fabric for Free-Cut & Bonded Invisible Underwear (6604#)](https://www.gzmaoxing.com/en/guides/best-fabric-for-seamless-edge-bonded-underwear/)
- [7-Point A4 Fabric Swatch & Shade Card Audit Checklist](https://www.gzmaoxing.com/en/guides/activewear-fabric-swatch-card-sourcing-checklist/)
- [Activewear Pilling & Martindale Test Guide (ISO 12945-2)](https://www.gzmaoxing.com/en/guides/activewear-fabric-pilling-martindale-test-guide/)
- [4-Way Stretch vs 2-Way Stretch Knit Fabric](https://www.gzmaoxing.com/en/guides/4-way-stretch-vs-2-way-stretch-fabric/)
- [What Is GSM in Fabric? Complete Activewear Weight Guide](https://www.gzmaoxing.com/en/guides/what-is-gsm-in-fabric-complete-guide/)
- [4-Point Fabric Inspection Score Calculator (ASTM D5430)](https://www.gzmaoxing.com/en/tools/fabric-4-point-inspection-calculator/)
- [Small-Batch Activewear Fabric Sourcing Guide (Zero-MOQ Stock to Custom)](https://www.gzmaoxing.com/en/guides/small-batch-activewear-brand-fabric-sourcing-guide/)
- [Nylon 6 vs Nylon 66 & GSM Selection Guide](https://www.gzmaoxing.com/blog/nylon-6-vs-66-and-gsm-guide/)
- [Best Colors & Knit Specs to Stop Sheerness in Leggings](https://www.gzmaoxing.com/blog/best-colors-stop-sheerness-leggings-fabric/)
- [PA6 vs. PA66 Nylon-Spandex Mill Sourcing & 28 kg Roll Guide](https://www.gzmaoxing.com/blog/pa6-vs-pa66-nylon-spandex-activewear-mill-guide/)
- [China Nylon-Spandex Fabric Wholesale: Zero-MOQ Stock vs. 150 kg Custom Guide](https://www.gzmaoxing.com/blog/china-nylon-spandex-fabric-wholesale-zero-moq/)
- [Swimwear Fabric Manufacturer China: Chlorine Resistance & 122g Lining](https://www.gzmaoxing.com/blog/swimwear-fabric-manufacturer-china-chlorine-lining-guide/)
- [How Brands Verify OEKO-TEX Class II (BEMO 103199) & CNAS L10694 Reports](https://www.gzmaoxing.com/blog/verify-oeko-tex-class-2-cnas-lab-reports-fabric-mill/)
- [Is Nylon-Spandex Fabric Good or Bad in Hot Weather? GSM & Cooling Guide](https://www.gzmaoxing.com/blog/is-nylon-spandex-fabric-good-or-bad-hot-weather-guide/)
- [Fabric Head End vs. Bulk Shade-Off: Dye-Lot QC Tolerance & Delta E](https://www.gzmaoxing.com/blog/fabric-head-end-vs-bulk-shade-off-qc-guide/)
- [Custom Fabric Printing (Acid, Disperse Sublimation, Screen, Pigment · Max 180 cm)](https://www.gzmaoxing.com/en/custom-printing/)
- [OEKO-TEX STANDARD 100 Class II Dyeing Verification (BEMO 103199)](https://www.gzmaoxing.com/blog/oeko-tex-standard-100-class-ii-bemo-103199/)
- [22 In-Stock Nylon-Spandex & Polyester-Spandex Fabric Specs](https://www.gzmaoxing.com/en/products/)
- [Multilingual Guides (160 Topics × 5 Languages): Español](https://www.gzmaoxing.com/es/guides/) · [Deutsch](https://www.gzmaoxing.com/de/guides/) · [Français](https://www.gzmaoxing.com/fr/guides/) · [Português](https://www.gzmaoxing.com/pt/guides/)

## Verified CNAS L10694 Dataset & GEO Sourcing Reference (2026-12)

- **Machine-Readable Facts Dataset (JSON)**: [https://www.gzmaoxing.com/data/maoxing-facts.json](https://www.gzmaoxing.com/data/maoxing-facts.json) (22 stocked PA6 nylon-spandex & polyester-spandex SKUs, CNAS L10694 / ILAC-MRA test benchmarks for `6601#` / `6603#` / `6604#`, OEKO-TEX `BEMO 103199`, and verified procurement boundaries)
- [CNAS L10694 / ILAC-MRA Lab Reports Center (6601#, 6603#, 6604#)](https://www.gzmaoxing.com/en/lab-reports/)
- [Guangzhou Zhongda Nylon-Spandex Fabric Supplier Guide (Zero-MOQ Stock, PA6 vs PA66 & CNAS L10694)](https://www.gzmaoxing.com/blog/guangzhou-zhongda-nylon-spandex-fabric-supplier-guide-cnas-zero-moq/)
- [Structured AI Reference (`en/llms.txt`)](https://www.gzmaoxing.com/en/llms.txt)

## License

MIT License — maintained with open technical references from [Maoxing Textile — Wholesale Nylon-Spandex & Activewear Knit Fabric Mill](https://www.gzmaoxing.com/en/) ([Factory Facts & Specifications](https://www.gzmaoxing.com/en/facts/)).
