# NS4168 Typical Application Circuit

## Reference Design

```
                        NS4168
                     ┌──────────┐
ESP32 GPIO4 ─────────┤4 SDATA   │
ESP32 GPIO8 ─────────┤3 BCLK    │
ESP32 GPIO10 ────────┤2 LRCLK   │
                     │          │
ESP32 GPIO17 ─10kΩ───┤1 CTRL    │
               4.7kΩ │          │
GND ────────────────┤7 GND     │
                     │          │
VBAT ──100µF ──1µF ──┤6 VDD    │
                     │          │
EP ────────────────┤EP         │
                     │          │
Speaker (+) ─────────┤8 VoP    │
Speaker (-) ─────────┤5 VoN    │
                     └──────────┘
```

## BOM Changes from AW8733A Replacement

| Component | Old (AW8733A) | New (NS4168) | Change |
|-----------|---------------|--------------|--------|
| U14 | AW8733ATQR | NS4168 | Replace part |
| R_IN (×2) | 10kΩ | **Remove** | No input coupling needed |
| C_IN | 470nF | **Remove** | No input coupling needed |
| C_CP | 4.7µF | **Remove** | No charge pump |
| C_PVDD | 4.7µF | **Remove** | No charge pump |
| R_SHDN | 10kΩ pull-down | **Remove** | Replaced by CTRL divider |
| R_CTRL_H | — | **Add** 10kΩ | Top of CTRL voltage divider |
| R_CTRL_L | — | **Add** 4.7kΩ | Bottom of CTRL voltage divider |
| C_VDD | 10µF | **Replace** with 100µF + 1µF | Larger bypass recommended |
| J_SPK | SPK_P/SPK_N | SPK_P/SPK_N | Unchanged |

## Saved Components vs AW8733A

- 2 × 10kΩ resistors removed
- 1 × 470nF capacitor removed
- 2 × 4.7µF capacitors removed
- 1 × 10kΩ pull-down removed
- 2 × resistors added (CTRL divider)

## Layout Recommendations

- Place bypass caps (100µF + 1µF) as close as possible to VDD pin
- Speaker output traces: short, wide, kept away from sensitive signals
- Exposed pad: solder to GND plane with multiple vias for heat dissipation
- For noisy environments: add ferrite bead + 100pF cap on each output to GND
