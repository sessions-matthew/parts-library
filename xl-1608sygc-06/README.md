# XINGLIGHT XL-1608SYGC-06 (0603 Yellow-Green LED) Documentation

## Overview

The **XL-1608SYGC-06** is a surface-mount (SMD) discrete LED indicator manufactured by XINGLIGHT. Packaged in a compact 0603 footprint (1.6 mm × 0.8 mm × 0.6 mm), it emits yellow-green light (dominant wavelength ~570–575 nm) through a water-clear lens. It is widely stocked at JLCPCB and LCSC as a standard indicator LED.

## Device Summary

- **Manufacturer**: XINGLIGHT
- **Manufacturer Part Number**: `XL-1608SYGC-06`
- **LCSC / JLCPCB Part Number**: **`C965805`**
- **Mounting Type**: Surface Mount Device (SMD / SMT)
- **Package / Case**: 0603 (1608 Metric)
- **Emitting Color**: Yellow-Green / Super Yellow-Green
- **Lens Color**: Water Clear / Transparent
- **Dominant Wavelength ($\lambda_d$)**: 570 nm – 575 nm (Peak: ~575 nm)
- **Luminous Intensity ($I_v$)**: 50 – 120 mcd @ $I_F = 20\text{ mA}$
- **Forward Voltage ($V_F$)**: 1.8 V – 2.4 V (Typical: 2.0 V – 2.2 V)
- **Max Continuous Forward Current ($I_F$)**: 20 mA
- **Peak Forward Current ($I_{FP}$)**: 80 mA (1/10 duty cycle, 0.1 ms pulse)
- **Max Power Dissipation ($P_D$)**: 50 mW
- **Reverse Voltage ($V_R$)**: 5 V
- **Viewing Angle ($2\theta_{1/2}$)**: 120°
- **Operating Temperature Range**: -40°C to +85°C
- **Moisture Sensitivity Level (MSL)**: Level 3
- **RoHS**: Compliant

## Pinout / Polarity

| Pad | Polarity | Description | JTAG Probe Connection |
| :---: | :---: | :--- | :--- |
| **1** | **Cathode (-)** | Cathode terminal (marked on package underside) | Connected to `PWR_LED_K` via current limiting resistor R11 (1.0 kΩ) to GND |
| **2** | **Anode (+)** | Anode terminal | Connected directly to `3.3V_SYS` power rail |

## Application on CH32V307 JTAG Probe

Used as **`D1`** (Power LED). Operating at 3.3V with a 1.0 kΩ series resistor (`R11`):
$$I_F = \frac{3.3\text{ V} - 2.1\text{ V}}{1000\ \Omega} = 1.2\text{ mA}$$
Provides clean, low-power green illumination indicating system 3.3V rail health with minimal power draw.
