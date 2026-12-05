# 74LVC1G07 Documentation

## Overview

The **74LVC1G07** is a single non-inverting buffer/driver with an open-drain output capable of sinking high current and interfacing safely with mixed-voltage logic rails up to `5.5 V`. Its `I_OFF` partial power-down circuitry disables the output and prevents damaging back-current when powered down.

In **zig-probe** (`pcb_v2/`), **`U7`** uses Nexperia **`74LVC1G07GV,125`** (`SOT-23-5`, LCSC `C7922`, pin-compatible with the Diodes Inc `74LVC1G07` reference datasheet) to isolate and drive the target open-drain `nSRST` reset line (`J2` Pin 15) across `1.10 V – 5.50 V` target domains.

- **Converted Datasheet**: [`reference/74lvc1g07_datasheet.md`](reference/74lvc1g07_datasheet.md)

## Device Summary

- **Manufacturer / MPN (`zig-probe` BOM)**: Nexperia `74LVC1G07GV,125` (Diodes Inc `74LVC1G07` datasheet archived)
- **LCSC / JLCPCB Part Number**: `C7922`
- **Package**: `SOT-23-5` / `SC-74A` (also offered in `SOT-353`)
- **Supply Voltage (`VCC`)**: `1.65 V` to `5.5 V` (data retention down to `1.5 V`)
- **Input / Output Tolerance**: Over-voltage tolerant up to `5.5 V` (`6.5 V` abs max)
- **Output Sink Current**: `24 mA` at `VCC = 3.3 V`, `32 mA` at `VCC = 4.5 V` (`50 mA` continuous abs max)
- **Output Topology**: Open-Drain (`A = H -> Y = Z`, `A = L -> Y = L`)
- **Power-Down Isolation**: `I_OFF` partial-power-down mode prevents current backflow when `VCC = 0 V`
- **ESD Protection**: `2 kV` HBM, `1 kV` CDM

## Pin Configuration (`SOT-23-5`)

| Pin | Name | Description | `zig-probe` Connection (`U7`) |
| :---: | :--- | :--- | :--- |
| **1** | `NC` | No internal connection | Unconnected (`NC`) |
| **2** | `A` | Data input (5.5 V tolerant) | `MCU_NSRST` (`PB0`, `10 kΩ` `R25` pull-up to `3.3V_SYS`) |
| **3** | `GND` | Ground reference | `GND` |
| **4** | `Y` | Open-drain output | `BUF_NSRST` (`22 Ω` `R15` -> `J2` Pin 15 `JTAG_NSRST`) |
| **5** | `VCC` | Positive supply voltage | `3.3V_SYS` (`100 nF` `C17` bypass) |
