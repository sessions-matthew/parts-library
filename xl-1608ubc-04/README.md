# XINGLIGHT XL-1608UBC-04 (0603 Blue LED) Documentation

## Overview

The **XL-1608UBC-04** is a high-intensity surface-mount (SMD) discrete blue LED indicator manufactured by XINGLIGHT. Packaged in an ultra-low-profile 0603 footprint (1.6 mm × 0.8 mm × 0.4 mm), it emits blue light (dominant wavelength ~455–475 nm, peak 470 nm) through a water-clear lens. Over 1.8 million units are actively maintained in stock across JLCPCB and LCSC.

## Device Summary

- **Manufacturer**: XINGLIGHT
- **Manufacturer Part Number**: `XL-1608UBC-04`
- **LCSC / JLCPCB Part Number**: **`C965807`**
- **Mounting Type**: Surface Mount Device (SMD / SMT)
- **Package / Case**: 0603 (1608 Metric), Low Profile (0.4 mm height)
- **Emitting Color**: Blue / Ultra Blue
- **Lens Color**: Water Clear / Transparent
- **Dominant Wavelength ($\lambda_d$)**: 455 nm – 475 nm (Peak: ~470 nm)
- **Luminous Intensity ($I_v$)**: 120 – 270 mcd @ $I_F = 20\text{ mA}$
- **Forward Voltage ($V_F$)**: 2.7 V – 3.3 V (Typical: ~2.9 V – 3.0 V)
- **Max Continuous Forward Current ($I_F$)**: 20 mA
- **Peak Forward Current ($I_{FP}$)**: 80 mA (1/10 duty cycle, 0.1 ms pulse)
- **Max Power Dissipation ($P_D$)**: 70 mW
- **Reverse Voltage ($V_R$)**: 5 V
- **Viewing Angle ($2\theta_{1/2}$)**: 120°
- **Operating Temperature Range**: -40°C to +85°C
- **Moisture Sensitivity Level (MSL)**: Level 3
- **RoHS**: Compliant

## Pinout / Polarity

| Pad | Polarity | Description | JTAG Probe Connection |
| :---: | :---: | :--- | :--- |
| **1** | **Cathode (-)** | Cathode terminal (marked on package underside) | Connected to `ACT_LED_K` via current limiting resistor R12 (1.0 kΩ) to GND |
| **2** | **Anode (+)** | Anode terminal | Connected to `ACT_LED_A` driven by MCU Pin 50 (PB9 / GPIO) |

## Application on CH32V307 JTAG Probe

Used as **`D2`** (Activity LED). Driven directly by MCU GPIO pin 50 with a 1.0 kΩ series resistor (`R12`):
$$I_F = \frac{3.3\text{ V} - 2.9\text{ V}}{1000\ \Omega} = 0.4\text{ mA}$$
Because blue InGaN dies have high luminous efficiency (120–270 mcd), a 0.4 mA drive current provides clear, crisp visual indication of JTAG / USB communication activity without loading the MCU I/O.
