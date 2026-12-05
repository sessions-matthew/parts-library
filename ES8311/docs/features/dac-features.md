# ES8311 DAC Features

## Overview

The ES8311 DAC path features a 24-bit multibit delta-sigma DAC with differential output, integrated headphone driver, dynamic range compression (DRC), and pop/click suppression.

## Key Specifications

| Parameter | Value |
|-----------|-------|
| Resolution | 24-bit |
| Sampling Rate | 8–96 kHz |
| SNR (A-weighted) | 110 dB typical |
| THD+N | -80 dB typical |
| Full Scale Output | AVDD/3.3 Vrms |

## Output Configuration

- One pair of differential analog outputs (OUTP, OUTN)
- Integrated headphone driver capable of driving low-impedance loads

## Dynamic Range Compression (DRC)

The DRC reduces the dynamic range of the audio signal, making quiet sounds louder and loud sounds quieter. This is useful for:
- Maintaining consistent listening levels
- Preventing distortion on peak signals
- Improving audibility in noisy environments

## Pop and Click Suppression

The device includes circuitry to minimize audible pop and click noises during:
- Power-up and power-down sequences
- Mode transitions
- Mute/unmute operations

## Digital Filters

### Single Speed Mode (Fs = 8–48 kHz)

| Parameter | Value |
|-----------|-------|
| Passband | 0–0.4535 × Fs |
| Stopband | ≥0.5465 × Fs |
| Passband Ripple | ±0.05 dB |
| Stopband Attenuation | 53 dB |

### Double Speed Mode (Fs = 64–96 kHz)

| Parameter | Value |
|-----------|-------|
| Passband | 0–0.4167 × Fs |
| Stopband | ≥0.5833 × Fs |
| Passband Ripple | ±0.005 dB |
| Stopband Attenuation | 56 dB |
