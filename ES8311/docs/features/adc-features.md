# ES8311 ADC Features

## Overview

The ES8311 ADC path features a 24-bit multibit delta-sigma ADC with a low-noise pre-amplifier, auto level control (ALC), noise gate, and support for both analog and digital microphones.

## Key Specifications

| Parameter | Value |
|-----------|-------|
| Resolution | 24-bit |
| Sampling Rate | 8–96 kHz |
| SNR (A-weighted) | 100 dB typical |
| THD+N | -93 dB typical |
| Full Scale Input | AVDD/3.3 Vrms |
| Input Impedance | 6 kΩ |

## Input Configuration

- One pair of analog inputs (MIC1P/MIC1N)
- Differential or single-ended operation
- Support for analog microphone (MIC1P, MIC1N) and digital microphone (DMIC_SDA, DMIC_SCL)

## Pre-amplifier

The integrated low-noise pre-amplifier provides gain before the ADC, improving SNR for weak microphone signals.

## Auto Level Control (ALC)

The ALC automatically adjusts the input gain to maintain a consistent output level, preventing clipping on loud signals while boosting quiet passages.

## Noise Gate

The noise gate mutes the output when the input signal falls below a programmable threshold, reducing background noise during silent periods.

## Digital Filters

### Single Speed Mode (Fs = 8–48 kHz)

| Parameter | Value |
|-----------|-------|
| Passband | 0–0.4535 × Fs |
| Stopband | ≥0.5465 × Fs |
| Passband Ripple | ±0.05 dB |
| Stopband Attenuation | 70 dB |

### Double Speed Mode (Fs = 64–96 kHz)

| Parameter | Value |
|-----------|-------|
| Passband | 0–0.4167 × Fs |
| Stopband | ≥0.5833 × Fs |
| Passband Ripple | ±0.005 dB |
| Stopband Attenuation | 70 dB |

## Digital Microphone Support

- DMIC_SCL shared with SCLK pin
- DMIC_SDA shared with MIC1P pin
- Requires I2C register configuration to enable DMIC mode
