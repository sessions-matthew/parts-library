# onsemi MMSZ4678T1G (1.8 V, 500 mW SOD-123 Zener Voltage Regulator) Documentation

## Overview

The **MMSZ4678T1G** is a `1.8 V` nominal (`1.71 – 1.89 V` @ `50 µA`), `500 mW` surface-mount Zener diode in `SOD-123` (`Case 425-04`). Used as `D_Z1V8` across `VDD_ADC` (`P9_32`) and `GNDA_ADC` (`P9_34`) on `bbb_teaching_shield` as an over-voltage clamp protecting the AM335x's non-3.3 V-tolerant `1.8 V` `TSC_ADC_SS` domain.

- **Converted Datasheet**: [`reference/mmsz4678t1g_datasheet.md`](reference/mmsz4678t1g_datasheet.md)

## Device Summary

- **Manufacturer**: onsemi
- **Manufacturer Part Number**: `MMSZ4678T1G` (Device Marking `CC`)
- **LCSC / JLCPCB Part Number**: **`C36599`**
- **Package / Footprint**: `SOD-123` (`Diode_SMD:D_SOD-123`)
- **Zener Voltage ($V_Z$ @ `50 µA`)**: `1.71 V` min / `1.80 V` nom / `1.89 V` max | $P_D = 500\text{ mW}$

## Pin Configuration (`SOD-123`) & `bbb_teaching_shield` Wiring

| Pin | Polarity | Net on `bbb_teaching_shield` |
| :---: | :--- | :--- |
| **1** *(cathode band)* | Cathode (`K`) | `VDD_ADC` (`P9_32`, `1.8 V`) |
| **2** | Anode (`A`) | `GNDA_ADC` (`P9_34`) |
