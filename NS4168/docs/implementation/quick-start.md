# NS4168 Quick Start Guide

## Hardware Connections

```
ESP32-C6              NS4168
────────              ───────
GPIO4  ────────────── SDATA (pin 4)
GPIO8  ────────────── BCLK (pin 3)
GPIO10 ────────────── LRCLK (pin 2)
GPIO17 ──┬─ 10kΩ ──── CTRL (pin 1)
         └── 4.7kΩ ── GND

VBAT ──── 100µF ─┬── 1µF ─┬── VDD (pin 6)
                 │        │
                 └────────┴── GND (pin 7)

OUTP (pin 8) ───── Speaker (+)
OUTN (pin 5) ───── Speaker (-)

GND ─────────────── GND (pin 7, EP)
```

### CTRL Voltage Divider

The 10kΩ / 4.7kΩ divider from GPIO17 produces ~1.05V at the CTRL pin when the GPIO is high — this selects the **left channel**. When GPIO17 is low, CTRL = 0V → **shutdown** (1 µA).

| GPIO17 | CTRL Voltage | Mode |
|:------:|:------------:|:----:|
| Low (0V) | 0V | Shutdown |
| High (3.3V) | ~1.05V | Left channel playback |

### GPIO Allocation

| GPIO | Old (AW8733A) | New (NS4168) |
|:----:|:-------------:|:------------:|
| GPIO4 | Orange LED | SDATA (I2S data) |
| GPIO8 | AUDIO_SHDN | BCLK (I2S bit clock) |
| GPIO10 | AUDIO_PWM | LRCLK (I2S frame clock) |
| GPIO17 | REPL_RX | CTRL (shutdown/channel) |

### Comparator Pin Protection

The CTRL pin must stay within 0–VDD. The 10kΩ resistor in series protects the pin if VDD (VBAT) dips below the GPIO voltage. At 3.3V GPIO with VDD = 3.0V, current is limited to (3.3-3.0)/(10k+4.7k) = 20 µA — well within safe limits.

## Power Supply

NS4168 runs from VBAT (3.0–4.2V), same as the old AW8733A. Bypass with 100µF + 1µF near the VDD pin.

## I2S Configuration (ESP-IDF)

```c
i2s_chan_handle_t tx_handle;
i2s_std_config_t std_cfg = {
    .clk_cfg = {
        .sample_rate_hz = 48000,
        .clk_src = I2S_CLK_SRC_DEFAULT,
    },
    .slot_cfg = {
        .slot_mode = I2S_SLOT_MODE_STEREO,
        .slot_mask = I2S_STD_SLOT_LEFT,
        .ws_width = 32,
        .data_bit_width = I2S_DATA_BIT_WIDTH_16BIT,
        .bit_shift = true,
    },
    .gpio_cfg = {
        .bclk = GPIO8,
        .ws   = GPIO10,
        .dout = GPIO4,
        .din  = -1,
    },
};
```

For MicroPython / Arduino:

```python
from machine import I2S, Pin, PWM
audio = I2S(0,
    sck=Pin(8),
    ws=Pin(10),
    sd=Pin(4),
    mode=I2S.TX,
    bits=16,
    format=I2S.MONO,
    rate=48000,
    ibuf=2048)

# Shutdown control
shutdown = Pin(17, Pin.OUT)
shutdown.value(1)  # 1 = play, 0 = shutdown
```
