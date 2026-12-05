1

<!-- image -->

<!-- image -->

<!-- image -->

INSTRUMENTS

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

SN74LVC245A

SCAS218X -JANUARY 1993-REVISED JANUARY 2015

## SN74LVC245A Octal Bus Transceiver With 3-State Outputs

## 1 Features

- 1 · Operates From 1.65 V to 3.6 V
- Inputs Accept Voltages to 5.5 V
- Max tpd of 6.3 ns at 3.3 V
- Typical VOLP (Output Ground Bounce) &lt; 0.8 V at VCC = 3.3 V, TA = 25°C
- Typical VOHV (Output VOH Undershoot) &gt; 2 V at VCC = 3.3 V, TA = 25°C
- I off Supports Live Insertion, Partial-Power-Down Mode and Back Drive protection
- Supports Mixed-Mode Signal Operation on All Ports (5-V Input/Output Voltage With 3.3-V VCC)
- Latch-Up Performance Exceeds 250 mA Per JESD 17
- ESD Protection Exceeds JESD 22
- -2000-V Human-Body Model
- -1000-V Charged-Device Model

## 4 Simplified Schematic

<!-- image -->

Pin numbers shown are for the DB, DGV, DW, N, NS, PW, and RGY packages.

## 2 Applications

- Cable Modem Termination Systems
- Servers
- LED Displays
- Network Switches
- Telecom Infrastructure
- Motor Drivers
- I/O Expanders

## 3 Description

These octal bus transceivers are designed for 1.65-V to 3.6-V VCC operation. The 'LVC245A devices are designed for asynchronous communication between data buses.

## Device Information (1)

| PART NUMBER   | PACKAGE (PIN)   | BODY SIZE          |
|---------------|-----------------|--------------------|
| SN74LVC245A   | VQFN (20)       | 4.50 mm × 3.50 mm  |
| SN74LVC245A   | SSOP (20)       | 7.50 mm × 5.30 mm  |
| SN74LVC245A   | TSSOP (20)      | 6.50 mm × 4.40 mm  |
| SN74LVC245A   | TVSOP (20)      | 5.00 mm × 4.40 mm  |
| SN74LVC245A   | SOIC (20)       | 12.80 mm × 7.50 mm |

## Table of Contents

| 1                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | Features ..................................................................   | 1                                               |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | 9.1 Overview ................................................................... 9   |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|-------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------|
| 2                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | Applications ...........................................................      | 1                                               | 9.2 Functional Block Diagram.........................................                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | 9                                                                                    |
| 3                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | Description ............................................................. 1   |                                                 | 9.3 Feature Description...................................................                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 9                                                                                    |
| 4                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | Simplified Schematic ............................................. 1          |                                                 | 9.4 Device Functional Modes..........................................                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | 9                                                                                    |
| 5                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | Revision History ..................................................... 2      | 10                                              | Application and Implementation ........................                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | 10                                                                                   |
| 6 Pin Configuration and Functions ......................... 3                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |                                                                               |                                                 | 10.1 Application Information..........................................                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | 10                                                                                   |
| 7 Specifications ......................................................... 4                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |                                                                               |                                                 | 10.2 Typical Application ...............................................                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 10                                                                                   |
| 7.1                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Absolute Maximum Ratings ...................................... 4             | 11                                              | Power Supply Recommendations .....................                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 11                                                                                   |
| 7.2                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | ESD Ratings.............................................................. 4   | 12                                              | Layout ...................................................................                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 11                                                                                   |
| 7.3                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Recommended Operating Conditions....................... 5                     |                                                 | 12.1 Layout Guidelines .................................................                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 11                                                                                   |
| 7.4                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Thermal Information.................................................. 5       |                                                 | 12.2 Layout Example ....................................................                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | 11                                                                                   |
| 7.5                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Electrical Characteristics........................................... 6       | 13                                              | Device and Documentation Support .................                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 12                                                                                   |
| 7.6                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Switching Characteristics.......................................... 6         |                                                 | 13.1 Trademarks...........................................................                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     | 12                                                                                   |
| 7.7                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Operating Characteristics.......................................... 7         |                                                 | 13.2 Electrostatic Discharge Caution............................                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | 12                                                                                   |
| 7.8                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Typical Characteristics.............................................. 7       |                                                 | 13.3 Glossary................................................................                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  | 12                                                                                   |
| 8                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | Parameter Measurement Information .................. 8                        | 14                                              | Mechanical, Packaging, and Orderable                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |                                                                                      |
| 9                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | Detailed Description .............................................. 9         |                                                 | Information ...........................................................                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | 12                                                                                   |
| 5 Revision History                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 5 Revision History                                                            | 5 Revision History                              | 5 Revision History                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | 5 Revision History                                                                   |
| Changes from Revision W(May 2013) to Revision X                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | Changes from Revision W(May 2013) to Revision X                               | Changes from Revision W(May 2013) to Revision X | Changes from Revision W(May 2013) to Revision X                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | Page                                                                                 |
| Added Applications , Device Information table, Pin Functions table, ESD Ratings table, Thermal Information table, Typical Characteristics , Feature Description section, Device Functional Modes , Application and Implementation section, Power Supply Recommendations section, Layout section, Device and Documentation Support section, and Mechanical, Packaging, and Orderable Information section. ................................................................................................. Deleted Ordering Information table. ....................................................................................................................................... Changes from Revision V | (September 2010) to                                                           | RevisionW                                       | Added Applications , Device Information table, Pin Functions table, ESD Ratings table, Thermal Information table, Typical Characteristics , Feature Description section, Device Functional Modes , Application and Implementation section, Power Supply Recommendations section, Layout section, Device and Documentation Support section, and Mechanical, Packaging, and Orderable Information section. ................................................................................................. Deleted Ordering Information table. ....................................................................................................................................... Changes from Revision V | Page                                                                                 |

<!-- image -->

INSTRUMENTS

<!-- image -->

INSTRUMENTS

## www.ti.com

## 6 Pin Configuration and Functions

<!-- image -->

## DB, DGV, DW, N, NS, OR PW PACKAGE (TOP VIEW)

| 1 DIR   | 20 V CC   |
|---------|-----------|
| 2 A1    | 19 OE     |
| 3 A2    | 18 B1     |
| 4 A3    | 17 B2     |
| 5 A4    | 16 B3     |
| 6 A5    | 15 B4     |
| 7 A6    | 14 B5     |
| 8 A7    | 13 B6     |
| 9 A8    | 12 B7     |
| 10 GND  | 11 B8     |

<!-- image -->

