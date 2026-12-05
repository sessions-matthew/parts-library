# NS4168 Device Overview

## Introduction

The NS4168 is a mono I2S digital-input Class D audio amplifier in an ESOP-8 package. It integrates a DAC and multilevel Class D modulator, accepting I2S serial audio data and driving a speaker directly — no external CODEC, MCLK, or output filter required.

## Comparison: NS4168 vs MAX98357A vs AW8733A

| Feature | AW8733A (old) | MAX98357A | NS4168 ✅ |
|---------|---------------|-----------|----------|
| Pins needed | 2 (PWM + SHDN) | 3 (BCLK, LRCLK, DIN) | **3** (BCLK, LRCLK, SDATA) |
| Shutdown GPIO | Yes | Yes (or tied high) | **Yes — CTRL pin** |
| Package | TQFN-21 | TQFN-16 / WLP-9 | **ESOP-8** |
| I2C needed | No | No | **No** |
| MCLK needed | No | No | **No** |
| Output filter | No (filterless) | No (filterless) | **No (filterless)** |
| Speaker drive | 2W | 3.2W | **2.5W** |
| LCSC stock | C139593 | C2934921 | **C2257798** |

The NS4168 wins on package (ESOP-8 is trivially hand-solderable and has great LCSC availability) with minimal tradeoffs in power.

## Key Specifications

| Parameter | Value |
|-----------|-------|
| Supply Voltage | 3.0V–5.5V |
| Output Power (4Ω, 5V, 10% THD+N) | 2.5W |
| Output Power (4Ω, 3.6V, 10% THD+N) | 1.2W |
| Efficiency (4Ω, 2.5W) | 80% |
| Quiescent Current | 13 mA |
| Shutdown Current | 1 µA |
| THD+N (1kHz, 1W, 4Ω) | 0.2% |
| SNR | 85 dB |
| PSRR (217Hz) | -80 dB |
| Switching Frequency | 430 kHz |
| Operating Temperature | -40°C to +85°C |

## Block Diagram

```
BCLK ────┐
LRCLK ───┤
SDATA ───┤
          │
CTRL ─────┤
          │
VDD ──────┤
          ▼
┌──────────────────┐
│  I2S Interface   │
│  8–96 kHz        │
└──────┬───────────┘
       │
┌──────▼───────────┐
│  Digital DAC     │
│  + Modulator     │
└──────┬───────────┘
       │
┌──────▼───────────┐
│  Class D Output  │
│  (filterless)    │
│  + NCN + Protect │
└──────┬───────────┘
       │
   ┌───┴───┐
  VoP     VoN
   │       │
 ┌─┴───────┴─┐
 │  Speaker  │
 └───────────┘
```
