# Murata PKLCS1212E2000-R1 (12×12 mm External-Drive SMD Piezo Sounder) Documentation

## Overview

The **PKLCS1212E2000-R1** is a `12.0 × 12.0 × 3.0 mm` external-drive SMD piezoelectric sounder (`2.0 kHz` resonant frequency, `88 dB` min @ `10 cm`, `3 Vp-p`). Used as passive buzzer `BZ1` on `bbb_teaching_shield`, driven by low-side NMOS `Q_BUZ` (`AO3400A`) from `P8_7` (`TIMER4`) with `1 kΩ` parallel bleed resistor `R_BUZ_BLEED` (discharges piezo capacitance between pulses) and `D_BUZ` (`1N4148WS`) clamp.

- **Converted Datasheet**: [`reference/pklcs1212e_datasheet.md`](reference/pklcs1212e_datasheet.md)

## Device Summary

- **Manufacturer**: Murata Electronics
- **Manufacturer Part Number**: `PKLCS1212E2000-R1`
- **LCSC / JLCPCB Part Number**: **`C184513`**
- **Package / Footprint**: `12×12 mm` (`Buzzer_Beeper:Buzzer_Murata_PKLCS1212E`)
- **Drive Type**: External-drive passive piezo transducer (non-polarized), resonant at `2.0 kHz`

## Pin Configuration & `bbb_teaching_shield` Wiring

| Pin | Terminal | Net on `bbb_teaching_shield` |
| :---: | :--- | :--- |
| **1** | Electrode 1 | `3.3V_SYS` |
| **2** | Electrode 2 | `BUZ_SW` (`Q_BUZ` Drain, `R_BUZ_BLEED` `1 kΩ` to `3.3V_SYS`, `D_BUZ` Anode) |
