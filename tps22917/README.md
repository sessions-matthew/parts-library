# TI TPS22917 Reverse-Current-Blocking Load Switch Documentation

## Overview

The **TPS22917** (`TPS22917DBVR`) is a `1.0 V – 5.5 V`, `2 A`, `80 mΩ` ultra-low-leakage single-channel load switch from Texas Instruments featuring **Always-On True Reverse Current Blocking (RCB)** (`-1 µA` max reverse leakage even when disabled or when `VOUT > VIN`), controlled output slew rate via `CT`, smart `ON` pin pulldown, and optional Quick Output Discharge (`QOD`).

In **zig-probe** (`pcb_v2/`), `3× TPS22917DBVR` (`U13` `V_REG -> V_TGT`, `U14` `V_REG -> JTAG_VTREF`, `U15` `JTAG_VTREF -> V_TGT`) implement switchless selection between external target `VTref` sensing, internal translator reference bias, and programmable target power supply with **`QOD` left floating** so disabled switches never load external targets.

- **Converted Datasheet**: [`reference/tps22917_datasheet.md`](reference/tps22917_datasheet.md)

## Device Summary

- **Manufacturer**: Texas Instruments
- **Manufacturer Part Number**: `TPS22917DBVR`
- **LCSC / JLCPCB Part Number**: `C2681320`
- **Package**: `SOT-23-6` (`DBV`, `2.90 × 1.60 mm`)
- **Input Voltage (`VIN`)**: `1.0 V` to `5.5 V`
- **Max Continuous Current (`IMAX`)**: `2 A` (`2.5 A` pulsed `< 300 µs`)
- **On-Resistance (`RON`)**: `80 mΩ` typ @ `5 V`, `120 mΩ` typ @ `1.8 V`, `220 mΩ` typ @ `1 V`
- **Quiescent / Shutdown Current**: `0.5 µA` ON (`IQ`), `10 nA` OFF (`ISD`)
- **Always-On Reverse Current Blocking**: `IRCB = -500 mA` typ activation, `IIN,RCB = -1 µA` max reverse leakage
- **Smart `ON` Pulldown**: `750 kΩ` typ when `ON <= VIL`; disconnects (`10 nA` max) when `ON >= VIH`
- **Slew Rate / Turn-On (`CT`)**: `100 µs` @ `5 V` with `CT` floating; `4000 µs` with `CT = 1000 pF`
- **Quick Output Discharge (`QOD`)**: Internal `>= 150 Ω` when tied to `VOUT`; **disabled when `QOD` is left floating**
- **ESD Ratings**: `±2000 V` HBM, `±500 V` CDM

## Pin Configuration (`SOT-23-6` `DBV`)

| Pin | Name | I/O | Description |
| :---: | :--- | :---: | :--- |
| **1** | `VIN` | I | Switch input (`1.0 V – 5.5 V`) |
| **2** | `GND` | - | Device ground |
| **3** | `ON` | I | Active-high switch control input (do not leave floating) |
| **4** | `CT` | O | Slew-rate timing capacitor to `VIN` (leave floating for fastest `~100 µs` turn-on) |
| **5** | `QOD` | O | Quick Output Discharge pin (leave floating to disable output discharge) |
| **6** | `VOUT` | O | Switch output |
