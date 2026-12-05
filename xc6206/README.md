# Torex XC6206P332MR-G (3.3 V 200 mA CMOS LDO Regulator) Documentation

## Overview

The **XC6206P332MR-G** is a fixed `3.3 V` (`±2%`) `200 mA` low-quiescent (`1.0 µA` typ) CMOS low-dropout linear regulator with built-in current limit (`250 mA` typ) and short-circuit foldback protection, ceramic-capacitor stable down to `1.0 µF`. Selected as a **JLCPCB Basic** part (`C5446`) for `U2` (`5V_USB -> 3.3V_SYS` system rail) on `zig-probe` Rev 6.1 (`pcb_v2`).

- **Converted Datasheet**: [`reference/xc6206_datasheet.md`](reference/xc6206_datasheet.md)

## Device Summary

- **Manufacturer**: Torex Semiconductor
- **Manufacturer Part Number**: `XC6206P332MR-G`
- **LCSC / JLCPCB Part Number**: **`C5446`** (JLCPCB Basic)
- **Package / Footprint**: `SOT-23` (`2.9 × 1.6 mm` body, `2.8 ± 0.2 mm` lead span -> `Package_TO_SOT_SMD:SOT-23-3`)
- **Output Voltage**: Fixed `3.3 V ± 2%` (`>= 2.0 V` grade `2` is `±1%` / `±2%` per suffix)
- **Max Output Current**: `200 mA` (foldback current limit)
- **Dropout Voltage**: `250 mV` typ @ `100 mA`
- **Max Input Voltage**: `6.0 V` (absolute max `6.5 V`)
- **Quiescent Current ($I_{SS}$)**: `1.0 µA` typ (`3.0 µA` max)

## Pin Assignment (`SOT-23-3`)

| Pin | Name | Probe v2 Net | Function |
| :---: | :--- | :--- | :--- |
| **1** | `VSS` | `GND` | Ground |
| **2** | `VOUT` | `3.3V_SYS` | Regulated `3.3 V` output (`C2 = 10 µF` ceramic) |
| **3** | `VIN` | `5V_USB` | Unregulated `5 V` USB input (`C1 = 10 µF` ceramic) |
