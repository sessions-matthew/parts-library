# MEIHUA MHP5050RGBDT (5050 6-Pin PLCC Full-Color RGB LED) Documentation

## Overview

The **MHP5050RGBDT** is a 6-pin `5.0 × 5.0 × 1.55 mm` SMD 5050 RGB LED with isolated anodes and cathodes for all three dies (Brilliant Red, Green, Blue) and a white diffused top lens. Used as `D_RGB` on `bbb_teaching_shield` with low-side `AO3400A` PWM drivers (`P9_14` Red, `P9_16` Green, `P8_13` Blue).

- **Converted Datasheet**: [`reference/mhp5050rgbdt_datasheet.md`](reference/mhp5050rgbdt_datasheet.md)

## Device Summary

- **Manufacturer**: Lianyungang Meihua Electronics Technology Co., Ltd.
- **Manufacturer Part Number**: `MHP5050RGBDT` (Rev. 5)
- **LCSC / JLCPCB Part Number**: **`C409780`**
- **Package / Footprint**: `5050-6` (`LED_SMD:LED_RGB_5050-6`)
- **Forward Voltage ($V_F$ @ `20 mA`)**: Red `1.95 – 2.35 V`; Green `2.75 – 3.35 V`; Blue `2.75 – 3.35 V`
- **Continuous Forward Current ($I_F(\max)$)**: Red `50 mA`; Green `30 mA`; Blue `30 mA`

## Pin Configuration & `LED_RGB_5050-6` Alignment

Per datasheet Rev. 5 page 2, the **`-Cathode Mark`** corner bevel is at **Blue Cathode (MHP Pin 2)**, with all three cathodes along that chamfered side (`B K, G K, R K`) and all three anodes opposite (`B A, G A, R A`). Aligning MHP Pin 2 (`-Cathode Mark`) to the chamfered Pad `1` corner of `LED_SMD:LED_RGB_5050-6`:

| KiCad Pad (`LED_RGB_5050-6`) | MHP Pin | Color & Polarity | `bbb_teaching_shield` Net | PWM Source |
| :---: | :---: | :--- | :--- | :--- |
| **1** *(chamfered corner)* | `2` | **Blue Cathode (`-`)** | `RGB_BK` | `Q_RGB_B` ← `P8_13` (`EHRPWM2B`) |
| **2** | `4` | **Green Cathode (`-`)** | `RGB_GK` | `Q_RGB_G` ← `P9_16` (`EHRPWM1B`) |
| **3** | `6` | **Red Cathode (`-`)** | `RGB_RK` | `Q_RGB_R` ← `P9_14` (`EHRPWM1A`) |
| **4** | `5` | **Red Anode (`+`)** | `RGB_RA` | `3.3V_SYS` via `R_RGB_R` (`330 Ω`) |
| **5** | `3` | **Green Anode (`+`)** | `RGB_GA` | `3.3V_SYS` via `R_RGB_G` (`330 Ω`) |
| **6** | `1` | **Blue Anode (`+`)** | `RGB_BA` | `3.3V_SYS` via `R_RGB_B` (`330 Ω`) |
