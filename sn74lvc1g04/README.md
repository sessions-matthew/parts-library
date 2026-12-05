# Texas Instruments SN74LVC1G04DBVR (Single Inverter Gate) Documentation

## Overview

The **SN74LVC1G04DBVR** is a single CMOS inverter ($Y = \overline{A}$) operating from `1.65 V` to `5.5 V` in a `SOT-23-5` (`DBV`) package. Used as `U3` on `bbb_teaching_shield` to invert the BeagleBone Black active-low reset signal `SYS_RESETN` (`P9_10`) into active-low `/BUF_OE_N` for `U1` and `U4` (`/OE`).

- **Converted Datasheet**: [`reference/sn74lvc1g04_datasheet.md`](reference/sn74lvc1g04_datasheet.md)

## Device Summary

- **Manufacturer**: Texas Instruments
- **Manufacturer Part Number**: `SN74LVC1G04DBVR`
- **LCSC / JLCPCB Part Number**: **`C7827`** (JLCPCB Basic)
- **Package / Footprint**: `SOT-23-5` (`Package_TO_SOT_SMD:SOT-23-5`, TI `DBV` pinout)
- **Supply Voltage ($V_{CC}$)**: `1.65 V – 5.5 V` (operated at `3.3 V`)
- **Output Drive ($I_{OH}$/$I_{OL}$)**: `±24 mA` @ `3.0 V` | $t_{pd(\max)} = 3.3\text{ ns}$ @ `3.3 V`

## Pin Configuration (`SOT-23-5` `DBV`) & `bbb_teaching_shield` Wiring

| Pin | Name | Net / Function |
| :---: | :--- | :--- |
| **1** | `NC` | No Connect |
| **2** | `A` | `RST_IN` (`P9_10 SYS_RESETN` via `330 Ω` `R_RST_SER` + `10 kΩ` `R_RST_PD` to `GND`) |
| **3** | `GND` | `GND` |
| **4** | `Y` | `BUF_OE_N` (`→ U1.19` and `U4.19` `~OE`, High-Z whenever reset is asserted) |
| **5** | `VCC` | `3.3V_SYS` (+ `0.1 µF` `C_U3`) |
