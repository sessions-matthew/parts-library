# NS4168 Electrical Specifications

## Absolute Maximum Ratings

| Parameter | Min | Max | Unit |
|-----------|:---:|:---:|:----:|
| Supply Voltage (VDD) | 2.8 | 5.0 | V |
| CTRL/LRCLK/BCLK/SDATA | -0.3 | VDD | V |
| Operating Temperature | -40 | +85 | °C |
| Storage Temperature | -65 | +150 | °C |
| Junction Temperature | | +150 | °C |
| θJC / θJA (ESOP-8) | | 20/80 | °C/W |

## Recommended Operating Conditions

| Parameter | Min | Typ | Max | Unit |
|-----------|:---:|:---:|:---:|:----:|
| VDD | 3.0 | 5.0 | 5.5 | V |

## Electrical Characteristics

(VDD = 5V, fs = 48 kHz, I2S format, TA = +25°C unless otherwise noted)

| Symbol | Parameter | Conditions | Min | Typ | Max | Unit |
|:------:|-----------|:---:|:---:|:---:|:---:|:----:|
| IDD | Quiescent current | VIN=0V, no load | | 13 | | mA |
| ISD | Shutdown current | VCTRL=0V | | 1 | | µA |
| VOS | Output offset voltage | | | 10 | 40 | mV |
| PSRR | Power supply rejection | 217Hz | | -80 | | dB |
| PSRR | Power supply rejection | 20kHz | | -72 | | dB |
| CMRR | Common mode rejection | | | -70 | | dB |
| fSW | Switching frequency | VDD=3–5.25V | | 430 | | kHz |

## Output Power

| Condition | Typ | Unit |
|-----------|:---:|:----:|
| VDD=5.0V, RL=4Ω, THD+N=10% | 2.5 | W |
| VDD=3.6V, RL=4Ω, THD+N=10% | 1.2 | W |

## Audio Performance

| Parameter | Conditions | Typ | Unit |
|-----------|:---:|:---:|:----:|
| THD+N | f=1kHz, RL=4Ω, PO=1.0W | 0.2 | % |
| SNR | RL=4Ω, PO=2.0W | 85 | dB |
| Efficiency | PO=2.5W, RL=4Ω, VDD=5V | 80 | % |

## Digital Input Characteristics

| Parameter | Min | Typ | Max | Unit |
|-----------|:---:|:---:|:---:|:----:|
| VIH (BCLK/LRCLK/SDATA/CTRL) | 0.7×VDD | | VDD | V |
| VIL (BCLK/LRCLK/SDATA/CTRL) | -0.3 | | 0.3×VDD | V |

## CTRL Comparator Thresholds

| Mode | Min | Typ | Max | Unit |
|:----:|:---:|:---:|:---:|:----:|
| Shutdown | 0 | | 0.4 | V |
| Left channel | 0.9 | | 1.15 | V |
| Right channel | 1.5 | | VDD | V |

## I2S Timing

| Parameter | Symbol | Min | Unit |
|-----------|:------:|:---:|:----:|
| BCLK low pulse width | tBIL | 40 | ns |
| BCLK high pulse width | tBIH | 40 | ns |
| LRCLK/SDATA setup to BCLK rising | tLIS | 10 | ns |
| LRCLK/SDATA hold from BCLK rising | tLIH | 10 | ns |
| SDATA setup to BCLK rising | tSIS | 10 | ns |
| SDATA hold from BCLK rising | tSIH | 10 | ns |
