# Omron B3U-3000P Right-Angle Tactile Switch Documentation

## Overview

The **B3U-3000P** is an ultra-small, side-actuated (right-angle) surface-mount tactile switch manufactured by Omron Electronics. Its `3.0 × 2.5 mm` footprint with edge-facing plunger allows recessed `RST` and `BOOT` pushbuttons along the enclosure perimeter.

- **Converted Datasheet**: [`reference/b3u-3000p_datasheet.md`](reference/b3u-3000p_datasheet.md)

## Device Summary

- **Manufacturer**: Omron Electronics
- **Manufacturer Part Number**: `B3U-3000P` (without ground terminal or boss)
- **LCSC / JLCPCB Part Number**: `C963349`
- **Mounting Type**: Surface Mount Device (SMD / SMT), Right-Angle / Side-Actuated
- **Circuit**: SPST-NO (Single Pole, Single Throw, Normally Open)
- **Operating Force (`OF`)**: `1.59 ± 0.49 N` (`162 ± 50 gf`)
- **Pretravel (`PT`)**: `0.2 mm` (`+0.2 / -0.1 mm`)
- **Contact Rating (Resistive)**: `1` to `50 mA` @ `3` to `12 V DC` (`10 µA @ 1 V DC` min reference)
- **Contact Resistance**: `100 mΩ` max
- **Insulation Resistance**: `100 MΩ` min (@ `100 V DC`)
- **Dielectric Strength**: `250 V AC`, `50/60 Hz` for `1 min`
- **Operating Durability**: `100,000` operations minimum (`B3U-3000` series)
- **Operating Temperature**: `-25 °C` to `+70 °C`, IEC IP40

## Terminal / Pad Configuration

| Pad | Function | `zig-probe` Connection |
| :---: | :--- | :--- |
| **1** | Contact Terminal A | Signal (`SW1`: `MCU_NRST` / `SW2`: `3.3V_SYS`) |
| **2** | Contact Terminal B | Return (`SW1`: `GND` / `SW2`: `MCU_BOOT0`) |
