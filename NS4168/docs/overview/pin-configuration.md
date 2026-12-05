# NS4168 Pin Configuration

## Package: ESOP-8

### Pinout (Top View)

```
             NS4168
           ESOP-8 Top

    CTRL ──┤1      8├── VoP
   LRCLK ──┤2      7├── GND
    BCLK ──┤3      6├── VDD
   SDATA ──┤4      5├── VoN
           └────────┘

    Exposed Pad = GND
```

### Pin Descriptions

| Pin | Name | Type | Description |
|:---:|------|:----:|-------------|
| 1 | CTRL | I | Channel select and shutdown — voltage comparator input |
| 2 | LRCLK | I | I2S left/right frame clock |
| 3 | BCLK | I | I2S bit clock |
| 4 | SDATA | I | I2S serial data input |
| 5 | VoN | O | Negative speaker output |
| 6 | VDD | P | Power supply (3.0V–5.5V) |
| 7 | GND | G | Ground |
| 8 | VoP | O | Positive speaker output |
| EP | EP | G | Exposed pad (thermal, connect to GND) |

### CTRL Pin Operation

The CTRL pin uses an internal voltage comparator to select channel and shutdown mode:

| CTRL Voltage | Mode |
|:------------:|------|
| 0–0.4V | Shutdown (1 µA) |
| 0.9V–1.15V | Left channel |
| 1.5V–VDD | Right channel |

**Recommended configuration**: Use a voltage divider from a GPIO to set the CTRL voltage for left channel (~1V), and drive the GPIO low for shutdown.

| Mode | GPIO | Divider | CTRL Voltage |
|------|:----:|---------|:------------:|
| Shutdown | Low (0V) | — | 0V |
| Playback | High (3.3V) | 10kΩ / 4.7kΩ | ~1.05V |

For right channel: CTRL → VDD directly (no GPIO shutdown).
