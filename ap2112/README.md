# AP2112K-3.3 Documentation

## Overview

The **AP2112** (AP2112K-3.3TRG1) is a 600mA CMOS low-dropout (LDO) linear regulator from Diodes Incorporated featuring high output voltage accuracy, ultra-low dropout voltage (250mV at 600mA), low quiescent current (55µA typical), and an active-high Enable pin.

## Device Summary

- **Manufacturer**: Diodes Incorporated
- **Manufacturer Part Number**: AP2112K-3.3TRG1
- **LCSC / JLCPCB Part Number**: C51118
- **Package**: SOT-25 / SOT-23-5
- **Output Voltage**: Fixed 3.3V (±1.5% accuracy)
- **Max Output Current**: 600 mA
- **Dropout Voltage**: 250 mV typical @ 600mA
- **Quiescent Current**: 55 µA typical
- **Input Voltage Range**: 2.5V to 6.0V
- **Ripple Rejection (PSRR)**: 65 dB @ 1 kHz
- **Protections**: Current limit (1A), Thermal shutdown (+160°C), Auto-discharge
- **Stability**: Stable with low-ESR ceramic capacitors (1.0µF minimum, 4.7µF/10µF recommended)

## Pin Configuration (SOT-25)

| Pin | Name | Description |
| :---: | :--- | :--- |
| **1** | VIN | Input voltage supply (2.5V to 6.0V, e.g. 5V VBUS) |
| **2** | GND | Ground reference |
| **3** | EN | Active-High Enable input (Tie to VIN to keep enabled) |
| **4** | NC | No internal connection |
| **5** | VOUT | Regulated 3.3V output voltage |
