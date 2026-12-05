# YXC X32258MSB4SI 8.000 MHz Crystal Resonator Documentation

## Overview

The **X32258MSB4SI** (YSX321SL series) is an 8.000 MHz surface-mount 4-pad quartz crystal resonator manufactured by Yangxing Technology (YXC). Housed in a hermetically sealed 3.2 mm × 2.5 mm ceramic package, it provides the primary high-accuracy clock source for the CH32V307 microcontroller and its High-Speed USB 480 Mbps internal PHY PLL.

## Device Summary

- **Manufacturer**: YXC (Yangxing Technology)
- **Manufacturer Part Number**: X32258MSB4SI
- **Series**: YSX321SL
- **LCSC / JLCPCB Part Number**: C2682774
- **Alternative In-Stock Part**: C518154 (Suzhou Liming 3225-8.00-10-10-10/A)
- **Nominal Frequency**: 8.000 MHz
- **Package / Footprint**: SMD 3225-4P (3.2 mm × 2.5 mm × 0.70 mm)
- **Load Capacitance ($C_L$)**: 20 pF
- **Frequency Tolerance**: ±10 ppm (@ 25°C)
- **Frequency Stability**: ±20 ppm (-40°C to +85°C)
- **Equivalent Series Resistance (ESR)**: 120 Ω max
- **Shunt Capacitance ($C_0$)**: 2.0 pF max
- **Drive Level**: 100 µW (300 µW max)
- **Operating Temperature**: -40°C to +85°C

## Pin / Pad Configuration

| Pad | Name | Description |
| :---: | :--- | :--- |
| **1** | Crystal Terminal 1 | Connected to `OSC_IN` (CH32V307 Pin 5 / PD0) & C8 (18pF) |
| **2** | Case Ground | Connected to PCB Ground (`GND`) plane |
| **3** | Crystal Terminal 2 | Connected to `OSC_OUT` (CH32V307 Pin 6 / PD1) & C9 (18pF) |
| **4** | Case Ground | Connected to PCB Ground (`GND`) plane |
