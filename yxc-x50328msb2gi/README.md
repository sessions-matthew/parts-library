# YXC X50328MSB2GI (8.000 MHz 5032-2P Quartz Crystal) Documentation

## Overview

The **X50328MSB2GI** (`YSX530GA` series) is a `5.0 × 3.2 × 0.9–1.2 mm` 2-pad glass-sealed `8.000 MHz` quartz crystal resonator manufactured by Yangxing Technology (YXC). Selected as a **JLCPCB Basic** part (`C115962`) for `Y1` (`CH32V307` HSE clock feeding the USB 2.0 HS PLL) on `zig-probe` Rev 6.1 (`pcb_v2`).

- **Converted Datasheet**: [`reference/yxc-x50328msb2gi_datasheet.md`](reference/yxc-x50328msb2gi_datasheet.md)

## Device Summary

- **Manufacturer**: YXC (Yangxing Technology)
- **Manufacturer Part Number**: `X50328MSB2GI`
- **LCSC / JLCPCB Part Number**: **`C115962`** (JLCPCB Basic)
- **Package / Footprint**: `SMD5032-2P` (`Crystal:Crystal_SMD_5032-2Pin_5.0x3.2mm`)
- **Nominal Frequency**: `8.000 MHz` (AT Fundamental)
- **Load Capacitance ($C_L$)**: `20 pF` (paired with `C8 = C9 = 22 pF` 50 V C0G `C1555`)
- **Frequency Tolerance / Stability**: `±10 ppm` (@ `25 °C`) / `±20 ppm` (`-40 °C` to `+85 °C`)
- **ESR**: `80 Ω` max | **Drive Level**: `100 µW` typ (`300 µW` max)

## Pinout

| Pad | Net | Description |
| :---: | :--- | :--- |
| **1** | `OSC_IN` | `CH32V307` Pin 5 (`PD0/OSC_IN`) + `C8` (`22 pF`) |
| **2** | `OSC_OUT` | `CH32V307` Pin 6 (`PD1/OSC_OUT`) + `C9` (`22 pF`) |
