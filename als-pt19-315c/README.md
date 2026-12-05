# Everlight ALS-PT19-315C/L177/TR8 (0603 Ambient Light Phototransistor) Documentation

## Overview

The **ALS-PT19-315C/L177/TR8** is a miniature `1.7 × 0.8 × 0.6 mm` (`0603`) surface-mount NPN phototransistor with integrated IR rejection filter matching human eye photopic response (`630 nm` peak, `390–700 nm`). Used as `Q_LDR` on `bbb_teaching_shield` driving emitter load `R_LDR_PD` (`10 kΩ`) to `GNDA_ADC` from `VDD_ADC` (`1.8 V`) into `AIN1` (`P9_40`).

- **Converted Datasheet**: [`reference/als-pt19-315c_datasheet.md`](reference/als-pt19-315c_datasheet.md)

## Device Summary

- **Manufacturer**: Everlight Electronics
- **Manufacturer Part Number**: `ALS-PT19-315C/L177/TR8`
- **LCSC / JLCPCB Part Number**: **`C146233`**
- **Package / Footprint**: `0603` (`LED_SMD:LED_0603_1608Metric`)
- **Specs**: Dark current $\le 0.1\text{ µA}$, typical light current `150 µA` @ `1000 Lux` (photopic LED) / `~50–520 µA`, $V_{CE(sat)} \le 0.4\text{ V}$ (flat photocurrent down to $V_{CE} = 0.5\text{ V}$ under `1.8 V` supply)

## Pin Configuration & `bbb_teaching_shield` Wiring

| Pin | Terminal | Identification Mark | Net on `bbb_teaching_shield` |
| :---: | :--- | :--- | :--- |
| **1** | Collector (`C`) | Bottom `Collector Mark` bevel / green paint stripe | `VDD_ADC` (`1.8 V`, `P9_32`) |
| **2** | Emitter (`E`) | Unmarked end | `LDR_NODE` (`10 kΩ` `R_LDR_PD` to `GNDA_ADC`, `1.0 kΩ` `R_AIN1_SER` → `AIN1`) |
