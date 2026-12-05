# MAX98357A Device Overview

## Introduction

The MAX98357A is a digital PCM input Class D speaker amplifier from Maxim Integrated (now Analog Devices). It receives digital audio directly via I2S (no CODEC needed) and drives a speaker with up to 3.2W. No external MCLK, no I2C register programming, and no output filter are required — making it an exceptionally simple audio solution.

## Key Specifications

| Parameter | Value |
|-----------|-------|
| Supply Voltage | 2.5V–5.5V |
| Output Power (4Ω, 5V, 10% THD+N) | 3.2W |
| Output Power (8Ω, 5V, 10% THD+N) | 1.8W |
| Efficiency (8Ω, 1W) | 92% |
| Quiescent Current (5V) | 2.75 mA |
| Shutdown Current | 0.6 µA |
| THD+N (1kHz, 1W, 4Ω) | 0.02% |
| Dynamic Range | 103.5 dB |
| Output Noise | 22.8 µV RMS |
| PSRR (217Hz) | 77 dB |
| Switching Frequency | 300 kHz |
| Operating Temperature | -40°C to +85°C |

## Architecture

The MAX98357A integrates:

1. **Digital Audio Interface** — auto-detects I2S format, supports 8–96 kHz sample rates, 16/24/32-bit data
2. **DAC with Digital Filters** — IIR lowpass for voice (<30 kHz), FIR lowpass for music (>30 kHz)
3. **Gain Stage** — 3/6/9/12/15 dB programmable via GAIN_SLOT pin
4. **Class D Output Stage** — filterless, spread-spectrum modulation, 300 kHz switching
5. **Protection** — short-circuit current limit (2.8A), thermal overload protection
6. **Click-and-Pop Suppression** — startup/shutdown transient elimination

## Key Advantages over a CODEC + Amplifier

| Aspect | CODEC + Amplifier | MAX98357A |
|--------|-------------------|-----------|
| GPIOs required | 4+ (BCLK, LRCLK, DIN, MCLK, I2C) | **3** (BCLK, LRCLK, DIN) |
| Programming | I2C register writes | **None** — hardware pins only |
| MCLK | Required | **Not needed** |
| Output filter | Often required | **Not needed** (filterless Class D) |
| Speaker drive | Line-level, needs amp stage | **Direct** — up to 3.2W |

## Block Diagram

```
BCLK ────┐
LRCLK ───┤
DIN ─────┤
         │
SD_MODE ─┤
GAIN_SLOT┤
         │
VDD ─────┤
         │
         ▼
┌─────────────────────────────┐
│  Digital Audio Interface    │
│  (I2S / TDM, auto-detect)  │
│  8–96 kHz, 16/24/32-bit    │
└────────────┬────────────────┘
             │
┌────────────▼────────────────┐
│  DAC + Digital Filters      │
│  (IIR voice / FIR music)    │
└────────────┬────────────────┘
             │
┌────────────▼────────────────┐
│  Gain Stage                 │
│  3/6/9/12/15 dB             │
└────────────┬────────────────┘
             │
┌────────────▼────────────────┐
│  Class D Output Stage       │
│  Filterless, Spread-Spectrum│
│  300 kHz, 3.2W max          │
└────────────┬────────────────┘
             │
        ┌────┴────┐
      OUTP      OUTN
        │        │
      ┌──┴────────┴──┐
      │   Speaker     │
      └───────────────┘
```
