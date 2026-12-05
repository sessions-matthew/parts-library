# ESP32-C6-MINI-1 — Pin Definition

Module: ESP32-C6-MINI-1 / ESP32-C6-MINI-1U  
IC: ESP32-C6FH4, RISC-V 32-bit single-core up to 160 MHz  
Flash: 4 MB (Quad SPI, embedded)  
Memory: 512 KB HP SRAM, 16 KB LP SRAM, 320 KB ROM  
Size: 13.2 × 16.6 × 2.4 mm (MINI-1, PCB antenna); 13.2 × 12.5 × 2.4 mm (MINI-1U, U.FL connector)  
Total pins: 53 (22 user GPIO; pins 36–53 are GND castellations)

---

## Key Parameters

| Parameter | Min | Typ | Max | Notes |
|---|---|---|---|---|
| Supply voltage (3V3) | 3.0V | 3.3V | 3.6V | Absolute max 3.6V |
| Supply current | 500mA | — | — | External supply minimum |
| IOH (source, PAD_DRIVER=3) | — | 40mA | — | VOH ≥ 2.64V @ 3.3V |
| IOL (sink, PAD_DRIVER=3) | — | 28mA | — | VOL ≤ 0.495V @ 3.3V |
| VIH | 0.75×VDD | — | VDD+0.3V | |
| VIL | −0.3V | — | 0.25×VDD | |
| VOH | 0.8×VDD | — | — | No load |
| VOL | — | — | 0.1×VDD | No load |
| Internal pull-up / pull-down | — | 45kΩ | — | |
| Operating temperature (N4) | −40°C | — | 85°C | |
| Operating temperature (H4) | −40°C | — | 105°C | |

---

## Pin Table

| No. | Name | Type | Function / Alternates |
|-----|------|------|----------------------|
| 1 | GND | PWR | Ground |
| 2 | GND | PWR | Ground |
| 3 | 3V3 | PWR | 3.3V supply input (≥500mA) |
| 4 | NC | — | No connect |
| 5 | IO2 | I/O/T | GPIO2, LP_GPIO2, LP_UART_RTSN, ADC1_CH2, FSPIQ |
| 6 | IO3 | I/O/T | GPIO3, LP_GPIO3, LP_UART_CTSN, ADC1_CH3 |
| 7 | NC | — | No connect |
| 8 | EN | I | Chip enable: HIGH = on, LOW = off; must not float |
| 9 | IO4 | I/O/T | MTMS★, GPIO4, LP_GPIO4, LP_UART_RXD, ADC1_CH4, FSPIHD |
| 10 | IO5 | I/O/T | MTDI★, GPIO5, LP_GPIO5, LP_UART_TXD, ADC1_CH5, FSPIWP |
| 11 | GND | PWR | Ground |
| 12 | IO0 | I/O/T | GPIO0, XTAL_32K_P, LP_GPIO0, LP_UART_DTRN, ADC1_CH0 |
| 13 | IO1 | I/O/T | GPIO1, XTAL_32K_N, LP_GPIO1, LP_UART_DSRN, ADC1_CH1 |
| 14 | GND | PWR | Ground |
| 15 | IO6 | I/O/T | MTCK★, GPIO6, LP_GPIO6, LP_I2C_SDA, ADC1_CH6, FSPICLK |
| 16 | IO7 | I/O/T | MTDO★, GPIO7, LP_GPIO7, LP_I2C_SCL, FSPID |
| 17 | IO12 | I/O/T | GPIO12, USB_D− |
| 18 | IO13 | I/O/T | GPIO13, USB_D+ |
| 19 | IO14 | I/O/T | GPIO14 |
| 20 | IO15 | I/O/T | GPIO15★ (JTAG source select strapping) |
| 21 | NC | — | No connect |
| 22 | IO8 | I/O/T | GPIO8★ (boot mode + ROM log strapping) |
| 23 | IO9 | I/O/T | GPIO9★ (boot mode strapping; internal pull-up) |
| 24 | IO18 | I/O/T | GPIO18, SDIO_CMD, FSPICS2 |
| 25 | IO19 | I/O/T | GPIO19, SDIO_CLK, FSPICS3 |
| 26 | IO20 | I/O/T | GPIO20, SDIO_DATA0, FSPICS4 |
| 27 | IO21 | I/O/T | GPIO21, SDIO_DATA1, FSPICS5 |
| 28 | IO22 | I/O/T | GPIO22, SDIO_DATA2 |
| 29 | IO23 | I/O/T | GPIO23, SDIO_DATA3 |
| 30 | RXD0 | I/O/T | U0RXD, GPIO17, FSPICS1 |
| 31 | TXD0 | I/O/T | U0TXD, GPIO16, FSPICS0 |
| 32–35 | NC | — | No connect |
| 36–53 | GND | PWR | Ground castellations (PCB mounting / RF shield) |

★ Strapping pin — sampled at reset; see Boot Mode section below.

---

## GPIO / Peripheral Summary

- **22 user GPIO:** IO0–IO9, IO12–IO15, IO18–IO23, RXD0 (GPIO17), TXD0 (GPIO16)
- **ADC:** 7 channels — ADC1_CH0–CH6 on IO0–IO6
- **LP GPIO / LP UART / LP I2C:** IO0–IO7 (low-power domain, survive deep sleep)
- **FSPI (SPI):** FSPICLK=IO6, FSPID=IO7, FSPIQ=IO2, FSPIWP=IO5, FSPIHD=IO4, FSPICS0=TXD0, FSPICS1=RXD0, FSPICS2=IO18, FSPICS3=IO19, FSPICS4=IO20, FSPICS5=IO21
- **SDIO 2.0 slave:** CMD=IO18, CLK=IO19, DATA0=IO20, DATA1=IO21, DATA2=IO22, DATA3=IO23
- **JTAG (pad):** MTDI=IO5, MTCK=IO6, MTMS=IO4, MTDO=IO7
- **USB Serial/JTAG:** D−=IO12, D+=IO13
- **UART0:** TXD0 (pin 31) / RXD0 (pin 30)
- **32.768kHz crystal:** XTAL_32K_P=IO0, XTAL_32K_N=IO1

---

## Boot / Strapping Mode

| GPIO9 | GPIO8 | Mode |
|---|---|---|
| 1 (default, pull-up) | any | SPI Boot (normal) |
| 0 | 1 | Download Boot (UART flashing) |
| 0 | 0 | Invalid — avoid |

> GPIO9 has an internal pull-up; default state (no external connection) = SPI boot.  
> GPIO15: controls JTAG source (no internal pull). Must be driven externally if eFuse `JTAG_SEL_ENABLE` is set.  
> MTMS (IO4) / MTDI (IO5): control SDIO edge sampling at reset (float = default).

---

## Power Notes

- Supply must provide ≥ 500mA. Peak current during heavy Wi-Fi TX can exceed 500mA.
- All GPIO are 3.3V logic; absolute max VDD = 3.6V.
- LP GPIO (IO0–IO7) retain state and can wake the chip from deep sleep.
