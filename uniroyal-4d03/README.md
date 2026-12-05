# UNI-ROYAL 4D03 (`0603×4`) Isolated Resistor Array Documentation

## Overview

The **UNI-ROYAL 4D03** (`0603×4`, 8-terminal convex rectangular package) is a 4-element isolated thick-film surface-mount chip resistor array manufactured by Uniroyal Electronics Global Co., Ltd. Each array integrates four electrically independent `1/16 W` resistors on a `3.20 × 1.60 × 0.50 mm` alumina substrate with `0.80 mm` terminal pitch (`4` per side).

In **zig-probe** (`pcb_v2/`), four `4D03` arrays (`RN1`–`RN4`) replace 16 discrete `0402` resistors to reduce pick-and-place component count and provide monolithic thermal tracking for the `V_TGT` / `JTAG_VTREF` ADC voltage dividers.

- **Converted Datasheet**: [`reference/uniroyal-4d03_datasheet.md`](reference/uniroyal-4d03_datasheet.md)

## Device Summary

- **Manufacturer**: UNI-ROYAL (Uniroyal Electronics Global Co., Ltd.)
- **Package / Footprint**: `4D03` (`0603×4` Convex 8-Pin, KiCad `Resistor_SMD:R_Array_Convex_4x0603`)
- **Body Dimensions**: `3.20 ± 0.20 mm` (L) × `1.60 ± 0.20 mm` (W) × `0.50 ± 0.10 mm` (T), `0.80 ± 0.10 mm` pitch
- **Rated Power per Element (`70 °C`)**: `1/16 W` (`62.5 mW`)
- **Max Working Voltage**: `50 V` (`100 V` max overload, `300 V` dielectric withstanding)
- **Resistance Tolerance**: `±5%` (`J`)
- **Temperature Coefficient**: `±200 ppm/°C` (`≥ 10 Ω`)
- **Operating Temperature**: `-55 °C` to `+155 °C`

## Parts Used in `pcb_v2/` (JLCPCB Basic Parts)

| Reference | MPN | LCSC / JLCPCB | Value | Circuit Function |
| :---: | :--- | :---: | :---: | :--- |
| `RN1` | `4D03WGJ0102T5E` | `C20197` | `4 × 1.0 kΩ` | Current-limiting array for `D3` (`TGT`), `D4` (`SER`), `D5` (`ERR`), `D2` (`ACT`) |
| `RN2` | `4D03WGJ0220T5E` | `C12008` | `4 × 22 Ω` | Series damping on `JTAG_TMS`, `JTAG_TCK`, `JTAG_TDI`, `JTAG_NTRST` |
| `RN3` | `4D03WGJ0103T5E` | `C29718` | `4 × 10 kΩ` | Matched `2:1` ADC dividers for `VTREF_ADC` (`PA1`) & `EXT_VTREF_ADC` (`PA2`) |
| `RN4` | `4D03WGJ0103T5E` | `C29718` | `4 × 10 kΩ` | `V_TGT` pull-ups on `JTAG_TDO`, `EMU0`, `EMU1` & `GND` pull-down on `JTAG_RTCK` |

## Pinout (`R1..R4` Isolated Elements)

| Pins | Element | Orientation |
| :---: | :---: | :--- |
| `1` – `8` | `R1` | Element 1 (adjacent ends) |
| `2` – `7` | `R2` | Element 2 |
| `3` – `6` | `R3` | Element 3 |
| `4` – `5` | `R4` | Element 4 (opposite end) |
