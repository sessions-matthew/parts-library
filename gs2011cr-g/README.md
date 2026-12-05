# Guangcai Display GS2011CR-G (0.20" SMD Common-Cathode 7-Segment Red LED Display) Documentation

## Overview

The **GS2011CR-G** is a miniature `10.0 × 6.9 × 3.0 mm` single-digit `0.20"` (`5.08 mm`) red common-cathode SMD 7-segment LED display with gray reflector face. Used as `DS1` (Left digit) and `DS2` (Right digit) on `bbb_teaching_shield`, matching KiCad's `Display_7Segment:KCSC02-105` pad geometry (`10.0 mm` center-to-center rows, `1.44 mm` pitch).

- **Converted Datasheet**: [`reference/gs2011cr-g_datasheet.md`](reference/gs2011cr-g_datasheet.md)

## Device Summary

- **Manufacturer**: Guangcai Display Technology Co., Ltd.
- **Manufacturer Part Number**: `GS2011CR-G` (`GS2011Cx` Common Cathode series)
- **LCSC / JLCPCB Part Number**: **`C22462630`**
- **KiCad Footprint**: `Display_7Segment:KCSC02-105` (`10.0 × 6.9 mm`, `1.44 mm` pad pitch)
- **Emitting Color**: Red (`645 nm` dominant), $V_F = 2.00\text{ V}$ typ / `2.50 V` max @ `10 mA`, $I_F(\max) = 30\text{ mA}$ DC

## Pin Configuration & `bbb_teaching_shield` Wiring

| Pin | Function | Net on `DS1` / `DS2` | Driven By |
| :---: | :--- | :--- | :--- |
| **1** | Cathode / Segment `E` | `SEG_E` | `U2.Q4` via `R_SEG_E` (`330 Ω`) |
| **2** | Segment `D` | `SEG_D` | `U2.Q3` via `R_SEG_D` (`330 Ω`) |
| **3, 8** | Common Cathode (`CC`) | `DIG1_K` / `DIG2_K` | `Q_DIG1` (`P8_27`) / `Q_DIG2` (`P8_29`) |
| **4** | Segment `C` | `SEG_C` | `U2.Q2` via `R_SEG_C` (`330 Ω`) |
| **5** | Decimal Point `DP` | `SEG_DP` | `U2.Q7` via `R_SEG_DP` (`330 Ω`) |
| **6** | Segment `B` | `SEG_B` | `U2.Q1` via `R_SEG_B` (`330 Ω`) |
| **7** | Segment `A` | `SEG_A` | `U2.Q0` via `R_SEG_A` (`330 Ω`) |
| **9** | Segment `F` | `SEG_F` | `U2.Q5` via `R_SEG_F` (`330 Ω`) |
| **10** | Segment `G` | `SEG_G` | `U2.Q6` via `R_SEG_G` (`330 Ω`) |
