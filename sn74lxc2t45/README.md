# TI SN74LXC2T45 Dual-Bit Voltage Translator Documentation

## Overview

The **SN74LXC2T45** (`SN74LXC2T45DCUR`) is a dual-bit, dual-supply non-inverting bidirectional voltage-level transceiver from Texas Instruments supporting independent `1.1 V` to `5.5 V` operation on both `VCCA` and `VCCB` at data rates up to `420 Mbps`. It includes Schmitt-trigger inputs, glitch-free power sequencing, `I_OFF` partial power-down protection, and `VCC` isolation / `I_OFF-float` (all I/Os become High-Z whenever either supply is `< 100 mV` or disconnected).

In **zig-probe** (`pcb_v2/`), `6× SN74LXC2T45DCUR` (`U3`, `U4`, `U5`, `U8`, `U9`, `U10`) translate every JTAG, SWD, `RTCK`, and reversible `USART1` signal across the `3.3 V` CH32V307 domain (`VCCA`) and `1.10 V – 5.50 V` target domain (`VCCB = V_TGT`).

- **Converted Datasheet**: [`reference/sn74lxc2t45_datasheet.md`](reference/sn74lxc2t45_datasheet.md)

## Device Summary

- **Manufacturer**: Texas Instruments
- **Manufacturer Part Number**: `SN74LXC2T45DCUR`
- **LCSC / JLCPCB Part Number**: `C5217891`
- **Package**: `VSSOP-8` (`DCU`, `2.30 × 2.00 mm`, `0.50 mm` pitch)
- **Supply Voltage Range (`VCCA`, `VCCB`)**: `1.1 V` to `5.5 V`
- **Max Data Rate**: Up to `420 Mbps` (`3.3 V` to `5.0 V`)
- **Output Drive (`IOH` / `IOL`)**: `±32 mA` @ `4.5 V`, `±24 mA` @ `3.0 V`, `±12 mA` @ `2.3 V`, `±8 mA` @ `1.65 V`, `±0.1 mA` @ `1.1 V`
- **Quiescent Current**: `3 µA` max (`25 °C`), `6 µA` max (`-40 °C` to `125 °C`)
- **Control Reference**: `DIR` is referenced to `VCCA` (`HIGH = A->B`, `LOW = B->A`), with integrated static pull-down
- **Safety / Isolation**: `VCC` isolation & `I_OFF-float` (`VCC < 100 mV` -> Hi-Z); `I_OFF` supports partial power-down up to `5.5 V`; over-voltage tolerant inputs (`0–5.5 V`)
- **ESD Ratings**: `±4000 V` HBM, `±1000 V` CDM

## Pin Configuration (`VSSOP-8` `DCU`)

| Pin | Name | Type | Description |
| :---: | :--- | :--- | :--- |
| **1** | `VCCA` | Supply | A-port supply voltage (`1.1 V – 5.5 V`; `3.3V_SYS` on `zig-probe`) |
| **2** | `A1` | I/O | Data I/O 1 referenced to `VCCA` |
| **3** | `A2` | I/O | Data I/O 2 referenced to `VCCA` |
| **4** | `GND` | Supply | Ground reference |
| **5** | `DIR` | Input | Direction control referenced to `VCCA` (`HIGH = A->B`, `LOW = B->A`) |
| **6** | `B2` | I/O | Data I/O 2 referenced to `VCCB` |
| **7** | `B1` | I/O | Data I/O 1 referenced to `VCCB` |
| **8** | `VCCB` | Supply | B-port supply voltage (`1.1 V – 5.5 V`; `V_TGT` on `zig-probe`) |
