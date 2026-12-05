# ES8311 Documentation

## Overview

The **ES8311** is a low-power mono audio CODEC from Everest Semiconductor featuring a high-performance multibit delta-sigma ADC and DAC with I2S/PCM digital audio interface and I2C control.

## Device Summary

- **Part Number**: ES8311
- **Type**: Low-power mono audio CODEC
- **ADC**: 24-bit, 8–96 kHz sampling, 100 dB SNR, -93 dB THD+N
- **DAC**: 24-bit, 8–96 kHz sampling, 110 dB SNR, -80 dB THD+N
- **Analog Inputs**: 1 differential/SE pair with low-noise preamp
- **Analog Outputs**: 1 differential pair with headphone driver
- **Audio Interface**: I2S/PCM, master or slave
- **Control Interface**: I2C (up to 400 kbps)
- **Supply Voltage**: 1.8V–3.3V
- **Power Consumption**: 14 mW playback and record
- **Temperature Range**: -40°C to +105°C
- **Package**: QFN-20

## Key Features

- **ADC**: 24-bit delta-sigma, 100 dB SNR, ALC with noise gate, analog/digital mic support
- **DAC**: 24-bit delta-sigma, 110 dB SNR, dynamic range compression, pop/click suppression
- **Clocking**: 256/384Fs, USB 12/24 MHz, non-standard audio clocks
- **Low Power**: 14 mW playback/record, low standby current

## Documentation Structure

```
docs/
├── overview/           # Device overview, pin configuration
├── specifications/     # Electrical and timing specifications
├── interface/          # I2C and digital audio interfaces
├── features/           # ADC and DAC feature descriptions
├── implementation/     # Quick-start configuration guide
├── application/        # Typical application circuit
└── README.md          # This file
```

## Quick Navigation

### Getting Started
- [Device Overview](docs/overview/device-overview.md) — Architecture and features
- [Pin Configuration](docs/overview/pin-configuration.md) — Package and pin descriptions
- [Quick Start Guide](docs/implementation/quick-start.md) — Basic configuration

### Hardware Design
- [Electrical Specifications](docs/specifications/electrical-specifications.md) — DC/AC characteristics
- [Timing Specifications](docs/specifications/timing-specifications.md) — Switching characteristics
- [Application Circuit](docs/application/typical-application.md) — Reference design

### Interface
- [I2C Interface](docs/interface/i2c-interface.md) — Control protocol
- [Audio Interface](docs/interface/audio-interface.md) — I2S/PCM data formats

## Related Documentation

- [ADC Features](docs/features/adc-features.md)
- [DAC Features](docs/features/dac-features.md)
