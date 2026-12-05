# Omron B3U-1000P Tactile Switch Documentation

## Overview

The **B3U-1000P** is an ultra-small, top-actuated surface-mount tactile switch manufactured by Omron Electronics. With an ultra-compact footprint of 3.0 mm × 2.5 mm × 1.6 mm, it is ideal for high-density PCBs requiring manual reset or boot control.

## Device Summary

- **Manufacturer**: Omron Electronics
- **Manufacturer Part Number**: B3U-1000P
- **LCSC / JLCPCB Part Number**: C231329
- **Mounting Type**: Surface Mount Device (SMD / SMT)
- **Actuation Type**: Top-actuated, Round Button
- **Circuit**: SPST-NO (Single Pole, Single Throw, Normally Open)
- **Dimensions**: 3.0 mm (L) × 2.5 mm (W) × 1.6 mm (H)
- **Operating Force**: 1.50 ± 0.49 N (153 ± 50 gf)
- **Contact Rating**: 1 to 50 mA @ 3 to 12 V DC (Resistive load)
- **Contact Resistance**: 100 mΩ max
- **Insulation Resistance**: 100 MΩ min (@ 100V DC)
- **Dielectric Strength**: 250V AC, 50/60 Hz for 1 min
- **Operating Durability**: 200,000 operations minimum
- **Operating Temperature**: -25°C to +70°C

## Terminal / Pad Configuration

| Pad | Function | JTAG Probe Connection |
| :---: | :--- | :--- |
| **1** | Contact Terminal A | Signal (SW1: `MCU_NRST` / SW2: `3.3V_SYS`) |
| **2** | Contact Terminal B | Return (SW1: `GND` / SW2: `MCU_BOOT0`) |
