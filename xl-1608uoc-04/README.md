# XINGLIGHT XL-1608UOC-04 (0603 Orange LED) Documentation

## Overview

The **XL-1608UOC-04** is a low-profile surface-mount (SMD) orange indicator LED manufactured by XINGLIGHT in an ultra-thin 0603 package (1.6 mm × 0.8 mm × 0.4 mm) with a water-clear lens.

- **Converted Datasheet**: [`reference/xl-1608uoc-04_datasheet.md`](reference/xl-1608uoc-04_datasheet.md)

## Device Summary

- **Manufacturer**: XINGLIGHT
- **Manufacturer Part Number**: `XL-1608UOC-04`
- **LCSC / JLCPCB Part Number**: **`C965801`**
- **Package / Case**: 0603 (1608 Metric), Low Profile (`1.6 × 0.8 × 0.4 mm`)
- **Emitting Color**: Orange (Water-Clear Lens)
- **Dominant Wavelength ($\lambda_d$)**: 600 nm – 610 nm (Peak: ~605 nm)
- **Luminous Intensity ($I_v$)**: 80 – 300 mcd @ $I_F = 20\text{ mA}$
- **Forward Voltage ($V_F$)**: 1.8 V – 2.4 V @ $I_F = 20\text{ mA}$
- **Max Continuous Forward Current ($I_F$)**: 20 mA (Peak $I_{FP}$: 80 mA, 1/10 duty)
- **Max Power Dissipation ($P_D$)**: 50 mW
- **Reverse Voltage ($V_R$)**: 5 V
- **Viewing Angle ($2\theta_{1/2}$)**: 120°
- **Operating Temperature Range**: -40 °C to +85 °C (MSL 3, RoHS)

## Pinout / Polarity (`zig-probe` v2 `D4` UART LED)

| Pad | Polarity | Probe v2 Connection |
| :---: | :---: | :--- |
| **1** | **Cathode (-)** | `UART_LED_K` via `1.0 kΩ` resistor `R43` to `GND` |
| **2** | **Anode (+)** | `UART_LED_A` driven by MCU Pin 53 (`PC12`) |

With `3.3 V` GPIO drive and `1.0 kΩ` series resistor (`R43`), $I_F \approx (3.3 - 2.0) / 1000 \approx 1.3\text{ mA}$.
