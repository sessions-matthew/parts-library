# Texas Instruments SN74LVC245APWR (Octal Bus Transceiver With 3-State Outputs) Documentation

## Overview

The **SN74LVC245APWR** is an octal non-inverting bidirectional bus transceiver operating from `1.65 V` to `3.6 V` with `5.5 V`-tolerant inputs and 3-state high-impedance outputs (`~OE` active-low, `DIR` direction control) in a `TSSOP-20` (`PW`) package. Selected for both `U1` (8-bit LED bar-graph output buffer) and `U4` (5-bit pushbutton/rotary-encoder input buffer) on `bbb_teaching_shield` so `~OE` held HIGH by `U3` during `SYS_RESETN` keeps `SYSBOOT[7:0]` completely undisturbed at boot.

- **Converted Datasheet**: [`reference/sn74lvc245a_datasheet.md`](reference/sn74lvc245a_datasheet.md)

## Device Summary

- **Manufacturer**: Texas Instruments
- **Manufacturer Part Number**: `SN74LVC245APWR`
- **LCSC / JLCPCB Part Number**: **`C7848`**
- **Package / Footprint**: `TSSOP-20` (`Package_SO:TSSOP-20_4.4x6.5mm_P0.65mm`)
- **Supply Voltage ($V_{CC}$)**: `1.65 V – 3.6 V` (operated at `3.3 V`)
- **Input Tolerance ($V_I$)**: Up to `5.5 V` | $V_{IH(\min)} = 2.0\text{ V}$, $V_{IL(\max)} = 0.8\text{ V}$ (@ `3.3 V`)
- **Continuous Output Current ($I_O$)**: `±50 mA` max (`±24 mA` rated at `3.0 V`); continuous $V_{CC}$/GND current `±100 mA` max
- **Propagation Delay ($t_{pd}$)**: `6.3 ns` max (@ `3.3 V`)

## Pin Configuration (`TSSOP-20`) & `bbb_teaching_shield` Wiring

Both `U1` and `U4` tie `DIR` (`Pin 1`) to `3.3V_SYS` (`A → B` unidirectional flow) and `~OE` (`Pin 19`) to `/BUF_OE_N` (inverted `SYS_RESETN` from `U3`).

| Pin | Name | `U1` (LED Bar Graph `GPIO2[13:6]`) | `U4` (Encoder & Pushbuttons `GPIO1[16:12]`) |
| :---: | :--- | :--- | :--- |
| **1** | `DIR` | `3.3V_SYS` (`A → B`) | `3.3V_SYS` (`A → B`) |
| **2..6** | `A1..A5` | `BAR_IN0..BAR_IN4` (`P8_45..41` via `330 Ω`) | `ENC_A_RAW`, `ENC_B_RAW`, `ENC_SW_RAW`, `BTN0_RAW`, `BTN1_RAW` |
| **7..9** | `A6..A8` | `BAR_IN5..BAR_IN7` (`P8_42,39,40` via `330 Ω`) | `GND` (unused inputs tied cleanly) |
| **10** | `GND` | `GND` | `GND` |
| **11..13** | `B8..B6` | `BAR_BUF7..BAR_BUF5` (`→ 330 Ω → D_BAR7..5`) | `NC` (unused outputs open) |
| **14..18** | `B5..B1` | `BAR_BUF4..BAR_BUF0` (`→ 330 Ω → D_BAR4..0`) | `BTN1_BUF..ENC_A_BUF` (`→ 1.0 kΩ → P9_15/P8_15..12`) |
| **19** | `~OE` | `BUF_OE_N` (High-Z while `SYS_RESETN` low) | `BUF_OE_N` (High-Z while `SYS_RESETN` low) |
| **20** | `VCC` | `3.3V_SYS` (+ `0.1 µF` `C_U1`) | `3.3V_SYS` (+ `0.1 µF` `C_U4`) |
