# XINGLIGHT XL-1608SURC-06 (0603 Red LED) Documentation

## Overview

The **XL-1608SURC-06** is a surface-mount (SMD) super-red indicator LED manufactured by XINGLIGHT in a standard 0603 package (1.6 mm × 0.8 mm × 0.6 mm) with a water-clear lens.

- **Converted Datasheet**: [`reference/xl-1608surc-06_datasheet.md`](reference/xl-1608surc-06_datasheet.md)

## Device Summary

- **Manufacturer**: XINGLIGHT
- **Manufacturer Part Number**: `XL-1608SURC-06`
- **LCSC / JLCPCB Part Number**: **`C965799`**
- **Package / Case**: 0603 (1608 Metric), `1.6 × 0.8 × 0.6 mm`
- **Emitting Color**: Super Red (Water-Clear Lens)
- **Dominant Wavelength ($\lambda_d$)**: 615 nm – 630 nm (Peak: ~625 nm)
- **Luminous Intensity ($I_v$)**: 80 – 210 mcd @ $I_F = 20\text{ mA}$
- **Forward Voltage ($V_F$)**: 1.9 V – 2.2 V @ $I_F = 20\text{ mA}$
- **Max Continuous Forward Current ($I_F$)**: 20 mA (Peak $I_{FP}$: 80 mA, 1/10 duty)
- **Max Power Dissipation ($P_D$)**: 50 mW
- **Reverse Voltage ($V_R$)**: 5 V
- **Viewing Angle ($2\theta_{1/2}$)**: 120°
- **Operating Temperature Range**: -40 °C to +85 °C (MSL 3, RoHS)

## Pinout / Polarity (`zig-probe` v2 `D5` ERR LED)

| Pad | Polarity | Probe v2 Connection |
| :---: | :---: | :--- |
| **1** | **Cathode (-)** | `ERR_LED_K` via `1.0 kΩ` resistor `R44` to `GND` |
| **2** | **Anode (+)** | `ERR_LED_A` driven by MCU Pin 52 (`PC11`) |

With `3.3 V` GPIO drive and `1.0 kΩ` series resistor (`R44`), $I_F \approx (3.3 - 2.0) / 1000 \approx 1.3\text{ mA}$.
