# MAX98357A Documentation

## Overview

The **MAX98357A** is an easy-to-use, low-cost, digital PCM input Class D amplifier that provides Class AB audio performance with Class D efficiency. No I2C programming or external MCLK required — just supply power, LRCLK, BCLK, and DIN to generate audio.

## Device Summary

- **Part Number**: MAX98357A (I2S data format)
- **Alternate**: MAX98357B (left-justified data format)
- **Type**: Digital PCM input Class D speaker amplifier
- **Output Power**: 3.2W into 4Ω at 5V
- **Efficiency**: 92% (8Ω, 1W)
- **Supply Voltage**: 2.5V to 5.5V
- **Quiescent Current**: 2.4 mA typical
- **Shutdown Current**: 0.6 µA typical
- **THD+N**: 0.015% at 1kHz
- **SNR**: 103.5 dB (A-weighted)
- **Sample Rates**: 8–96 kHz
- **Audio Interface**: I2S, 16/24/32-bit, auto-detects format
- **Packages**: 9-WLP (1.345mm × 1.435mm) or 16-TQFN (3mm × 3mm)
- **Temperature Range**: -40°C to +85°C

## Key Features

- **No MCLK Required** — reduces EMI and pin count
- **No I2C Programming** — just apply power and I2S signals
- **Filterless Class D Output** — no output LC filter needed
- **Gain Selection** — 3/6/9/12/15 dB via GAIN_SLOT pin
- **Channel Selection** — Left, Right, or (Left/2 + Right/2) via SD_MODE pin
- **Click-and-Pop Suppression** — comprehensive built-in suppression
- **Spread-Spectrum Modulation** — low EMI emissions
- **Short-Circuit and Thermal Protection**

## Documentation Structure

```
docs/
├── overview/           # Device overview and functional description
├── specifications/     # Electrical and timing characteristics
├── interface/          # Digital audio interface (I2S/TDM)
├── features/           # Class D amplifier, gain, EMI features
├── implementation/     # Quick start guide and configuration
├── application/        # Typical application circuit and layout
└── README.md          # This file
```

## Quick Navigation

### Getting Started
- [Device Overview](docs/overview/device-overview.md)
- [Pin Configuration](docs/overview/pin-configuration.md)
- [Quick Start Guide](docs/implementation/quick-start.md)

### Hardware Design
- [Electrical Specifications](docs/specifications/electrical-specifications.md)
- [Application Circuit](docs/application/typical-application.md)
