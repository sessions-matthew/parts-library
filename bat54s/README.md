# Changjing Tech (JSCJ) BAT54S KL4 (Dual Series Schottky Barrier Diode) Documentation

## Overview

The **BAT54S** (`KL4` marking) is a dual series-connected `30 V`, `200 mA` Schottky barrier diode array (`V_F = 0.24 V` max @ `0.1 mA`, `0.32 V` @ `1 mA`) in a `SOT-23` package. Used as `D_CLAMP0` (`AIN0`) and `D_CLAMP1` (`AIN1`) on `bbb_teaching_shield` to clamp the AM335x `TSC_ADC_SS` analog inputs safely between `GNDA_ADC` and `VDD_ADC` (`1.8 V`).

- **Converted Datasheet**: [`reference/bat54s_datasheet.md`](reference/bat54s_datasheet.md)

## Device Summary

- **Manufacturer**: Jiangsu Changjing Electronics Technology Co., Ltd. (JSCJ)
- **Manufacturer Part Number**: `BAT54S` (Marking `KL4`)
- **LCSC / JLCPCB Part Number**: **`C8592`** (JLCPCB Basic)
- **Package / Footprint**: `SOT-23` (`Package_TO_SOT_SMD:SOT-23`)
- **Ratings**: $V_{RRM} = 30\text{ V}$, $I_{FM} = 200\text{ mA}$, $V_F \le 0.32\text{ V}$ @ `1 mA`, $C_D \le 10\text{ pF}$

## Pin Configuration (`SOT-23`) & `bbb_teaching_shield` Wiring

| Pin | Internal Connection | `D_CLAMP0` (`AIN0`) | `D_CLAMP1` (`AIN1`) |
| :---: | :--- | :--- | :--- |
| **1** | Anode of Lower Diode (`1 → 3`) | `GNDA_ADC` | `GNDA_ADC` |
| **2** | Cathode of Upper Diode (`3 → 2`) | `VDD_ADC` (`1.8 V`) | `VDD_ADC` (`1.8 V`) |
| **3** | Series Midpoint (`COM`) | `AIN0` (`P9_39`) | `AIN1` (`P9_40`) |
