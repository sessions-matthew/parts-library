# Texas Instruments TMP102AIDRLR (Low-Power I2C Digital Temperature Sensor) Documentation

## Overview

The **TMP102AIDRLR** is a 12-bit (`0.0625 °C` resolution) two-wire/I2C/SMBus digital temperature sensor operating from `1.4 V` to `3.6 V` in a tiny `1.6 × 1.6 mm` `SOT-563` (`DRL`) package. Used as `U_TEMP` on `bbb_teaching_shield` on `I2C2` (`0x48`).

- **Converted Datasheet**: [`reference/tmp102_datasheet.md`](reference/tmp102_datasheet.md)

## Device Summary

- **Manufacturer**: Texas Instruments
- **Manufacturer Part Number**: `TMP102AIDRLR`
- **LCSC / JLCPCB Part Number**: **`C99269`**
- **Package / Footprint**: `SOT-563` (`Package_TO_SOT_SMD:SOT-563`)
- **Supply Voltage ($V+$)**: `1.4 V – 3.6 V` (`3.3 V` nominal)
- **I2C 7-Bit Address**: `0x48` (`ADD0` = `GND`)

## Pin Configuration (`SOT-563` `DRL`) & `bbb_teaching_shield` Wiring

| Pin | Name | Type | Net on `bbb_teaching_shield` |
| :---: | :--- | :--- | :--- |
| **1** | `SCL` | I2C Clock Input | `I2C2_SCL` (protected `P9_19` via `R_I2C_SCL_SER`, `4.7 kΩ` PU) |
| **2** | `GND` | Ground | `GND` |
| **3** | `ALERT` | Open-Drain Alert Out | `TMP_ALERT_N` (`10 kΩ` PU `R_TMP_ALT`, `1.0 kΩ` `R_TMP_SER` → `P9_12` `GPIO1_28`) |
| **4** | `ADD0` | Address Select | `GND` (`0x48`) |
| **5** | `V+` | Power Supply | `3.3V_SYS` (+ `0.1 µF` `C_TEMP`) |
| **6** | `SDA` | I2C Bidirectional Data | `I2C2_SDA` (protected `P9_20` via `R_I2C_SDA_SER`, `4.7 kΩ` PU) |