| PIN   | PIN                          | PIN        |      |                                                                                                               |
|-------|------------------------------|------------|------|---------------------------------------------------------------------------------------------------------------|
| NAME  | DB, DGV, DW, NS, PW, and RGY | GQN or ZQN | TYPE | DESCRIPTION                                                                                                   |
| A1    | 2                            | A1         | I/O  | Transceiver I/O pin                                                                                           |
| A2    | 3                            | B3         | I/O  | Transceiver I/O pin                                                                                           |
| A3    | 4                            | B1         | I/O  | Transceiver I/O pin                                                                                           |
| A4    | 5                            | C2         | I/O  | Transceiver I/O pin                                                                                           |
| A5    | 6                            | C1         | I/O  | Transceiver I/O pin                                                                                           |
| A6    | 7                            | D3         | I/O  | Transceiver I/O pin                                                                                           |
| A7    | 8                            | D1         | I/O  | Transceiver I/O pin                                                                                           |
| A8    | 9                            | E2         | I/O  | Transceiver I/O pin                                                                                           |
| B1    | 18                           | B4         | I/O  | Transceiver I/O pin                                                                                           |
| B2    | 17                           | B2         | I/O  | Transceiver I/O pin                                                                                           |
| B3    | 16                           | C4         | I/O  | Transceiver I/O pin                                                                                           |
| B4    | 15                           | C3         | I/O  | Transceiver I/O pin                                                                                           |
| B5    | 14                           | D4         | I/O  | Transceiver I/O pin                                                                                           |
| B6    | 13                           | D2         | I/O  | Transceiver I/O pin                                                                                           |
| B7    | 12                           | E4         | I/O  | Transceiver I/O pin                                                                                           |
| B8    | 11                           | E3         | I/O  | Transceiver I/O pin                                                                                           |
| DIR   | 1                            | A2         | I    | Direction control. When high, the signal propagates from A to B. When low, the signal propagates from B to A. |
| OE    | 19                           | A4         | I    | Output enable                                                                                                 |
| GND   | 10                           | E1         | -    | Ground                                                                                                        |
| V CC  | 20                           | A3         | -    | Power pin                                                                                                     |

## Pin Functions

## 7 Specifications

## 7.1 Absolute Maximum Ratings

over operating free-air temperature range (unless otherwise noted) (1)

|       |                                                                                  |                                                                                  |   MIN | MAX        | UNIT   |
|-------|----------------------------------------------------------------------------------|----------------------------------------------------------------------------------|-------|------------|--------|
| V CC  | Supply voltage range                                                             | Supply voltage range                                                             |  -0.5 | 6.5        | V      |
| V I   | Input voltage range (2)                                                          | Input voltage range (2)                                                          |  -0.5 | 6.5        | V      |
| V O   | Voltage range applied to any output in the high-impedance or power-off state (2) | Voltage range applied to any output in the high-impedance or power-off state (2) |  -0.5 | 6.5        | V      |
| V O   | Voltage range applied to any output in the high or low state (2)(3)              | Voltage range applied to any output in the high or low state (2)(3)              |  -0.5 | V CC + 0.5 | V      |
| I IK  | Input clamp current                                                              | V I < 0                                                                          |       | -50        | mA     |
| I OK  | Output clamp current                                                             | V O < 0                                                                          |       | -50        | mA     |
| I O   | Continuous output current                                                        | Continuous output current                                                        |       | ±50        | mA     |
|       | Continuous current through V CC or GND                                           | Continuous current through V CC or GND                                           |       | ±100       | mA     |
| T stg | T stg                                                                            | Storage temperature range                                                        |   -65 | 150        | °C     |

## 7.2 ESD Ratings

| PARAMETER   | PARAMETER               | DEFINITION                                                                                                                                     | VALUE     | UNIT   |
|-------------|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------|-----------|--------|
| V (ESD)     | Electrostatic discharge | Human body model (HBM), per ANSI/ESDA/JEDEC JS-001, all pins (1) Charged device model (CDM), per JEDEC specification JESD22-C101, all pins (2) | 2000 1000 | V      |

<!-- image -->

INSTRUMENTS

<!-- image -->

INSTRUMENTS

## www.ti.com

## 7.3 Recommended Operating Conditions

over operating free-air temperature range (unless otherwise noted) (1)

|          |                                    |                                    | T A = 25°C   | T A = 25°C   | -40°C TO 85°C   | -40°C TO 85°C   | -40°C TO 125°C   | -40°C TO 125°C   | UNIT   |
|----------|------------------------------------|------------------------------------|--------------|--------------|-----------------|-----------------|------------------|------------------|--------|
|          |                                    |                                    | MIN          | MAX          | MIN             | MAX             | MIN              | MAX              | UNIT   |
| V        |                                    | Operating                          | 1.65         | 3.6          | 1.65            | 3.6             | 1.65             | 3.6              | V      |
| CC       |                                    | Data retention only                | 1.5          |              | 1.5             |                 | 1.5              |                  | V      |
| V IH     |                                    | V CC = 1.65 V to 1.95 V            | 0.65 × V CC  |              | 0.65 × V CC     |                 | 0.65 × V CC      |                  | V      |
| V IH     |                                    | V CC = 2.3 V to 2.7 V              | 1.7          |              | 1.7             |                 | 1.7              |                  | V      |
| V IH     |                                    | V CC = 2.7 V to 3.6 V              | 2            |              | 2               |                 | 2                |                  | V      |
| V IL     | Low-level input voltage            | V CC = 1.65 V to 1.95 V            | × V CC       | 0.35         | 0.35            | × V CC          | 0.35             | × V CC           | V      |
| V IL     | Low-level input voltage            | V CC = 2.3 V to 2.7 V              | 0.7          |              |                 | 0.7             |                  | 0.7              | V      |
| V IL     | Low-level input voltage            | V CC = 2.7 V to 3.6 V              |              | 0.8          |                 | 0.8             |                  | 0.8              | V      |
| V I      | Input voltage                      | Input voltage                      | 0            | 5.5          | 0               | 5.5             | 0                | 5.5              | V      |
| V O      | Output voltage                     | Output voltage                     | 0            | V CC         | 0               | V CC            | 0                | V CC             | V      |
| I OH     |                                    | V CC = 1.65 V                      | -4           |              |                 | -4              |                  | -4               | mA     |
| I OH     |                                    | V CC = 2.3 V                       | -8           |              |                 | -8              |                  | -8               | mA     |
| I OH     |                                    | V CC = 2.7 V                       | -12          |              | -12             |                 |                  | -12              | mA     |
| I OH     |                                    | V CC = 3 V                         |              | -24          |                 | -24             |                  | -24              | mA     |
| I OL     |                                    | V CC = 1.65 V                      | 4            |              | 4               |                 |                  | 4                | mA     |
| I OL     |                                    | V CC = 2.3 V                       |              | 8            | 8               |                 |                  | 8                | mA     |
| I OL     |                                    | V CC = 2.7 V                       |              | 12           | 12              |                 |                  | 12               | mA     |
| I OL     |                                    | V CC = 3 V                         |              | 24           | 24              |                 |                  | 24               | mA     |
| Δ t/ Δ v | Input transition rise or fall rate | Input transition rise or fall rate |              | 10           | 10              |                 | 10               |                  | ns/V   |

