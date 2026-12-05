# ES8311 Typical Application Circuit

## Basic Audio Capture and Playback

### Circuit Schematic

```
                   ES8311
               ┌─────────────┐
    CCLK ─────┤1             │
    MCLK ─────┤2             │
    3.3V ─────┤3  PVDD       │
    1.8V ─────┤4  DVDD       │
    GND  ─────┤5  DGND       │
SCLK ────────┤6  SCLK       │
ASDOUT ──────┤7  ASDOUT     │
LRCK ────────┤8  LRCK       │
DSDIN ───────┤9  DSDIN      │
    GND  ─────┤10 AGND       │
              │              │
    3.3V ─────┤11 AVDD  OUTP─┤──► Line Out +
MIC1P───┬──┤18 MIC1P  OUTN─┤──► Line Out -
        │   │              │
MIC1N───┴──┤17 MIC1N  DACVREF─┤── 1µF ── GND
        │   │              │
        │   │16 VMID   ADCVREF─┤── 1µF ── GND
        │   │              │
        │   │15 ADCVREF CE─┤20 ── GND (addr 0x18)
        │   │              │
        └───┤14 DACVREF    │
            │13 OUTN   CDATA─┤19 ── I2C SDA
            │12 OUTP   CCLK─┤1  ── I2C SCL
            └─────────────┘

Decoupling:
AVDD ── 10µF ──┬── 100nF ── AGND
DVDD ── 10µF ──┬── 100nF ── AGND
PVDD ── 10µF ──┬── 100nF ── AGND
               │
               └── Device pin
```

### Analog Microphone Input

- MIC1P/MIC1N accept differential or single-ended microphone signals
- AC-couple the microphone to the input pins
- Bias voltage for electret mics can be generated externally through a resistor to AVDD

### Line Output

- OUTP/OUTN provide a differential line-level output
- Can drive headphones directly (check drive capability against load)
- AC-couple to the output connector

## Power Supply Architecture

| Supply | Recommended | Notes |
|--------|------------|-------|
| AVDD | 3.3V | Analog supply, powers ADC/DAC core |
| DVDD | 1.8V or 3.3V | Digital core supply |
| PVDD | 1.8V or 3.3V | I/O supply, sets digital logic levels |

The device can operate with mixed supply voltages (e.g., DVDD=1.8V for low-power digital, AVDD=3.3V for analog performance).

## Host Processor Connections

```
Host MCU                ES8311
────────────────        ─────────
I2C Master  ── SCL ───► CCLK
            ── SDA ───► CDATA
            ── GPIO ──► CE

I2S Master  ── BCLK ──► SCLK
(or Slave)  ── LRCLK ─► LRCK
            ── TX ────► DSDIN (DAC data)
            ◄── RX ──── ASDOUT (ADC data)

Clock Source ────────► MCLK (12/24/26 MHz or 256/384×Fs)
```

## Applications

- **IP Cameras**: Audio capture and playback for surveillance
- **2-Way Radio**: Voice encode/decode with ALC for consistent levels
- **Dash Cam**: Audio recording with noise gate to suppress wind noise
- **Smart Home**: Voice control and audio feedback
- **Portable Audio**: Low-power playback and recording
