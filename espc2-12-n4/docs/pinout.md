# ESPC2-12-N4 — Pin Definition

Module: ESPC2-12-N4 (2.4GHz Wi-Fi + BLE 5.0 SMD Module)  
IC: ESP32-C2 (ESP8684H4), 32-bit RISC-V  
Flash: 32 Mbit (N4 variant)  
Size: 16.0 × 24.0 × 3.0 mm, PCB antenna

---

## Key Parameters

| Parameter | Min | Typ | Max | Notes |
|---|---|---|---|---|
| Supply voltage (VCC) | 3.0V | 3.3V | 3.6V | Recommended supply ≥ 500mA |
| Peak current (startup) | — | — | 400mA | RF calibration at startup |
| IO drive current | — | — | 40mA | Per GPIO pin |
| Logic VIL | −0.3V | — | 0.25×VDD | |
| Logic VIH | 0.75×VDD | — | VDD+0.3V | |
| Logic VOL | — | — | 0.1×VDD | |
| Logic VOH | 0.8×VDD | — | — | |
| Operating temperature | −40°C | — | 105°C | |
| Wi-Fi TX power | — | +20.5 dBm | — | 802.11b |
| Wi-Fi RX sensitivity | — | −90 dBm | — | 802.11b 11Mbps |
| BLE TX power | −24 dBm | +3 dBm | +20 dBm | Configurable |
| BLE RX sensitivity | — | −98 dBm | — | LE 1M, 30.8% PER |

---

## Pin Table

| No. | Label | Type | ESP32-C2 GPIO | Function / Alternates |
|-----|-------|------|---------------|----------------------|
| 1 | EN | I/O | — | Chip enable; internal pull-up; HIGH = enable |
| 2 | IO0 | I/O | GPIO0 | ADC1_CH0 |
| 3 | IO1 | I/O | GPIO1 | ADC1_CH1 |
| 4 | IO2 | I/O | GPIO2 | ADC1_CH2, FSPIQ |
| 5 | IO3 | I/O | GPIO3 | ADC1_CH3 |
| 6 | IO4 | I/O | GPIO4 | ADC1_CH4, MTMS, FSPIHD |
| 7 | IO5 | I/O | GPIO5 | MTDI, FSPIWP |
| 8 | VCC | PWR | — | 3.3V supply input (500mA recommended) |
| 9 | GND | PWR | — | Ground |
| 10 | IO6 | I/O | GPIO6 | MTCK, FSPICLK |
| 11 | IO7 | I/O | GPIO7 | MTDO, FSPID |
| 12 | IO9 | I/O | GPIO9 | Boot mode select; LOW = UART download mode, HIGH (default) = flash boot |
| 13 | IO10 | I/O | GPIO10 | FSPICS0 |
| 14 | IO18 | I/O | GPIO18 | |
| 15 | RXD0 | I/O | GPIO19 | UART0 RX |
| 16 | TXD0 | I/O | GPIO20 | UART0 TX |

---

## GPIO / Peripheral Summary

- **13 GPIO pins:** IO0–IO7, IO9, IO10, IO18, RXD0 (GPIO19), TXD0 (GPIO20)
- **ADC:** 5 channels — ADC1_CH0–CH4 on IO0–IO4
- **SPI (FSPI):** FSPICLK=IO6, FSPID=IO7, FSPIQ=IO2, FSPIWP=IO5, FSPIHD=IO4, FSPICS0=IO10
- **UART0:** TXD0 (pin 16) / RXD0 (pin 15)
- **PWM:** 6 channels available across GPIO
- **I2C:** Configurable on any GPIO

## Boot / Download Mode

| IO9 Level at Reset | Mode |
|---|---|
| LOW | UART Download Mode (firmware flashing) |
| HIGH (default, internal pull-up) | Flash Boot Mode (normal operation) |

## Power Notes

- Peak current during startup exceeds 400mA; supply must be rated ≥ 500mA.
- Maximum IO source/sink current: 40mA per pin.
- All IO are 3.3V logic; do not apply 5V to any GPIO.