## 7.4 Thermal Information

|                    | SN74LVC245A                                  |         |         |         |                |         |         |         |         |       |
|--------------------|----------------------------------------------|---------|---------|---------|----------------|---------|---------|---------|---------|-------|
| THERMAL METRIC (1) | THERMAL METRIC (1)                           | DB (2)  | DGV (2) | DW (2)  | GQN or ZQN (2) | N (2)   | NS (2)  | PW (2)  | RGY (3) | UNI T |
|                    |                                              | 20 PINS | 20 PINS | 20 PINS | 20 PINS        | 20 PINS | 20 PINS | 20 PINS | 20 PINS |       |
| R θ JA             | Junction-to-ambient thermal resistance       | 106.5   | 124.1   | 92.9    | 78             | 59.2    | 83.6    | 108.1   | 44.0    |       |
| R θ JC(t op)       | Junction-to-case(top) thermal resistance     | 68.1    | 39.5    | 60.6    |                | 44.9    | 49.4    | 43.0    | 53.0    |       |
| R θ JB             | Junction-to-board thermal resistance         | 61.7    | 65.5    | 60.4    |                | 40.1    | 51.2    | 59.1    | 22.1    | °C/   |
| ψ JT               | Junction-to-top characterization parameter   | 28.5    | 2.1     | 28.2    |                | 29.9    | 21.9    | 4.7     | 3.0     | W     |
| ψ JB               | Junction-to-board characterization parameter | 61.2    | 64.9    | 60.0    |                | 39.9    | 50.8    | 58.6    | 22.2    |       |
| R θ JC(b ot)       | Junction-to-case(bottom) thermal resistance  | -       | -       | -       |                | -       | -       | -       | 16.6    |       |

## 7.5 Electrical Characteristics

over recommended operating free-air temperature range (unless otherwise noted)

|           |                  |                                                        |                                                        | V CC            | T A = 25°C   | T A = 25°C   | T A = 25°C   | -40°C TO 85°C   | -40°C TO 85°C   | -40°C TO 125°C   | -40°C TO 125°C   |          |
|-----------|------------------|--------------------------------------------------------|--------------------------------------------------------|-----------------|--------------|--------------|--------------|-----------------|-----------------|------------------|------------------|----------|
| PARAMETER | PARAMETER        | TEST CONDITIONS                                        | TEST CONDITIONS                                        | V CC            | MIN          | TYP          | MAX          | MIN             | MAX             | MIN              | MAX              |          |
|           |                  | I OH = -100 μ A                                        |                                                        | 1.65 V to 3.6 V | V CC - 0.2   |              |              | V CC - 0.2      |                 | V CC - 0.2       |                  | V        |
|           |                  | I OH = -4 mA                                           |                                                        | 1.65 V          | 1.29         |              |              | 1.2             |                 | 1.1              |                  | V        |
| V OH      |                  | I OH = -8 mA                                           |                                                        | 2.3 V           | 1.9          |              |              | 1.7             |                 | 1.6              |                  | V        |
|           |                  | I OH = -12 mA                                          |                                                        | 2.7 V           | 2.2          |              |              | 2.2             |                 | 2.1              |                  | V        |
|           |                  | I OH = -12 mA                                          |                                                        | 3 V             | 2.4          |              |              | 2.4             |                 | 2.3              |                  | V        |
|           |                  | I OH = -24 mA                                          |                                                        | 3 V             | 2.3          |              |              | 2.2             |                 | 2.1              |                  | V        |
| V OL      |                  | I OL = 100 μ A                                         |                                                        | 1.65 V to 3.6 V | 0.1          | 0.1          | 0.1          | 0.2             | 0.2             | 0.2              | 0.2              | 0.2      |
|           |                  | I OL = 4 mA                                            |                                                        | 1.65 V          | 0.24         | 0.24         | 0.24         | 0.45            | 0.45            | 0.60 V           | 0.60 V           | 0.60 V   |
|           |                  | I OL = 8 mA                                            |                                                        | 2.3 V           | 0.3          | 0.3          | 0.3          | 0.7             | 0.7             | 0.75             | 0.75             | 0.75     |
|           |                  | I OL = 12 mA                                           |                                                        | 2.7 V           | 0.4          | 0.4          | 0.4          | 0.4             | 0.4             | 0.6              | 0.6              | 0.6      |
|           |                  | I OL = 24 mA                                           |                                                        | 3 V             | 0.55         | 0.55         | 0.55         | 0.55            | 0.55            | 0.75             | 0.75             | 0.75     |
| I I       | Control inputs   | V I = 0 to 5.5 V                                       |                                                        | 3.6 V           | ±1           | ±1           | ±1           | ±5              | ±5              | ±10 μ A          | ±10 μ A          | ±10 μ A  |
| I off     |                  | V I or V O = 5.5 V                                     |                                                        | 0               | ±1           | ±1           | ±1           | ±10             | ±10             | ±20 μ A          | ±20 μ A          | ±20 μ A  |
| I OZ (1)  |                  | V O = 0 to 5.5 V                                       |                                                        | 3.6 V           | ±1           | ±1           | ±1           | ±10             | ±10             | ±20 μ A          | ±20 μ A          | ±20 μ A  |
|           |                  | V I = V CC or GND                                      | I O = 0                                                |                 | 1            | 1            | 1            | 10              | 10              | 30               | 30               | 30       |
| I CC      |                  | 3.6 V ≤ V I ≤ 5.5 V (2)                                |                                                        | 3.6 V           | 1            | 1            | 1            | 10              | 10              | μ A 30           | μ A 30           | μ A 30   |
| Δ I CC    |                  | One input at V CC - 0.6 V, Other inputs at V CC or GND | One input at V CC - 0.6 V, Other inputs at V CC or GND | 2.7 V to 3.6 V  | 500          | 500          | 500          | 500             | 500             | 5000 μ A         | 5000 μ A         | 5000 μ A |
| C i       | Control inputs   | V I = V CC or GND                                      |                                                        | 3.3 V           |              |              |              | 4               | 4               |                  |                  |          |
| C io      | A or B ports (3) | V I = V CC or GND                                      |                                                        | 3.3 V           | 5.5          | 5.5          | 5.5          |                 |                 |                  |                  |          |

## 7.6 Switching Characteristics

over recommended operating free-air temperature range (unless otherwise noted) (see Figure 3)

