# UNI-ROYAL 0603WAF Series (0603 1% Thick-Film Chip Resistors) Documentation

## Overview

The **UNI-ROYAL 0603WAF** family provides `±1%`, `0.1 W` (`1/10 W`), `100 ppm/°C` thick-film SMD resistors in `0603` (`1608 Metric`). All 75 resistors on `bbb_teaching_shield` use JLCPCB Basic parts from this series (`330 Ω`, `1.0 kΩ`, `4.7 kΩ`, `10 kΩ`).

- **Converted Datasheet**: [`reference/uniroyal-0603waf_datasheet.md`](reference/uniroyal-0603waf_datasheet.md)

## Parts Used on `bbb_teaching_shield`

| Value | MPN | LCSC (JLCPCB Basic) | Qty | Role on Shield |
| --- | --- | --- | :---: | :--- |
| **330 Ω** | `0603WAF3300T5E` | `C23138` | `49` | Output/LED/7-seg current limit, `SYS_RESETN`, `I2C2` guard, `J_LA` probes |
| **1.0 kΩ** | `0603WAF1001T5E` | `C21190` | `10` | Driven input guards (`U4`, `TMP102.ALERT`), `AIN0/1` RC, `D_PWR`, `R_BUZ_BLEED` |
| **4.7 kΩ** | `0603WAF4701T5E` | `C23162` | `2` | `I2C2_SCL` / `I2C2_SDA` pull-ups (`R_I2C_SCL`, `R_I2C_SDA`) |
| **10 kΩ** | `0603WAF1002T5E` | `C25804` | `14` | Switch/encoder pull-up/downs, FET gate pull-downs, `TMP102.ALERT`, `Q_LDR` load |
