# MAX98357A Electrical Specifications

## Absolute Maximum Ratings

| Parameter | Min | Max | Unit |
|-----------|-----|-----|------|
| VDD, LRCLK, BCLK, DIN to GND | -0.3 | +6.0 | V |
| All Other Pins to GND | -0.3 | VDD+0.3 | V |
| Continuous Current VDD/GND/OUT_ | | ±1.6 | A |
| Junction Temperature | | +150 | °C |
| Operating Temperature | -40 | +85 | °C |
| Storage Temperature | -65 | +150 | °C |

## Thermal Characteristics

| Package | θJA | θJC |
|---------|-----|-----|
| 9-WLP | 73°C/W | 50°C/W |
| 16-TQFN | 48°C/W | 7°C/W |

## Recommended Operating Conditions

| Parameter | Min | Typ | Max | Unit |
|-----------|-----|-----|-----|------|
| VDD | 2.5 | 5.0 | 5.5 | V |
| UVLO Threshold | 1.5 | 1.8 | 2.3 | V |

## DC Characteristics

(VDD = 5V, TA = +25°C unless otherwise noted)

| Parameter | Min | Typ | Max | Unit |
|-----------|-----|-----|-----|------|
| Quiescent Current (VDD=5V) | | 2.75 | 3.35 | mA |
| Quiescent Current (VDD=3.7V) | | 2.4 | 2.85 | mA |
| Shutdown Current | | 0.6 | 2 | µA |
| Standby Current (no BCLK) | | 340 | 400 | µA |
| Turn-On Time | | 7 | 7.5 | ms |
| Output Offset Voltage (gain=15dB) | | ±0.3 | ±2.5 | mV |

## Audio Performance

(VDD = 5V, RL = 4Ω + 33µH, gain = 12dB, f = 1kHz, TA = +25°C)

| Parameter | Min | Typ | Max | Unit |
|-----------|-----|-----|-----|------|
| Output Power (THD+N=10%, RL=4Ω) | | 3.2 | | W |
| Output Power (THD+N=1%, RL=4Ω) | | 2.5 | | W |
| Output Power (THD+N=10%, RL=8Ω) | | 1.8 | | W |
| Output Power (THD+N=10%, RL=8Ω, VDD=3.7V) | | 0.93 | | W |
| THD+N (1W, 4Ω) | | 0.02 | 0.06 | % |
| Dynamic Range (A-weighted) | | 103.5 | | dB |
| Output Noise (A-weighted) | | 22.8 | | µV RMS |
| Efficiency (8Ω, 1W) | | 92 | | % |
| PSRR (217Hz, 200mVpp) | | 77 | | dB |
| PSRR (10kHz, 200mVpp) | | 60 | | dB |

## Gain Settings (I2S Mode)

| GAIN_SLOT Connection | Gain (dB) |
|----------------------|-----------|
| GND through 100kΩ | 15 |
| GND (direct) | 12 |
| Unconnected (float) | 9 |
| VDD (direct) | 6 |
| VDD through 100kΩ | 3 |

Output level (dBV) = input level (dBFS) + 2.1dB + selected gain (dB)

## Digital Input Characteristics

| Parameter | Min | Typ | Max | Unit |
|-----------|-----|-----|-----|------|
| Input High Voltage (VIH) | 1.3 | | | V |
| Input Low Voltage (VIL) | | | 0.6 | V |
| Input Leakage | -1 | | +1 | µA |
| Input Capacitance | | 3 | | pF |

## SD_MODE Comparator Trip Points

| Trip Point | Min | Typ | Max | Unit |
|-----------|-----|-----|-----|------|
| B0 (shutdown threshold) | 0.08 | 0.16 | 0.355 | V |
| B1 | 0.65 | 0.77 | 0.825 | V |
| B2 | 1.245 | 1.4 | 1.5 | V |
| Internal Pulldown | 92 | 100 | 108 | kΩ |