| PARAMETER   | FROM (INPUT)   | TO (OUTPUT)   | V CC           | T A = 25°C   | T A = 25°C   | T A = 25°C   | -40°C TO 85°C   | -40°C TO 85°C   | -40°C TO 125°C   | -40°C TO 125°C   | UNIT   |
|-------------|----------------|---------------|----------------|--------------|--------------|--------------|-----------------|-----------------|------------------|------------------|--------|
| PARAMETER   | FROM (INPUT)   | TO (OUTPUT)   | V CC           | MIN          | TYP          | MAX          | MIN             | MAX             | MIN              | MAX              | UNIT   |
| t pd        | A or B         | B or A        | 1.8 V ± 0.15 V | 1            | 6            | 12.2         | 1               | 12.7            | 1                | 13.7             | ns     |
| t pd        | A or B         | B or A        | 2.5 V ± 0.2 V  | 1            | 3.9          | 7.8          | 1               | 8.3             | 1                | 9.1              | ns     |
| t pd        | A or B         | B or A        | 2.7 V          | 1            | 4.2          | 7.1          | 1               | 7.3             | 1                | 8.3              | ns     |
| t pd        | A or B         | B or A        | 3.3 V ± 0.3 V  | 1.5          | 3.8          | 6.1          | 1.5             | 6.3             | 1.5              | 7.3              | ns     |
| t en        | OE             | A or B        | 1.8 V ± 0.15 V | 1            | 7            | 14.8         | 1               | 15.3            | 1                | 16.8             | ns     |
| t en        | OE             | A or B        | 2.5 V ± 0.2 V  | 1            | 4.5          | 10           | 1               | 10.5            | 1                | 12               | ns     |
| t en        | OE             | A or B        | 2.7 V          | 1            | 5.4          | 9.3          | 1               | 9.5             | 1                | 11               | ns     |
| t en        | OE             | A or B        | 3.3 V ± 0.3 V  | 1.5          | 4.4          | 8.3          | 1.5             | 8.5             | 1.5              | 10               | ns     |
| t dis       | OE             | A or B        | 1.8 V ± 0.15 V | 1            | 7.8          | 16.5         | 1               | 17              | 1                | 18               | ns     |
| t dis       | OE             | A or B        | 2.5 V ± 0.2 V  | 1            | 4            | 9            | 1               | 9.5             | 1                | 10.5             | ns     |
| t dis       | OE             | A or B        | 2.7 V          | 1            | 4.4          | 8.3          | 1               | 8.5             | 1                | 9.5              | ns     |
| t dis       | OE             | A or B        | 3.3 V ± 0.3 V  | 1.7          | 4.1          | 7.3          | 1.7             | 7.5             | 1.7              | 8.5              | ns     |
| t sk(o)     |                |               | 3.3 V ± 0.3 V  |              |              |              | 1               | 1               | 1.5              |                  | ns     |

<!-- image -->

INSTRUMENTS

<!-- image -->

INSTRUMENTS

## www.ti.com

## 7.7 Operating Characteristics

TA = 25°C

| PARAMETER   | PARAMETER                                     | PARAMETER        | TEST CONDITIONS   | V CC   |   TYP | UNIT   |
|-------------|-----------------------------------------------|------------------|-------------------|--------|-------|--------|
| C pd        | Power dissipation capacitance per transceiver | Outputs enabled  | f = 10 MHz        | 1.8 V  |    42 | pF     |
| C pd        | Power dissipation capacitance per transceiver | Outputs enabled  | f = 10 MHz        | 2.5 V  |    43 | pF     |
| C pd        | Power dissipation capacitance per transceiver | Outputs enabled  | f = 10 MHz        | 3.3 V  |    45 | pF     |
| C pd        | Power dissipation capacitance per transceiver | Outputs disabled | f = 10 MHz        | 1.8 V  |     1 | pF     |
| C pd        | Power dissipation capacitance per transceiver | Outputs disabled | f = 10 MHz        | 2.5 V  |     1 | pF     |
| C pd        | Power dissipation capacitance per transceiver | Outputs disabled | f = 10 MHz        | 3.3 V  |     2 | pF     |

## 7.8 Typical Characteristics

14

12

10

8

6

4

2

pd - Propagation Delay Time - ns

t

0

V CC = 3 V,

T A = 25

°

C

50

One Output Switching

Four Outputs Switching

Eight Outputs Switching

100

150

200

250

300

C L - Load Capacitance - pF

Figure 1. Propagation Delay (Low to High Transition) vs Load Capacitance

<!-- image -->

## 8 Parameter Measurement Information

<!-- image -->

LOAD CIRCUIT

|                | INPUTS   | INPUTS   | V       |          |       |       |        |
|----------------|----------|----------|---------|----------|-------|-------|--------|
| V CC           | V I      | t /t r f | M       | V LOAD   | C L   | R L   | V ∆    |
| 1.8 V ± 0.15 V | V CC     | ≤ 2 ns   | V CC /2 | 2 × V CC | 30 pF | 1 k Ω | 0.15 V |
| 2.5 V ± 0.2 V  | V CC     | ≤ 2 ns   | V CC /2 | 2 × V CC | 30 pF | 500 Ω | 0.15 V |
| 2.7 V          | 2.7 V    | ≤ 2.5 ns | 1.5 V   | 6 V      | 50 pF | 500 Ω | 0.3 V  |
| 3.3 V ± 0.3 V  | 2.7 V    | ≤ 2.5 ns | 1.5 V   | 6 V      | 50 pF | 500 Ω | 0.3 V  |

<!-- image -->

VOLTAGE WAVEFORMS

PROPAGATION DELAY TIMES

INVERTING AND NONINVERTING OUTPUTS

NOTES:

- A. CL includes probe and jig capacitance.
- B. Waveform 1 is for an output with internal conditions such that the output is low, except when disabled by the output control. Waveform 2 is for an output with internal conditions such that the output is high, except when disabled by the output control.
- C. All input pulses are supplied by generators having the following characteristics: PRR ≤ 10 MHz, Z O = 50 Ω.
- D. The outputs are measured one at a time, with one transition per measurement.
- E. t PLZ and t PHZ are the same as t dis .
- F. t PZL and t PZH are the same as t en .
- G. t PLH and t PHL are the same as t pd .
- H. All parameters and waveforms are not applicable to all devices.

Figure 3. Load Circuit and Voltage Waveforms

<!-- image -->

<!-- image -->

INSTRUMENTS

| TEST         | S1     |
|--------------|--------|
| t PLH /t PHL | Open   |
| t PLZ /t PZL | V LOAD |
| t PHZ /t PZH | GND    |

LOW- AND HIGH-LEVEL ENABLING

<!-- image -->

INSTRUMENTS

## www.ti.com

## 9 Detailed Description

## 9.1 Overview

This octal bus transceiver is designed for 1.65-V to 3.6-V VCC operation.

The SN74LVC245A device is designed for asynchronous communication between data buses. This device transmits data from the A bus to the B bus or from the B bus to the A bus, depending on the logic level at the direction-control (DIR) input. The output-enable (OE) input can be used to disable the device so the buses effectively are isolated.

To ensure the high-impedance state during power up or power down, OE should be tied to VCC through a pull-up resistor; the minimum value of the resistor is determined by the current-sinking capability of the driver. Inputs can be driven from either 3.3-V or 5-V devices. This feature allows the use of this device as a translator in a mixed 3.3-V/5-V system environment.

