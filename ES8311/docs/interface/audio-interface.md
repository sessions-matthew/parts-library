# ES8311 Digital Audio Interface

## Overview

The ES8311 provides a serial audio data interface for DAC input (DSDIN) and ADC output (ASDOUT) using LRCK and SCLK. The interface supports four standard formats: I2S, left justified, right justified, and DSP/PCM mode.

## Interface Pins

| Pin | Name | Direction | Function |
|-----|------|-----------|----------|
| 6 | SCLK/DMIC_SCL | I/O | Serial bit clock (master or slave) |
| 7 | ASDOUT | O | ADC serial data output |
| 8 | LRCK | I/O | Left/right frame clock (master or slave) |
| 9 | DSDIN | I | DAC serial data input |

## Supported Audio Formats

### I2S Format

In I2S mode:
- LRCK low = left channel, LRCK high = right channel
- Data is MSB-first, 1 SCLK period delay from LRCK edge
- DAC data (DSDIN) sampled on SCLK rising edge
- ADC data (ASDOUT) valid on SCLK falling edge

```
LRCK      ┌───────┐           ┌───────┐
     ────┘       └───────────┘       └──
          Left Channel      Right Channel

SCLK   ───┐  ┌──┐  ┌──┐  ┌──┐  ┌──┐  ┌
          └──┘  └──┘  └──┘  └──┘  └──┘

SDATA      MSB ─── ... ─── LSB
             (1 SCLK delay from LRCK)
```

### Left Justified Format

- Data starts immediately on LRCK edge (no delay)
- Otherwise similar to I2S

### DSP/PCM Mode A

- LRCK indicates start of frame (pulse)
- Data is continuous on SCLK
- Left channel followed by right channel

### DSP/PCM Mode B

- Similar to mode A with different LRCK timing
- Right channel MSB follows left channel LSB delayed by 1 SCLK

## Clock Modes

### Master Mode

LRCK and SCLK are derived internally from MCLK:

```
MCLK ──► Internal Divider ──► SCLK
                         └──► LRCK
```

### Slave Mode

LRCK and SCLK must be supplied externally and synchronously derived from the system clock:

```
External Source ──► SCLK ──► ES8311
                ──► LRCK ──► ES8311
```

## Supported Sampling Rates

| Speed Mode | Fs Range | Typical MCLK Rates |
|------------|----------|-------------------|
| Single Speed | 8–48 kHz | 256Fs, 384Fs |
| Double Speed | 64–96 kHz | 256Fs, 384Fs |

Also supports USB 12/24 MHz clocks and non-standard audio clocks (16 MHz, 25 MHz, 26 MHz, etc.).
