<!-- image -->

INSTRUMENTS

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

[TPS22917](https://www.ti.com/product/TPS22917)

SLVSDW8B - SEPTEMBER 2017 - REVISED DECEMBER 2021

## TPS22917x 1 V-5.5-V, 2-A, 80-mΩ Ultra-Low Leakage Load Switch

## 1 Features

- Input operating voltage range (VIN): 1 V to 5.5 V
- Maximum continuous current (IMAX): 2 A
- On-resistance (RON):
- 5 VIN = 80 mΩ (typical)
- 1.8 VIN = 120 mΩ (typical)
- 1 VIN = 220 mΩ (typical)
- Ultra-low power consumption:
- ON state (IQ): 0.5 µA (typical)
- OFF state (ISD): 10 nA (typical)
- Smart ON pin pulldown (RPD):
- ON ≥ VIH (ION): 10 nA (maximum)
- ON ≤ VIL (RPD): 750 kΩ (typical)
- Adjustable turn ON limits inrush current (tON):
- 5-V tON = 100 μs at 72 mV/μs (CT = open)
- 5-V tON = 4000 μs at 2.3 mV/μs (CT = 1000 pF)
- Adjustable output discharge and fall time:
- Optional QOD resistance ≥ 150 Ω (internal)
- Always-ON true Reverse Current Blocking (RCB):
- Activation current (IRCB): -500 mA (typical)
- Reverse leakage (IIN,RCB): -1 µA (maximum)

## 2 Applications

- Industrial systems
- Set top box
- Blood glucose meters
- Electronic point of sale

## 3 Description

The TPS22917x device is a small, single channel load switch using a low leakage P-Channel MOSFET for minimum power loss. Advanced gate control design supports operating voltages as low as 1 V with minimal increase in ON-Resistance and power loss.

The Rise and Fall times can be independently adjusted with external components for system level optimizations. The timing capacitor (CT) and turn on time can be adjusted to manage inrush current without adding unnecessary system delays. The output discharge resistance (QOD) can be used to adjust the output fall time. Connect the QOD pin directly to the output for a fastest fall time or leave it open for the slowest fall time.

The switch ON state is controlled by a digital input that can interface directly with low-voltage control signals. The TPS22917 uses active high enable logic, while the TPS22917L uses active low. When power is first applied, a Smart Pulldown is used to keep the ON pin from floating until system sequencing is complete. After the ON pin is deliberately driven high (≥VIH), the Smart Pulldown (RPD) is disconnected to prevent unnecessary power loss.

The TPS22917x device is available in a leaded SOT-23 package (DBV) which allows visual inspection of solder joints. The device is characterized for operation over a temperature range of -40°C to 125°C.

## Device Information (1)

| PART NUMBER   | PACKAGE    | BODY SIZE (NOM)   |
|---------------|------------|-------------------|
| TPS22917x     | SOT-23 (6) | 2.90 mm × 1.60 mm |

- (1) For all available packages, see the orderable addendum at the end of the data sheet.

<!-- image -->

## Simplified Schematic

<!-- image -->

<!-- image -->

## Table of Contents

| 1 Features............................................................................1                                                                                                              |                                                                                                                                   | 9.3 Feature Description...................................................15                                                                             |                                                                                                                   |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| 2 Applications.....................................................................1                                                                                                                 |                                                                                                                                   | 9.4 Full-Time Reverse Current Blocking.........................                                                                                          | 16                                                                                                                |
| 3 Description.......................................................................1                                                                                                                |                                                                                                                                   | 9.5 Device Functional Modes..........................................16                                                                                  |                                                                                                                   |
| 4 Revision History..............................................................                                                                                                                     | 2                                                                                                                                 | 10 Application and Implementation................................17                                                                                      |                                                                                                                   |
| 5 Device Comparison Table...............................................3                                                                                                                            |                                                                                                                                   | 10.1 Application Information...........................................                                                                                  | 17                                                                                                                |
| 6 Pin Configuration and Functions...................................4                                                                                                                                |                                                                                                                                   | 10.2 Typical Application..................................................                                                                               | 17                                                                                                                |
| 7 Specifications..................................................................                                                                                                                   | 5                                                                                                                                 | 11 Power Supply Recommendations..............................19                                                                                          |                                                                                                                   |
| 7.1 Absolute Maximum Ratings........................................                                                                                                                                 | 5                                                                                                                                 | 12 Layout...........................................................................20                                                                   |                                                                                                                   |
| 7.2 ESD Ratings...............................................................                                                                                                                       | 5                                                                                                                                 | 12.1 Layout Guidelines...................................................                                                                                | 20                                                                                                                |
| 7.3 Recommended Operating Conditions.........................5                                                                                                                                       |                                                                                                                                   | 12.2 Layout Example......................................................                                                                                | 20                                                                                                                |
| 7.4 Thermal Information....................................................5                                                                                                                         |                                                                                                                                   | 12.3 Thermal Considerations..........................................20                                                                                  |                                                                                                                   |
| 7.5 Electrical Characteristics.............................................6                                                                                                                         |                                                                                                                                   | 13 Device and Documentation Support..........................21                                                                                          |                                                                                                                   |
| 7.6 Switching Characteristics............................................7                                                                                                                           |                                                                                                                                   | 13.1 Receiving Notification of Documentation Updates..21                                                                                                 |                                                                                                                   |
| 7.7 Typical Characteristics................................................8                                                                                                                         |                                                                                                                                   | 13.2 Support Resources.................................................                                                                                  | 21                                                                                                                |
| 8 Parameter Measurement Information..........................13                                                                                                                                      |                                                                                                                                   | 13.3 Trademarks.............................................................21                                                                           |                                                                                                                   |
| 8.1 Test Circuit and Timing Waveforms Diagrams..........                                                                                                                                             | 13                                                                                                                                | 13.4 Electrostatic Discharge Caution..............................21                                                                                     |                                                                                                                   |
| 9 Detailed Description......................................................14                                                                                                                       |                                                                                                                                   | 13.5 Glossary..................................................................21                                                                        |                                                                                                                   |
| 9.1 Overview...................................................................14                                                                                                                    |                                                                                                                                   | 14 Mechanical, Packaging, and Orderable                                                                                                                  |                                                                                                                   |
| 9.2 Functional Block Diagram.........................................14                                                                                                                              |                                                                                                                                   | Information....................................................................                                                                          | 21                                                                                                                |
| 4 Revision History NOTE: Page numbers for previous revisions may differ from page numbers in the current version.                                                                                    | 4 Revision History NOTE: Page numbers for previous revisions may differ from page numbers in the current version.                 | 4 Revision History NOTE: Page numbers for previous revisions may differ from page numbers in the current version.                                        | 4 Revision History NOTE: Page numbers for previous revisions may differ from page numbers in the current version. |
| Changes from Revision A (February 2018) to Revision B (December 2021) · Updated the numbering format for tables, · Added TPS22917L orderable to the data Changes from Revision * (September 2017) to | figures, and Revision                                                                                                             | cross-references throughout the sheet................................................................................................. A (February 2018) | Page document..................1 1 Page                                                                           |
| · Changed product status from Advanced Information to Production Data ..........................................................1                                                                    | · Changed product status from Advanced Information to Production Data ..........................................................1 | · Changed product status from Advanced Information to Production Data ..........................................................1                        |                                                                                                                   |

<!-- image -->

## 5 Device Comparison Table

| Device    | ON Pin Logic   |
|-----------|----------------|
| TPS22917  | Active High    |
| TPS22917L | Active Low     |

<!-- image -->

## 6 Pin Configuration and Functions

Figure 6-1. DBV Package 6-Pin SOT-23 Top View

<!-- image -->

Table 6-1. Pin Functions

|   PIN - NO. | PIN - NAME   | I/O   | DESCRIPTION                                                                                                                                                                                                                                                                                                                                       |
|-------------|--------------|-------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|           1 | VIN          | I     | Switch input                                                                                                                                                                                                                                                                                                                                      |
|           2 | GND          | -     | Device ground                                                                                                                                                                                                                                                                                                                                     |
|           3 | ON           | I     | Active high switch control input. Do not leave floating.                                                                                                                                                                                                                                                                                          |
|           4 | CT           | O     | Switch slew rate control. Connect capacitor from this pin to VIN to increase output slew rate and turn-on time. Can be left floating for fastest timing.                                                                                                                                                                                          |
|           5 | QOD          | O     | Quick Output Discharge pin. This functionality can be enabled in one of three ways. · Placing an external resistor between VOUT and QOD · Tying QOD directly to VOUT and using the internal resistor value (RPD) · Disabling QOD by leaving pin floating See the Fall Time (tFALL) and Quick Output Discharge (QOD) section for more information. |
|           6 | VOUT         | O     | Switch output                                                                                                                                                                                                                                                                                                                                     |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 7 Specifications

## 7.1 Absolute Maximum Ratings

Over operating free-air temperature range (unless otherwise noted) (1)

|        |                                                              |   MIN |   MAX | UNIT   |
|--------|--------------------------------------------------------------|-------|-------|--------|
| VIN    | Input voltage                                                |  -0.3 |     6 | V      |
| VOUT   | Output voltage                                               |  -0.3 |     6 | V      |
| VON    | Enable voltage                                               |  -0.3 |     6 | V      |
| VQOD   | QOD pin voltage                                              |  -0.3 |     6 | V      |
| IMAX   | Maximum continuous switch current                            |       |     2 | A      |
| IPLS   | Maximum pulsed switch current, pulse < 300-µs, 2% duty cycle |       |   2.5 | A      |
| TJ,MAX | Maximum junction temperature                                 |       |   125 | °C     |
| TSTG   | Storage temperature                                          |   -65 |   150 | °C     |
| TLEAD  | Maximum Lead temperature (10-s soldering time)               |       |   300 | °C     |

(1) Stresses beyond those listed under Absolute Maximum Ratings may cause permanent damage to the device. These are stress ratings only, which do not imply functional operation of the device at these or any other conditions beyond those indicated under Recommended Operating Conditions. Exposure to absolute-maximum-rated conditions for extended periods may affect device reliability.

## 7.2 ESD Ratings

|        |                         |                                                                      | VALUE   | UNIT   |
|--------|-------------------------|----------------------------------------------------------------------|---------|--------|
| V(ESD) |                         | Human-body model (HBM), per ANSI/ESDA/JEDEC JS-001 (1)               | ±2000   | V      |
|        | Electrostatic discharge | Charged-device model (CDM), per JEDEC specification JESD22- C101 (2) | ±500    | V      |

(1) JEDEC document JEP155 states that 500-V HBM allows safe manufacturing with a standard ESD control process. Manufacturing with less than 500-V HBM is possible with the necessary precautions. Pins listed as ±2000 V may actually have higher performance.

(2) JEDEC document JEP157 states that 250-V CDM allows safe manufacturing with a standard ESD control process. Manufacturing with less than 250-V CDM is possible with the necessary precautions. Pins listed as ±500 V may actually have higher performance.

## 7.3 Recommended Operating Conditions

Over operating free-air temperature range (unless otherwise noted)

|      |                                 |   MIN |   MAX | UNIT   |
|------|---------------------------------|-------|-------|--------|
| VIN  | Input voltage                   |     1 |   5.5 | V      |
| VOUT | Output voltage                  |     0 |   5.5 | V      |
| VIH  | High-level input voltage, ON    |     1 |   5.5 | V      |
| VIL  | Low-level input voltage, ON     |     0 |  0.35 | V      |
| VQOD | QOD Pin Voltage                 |     0 |   5.5 | V      |
| VCT  | Timing Capacitor Voltage Rating |     7 |       | V      |

## 7.4 Thermal Information

| Thermal Parameters (1)   | Thermal Parameters (1)                       |   TPS22917 DBV (SOT-23) 6 PINS | UNIT   |
|--------------------------|----------------------------------------------|--------------------------------|--------|
| θJA                      | Junction-to-ambient thermal resistance       |                            183 | °C/W   |
| θJCtop                   | Junction-to-case (top) thermal resistance    |                            152 | °C/W   |
| θJB                      | Junction-to-board thermal resistance         |                             34 | °C/W   |
| ψJT                      | Junction-to-top characterization parameter   |                             37 | °C/W   |
| ψJB                      | Junction-to-board characterization parameter |                             33 | °C/W   |

(1) For more information about traditional and new thermal metrics, see the Semiconductor and IC Package Thermal Metrics application report.

<!-- image -->

## 7.5 Electrical Characteristics

Unless otherwise noted, the specification in the following table applies for all variants over the entire recommended power supply voltage range of 1 V to 5.5 V. Typical Values are at 25°C.

| PARAMETER                     | PARAMETER                     | TEST CONDITIONS                  | TJ                              | MIN                           | TYP                           | MAX                           | UNIT                          |
|-------------------------------|-------------------------------|----------------------------------|---------------------------------|-------------------------------|-------------------------------|-------------------------------|-------------------------------|
| INPUT SUPPLY(VIN)             | INPUT SUPPLY(VIN)             | INPUT SUPPLY(VIN)                | INPUT SUPPLY(VIN)               | INPUT SUPPLY(VIN)             | INPUT SUPPLY(VIN)             | INPUT SUPPLY(VIN)             | INPUT SUPPLY(VIN)             |
| IQ,VIN                        | VIN Quiescent current         |                                  | -40°C to +85°C                  |                               | 0.5                           | 1.0                           | µA                            |
| IQ,VIN                        | VIN Quiescent current         | Enabled, VOUT = Open             | -40°C to +125°C                 |                               |                               | 1.2                           | µA                            |
| ISD,VIN                       | VIN Shutdown current          |                                  | -40°C to +85°C                  |                               | 10                            | 100                           | nA                            |
| ISD,VIN                       | VIN Shutdown current          | Disabled, VOUT = GND (TPS22917)  | -40°C to +105°C                 |                               |                               | 250                           | nA                            |
| ISD,VIN                       | VIN Shutdown current          |                                  | -40°C to +85°C                  |                               | 175                           | 300                           | nA                            |
| ISD,VIN                       | VIN Shutdown current          | Disabled, VOUT = GND (TPS22917L) | -40°C to +105°C                 |                               |                               | 400                           | nA                            |
| ON-RESISTANCE(RON)            | ON-RESISTANCE(RON)            | ON-RESISTANCE(RON)               | ON-RESISTANCE(RON)              | ON-RESISTANCE(RON)            | ON-RESISTANCE(RON)            | ON-RESISTANCE(RON)            | ON-RESISTANCE(RON)            |
|                               | ON-Resistance                 |                                  | 25°C                            |                               | 80                            | 100                           |                               |
|                               | ON-Resistance                 |                                  | -40°C to +85°C                  |                               |                               | 120                           |                               |
|                               | ON-Resistance                 | VIN = 5 V                        | -40°C to +105°C                 |                               |                               | 130                           |                               |
|                               | ON-Resistance                 |                                  | -40°C to +125°C                 |                               |                               | 140                           |                               |
|                               | ON-Resistance                 |                                  | 25°C                            |                               | 90                            | 110                           |                               |
|                               | ON-Resistance                 |                                  | -40°C to +85°C                  |                               |                               | 140                           |                               |
|                               | ON-Resistance                 | VIN = 3.6 V                      | -40°C to +105°C                 |                               |                               | 150                           |                               |
|                               | ON-Resistance                 |                                  | -40°C to +125°C                 |                               |                               | 160                           |                               |
|                               | ON-Resistance                 |                                  | 25°C                            |                               | 120                           | 150                           |                               |
|                               | ON-Resistance                 |                                  | -40°C to +85°C                  |                               |                               | 175                           |                               |
| RON                           | ON-Resistance                 | IOUT = 200 mA VIN = 1.8 V        | -40°C to +105°C                 |                               |                               | 185                           | mΩ                            |
|                               | ON-Resistance                 |                                  | -40°C to +125°C                 |                               |                               | 200                           |                               |
|                               | ON-Resistance                 |                                  | 25°C                            |                               | 170                           | 220                           |                               |
|                               | ON-Resistance                 |                                  | -40°C to +85°C                  |                               |                               | 265                           |                               |
|                               | ON-Resistance                 | VIN = 1.2 V                      | -40°C to +105°C                 |                               |                               | 280                           |                               |
|                               | ON-Resistance                 |                                  | -40°C to +125°C                 |                               |                               | 300                           |                               |
|                               | ON-Resistance                 |                                  | 25°C                            |                               | 220                           | 300                           |                               |
|                               | ON-Resistance                 | VIN = 1.0 V                      | -40°C to +85°C                  |                               |                               | 350 370                       |                               |
|                               | ON-Resistance                 |                                  | -40°C to +105°C -40°C to +125°C |                               |                               | 390                           |                               |
| ENABLE PIN(ON)                | ENABLE PIN(ON)                | ENABLE PIN(ON)                   | ENABLE PIN(ON)                  | ENABLE PIN(ON)                | ENABLE PIN(ON)                | ENABLE PIN(ON)                | ENABLE PIN(ON)                |
| ION                           | ON Pin leakage                | Enabled (TPS22917)               | -40°C to +125°C                 | -10                           |                               | 10                            | nA                            |
| ION                           |                               | Enabled (TPS22917L)              | -40°C to +125°C                 | -20                           |                               | 20                            | nA                            |
| RPD                           | Smart Pull Down Resistance    | VON ≤ VIL                        | -40°C to +105°C                 |                               | 750                           |                               | kΩ                            |
| REVERSE CURRENT BLOCKING(RCB) | REVERSE CURRENT BLOCKING(RCB) | REVERSE CURRENT BLOCKING(RCB)    | REVERSE CURRENT BLOCKING(RCB)   | REVERSE CURRENT BLOCKING(RCB) | REVERSE CURRENT BLOCKING(RCB) | REVERSE CURRENT BLOCKING(RCB) | REVERSE CURRENT BLOCKING(RCB) |
| IRCB                          | RCB Activation Current        | Enabled, VOUT > VIN              | -40°C to +125°C                 |                               | -0.5                          | -1                            | A                             |
| tRCB                          | RCB Activation time           | Enabled, VOUT > VIN + 200mV      | -40°C to +125°C                 |                               | 10                            |                               | µs                            |
| VRCB                          | RCB Release Voltage           | Enabled, VOUT > VIN              | -40°C to +125°C                 |                               | 25                            |                               | mV                            |
| IIN,RCB                       | VIN Reverse Leakage Current   | 0 V ≤ VIN + VRCB ≤ VOUT ≤ 5.5 V  | -40°C to +105°C                 | -1                            |                               |                               | µA                            |
| QUICK OUTPUT DISCHARGE(QOD)   | QUICK OUTPUT DISCHARGE(QOD)   | QUICK OUTPUT DISCHARGE(QOD)      | QUICK OUTPUT DISCHARGE(QOD)     | QUICK OUTPUT DISCHARGE(QOD)   | QUICK OUTPUT DISCHARGE(QOD)   | QUICK OUTPUT DISCHARGE(QOD)   | QUICK OUTPUT DISCHARGE(QOD)   |
| QOD                           | Output discharge resistance   | Disabled                         | -40°C to +105°C                 |                               | 150                           |                               | Ω                             |

<!-- image -->

## 7.6 Switching Characteristics

Unless otherwise noted, the typical characteristics in the following table applies over the entire recommended power supply voltage range of 1 V to 5.5 V at 25°C with a load of CL = 1 µF, RL = 10 Ω

| PARAMETER                  | TEST CONDITIONS   | TEST CONDITIONS          | MIN   | TYP     | MAX   | UNIT             |
|----------------------------|-------------------|--------------------------|-------|---------|-------|------------------|
|                            | VIN = 5.0 V       | CT = Open                |       | 100     |       | µs               |
|                            | VIN = 5.0 V       | CT ≥ 100 pF              |       | 4       |       | µs/pF            |
|                            | VIN = 3.6 V       | CT = Open                |       | 120     |       | µs               |
|                            | VIN = 3.6 V       | CT ≥ 100 pF              |       | 3.8     |       | µs/pF            |
| tON Turn ON Time           | VIN = 1.8 V       | CT = Open                |       | 200     |       | µs               |
|                            | VIN = 1.8 V       | CT ≥ 100 pF              |       | 3.6     |       | µs/pF            |
|                            | VIN = 1.2 V       | CT = Open                |       | 300     |       | µs               |
|                            | VIN = 1.2 V       | CT ≥ 200 pF              |       | 3.4     |       | µs/pF            |
|                            | VIN = 1.0 V       | CT = Open                |       | 400     |       | µs               |
|                            | VIN = 1.0 V       | CT ≥ 400 pF              |       | 3       |       | µs/pF            |
| Output Rise Time           | VIN = 5.0 V       | CT = Open                |       | 55      |       | µs               |
| Output Rise Time           | VIN = 5.0 V       | CT ≥ 100 pF              |       | 1.8     |       | µs/pF            |
| Output Rise Time           | VIN = 3.6 V       | CT = Open                |       | 65      |       | µs               |
| Output Rise Time           | VIN = 3.6 V       | CT ≥ 100 pF              |       | 1.6     |       | µs/pF            |
| Output Rise Time           | VIN = 1.8 V       | CT = Open                |       | 100     |       | µs               |
| Output Rise Time           | VIN = 1.8 V       | CT ≥ 100 pF              |       | 1.2     |       | µs/pF            |
| Output Rise Time           | VIN = 1.2 V       | CT = Open                |       | 150     |       | µs               |
| Output Rise Time           | VIN = 1.2 V       | CT ≥ 200 pF              |       | 0.95    |       | µs/pF            |
| Output Rise Time           | VIN = 1.0 V       | CT = Open                |       | 200     |       | µs               |
| Output Rise Time           | VIN = 1.0 V       | CT ≥ 400 pF              |       | 0.6     |       | µs/pF            |
| Turn ON Slew Rate (1)      | VIN = 5.0 V       | CT = Open                |       | 72      |       | mV/µs            |
| Turn ON Slew Rate (1)      | VIN = 5.0 V       | CT ≥ 100 pF              |       | 2300 44 |       | (mV/µs)*pF mV/µs |
| Turn ON Slew Rate (1)      | VIN = 3.6 V       | CT = Open                |       | 1900    |       |                  |
| Turn ON Slew Rate (1)      | VIN = 5.0 V       | CT ≥ 100 pF              |       |         |       | (mV/µs)*pF       |
| Turn ON Slew Rate (1)      | VIN = 1.8 V       | CT = Open                |       | 14      |       | mV/µs            |
| Turn ON Slew Rate (1)      | VIN = 1.8 V       | CT ≥ 100 pF              |       | 1100    |       | (mV/µs)*pF       |
| Turn ON Slew Rate (1)      | VIN = 1.2 V       | CT = Open                |       | 6.2     |       | mV/µs            |
| Turn ON Slew Rate (1)      | VIN = 1.2 V       | CT ≥ 200 pF              |       | 1000    |       | (mV/µs)*pF       |
| Turn ON Slew Rate (1)      | VIN = 1.0 V       | CT = Open                |       | 3.9     |       | mV/µs            |
| Turn ON Slew Rate (1)      | VIN = 1.0 V       | CT ≥ 400 pF              |       | 1100    |       | (mV/µs)*pF       |
| tOFF Turn OFF Time         |                   |                          |       | 10      |       | µs               |
|                            | RL = 10 Ω         | CL = 1uF, RQOD = Short   |       | 22      |       | µs               |
| tFALL Output Fall Time (2) | RL = Open         | CL = 10uF, RQOD = Short  |       | 3.8     |       | ms               |
| tFALL Output Fall Time (2) | RL = Open         | CL = 10uF, RQOD = 100 Ω  |       | 5.9     |       | ms               |
| tFALL Output Fall Time (2) | RL = Open         | CL = 220uF, RQOD = Short |       | 72      |       | ms               |

(1) SRON is the fastest Slew Rate during the turn on time (tON)

(2) Output may not discharge completely if QOD is not connected to VOUT.

<!-- image -->

## 7.7 Typical Characteristics

## 7.7.1 Typical Electrical Characteristics

The typical characteristics curves in this section apply at 25°C unless otherwise noted.

<!-- image -->

<!-- image -->

## 7.7.2 Typical Switching Characteristics

The typical data in this section apply at 25°C with a load of CL = 1 μF, RL = 10 Ω, and QOD shorted to VOUT unless otherwise noted.

<!-- image -->

<!-- image -->

## 7.7.2 Typical Switching Characteristics (continued)

<!-- image -->

<!-- image -->

## 7.7.2 Typical Switching Characteristics (continued)

<!-- image -->

<!-- image -->

## 7.7.2 Typical Switching Characteristics (continued)

<!-- image -->

<!-- image -->

## 8 Parameter Measurement Information

## 8.1 Test Circuit and Timing Waveforms Diagrams

<!-- image -->

Copyright © 2018, Texas Instruments Incorporated

- A. Rise and fall times of the control signal are 100 ns.
- B. Turn-off times and fall times are dependent on the time constant at the load. For TPS22917x, the internal pull-down resistance QOD is enabled when the switch is disabled. The time constant is (RQOD + QOD || RL) × CL.

Figure 8-1. Test Circuit

<!-- image -->

Figure 8-2. Timing Waveforms

<!-- image -->

## 9 Detailed Description

## 9.1 Overview

The TPS22917x device is a 5.5-V, 2-A load switch in a 6-pin SOT-23 package. To reduce voltage drop for low voltage and high current rails, the device implements a low resistance P-channel MOSFET which reduces the drop out voltage across the device.

The TPS22917x device has a configurable slew rate which helps reduce or eliminate power supply droop because of large inrush currents. Furthermore, the device features a QOD pin, which allows the configuration of the discharge rate of VOUT after the switch is disabled. During shutdown, the device has very low leakage currents, thereby reducing unnecessary leakages for downstream modules during standby. Integrated control logic, driver, charge pump, and output discharge FET eliminates the need for any external components which reduces solution size and bill of materials (BOM) count.

## 9.2 Functional Block Diagram

<!-- image -->

<!-- image -->

## 9.3 Feature Description

## 9.3.1 On and Off Control

The ON pin controls the state of the switch. The ON pin is compatible with standard GPIO logic threshold so it can be used in a wide variety of applications. The TPS22917 is enabled when the voltage applied to the ON pin is pulled above VIH, while the TPS22917L is enabled when the voltage is below VIL.

When power is first applied to VIN, a Smart Pulldown is used to keep the ON pin from floating until system sequencing is complete. After the ON pin is deliberately driven high (≥VIH), the Smart Pulldown is disconnected to prevent unnecessary power loss. Table 9-1 shown then the ON Pin Smart Pulldown is active.

Table 9-1. Smart-ON Pulldown

| VON   | Pulldown     |
|-------|--------------|
| ≤ VIL | Connected    |
| ≥ VIH | Disconnected |

## 9.3.2 Turn-On Time (tON) and Adjustable Slew Rate (CT)

A capacitor to VIN on the CT pin sets the slew rate of VOUT. The CT capacitor voltage ramps until shortly after the switch is turned on and VOUT becomes stable.

Leaving the CT pin open results in the highest slew rate and fastest turn-on time. These values can be found in the Switching Characteristics Table. For slower slew rates the required CT capacitor can be found using Equation 1:

<!-- formula-not-decoded -->

## where

- Slew Rate = desired slew rate (mV/us)
- CT = the capacitance value on the CT pin (pF)
- SRON = slew rate constant from table [(mV/µs) × pF]

The total turn-on time has a direct correlation to the output slew rate. The fastest turn on times (tON), with CT pin open, can be found in the Switching Characteristics. For slower slew rates, the resulting turn-on time can be found with Equation 2:

<!-- formula-not-decoded -->

## where

- Turn-On Time = total time from enable until VOUT rises to 90% of VIN (µs)
- CT =the capacitance value on the CT pin (pF)
- tON = Turn-On time constant (µs/pF)

## 9.3.3 Fall Time (tFALL) and Quick Output Discharge (QOD)

The TPS22917x device includes a QOD pin that can be configured in one of three ways:

- QOD pin shorted to VOUT pin. Using this method, the discharge rate after the switch becomes disabled is controlled with the value of the internal resistance QOD.
- QOD pin connected to VOUT pin using an external resistor RQOD. After the switch becomes disabled, the discharge rate is controlled by the value of the total discharge resistance. To adjust the total discharge resistance, Equation 3 can be used:

<!-- formula-not-decoded -->

- Where:
- RDIS = total output discharge resistance (Ω)
- QOD = internal pulldown resistance (Ω)
- RQOD = external resistance placed between the VOUT and QOD pins (Ω)

<!-- image -->

- QOD pin is unused and left floating. Using this method, there is no quick output discharge functionality, and the output remains floating after the switch is disabled.

The fall times of the device depend on many factors including the total discharge resistance (RDIS) and the output capacitance (CL). To calculate the approximate fall time of VOUT use Equation 4.

<!-- formula-not-decoded -->

## Where:

- tFALL = output fall time from 90% to 10% (μs)
- RDIS = total QOD + RQOD resistance (Ω)
- RL = output load resistance (Ω)
- CL = output load capacitance (μF)

## 9.3.3.1 QOD When System Power is Removed

The adjustable QOD can be used to control the power down sequencing of a system even when the system power supply is removed. When the power is removed, the input capacitor discharges at VIN. Past a certain VIN level, the strength of the RPD is reduced. If there is still remaining charge on the output capacitor, this results in longer fall times. For further information regarding this condition, see the Setting Fall Time for Shutdown Power Sequencing section.

## 9.4 Full-Time Reverse Current Blocking

In a scenario where the device is enabled and VOUT is greater than VIN there is potential for reverse current to flow through the pass FET or the body diode. When the reverse current threshold (IRCB) is exceeded, the switch is disabled within tRCB. The Switch remains off and block reverse current as long as the reverse voltage condition exists. After VOUT has dropped below the VRCB release threshold the device turns back on with slew rate control.

## 9.5 Device Functional Modes

Table 9-2 describes the connection of the VOUT pin depending on the state of the ON pin as well as the various QOD pin configurations.

Table 9-2. VOUT Connection

| ON   | QOD CONFIGURATION                   | TPS22917 VOUT        | TPS22917L VOUT       |
|------|-------------------------------------|----------------------|----------------------|
| L    | QOD pin connected to VOUT with RQOD | GND (via QOD + RQOD) | VIN                  |
| L    | QOD pin tied to VOUT directly       | GND (via QOD)        | VIN                  |
| L    | QOD pin left open                   | Floating             | VIN                  |
| H    | QOD pin connected to VOUT with RQOD | VIN                  | GND (via QOD + RQOD) |
| H    | QOD pin tied to VOUT directly       | VIN                  | GND (via QOD)        |
| H    | QOD pin left open                   | VIN                  | Floating             |

<!-- image -->

## 10 Application and Implementation

## Note

Information in the following applications sections is not part of the TI component specification, and TI does not warrant its accuracy or completeness. TI's customers are responsible for determining suitability of components for their purposes, as well as validating and testing their design implementation to confirm system functionality.

## 10.1 Application Information

This section highlights some of the design considerations when implementing this device in various applications.

## 10.2 Typical Application

This typical application demonstrates how the TPS22917x device can be used to power downstream modules.

<!-- image -->

Copyright © 2018, Texas Instruments Incorporated

Figure 10-1. Typical Application Schematic

## 10.2.1 Design Requirements

For this design example, use the values listed in Table 10-1 as the design parameters:

Table 10-1. Design Parameters

| DESIGN PARAMETER               | EXAMPLE VALUE   |
|--------------------------------|-----------------|
| Input voltage (VIN )           | 3.6 V           |
| Load current / resistance (RL) | 1 kΩ            |
| Load capacitance (CL)          | 47 µF           |
| Minimum fall time (tF)         | 40 ms           |
| Maximum inrush current (IRUSH) | 150 mA          |

<!-- image -->

## 10.2.2 Detailed Design Procedure

## 10.2.2.1 Limiting Inrush Current

Use Equation 5 to find the maximum slew rate value to limit inrush current for a given capacitance:

<!-- formula-not-decoded -->

## where

- IINRUSH = maximum acceptable inrush current (mA)
- CL = capacitance on VOUT (μF)
- Slew Rate = Output Slew Rate during turn on (mV/μs)

After the required slew rate shown in Equation 1 can be used to find the minimum CT capacitance

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

To ensure an inrush current of less than 150 mA, choose a CT value greater than 594 pF. An appropriate value must be placed on such that the IMAX and IPLS specifications of the device are not violated.

## 10.2.2.2 Application Curves

<!-- image -->

## 10.2.2.3 Setting Fall Time for Shutdown Power Sequencing

Microcontrollers and processors often have a specific shutdown sequence in which power must be removed. Using the adjustable Quick Output Discharge function of the TPS22917x, adding a load switch to each power rail can be used to manage the power down sequencing. To determine the QOD values for each load switch, first confirm the power down order of the device you wish to power sequence. Be sure to check if there are voltage or timing margins that must be maintained during power down.

After the required fall time is determined, the maximum external discharge resistance (RDIS) value can be found using Equation 4:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

Equation 3 can then be used to calculate the RQOD resistance needed to acheive a particular discharge value:

<!-- formula-not-decoded -->

<!-- formula-not-decoded -->

<!-- image -->

To ensure a fall time greater than, choose an RQOD value greater than 480 Ω.

## 10.2.2.4 Application Curves

NOA

②

VOUT

VIN

2.00 V

2

2.00 V

10.0ms

2.00 V

Fall Time

492.7μs

19.71ms

Figure 10-4. Fall Time (RQOD = 100 Ω)

<!-- image -->

## 11 Power Supply Recommendations

The device is designed to operate with a VIN range of 1 V to 5.5 V. The VIN power supply must be well regulated and placed as close to the device terminal as possible. The power supply must be able to withstand all transient load current steps. In most situations, using an input capacitance (CIN) of 1 μF is sufficient to prevent the supply voltage from dipping when the switch is turned on. In cases where the power supply is slow to respond to a large transient current or large load current step, additional bulk capacitance can be required on the input.

+23.98000ms

10k points

1.56 V

100kS/s

25 Jan 2018

00:04:01

<!-- image -->

## 12 Layout

## 12.1 Layout Guidelines

For best performance, all traces must be as short as possible. To be most effective, the input and output capacitors must be placed close to the device to minimize the effects that parasitic trace inductances can have on normal operation. Using wide traces for VIN, VOUT, and GND helps minimize the parasitic electrical effects.

## 12.2 Layout Example

Figure 12-1. Recommended Board Layout

<!-- image -->

## 12.3 Thermal Considerations

The maximum IC junction temperature must be restricted to 125°C under normal operating conditions. To calculate the maximum allowable dissipation, PD(max) for a given output current and ambient temperature, use Equation 12:

<!-- formula-not-decoded -->

## where

- PD(MAX) = maximum allowable power dissipation
- TJ(MAX) = maximum allowable junction temperature (125°C for the TPS22917x)
- TA = ambient temperature of the device
- θJA = junction to air thermal impedance. Refer to the Thermal Information section. This parameter is highly dependent upon board layout.

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 13 Device and Documentation Support 13.1 Receiving Notification of Documentation Updates

To receive notification of documentation updates, navigate to the device product folder on ti.com. Click on Subscribe to updates to register and receive a weekly digest of any product information that has changed. For change details, review the revision history included in any revised document.

## 13.2 Support Resources

TI E2E™ support forums are an engineer's go-to source for fast, verified answers and design help - straight from the experts. Search existing answers or ask your own question to get the quick design help you need.

Linked content is provided "AS IS" by the respective contributors. They do not constitute TI specifications and do not necessarily reflect TI's views; see TI's Terms of Use.

## 13.3 Trademarks

TI E2E™ is a trademark of Texas Instruments.

All trademarks are the property of their respective owners.

## 13.4 Electrostatic Discharge Caution

<!-- image -->

This integrated circuit can be damaged by ESD. Texas Instruments recommends that all integrated circuits be handled with appropriate precautions. Failure to observe proper handling and installation procedures can cause damage.

ESD damage can range from subtle performance degradation to complete device failure. Precision integrated circuits may be more susceptible to damage because very small parametric changes could cause the device not to meet its published specifications.

## 13.5 Glossary

TI Glossary This glossary lists and explains terms, acronyms, and definitions.

## 14 Mechanical, Packaging, and Orderable Information

The following pages include mechanical, packaging, and orderable information. This information is the most current data available for the designated devices. This data is subject to change without notice and revision of this document. For browser-based versions of this data sheet, refer to the left-hand navigation.

<!-- image -->

www.ti.com

## PACKAGING INFORMATION

| Orderable part number   | Status (1)   | Material type (2)   | Package &#124; Pins   | Package qty &#124; Carrier   | RoHS (3)   | Lead finish/ Ball material (4)   | MSL rating/ Peak reflow (5)   | Op temp (°C)   | Part marking (6)   |
|-------------------------|--------------|---------------------|-----------------------|------------------------------|------------|----------------------------------|-------------------------------|----------------|--------------------|
| TPS22917DBVR            | Active       | Production          | SOT-23 (DBV) &#124; 6 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU &#124; SN                 | Level-1-260C-UNLIM            | -40 to 125     | 1IAF               |
| TPS22917DBVR.A          | Active       | Production          | SOT-23 (DBV) &#124; 6 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -45 to 125     | 1IAF               |
| TPS22917DBVRG4          | Active       | Production          | SOT-23 (DBV) &#124; 6 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -45 to 125     | 1IAF               |
| TPS22917DBVRG4.A        | Active       | Production          | SOT-23 (DBV) &#124; 6 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -45 to 125     | 1IAF               |
| TPS22917DBVT            | Active       | Production          | SOT-23 (DBV) &#124; 6 | 250 &#124; SMALL T&R         | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | 1IAF               |
| TPS22917DBVT.A          | Active       | Production          | SOT-23 (DBV) &#124; 6 | 250 &#124; SMALL T&R         | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -45 to 125     | 1IAF               |
| TPS22917LDBVR           | Active       | Production          | SOT-23 (DBV) &#124; 6 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU &#124; SN                 | Level-1-260C-UNLIM            | -45 to 125     | 2K7F               |
| TPS22917LDBVR.A         | Active       | Production          | SOT-23 (DBV) &#124; 6 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -45 to 125     | 2K7F               |
| TPS22917LDBVRG4         | Active       | Production          | SOT-23 (DBV) &#124; 6 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -45 to 125     | 2K7F               |
| TPS22917LDBVRG4.A       | Active       | Production          | SOT-23 (DBV) &#124; 6 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -45 to 125     | 2K7F               |

(1) Status: For more details on status, see our product life cycle.

(2) Material type: When designated, preproduction parts are prototypes/experimental devices, and are not yet approved or released for full production. Testing and final process, including without limitation quality assurance, reliability performance testing, and/or process qualification, may not yet be complete, and this item is subject to further changes or possible discontinuation. If available for ordering, purchases will be subject to an additional waiver at checkout, and are intended for early internal evaluation purposes only. These items are sold without warranties of any kind.

(3) RoHS values: Yes, No, RoHS Exempt. See the TI RoHS Statement for additional information and value definition.

- (4) Lead finish/Ball material: Parts may have multiple material finish options. Finish options are separated by a vertical ruled line. Lead finish/Ball material values may wrap to two lines if the finish value exceeds the maximum column width.

(5) MSL rating/Peak reflow: The moisture sensitivity level ratings and peak solder (reflow) temperatures. In the event that a part has multiple moisture sensitivity ratings, only the lowest level per JEDEC standards is shown. Refer to the shipping label for the actual reflow temperature that will be used to mount the part to the printed circuit board.

(6) Part marking: There may be an additional marking, which relates to the logo, the lot trace code information, or the environmental category of the part.

Multiple part markings will be inside parentheses. Only one part marking contained in parentheses and separated by a "~" will appear on a part. If a line is indented then it is a continuation of the previous line and the two combined represent the entire part marking for that device.

Important Information and Disclaimer:The information provided on this page represents TI's knowledge and belief as of the date that it is provided. TI bases its knowledge and belief on information provided by third parties, and makes no representation or warranty as to the accuracy of such information. Efforts are underway to better integrate information from third parties. TI has taken and continues to take reasonable steps to provide representative INSTRUMENTS

<!-- image -->

www.ti.com

## PACKAGE OPTION ADDENDUM

29-Jul-2026

and accurate information but may not have conducted destructive testing or chemical analysis on incoming materials and chemicals. TI and TI suppliers consider certain information to be proprietary, and thus CAS numbers and other limited information may not be available for release.

In no event shall TI's liability arising out of such information exceed the total purchase price of the TI part(s) at issue in this document sold by TI to Customer on an annual basis.

<!-- image -->

ÎNSTRUMENTS

www.ti.com

## PACKAGE MATERIALS INFORMATION

28-Apr-2026

## TAPE AND REEL INFORMATION

<!-- image -->

Reel Width (W1)

## QUADRANT ASSIGNMENTS FOR PIN 1 ORIENTATION IN TAPE

<!-- image -->

## *All dimensions are nominal

| Device          | Package Type   | Package Drawing   |   Pins |   SPQ |   Reel Diameter (mm) |   Reel Width W1 (mm) |   A0 (mm) |   B0 (mm) |   K0 (mm) |   P1 (mm) |   W (mm) | Pin1 Quadrant   |
|-----------------|----------------|-------------------|--------|-------|----------------------|----------------------|-----------|-----------|-----------|-----------|----------|-----------------|
| TPS22917DBVR    | SOT-23         | DBV               |      6 |  3000 |                178.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| TPS22917DBVRG4  | SOT-23         | DBV               |      6 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| TPS22917DBVT    | SOT-23         | DBV               |      6 |   250 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| TPS22917LDBVR   | SOT-23         | DBV               |      6 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| TPS22917LDBVR   | SOT-23         | DBV               |      6 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| TPS22917LDBVRG4 | SOT-23         | DBV               |      6 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |

<!-- image -->

ÎNSTRUMENTS

www.ti.com

## PACKAGE MATERIALS INFORMATION

28-Apr-2026

<!-- image -->

*All dimensions are nominal

| Device          | Package Type   | Package Drawing   |   Pins |   SPQ |   Length (mm) |   Width (mm) |   Height (mm) |
|-----------------|----------------|-------------------|--------|-------|---------------|--------------|---------------|
| TPS22917DBVR    | SOT-23         | DBV               |      6 |  3000 |         208.0 |        191.0 |          35.0 |
| TPS22917DBVRG4  | SOT-23         | DBV               |      6 |  3000 |         210.0 |        185.0 |          35.0 |
| TPS22917DBVT    | SOT-23         | DBV               |      6 |   250 |         210.0 |        185.0 |          35.0 |
| TPS22917LDBVR   | SOT-23         | DBV               |      6 |  3000 |         210.0 |        185.0 |          35.0 |
| TPS22917LDBVR   | SOT-23         | DBV               |      6 |  3000 |         210.0 |        185.0 |          35.0 |
| TPS22917LDBVRG4 | SOT-23         | DBV               |      6 |  3000 |         210.0 |        185.0 |          35.0 |

<!-- image -->

SCALE 4.000

## SOT-23 - 1.45 mm max height

SMALL OUTLINE TRANSISTOR

<!-- image -->

## NOTES:

1. All linear dimensions are in millimeters. Any dimensions in parenthesis are for reference only. Dimensioning and tolerancing per ASME Y14.5M.
2. This drawing is subject to change without notice.
3. Body dimensions do not include mold flash or protrusion. Mold flash and protrusion shall not exceed 0.25 per side.
4. Leads 1,2,3 may be wider than leads 4,5,6 for package orientation.
5. Refernce JEDEC MO-178.

<!-- image -->

SMALL OUTLINE TRANSISTOR

<!-- image -->

NOTES: (continued)

6. Publication IPC-7351 may have alternate designs.
7. Solder mask tolerances between and around signal pads can vary based on board fabrication site.

<!-- image -->

## EXAMPLE STENCIL DESIGN

## SOT-23 - 1.45 mm max height

SMALL OUTLINE TRANSISTOR

<!-- image -->

SOLDER PASTE EXAMPLE BASED ON 0.125 mm THICK STENCIL SCALE:15X

4214840/G 08/2024

NOTES: (continued)

8. Laser cutting apertures with trapezoidal walls and rounded corners may offer better paste release. IPC-7525 may have alternate design recommendations.
9. Board assembly site may have different recommendations for stencil design.

<!-- image -->

## IMPORTANT NOTICE AND DISCLAIMER

TI PROVIDES TECHNICAL AND RELIABILITY DATA (INCLUDING DATASHEETS), DESIGN RESOURCES (INCLUDING REFERENCE DESIGNS), APPLICATION OR OTHER DESIGN ADVICE, WEB TOOLS, SAFETY INFORMATION, AND OTHER RESOURCES "AS IS" AND WITH ALL FAULTS, AND DISCLAIMS ALL WARRANTIES, EXPRESS AND IMPLIED, INCLUDING WITHOUT LIMITATION ANY IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE OR NON-INFRINGEMENT OF THIRD PARTY INTELLECTUAL PROPERTY RIGHTS.

These resources are intended for skilled developers designing with TI products. You are solely responsible for (1) selecting the appropriate TI products for your application, (2) designing, validating and testing your application, and (3) ensuring your application meets applicable standards, and any other safety, security, regulatory or other requirements.

These resources are subject to change without notice. TI grants you permission to use these resources only for development of an application that uses the TI products described in the resource. Other reproduction and display of these resources is prohibited. No license is granted to any other TI intellectual property right or to any third party intellectual property right. TI disclaims responsibility for, and you fully indemnify TI and its representatives against any claims, damages, costs, losses, and liabilities arising out of your use of these resources.

TI's products are provided subject to TI's Terms of Sale, TI's General Quality Guidelines, or other applicable terms available either on ti.com or provided in conjunction with such TI products. TI's provision of these resources does not expand or otherwise alter TI's applicable warranties or warranty disclaimers for TI products. Unless TI explicitly designates a product as custom or customer-specified, TI products are standard, catalog, general purpose devices.

TI objects to and rejects any additional or different terms you may propose.

IMPORTANT NOTICE

Copyright © 2026, Texas Instruments Incorporated Last updated 10/2025