This device is fully specified for partial-power-down applications using I off . The Ioff circuitry disables the outputs, preventing damaging current backflow through the device when it is powered down.

## 9.2 Functional Block Diagram

<!-- image -->

Pin numbers shown are for the DB, DGV, DW, N, NS, PW, and RGY packages.

## 9.3 Feature Description

- Allows down voltage translation
- -5 V to 3.3 V
- -5 V or 3.3 V to 1.8 V
- Inputs accept voltage levels up to 5.5 V

## 9.4 Device Functional Modes

Table 1. Function Table

| INPUTS   | INPUTS   | OPERATION       |
|----------|----------|-----------------|
| OE       | DIR      |                 |
| L        | L        | B data to A bus |
| L        | H        | A data to B bus |
| H        | X        | Isolation       |

## 10 Application and Implementation

## 10.2.1 Design Requirements

This device uses CMOS technology and has balanced output drive. Care should be taken to avoid bus contention because it can drive currents that would exceed maximum limits. The high drive will also create fast edges into light loads so routing and load conditions should be considered to prevent ringing.

## 10.2.2 Detailed Design Procedure

1. Recommended Input Conditions
2. -For rise time and fall time specifcations, see ( Δ t/ Δ V) in the Recommended Operating Conditions table.
3. -For specified high and low levels, see (VIH and VIL) in the Recommended Operating Conditions table.
4. -Inputs are overvoltage tolerant allowing them to go as high as (VI max) in the Recommended Operating Conditions table at any valid VCC.
2. Recommend Output Conditions
6. -Load currents should not exceed (IO max) per output and should not exceed (Continuous current through VCC or GND) total current for the part. These limits are located in the Absolute Maximum Ratings table.
7. -Outputs should not be pulled above VCC.

## NOTE

Information in the following applications sections is not part of the TI component specification, and TI does not warrant its accuracy or completeness. TI's customers are responsible for determining suitability of components for their purposes. Customers should validate and test their design implementation to confirm system functionality.

## 10.1 Application Information

SN74LVC245A is a high drive CMOS device that can be used for a multitude of bus interface type applications where output drive or PCB trace length is a concern. The inputs can accept voltages to 5.5 V at any valid VCC making it ideal for down translation.

## 10.2 Typical Application

<!-- image -->

Figure 4. Typical Application Schematic

<!-- image -->

INSTRUMENTS

<!-- image -->

INSTRUMENTS

www.ti.com

## Typical Application (continued)

## 10.2.3 Application Curves

Figure 5. Output Drive Current (IOL) vs LOW-level Output Voltage (VOL)

<!-- image -->

## 11 Power Supply Recommendations

The power supply can be any voltage between the MIN and MAX supply voltage rating located in the Recommended Operating Conditions table.

Each VCC terminal should have a good bypass capacitor to prevent power disturbance. For devices with a single supply, a 0.1 μ F capacitor is recommended. If there are multiple VCC terminals then 0.01 μ F or 0.022 μ F capacitors are recommended for each power terminal. It is ok to parallel multiple bypass capacitors to reject different frequencies of noise. Multiple bypass capacitors may be paralleled to reject different frequencies of noise. The bypass capacitor should be installed as close to the power terminal as possible for the best results.

## 12 Layout

## 12.1 Layout Guidelines

When using multiple bit logic devices, inputs should not float. In many cases, functions or parts of functions of digital logic devices are unused. Some examples are when only two inputs of a triple-input AND gate are used, or when only 3 of the 4-buffer gates are used. Such input pins should not be left unconnected because the undefined voltages at the outside connections result in undefined operational states.

Specified in Figure 7 are rules that must be observed under all circumstances. All unused inputs of digital logic devices must be connected to a high or low bias to prevent them from floating. The logic level that should be applied to any particular unused input depends on the function of the device. Generally they will be tied to GND or VCC, whichever makes more sense or is more convenient.

## 12.2 Layout Example

Figure 7. Layout Diagram

<!-- image -->

<!-- image -->

Figure 6. Output Drive Current (IOH) vs HIGH-level Output Voltage (VOH)

<!-- image -->

## 13 Device and Documentation Support

## 13.1 Trademarks

All trademarks are the property of their respective owners.

## 13.2 Electrostatic Discharge Caution

<!-- image -->

These devices have limited built-in ESD protection. The leads should be shorted together or the device placed in conductive foam during storage or handling to prevent electrostatic damage to the MOS gates.

## 13.3 Glossary

SLYZ022 TI Glossary.

This glossary lists and explains terms, acronyms and definitions.

## 14 Mechanical, Packaging, and Orderable Information

The following pages include mechanical packaging and orderable information. This information is the most current data available for the designated devices. This data is subject to change without notice and revision of this document. For browser based versions of this data sheet, refer to the left hand navigation.

<!-- image -->

ÍNSTRUMENTS

<!-- image -->

ÍNSTRUMENTS

www.ti.com

## PACKAGING INFORMATION

