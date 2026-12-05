# STMicroelectronics USBLC6-2SC6 ESD Protection Array Documentation

## Overview

The **USBLC6-2SC6** is an ultra-low-capacitance monolithic rail-to-rail ESD protection array from STMicroelectronics dedicated to USB 2.0 High-Speed (`480 Mbps`) data lines and `VBUS`. Its flow-through `SOT23-6L` pinout minimizes parasitic inductance while keeping I/O-to-GND capacitance below `3.5 pF`.

- **Converted Datasheet**: [`reference/usblc6-2sc6_datasheet.md`](reference/usblc6-2sc6_datasheet.md)

## Device Summary

- **Manufacturer**: STMicroelectronics
- **Manufacturer Part Number**: `USBLC6-2SC6`
- **LCSC / JLCPCB Part Number**: `C7519`
- **Package**: `SOT23-6L` (`SOT-23-6`)
- **Data Rate Compatibility**: USB 2.0 High-Speed up to `480 Mbps` (also USB 1.1 FS/LS)
- **Capacitance (`I/O` to `GND`)**: `2.5 pF` typ, `3.5 pF` max (`Δ = 0.015 pF` matched)
- **Capacitance (`I/O` to `I/O`)**: `1.2 pF` typ, `1.7 pF` max
- **Leakage Current (`IRM`)**: `10 nA` typ, `150 nA` max @ `VRM = 5.25 V`
- **VBUS Breakdown (`VBR`)**: `6.0 V` min @ `IR = 1 mA`
- **Clamping Voltage (`VCL`)**: `<= 12 V` @ `IPP = 1 A`, `<= 17 V` @ `IPP = 5 A` (`8/20 µs`)
- **ESD Compliance**: IEC 61000-4-2 Level 4 (`±15 kV` air discharge, `±8 kV` standard contact / `15 kV` peak pulse rating)

## Pin Configuration (`SOT23-6L` Flow-Through)

| Pin | Name | Description | `zig-probe` Connection (`U6`) |
| :---: | :--- | :--- | :--- |
| **1** | `I/O1` | Data line 1 ESD cell | `USB_DM` (bridged to Pin 6) |
| **2** | `GND` | Ground reference | `GND` |
| **3** | `I/O2` | Data line 2 ESD cell | `USB_DP` (bridged to Pin 4) |
| **4** | `I/O2` | Data line 2 ESD cell | `USB_DP` |
| **5** | `VBUS` | Rail protection / TVS clamp | `5V_USB` |
| **6** | `I/O1` | Data line 1 ESD cell | `USB_DM` |
