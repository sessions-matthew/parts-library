# BOOMELE 1.27-2*10P 20-Pin SMD Pin Header Documentation

## Overview

The **1.27-2*10P** is a dual-row 20-pin (2×10) male pin header with 1.27 mm (0.050") pitch designed for surface-mount installation. It is manufactured by BOOMELE (Boom Precision Electronics) and widely used for compact ribbon cable interconnects and ARM/RISC-V/cTI JTAG debugging headers.

## Device Summary

- **Manufacturer**: BOOMELE (Boom Precision Electronics)
- **Manufacturer Part Number**: 1.27-2*10P
- **LCSC / JLCPCB Part Number**: C59981
- **Connector Type**: Male Pin Header (Unshrouded / Straight)
- **Pin Count**: 20 Pins (2 rows × 10 positions)
- **Pitch**: 1.27 mm (0.050")
- **Row Spacing**: 1.27 mm (0.050")
- **Mounting Type**: Surface Mount Device (SMD / SMT Vertical)
- **Contact Material**: Copper Alloy, Gold-plated
- **Current Rating**: 1.0 A – 3.0 A per pin
- **Contact Resistance**: 20 mΩ max
- **Insulation Resistance**: 1000 MΩ min
- **Withstanding Voltage**: 500V AC / minute
- **Operating Temperature**: -40°C to +105°C
- **Mating Cable**: Standard 20-pin 1.27 mm Micro-IDC ribbon cable socket (1:1 direct connection to BeagleBone Black cTI-20 header)

## Pinout Assignment (cTI-20 JTAG Probe)

| Pin | Net Name | Function |
| :---: | :--- | :--- |
| **1** | `JTAG_TMS` | Test Mode Select (22Ω series damping) |
| **2** | `JTAG_NTRST`| TAP Reset (22Ω series damping) |
| **3** | `JTAG_TDI` | Serial Test Data In (22Ω series damping) |
| **4** | `GND` | Ground Shield |
| **5** | `3.3V_SYS` | Target Voltage Detect (`TVD`) |
| **6** | `KEY` | Pin Keying (Cut / Omitted) |
| **7** | `JTAG_TDO` | Serial Test Data Out |
| **8** | `GND` | Ground Shield |
| **9** | `JTAG_RTCK` | Return Clock Input Capture |
| **10**| `GND` | Ground Shield |
| **11**| `JTAG_TCK` | Test Clock (22Ω series damping) |
| **12**| `GND` | Ground Shield |
| **13**| `JTAG_EMU0` | TI Emulation Pin 0 (4.7kΩ pull-up) |
| **14**| `JTAG_EMU1` | TI Emulation Pin 1 (4.7kΩ pull-up) |
| **15**| `JTAG_NSRST`| System Reset (Open-Drain) |
| **16**| `GND` | Ground Shield |
| **17**| `NC` | No Connection |
| **18**| `GND` | Ground Shield |
| **19**| `NC` | No Connection |
| **20**| `GND` | Ground Shield |