| Orderable Device   | Status (1)   | Package Type   | Package Drawing   |   Pins |   Package Qty | Eco Plan (2)   | Lead finish/ Ball material (6)   | MSL Peak Temp (3)   | Op Temp (°C)   | Device Marking (4/5)   | Samples   |
|--------------------|--------------|----------------|-------------------|--------|---------------|----------------|----------------------------------|---------------------|----------------|------------------------|-----------|
| SN74LVC245ADBR     | ACTIVE       | SSOP           | DB                |     20 |          2000 | RoHS & Green   | NIPDAU                           | Level-1-260C-UNLIM  | -40 to 125     | LC245A                 | Samples   |
| SN74LVC245ADBRE4   | ACTIVE       | SSOP           | DB                |     20 |          2000 | RoHS & Green   | NIPDAU                           | Level-1-260C-UNLIM  | -40 to 125     | LC245A                 | Samples   |
| SN74LVC245ADBRG4   | ACTIVE       | SSOP           | DB                |     20 |          2000 | RoHS & Green   | NIPDAU                           | Level-1-260C-UNLIM  | -40 to 125     | LC245A                 | Samples   |
| SN74LVC245ADGVR    | ACTIVE       | TVSOP          | DGV               |     20 |          2000 | RoHS & Green   | NIPDAU                           | Level-1-260C-UNLIM  | -40 to 125     | LC245A                 | Samples   |
| SN74LVC245ADW      | ACTIVE       | SOIC           | DW                |     20 |            25 | RoHS & Green   | NIPDAU                           | Level-1-260C-UNLIM  | -40 to 125     | LVC245A                | Samples   |
| SN74LVC245ADWR     | ACTIVE       | SOIC           | DW                |     20 |          2000 | RoHS & Green   | NIPDAU                           | Level-1-260C-UNLIM  | -40 to 125     | LVC245A                | Samples   |
| SN74LVC245ADWRG4   | ACTIVE       | SOIC           | DW                |     20 |          2000 | RoHS & Green   | NIPDAU                           | Level-1-260C-UNLIM  | -40 to 125     | LVC245A                | Samples   |
| SN74LVC245AN       | ACTIVE       | PDIP           | N                 |     20 |            20 | RoHS & Green   | NIPDAU                           | N / A for Pkg Type  | -40 to 125     | SN74LVC245AN           | Samples   |
| SN74LVC245ANE4     | ACTIVE       | PDIP           | N                 |     20 |            20 | RoHS & Green   | NIPDAU                           | N / A for Pkg Type  | -40 to 125     | SN74LVC245AN           | Samples   |
| SN74LVC245ANSR     | ACTIVE       | SO             | NS                |     20 |          2000 | RoHS & Green   | NIPDAU                           | Level-1-260C-UNLIM  | -40 to 125     | LVC245A                | Samples   |
| SN74LVC245APW      | ACTIVE       | TSSOP          | PW                |     20 |            70 | RoHS & Green   | NIPDAU                           | Level-1-260C-UNLIM  | -40 to 125     | LC245A                 | Samples   |
| SN74LVC245APWE4    | ACTIVE       | TSSOP          | PW                |     20 |            70 | RoHS & Green   | NIPDAU                           | Level-1-260C-UNLIM  | -40 to 125     | LC245A                 | Samples   |
| SN74LVC245APWG4    | ACTIVE       | TSSOP          | PW                |     20 |            70 | RoHS & Green   | NIPDAU                           | Level-1-260C-UNLIM  | -40 to 125     | LC245A                 | Samples   |
| SN74LVC245APWR     | ACTIVE       | TSSOP          | PW                |     20 |          2000 | RoHS & Green   | NIPDAU &#124; SN                 | Level-1-260C-UNLIM  | -40 to 125     | LC245A                 | Samples   |
| SN74LVC245APWRE4   | ACTIVE       | TSSOP          | PW                |     20 |          2000 | RoHS & Green   | NIPDAU                           | Level-1-260C-UNLIM  | -40 to 125     | LC245A                 | Samples   |
| SN74LVC245APWRG3   | ACTIVE       | TSSOP          | PW                |     20 |          2000 | RoHS & Green   | SN                               | Level-1-260C-UNLIM  | -40 to 125     | LC245A                 | Samples   |
| SN74LVC245APWRG4   | ACTIVE       | TSSOP          | PW                |     20 |          2000 | RoHS & Green   | NIPDAU                           | Level-1-260C-UNLIM  | -40 to 125     | LC245A                 | Samples   |
| SN74LVC245APWT     | ACTIVE       | TSSOP          | PW                |     20 |           250 | RoHS & Green   | NIPDAU                           | Level-1-260C-UNLIM  | -40 to 125     | LC245A                 | Samples   |
| SN74LVC245ARGYR    | ACTIVE       | VQFN           | RGY               |     20 |          3000 | RoHS & Green   | NIPDAU                           | Level-2-260C-1 YEAR | -40 to 125     | LC245A                 | Samples   |

## PACKAGE OPTION ADDENDUM

<!-- image -->

ÍNSTRUMENTS

www.ti.com

ACTIVE: Product device recommended for new designs.

LIFEBUY: TI has announced that the device will be discontinued, and a lifetime-buy period is in effect.

NRND: Not recommended for new designs. Device is in production to support existing customers, but TI does not recommend using this part in a new design.

PREVIEW: Device has been announced but is not in production. Samples may or may not be available.

OBSOLETE: TI has discontinued the production of the device.

(2) RoHS: TI defines "RoHS" to mean semiconductor products that are compliant with the current EU RoHS requirements for all 10 RoHS substances, including the requirement that RoHS substance do not exceed 0.1% by weight in homogeneous materials. Where designed to be soldered at high temperatures, "RoHS" products are suitable for use in specified lead-free processes. TI may reference these types of products as "Pb-Free".

RoHS Exempt: TI defines "RoHS Exempt" to mean products that contain lead but are compliant with EU RoHS pursuant to a specific EU RoHS exemption.

Green: TI defines "Green" to mean the content of Chlorine (Cl) and Bromine (Br) based flame retardants meet JS709B low halogen requirements of &lt;=1000ppm threshold. Antimony trioxide based flame retardants must also meet the &lt;=1000ppm threshold requirement.

(3) MSL, Peak Temp. - The Moisture Sensitivity Level rating according to the JEDEC industry standard classifications, and peak solder temperature.

- (4) There may be additional marking, which relates to the logo, the lot trace code information, or the environmental category on the device.
- (5) Multiple Device Markings will be inside parentheses. Only one Device Marking contained in parentheses and separated by a "~" will appear on a device. If a line is indented then it is a continuation of the previous line and the two combined represent the entire Device Marking for that device.
- (6) Lead finish/Ball material - Orderable Devices may have multiple material finish options. Finish options are separated by a vertical ruled line. Lead finish/Ball material values may wrap to two lines if the finish value exceeds the maximum column width.

Important Information and Disclaimer: The information provided on this page represents TI's knowledge and belief as of the date that it is provided. TI bases its knowledge and belief on information provided by third parties, and makes no representation or warranty as to the accuracy of such information. Efforts are underway to better integrate information from third parties. TI has taken and continues to take reasonable steps to provide representative and accurate information but may not have conducted destructive testing or chemical analysis on incoming materials and chemicals. TI and TI suppliers consider certain information to be proprietary, and thus CAS numbers and other limited information may not be available for release.

In no event shall TI's liability arising out of such information exceed the total purchase price of the TI part(s) at issue in this document sold by TI to Customer on an annual basis.

## OTHER QUALIFIED VERSIONS OF SN74LVC245A :

- Enhanced Product : SN74LVC245A-EP

NOTE: Qualified Version Definitions:

- Enhanced Product - Supports Defense, Aerospace and Medical Applications

## PACKAGE OPTION ADDENDUM

27-May-2022

<!-- image -->

ÎNSTRUMENTS

www.ti.com

## TAPE AND REEL INFORMATION

<!-- image -->

## QUADRANT ASSIGNMENTS FOR PIN 1 ORIENTATION IN TAPE

<!-- image -->

