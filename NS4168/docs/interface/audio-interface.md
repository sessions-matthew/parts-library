# NS4168 Digital Audio Interface

## I2S Format

The NS4168 accepts standard I2S digital audio with three signals:

| Signal | Pin | Description |
|--------|:---:|-------------|
| BCLK | 3 | Bit clock (serial clock for each data bit) |
| LRCLK | 2 | Frame clock (left/right channel indicator) |
| SDATA | 4 | Serial data input |

The NS4168 always operates as an **I2S slave** — BCLK and LRCLK must be supplied externally.

### I2S Protocol

- LRCLK low = left channel, LRCLK high = right channel
- Data is MSB-first, 1 BCLK cycle delay from LRCLK edge (standard I2S)
- SDATA sampled on BCLK rising edge
- Channel selected via CTRL pin determines which channel is amplified

### Timing Diagram

```
LRCLK  ──┐       ┌──┐       ┌──
         └───────┘  └───────┘
       Left Channel  Right Channel

BCLK   ─┐  ┌┐  ┌┐  ┌┐  ┌┐  ┌┐  ┌
        └──┘└──┘└──┘└──┘└──┘└──┘└

SDATA    MSB ─ ... ─ LSB
```

## Supported BCLK Rates

The NS4168 supports BCLK rates of 16×, 24×, 32×, 48×, or 64× the sample rate:

| Fs | 16Fs | 24Fs | 32Fs | 48Fs | 64Fs |
|:--:|:----:|:----:|:----:|:----:|:----:|
| 8 kHz | 128k | 192k | 256k | 384k | 512k |
| 16 kHz | 256k | 384k | 512k | 768k | 1.024M |
| 32 kHz | 512k | 768k | 1.024M | 1.536M | 2.048M |
| 44.1 kHz | 705.6k | 1.058M | 1.422M | 2.117M | 2.822M |
| 48 kHz | 768k | 1.152M | 1.536M | 2.304M | 3.072M |
| 96 kHz | 1.536M | 2.304M | 3.072M | 4.608M | 6.144M |

The internal MCLK range is 2.048–24.576 MHz (derived from BCLK).

## Channel Selection

The CTRL pin selects which I2S channel is amplified (see [Pin Configuration](../overview/pin-configuration.md)). Left channel uses ~1.05V on CTRL via voltage divider. Right channel uses 1.5V–VDD.
