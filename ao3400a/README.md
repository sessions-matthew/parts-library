# Alpha & Omega AO3400A (30 V N-Channel Trench MOSFET) Documentation

## Overview

The **AO3400A** is a 30 V logic-level N-channel trench MOSFET in `SOT-23` featuring low threshold voltage ($V_{GS(th)} = 1.05\text{ V}$ typ, `1.45 V` max) and low on-resistance ($R_{DS(on)} < 48\text{ m}\Omega$ at $V_{GS} = 2.5\text{ V}$, `< 32 mΩ` at `4.5 V`). Selected as a **JLCPCB Basic** part (`C20917`) and used as a cascaded non-inverting open-drain driver (`Q1`, `Q2`) for `J2` Pin 10 (`JTAG_NSRST`) on `zig-probe` Rev 6.1 (`pcb_v2`).

- **Converted Datasheet**: [`reference/ao3400a_datasheet.md`](reference/ao3400a_datasheet.md)

## Device Summary

- **Manufacturer**: Alpha & Omega Semiconductor
- **Manufacturer Part Number**: `AO3400A`
- **LCSC / JLCPCB Part Number**: **`C20917`** (JLCPCB Basic)
- **Package / Footprint**: `SOT-23` (`Package_TO_SOT_SMD:SOT-23`)
- **$V_{DS}$ / $V_{GS}$ Max**: `30 V` / `±12 V`
- **Continuous Drain Current ($I_D$)**: `5.7 A` (@ $T_A = 25\,^\circ\text{C}$)
- **Gate Threshold Voltage ($V_{GS(th)}$)**: `0.65 V` min / `1.05 V` typ / `1.45 V` max
- **$R_{DS(on)}$**: `< 26.5 mΩ` (`10 V`), `< 32 mΩ` (`4.5 V`), `< 48 mΩ` (`2.5 V`)
- **Zero-Gate Drain Leakage ($I_{DSS}$)**: `1 µA` max (`25 °C`)

## Pin Configuration (`SOT-23`) & Probe v2 Open-Drain `nSRST` Topology

| Pin | Symbol | `Q1` (Stage 1) | `Q2` (Stage 2, Output) |
| :---: | :--- | :--- | :--- |
| **1** | Gate (`G`) | `MCU_NSRST` (`PB0`, `R25` `10 kΩ` PU to `3.3V_SYS`) | `NSRST_G` (`Q1` Drain, `R26` `10 kΩ` PU to `3.3V_SYS`) |
| **2** | Source (`S`) | `GND` | `GND` |
| **3** | Drain (`D`) | `NSRST_G` | `BUF_NSRST` (`R15` `22 Ω` -> `J2.10` `JTAG_NSRST`) |
