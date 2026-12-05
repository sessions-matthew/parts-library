# ES8311 Electrical Specifications

## Absolute Maximum Ratings

Continuous operation at or beyond these conditions may permanently damage the device.

| Parameter | Min | Max | Unit |
|-----------|-----|-----|------|
| Analog Supply Voltage (AVDD) | -0.3 | +3.6 | V |
| Digital Supply Voltage (DVDD, PVDD) | -0.3 | +3.6 | V |
| Analog Input Voltage Range | AGND-0.3 | AVDD+0.3 | V |
| Digital Input Voltage Range | DGND-0.3 | PVDD+0.3 | V |
| Operating Temperature Range | -40 | +105 | °C |
| Storage Temperature Range | -65 | +150 | °C |

## Recommended Operating Conditions

| Parameter | Min | Typ | Max | Unit |
|-----------|-----|-----|-----|------|
| DVDD | 1.6 | 3.3 | 3.6 | V |
| PVDD | 1.6 | 3.3 | 3.6 | V |
| AVDD | 1.7 | 3.3 | 3.6 | V |

## DC Characteristics

| Parameter | Min | Typ | Max | Unit |
|-----------|-----|-----|-----|------|
| **Normal Operation** (DVDD=1.8V, PVDD=1.8V, AVDD=3.3V) | | 8 | | mA |
| **Power Down Mode** (DVDD=1.8V, PVDD=1.8V, AVDD=3.3V) | | 0 | | µA |
| **Digital Input High Voltage** | 0.7×PVDD | | | V |
| **Digital Input Low Voltage** | | | 0.5 | V |
| **Digital Output High Voltage** | | PVDD | | V |
| **Digital Output Low Voltage** | | 0 | | V |

## ADC Analog and Filter Characteristics

Test conditions: AVDD=3.3V, DVDD=3.3V, AGND=0V, DGND=0V, Ta=25°C, Fs=48 kHz, MCLK/LRCK=256.

### ADC Performance

| Parameter | Min | Typ | Max | Unit |
|-----------|-----|-----|-----|------|
| SNR (A-weighted) | 95 | 100 | 102 | dB |
| THD+N | -95 | -93 | -85 | dB |
| Gain Error | | | ±5 | % |

### Filter Frequency Response — Single Speed (8–48 kHz)

| Parameter | Min | Typ | Max | Unit |
|-----------|-----|-----|-----|------|
| Passband | 0 | | 0.4535 | ×Fs |
| Stopband | 0.5465 | | | ×Fs |
| Passband Ripple | | | ±0.05 | dB |
| Stopband Attenuation | 70 | | | dB |

### Filter Frequency Response — Double Speed (64–96 kHz)

| Parameter | Min | Typ | Max | Unit |
|-----------|-----|-----|-----|------|
| Passband | 0 | | 0.4167 | ×Fs |
| Stopband | 0.5833 | | | ×Fs |
| Passband Ripple | | | ±0.005 | dB |
| Stopband Attenuation | 70 | | | dB |

### Analog Input

| Parameter | Min | Typ | Max | Unit |
|-----------|-----|-----|-----|------|
| Full Scale Input Level | | AVDD/3.3 | | Vrms |
| Input Impedance | | 6 | | KΩ |

## DAC Analog and Filter Characteristics

Test conditions: AVDD=3.3V, DVDD=3.3V, AGND=0V, DGND=0V, Ta=25°C, Fs=48 kHz, MCLK/LRCK=256.

### DAC Performance

| Parameter | Min | Typ | Max | Unit |
|-----------|-----|-----|-----|------|
| SNR (A-weighted) | 100 | 110 | 115 | dB |
| THD+N | -85 | -80 | -75 | dB |
| Gain Error | | | ±5 | % |

### Filter Frequency Response — Single Speed

| Parameter | Min | Typ | Max | Unit |
|-----------|-----|-----|-----|------|
| Passband | 0 | | 0.4535 | ×Fs |
| Stopband | 0.5465 | | | ×Fs |
| Passband Ripple | | | ±0.05 | dB |
| Stopband Attenuation | 53 | | | dB |

### Filter Frequency Response — Double Speed

| Parameter | Min | Typ | Max | Unit |
|-----------|-----|-----|-----|------|
| Passband | 0 | | 0.4167 | ×Fs |
| Stopband | 0.5833 | | | ×Fs |
| Passband Ripple | | | ±0.005 | dB |
| Stopband Attenuation | 56 | | | dB |

### Analog Output

| Parameter | Min | Typ | Max | Unit |
|-----------|-----|-----|-----|------|
| Full Scale Output Level | | AVDD/3.3 | | Vrms |
