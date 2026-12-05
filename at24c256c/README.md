# Microchip AT24C256C-SSHL-T (256-Kbit I2C Serial EEPROM) Documentation

## Overview

The **AT24C256C-SSHL-T** is a 256-Kbit (`32,768 × 8`-bit) two-wire/I2C serial EEPROM operating from `1.7 V` to `5.5 V` (up to `400 kHz` / `1 MHz`, 64-byte page write) in an 8-lead `SOIC-8` package. Used as `U_EEP` on `bbb_teaching_shield` on `I2C2` at address `0x50` (avoiding the BeagleBone Black cape EEPROM range `0x54–0x57`).

- **Converted Datasheet**: [`reference/at24c256c_datasheet.md`](reference/at24c256c_datasheet.md)

## Device Summary

- **Manufacturer**: Microchip Technology (formerly Atmel)
- **Manufacturer Part Number**: `AT24C256C-SSHL-T`
- **LCSC / JLCPCB Part Number**: **`C6482`** (JLCPCB Basic)
- **Package / Footprint**: `SOIC-8` (`Package_SO:SOIC-8_3.9x4.9mm_P1.27mm`)
- **Supply Voltage ($V_{CC}$)**: `1.7 V – 5.5 V` (`3.3 V` nominal)
- **I2C 7-Bit Address**: `0x50` (`A2:A0` = `000`)

## Pin Configuration (`SOIC-8`) & `bbb_teaching_shield` Wiring

| Pin | Name | Function | Net on `bbb_teaching_shield` |
| :---: | :--- | :--- | :--- |
| **1, 2, 3** | `A0`, `A1`, `A2` | Device Address Bits `[2:0]` | `GND` (`0x50`) |
| **4** | `GND` | Ground | `GND` |
| **5** | `SDA` | Serial Data (Open-Drain I/O) | `I2C2_SDA` (protected `P9_20`) |
| **6** | `SCL` | Serial Clock Input | `I2C2_SCL` (protected `P9_19`) |
| **7** | `WP` | Write Protect (Active High) | `GND` (writes enabled) |
| **8** | `VCC` | Power Supply | `3.3V_SYS` (+ `0.1 µF` `C_EEP`) |
