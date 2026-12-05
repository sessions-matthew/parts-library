# CH32V307 Documentation

## Overview

The **CH32V307** (CH32V307RCT6) is an interconnectivity-line 32-bit RISC-V microcontroller from Nanjing Qinheng Microelectronics (WCH) based on the proprietary QingKe V4F core running at up to 144 MHz. It features an integrated USB 2.0 High-Speed (480 Mbps) PHY transceiver, Gigabit Ethernet MAC with 10M PHY, 8 UARTs, 2 CAN 2.0B controllers, and dual USB ports.

## Device Summary

- **Manufacturer**: WCH (Jiangsu Qin Heng)
- **Manufacturer Part Number**: CH32V307RCT6
- **LCSC / JLCPCB Part Number**: C2988083
- **Core**: QingKe 32-bit RISC-V V4F with hardware single-precision FPU
- **Clock Speed**: Up to 144 MHz (HSE external 8MHz/12MHz crystal + internal PLL)
- **Memory**: 256 KB Flash (configurable up to 480 KB), 64 KB SRAM (configurable up to 128 KB)
- **Package**: LQFP-64 (10×10 mm, 0.5 mm pitch)
- **Supply Voltage**: 2.5V to 3.6V (nominally 3.3V)
- **Operating Temperature**: -40°C to +105°C (industrial)

## Key Peripherals

- **USB 2.0 High-Speed (USBHS)**: Built-in 480 Mbps PHY transceiver (Host/Device/OTG), mapped to PB6 (DM) and PB7 (DP) on LQFP-64.
- **USB 2.0 Full-Speed (USBFS)**: Dedicated 12 Mbps OTG controller mapped to PA11/PA12.
- **Ethernet MAC**: Integrated 10M PHY and MII/RMII interface.
- **Serial Communication**: 8× USART/UART, 2× SPI / I2S, 2× I2C, 2× CAN 2.0B, SDIO.
- **Timers**: 2× 16-bit advanced motor-control PWM timers, 4× 16-bit general-purpose timers.
- **Analog**: 2× 16-channel 12-bit ADCs (1 MSPS), 2× 12-bit DACs.

## Pinout Mapping (Key JTAG Adapter Pins)

| LQFP-64 Pin | Name | JTAG Adapter Role |
| :---: | :--- | :--- |
| **1** | VBAT | Backup Domain Power Supply (Tied to 3.3V) |
| **5** | PD0 / OSC_IN | 8.0 MHz External Crystal Input |
| **6** | PD1 / OSC_OUT | 8.0 MHz External Crystal Output |
| **7** | NRST | System Reset (Active Low) |
| **12** | VSSA | Analog Ground |
| **13** | VDDA | Analog 3.3V Supply (Decoupled with 100nF) |
| **18** | VSS_4 | Digital Ground |
| **19** | VDD_4 | Digital 3.3V Supply (Decoupled with 100nF) |
| **31** | VSS_1 | Digital Ground |
| **32** | VIO_1 | I/O Power Supply (Decoupled with 100nF) |
| **33** | PB12 | Target nSRST (System Reset) |
| **34** | PB13 | Target EMU1 |
| **35** | PB14 | Target EMU0 |
| **36** | PB15 | Target TCK Output |
| **37** | PC6 | Target RTCK Input |
| **38** | PC7 | Target TDO Input |
| **39** | PC8 | Target TDI Output |
| **40** | PC9 | Target TMS Output |
| **41** | PA8 | Target nTRST Output |
| **47** | VSS_2 | Digital Ground |
| **48** | VDD_2 | Digital 3.3V Supply (Decoupled with 100nF) |
| **50** | PA15 | Activity Status LED Output |
| **58** | PB6 | USBHS_DM (High-Speed USB Data Minus) |
| **59** | PB7 | USBHS_DP (High-Speed USB Data Plus) |
| **60** | BOOT0 | Boot mode select (High = ISP Bootloader) |
| **63** | VSS_3 | Digital Ground |
| **64** | VIO_3 | I/O Power Supply (Decoupled with 100nF) |
