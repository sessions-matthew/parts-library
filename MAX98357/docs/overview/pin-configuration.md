# MAX98357A Pin Configuration and Functions

## Package Options

The MAX98357A is available in two packages:
- **9-WLP** (1.345mm × 1.435mm, 0.4mm pitch)
- **16-TQFN** (3mm × 3mm, 0.5mm pitch)

## Pin Descriptions

### 9-WLP Pinout

```
        A1      A2      A3
        SD_MODE VDD     OUTP

        B1      B2      B3
        DIN     GAIN_SLOT OUTN

        C1      C2      C3
        BCLK    GND     LRCLK
```

### 16-TQFN Pinout

| Pin | Name | Type | Description |
|-----|------|------|-------------|
| 1 | DIN | I | Digital audio data input (I2S) |
| 2 | GAIN_SLOT | I | Gain selection |
| 3 | GND | — | Ground |
| 4 | SD_MODE | I | Shutdown and channel select |
| 5 | NC | — | No connection |
| 6 | NC | — | No connection |
| 7 | VDD | — | Power supply (2.5V–5.5V) |
| 8 | VDD | — | Power supply |
| 9 | OUTP | O | Positive speaker output |
| 10 | OUTN | O | Negative speaker output |
| 11 | GND | — | Ground |
| 12 | NC | — | No connection |
| 13 | NC | — | No connection |
| 14 | LRCLK | I | Left/right frame clock |
| 15 | GND | — | Ground |
| 16 | BCLK | I | Bit clock input |
| EP | EP | — | Exposed pad (thermal, connect to GND) |

## Pin Functions

### Audio Interface Pins

| Pin | Name | Description |
|-----|------|-------------|
| B1 / 1 | DIN | I2S serial data input |
| C1 / 16 | BCLK | Bit clock input. Data clocked in on rising edge (I2S mode). Supports 32/48/64× LRCLK. |
| C3 / 14 | LRCLK | Left/right frame clock. 50% duty = I2S mode, pulse = TDM mode. |

### Control Pins

#### SD_MODE (A1 / 4)

Shutdown and channel selection. Comparator-based tri-level input.

| SD_MODE Connection | Function |
|--------------------|----------|
| GND | Shutdown (<0.6 µA) |
| VDD through R_LARGE (634 kΩ at 3.3V) | (Left/2 + Right/2) summed mono |
| VDD through R_SMALL (210 kΩ at 3.3V) | Right channel |
| VDD (direct) | Left channel |

#### GAIN_SLOT (B2 / 2)

Gain selection (I2S mode).

| GAIN_SLOT Connection | Gain |
|----------------------|------|
| GND through 100 kΩ | 15 dB |
| GND (direct) | 12 dB |
| Unconnected (float) | 9 dB |
| VDD (direct) | 6 dB |
| VDD through 100 kΩ | 3 dB |

### Power Pins

| Pin | Description |
|-----|-------------|
| A2 / 7, 8 | VDD — 2.5V–5.5V supply. Bypass with 0.1µF + 10µF. |
| C2 / 3, 11, 15 | GND — Ground reference |

### Output Pins

| Pin | Description |
|-----|-------------|
| A3 / 9 | OUTP — Positive speaker output |
| B3 / 10 | OUTN — Negative speaker output |

Filterless Class D outputs. Connect directly to speaker (no LC filter needed).
