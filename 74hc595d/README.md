# Nexperia 74HC595D,118 (8-Bit Serial-In, Parallel-Out Shift Register with Output Latches) Documentation

## Overview

The **74HC595D,118** is a high-speed Si-gate CMOS 8-bit serial-in, serial/parallel-out shift register with a separate D-type storage latch (`STCP`), asynchronous active-low master reset (`~MR`), and 3-state parallel outputs in a `SOIC-16` (`SOT109-1`) package. Used as `U2` on `bbb_teaching_shield` to drive the 8 segments (`A..G, DP`) of both multiplexed 7-segment displays (`DS1`, `DS2`) from 3 `McSPI1` / `GPIO3` lines (`P9_30`, `P9_31`, `P9_28`).

- **Converted Datasheet**: [`reference/74hc595d_datasheet.md`](reference/74hc595d_datasheet.md)

## Device Summary

- **Manufacturer**: Nexperia
- **Manufacturer Part Number**: `74HC595D,118`
- **LCSC / JLCPCB Part Number**: **`C5947`** (JLCPCB Basic)
- **Package / Footprint**: `SOIC-16` (`Package_SO:SOIC-16_3.9x9.9mm_P1.27mm`)
- **Output Drive Current**: `±35 mA` max per `Qn` pin; `±70 mA` total $I_{CC}/I_{GND}$ rating

## Pin Configuration (`SOIC-16`) & `bbb_teaching_shield` Wiring

| Pin | Symbol | Net / Segment | Notes |
| :---: | :--- | :--- | :--- |
| **15** | `Q0` | `SR_QA` → `R_SEG_A` (`330 Ω`) → `SEG_A` | `bit 0` after 8-bit shift |
| **1..7** | `Q1..Q7` | `SR_QB..QH` → `R_SEG_B..DP` (`330 Ω`) → `SEG_B..DP` | `bit 1..7` |
| **8** | `GND` | `GND` | Ground |
| **9** | `Q7S` | `NC` | Cascade serial out unused |
| **10** | `~MR` | `3.3V_SYS` | Master reset disabled |
| **11** | `SHCP` | `SR_CLK` (`← P9_31 SPI1_SCLK` via `330 Ω`) | Shift clock (rising edge) |
| **12** | `STCP` | `SR_LAT` (`← P9_28 SPI1_CS0` via `330 Ω`) | Storage latch clock (rising edge) |
| **13** | `~OE` | `GND` | Parallel outputs enabled |
| **14** | `DS` | `SR_SER` (`← P9_30 SPI1_D1` via `330 Ω`) | Serial data input |
| **16** | `VCC` | `3.3V_SYS` (+ `0.1 µF` `C_U2`) | Power supply |
