# MAX98357A Typical Application Circuit

## Reference Design

```
                    MAX98357A (TQFN-16)
                  ┌─────────────────────┐
VBAT ──┬── 10µF ──┤7,8 VDD             │
       │          │                     │
       └── 0.1µF ─┤                     │
                  │                     │
ESP32 GPIO4 ──────┤1 DIN           OUTP─┤9 ──┬── Speaker (+)
ESP32 GPIO8 ──────┤16 BCLK         OUTN─┤10 ─┤
ESP32 GPIO10 ────┤14 LRCLK             │    │
                  │                     │    │
ESP32 GPIO17 ─2kΩ─┤4 SD_MODE           │    │
                  │                     │    │
GND ────────────┤2 GAIN_SLOT           │    │
                  │                     │    │
GND ────────────┤3,11,15 GND      EP───┤    │
                  │                  (GND)  │
                  └─────────────────────┘    │
                                            └── Speaker (-)
```

## Power Supply

The MAX98357A runs directly from the battery (VBAT, 3.0–4.2V), identical to the AW8733A it replaces.

| Pin | Connection | Notes |
|-----|-----------|-------|
| VDD | VBAT | 10µF + 0.1µF bypass to GND |
| GND | GND | Star ground at IC |

At 3.7V and 8Ω speaker: ~0.93W typical.
At full 5V (USB VBUS if available): 3.2W into 4Ω.

## BOM Changes from AW8733A Replacement

| Component | Old (AW8733A) | New (MAX98357A) | Change |
|-----------|---------------|-----------------|--------|
| U14 | AW8733ATQR | MAX98357AETE+T | Replace part |
| R_IN (×2) | 10kΩ (input series) | **Remove** | No input coupling needed (digital I2S) |
| C_IN | 470nF (input coupling) | **Remove** | No input coupling needed |
| C_CP | 4.7µF (charge pump flying) | **Remove** | No charge pump |
| C_PVDD | 4.7µF (charge pump output) | **Remove** | No charge pump |
| R_SHDN | 10kΩ (AUDIO_SHDN pull-down) | **Remove** | SD_MODE tied to VDD directly |
| C_VDD | 10µF on VDD | **Keep** | VBAT bypass |
| C_VDD2 | — | **Add** 0.1µF | Additional HF bypass |
| R_GAIN | — | **0Ω (GND)** or leave N.F. | GAIN_SLOT tie to GND for 12dB |
| R_SHDN | — | **Add** 2kΩ | SD_MODE series resistor (protects pin when VBAT < 3.0V) |
| J_SPK | SPK_P/SPK_N | SPK_P/SPK_N | **Unchanged** |
| GPIO4 | Orange LED cathode | **Reassigned** to MAX98357A DIN |
| GPIO8 | AUDIO_SHDN | **Reassigned** to MAX98357A BCLK |
| GPIO10 | AUDIO_PWM | **Reassigned** to MAX98357A LRCLK |

## Saved Components vs AW8733A

- 2 × 10kΩ resistors removed
- 1 × 470nF capacitor removed  
- 2 × 4.7µF capacitors removed
- 1 × 10kΩ pull-down removed
- 1 × 2kΩ resistor added (SD_MODE series)

## Orange LED Relocation

D1 (orange) cathode moves to GPIO18 (STM32_PA13_LINK):
- Anode → 3V3_SYS via 470Ω (unchanged)
- Cathode → GPIO18 (was GPIO4)

GPIO18 carries both the STM32 SWDIO signal and drives the LED — acceptable since SWD debugging and normal operation are mutually exclusive.
