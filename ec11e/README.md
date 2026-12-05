# Alps Alpine EC11E Series (11 mm Metal-Shaft Quadrature Encoder with Push Switch) Documentation

## Overview

The **EC11E** series (`EC11E15244G1`, `15 PPR` / `30 detents`, `20 mm` flat D-shaft with integrated SPST push-on switch) is a vertical through-hole incremental quadrature rotary encoder. Used as `SW_ENC` (`DNP` THT lab hand-solder component) on `bbb_teaching_shield` buffered through `U4` (`SN74LVC245APWR`) into AM335x `eQEP2` / `GPIO1[14:12]` (`P8_12`, `P8_11`, `P8_16`).

- **Converted Datasheet**: [`reference/ec11e_datasheet.md`](reference/ec11e_datasheet.md)

## Device Summary

- **Manufacturer**: Alps Alpine
- **Manufacturer Part Number**: `EC11E15244G1` (`EC11E` series)
- **KiCad Footprint**: `Rotary_Encoder:RotaryEncoder_Alps_EC11E-Switch_Vertical_H20mm`
- **Ratings**: `10 mA @ 5 V DC` resistive, active-low contacts w/ `10 kΩ` pull-ups (`R_ENCA_PU`, `R_ENCB_PU`, `R_ENCS_PU`)

## Pin Configuration & `bbb_teaching_shield` Wiring

| Pad | Function | Net on `bbb_teaching_shield` | Target BBB Pin (via `U4` + `1.0 kΩ`) |
| :---: | :--- | :--- | :--- |
| **A** | Channel A | `ENC_A_RAW` (`10 kΩ` PU) | `P8_12` (`GPIO1_12` / `eQEP2A_in`) |
| **B** | Channel B | `ENC_B_RAW` (`10 kΩ` PU) | `P8_11` (`GPIO1_13` / `eQEP2B_in`) |
| **C** | Encoder Common | `GND` | Ground |
| **S1** | Push Switch N.O. | `ENC_SW_RAW` (`10 kΩ` PU) | `P8_16` (`GPIO1_14` / `eQEP2_index`) |
| **S2** | Push Switch Return | `GND` | Ground |
| **MP** | Mounting Tabs | `GND` | Ground |
