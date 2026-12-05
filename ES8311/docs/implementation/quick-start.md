# ES8311 Quick Start Guide

## Hardware Connections

### Minimum Connections

```
Host MCU          ES8311
───────          ───────
I2C_SCL  ─────── CCLK (pin 1)
I2C_SDA  ─────── CDATA (pin 19)
GPIO     ─────── CE (pin 20) — address select (0 = GND, 1 = PVDD)

MCLK     ─────── MCLK (pin 2) — master clock from host or oscillator

I2S_BCLK ─────── SCLK (pin 6)
I2S_DO   ─────── DSDIN (pin 9) — DAC data (playback)
I2S_DI   ─────── ASDOUT (pin 7) — ADC data (capture)
I2S_LRCLK─────── LRCK (pin 8)

MIC+     ─────── MIC1P (pin 18)
MIC-     ─────── MIC1N (pin 17)

OUT+     ─────── OUTP (pin 12)
OUT-     ─────── OUTN (pin 13)

3.3V     ─────── AVDD (pin 11), DVDD (pin 4), PVDD (pin 3)
GND      ─────── AGND (pin 10), DGND (pin 5)
```

### Decoupling & Bias

```
AVDD ── 10µF || 100nF ── AGND
DVDD ── 10µF || 100nF ── DGND
PVDD ── 10µF || 100nF ── DGND

VMID ──── 1µF ──── AGND
ADCVREF ── 1µF ──── AGND
DACVREF ── 1µF ──── AGND
```

## Initialization Sequence

1. Apply power to all supply pins (AVDD, DVDD, PVDD)
2. Provide MCLK clock signal
3. Wait for device power-up (~1 ms)
4. Configure via I2C:
   - Set clock mode and sampling rate
   - Configure audio interface format (I2S, LJ, etc.)
   - Set ADC/DAC power-up and gain settings
   - Enable ALC/DRC if needed
5. Start audio data transfer (I2S/PCM)

## I2C Configuration

### Write to a register

```c
// Pseudocode — write 0xXX to register 0xYY
i2c_start();
i2c_write(0x18 << 1 | 0);   // device address + write, CE=0
i2c_write(0xYY);             // register address
i2c_write(0xXX);             // data
i2c_stop();
```

### Read from a register

```c
// Pseudocode — read from register 0xYY
i2c_start();
i2c_write(0x18 << 1 | 0);   // device address + write
i2c_write(0xYY);             // register address
i2c_stop();
i2c_start();
i2c_write(0x18 << 1 | 1);   // device address + read
data = i2c_read(nack);       // read byte with NACK
i2c_stop();
```

## Typical Register Configuration (48 kHz, I2S Slave)

The following register writes configure the ES8311 for basic operation. See the reference manual for register addresses and definitions.

| Step | Register | Value | Description |
|------|----------|-------|-------------|
| 1 | System Clock | 0x00 | Select MCLK, set clock divider for 48 kHz |
| 2 | Audio Interface | 0x40 | I2S format, 24-bit |
| 3 | ADC Power | 0x01 | Power up ADC |
| 4 | DAC Power | 0x01 | Power up DAC |
| 5 | Analog Path | 0x30 | Enable MIC input path |
| 6 | Output Path | 0x20 | Enable DAC output to OUTP/OUTN |

**Note**: Exact register addresses depend on the ES8311 register map. Refer to the latest datasheet from Everest Semiconductor for the complete register map.
