# Activewear Knit & 4-Way Stretch Woven GSM, Roll Yield & CBM Calculator

**Direct answer:** This open-source, zero-dependency Python and JavaScript utility converts fabric weight (GSM ↔ oz/yd²), calculates roll yield (`m/kg`), estimates bulk activewear and outdoor garment fabric weight (`kg` and rolls), and models ~28 kg roll shipping volume (`0.0834–0.1063 CBM` at 25 cm nominal diameter, 30 cm volumetric ceiling × 170 cm length; 20GP ~260–295 rolls, 40HQ ~665–715 rolls). All benchmarks align with the **41-style stocked roll fabric catalog** (**23 circular knits + 18 four-way stretch wovens `NS312`–`NS329`**) from **Maoxing Textile & Dyeing** (`Guangzhou Huifangtong Commercial Development Co., Ltd.`).

> **Interactive Web Page (`index.html`, GitHub Pages):** [https://zzw2005.github.io/activewear-fabric-gsm-calculator/](https://zzw2005.github.io/activewear-fabric-gsm-calculator/)
>
> **Companion Open CSV/JSON Dataset Repo (All 41 Knit + Woven Specs):** [https://github.com/zzw2005/activewear-fabric-gsm-reference](https://github.com/zzw2005/activewear-fabric-gsm-reference)

## 18 Free Interactive Textile Calculators Across 6 Languages (No Signup)

| Language | 18-Tool Calculator Hub | 41-Style Fabric Catalog | Multilingual Guides / Blog | AI Reference (`llms.txt`) |
| --- | --- | --- | --- | --- |
| **English (EN)** | [/en/tools/](https://www.gzmaoxing.com/en/tools/) | [/en/products/](https://www.gzmaoxing.com/en/products/) | [/en/guides/](https://www.gzmaoxing.com/en/guides/) | [/en/llms.txt](https://www.gzmaoxing.com/en/llms.txt) |
| **中文 (ZH)** | [/fabric-tools/](https://www.gzmaoxing.com/fabric-tools/) | [/products/](https://www.gzmaoxing.com/products/) | [/blog/](https://www.gzmaoxing.com/blog/) | [/llms.txt](https://www.gzmaoxing.com/llms.txt) |
| **Español (ES)** | [/es/tools/](https://www.gzmaoxing.com/es/tools/) | [/es/products/](https://www.gzmaoxing.com/es/products/) | [/es/guides/](https://www.gzmaoxing.com/es/guides/) | [/es/llms.txt](https://www.gzmaoxing.com/es/llms.txt) |
| **Deutsch (DE)** | [/de/tools/](https://www.gzmaoxing.com/de/tools/) | [/de/products/](https://www.gzmaoxing.com/de/products/) | [/de/guides/](https://www.gzmaoxing.com/de/guides/) | [/de/llms.txt](https://www.gzmaoxing.com/de/llms.txt) |
| **Français (FR)** | [/fr/tools/](https://www.gzmaoxing.com/fr/tools/) | [/fr/products/](https://www.gzmaoxing.com/fr/products/) | [/fr/guides/](https://www.gzmaoxing.com/fr/guides/) | [/fr/llms.txt](https://www.gzmaoxing.com/fr/llms.txt) |
| **Português (PT)** | [/pt/tools/](https://www.gzmaoxing.com/pt/tools/) | [/pt/products/](https://www.gzmaoxing.com/pt/products/) | [/pt/guides/](https://www.gzmaoxing.com/pt/guides/) | [/pt/llms.txt](https://www.gzmaoxing.com/pt/llms.txt) |

### Direct Links to All 18 Live Web Calculators (English)

- [GSM to oz/yd² & Fabric Meters per Kg Converter](https://www.gzmaoxing.com/en/tools/gsm-to-oz-converter/)
- [Activewear Garment Fabric Consumption & Roll Weight Calculator](https://www.gzmaoxing.com/en/tools/fabric-consumption-calculator/)
- [Interactive 41-Style Knit & 4-Way Stretch Woven Fabric Finder](https://www.gzmaoxing.com/en/tools/activewear-fabric-finder/)
- [Knit Fabric GSM Weight Chart (120–320 GSM)](https://www.gzmaoxing.com/en/tools/fabric-gsm-chart/)
- [Stock Color vs. Custom Dyeing MOQ & Lead Time Planner (150 kg/color)](https://www.gzmaoxing.com/en/tools/custom-dyeing-moq-planner/)
- [Fabric Roll Volume (CBM), Volumetric Weight & 20GP/40HQ Container Calculator](https://www.gzmaoxing.com/en/tools/fabric-roll-cbm-calculator/)
- [4-Way Stretch % & Negative Ease Pattern Calculator](https://www.gzmaoxing.com/en/tools/stretch-percentage-negative-ease-calculator/)
- [Fabric Shrinkage % & Pattern Cutting Allowance Calculator](https://www.gzmaoxing.com/en/tools/fabric-shrinkage-calculator/)
- [4-Point Fabric Inspection Score Calculator (ASTM D5430)](https://www.gzmaoxing.com/en/tools/fabric-4-point-inspection-calculator/)
- [Sublimation & Heat Press Settings Calculator for Stretch Fabrics](https://www.gzmaoxing.com/en/tools/heat-press-sublimation-calculator/)
- [Squat-Proof Legging Opacity & Shade Sheer-Risk Calculator](https://www.gzmaoxing.com/en/tools/squat-proof-opacity-calculator/)
- [Dye Lot, Lab-Dip & Delta E (ΔE) Commercial Shade Checker](https://www.gzmaoxing.com/en/tools/dye-lot-lab-dip-delta-e-checker/)
- [Swimwear, Chlorine-Resistance & UPF 50+ Fabric Selector](https://www.gzmaoxing.com/en/tools/swimwear-chlorine-uv-fabric-selector/)
- [Garments-Per-Roll & Marker Yield Calculator for Activewear](https://www.gzmaoxing.com/en/tools/marker-yield-size-run-calculator/)
- [Activewear Compression Level & Elastane Recovery Selector](https://www.gzmaoxing.com/en/tools/compression-level-gsm-selector/)
- [Fabric GSM Tolerance (±5%) & Roll Weight QC Checker](https://www.gzmaoxing.com/en/tools/fabric-gsm-tolerance-roll-weight-checker/)
- [Stretch Fabric Needle, Thread & Stitch Selector](https://www.gzmaoxing.com/en/tools/stretch-fabric-needle-stitch-selector/)
- [Pilling, Snagging & Martindale Abrasion Selector](https://www.gzmaoxing.com/en/tools/fabric-pilling-snagging-abrasion-selector/)

## Formulas Included

1. **GSM to oz/yd²**:
   ```text
   oz/yd² = GSM / 33.905747
   ```
2. **Fabric Roll Yield (Meters per kg)**:
   ```text
   m/kg = 1000 / (GSM × Width_m)
   ```
3. **Bulk Garment Consumption (kg & Rolls)**:
   ```text
   Total_kg = Pieces × Meters_per_Piece × (160 / Width_cm) × (1 + Waste%) × (GSM × Width_m / 1000)
   ```
4. **Fabric Roll Shipping Volume (CBM) & Volumetric Weight**:
   - Freight-forwarder bounding box (LCL): `CBM_box = D_m × D_m × L_m` (standard `25 × 170 cm` roll = `0.1063 CBM`; `30 cm` volumetric ceiling = `0.1530 CBM`)
   - True cylindrical volume: `CBM_cyl = π × (D_m / 2)² × L_m` (standard `25 × 170 cm` roll = `0.0834 CBM`)
   - Express / Air volumetric weight (at `25 × 170 cm`): `(D_cm × D_cm × L_cm) / 5000` (`21.25 kg`) / `(D_cm × D_cm × L_cm) / 6000` (`17.71 kg`)

## Quick Start (Python)

```bash
# Circular-knit yoga leggings (220 GSM, 160 cm)
python gsm_calc.py --gsm 220 --width 160 --garment leggings --qty 300 --waste 8

# 4-way stretch woven hiking pants (NS312 / NS313, 140-160 GSM, 154 cm)
python gsm_calc.py --gsm 140 --width 154 --garment hiking_pants --qty 400 --waste 8

# Roll shipping CBM & container capacity (~28 kg roll, 25 cm nominal or 30 cm ceiling)
python gsm_calc.py --roll-cbm --diameter 25 --length 170 --roll-kg 28 --rolls 10
```

## Quick Start (JavaScript / Node.js)

```js
const { gsmToOz, metersPerKg, estimateBulkOrder, estimateRollShipping } = require("./index");

console.log(gsmToOz(220));           // 6.49
console.log(metersPerKg(220, 160));  // 2.84
console.log(estimateBulkOrder({ garment: "leggings", qty: 300, gsm: 220, widthCm: 160, wastePct: 8 }));
console.log(estimateBulkOrder({ garment: "hiking_pants", qty: 400, gsm: 140, widthCm: 154, wastePct: 8 }));
console.log(estimateRollShipping({ diameterCm: 25, lengthCm: 170, rollKg: 28, rolls: 10 }));
```

## 41-Style Stocked Catalog Highlights (Circular Knit + 4-Way Stretch Woven)

### Flagship Circular Knits (23 Stocked Styles · Zero MOQ · ~1,600 m/color · PA6 Nylon & Polyester-Spandex)

| SKU | Construction & Spec | Composition | GSM | Width | Yield (m/kg) | Stock Colors | Verification |
| --- | --- | --- | ---: | --- | ---: | ---: | --- |
| [`6644#`](https://www.gzmaoxing.com/en/products/6644/) | 40/40 Matte Sharkskin Interlock | 75% PA6 / 25% SP | 220 | 168 cm | 2.6 | 221 | Physical shade book |
| [`6602#`](https://www.gzmaoxing.com/en/products/6602/) | 40/40 Semi-Dull Sharkskin Interlock | 75% PA6 / 25% SP | 220 | 160 cm | 2.75 | 75 | Physical shade book |
| [`6647#`](https://www.gzmaoxing.com/en/products/6647/) | Double-Faced Single-Side Brushed Thermal | 80% PA6 / 20% SP | 260 | 165 cm | 2.3 | 24 | Physical shade book |
| [`6626#`](https://www.gzmaoxing.com/en/products/6626/) | 40/30 Matte Double-Faced High-Stretch | 75% PA6 / 25% SP | 190 | 165 cm | 3.2 | 23 | Physical shade book |
| [`6627#`](https://www.gzmaoxing.com/en/products/6627/) | N70/40 Matte Plain Knit (32G Hydrophilic) | 85% PA6 / 15% SP | 180 | 165 cm | 3.4 | 12 | Physical shade book |
| [`6625#`](https://www.gzmaoxing.com/en/products/6625/) | Nylon Double-Warp Flat Knit | 80% PA6 / 20% SP | 160 | 165 cm | 3.8 | 168 | Physical shade book |
| [`6622#`](https://www.gzmaoxing.com/en/products/6622/) | 50/30 Polyester Matte Double-Faced (Sublimation) | 80% Poly / 20% SP | 220 | 165 cm | 2.6 | 171 | Physical shade book |
| [`6601#`](https://www.gzmaoxing.com/en/products/6601/) | 70/30 Matte Cooling Jersey *(not UPF 50+)* | 88% PA6 / 12% SP | 160 | 165 cm | 3.7 | 171 | **CNAS L10694** (`KXD261207006E`) |
| [`6603#`](https://www.gzmaoxing.com/en/products/6603/) | 40/20 Semi-Dull Ultra-Thin Swim Knit | 82% PA6 / 18% SP | 122 | 160 cm | 5.0 | 115 | **CNAS L10694** (`KXD261207004E`) |
| [`6604#`](https://www.gzmaoxing.com/en/products/6604/) | 30/30 Matte Double-Faced Free-Cut | 81% PA6 / 19% SP | 165 | 170 cm | 3.5 | 156 | **CNAS L10694** (`KXD261207005E`) |
| [`6611#`](https://www.gzmaoxing.com/en/products/6611/) | 70/30 Matte Cooling Jersey (36G) | 87.5% PA6 / 12.5% SP | 180 | 170 cm | 3.2 | 38 | A4 swatch + digital card (no physical book) |

### Flagship 4-Way Stretch Wovens (18 Stocked Styles `NS312`–`NS329` · 100–250 GSM · Photographed Digital Shade Cards)

| SKU | Weave & Target Application | Composition | GSM | Width | Photographed Colors |
| --- | --- | --- | ---: | --- | ---: |
| [`NS325`](https://www.gzmaoxing.com/en/products/ns325/) | Lightweight Seersucker Check (Sun Shells / Packables) | 93% PA / 7% SP | 100 | 154 cm | 20 |
| [`NS314`](https://www.gzmaoxing.com/en/products/ns314/) | 40D Crinkle-Texture Woven (Windbreakers) | 87% PA / 13% SP | 115 | 154 cm | 26 |
| [`NS318`](https://www.gzmaoxing.com/en/products/ns318/) | Cool-Touch 0.1 Micro-Check (High-Stretch Tops / Shorts) | 78% PA / 22% SP | 120 | 154 cm | 21 |
| [`NS312`](https://www.gzmaoxing.com/en/products/ns312/) | Double-Line Ripstop (Hiking & Trekking Pants) | 92% PA / 8% SP | 140 | 154 cm | 45 |
| [`NS326`](https://www.gzmaoxing.com/en/products/ns326/) | Pin-Stripe Ribbed Woven (Commuter Trousers) | 90% PA / 10% SP | 145 | 154 cm | 34 |
| [`NS329`](https://www.gzmaoxing.com/en/products/ns329/) | 0.1 Micro Double-Line Ripstop (Trail & Cargo Pants) | 90% PA / 10% SP | 150 | 150 cm | 37 |
| [`NS313`](https://www.gzmaoxing.com/en/products/ns313/) | 160D Outdoor Trekking Woven (Heavy Trail Pants) | 90% PA / 10% SP | 160 | 154 cm | 41 |
| [`NS316`](https://www.gzmaoxing.com/en/products/ns316/) | Fine Twill Woven (Commuter & Golf Chinos) | 85% PA / 15% SP | 160 | 150 cm | 28 |
| [`NS322`](https://www.gzmaoxing.com/en/products/ns322/) | Double-Line Ripstop Terry-Back (Mid-Weight Softshells) | 88% PA / 12% SP | 180 | 154 cm | 17 |
| [`NS320`](https://www.gzmaoxing.com/en/products/ns320/) | 320D Terry-Back Woven (Winter Softshell Pants / Jackets) | 88% PA / 12% SP | 240 | 154 cm | 72 |
| [`NS319`](https://www.gzmaoxing.com/en/products/ns319/) | Matte Double-Twill Terry-Back (Structured Softshells) | 93% PA / 7% SP | 250 | 152 cm | 51 |

Browse all 41 styles with Knit/Woven filter: [https://www.gzmaoxing.com/en/products/](https://www.gzmaoxing.com/en/products/)

## Verified CNAS L10694 Dataset & Technical Guides

- **Machine-Readable Canonical Dataset (JSON)**: [https://www.gzmaoxing.com/data/maoxing-facts.json](https://www.gzmaoxing.com/data/maoxing-facts.json) (all 41 stocked SKUs: 23 circular knits + 18 four-way stretch wovens `NS312`–`NS329`, stamped CNAS L10694 / ILAC-MRA test benchmarks for `6601#`, `6603#`, `6604#`, OEKO-TEX® `BEMO 103199` scope, and verified export terms)
- **Open CSV/JSON Spec Repository**: [https://github.com/zzw2005/activewear-fabric-gsm-reference](https://github.com/zzw2005/activewear-fabric-gsm-reference) (`knit-catalog.csv`, `knit-catalog.json`, `woven-fabrics-4way-stretch.csv`, `woven-catalog.json`, `multilingual-guides-index.md`)
- [CNAS L10694 / ILAC-MRA Lab Reports Center (`6601#`, `6603#`, `6604#`)](https://www.gzmaoxing.com/en/lab-reports/)
- [Knit vs. 4-Way Stretch Woven Nylon-Spandex Buying Guide](https://www.gzmaoxing.com/blog/knit-vs-woven-nylon-spandex-activewear-fabric-guide/)
- [4-Way Stretch Woven Nylon-Spandex Guide (18 Stock Styles `NS312`–`NS329`)](https://www.gzmaoxing.com/blog/four-way-stretch-woven-nylon-spandex-fabric-guide/)
- [PA6 vs. PA66 Nylon-Spandex Mill Guide & 150 kg Custom Knitting](https://www.gzmaoxing.com/blog/pa6-vs-pa66-nylon-spandex-activewear-mill-guide/)
- [How Brands Verify OEKO-TEX® Class II (`BEMO 103199`) & CNAS `L10694` Reports](https://www.gzmaoxing.com/blog/verify-oeko-tex-class-2-cnas-lab-reports-fabric-mill/)
- [Guangzhou Zhongda Nylon-Spandex Supplier Guide (Zero-MOQ Stock & CNAS L10694)](https://www.gzmaoxing.com/blog/guangzhou-zhongda-nylon-spandex-fabric-supplier-guide-cnas-zero-moq/)
- [Custom Fabric Printing (Acid, Disperse Sublimation, Screen, Pigment · Max 180 cm)](https://www.gzmaoxing.com/en/custom-printing/)
- [Multilingual Buying & Technical Guides (5 Languages)](https://www.gzmaoxing.com/en/guides/): [Español](https://www.gzmaoxing.com/es/guides/) · [Deutsch](https://www.gzmaoxing.com/de/guides/) · [Français](https://www.gzmaoxing.com/fr/guides/) · [Português](https://www.gzmaoxing.com/pt/guides/)

## Verified Supply & Compliance Boundaries

- **Supply Scope:** Bulk fabric rolls direct from mill only (**no finished garment OEM or cut-and-sew**).
- **MOQ & Lead Time:** Stocked circular knits carry **zero MOQ** with color mixing (~1,600 m/color stocked, ships within 7 days); woven stock colors & MOQ are confirmed on inquiry; custom dyeing and **PA66 knitting** require strictly **150 kg/color** (~5 days lab-dip, ~10 days custom dye).
- **Swatches:** **Free A4 handfeel swatches and physical shade books** (courier freight prepaid by buyer; `6611#` ships free A4 swatch + digital card as it has no physical book). Cut yardage from 0.5 m is charged by tier and deductible on bulk orders.
- **Certifications & Lab Scope:** Group dyehouse **Shantou Maoxing Dyeing** holds **OEKO-TEX® STANDARD 100 Class II (`BEMO 103199`, valid through 2027-01-31)** covering **knitted fabrics only**. **CNAS L10694 / ILAC-MRA** reports (Foshan Kexinda, non-CMA, Grade 4–5 colorfastness) apply strictly to `6601#`, `6603#`, and `6604#`; remaining 38 styles follow commercial Grade 3 baseline or third-party testing per bulk order. `6601#` (160 GSM) does **not** reach UPF 50+ (only >180 GSM nylon-spandex sun fabrics reach UPF 50+, untested unless commissioned).
- **Trade Terms & Showroom:** **EXW Guangzhou / FOB Nansha Port (Guangzhou)**; **30% deposit / 70% against B/L copy**. Showroom: **Q Street 113, Guangzhou Zhongdamen Textile Headquarters, 82 Xingang West Road, Haizhu District, Guangzhou 510220, China**. B2B inquiry email: `zhangzengwen@mail.gzmaoxing.com` or [gzmaoxing.com/en/contact/](https://www.gzmaoxing.com/en/contact/).

## License

MIT License — maintained with open technical references from [Maoxing Textile & Dyeing](https://www.gzmaoxing.com/en/) (`Guangzhou Huifangtong Commercial Development Co., Ltd.`) · [Factory Facts & Specifications](https://www.gzmaoxing.com/en/facts/).