| Device           | Package Type   | Package Drawing   |   Pins |   SPQ |   Reel Diameter (mm) |   Reel Width W1 (mm) |   A0 (mm) |   B0 (mm) |   K0 (mm) |   P1 (mm) |   W (mm) | Pin1 Quadrant   |
|------------------|----------------|-------------------|--------|-------|----------------------|----------------------|-----------|-----------|-----------|-----------|----------|-----------------|
| SN74LVC245ADBR   | SSOP           | DB                |     20 |  2000 |                330.0 |                 16.4 |       8.2 |       7.5 |       2.5 |      12.0 |     16.0 | Q1              |
| SN74LVC245ADGVR  | TVSOP          | DGV               |     20 |  2000 |                330.0 |                 12.4 |       6.9 |       5.6 |       1.6 |       8.0 |     12.0 | Q1              |
| SN74LVC245ADWR   | SOIC           | DW                |     20 |  2000 |                330.0 |                 24.4 |      10.9 |      13.3 |       2.7 |      12.0 |     24.0 | Q1              |
| SN74LVC245ANSR   | SO             | NS                |     20 |  2000 |                330.0 |                 24.4 |       8.4 |      13.0 |       2.5 |      12.0 |     24.0 | Q1              |
| SN74LVC245APWR   | TSSOP          | PW                |     20 |  2000 |                330.0 |                 16.4 |      6.95 |       7.1 |       1.6 |       8.0 |     16.0 | Q1              |
| SN74LVC245APWR   | TSSOP          | PW                |     20 |  2000 |                330.0 |                 16.4 |      6.95 |       7.0 |       1.4 |       8.0 |     16.0 | Q1              |
| SN74LVC245APWRG3 | TSSOP          | PW                |     20 |  2000 |                330.0 |                 16.4 |      6.95 |       7.1 |       1.6 |       8.0 |     16.0 | Q1              |
| SN74LVC245APWRG4 | TSSOP          | PW                |     20 |  2000 |                330.0 |                 16.4 |      6.95 |       7.0 |       1.4 |       8.0 |     16.0 | Q1              |
| SN74LVC245APWT   | TSSOP          | PW                |     20 |   250 |                330.0 |                 16.4 |      6.95 |       7.1 |       1.6 |       8.0 |     16.0 | Q1              |
| SN74LVC245ARGYR  | VQFN           | RGY               |     20 |  3000 |                330.0 |                 12.4 |       3.8 |       4.8 |       1.6 |       8.0 |     12.0 | Q1              |

## *All dimensions are nominal

## PACKAGE MATERIALS INFORMATION

3-Jun-2022

<!-- image -->

ÎNSTRUMENTS

www.ti.com

<!-- image -->

*All dimensions are nominal

| Device           | Package Type   | Package Drawing   |   Pins |   SPQ |   Length (mm) |   Width (mm) |   Height (mm) |
|------------------|----------------|-------------------|--------|-------|---------------|--------------|---------------|
| SN74LVC245ADBR   | SSOP           | DB                |     20 |  2000 |         356.0 |        356.0 |          35.0 |
| SN74LVC245ADGVR  | TVSOP          | DGV               |     20 |  2000 |         356.0 |        356.0 |          35.0 |
| SN74LVC245ADWR   | SOIC           | DW                |     20 |  2000 |         367.0 |        367.0 |          45.0 |
| SN74LVC245ANSR   | SO             | NS                |     20 |  2000 |         367.0 |        367.0 |          45.0 |
| SN74LVC245APWR   | TSSOP          | PW                |     20 |  2000 |         364.0 |        364.0 |          27.0 |
| SN74LVC245APWR   | TSSOP          | PW                |     20 |  2000 |         356.0 |        356.0 |          35.0 |
| SN74LVC245APWRG3 | TSSOP          | PW                |     20 |  2000 |         364.0 |        364.0 |          27.0 |
| SN74LVC245APWRG4 | TSSOP          | PW                |     20 |  2000 |         356.0 |        356.0 |          35.0 |
| SN74LVC245APWT   | TSSOP          | PW                |     20 |   250 |         356.0 |        356.0 |          35.0 |
| SN74LVC245ARGYR  | VQFN           | RGY               |     20 |  3000 |         356.0 |        356.0 |          35.0 |

## PACKAGE MATERIALS INFORMATION

3-Jun-2022

<!-- image -->

ÎNSTRUMENTS

www.ti.com

## TUBE

B - Alignment groove width

<!-- image -->

## *All dimensions are nominal

| Device          | Package Name   | Package Type   |   Pins |   SPQ |   L (mm) |   W (mm) |   T (µm) |   B (mm) |
|-----------------|----------------|----------------|--------|-------|----------|----------|----------|----------|
| SN74LVC245ADW   | DW             | SOIC           |     20 |    25 |      507 |    12.83 |     5080 |      6.6 |
| SN74LVC245AN    | N              | PDIP           |     20 |    20 |      506 |    13.97 |    11230 |     4.32 |
| SN74LVC245ANE4  | N              | PDIP           |     20 |    20 |      506 |    13.97 |    11230 |     4.32 |
| SN74LVC245APW   | PW             | TSSOP          |     20 |    70 |      530 |     10.2 |     3600 |      3.5 |
| SN74LVC245APWE4 | PW             | TSSOP          |     20 |    70 |      530 |     10.2 |     3600 |      3.5 |
| SN74LVC245APWG4 | PW             | TSSOP          |     20 |    70 |      530 |     10.2 |     3600 |      3.5 |

## PACKAGE MATERIALS INFORMATION

3-Jun-2022

<!-- image -->

SCALE  2.0

<!-- image -->

## PACKAGE OUTLINE

## SSOP - 2 mm max height

SMALL OUTLINE PACKAGE

<!-- image -->

## NOTES:

1. All linear dimensions are in millimeters. Any dimensions in parenthesis are for reference only. Dimensioning and tolerancing per ASME Y14.5M.
2. This drawing is subject to change without notice.
3. This dimension does not include mold flash, protrusions, or gate burrs. Mold flash, protrusions, or gate burrs shall not exceed 0.15 mm per side.
4. This dimension does not include interlead flash. Interlead flash shall not exceed 0.25 mm per side.
5. Reference JEDEC registration MO-150.

## SSOP - 2 mm max height

SMALL OUTLINE PACKAGE

<!-- image -->

NOTES: (continued)

6. Publication IPC-7351 may have alternate designs.
7. Solder mask tolerances between and around signal pads can vary based on board fabrication site.

<!-- image -->

## SSOP - 2 mm max height

SMALL OUTLINE PACKAGE

<!-- image -->

## NOTES: (continued)

8. Laser cutting apertures with trapezoidal walls and rounded corners may offer better paste release. IPC-7525 may have alternate design recommendations.
9. Board assembly site may have different recommendations for stencil design.

<!-- image -->

## NS (R-PDSO-G**)

## MECHANICAL DATA

<!-- image -->

NOTES:

- A. All linear dimensions are in millimeters.
- B. This drawing is subject to change without notice.
3. Co   od od o  o  o    .

<!-- image -->

## PLASTIC SMALL-OUTLINE PACKAGE

## DGV (R-PDSO-G**)

## 24 PINS SHOWN

<!-- image -->

NOTES:

- A. All linear dimensions are in millimeters.
- B. This drawing is subject to change without notice.
- C. Body dimensions do not include mold flash or protrusion, not to exceed 0,15 per side.
- D. Falls within JEDEC: 24/48 Pins - MO-153

