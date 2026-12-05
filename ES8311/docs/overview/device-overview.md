# ES8311 Device Overview

## Introduction

The ES8311 is a low-power mono audio CODEC from Everest Semiconductor. It integrates a high-performance multibit delta-sigma ADC and DAC, a low-noise pre-amplifier, and a headphone driver in a compact QFN-20 package. The device is designed for automotive, surveillance, IP camera, 2-way radio, and portable audio applications.

## Key Specifications

| Parameter | Value |
|-----------|-------|
| ADC Resolution | 24-bit |
| ADC SNR (A-weighted) | 100 dB typical |
| ADC THD+N | -93 dB typical |
| ADC Sampling Rate | 8–96 kHz |
| DAC Resolution | 24-bit |
| DAC SNR (A-weighted) | 110 dB typical |
| DAC THD+N | -80 dB typical |
| DAC Sampling Rate | 8–96 kHz |
| Supply Voltage | 1.8V–3.3V (DVDD, PVDD), 1.7V–3.6V (AVDD) |
| Power Consumption | 14 mW (playback + record) |
| Standby Current | 0 µA (power-down) |
| Operating Temperature | -40°C to +105°C |
| Package | QFN-20 |

## System Architecture

The ES8311 integrates the following functional blocks:

- **ADC Path**: Differential/SE analog input → low-noise pre-amplifier → 24-bit delta-sigma ADC → digital filters → serial audio output
- **DAC Path**: Serial audio input → 24-bit delta-sigma DAC → analog output with headphone driver → differential output
- **Audio Interface**: I2S/PCM master or slave serial data port
- **Control Interface**: I2C for register configuration
- **Clock System**: Supports 256/384Fs, USB 12/24 MHz, and non-standard audio clocks

## Block Diagram

```
MIC1P ──┐
         ├──► Pre-amp ──► ADC ──► Digital Filter ──► ASDOUT
MIC1N ──┘

                                Audio Interface (I2S/PCM)
                                    ↕
DSDIN ──► DAC ──► Output Driver ──► OUTP, OUTN

    I2C Control ←── CCLK, CDATA, CE
    Clock Input ←── MCLK
```

## Speed Modes

| Mode | Fs Range | Max Sampling |
|------|----------|-------------|
| Single Speed | 8–48 kHz | Fs × 256/384 |
| Double Speed | 64–96 kHz | Fs × 256/384 |

## Clock Modes

- **Master Mode**: LRCK and SCLK derived internally from MCLK
- **Slave Mode**: LRCK and SCLK supplied externally, synchronously derived from system clock

## Power Domains

| Domain | Pins | Voltage Range |
|--------|------|--------------|
| AVDD | 11 | 1.7V–3.6V |
| DVDD | 4 | 1.6V–3.6V |
| PVDD | 3 | 1.6V–3.6V |
| AGND | 10 | Ground |
| DGND | 5 | Ground |
