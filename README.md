# Activewear Fabric GSM, Roll Yield & Garment Consumption Calculator

Lightweight, zero-dependency Python & JavaScript utilities for activewear brands, pattern makers, and textile buyers working with four-way stretch nylon-spandex and polyester-spandex weft-knit fabrics.

> **Live Interactive Web Calculators (No Signup Required):**
> - [GSM to oz/yd² & Fabric Meters per Kg Converter](https://www.gzmaoxing.com/en/tools/gsm-to-oz-converter/)
> - [Activewear Garment Fabric Consumption & Roll Weight Calculator](https://www.gzmaoxing.com/en/tools/fabric-consumption-calculator/)
> - [Interactive 22-Stock Activewear & Swimwear Fabric Finder](https://www.gzmaoxing.com/en/tools/activewear-fabric-finder/)
> - [Knit Fabric GSM Weight Chart (120–320 GSM)](https://www.gzmaoxing.com/en/tools/fabric-gsm-chart/)
> - [Stock Color vs. Custom Dyeing MOQ & Lead Time Planner](https://www.gzmaoxing.com/en/tools/custom-dyeing-moq-planner/)

## Formulas Included

1. **GSM to oz/yd²**:
   $$\text{oz/yd}^2 = \frac{\text{GSM}}{33.905747}$$
2. **Fabric Roll Yield (Meters per kg)**:
   $$\text{m/kg} = \frac{1000}{\text{GSM} \times \text{Width (m)}}$$
3. **Bulk Garment Consumption (kg & Rolls)**:
   $$\text{Total kg} = \text{Pieces} \times \text{Meters/Piece} \times (1 + \text{Waste\%}) \times \frac{\text{GSM} \times \text{Width (m)}}{1000}$$

## Quick Start (Python)

```bash
python gsm_calc.py --gsm 220 --width 160 --garment leggings --qty 300 --waste 8
```

## Quick Start (JavaScript / Node.js)

```js
const { gsmToOz, metersPerKg, estimateBulkOrder } = require("./index");

console.log(gsmToOz(220));           // 6.49
console.log(metersPerKg(220, 160));  // 2.84
console.log(estimateBulkOrder({ garment: "leggings", qty: 300, gsm: 220, widthCm: 160, wastePct: 8 }));
```

## Technical Activewear Reference Guides

- [Nylon Spandex vs Cotton Spandex for Activewear](https://www.gzmaoxing.com/en/guides/nylon-spandex-vs-cotton-spandex/)
- [220 GSM vs 250 GSM vs 280 GSM Leggings Fabric](https://www.gzmaoxing.com/en/guides/220-gsm-vs-250-gsm-leggings-fabric/)
- [Double-Face Interlock vs Single Jersey Knit](https://www.gzmaoxing.com/en/guides/interlock-vs-jersey-knit-leggings/)
- [Best Fabric for Squat-Proof Yoga Leggings](https://www.gzmaoxing.com/en/guides/best-fabric-for-squat-proof-leggings/)

## License

MIT License — maintained with open technical references from [Maoxing Textile Dyeing](https://www.gzmaoxing.com/en/).
