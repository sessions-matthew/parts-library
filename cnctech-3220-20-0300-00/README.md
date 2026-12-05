# CNC Tech 3220-20-0300-00 Shrouded CoreSight-20 / MIPI-20 Header Documentation

## Overview

The **CNC Tech `3220-20-0300-00`** is a 20-pin (`2×10`), `1.27 mm` (`0.050"`) pitch surface-mount shrouded box header with a polarizing keyway notch. On `zig-probe` Rev 6.1 (`pcb_v2/`), `J2` uses the standard **ARM CoreSight-20 (`Cortex Debug+ETM` / `MIPI-20`)** pinout on Pins `1–10` and `12/15/16/17/19`, while keeping Pins `11, 13, 14` unconnected for SEGGER 19-pin / ETM safety and routing TI `cTI-20` sideband triggers (`EMU0`/`EMU1`) onto Pins `18` & `20`.

- **Converted Datasheet**: [`reference/cnctech-3220-20-0300-00_datasheet.md`](reference/cnctech-3220-20-0300-00_datasheet.md)

## Device Summary

- **Manufacturer**: CNC Tech, LLC
- **Manufacturer Part Number**: `3220-20-0300-00`
- **LCSC / JLCPCB Part Number**: `C2906163`
- **Pin Count / Pitch**: `20` positions (`2×10`), `1.27 mm × 1.27 mm` pitch
- **Shroud / Polarization**: Full 4-wall shrouded box with center keyway slot
- **Current Rating**: `1 A` AC/DC per contact
- **Contact Resistance**: `20 mΩ` max
- **Insulator Resistance**: `1000 MΩ` min
- **Dielectric Withstanding Voltage**: `500 V AC`
- **Materials**: Brass contacts with Flash Gold plating; Nylon-6T UL 94V-0 insulator
- **Operating Temperature**: `-40 °C` to `+105 °C`

## Pin Configuration (`zig-probe` CoreSight-20 + TI Sideband Header `J2`)

| Odd Pin | Signal | Even Pin | Signal |
| :---: | :--- | :---: | :--- |
| **1** | `JTAG_VTREF` (`VTref` / Switchable `V_SUPPLY`) | **2** | `JTAG_TMS` / `SWDIO` |
| **3** | `GND` | **4** | `JTAG_TCK` / `SWCLK` |
| **5** | `GND` | **6** | `JTAG_TDO` / `SWO` (`PB14` + `PB11`) |
| **7** | `KEY` (`NC`) | **8** | `JTAG_TDI` (`Hi-Z` in SWD) |
| **9** | `GND` (`GNDDetect`) | **10** | `JTAG_NSRST` (`I_off` Open-Drain) |
| **11** | `NC` *(SEGGER `+5V` safe)* | **12** | `JTAG_RTCK` *(MIPI-20 `RTCK`)* |
| **13** | `NC` *(SEGGER `+5V` safe)* | **14** | `NC` *(avoids `TRACEDATA[0]`)* |
| **15** | `GND` | **16** | `JTAG_NTRST` *(MIPI-20 `nTRST`, `Hi-Z` in SWD)* |
| **17** | `GND` | **18** | `JTAG_EMU0` *(`4.7 kΩ` to `V_TGT`)* |
| **19** | `GND` | **20** | `JTAG_EMU1` *(`4.7 kΩ` to `V_TGT`)* |

## Passive `CoreSight-20 -> TI cTI-20` Adapter Map

| Signal | CoreSight-20 (`J2`, `1.27×1.27`) | TI `cTI-20` (`1.27×2.54`) |
| :--- | :---: | :---: |
| `VTREF` | **1** | **5** |
| `TMS` | **2** | **1** |
| `TCK` | **4** | **11** |
| `TDO` | **6** | **7** |
| `TDI` | **8** | **3** |
| `nSRST` | **10** | **15** |
| `RTCK` | **12** | **9** |
| `nTRST` | **16** | **2** |
| `EMU0` | **18** | **13** |
| `EMU1` | **20** | **14** |
| `GND` | **3, 5, 9, 15, 17, 19** | **4, 8, 10, 12, 16, 18, 20** |
| `KEY / NC` | `7, 11, 13, 14` | `6 (KEY), 17, 19` |
