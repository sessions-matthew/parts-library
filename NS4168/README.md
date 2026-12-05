# NS4168 Documentation

## Overview

The **NS4168** is a 2.5W I2S digital input mono Class D audio amplifier from Nsiway (Shenzhen Nsiway Technology) in an easy-to-use ESOP-8 package. It takes I2S audio directly and drives a speaker — no MCLK, no I2C, no output filter needed.

## Device Summary

- **Part Number**: NS4168
- **Type**: I2S digital input mono Class D amplifier
- **Output Power**: 2.5W into 4Ω at 5V
- **Efficiency**: 80% (4Ω, 2.5W)
- **Supply Voltage**: 3.0V–5.5V
- **Quiescent Current**: 13 mA
- **Shutdown Current**: 1 µA
- **THD+N**: 0.2% at 1W
- **SNR**: 85 dB
- **Sample Rates**: 8–96 kHz
- **Audio Interface**: I2S standard
- **Package**: ESOP-8 (4.9mm × 3.9mm, 1.27mm pitch)
- **Temperature Range**: -40°C to +85°C

## Key Features

- **No MCLK Required**
- **No I2C Programming**
- **Filterless Class D Output**
- **Anti-Distortion (NCN)**: prevents output clipping and protects speaker
- **CTRL Pin**: channel select (left/right) and shutdown in one pin
- **Over-Current, Over-Temperature, Under-Voltage Protection**
- **ESOP-8 Package**: easy to solder, large exposed pad for heat dissipation

## Documentation Structure

```
docs/
├── overview/           # Device overview, pin configuration
├── specifications/     # Electrical and timing characteristics
├── interface/          # I2S digital audio interface
├── features/           # Anti-distortion, protection features
├── implementation/     # Quick start guide and configuration
├── application/        # Typical application circuit
└── README.md          # This file
```

## Quick Navigation

- [Device Overview](docs/overview/device-overview.md)
- [Pin Configuration](docs/overview/pin-configuration.md)
- [Quick Start Guide](docs/implementation/quick-start.md)
- [Application Circuit](docs/application/typical-application.md)
