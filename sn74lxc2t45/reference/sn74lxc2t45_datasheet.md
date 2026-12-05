<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

[SN74LXC2T45](https://www.ti.com/product/SN74LXC2T45)

SCES938B - OCTOBER 2021 - REVISED MAY 2022

## SN74LXC2T45 Dual-Bit Dual-Supply Bus Transceiver with Configurable Level Shifting

## 1 Features

- Fully configurable dual-rail design allows each port to operate from 1.1 V to 5.5 V
- Robust, glitch-free power supply sequencing
- Up to 420-Mbps support for 3.3 V to 5.0 V
- Schmitt-trigger inputs allow for slow or noisy inputs
- I/O's with integrated dynamic pull-down resistors help reduce external component count
- Control inputs with integrated static pull-down resistors allow for floating control inputs
- High drive strength (up to 32 mA at 5 V)
- Low power consumption
- 3-µA maximum (25°C)
- 6-µA maximum (-40°C to 125°C)
- VCC isolation and VCC disconnect (Ioff-float) feature
- If either VCC supply is &lt; 100 mV or disconnected, all I/O's get pulled-down and then become high-impedance
- Ioff supports partial-power-down mode operation
- Compatible with LVC family level shifters
- Control logic (DIR) are referenced to VCCA
- Operating temperature from -40°C to +125°C
- Latch-up performance exceeds 100 mA per JESD 78, class II
- ESD protection exceeds JESD 22
- 4000-V human-body model
- 1000-V charged-device model

## 2 Applications

- [Eliminate slow or noisy input signals](https://training.ti.com/eliminate-slow-or-noisy-input-signals)
- [Driving indicator LEDs or Buzzers](https://training.ti.com/tlm-app-drivingled)
- [Debouncing a mechanical switch](https://training.ti.com/debounce-switch)
- Infotainment head unit
- ADAS fusion

## 3 Description

The SN74LXC2T45 is a dual-bit, dual-supply noninverting bidirectional voltage level translation device. Ax pins and control pin (DIR) are referenced to VCCA logic levels, and Bx pins are referenced to VCCB logic levels. The A port is able to accept I/O voltages ranging from 1.1 V to 5.5 V, while the B port can accept I/O voltages from 1.1 V to 5.5 V. A high on DIR allows data transmission from A to B and a low on DIR allows data transmission from B to A. See Device Functional Modes for a summary of the operation of the control logic.

## Device Information (1)

| PART NUMBER   | PACKAGE           | BODY SIZE (NOM)   |
|---------------|-------------------|-------------------|
| SN74LXC2T45   | SM8 (DCT) (8) (2) | 2.95 mm × 2.80 mm |
| SN74LXC2T45   | VSSOP (DCU) (8)   | 2.30 mm × 2.00 mm |
| SN74LXC2T45   | SON (DTT) (8)     | 1.95 mm × 1.00 mm |
| SN74LXC2T45   | X2SON (DTM) (8)   | 1.35 mm × 0.80 mm |

- (1) For all available packages, see the orderable addendum at the end of the data sheet.
- (2) Preview package

Functional Block Diagram

<!-- image -->

<!-- image -->

<!-- image -->

## Table of Contents

| 1 Features............................................................................1                                        |                                                                                                                                | 9 Partial Power Down (Ioff)...............................................                                                     | 21   |
|--------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|------|
| 2 Applications.....................................................................1                                           |                                                                                                                                | 10 VCC Isolation and VCC Disconnect (Ioff-float)...............21                                                              |      |
| 3 Description.......................................................................1                                          |                                                                                                                                | 11 Over-Voltage Tolerant Inputs......................................22                                                        |      |
| 4 Revision History.............................................................. 2                                             |                                                                                                                                | 12 Glitch-Free Power Supply Sequencing.....................                                                                    | 22   |
| 5 Pin Configuration and Functions...................................3                                                          |                                                                                                                                | 13 Negative Clamping Diodes.........................................                                                           | 23   |
| 6 Specifications.................................................................. 4                                           |                                                                                                                                | 14 Fully Configurable Dual-Rail Design.........................                                                                | 23   |
| 6.1 Absolute Maximum Ratings........................................ 4                                                         |                                                                                                                                | 15 Supports High-Speed Translation..............................23                                                             |      |
| 6.2 ESD Ratings...............................................................                                                 | 4                                                                                                                              | 16 Device Functional Modes...........................................                                                          | 23   |
| 6.3 Recommended Operating Conditions.........................5                                                                 |                                                                                                                                | 17 Application and Implementation................................24                                                            |      |
| 6.4 Thermal Information....................................................5                                                   |                                                                                                                                | 17.1 Application Information...........................................                                                        | 24   |
| 6.5 Electrical Characteristics.............................................6                                                   |                                                                                                                                | 17.2 Enable Times..........................................................                                                    | 24   |
| 6.6 Switching Characteristics: Tsk, TMAX ..........................9                                                           |                                                                                                                                | 17.3 Typical Application..................................................                                                     | 24   |
| 6.7 Switching Characteristics, VCCA = 1.2 ± 0.1 V .........                                                                    | 10                                                                                                                             | 18 Power Supply Recommendations..............................25                                                                |      |
| 6.8 Switching Characteristics, VCCA = 1.5 ± 0.1 V .........                                                                    | 11                                                                                                                             | 19 Layout...........................................................................26                                         |      |
| 6.9 Switching Characteristics, VCCA = 1.8 ± 0.15 V .......                                                                     | 12                                                                                                                             | 19.1 Layout Guidelines...................................................                                                      | 26   |
| 6.10 Switching Characteristics, VCCA = 2.5 ± 0.2 V .......                                                                     | 13                                                                                                                             | 19.2 Layout Example......................................................                                                      | 26   |
| 6.11 Switching Characteristics, VCCA = 3.3 ± 0.3 V .......                                                                     | 14                                                                                                                             | 20 Device and Documentation Support..........................27                                                                |      |
| 6.12 Switching Characteristics, VCCA = 5.0 ± 0.5 V ....... 15                                                                  |                                                                                                                                | 20.1 Documentation Support..........................................                                                           | 27   |
| 6.13 Operating Characteristics.......................................                                                          | 16                                                                                                                             | 20.2 Receiving Notification of Documentation Updates..27                                                                       |      |
| 6.14 Typical Characteristics............................................17                                                     |                                                                                                                                | 20.3 Support Resources.................................................                                                        | 27   |
| 7 Parameter Measurement Information..........................18                                                                |                                                                                                                                | 20.4 Trademarks.............................................................27                                                 |      |
| 7.1 Load Circuit and Voltage Waveforms........................18                                                               |                                                                                                                                | 20.5 Electrostatic Discharge Caution..............................27                                                           |      |
| 8 Detailed Description......................................................20                                                 |                                                                                                                                | 20.6 Glossary..................................................................27                                              |      |
| 8.1 Overview...................................................................20                                              |                                                                                                                                | 21 Mechanical, Packaging, and Orderable                                                                                        |      |
| 8.2 Functional Block Diagram.........................................20                                                        |                                                                                                                                | Information....................................................................                                                | 27   |
| 8.3 Feature Description...................................................21                                                   |                                                                                                                                |                                                                                                                                |      |
| 4 Revision History NOTE: Page numbers for previous revisions may differ from page numbers in the current version.              | 4 Revision History NOTE: Page numbers for previous revisions may differ from page numbers in the current version.              | 4 Revision History NOTE: Page numbers for previous revisions may differ from page numbers in the current version.              |      |
| Changes from Revision A (October 2021) to Revision B (March 2022)                                                              | Changes from Revision A (October 2021) to Revision B (March 2022)                                                              | Changes from Revision A (October 2021) to Revision B (March 2022)                                                              | Page |
| · Changed the status of the DTT and DTM Package, from: Preview to: Production ............................................3    | · Changed the status of the DTT and DTM Package, from: Preview to: Production ............................................3    | · Changed the status of the DTT and DTM Package, from: Preview to: Production ............................................3    |      |
| Changes from Revision * (October 2021) to Revision A (October 2021)                                                            | Changes from Revision * (October 2021) to Revision A (October 2021)                                                            | Changes from Revision * (October 2021) to Revision A (October 2021)                                                            | Page |
| · Changed status of data sheet from Advanced Information to Production Data .................................................1 | · Changed status of data sheet from Advanced Information to Production Data .................................................1 | · Changed status of data sheet from Advanced Information to Production Data .................................................1 |      |

<!-- image -->

## 5 Pin Configuration and Functions

- [ ] 1 VCCA

- [ ] 2 A1

- [ ] 3 A2

- [ ] 4 GND

- [ ] 8 VCCB

- [ ] 7 B1

- [ ] 6 B2

- [ ] 5 DIR

Figure 5-1. DCT (Preview) Package, 8-Pin SM8

- [x] 1 VCCA

- [x] 2 A1

- [x] 3 A2

- [x] 8 VCCB

- [x] 7 B1

- [ ] 6 B2

4 5 GND DIR

Figure 5-3. DTT Package, 8-Pin SON Transparent (Top View)

- [ ] 1 VCCA

- [ ] 2 A1

- [ ] 3 A2

- [ ] 4 GND

- [x] 8 VCCB

- [ ] 7 B1

- [ ] 6 B2

- [x] 5 DIR

Figure 5-2. DCU Package, 8-Pin VSSOP (Top View)

<!-- image -->

Figure 5-4. DTM Package, 8-Pin X2SON Transparent (Top View)

Table 5-1. Pin Functions

| PIN - NAME   |   PIN - DCT, DCU, DTT, DTM | TYPE (1)   | DESCRIPTION                                                 |
|--------------|----------------------------|------------|-------------------------------------------------------------|
| A1           |                          2 | I/O        | Input/output A1. Referenced to VCCA.                        |
| A2           |                          3 | I/O        | Input/output A2. Referenced to VCCA.                        |
| B1           |                          7 | I/O        | Input/output B1. Referenced to VCCB.                        |
| B2           |                          6 | I/O        | Input/output B2. Referenced to VCCB.                        |
| DIR          |                          5 | I          | Direction-control signal for all ports. Referenced to VCCA. |
| GND          |                          4 | I/O        | Ground.                                                     |
| VCCA         |                          1 | -          | A-port supply voltage. 1.1 V ≤ VCCA ≤ 5.5 V.                |
| VCCB         |                          8 | -          | B-port supply voltage. 1.1 V ≤ VCCB ≤ 5.5 V.                |

(1) I = input, O = output

<!-- image -->

## 6 Specifications

## 6.1 Absolute Maximum Ratings

over operating free-air temperature range (unless otherwise noted) (1)

|      |                                                                            |                                       |   MIN | MAX        | UNIT   |
|------|----------------------------------------------------------------------------|---------------------------------------|-------|------------|--------|
| VCCA | Supply voltage A                                                           | Supply voltage A                      |  -0.5 | 6.5        | V      |
| VCCB | Supply voltage B                                                           | Supply voltage B                      |  -0.5 | 6.5        | V      |
| VI   | Input Voltage (2)                                                          | I/O Ports (A Port)                    |  -0.5 | 6.5        |        |
|      |                                                                            | I/O Ports (B Port)                    |  -0.5 | 6.5        | V      |
|      |                                                                            | Control Inputs                        |  -0.5 | 6.5        |        |
| VO   | Voltage applied to any output in the high-impedance or power-off state (2) | A Port                                |  -0.5 | 6.5        | V      |
| VO   |                                                                            | B Port                                |  -0.5 | 6.5        | V      |
| VO   | Voltage applied to any output in the high or low state (2) (3)             | A Port                                |  -0.5 | VCCA + 0.5 | V      |
| VO   |                                                                            | B Port                                |  -0.5 | VCCB + 0.5 | V      |
| IIK  | Input clamp current                                                        | VI < 0                                |   -50 |            | mA     |
| IOK  | Output clamp current                                                       | VO < 0                                |   -50 |            | mA     |
| IO   | Continuous output current                                                  | Continuous output current             |   -50 | 50         | mA     |
|      | Continuous current through VCC or GND                                      | Continuous current through VCC or GND |  -200 | 200        | mA     |
| Tj   | Junction Temperature                                                       | Junction Temperature                  |       | 150        | °C     |
| Tstg | Storage temperature                                                        | Storage temperature                   |   -65 | 150        | °C     |

(1) Stresses beyond those listed under Absolute Maximum Ratings may cause permanent damage to the device. These are stress ratings only, which do not imply functional operation of the device at these or any other conditions beyond those indicated under Recommended Operating Conditions. Exposure beyond the limits listed in Recommended Operating Conditions. may affect device reliability.

- (2) The input voltage and output negative-voltage ratings may be exceeded if the input and output current ratings are observed.
- (3) The output positive-voltage rating may be exceeded up to 6.5 V maximum if the output current rating is observed.

## 6.2 ESD Ratings

|        |                         |                                                            | VALUE   | UNIT   |
|--------|-------------------------|------------------------------------------------------------|---------|--------|
| V(ESD) | Electrostatic discharge | Human body model (HBM), per ANSI/ESDA/JEDEC JS-001 (1)     | ±4000   | V      |
| V(ESD) | Electrostatic discharge | Charged device model (CDM), per ANSI/ESDA/JEDEC JS-002 (2) | ±1000   | V      |

(1) JEDEC document JEP155 states that 500-V HBM allows safe manufacturing with a standard ESD control process.

- (2) JEDEC document JEP157 states that 250-V CDM allows safe manufacturing with a standard ESD control process.

<!-- image -->

## 6.3 Recommended Operating Conditions

over operating free-air temperature range (unless otherwise noted) (1) (2) (3)

|      |                                |                                |                                |   MIN MAX |      | UNIT   |
|------|--------------------------------|--------------------------------|--------------------------------|-----------|------|--------|
| VCCA | Supply voltage A               | Supply voltage A               | 1.1                            |       5.5 | V    |        |
| VCCB | Supply voltage B               | Supply voltage B               |                                |       1.1 | 5.5  | V      |
| IOH  |                                |                                | VCCO = 1.1 V                   |           | -0.1 | mA     |
| IOH  |                                |                                | VCCO = 1.4 V                   |           | -4   | mA     |
| IOH  |                                |                                | VCCO = 1.65 V                  |           | -8   | mA     |
| IOH  | High-level output current      | High-level output current      | VCCO = 2.3 V                   |           | -12  | mA     |
| IOH  |                                |                                | VCCO = 3 V                     |           | -24  | mA     |
| IOH  |                                |                                | VCCO = 4.5 V                   |           | -32  | mA     |
| IOL  |                                |                                | VCCO = 1.1 V                   |           | 0.1  | mA     |
| IOL  |                                |                                | VCCO = 1.4 V                   |           | 4    | mA     |
| IOL  |                                |                                | VCCO = 1.65 V                  |           | 8    | mA     |
| IOL  | Low-level output current       | Low-level output current       | VCCO = 2.3 V                   |           | 12   | mA     |
| IOL  |                                |                                | VCCO = 3 V                     |           | 24   | mA     |
| IOL  |                                |                                | VCCO = 4.5 V                   |           | 32   | mA     |
| VI   | Input voltage (3)              | Input voltage (3)              | Input voltage (3)              |         0 | 5.5  | V      |
| VO   | Output voltage                 | Active State                   | Active State                   |         0 | VCCO | V      |
| VO   |                                | Tri-State                      | Tri-State                      |         0 | 5.5  | V      |
| TA   | Operating free-air temperature | Operating free-air temperature | Operating free-air temperature |       -40 | 125  | °C     |

(1) VCCI is the VCC associated with the input port.

(2) VCCO is the VCC associated with the output port.

(3) All control inputs and data I/Os of this device have weak pulldowns to ensure the line is not floating when undefined external to the device. The input leakage from these weak pulldowns is defined by the II specification indicated under Electrical Characteristics

## 6.4 Thermal Information

|           | THERMAL METRIC (1)                           | SN74LXC2T45 - DCT (SM8) - 8 PINS   |   SN74LXC2T45 - DCU (VSSOP) - 8 PINS |   SN74LXC2T45 - DTT (SON) - 8 PINS |   SN74LXC2T45 - DTM (X2SON) - 8 PINS | UNIT   |
|-----------|----------------------------------------------|------------------------------------|--------------------------------------|------------------------------------|--------------------------------------|--------|
| RθJA      | Junction-to-ambient thermal resistance       | TBD                                |                                247.7 |                              209.0 |                                205.7 | °C/W   |
| RθJC(top) | Junction-to-case (top) thermal resistance    | TBD                                |                                 96.7 |                              139.3 |                                120.6 | °C/W   |
| RθJB      | Junction-to-board thermal resistance         | TBD                                |                                159.1 |                              107.5 |                                121.1 | °C/W   |
| YJT       | Junction-to-top characterization parameter   | TBD                                |                                 38.2 |                               16.6 |                                  7.6 | °C/W   |
| YJB       | Junction-to-board characterization parameter | TBD                                |                                158.2 |                              107.3 |                                120.9 | °C/W   |

(1) For more information about traditional and new thermal metrics, see the Semiconductor and IC Package Thermal Metrics application report.

<!-- image -->

## 6.5 Electrical Characteristics

over operating free-air temperature range (unless otherwise noted) (1) (2)

| VCCA - PARAMETER TEST CONDITIONS   | VCCB         | Operating free-air temperature (TA) - 25°C - MIN TYP   | Operating free-air temperature (TA) - -40°C - MAX MIN   | Operating free-air temperature (TA) - to 85°C - TYP MAX   | Operating free-air temperature (TA) - -40°C to - MIN   | Operating free-air temperature (TA) - UNIT 125°C - TYP MAX   |
|------------------------------------|--------------|--------------------------------------------------------|---------------------------------------------------------|-----------------------------------------------------------|--------------------------------------------------------|--------------------------------------------------------------|
| 1.1 V                              | 1.1 V        |                                                        | 0.44                                                    | 0.88                                                      | 0.44                                                   | 0.88                                                         |
| 1.4 V                              | 1.4 V        |                                                        | 0.60                                                    | 0.98                                                      | 0.60                                                   | 0.98                                                         |
| Data Inputs 1.65 V                 | 1.65 V       |                                                        | 0.76                                                    | 1.13                                                      | 0.76                                                   | 1.13                                                         |
| (Ax, Bx) 2.3 V                     | 2.3 V        |                                                        | 1.08                                                    | 1.56                                                      | 1.08                                                   | V 1.56                                                       |
| (Referenced to VCCI) 3 V           | 3 V          |                                                        | 1.48                                                    | 1.92                                                      | 1.48                                                   | 1.92                                                         |
| Positive- 4.5 V                    | 4.5 V        |                                                        | 2.19                                                    | 2.74                                                      | 2.19                                                   | 2.74                                                         |
| going input- 5.5 V                 | 5.5 V        |                                                        | 2.65                                                    | 3.33                                                      | 2.65                                                   | 3.33                                                         |
| VT+ threshold 1.1 V                | 1.1 V        |                                                        | 0.44                                                    | 0.88                                                      | 0.44                                                   | 0.88                                                         |
| voltage 1.4 V                      | 1.4 V        |                                                        | 0.60                                                    | 0.98                                                      | 0.60                                                   | 0.98                                                         |
| Control Input 1.65 V               | 1.65 V       |                                                        | 0.76                                                    | 1.13                                                      | 0.76                                                   | 1.13                                                         |
| (DIR) (Referenced to 2.3 V         | 2.3 V        |                                                        | 1.08                                                    | 1.56                                                      | 1.08                                                   | V 1.56                                                       |
| VCCA) 3 V                          | 3 V          |                                                        | 1.48                                                    | 1.92                                                      | 1.48                                                   | 1.92                                                         |
| 4.5 V                              | 4.5 V        |                                                        | 2.19                                                    | 2.74                                                      | 2.19                                                   | 2.74                                                         |
| 5.5 V                              | 5.5 V        |                                                        | 2.65                                                    | 3.33                                                      | 2.65                                                   | 3.33                                                         |
| 1.1 V                              | 1.1 V        |                                                        | 0.17                                                    | 0.48                                                      | 0.17                                                   | 0.48                                                         |
| 1.4 V                              | 1.4 V 1.65 V |                                                        | 0.28                                                    | 0.59                                                      | 0.28 0.35                                              | 0.59 0.69                                                    |
| Data Inputs 1.65 V                 |              |                                                        | 0.35                                                    | 0.69                                                      |                                                        | 0.97                                                         |
| (Ax, Bx) 2.3 V                     | 2.3 V        |                                                        | 0.56                                                    | 0.97                                                      | 0.56                                                   | V                                                            |
| (Referenced to VCCI) 3 V           | 3 V          |                                                        | 0.89                                                    | 1.5                                                       | 0.89                                                   | 1.5                                                          |
| Negative- 4.5 V                    | 4.5 V        |                                                        | 1.51                                                    | 1.97                                                      | 1.51                                                   | 1.97                                                         |
| going input- 5.5 V                 | 5.5 V        |                                                        | 1.88                                                    | 2.4                                                       | 1.88                                                   | 2.4                                                          |
| VT- threshold 1.1 V                | 1.1 V        |                                                        | 0.17                                                    | 0.48                                                      | 0.17                                                   | 0.48                                                         |
| voltage 1.4 V                      | 1.4 V        |                                                        | 0.28                                                    | 0.6                                                       | 0.28                                                   | 0.6                                                          |
| Control Input (DIR) 1.65 V 2.3 V   | 1.65 V 2.3 V |                                                        | 0.35 0.56                                               | 0.71 1                                                    | 0.35 0.56                                              | V 0.71 1                                                     |
| (Referenced to VCCA) 3 V           | 3 V          |                                                        | 0.89                                                    | 1.5                                                       | 0.89                                                   | 1.5                                                          |
| 4.5 V 5.5 V                        | 4.5 V 5.5 V  |                                                        | 1.51 1.88                                               | 2 2.46                                                    | 1.51 1.88                                              | 2 2.46                                                       |
| 1.1 V                              | 1.1 V        |                                                        | 0.2                                                     | 0.4                                                       | 0.2                                                    | 0.4                                                          |
| 1.4 V                              | 1.4 V        |                                                        | 0.25                                                    | 0.5                                                       | 0.25                                                   | 0.5                                                          |
| Data Inputs 1.65 V                 | 1.65 V       |                                                        | 0.3                                                     | 0.55                                                      | 0.3                                                    | 0.55                                                         |
| (Ax, Bx) 2.3 V                     | 2.3 V        |                                                        | 0.38                                                    | 0.65                                                      | 0.38                                                   | V 0.65                                                       |
| (Referenced to VCCI) 3 V           | 3 V          |                                                        | 0.46                                                    | 0.72                                                      | 0.46                                                   | 0.72                                                         |
| 4.5 V                              | 4.5 V        |                                                        | 0.58                                                    | 0.93                                                      | 0.58                                                   | 0.93                                                         |
| Input- threshold 5.5 V             | 5.5 V        |                                                        | 0.69                                                    | 1.06                                                      | 0.69                                                   | 1.06                                                         |
| ΔVT hysteresis 1.1 V               | 1.1 V        |                                                        | 0.2                                                     | 0.4                                                       | 0.2                                                    | 0.4                                                          |
| (VT+ - VT-) 1.4 V                  | 1.4 V        |                                                        | 0.25                                                    | 0.5                                                       | 0.25                                                   | 0.5                                                          |
| Control Input 1.65 V               | 1.65 V       |                                                        | 0.3                                                     | 0.55                                                      | 0.3                                                    | 0.55                                                         |
| (DIR) (Referenced to 2.3 V         | 2.3 V        |                                                        | 0.38                                                    | 0.65                                                      | 0.38                                                   | V 0.65                                                       |
| VCCA) 3 V                          | 3 V          |                                                        | 0.46                                                    | 0.72                                                      | 0.46                                                   | 0.72                                                         |
| 4.5 V                              | 4.5 V        |                                                        | 0.58                                                    | 0.93                                                      | 0.58                                                   | 0.93                                                         |
| 5.5 V                              | 5.5 V        |                                                        | 0.69                                                    | 1.06                                                      | 0.69                                                   | 1.06                                                         |

<!-- image -->

## 6.5 Electrical Characteristics (continued)

over operating free-air temperature range (unless otherwise noted) (1) (2)

|             |                                    |                                           |               |               | Operating free-air temperature (TA)   | Operating free-air temperature (TA)   | Operating free-air temperature (TA)   | Operating free-air temperature (TA)   | Operating free-air temperature (TA)   | Operating free-air temperature (TA)   |      |
|-------------|------------------------------------|-------------------------------------------|---------------|---------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|---------------------------------------|------|
| PARAMETER   |                                    | TEST CONDITIONS                           | VCCA          | VCCB          | 25°C                                  | 25°C                                  | -40°C to                              | 85°C                                  | -40°C to 125°C                        | -40°C to 125°C                        | UNIT |
|             |                                    |                                           |               |               | MIN TYP                               | MAX                                   | MIN                                   | TYP MAX                               | MIN                                   | TYP MAX                               |      |
| VOH         |                                    | IOH = -100 µA                             | 1.1 V - 5.5 V | 1.1 V - 5.5 V |                                       |                                       | VCCO - 0.1                            |                                       | VCCO - 0.1                            |                                       | V    |
|             | High-level                         | IOH = -4 mA                               | 1.4 V         | 1.4 V         |                                       |                                       | 1                                     |                                       | 1                                     |                                       | V    |
|             | output                             | IOH = -8 mA                               | 1.65 V        | 1.65 V        |                                       |                                       | 1.2                                   |                                       | 1.2                                   |                                       | V    |
|             | voltage (3)                        | IOH = -12 mA                              | 2.3 V         | 2.3 V         |                                       |                                       | 1.9                                   |                                       | 1.9                                   |                                       | V    |
|             |                                    | IOH = -24 mA                              | 3 V           | 3 V           |                                       |                                       | 2.4                                   |                                       | 2.4                                   |                                       | V    |
|             |                                    | IOH = -32 mA                              | 4.5 V         | 4.5 V         |                                       |                                       | 3.8                                   |                                       | 3.8                                   |                                       | V    |
| VOL         | Low-level output voltage (4)       | IOL = 100 µA                              | 1.1 V - 5.5 V | 1.1 V - 5.5 V |                                       |                                       | 0.1                                   |                                       |                                       | 0.1                                   | V    |
| VOL         |                                    | IOL = 4 mA                                | 1.4 V         | 1.4 V         |                                       |                                       | 0.3                                   |                                       |                                       | 0.3                                   | V    |
| VOL         |                                    | IOL = 8 mA                                | 1.65 V        | 1.65 V        |                                       |                                       |                                       | 0.45                                  |                                       | 0.45                                  | V    |
| VOL         |                                    | IOL = 12 mA                               | 2.3 V         | 2.3 V         |                                       |                                       |                                       | 0.3                                   |                                       | 0.3                                   | V    |
| VOL         |                                    | IOL = 24 mA                               | 3 V           | 3 V           |                                       |                                       |                                       | 0.55                                  |                                       | 0.55                                  | V    |
| VOL         |                                    | IOL = 32 mA                               | 4.5 V         | 4.5 V         |                                       |                                       |                                       | 0.55                                  |                                       | 0.55                                  | V    |
| II          | Input leakage current              | Control input (DIR) VI = VCCA or GND      | 1.1 V - 5.5 V | 1.1 V - 5.5 V | -0.1                                  | 1                                     | -0.1                                  | 2                                     | -0.1                                  | 2                                     | µA   |
| II          |                                    | Data Inputs (5) (Ax, Bx) VI = VCCI or GND | 1.1 V - 5.5 V | 1.1 V - 5.5 V | -0.3                                  | 1                                     | -1                                    | 1                                     | -2                                    | 2                                     | µA   |
| Ioff        | Partial power                      | A Port or B Port VI or VO = 0 V - 5.5     | 0 V           | 0 V - 5.5 V   | -1                                    | 1                                     | -2                                    | 2                                     | -2.5                                  | 2.5                                   | µA   |
|             | down current                       | V                                         | 0 V - 5.5 V   | 0 V           | -1                                    | 1                                     | -2                                    | 2                                     | -2.5                                  | 2.5                                   | µA   |
| Ioff-float  | Floating supply Partial power down | A Port or B Port VI or VO = GND           | Floating (6)  | 0 V - 5.5 V   | -1.5                                  | 1.5                                   | -2                                    | 2                                     | -2.5                                  | 2.5                                   | µA   |
|             | current                            |                                           | 0 V - 5.5 V   | Floating (6)  | -1.5                                  | 1.5                                   | -2                                    | 2                                     | -2.5                                  | 2.5                                   | µA   |
| ICCA        | VCCA supply                        | VI = VCCI or GND IO = 0                   | 1.1 V - 5.5 V | 1.1 V - 5.5 V |                                       | 2                                     |                                       | 3                                     |                                       | 6                                     | µA   |
| ICCA        |                                    |                                           | 0 V           | 5.5 V         | -0.2                                  |                                       | -0.5                                  |                                       | -1                                    |                                       | µA   |
| ICCA        | current                            |                                           | 5.5 V         | 0 V           |                                       | 1                                     | 2                                     |                                       |                                       | 4                                     | µA   |
|             |                                    | VI = GND IO = 0                           | 5.5 V         | Floating (6)  |                                       | 2                                     | 3                                     |                                       |                                       | 6                                     | µA   |
| ICCB        |                                    | VI = VCCI or GND                          | 1.1 V - 5.5 V | 1.1 V - 5.5 V |                                       | 2                                     | 3                                     |                                       |                                       | 6                                     | µA   |
| ICCB        | VCCB supply                        | IO = 0                                    | 0 V           | 5.5 V         |                                       | 1                                     | 2                                     |                                       |                                       | 4                                     | µA   |
| ICCB        | current                            |                                           | 5.5 V         | 0 V           | -0.2                                  |                                       | -0.5                                  |                                       | -1                                    |                                       | µA   |
|             |                                    | VI = GND IO = 0                           | Floating (6)  | 5.5 V         |                                       | 2                                     | 3                                     |                                       |                                       | 6                                     |      |
| ICCA + ICCB | Combined supply current            | VI = VCCI or GND IO = 0                   | 1.1 V - 5.5 V | 1.1 V - 5.5 V |                                       | 3                                     | 4                                     |                                       |                                       | 6                                     | µA   |

<!-- image -->

## 6.5 Electrical Characteristics (continued)

over operating free-air temperature range (unless otherwise noted) (1) (2)

| PARAMETER   |                                          | TEST CONDITIONS                                                           | VCCA          | VCCB          |   Operating free-air temperature (TA) - 25°C - MIN | Operating free-air temperature (TA) - 25°C - TYP MAX   | Operating free-air temperature (TA) - -40°C to 85°C - MIN   |   Operating free-air temperature (TA) - -40°C to 85°C - TYP MAX | Operating free-air temperature (TA) - -40°C to 125°C - MIN   | Operating free-air temperature (TA) - -40°C to 125°C - TYP   |   Operating free-air temperature (TA) - -40°C to 125°C - MAX | UNIT   |
|-------------|------------------------------------------|---------------------------------------------------------------------------|---------------|---------------|----------------------------------------------------|--------------------------------------------------------|-------------------------------------------------------------|-----------------------------------------------------------------|--------------------------------------------------------------|--------------------------------------------------------------|--------------------------------------------------------------|--------|
| ΔICCA       | VCCA additional supply current per input | Control input (DIR): VI = VCCA - 0.6 V A port = VCCA or GND B Port = open | 3.0 V - 5.5 V | 3.0 V - 5.5 V |                                                    |                                                        |                                                             |                                                              50 |                                                              |                                                              |                                                           75 | µA     |
| ΔICCA       | VCCA additional supply current per input | A Port: VI = VCCA - 0.6 V DIR = VCCA, B Port = open                       | 3.0 V - 5.5 V | 3.0 V - 5.5 V |                                                    |                                                        |                                                             |                                                              50 |                                                              |                                                              |                                                           75 |        |
| ΔICCB       | VCCB additional supply current per input | B Port: VI = VCCB - 0.6 V DIR = GND, A Port = open                        | 3.0 V - 5.5 V | 3.0 V - 5.5 V |                                                    |                                                        |                                                             |                                                              50 |                                                              |                                                              |                                                           75 | µA     |
| Ci          | Control Input Capacitance                | VI = 3.3 V or GND                                                         | 3.3 V         | 3.3 V         |                                                2.2 |                                                        |                                                             |                                                               5 |                                                              |                                                              |                                                            5 | pF     |
| Cio         | Data I/O Capacitance                     | VCCO = 0V VO = 1.65 V DC +1 MHz -16 dBm sine wave                         | 3.3 V         | 3.3 V         |                                                4.4 |                                                        |                                                             |                                                              10 |                                                              |                                                              |                                                           10 | pF     |

- (1) VCCI is the VCC associated with the input port.
- (2) VCCO is the VCC associated with the output port.
- (3) Tested at VI = VT+(MAX)
- (4) Tested at VI = VT-(MIN)
- (5) For I/O ports, the parameter Il includes the IOZ current.
- (6) Floating is defined as a node that is both not actively driven by an external device and has leakage not exeeding 10 nA.

<!-- image -->

## 6.6 Switching Characteristics: Tsk, TMAX

over operating free-air temperature range (unless otherwise noted)

| PARAMETER TEST                             |     | CONDITIONS - VCCI              | VCCO                        |   Operating free-air temperature (TA) 125°C - -40°C to MIN |   Operating free-air temperature (TA) 125°C - TYP | UNIT - MAX   |
|--------------------------------------------|-----|--------------------------------|-----------------------------|------------------------------------------------------------|---------------------------------------------------|--------------|
| TMAX - Maximum Data Rate                   |     | 3.0 V - 3.6 V                  | 4.5 V - 5.5 V               |                                                        200 |                                               420 |              |
| TMAX - Maximum Data Rate                   |     | 2.25 V - 2.75 V                | 4.5 V - 5.5 V               |                                                        150 |                                               300 |              |
| TMAX - Maximum Data Rate                   |     | 1.65 V - 1.95 V                | 4.5 V - 5.5 V               |                                                        100 |                                               200 |              |
| TMAX - Maximum Data Rate                   |     | Up Translation 1.1 V - 1.3 V   | 4.5 V - 5.5 V               |                                                         20 |                                                40 |              |
| TMAX - Maximum Data Rate                   |     | 1.65 V - 1.95 V                | 3.0 V - 3.6 V               |                                                        100 |                                               210 |              |
| TMAX - Maximum Data Rate                   |     | 1.1 V - 1.3 V                  | 3.0 V - 3.6 V               |                                                         10 |                                                20 |              |
| 50% Duty Cycle Input One channel switching |     | 1.1 V - 1.3 V                  | 1.65 V - 1.95 V             |                                                          5 |                                                10 |              |
| 20% of pulse > 0.7*VCCO                    |     | 4.5 V - 5.5 V                  | 3.0 V - 3.6 V               |                                                        100 |                                               210 | Mbps         |
| 20% of pulse < 0.3*VCCO                    |     | 4.5 V - 5.5 V                  | 2.25 V - 2.75 V             |                                                         75 |                                               140 |              |
| TMAX - Maximum Data Rate                   |     | 4.5 V - 5.5 V                  | 1.65 V - 1.95 V             |                                                         50 |                                                75 |              |
| TMAX - Maximum Data Rate                   |     | Down Translation 4.5 V - 5.5 V | 1.1 V - 1.3 V               |                                                         15 |                                                30 |              |
| TMAX - Maximum Data Rate                   |     | 3.0 V - 3.6 V                  | 1.65 V - 1.95 V             |                                                         40 |                                                75 |              |
| TMAX - Maximum Data Rate                   |     | 3.0 V - 3.6 V                  | 1.1 V - 1.3 V               |                                                         10 |                                                20 |              |
| TMAX - Maximum Data Rate                   |     | 1.65 V - 1.95 V                | 1.1 V - 1.3 V               |                                                          5 |                                                10 |              |
| - Output skew                              | tsk | 3.0 V - 3.6 V                  | 4.5 V - 5.5 V               |                                                            |                                               0.2 |              |
| - Output skew                              | tsk | 1.65 V - 1.95 V                | 4.5 V - 5.5 V               |                                                            |                                                   | 0.5          |
| - Output skew                              | tsk | 1.1 V - 1.3 V                  | 4.5 V - 5.5 V               |                                                            |                                               3.5 |              |
| - Output skew                              | tsk | Up Translation 1.65 V - 1.95 V | 3.0 V - 3.6 V               |                                                            |                                               0.5 |              |
| Timing skew between                        | tsk | 1.1 V - 1.3 V                  | 3.0 V - 3.6 V               |                                                            |                                               3.5 |              |
| any two switching                          | tsk | 1.1 V - 1.3 V                  | 1.65 V - 1.95 V             |                                                            |                                               2.5 |              |
| outputs within the same                    | tsk | 4.5 V - 5.5 V                  | 3.0 V - 3.6 V               |                                                            |                                               0.2 | ns           |
| device                                     | tsk |                                |                             |                                                            |                                                   | 0.5          |
| - Output skew                              | tsk | 4.5 V - 5.5 V                  | 1.65 V - 1.95 V             |                                                            |                                                 2 |              |
| - Output skew                              | tsk | Down Translation 4.5 V - 5.5 V | 1.1 V - 1.3 V               |                                                            |                                               0.5 |              |
| - Output skew                              | tsk | 3.0 V - 3.6 V                  | 1.65 V - 1.95 V             |                                                            |                                                   |              |
| - Output skew                              | tsk | 3.0 V - 3.6 V 1.65 V - 1.95 V  | 1.1 V - 1.3 V 1.1 V - 1.3 V |                                                            |                                                 2 | 2            |

<!-- image -->

## 6.7 Switching Characteristics, VCCA = 1.2 ± 0.1 V

See Figure 7-1 and Table 7-1 for test circuit and loading. See Figure 7-2, Figure 7-3, and Figure 7-4 for measurement waveforms.

|     | Test Conditions             |   B-Port Supply Voltage (VCCB) - 1.2 ± 0.1 V - MIN TYP |   B-Port Supply Voltage (VCCB) - 1.2 ± 0.1 V - MAX |   B-Port Supply Voltage (VCCB) - 1.5 - MIN TYP |   B-Port Supply Voltage (VCCB) - ± 0.1 V - MAX |   B-Port Supply Voltage (VCCB) - ± 0.1 V - 1.8 MIN TYP |   B-Port Supply Voltage (VCCB) - 0.15 V - MAX |   B-Port Supply Voltage (VCCB) - 0.15 V - 2.5 MIN TYP |   B-Port Supply Voltage (VCCB) - 3.3 - MAX |   B-Port Supply Voltage (VCCB) - 3.3 - MIN TYP |   B-Port Supply Voltage (VCCB) - ± 0.3 V 5.0 - MAX |   B-Port Supply Voltage (VCCB) - ± 0.5 V - MIN TYP |   B-Port Supply Voltage (VCCB) - ± 0.5 V - MAX |    |
|-----|-----------------------------|--------------------------------------------------------|----------------------------------------------------|------------------------------------------------|------------------------------------------------|--------------------------------------------------------|-----------------------------------------------|-------------------------------------------------------|--------------------------------------------|------------------------------------------------|----------------------------------------------------|----------------------------------------------------|------------------------------------------------|----|
| A   | B -40°C to 85°C             |                                                      1 |                                                 84 |                                              1 |                                             40 |                                                      1 |                                            35 |                                                     1 |                                         32 |                                              1 |                                                 33 |                                                  1 |                                             47 |    |
| A   | Propagation -40°C to 125°C  |                                                      1 |                                                 54 |                                              1 |                                             36 |                                                      1 |                                            32 |                                                     1 |                                         29 |                                              1 |                                                 29 |                                                  1 |                                             33 |    |
|     | tpd delay B A -40°C to 85°C |                                                      1 |                                                 84 |                                              1 |                                             70 |                                                      1 |                                            66 |                                                     1 |                                         59 |                                              1 |                                                 56 |                                                  1 |                                             57 | ns |
|     | -40°C to 125°C              |                                                      1 |                                                 54 |                                              1 |                                             46 |                                                      1 |                                            43 |                                                     1 |                                         37 |                                              1 |                                                 36 |                                                  1 |                                             35 | ns |
| DIR | A -40°C to 85°C             |                                                      6 |                                                 84 |                                              6 |                                             63 |                                                      6 |                                            63 |                                                     6 |                                         63 |                                              6 |                                                 63 |                                                  6 |                                             63 |    |
| DIR | Disable time -40°C to 125°C |                                                      8 |                                                 52 |                                              8 |                                             52 |                                                      8 |                                            52 |                                                     8 |                                         52 |                                              8 |                                                 52 |                                                  8 |                                             52 |    |
| B   | tdis DIR -40°C to 85°C      |                                                     13 |                                                 95 |                                             10 |                                             56 |                                                      9 |                                            50 |                                                     7 |                                         63 |                                              6 |                                                 63 |                                                  6 |                                             42 | ns |
| B   | -40°C to 125°C              |                                                     19 |                                                 82 |                                             16 |                                             57 |                                                     15 |                                            52 |                                                    12 |                                         44 |                                             12 |                                                 43 |                                                 10 |                                             42 | ns |
| DIR | A -40°C to 85°C             |                                                     24 |                                                158 |                                             19 |                                            117 |                                                     17 |                                           106 |                                                    15 |                                         93 |                                             15 |                                                 91 |                                                 14 |                                             92 |    |
| DIR | Enable time -40°C to 125°C  |                                                     31 |                                                131 |                                             27 |                                             98 |                                                     25 |                                            88 |                                                    21 |                                         77 |                                             20 |                                                 74 |                                                 19 |                                             72 |    |
| B   | ten DIR -40°C to 85°C       |                                                     16 |                                                126 |                                             14 |                                             97 |                                                     13 |                                            93 |                                                    12 |                                         90 |                                             12 |                                                 91 |                                                 12 |                                            105 | ns |
| B   | -40°C to 125°C              |                                                     20 |                                                102 |                                             18 |                                             83 |                                                     17 |                                            78 |                                                    16 |                                         73 |                                             16 |                                                 72 |                                                 15 |                                             75 | ns |

<!-- image -->

## 6.8 Switching Characteristics, VCCA = 1.5 ± 0.1 V

See Figure 7-1 and Table 7-1 for test circuit and loading. See Figure 7-2, Figure 7-3, and Figure 7-4 for measurement waveforms.

|     | Test Conditions             |   B-Port Supply Voltage (VCCB) - 1.2 ± 0.1 V - MIN TYP |   B-Port Supply Voltage (VCCB) - 1.2 ± 0.1 V - MAX |   B-Port Supply Voltage (VCCB) - 1.5 MIN TYP |   B-Port Supply Voltage (VCCB) - 0.1 V - MAX |   B-Port Supply Voltage (VCCB) - 0.1 V - 1.8 MIN TYP |   B-Port Supply Voltage (VCCB) - 0.15 V - MAX |   B-Port Supply Voltage (VCCB) - 0.15 V - 2.5 MIN TYP |   B-Port Supply Voltage (VCCB) - 0.2 V - MAX |   B-Port Supply Voltage (VCCB) - 0.2 V - MIN TYP |   B-Port Supply Voltage (VCCB) - 3.3 ± 0.3 V 5.0 - MAX |   B-Port Supply Voltage (VCCB) - ± 0.5 V - MIN TYP |   B-Port Supply Voltage (VCCB) - ± 0.5 V - MAX |    |
|-----|-----------------------------|--------------------------------------------------------|----------------------------------------------------|----------------------------------------------|----------------------------------------------|------------------------------------------------------|-----------------------------------------------|-------------------------------------------------------|----------------------------------------------|--------------------------------------------------|--------------------------------------------------------|----------------------------------------------------|------------------------------------------------|----|
| A   | B -40°C to 85°C             |                                                      1 |                                                 70 |                                            1 |                                           29 |                                                    1 |                                            24 |                                                     1 |                                           20 |                                                1 |                                                     19 |                                                  1 |                                             19 |    |
| A   | Propagation -40°C to 125°C  |                                                      1 |                                                 46 |                                            1 |                                           29 |                                                    1 |                                            24 |                                                     1 |                                           21 |                                                1 |                                                     19 |                                                  1 |                                             20 |    |
|     | tpd delay B A -40°C to 85°C |                                                      1 |                                                 39 |                                            1 |                                           29 |                                                    1 |                                            26 |                                                     1 |                                           23 |                                                1 |                                                     21 |                                                  1 |                                             21 | ns |
|     | -40°C to 125°C              |                                                      1 |                                                 36 |                                            1 |                                           29 |                                                    1 |                                            26 |                                                     1 |                                           23 |                                                1 |                                                     21 |                                                  1 |                                             21 | ns |
| DIR | A -40°C to 85°C             |                                                      3 |                                                 29 |                                            3 |                                           29 |                                                    3 |                                            29 |                                                     3 |                                           29 |                                                3 |                                                     29 |                                                  3 |                                             29 |    |
| DIR | Disable time -40°C to 125°C |                                                      5 |                                                 29 |                                            5 |                                           29 |                                                    5 |                                            29 |                                                     5 |                                           29 |                                                5 |                                                     29 |                                                  5 |                                             29 |    |
| B   | tdis DIR -40°C to 85°C      |                                                     11 |                                                 78 |                                            8 |                                           45 |                                                    7 |                                            38 |                                                     5 |                                           31 |                                                5 |                                                     30 |                                                  4 |                                             28 | ns |
| B   | -40°C to 125°C              |                                                     17 |                                                 70 |                                           14 |                                           46 |                                                   11 |                                            40 |                                                    10 |                                           32 |                                                9 |                                                     31 |                                                  8 |                                             29 | ns |
| DIR | A -40°C to 85°C             |                                                     19 |                                                113 |                                           15 |                                           69 |                                                   13 |                                            59 |                                                    11 |                                           49 |                                               11 |                                                     46 |                                                  9 |                                             44 |    |
| DIR | Enable time -40°C to 125°C  |                                                     27 |                                                101 |                                           23 |                                           70 |                                                   21 |                                            61 |                                                    18 |                                           51 |                                               17 |                                                     48 |                                                 15 |                                             45 |    |
| B   | ten DIR -40°C to 85°C       |                                                     12 |                                                 91 |                                           10 |                                           53 |                                                    9 |                                            48 |                                                     8 |                                           43 |                                                8 |                                                     41 |                                                  7 |                                             41 | ns |
| B   | -40°C to 125°C              |                                                     16 |                                                 71 |                                           14 |                                           54 |                                                   13 |                                            49 |                                                    12 |                                           44 |                                               12 |                                                     42 |                                                 11 |                                             42 | ns |

<!-- image -->

## 6.9 Switching Characteristics, VCCA = 1.8 ± 0.15 V

See Figure 7-1 and Table 7-1 for test circuit and loading. See Figure 7-2, Figure 7-3, and Figure 7-4 for measurement waveforms.

|     | Test Conditions             |   B-Port Supply Voltage (VCCB) - 1.2 ± 0.1 V - MIN TYP |   B-Port Supply Voltage (VCCB) - 1.2 ± 0.1 V - MAX |   B-Port Supply Voltage (VCCB) - 1.5 MIN TYP |   B-Port Supply Voltage (VCCB) - 0.1 V - MAX |   B-Port Supply Voltage (VCCB) - 0.1 V - 1.8 MIN TYP |   B-Port Supply Voltage (VCCB) - ± 0.15 V - MAX |   B-Port Supply Voltage (VCCB) - ± 0.15 V - 2.5 MIN TYP |   B-Port Supply Voltage (VCCB) - 0.2 V - MAX |   B-Port Supply Voltage (VCCB) - 0.2 V - MIN TYP |   B-Port Supply Voltage (VCCB) - 3.3 ± 0.3 V 5.0 - MAX |   B-Port Supply Voltage (VCCB) - ± 0.5 V - MIN TYP |   B-Port Supply Voltage (VCCB) - ± 0.5 V - MAX |    |
|-----|-----------------------------|--------------------------------------------------------|----------------------------------------------------|----------------------------------------------|----------------------------------------------|------------------------------------------------------|-------------------------------------------------|---------------------------------------------------------|----------------------------------------------|--------------------------------------------------|--------------------------------------------------------|----------------------------------------------------|------------------------------------------------|----|
| A   | B -40°C to 85°C             |                                                      1 |                                                 66 |                                            1 |                                           26 |                                                    1 |                                              21 |                                                       1 |                                           17 |                                                1 |                                                     16 |                                                  1 |                                             15 |    |
| A   | Propagation -40°C to 125°C  |                                                      1 |                                                 43 |                                            1 |                                           27 |                                                    1 |                                              22 |                                                       1 |                                           18 |                                                1 |                                                     17 |                                                  1 |                                             16 |    |
|     | tpd delay B A -40°C to 85°C |                                                      1 |                                                 35 |                                            1 |                                           24 |                                                    1 |                                              21 |                                                       1 |                                           18 |                                                1 |                                                     17 |                                                  1 |                                             17 | ns |
|     | -40°C to 125°C              |                                                      1 |                                                 32 |                                            1 |                                           24 |                                                    1 |                                              22 |                                                       1 |                                           19 |                                                1 |                                                     18 |                                                  1 |                                             17 | ns |
| DIR | A -40°C to 85°C             |                                                      2 |                                                 22 |                                            2 |                                           22 |                                                    2 |                                              23 |                                                       2 |                                           23 |                                                2 |                                                     22 |                                                  2 |                                             22 |    |
| DIR | Disable time -40°C to 125°C |                                                      4 |                                                 23 |                                            4 |                                           31 |                                                    4 |                                              23 |                                                       4 |                                           23 |                                                4 |                                                     23 |                                                  4 |                                             23 |    |
| B   | tdis DIR -40°C to 85°C      |                                                      9 |                                                 73 |                                            7 |                                           40 |                                                    6 |                                              34 |                                                       4 |                                           27 |                                                4 |                                                     25 |                                                  3 |                                             23 | ns |
| B   | -40°C to 125°C              |                                                     15 |                                                 64 |                                           13 |                                           42 |                                                   11 |                                              36 |                                                       6 |                                           28 |                                                8 |                                                     27 |                                                  6 |                                             25 | ns |
| DIR | A -40°C to 85°C             |                                                     17 |                                                103 |                                           13 |                                           59 |                                                   12 |                                              50 |                                                       9 |                                           40 |                                                9 |                                                     38 |                                                  7 |                                             35 |    |
| DIR | Enable time -40°C to 125°C  |                                                     23 |                                                 90 |                                           21 |                                           61 |                                                   19 |                                              53 |                                                      16 |                                           43 |                                               12 |                                                     39 |                                                 12 |                                             37 |    |
| B   | ten DIR -40°C to 85°C       |                                                     11 |                                                 80 |                                            9 |                                           44 |                                                    8 |                                              39 |                                                       7 |                                           34 |                                                6 |                                                     33 |                                                  6 |                                             32 | ns |
| B   | -40°C to 125°C              |                                                     14 |                                                 61 |                                           12 |                                           45 |                                                   11 |                                              40 |                                                      10 |                                           36 |                                               10 |                                                     34 |                                                  9 |                                             35 | ns |

<!-- image -->

## 6.10 Switching Characteristics, VCCA = 2.5 ± 0.2 V

See Figure 7-1 and Table 7-1 for test circuit and loading. See Figure 7-2, Figure 7-3, and Figure 7-4 for measurement waveforms.

|     |     | Test Conditions             |   B-Port Supply Voltage (VCCB) - 1.2 ± 0.1 V - MIN TYP |   B-Port Supply Voltage (VCCB) - 1.2 ± 0.1 V - MAX |   B-Port Supply Voltage (VCCB) - 1.5 ± MIN TYP |   B-Port Supply Voltage (VCCB) - 0.1 V - MAX |   B-Port Supply Voltage (VCCB) - 0.1 V - 1.8 MIN TYP |   B-Port Supply Voltage (VCCB) - ± 0.15 V - MAX |   B-Port Supply Voltage (VCCB) - ± 0.15 V - 2.5 MIN TYP |   B-Port Supply Voltage (VCCB) - 0.2 V - MAX |   B-Port Supply Voltage (VCCB) - 0.2 V - MIN TYP |   B-Port Supply Voltage (VCCB) - 3.3 ± 0.3 V 5.0 - MAX |   B-Port Supply Voltage (VCCB) - ± 0.5 V - MIN TYP |   B-Port Supply Voltage (VCCB) - ± 0.5 V - MAX |    |
|-----|-----|-----------------------------|--------------------------------------------------------|----------------------------------------------------|------------------------------------------------|----------------------------------------------|------------------------------------------------------|-------------------------------------------------|---------------------------------------------------------|----------------------------------------------|--------------------------------------------------|--------------------------------------------------------|----------------------------------------------------|------------------------------------------------|----|
|     | A   | B -40°C to 85°C             |                                                      1 |                                                 59 |                                              1 |                                           23 |                                                    1 |                                              19 |                                                       1 |                                           15 |                                                1 |                                                     13 |                                                  1 |                                             12 |    |
|     | A   | Propagation -40°C to 125°C  |                                                      1 |                                                 38 |                                              1 |                                           23 |                                                    1 |                                              19 |                                                       1 |                                           15 |                                                1 |                                                     14 |                                                  1 |                                             13 |    |
|     |     | tpd delay B A -40°C to 85°C |                                                      1 |                                                 32 |                                              1 |                                           20 |                                                    1 |                                              17 |                                                       1 |                                           15 |                                                1 |                                                     14 |                                                  1 |                                             13 | ns |
|     |     | -40°C to 125°C              |                                                      1 |                                                 29 |                                              1 |                                           21 |                                                    1 |                                              18 |                                                       1 |                                           15 |                                                1 |                                                     14 |                                                  1 |                                             14 | ns |
|     | DIR | A -40°C to 85°C             |                                                      1 |                                                 16 |                                              1 |                                           23 |                                                    1 |                                              16 |                                                       1 |                                           16 |                                                1 |                                                     20 |                                                  1 |                                             16 |    |
|     | DIR | Disable time -40°C to 125°C |                                                      2 |                                                 16 |                                              2 |                                           16 |                                                    2 |                                              16 |                                                       2 |                                           25 |                                                2 |                                                     16 |                                                  2 |                                             16 |    |
|     | B   | tdis DIR -40°C to 85°C      |                                                      8 |                                                 63 |                                              6 |                                           35 |                                                    5 |                                              29 |                                                       3 |                                           23 |                                                3 |                                                     22 |                                                  2 |                                             19 | ns |
|     | B   | -40°C to 125°C              |                                                     13 |                                                 56 |                                             10 |                                           37 |                                                   10 |                                              31 |                                                       8 |                                           25 |                                                7 |                                                     23 |                                                  5 |                                             20 | ns |
| ten | DIR | A -40°C to 85°C             |                                                     14 |                                                 91 |                                             11 |                                           49 |                                                   10 |                                              41 |                                                       8 |                                           33 |                                                7 |                                                     30 |                                                  6 |                                             27 |    |
| ten | DIR | Enable time -40°C to 125°C  |                                                     21 |                                                 76 |                                             18 |                                           51 |                                                   16 |                                              44 |                                                      14 |                                           35 |                                               13 |                                                     32 |                                                 10 |                                             29 |    |
| ten | B   | DIR -40°C to 85°C           |                                                      8 |                                                 67 |                                              6 |                                           33 |                                                    5 |                                              33 |                                                       4 |                                           25 |                                                4 |                                                     24 |                                                  4 |                                             23 | ns |
| ten | B   | -40°C to 125°C              |                                                     11 |                                                 49 |                                              9 |                                           34 |                                                    8 |                                              30 |                                                       7 |                                           27 |                                                7 |                                                     27 |                                                  6 |                                             24 | ns |

<!-- image -->

## 6.11 Switching Characteristics, VCCA = 3.3 ± 0.3 V

See Figure 7-1 and Table 7-1 for test circuit and loading. See Figure 7-2, Figure 7-3, and Figure 7-4 for measurement waveforms.

|     | Test Conditions             |   B-Port Supply Voltage (VCCB) - 1.2 ± 0.1 V - MIN TYP |   B-Port Supply Voltage (VCCB) - 1.2 ± 0.1 V - MAX |   B-Port Supply Voltage (VCCB) - 1.5 ± MIN TYP |   B-Port Supply Voltage (VCCB) - 0.1 V - MAX |   B-Port Supply Voltage (VCCB) - 0.1 V - 1.8 MIN TYP |   B-Port Supply Voltage (VCCB) - ± 0.15 V - MAX |   B-Port Supply Voltage (VCCB) - ± 0.15 V - 2.5 MIN TYP |   B-Port Supply Voltage (VCCB) - 0.2 V - MAX |   B-Port Supply Voltage (VCCB) - 0.2 V - MIN TYP |   B-Port Supply Voltage (VCCB) - 3.3 ± 0.3 V 5.0 - MAX |   B-Port Supply Voltage (VCCB) - ± 0.5 V - MIN TYP |   B-Port Supply Voltage (VCCB) - ± 0.5 V - MAX |    |
|-----|-----------------------------|--------------------------------------------------------|----------------------------------------------------|------------------------------------------------|----------------------------------------------|------------------------------------------------------|-------------------------------------------------|---------------------------------------------------------|----------------------------------------------|--------------------------------------------------|--------------------------------------------------------|----------------------------------------------------|------------------------------------------------|----|
| A   | B -40°C to 85°C             |                                                      1 |                                                 57 |                                              1 |                                           21 |                                                    1 |                                              17 |                                                       1 |                                           14 |                                                1 |                                                     12 |                                                  1 |                                             11 |    |
| A   | Propagation -40°C to 125°C  |                                                      1 |                                                 36 |                                              1 |                                           22 |                                                    1 |                                              18 |                                                       1 |                                           14 |                                                1 |                                                     13 |                                                  1 |                                             12 |    |
|     | tpd delay B A -40°C to 85°C |                                                      1 |                                                 33 |                                              1 |                                           19 |                                                    1 |                                              16 |                                                       1 |                                           13 |                                                1 |                                                     12 |                                                  1 |                                             12 | ns |
|     | -40°C to 125°C              |                                                      1 |                                                 29 |                                              1 |                                           19 |                                                    1 |                                              17 |                                                       1 |                                           14 |                                                1 |                                                     13 |                                                  1 |                                             12 | ns |
| DIR | A -40°C to 85°C             |                                                      1 |                                                 14 |                                              1 |                                           14 |                                                    1 |                                              14 |                                                       1 |                                           14 |                                                1 |                                                     20 |                                                  1 |                                             14 |    |
| DIR | Disable time -40°C to 125°C |                                                      1 |                                                 34 |                                              1 |                                           15 |                                                    1 |                                              15 |                                                       1 |                                           15 |                                                1 |                                                     15 |                                                  1 |                                             17 |    |
| B   | tdis DIR -40°C to 85°C      |                                                      7 |                                                 59 |                                              5 |                                           32 |                                                    5 |                                              27 |                                                       3 |                                           21 |                                                3 |                                                     20 |                                                  2 |                                             18 | ns |
| B   | -40°C to 125°C              |                                                     12 |                                                 52 |                                              9 |                                           33 |                                                    9 |                                              29 |                                                       7 |                                           23 |                                                7 |                                                     22 |                                                  5 |                                             19 | ns |
| DIR | A -40°C to 85°C             |                                                     13 |                                                 86 |                                             10 |                                           44 |                                                    9 |                                              37 |                                                       7 |                                           30 |                                                7 |                                                     28 |                                                  5 |                                             25 |    |
| DIR | Enable time -40°C to 125°C  |                                                     19 |                                                 71 |                                             16 |                                           46 |                                                   14 |                                              39 |                                                      12 |                                           32 |                                               12 |                                                     29 |                                                 10 |                                             26 |    |
| B   | ten DIR -40°C to 85°C       |                                                      8 |                                                 64 |                                              6 |                                           30 |                                                    5 |                                              27 |                                                       4 |                                           23 |                                                4 |                                                     22 |                                                  3 |                                             22 | ns |
| B   | -40°C to 125°C              |                                                     10 |                                                 46 |                                              9 |                                           31 |                                                    8 |                                              28 |                                                       7 |                                           24 |                                                6 |                                                     23 |                                                  6 |                                             22 | ns |

<!-- image -->

## 6.12 Switching Characteristics, VCCA = 5.0 ± 0.5 V

See Figure 7-1 and Table 7-1 for test circuit and loading. See Figure 7-2, Figure 7-3, and Figure 7-4 for measurement waveforms.

|     | Test - Conditions           |   B-Port Supply Voltage (VCCB) - 1.2 ± 0.1 V - MIN TYP |   B-Port Supply Voltage (VCCB) - 1.2 ± 0.1 V - MAX |   B-Port Supply Voltage (VCCB) - 1.5 MIN TYP |   B-Port Supply Voltage (VCCB) - ± 0.1 V - MAX |   B-Port Supply Voltage (VCCB) - ± 0.1 V - 1.8 MIN TYP |   B-Port Supply Voltage (VCCB) - 0.15 V - MAX |   B-Port Supply Voltage (VCCB) - 0.15 V - 2.5 MIN TYP |   B-Port Supply Voltage (VCCB) - 0.2 V - MAX |   B-Port Supply Voltage (VCCB) - 0.2 V - MIN TYP |   B-Port Supply Voltage (VCCB) - 3.3 ± 0.3 V 5.0 - MAX |   B-Port Supply Voltage (VCCB) - ± 0.5 V - MIN TYP |   B-Port Supply Voltage (VCCB) - ± 0.5 V - MAX |    |
|-----|-----------------------------|--------------------------------------------------------|----------------------------------------------------|----------------------------------------------|------------------------------------------------|--------------------------------------------------------|-----------------------------------------------|-------------------------------------------------------|----------------------------------------------|--------------------------------------------------|--------------------------------------------------------|----------------------------------------------------|------------------------------------------------|----|
| A   | B -40°C to 85°C             |                                                      1 |                                                 57 |                                            1 |                                             21 |                                                      1 |                                            17 |                                                     1 |                                           13 |                                                1 |                                                     12 |                                                  1 |                                             11 |    |
| A   | Propagation -40°C to 125°C  |                                                      1 |                                                 36 |                                            1 |                                             21 |                                                      1 |                                            17 |                                                     1 |                                           14 |                                                1 |                                                     12 |                                                  1 |                                             11 |    |
|     | tpd delay B A -40°C to 85°C |                                                      1 |                                                 47 |                                            1 |                                             19 |                                                      1 |                                            15 |                                                     1 |                                           12 |                                                1 |                                                     11 |                                                  1 |                                             11 | ns |
|     | -40°C to 125°C              |                                                      1 |                                                 33 |                                            1 |                                             20 |                                                      1 |                                            16 |                                                     1 |                                           13 |                                                1 |                                                     12 |                                                  1 |                                             11 | ns |
| DIR | A -40°C to 85°C             |                                                      1 |                                                 12 |                                            1 |                                             12 |                                                      1 |                                            21 |                                                     1 |                                           12 |                                                1 |                                                     15 |                                                  1 |                                             12 |    |
| DIR | Disable time -40°C to 125°C |                                                      1 |                                                 12 |                                            1 |                                             12 |                                                      1 |                                            20 |                                                     1 |                                           12 |                                                1 |                                                     12 |                                                  1 |                                             12 |    |
| B   | tdis DIR -40°C to 85°C      |                                                      1 |                                                 57 |                                            1 |                                             30 |                                                      4 |                                            25 |                                                     3 |                                           20 |                                                3 |                                                     19 |                                                  2 |                                             17 | ns |
| B   | -40°C to 125°C              |                                                     11 |                                                 50 |                                            9 |                                             31 |                                                      8 |                                            27 |                                                     6 |                                           21 |                                                6 |                                                     20 |                                                  4 |                                             18 | ns |
| DIR | A -40°C to 85°C             |                                                      8 |                                                 98 |                                            6 |                                             42 |                                                      8 |                                            34 |                                                     7 |                                           27 |                                                7 |                                                     25 |                                                  5 |                                             23 |    |
| DIR | Enable time -40°C to 125°C  |                                                     18 |                                                 73 |                                           15 |                                             44 |                                                     13 |                                            36 |                                                    11 |                                           29 |                                               11 |                                                     27 |                                                  9 |                                             24 |    |
| B   | ten DIR -40°C to 85°C       |                                                      6 |                                                 62 |                                            4 |                                             28 |                                                      3 |                                            24 |                                                     3 |                                           20 |                                                2 |                                                     19 |                                                  2 |                                             18 | ns |
| B   | -40°C to 125°C              |                                                      9 |                                                 43 |                                            7 |                                             28 |                                                      6 |                                            25 |                                                     5 |                                           21 |                                                4 |                                                     20 |                                                  4 |                                             19 | ns |

<!-- image -->

## 6.13 Operating Characteristics

## TA = 25℃ (1)

| PARAMETER   | PARAMETER       | TEST CONDITIONS                                   |   SUPPLY VOLTAGE (VCCB = VCCA) - 1.2 ± 0.1V - TYP |   SUPPLY VOLTAGE (VCCB = VCCA) - 1.5 ± 0.1V - TYP |   SUPPLY VOLTAGE (VCCB = VCCA) - 1.8 ± 0.15V - TYP |   SUPPLY VOLTAGE (VCCB = VCCA) - 2.5 ± 0.2V - TYP |   SUPPLY VOLTAGE (VCCB = VCCA) - 3.3 ± 0.3V - TYP |   SUPPLY VOLTAGE (VCCB = VCCA) - UNIT 5.0 ± 0.5V - TYP |    |
|-------------|-----------------|---------------------------------------------------|---------------------------------------------------|---------------------------------------------------|----------------------------------------------------|---------------------------------------------------|---------------------------------------------------|--------------------------------------------------------|----|
|             | A to B          | A Port                                            |                                                 3 |                                                 3 |                                                  3 |                                               3.5 |                                               3.5 |                                                    4.2 | pF |
|             | CpdA (2) B to A | CL = 0, RL = Open f = 10 MHz trise = tfall = 1 ns |                                                17 |                                                17 |                                                 17 |                                                18 |                                                20 |                                                     22 | pF |
|             | A to B          | B Port                                            |                                                17 |                                                17 |                                                 17 |                                                18 |                                                20 |                                                     22 | pF |
|             | CpdB (3) B to A | CL = 0, RL = Open f = 10 MHz trise = tfall = 1 ns |                                                 3 |                                                 3 |                                                  3 |                                               3.5 |                                               3.5 |                                                    4.2 | pF |

(1) For additional information about how power dissipation capacitance affects power consumption, see the CMOS Power Consumption and Cpd Calculation application report.

(2) A-Port power dissipation capacitance per transceiver.

(3) B-Port power dissipation capacitance per transceiver.

<!-- image -->

## 6.14 Typical Characteristics

<!-- image -->

<!-- image -->

## 7 Parameter Measurement Information

## 7.1 Load Circuit and Voltage Waveforms

Unless otherwise noted, all input pulses are supplied by generators having the following characteristics:

- f = 1 MHz
- ZO = 50 Ω
- Δt/ΔV ≤ 1 ns/V
- A. CL includes probe and jig capacitance.

<!-- image -->

Figure 7-1. Load Circuit

Table 7-1. Load Circuit Conditions

| Parameter   | Parameter                 | VCCO           | RL   | CL    | S1       | VTP    |
|-------------|---------------------------|----------------|------|-------|----------|--------|
| tpd         | Propagation (delay) time  | 1.1 V - 5.5 V  | 2 kΩ | 15 pF | Open     | N/A    |
| ten, tdis   | Enable time, disable time | 1.1 V - 1.6 V  | 2 kΩ | 15 pF | 2 × VCCO | 0.1 V  |
| ten, tdis   |                           | 1.65 V - 2.7 V | 2 kΩ | 15 pF | 2 × VCCO | 0.15 V |
| ten, tdis   |                           | 3.0 V - 5.5 V  | 2 kΩ | 15 pF | 2 × VCCO | 0.3 V  |
| ten, tdis   | Enable time, disable      | 1.1 V - 1.6 V  | 2 kΩ | 15 pF | GND      | 0.1 V  |
| ten, tdis   | time                      | 1.65 V - 2.7 V | 2 kΩ | 15 pF | GND      | 0.15 V |
| ten, tdis   |                           | 3.0 V - 5.5 V  | 2 kΩ | 15 pF | GND      | 0.3 V  |

<!-- image -->

1. VCCI is the supply pin associated with the input port.
2. VOH and VOL are typical output voltage levels that occur with specified RL, CL, and S1.
1. VCCI is the supply pin associated with the input port.
2. VOH and VOL are typical output voltage levels that occur with specified RL, CL, and S1.

Figure 7-2. Propagation Delay

<!-- image -->

Figure 7-3. Input Transition Rise and Fall Rate

<!-- image -->

<!-- image -->

1. Illustrative purposes only. Enable time is a calculation as described in Enable Times..
2. Output waveform on the condition that input is driven to a valid Logic low.
3. Output waveform on the condition that input is driven to a valid Logic high.
4. VCCI is the supply pin associated with the input port.
5. VCCO is the supply pin associated with the output port.
6. VOH and VOL are typical output voltage levels with specified RL, CL, and S1.

Figure 7-4. Enable Time And Disable Time

<!-- image -->

## 8 Detailed Description

## 8.1 Overview

The SN74LXC2T45 is a 2-bit translating transceiver that uses two individually configurable power-supply rails. The device is operational with both VCCA and VCCB supplies as low as 1.1 V and as high as 5.5 V. Additionally, the device can be operated with VCCA = VCCB. The A port is designed to track VCCA, and the B port is designed to track VCCB.

The SN74LXC2T45 device is designed for asynchronous communication between two data buses, and transmits data from the A bus to the B bus or from the B bus to the A bus based on the logic level of the direction-control input (DIR). The control pin of the SN74LXC2T45 (DIR) are referenced to VCCA. The input circuitry on both A and B ports is always active and must have a logic HIGH or LOW level applied to prevent excess ICC and ICCZ.

This device is fully specified for partial-power-down applications using the Ioff current. The Ioff protection circuitry ensures that no excessive current is drawn from or sourced into an input, output, or I/O while the device is powered down.

The VCC isolation or VCC disconnect feature ensures that if either VCC is less than 100 mV or disconnected with the complementary supply within the recommended operating conditions, both I/O ports are weakly pulled-down and then set to the high-impedance state by disabling their outputs while the supply current is maintained. The Ioff-float circuitry ensures that no excessive current is drawn from or sourced into an input, output, or I/O while the supply is floating.

Glitch-free power supply sequencing allows either supply rail to be powered on or off in any order while providing robust power sequencing performance.

## 8.2 Functional Block Diagram

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 8.3 Feature Description

## 8.3.1 CMOS Schmitt-Trigger Inputs with Integrated Pulldowns

Standard CMOS inputs are high impedance and are typically modeled as a resistor in parallel with the input capacitance given in the Electrical Characteristics. The worst case resistance is calculated with the maximum input voltage, given in the Absolute Maximum Ratings, and the maximum input leakage current, given in the Electrical Characteristics, using ohm's law (R = V ÷ I).

The Schmitt-trigger input architecture provides hysteresis as defined by ΔVT in the Electrical Characteristics, which makes this device extremely tolerant to slow or noisy inputs. Driving the inputs slowly will increase dynamic current consumption of the device. For additional information regarding Schmitt-trigger inputs, see Understanding Schmitt Triggers.

## 8.3.1.1 I/O's with Integrated Dynamic Pull-Down Resistors

Input circuits of the data I/O's are always active even when the device is disabled. It is recommended to keep a valid voltage level at the I/O's to avoid high current consumption. To help avoid floating inputs on the I/O's during disabling, this device has 100-kΩ typical integrated weak dynamic pull-downs on all data I/O's. When the device is disabled, the dynamic pull-downs are activated for only a short period of time to help drive and keep low any floating inputs before the device I/O's become high impedance. If the I/O lines are to be floated after the device is disabled, then it is recommended to keep them at a valid input voltage level using external pull-downs. This feature is ideal for loads of 30 pF or less. If greater capactive loading is present then external pull-downs are recommended. If an external pull-up is required, it should be no larger than 15 kΩ to avoid contention with the 100 kΩ internal pull-down.

## 8.3.1.2 Control Inputs with Integrated Static Pull-Down Resistors

Similar to the data I/O's, floating control inputs can cause high current consumption. To help avoid this concern, this device has integrated weak static pull-downs of 5 MΩ typical on the control input (DIR). These pull-downs are always present. For example, if the DIR pin is left floating, then the B port will be configured as an input and the A port configured as an output.

## 8.3.2 Balanced High-Drive CMOS Push-Pull Outputs

A balanced output allows the device to sink and source similar currents. The high drive capability of this device creates fast edges into light loads so routing and load conditions should be considered to prevent ringing. Additionally, the outputs of this device are capable of driving larger currents than the device can sustain without being damaged. The electrical and thermal limits defined in the Absolute Maximum Ratings must be followed at all times.

## 9 Partial Power Down (Ioff)

The inputs and outputs for this device enter a high-impedance state when the device is powered down, inhibiting current backflow into the device. The maximum leakage into or out of any input or output pin on the device is specified by Ioff in the Electrical Characteristics.

## 10 VCC Isolation and VCC Disconnect (Ioff-float)

This device has I/O's with Integrated Pull-Down Resistors. The I/O's will get pulled down and then enter a high-impedance state when either supply is &lt; 100 mV or left floating (disconnected), while the other supply is still connected to the device. It is recommended that the I/O's for this device are not driven and kept at a logic low state prior to floating (disconnecting) either supply.

The maximum supply current is specified by ICCx, while VCCx is floating, in the Electrical Characterstics. The maximum leakage into or out of any input or output pin on the device is specified by Ioff(float) in the Electrical Characteristics.

<!-- image -->

Figure 10-1. VCC Disconnect Feature

<!-- image -->

## 11 Over-Voltage Tolerant Inputs

Input signals to this device can be driven above the supply voltage so long as they remain below the maximum input voltage value specified in the Recommended Operating Conditions.

## 12 Glitch-Free Power Supply Sequencing

Either supply rail may be powered on or off in any order without producing a glitch on the I/Os (that is, where the output erroneously transitions to VCC when it should be held low or vice versa). Glitches of this nature can be misinterpreted by a peripheral as a valid data bit, which could trigger a false device reset of the peripheral, a false device configuration of the peripheral, or even a false data initialization by the peripheral.

<!-- image -->

## 13 Negative Clamping Diodes

Figure 13-1 shows how the inputs and outputs to this device have negative clamping diodes.

## CAUTION

Voltages beyond the values specified in the Absolute Maximum Ratings table can cause damage to the device. The input negative-voltage and output voltage ratings may be exceeded if the input and output clamp-current ratings are observed.

Figure 13-1. Electrical Placement of Clamping Diodes for Each Input and Output

<!-- image -->

## 14 Fully Configurable Dual-Rail Design

Both the VCCA and VCCB pins can be supplied at any voltage from 1.1 V to 5.5 V, making the device suitable for translating between any of the voltage nodes (1.2 V, 1.5 V, 1.8 V, 3.3 V, and 5.0 V).

## 15 Supports High-Speed Translation

The SN74LXC2T45 device can support high data-rate applications. The translated signal data rate can be up to 420 Mbps when the signal is translated from 3.3 V to 5.0 V.

## 16 Device Functional Modes

Table 16-1. Function Table

| CONTROL INPUTS (1) - DIR   | PORT STATUS - A PORT   | PORT STATUS - B PORT   | OPERATION       |
|----------------------------|------------------------|------------------------|-----------------|
| L                          | Output (Enabled)       | Input (Hi-Z)           | B data to A bus |
| H                          | Input (Hi-Z)           | Output (Enabled)       | A data to B bus |

(1) Input circuits of the data I/Os are always active and should be kept at a valid logic level.

<!-- image -->

## 17 Application and Implementation

## Note

Information in the following applications sections is not part of the TI component specification, and TI does not warrant its accuracy or completeness. TI's customers are responsible for determining suitability of components for their purposes, as well as validating and testing their design implementation to confirm system functionality.

## 17.1 Application Information

The SN74LXC2T45 device can be used in level-translation applications for interfacing devices or systems operating at different interface voltages with one another. The SN74LXC2T45 device is ideal for use in applications where a push-pull driver is connected to the data I/Os. The maximum data rate can be up to 420 Mbps when device translates a signal from 3.3 V to 5.0 V.

## 17.2 Enable Times

Calculate the enable times for the SN74LXC2T45 using the following formulas:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

In a bidirectional application, these enable times provide the maximum delay time from the time the DIR bit is switched until an output is expected. For example, if the SN74LXC2T45 initially is transmitting from A to B, then the DIR bit is switched; the B port of the device must be disabled (tdis) before presenting it with an input. After the B port has been disabled, an input signal applied to it appears on the corresponding A port after the specified propagation delay (tpd). To avoid bus contention, care should be taken to not apply an input signal prior to the output being disabled (tdis maximum).

## 17.3 Typical Application

Figure 17-1. GPIO Driver Application

<!-- image -->

<!-- image -->

## 17.3.1 Design Requirements

For this design example, use the parameters listed in Table 17-1.

Table 17-1. Design Parameters

| DESIGN PARAMETERS    | EXAMPLE VALUES   |
|----------------------|------------------|
| Input voltage range  | 1.1 V to 5.5 V   |
| Output voltage range | 1.1 V to 5.5 V   |

## 17.3.2 Detailed Design Procedure

To begin the design process, determine the following:

- Input voltage range
- Use the supply voltage of the device that is driving the SN74LXC2T45 device to determine the input voltage range. For a valid logic-high, the value must exceed the positive-going input-threshold voltage (Vt+) of the input port. For a valid logic low the value must be less than the negative-going input-threshold voltage (Vt-) of the input port.
- Output voltage range
- Use the supply voltage of the device that the SN74LXC2T45 device is driving to determine the output voltage range.

## 18 Power Supply Recommendations

Always apply a ground reference to the GND pins first. This device is designed for glitch free power sequencing without any supply sequencing requirements such as ramp order or ramp rate.

This device was designed with various power supply sequencing methods in mind to help prevent unintended triggering of downstream devices, as described in Glitch-Free Power Supply Sequencing.

<!-- image -->

## 19 Layout

## 19.1 Layout Guidelines

To ensure reliability of the device, following common printed-circuit board layout guidelines are recommended:

- Use bypass capacitors on the power supply pins and place them as close to the device as possible. A 0.1 µF capacitor is recommended, but transient performance can be improved by having both 1 µF and 0.1 µF capacitors in parallel as bypass capacitors.
- The high drive capability of this device creates fast edges into light loads. So routing and load conditions should be considered to prevent ringing.

## 19.2 Layout Example

<!-- image -->

## SN74LXC2T45

Figure 19-1. Layout Example-SN74LXC2T45DTT

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 20 Device and Documentation Support

## 20.1 Documentation Support

## 20.1.1 Related Documentation

For related documentation, see the following:

- [Texas Instruments, Understanding Schmitt Triggers application report](https://www.ti.com/lit/pdf/SCEA046)

## 20.2 Receiving Notification of Documentation Updates

To receive notification of documentation updates, navigate to the device product folder on ti.com. Click on Subscribe to updates to register and receive a weekly digest of any product information that has changed. For change details, review the revision history included in any revised document.

## 20.3 Support Resources

TI E2E™ support forums are an engineer's go-to source for fast, verified answers and design help - straight from the experts. Search existing answers or ask your own question to get the quick design help you need.

Linked content is provided "AS IS" by the respective contributors. They do not constitute TI specifications and do not necessarily reflect TI's views; see TI's Terms of Use.

## 20.4 Trademarks

TI E2E™ is a trademark of Texas Instruments.

All trademarks are the property of their respective owners.

## 20.5 Electrostatic Discharge Caution

<!-- image -->

This integrated circuit can be damaged by ESD. Texas Instruments recommends that all integrated circuits be handled with appropriate precautions. Failure to observe proper handling and installation procedures can cause damage.

ESD damage can range from subtle performance degradation to complete device failure. Precision integrated circuits may be more susceptible to damage because very small parametric changes could cause the device not to meet its published specifications.

## 20.6 Glossary

TI Glossary This glossary lists and explains terms, acronyms, and definitions.

## 21 Mechanical, Packaging, and Orderable Information

The following pages include mechanical, packaging, and orderable information. This information is the most current data available for the designated devices. This data is subject to change without notice and revision of this document. For browser-based versions of this data sheet, refer to the left-hand navigation.

<!-- image -->

www.ti.com

## PACKAGING INFORMATION

| Orderable part number   | Status (1)   | Material type (2)   | Package &#124; Pins   | Package qty &#124; Carrier   | RoHS (3)   | Lead finish/ Ball material (4)   | MSL rating/ Peak reflow (5)   | Op temp (°C)   | Part marking (6)   |
|-------------------------|--------------|---------------------|-----------------------|------------------------------|------------|----------------------------------|-------------------------------|----------------|--------------------|
| SN74LXC2T45DCUR         | Active       | Production          | VSSOP (DCU) &#124; 8  | 3000 &#124; LARGE T&R        | Yes        | SN                               | Level-1-260C-UNLIM            | -40 to 125     |                    |
| SN74LXC2T45DCUR.A       | Active       | Production          | VSSOP (DCU) &#124; 8  | 3000 &#124; LARGE T&R        | Yes        | SN                               | Level-1-260C-UNLIM            | -40 to 125     |                    |
| SN74LXC2T45DTMR         | Active       | Production          | X2SON (DTM) &#124; 8  | 5000 &#124; LARGE T&R        | Yes        | NIPDAUAG                         | Level-1-260C-UNLIM            | -40 to 125     | 1LE                |
| SN74LXC2T45DTMR.A       | Active       | Production          | X2SON (DTM) &#124; 8  | 5000 &#124; LARGE T&R        | Yes        | NIPDAUAG                         | Level-1-260C-UNLIM            | -40 to 125     | 1LE                |
| SN74LXC2T45DTTR         | Active       | Production          | X1SON (DTT) &#124; 8  | 5000 &#124; LARGE T&R        | Yes        | NIPDAUAG                         | Level-1-260C-UNLIM            | -40 to 125     | 1LM                |
| SN74LXC2T45DTTR.A       | Active       | Production          | X1SON (DTT) &#124; 8  | 5000 &#124; LARGE T&R        | Yes        | NIPDAUAG                         | Level-1-260C-UNLIM            | -40 to 125     | 1LM                |

(1) Status: For more details on status, see our product life cycle.

(2) Material type: When designated, preproduction parts are prototypes/experimental devices, and are not yet approved or released for full production. Testing and final process, including without limitation quality assurance, reliability performance testing, and/or process qualification, may not yet be complete, and this item is subject to further changes or possible discontinuation. If available for ordering, purchases will be subject to an additional waiver at checkout, and are intended for early internal evaluation purposes only. These items are sold without warranties of any kind.

(3) RoHS values: Yes, No, RoHS Exempt. See the TI RoHS Statement for additional information and value definition.

(4) Lead finish/Ball material: Parts may have multiple material finish options. Finish options are separated by a vertical ruled line. Lead finish/Ball material values may wrap to two lines if the finish value exceeds the maximum column width.

(5) MSL rating/Peak reflow: The moisture sensitivity level ratings and peak solder (reflow) temperatures. In the event that a part has multiple moisture sensitivity ratings, only the lowest level per JEDEC standards is shown. Refer to the shipping label for the actual reflow temperature that will be used to mount the part to the printed circuit board.

(6) Part marking: There may be an additional marking, which relates to the logo, the lot trace code information, or the environmental category of the part.

Multiple part markings will be inside parentheses. Only one part marking contained in parentheses and separated by a "~" will appear on a part. If a line is indented then it is a continuation of the previous line and the two combined represent the entire part marking for that device.

Important Information and Disclaimer:The information provided on this page represents TI's knowledge and belief as of the date that it is provided. TI bases its knowledge and belief on information provided by third parties, and makes no representation or warranty as to the accuracy of such information. Efforts are underway to better integrate information from third parties. TI has taken and continues to take reasonable steps to provide representative and accurate information but may not have conducted destructive testing or chemical analysis on incoming materials and chemicals. TI and TI suppliers consider certain information to be proprietary, and thus CAS numbers and other limited information may not be available for release.

In no event shall TI's liability arising out of such information exceed the total purchase price of the TI part(s) at issue in this document sold by TI to Customer on an annual basis.

<!-- image -->

INSTRUMENTS

www.ti.com

## PACKAGE OPTION ADDENDUM

9-Nov-2025

## OTHER QUALIFIED VERSIONS OF SN74LXC2T45 :

- Automotive : SN74LXC2T45-Q1

NOTE: Qualified Version Definitions:

- Automotive - Q100 devices qualified for high-reliability automotive applications targeting zero defects

<!-- image -->

ÎNSTRUMENTS

www.ti.com

## PACKAGE MATERIALS INFORMATION

11-Feb-2026

## TAPE AND REEL INFORMATION

<!-- image -->

Reel Width (W1)

## QUADRANT ASSIGNMENTS FOR PIN 1 ORIENTATION IN TAPE

<!-- image -->

## *All dimensions are nominal

| Device          | Package Type   | Package Drawing   |   Pins |   SPQ |   Reel Diameter (mm) |   Reel Width W1 (mm) |   A0 (mm) |   B0 (mm) |   K0 (mm) |   P1 (mm) |   W (mm) | Pin1 Quadrant   |
|-----------------|----------------|-------------------|--------|-------|----------------------|----------------------|-----------|-----------|-----------|-----------|----------|-----------------|
| SN74LXC2T45DCUR | VSSOP          | DCU               |      8 |  3000 |                178.0 |                  9.0 |      2.25 |      3.35 |      1.05 |       4.0 |      8.0 | Q3              |
| SN74LXC2T45DTMR | X2SON          | DTM               |      8 |  5000 |                178.0 |                  8.4 |      0.93 |      1.49 |      0.43 |       2.0 |      8.0 | Q1              |
| SN74LXC2T45DTTR | X1SON          | DTT               |      8 |  5000 |                178.0 |                  8.4 |      1.17 |      2.17 |      0.63 |       4.0 |      8.0 | Q1              |

<!-- image -->

ÎNSTRUMENTS

www.ti.com

## PACKAGE MATERIALS INFORMATION

11-Feb-2026

<!-- image -->

*All dimensions are nominal

| Device          | Package Type   | Package Drawing   |   Pins |   SPQ |   Length (mm) |   Width (mm) |   Height (mm) |
|-----------------|----------------|-------------------|--------|-------|---------------|--------------|---------------|
| SN74LXC2T45DCUR | VSSOP          | DCU               |      8 |  3000 |         180.0 |        180.0 |          18.0 |
| SN74LXC2T45DTMR | X2SON          | DTM               |      8 |  5000 |         205.0 |        200.0 |          33.0 |
| SN74LXC2T45DTTR | X1SON          | DTT               |      8 |  5000 |         205.0 |        200.0 |          33.0 |

<!-- image -->

SCALE 6.000

## PACKAGE OUTLINE

## VSSOP - 0.9 mm max height

SMALL OUTLINE PACKAGE

<!-- image -->

## NOTES:

1. All linear dimensions are in millimeters. Any dimensions in parenthesis are for reference only. Dimensioning and tolerancing per ASME Y14.5M.
2. This drawing is subject to change without notice.
3. This dimension does not include mold flash, protrusions, or gate burrs. Mold flash, protrusions, or gate burrs shall not exceed 0.15 mm per side.
4. Reference JEDEC registration MO-187 variation CA.

<!-- image -->

SMALL OUTLINE PACKAGE

<!-- image -->

NOTES: (continued)

5. Publication IPC-7351 may have alternate designs.
6. Solder mask tolerances between and around signal pads can vary based on board fabrication site.

<!-- image -->

## VSSOP - 0.9 mm max height

SMALL OUTLINE PACKAGE

<!-- image -->

## NOTES: (continued)

7. Laser cutting apertures with trapezoidal walls and rounded corners may offer better paste release. IPC-7525 may have alternate design recommendations.
8. Board assembly site may have different recommendations for stencil design.

<!-- image -->

<!-- image -->

SCALE 12.000

## PACKAGE OUTLINE

## X2SON - 0.4 mm max height

PLASTIC SMALL OUTLINE - NO LEAD

<!-- image -->

## NOTES:

1. All linear dimensions are in millimeters. Any dimensions in parenthesis are for reference only. Dimensioning and tolerancing per ASME Y14.5M.
2. This drawing is subject to change without notice.
3. The package thermal pad(s) must be soldered to the printed circuit board for thermal and mechanical performance.

<!-- image -->

PLASTIC SMALL OUTLINE - NO LEAD

<!-- image -->

NOTES: (continued)

4. This package is designed to be soldered to a thermal pad on the board. For more information, see Texas Instruments literature number SLUA271 (www.ti.com/lit/slua271).

<!-- image -->

## X2SON - 0.4 mm max height

PLASTIC SMALL OUTLINE - NO LEAD

<!-- image -->

## SOLDER PASTE EXAMPLE

BASED ON 0.075 mm THICK STENCIL

SCALE: 40X

4224755/B 10/2022

5. Laser cutting apertures with trapezoidal walls and rounded corners may offer better paste release. IPC-7525 may have alternate design recommendations.

<!-- image -->

<!-- image -->

SCALE 8.500

## PACKAGE OUTLINE

## X1SON - 0.5 mm max height

PLASTIC SMALL OUTLINE - NO LEAD

<!-- image -->

## NOTES:

1. All linear dimensions are in millimeters. Any dimensions in parenthesis are for reference only. Dimensioning and tolerancing per ASME Y14.5M.
2. This drawing is subject to change without notice.

<!-- image -->

PLASTIC SMALL OUTLINE - NO LEAD

<!-- image -->

NOTES: (continued)

3. For more information, see QFN/SON PCB application report in literature No. SLUA271 (www.ti.com/lit/slua271).

<!-- image -->

PLASTIC SMALL OUTLINE - NO LEAD

<!-- image -->

SOLDER PASTE EXAMPLE

BASED ON 0.075 - 0.1 mm THICK STENCIL

SCALE:40X

4226960/B 08/2021

NOTES: (continued)

4. Laser cutting apertures with trapezoidal walls and rounded corners may offer better paste release. IPC-7525 may have alternate design recommendations.

<!-- image -->

## IMPORTANT NOTICE AND DISCLAIMER

TI PROVIDES TECHNICAL AND RELIABILITY DATA (INCLUDING DATASHEETS), DESIGN RESOURCES (INCLUDING REFERENCE DESIGNS), APPLICATION OR OTHER DESIGN ADVICE, WEB TOOLS, SAFETY INFORMATION, AND OTHER RESOURCES "AS IS" AND WITH ALL FAULTS, AND DISCLAIMS ALL WARRANTIES, EXPRESS AND IMPLIED, INCLUDING WITHOUT LIMITATION ANY IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE OR NON-INFRINGEMENT OF THIRD PARTY INTELLECTUAL PROPERTY RIGHTS.

These resources are intended for skilled developers designing with TI products. You are solely responsible for (1) selecting the appropriate TI products for your application, (2) designing, validating and testing your application, and (3) ensuring your application meets applicable standards, and any other safety, security, regulatory or other requirements.

These resources are subject to change without notice. TI grants you permission to use these resources only for development of an application that uses the TI products described in the resource. Other reproduction and display of these resources is prohibited. No license is granted to any other TI intellectual property right or to any third party intellectual property right. TI disclaims responsibility for, and you fully indemnify TI and its representatives against any claims, damages, costs, losses, and liabilities arising out of your use of these resources.

TI's products are provided subject to TI's Terms of Sale, TI's General Quality Guidelines, or other applicable terms available either on ti.com or provided in conjunction with such TI products. TI's provision of these resources does not expand or otherwise alter TI's applicable warranties or warranty disclaimers for TI products. Unless TI explicitly designates a product as custom or customer-specified, TI products are standard, catalog, general purpose devices.

TI objects to and rejects any additional or different terms you may propose.

IMPORTANT NOTICE

Copyright © 2026, Texas Instruments Incorporated Last updated 10/2025