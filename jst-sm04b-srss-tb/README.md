# JST SM04B-SRSS-TB(LF)(SN) Connector Reference

## 1. Overview
The **SM04B-SRSS-TB(LF)(SN)** is a 4-position, 1.00 mm (.039") pitch, surface-mount (SMD) right-angle (side-entry) shrouded male header in JST's SH connector family.

- **Manufacturer**: JST (Japan Solderless Terminals)
- **Part Number**: `SM04B-SRSS-TB(LF)(SN)`
- **LCSC Part Number**: `C160404`
- **Series**: JST SH Series
- **Positions**: 4
- **Pitch**: 1.00 mm (0.039 in)
- **Mounting Style**: Surface Mount Device (SMD / SMT), Right-Angle (Side Entry)
- **Packaging**: Embossed Tape & Reel (`-TB`), 1,500 pcs/reel

---

## 2. Electrical Specifications
| Parameter | Value |
| :--- | :--- |
| **Current Rating** | 1.0 A AC/DC (with AWG #28 wire) |
| **Voltage Rating** | 50 V AC/DC |
| **Contact Resistance** | Initial: $\le 20\text{ m}\Omega$; After environmental test: $\le 40\text{ m}\Omega$ |
| **Insulation Resistance** | $\ge 100\text{ M}\Omega$ |
| **Dielectric Withstanding Voltage** | 500 V AC / 1 minute |

---

## 3. Environmental & Mechanical Specifications
| Parameter | Value |
| :--- | :--- |
| **Operating Temperature** | -25°C to +85°C (including temperature rise from current) |
| **Flammability Rating** | UL94V-0 |
| **Housing Material** | Polyamide (PA / PA46 / PA9T), Natural / Ivory |
| **Contact Material** | Copper alloy, copper undercoat, tin-plated (reflow treatment) |
| **Solder Tab (Reinforcement)** | Brass, copper undercoat, tin-plated |

---

## 4. Mechanical Dimensions (4-Pin Model)
- **Pin Pitch ($P$)**: 1.00 mm
- **Dimension A (Pin 1 to Pin 4 Span)**: $3.00\text{ mm}$
- **Dimension B (Total Body Width)**: $6.00\text{ mm}$
- **Overall Height above PCB**: $2.90\text{ mm}$
- **Depth (Front to Back)**: $4.25\text{ mm}$
- **Footprint Mounting Tab Span**: $5.60\text{ mm}$ center-to-center

---

## 5. CH32V307 JTAG Probe Application (J3 Connector)
On the CH32V307 High-Speed JTAG/SWD Debug Probe, `J3` serves as the BeagleBone Black UART target console interface:

### Symmetrical Reversible Pinout Architecture
```
                  J3 (Top View / Solder Side)
              +---------------------------------+
              |  [1]     [2]     [3]     [4]    |
              |  GND     TX      RX      GND    |
              +---------------------------------+
              |===|                         |===| (Mounting Tabs: GND)
              +---------------------------------+
                         [ Front Opening ]
                          (Faces South +Y)
```

| Pin # | Net Name | Connection on Probe | Connection to BBB J1 |
| :---: | :--- | :--- | :--- |
| **1** | `GND` | Ground Plane (`In1.Cu`) | Pin 1 (`GND`) |
| **2** | `UART_TX` | Through 1.0 kΩ `R13` to `U1` Pin 42 (`PA9` / `USART1_TX`) | Pin 4 (`RXD`) or Pin 5 (`TXD`) |
| **3** | `UART_RX` | Through 1.0 kΩ `R14` to `U1` Pin 43 (`PA10` / `USART1_RX`) | Pin 5 (`TXD`) or Pin 4 (`RXD`) |
| **4** | `GND` | Ground Plane (`In1.Cu`) | Pin 1 (`GND`) |
| **MP1, MP2** | `GND` | Mechanical solder tabs to Ground Plane | Shield / Chassis Ground |

### Reverse Connection Safety & Auto-Detection
- **Outer pins are both GND**: If the cable is inserted backwards (180° rotation), Pin 1 and Pin 4 remain GND. No power-to-ground shorts can occur.
- **Middle pins swap**: Pin 2 (`TX`) and Pin 3 (`RX`) simply swap roles.
- **Series Protection Resistors (`R13`, `R14` = 1.0 kΩ)**: Limit cross-drive fault current to $\le 3.3\text{ mA}$ under any continuous drive condition.
- **Firmware Auto-Baud & Pin Swapping**: The CH32V307 samples pins `PA9` and `PA10` at startup; the BeagleBone Black's TX line idles at logic high (3.3V). The firmware detects which pin has the idle high and auto-configures USART1 TX and RX accordingly!
