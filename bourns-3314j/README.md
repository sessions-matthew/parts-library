# Bourns 3314J-1-103E (4 mm SMD Single-Turn Trimming Potentiometer, 10 kΩ) Documentation

## Overview

The **3314J-1-103E** is a sealed `4.5 × 4.5 mm` single-turn top-adjust J-hook SMD cermet trimming potentiometer rated at `10 kΩ` ±`20%`, `0.25 W`. Used as `RV1` on `bbb_teaching_shield` powered from `1.8 V` `VDD_ADC` to provide an adjustable analog test voltage on AM335x `AIN0` (`P9_39`) via a `1.0 kΩ + 0.1 µF` RC filter.

- **Converted Datasheet**: [`reference/bourns-3314j_datasheet.md`](reference/bourns-3314j_datasheet.md)

## Device Summary

- **Manufacturer**: Bourns
- **Manufacturer Part Number**: `3314J-1-103E`
- **LCSC / JLCPCB Part Number**: **`C36376`**
- **Package / Footprint**: `3314J` (`Potentiometer_SMD:Potentiometer_Bourns_3314J_Vertical`)
- **Resistance / Power**: `10 kΩ` (`103`), `0.25 W` (@ `70 °C`), `210°` effective rotational travel

## Pin Configuration & `bbb_teaching_shield` Wiring

| Pin | Terminal | Net on `bbb_teaching_shield` |
| :---: | :--- | :--- |
| **1** | End Terminal 1 | `VDD_ADC` (`1.8 V`, `P9_32`) |
| **2** | Wiper (center pad) | `POT_WIPER` (`→ 1.0 kΩ` `R_AIN0_SER` → `AIN0` `P9_39`) |
| **3** | End Terminal 3 | `GNDA_ADC` (`P9_34`) |
