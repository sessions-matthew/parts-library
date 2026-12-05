# Changjing Tech (JSCJ) 1N4148WS (Fast Switching Diode, SOD-323) Documentation

## Overview

The **1N4148WS** is a `100 V`, `300 mA` (`150 mA` rectified, $t_{rr} = 4\text{ ns}$) fast switching diode in `SOD-323`. Used as `D_BUZ` across the passive piezo buzzer `BZ1` (`PKLCS1212E2000-R1`) on `bbb_teaching_shield` to clamp switching voltage spikes across low-side MOSFET `Q_BUZ`.

- **Converted Datasheet**: [`reference/1n4148ws_datasheet.md`](reference/1n4148ws_datasheet.md)

## Device Summary

- **Manufacturer**: Jiangsu Changjing Electronics Technology Co., Ltd. (JSCJ)
- **Manufacturer Part Number**: `1N4148WS` (Marking `T6`/`T4`)
- **LCSC / JLCPCB Part Number**: **`C2128`** (JLCPCB Basic)
- **Package / Footprint**: `SOD-323` (`Diode_SMD:D_SOD-323`)
- **Ratings**: $V_{RRM} = 100\text{ V}$, $I_{FM} = 300\text{ mA}$, $t_{rr} = 4\text{ ns}$

## Pin Configuration (`SOD-323`) & `bbb_teaching_shield` Wiring

| Pin | Polarity | Net on `bbb_teaching_shield` |
| :---: | :--- | :--- |
| **1** *(cathode band)* | Cathode (`K`) | `3.3V_SYS` |
| **2** | Anode (`A`) | `BUZ_SW` (`Q_BUZ` Drain / `BZ1` terminal 2) |
