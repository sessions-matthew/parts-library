# MAX98357A Quick Start Guide

## Hardware Connections

### Minimum Connections

```
ESP32-C6              MAX98357A
────────              ─────────
GPIO4  ────────────── DIN (B1/1)
GPIO8  ────────────── BCLK (C1/16)
GPIO10 ────────────── LRCLK (C3/14)
GPIO17 ─── 2kΩ ────── SD_MODE (A1/4)   [high=play, low=shutdown]

VBAT   ─── 10µF ─╮
                 ├──── VDD (A2/7,8)
                 │
0.1µF ─ GND ─────┘

GND    ────────────── GAIN_SLOT (B2/2) [12dB gain]

OUTP (A3/9)  ──────── Speaker (+)
OUTN (B3/10) ──────── Speaker (-)

GND    ────────────── GND (C2/3)
```

### Simplified Hookup

Unlike the AW8733A being replaced, the MAX98357A:
- **Needs no input coupling caps** — digital I2S direct
- **Needs no I2C** — gain set by resistor, channel set by pin
- **Needs no MCLK** — runs from BCLK alone
- **Shutdown control via GPIO17** — drive high for playback, low for 0.6µA shutdown

### GPIO Allocation

| GPIO | Old (AW8733A) | New (MAX98357A) |
|------|---------------|-----------------|
| GPIO4 | Orange LED | DIN (I2S data) |
| GPIO8 | AUDIO_SHDN | BCLK (I2S bit clock) |
| GPIO10 | AUDIO_PWM | LRCLK (I2S frame clock) |
| GPIO17 | REPL_RX | SD_MODE (shutdown, active-low) |

### Orange LED Relocation

The orange LED (D1) moves from GPIO4 to GPIO18 (STM32_PA13_LINK):

- Anode → 3V3_SYS via 470Ω (unchanged)
- Cathode → GPIO18 (was GPIO4)

GPIO18 also carries SWDIO during debugging — the LED adds minimal capacitive load (<5pF), acceptable at SWD speeds below ~10 MHz.

## Power

The MAX98357A runs directly from VBAT (3.0–4.2V), same as the AW8733A. Bypass: 10µF + 0.1µF to GND near the VDD pin.

## Gain

GAIN_SLOT = GND → **12 dB gain**. For a 0dBFS digital input, output = 2.1dBV + 12dB = 14.1dBV (~5Vpp into the speaker). This is appropriate for typical smartphone/tablet speakers (4–8Ω).

To change gain later:
- 15 dB: GAIN_SLOT → GND via 100kΩ
- 9 dB: leave GAIN_SLOT unconnected (float)
- 6 dB: GAIN_SLOT → VDD
- 3 dB: GAIN_SLOT → VDD via 100kΩ

## Channel Mode

SD_MODE is driven by GPIO17: high = left channel, low = shutdown (0.6µA).

If mono sum (left/2+right/2) is needed later, drive SD_MODE through voltage divider resistors instead of direct GPIO.

## I2S Configuration (ESP-IDF)

```c
i2s_chan_handle_t tx_handle;
i2s_std_config_t std_cfg = {
    .clk_cfg = {
        .sample_rate_hz = 48000,
        .clk_src = I2S_CLK_SRC_DEFAULT,
        .mclk_multiple = I2S_MCLK_MULTIPLE_256, // MCLK output not needed by MAX98357
    },
    .slot_cfg = {
        .slot_mode = I2S_SLOT_MODE_STEREO,
        .slot_mask = I2S_STD_SLOT_LEFT,       // Only left channel
        .ws_width = 32,
        .data_bit_width = I2S_DATA_BIT_WIDTH_16BIT,
        .bit_shift = true,
    },
    .gpio_cfg = {
        .bclk = GPIO8,
        .ws   = GPIO10,
        .dout = GPIO4,
        .din  = -1,                           // No capture
    },
};
```

For MicroPython / Arduino:

```python
# MicroPython I2S example for ESP32-C6
from machine import I2S, Pin
audio = I2S(0,
    sck=Pin(8),     # BCLK
    ws=Pin(10),     # LRCLK
    sd=Pin(4),      # DIN
    mode=I2S.TX,
    bits=16,
    format=I2S.MONO,
    rate=48000,
    ibuf=2048)
```
