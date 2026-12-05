# ES8311 Pin Configuration and Functions

## Package Information

- **Package Type**: QFN-20
- **Pin Count**: 20 pins
- **Package Dimensions**: See package drawing in reference

### Pinout (Top View)

```
                    ES8311
                QFN-20 (Top)

     CE   20 ┌─────────────┐ 1  CCLK
    CDATA 19 │             │ 2  MCLK
     CE    1 │             │ 3  PVDD
   (alt)     │             │ 4  DVDD
             │   ES8311    │ 5  DGND
             │             │ 6  SCLK/DMIC_SCL
             │             │ 7  ASDOUT
             │             │ 8  LRCK
             │             │ 9  DSDIN
             └─────────────┘ 10 AGND
```

## Pin Descriptions

### I2C Control Pins

| Pin | Name | Type | Description |
|-----|------|------|-------------|
| 1 | CCLK | I | I2C clock input |
| 19 | CDATA | I/O | I2C data line |
| 20 | CE | I | I2C chip address select (LSB of 7-bit address `0011 00x`) |

### Clock Pins

| Pin | Name | Type | Description |
|-----|------|------|-------------|
| 2 | MCLK | I | Master clock input (up to 51.2 MHz) |

### Digital Audio Interface Pins

| Pin | Name | Type | Description |
|-----|------|------|-------------|
| 6 | SCLK/DMIC_SCL | I/O | Serial bit clock (I2S/PCM) / DMIC bit clock |
| 7 | ASDOUT | O | ADC serial data output |
| 8 | LRCK | I/O | Left/right channel frame clock |
| 9 | DSDIN | I | DAC serial data input |

### Analog Input Pins

| Pin | Name | Type | Description |
|-----|------|------|-------------|
| 17 | MIC1N | I | Microphone negative (inverting) input |
| 18 | MIC1P/DMIC_SDA | I | Microphone positive (non-inverting) input / DMIC data |

### Analog Output Pins

| Pin | Name | Type | Description |
|-----|------|------|-------------|
| 12 | OUTP | O | Positive differential analog output |
| 13 | OUTN | O | Negative differential analog output |

### Power Supply Pins

| Pin | Name | Type | Description |
|-----|------|------|-------------|
| 3 | PVDD | Analog | I/O supply voltage (1.6V–3.6V) |
| 4 | DVDD | Analog | Digital core supply (1.6V–3.6V) |
| 5 | DGND | Analog | Digital ground |
| 10 | AGND | Analog | Analog ground |
| 11 | AVDD | Analog | Analog supply (1.7V–3.6V) |

### Bias/Reference Pins

| Pin | Name | Type | Description |
|-----|------|------|-------------|
| 14 | DACVREF | Analog | DAC reference filter capacitor connection |
| 15 | ADCVREF | Analog | ADC reference filter capacitor connection |
| 16 | VMID | Analog | Mid-supply filter capacitor connection |

## Pin Connection Guidelines

### Power Supply Decoupling

```
AVDD ──┬── 10µF ──┬── 100nF ──┬── AGND
DVDD ──┬── 10µF ──┬── 100nF ──┬── DGND
PVDD ──┬── 10µF ──┬── 100nF ──┬── DGND
```

### Reference Filtering

```
VMID ──── 1µF ──── AGND
ADCVREF ── 1µF ──── AGND
DACVREF ── 1µF ──── AGND
```
