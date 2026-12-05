# XINGLIGHT XL-1608UYC-06 (0603 Yellow LED) Documentation

## Overview

The **XL-1608UYC-06** is a surface-mount (SMD) yellow indicator LED manufactured by XINGLIGHT in a standard 0603 package (1.6 mm × 0.8 mm × 0.6 mm) with a water-clear lens.

- **Converted Datasheet**: [`reference/xl-1608uyc-06_datasheet.md`](reference/xl-1608uyc-06_datasheet.md)

## Device Summary

- **Manufacturer**: XINGLIGHT
- **Manufacturer Part Number**: `XL-1608UYC-06`
- **LCSC / JLCPCB Part Number**: **`C965802`**
- **Package / Case**: 0603 (1608 Metric), `1.6 × 0.8 × 0.6 mm`
- **Emitting Color**: Yellow (Water-Clear Lens)
- **Dominant Wavelength ($\lambda_d$)**: 585 nm – 595 nm (Peak: ~590 nm)
- **Luminous Intensity ($I_v$)**: 80 – 210 mcd @ $I_F = 20\text{ mA}$
- **Forward Voltage ($V_F$)**: 1.8 V – 2.4 V @ $I_F = 20\text{ mA}$
- **Max Continuous Forward Current ($I_F$)**: 20 mA (Peak $I_{FP}$: 80 mA, 1/10 duty)
- **Max Power Dissipation ($P_D$)**: 50 mW
- **Reverse Voltage ($V_R$)**: 5 V
- **Viewing Angle ($2\theta_{1/2}$)**: 120°
- **Operating Temperature Range**: -40 °C to +85 °C (MSL 3, RoHS)

## Pinout / Polarity (`zig-probe` v2 `D3` `V_TGT` LED)

| Pad | Polarity | Probe v2 Connection |
| :---: | :---: | :--- |
| **1** | **Cathode (-)** | `VTGT_LED_K` via `1.0 kΩ` resistor `R42` to `GND` |
| **2** | **Anode (+)** | `VTGT_LED_A` driven by MCU Pin 54 (`PD2`) |

With `3.3 V` GPIO drive and `1.0 kΩ` series resistor (`R42`), $I_F \approx (3.3 - 2.0) / 1000 \approx 1.3\text{ mA}$.