14/16/20/56 Pins - MO-194

<!-- image -->

## PLASTIC SMALL-OUTLINE

3.5 x 4.5, 0.5 mm pitch

## GENERIC PACKAGE VIEW

PLASTIC QUAD FGLATPACK - NO LEAD

This image is a representation of the package family, actual package may vary. Refer to the product data sheet for package details.

<!-- image -->

<!-- image -->

<!-- image -->

SCALE  3.0

PLASTIC QUAD FLATPACK - NO LEAD

<!-- image -->

## NOTES:

1. All linear dimensions are in millimeters. Any dimensions in parenthesis are for reference only. Dimensioning and tolerancing per ASME Y14.5M.
2. This drawing is subject to change without notice.
3. The package thermal pad must be soldered to the printed circuit board for thermal and mechanical performance.

<!-- image -->

## VQFN - 1 mm max height

PLASTIC QUAD FLATPACK - NO LEAD

<!-- image -->

NOTES: (continued)

4. This package is designed to be soldered to a thermal pad on the board. For more information, see Texas Instruments literature number SLUA271 (www.ti.com/lit/slua271).
5. Vias are optional depending on application, refer to device data sheet. If any vias are implemented, refer to their locations shown on this view. It is recommended that vias under paste be filled, plugged or tented.

<!-- image -->

## VQFN - 1 mm max height

PLASTIC QUAD FLATPACK - NO LEAD

<!-- image -->

NOTES: (continued)

6. Laser cutting apertures with trapezoidal walls and rounded corners may offer better paste release. IPC-7525 may have alternate design recommendations.

<!-- image -->

## N (R-PDIP-T**)

16 PINS SHOWN

<!-- image -->

NOTES:

- A. All linear dimensions are in inches (millimeters).
- B. This drawing is subject to change without notice.

<!-- image -->

C Falls within JEDEC MS-001, except 18 and 20 pin minimum body length (Dim A).

The 20 pin end lead shoulder width is a vendor option, either half or full width.

<!-- image -->

## PLASTIC DUAL-IN-LINE PACKAGE

<!-- image -->

SCALE  1.20

<!-- image -->

## PACKAGE OUTLINE

## SOIC - 2.65 mm max height

SOIC

<!-- image -->

## NOTES:

1. All linear dimensions are in millimeters. Dimensions in parenthesis are for reference only. Dimensioning and tolerancing per ASME Y14.5M.
2. This drawing is subject to change without notice.
3. This dimension does not include mold flash, protrusions, or gate burrs. Mold flash, protrusions, or gate burrs shall not exceed 0.15 mm per side.
4. This dimension does not include interlead flash. Interlead flash shall not exceed 0.43 mm per side.
5. Reference JEDEC registration MS-013.

SOIC

<!-- image -->

NOTES: (continued)

6. Publication IPC-7351 may have alternate designs.
7. Solder mask tolerances between and around signal pads can vary based on board fabrication site.

<!-- image -->

## SOIC - 2.65 mm max height

<!-- image -->

## NOTES: (continued)

8. Laser cutting apertures with trapezoidal walls and rounded corners may offer better paste release. IPC-7525 may have alternate design recommendations.
9. Board assembly site may have different recommendations for stencil design.

<!-- image -->

<!-- image -->

SCALE  2.50

<!-- image -->

## PACKAGE OUTLINE

## TSSOP - 1.2 mm max height

SMALL OUTLINE PACKAGE

<!-- image -->

## NOTES:

1. All linear dimensions are in millimeters. Any dimensions in parenthesis are for reference only. Dimensioning and tolerancing per ASME Y14.5M.
2. This drawing is subject to change without notice.
3. This dimension does not include mold flash, protrusions, or gate burrs. Mold flash, protrusions, or gate burrs shall not exceed 0.15 mm per side.
4. This dimension does not include interlead flash. Interlead flash shall not exceed 0.25 mm per side.
5. Reference JEDEC registration MO-153.

## TSSOP - 1.2 mm max height

SMALL OUTLINE PACKAGE

<!-- image -->

NOTES: (continued)

6. Publication IPC-7351 may have alternate designs.
7. Solder mask tolerances between and around signal pads can vary based on board fabrication site.

<!-- image -->

## TSSOP - 1.2 mm max height

SMALL OUTLINE PACKAGE

<!-- image -->

## NOTES: (continued)

8. Laser cutting apertures with trapezoidal walls and rounded corners may offer better paste release. IPC-7525 may have alternate design recommendations.
9. Board assembly site may have different recommendations for stencil design.

<!-- image -->

<!-- image -->

## NOTES:

- A. All linear dimensions are in millimeters.
- C. Publication IPC-7351 is recommended for alternate design.
- B. This drawing is subject to change without notice.
- D. Laser cutting apertures with trapezoidal walls and also rounding corners will offer better paste release. Customers should contact their board assembly site for stencil design recommendations. Refer to IPC-7525 for other stencil recommendations.
- E. Customers should contact their board fabrication site for solder mask tolerances between and around signal pads.

<!-- image -->

## IMPORTANT NOTICE AND DISCLAIMER

TI PROVIDES TECHNICAL AND RELIABILITY DATA (INCLUDING DATA SHEETS), DESIGN RESOURCES (INCLUDING REFERENCE DESIGNS), APPLICATION OR OTHER DESIGN ADVICE, WEB TOOLS, SAFETY INFORMATION, AND OTHER RESOURCES 'AS IS' AND WITH ALL FAULTS, AND DISCLAIMS ALL WARRANTIES, EXPRESS AND IMPLIED, INCLUDING WITHOUT LIMITATION ANY IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE OR NON-INFRINGEMENT OF THIRD PARTY INTELLECTUAL PROPERTY RIGHTS.

These resources are intended for skilled developers designing with TI products. You are solely responsible for (1) selecting the appropriate TI products for your application, (2) designing, validating and testing your application, and (3) ensuring your application meets applicable standards, and any other safety, security, regulatory or other requirements.

These resources are subject to change without notice. TI grants you permission to use these resources only for development of an application that uses the TI products described in the resource. Other reproduction and display of these resources is prohibited. No license is granted to any other TI intellectual property right or to any third party intellectual property right. TI disclaims responsibility for, and you will fully indemnify TI and its representatives against, any claims, damages, costs, losses, and liabilities arising out of your use of these resources.

TI's products are provided subject to TI's Terms of Sale or other applicable terms available either on ti.com or provided in conjunction with such TI products. TI's provision of these resources does not expand or otherwise alter TI's applicable warranties or warranty disclaimers for TI products.

TI objects to and rejects any additional or different terms you may have proposed. IMPORTANT NOTICE

Mailing Address: Texas Instruments, Post Office Box 655303, Dallas, Texas 75265 Copyright © 202 2 , Texas Instruments Incorporated