<!-- image -->

DIODES

## Description

The 74LVC1G07 is a single buffer gate with an open-drain output. The device is designed for operation with a power supply range of 1.65V to 5.5V. The input is tolerant to 5.5V allowing this device to be used in a mixed voltage environment. The device is fully specified for partial power down applications using IOFF. The IOFF circuitry disables the output preventing damaging current backflow when the device is powered down. The open-drain output can be connected to other open drain outputs to implement active-low wired-OR or active-high wired-AND functions. The maximum sink current is 32mA.

## Features

- Wide Supply Voltage Range from 1.65 to 5.5V
- 24mA Sink Current at 3.3V
- CMOS Low Power Consumption
- IOFF Supports Partial-Power-Down Mode Operation
- Inputs Accept Up to 5.5V
- ESD Protection Tested per JESD 22
- Exceeds 2000-V Human Body Model (A114)
- Exceeds 1000-V Charged Device Model (C101)
- Latch-Up Exceeds 100mA per JESD 78, Class I
- Range of Package Options
- Direct Interface with TTL Levels
- Totally Lead-Free &amp; Fully RoHS Compliant (Notes 1 &amp; 2)
- Halogen and Antimony Free. "Green" Device (Note 3)
- For automotive applications requiring specific change control (i.e. parts qualified to AEC-Q100/101/200, PPAP capable, and manufactured in IATF 16949 certified facilities), please contact us or your local Diodes representative. https://www.diodes.com/quality/product-definitions/
- An Automotive-Compliant Part is Available Under Separate Datasheet (74LVC1G07Q)

## Notes:

1. No purposely added lead. Fully EU Directive 2002/95/EC (RoHS), 2011/65/EU (RoHS 2) &amp; 2015/863/EU (RoHS 3) compliant.
2. See https://www.diodes.com/quality/lead-free/ for more information about Diodes Incorporated's definitions of Halogen- and Antimony-free, "Green" and Lead-free.
3. Halogen- and Antimony-free "Green" products are defined as those which contain &lt;900ppm bromine, &lt;900ppm chlorine (&lt;1500ppm total Br + Cl) and &lt;1000ppm antimony compounds.

<!-- image -->

74LVC1G07

## SINGLE BUFFER/DRIVER WITH OPEN DRAIN OUTPUT

## Pin Assignments

<!-- image -->

Packages not to scale

## Applications

- Voltage Level Shifting
- General Purpose Logic
- Power Down Signal Isolation
- Wide Array of Products Such as
- PCs, Networking, Notebooks, Netbooks, PDAs
- Tablet Computers, E-Readers
- Computer Peripherals, Hard Drives, CD/DVD ROM
- TV, DVD, DVR, Set Top Box
- Cell Phones, Personal Navigation / GPS
- MP3 Players ,Cameras, Video Recorders

<!-- image -->

DIODES

## Pin Descriptions

| Pin Name   | Description    |
|------------|----------------|
| NC         | No Connection  |
| A          | Data Input     |
| GND        | Ground         |
| Y          | Data Output    |
| VCC        | Supply Voltage |

## Function Table

| Input   | Output   |
|---------|----------|
| A       | Y        |
| H       | Z        |
| L       | L        |

74LVC1G07

## Logic Diagram

<!-- image -->

## Absolute Maximum Ratings (Notes 4 &amp; 5) (@ TA = +25°C, unless otherwise specified.)

| Symbol   | Description                                               | Rating       | Unit   |
|----------|-----------------------------------------------------------|--------------|--------|
| ESD HBM  | Human Body Model ESD Protection                           | 2            | kV     |
| ESD CDM  | Charged Device Model ESD Protection                       | 1            | kV     |
| VCC      | Supply Voltage Range                                      | -0.5 to 6.5  | V      |
| VI       | Input Voltage Range                                       | -0.5 to 6.5  | V      |
| VO       | Voltage Applied to Output in High Impedance or IOFF State | -0.5 to 6.5  | V      |
| VO       | Voltage Applied to Output in High or Low State            | --0.5 to 6.5 | V      |
| IIK      | Input Clamp Current VI < 0                                | -50          | mA     |
| IOK      | Output Clamp Current                                      | -50          | mA     |
| IO       | Continuous Output Current                                 | 50           | mA     |
| ICC, IGN | Continuous Current Through VCC or GND                     | ±100         | mA     |
| TJ       | Operating Junction Temperature                            | -40 to +150  | °C     |
| TSTG     | Storage Temperature                                       | -65 to +150  | °C     |

Notes: 4. Stresses beyond the absolute maximum can result in immediate failure or reduced reliability. These are stress values and device operation should be within recommend values.

5. Forcing the maximum allowed voltage could cause a condition exceeding the maximum current or, conversely, forcing the maximum current could cause a condition exceeding the maximum voltage. The ratings of both current and voltage must be maintained within the controlled range.

<!-- image -->

DIODES

74LVC1G07

## Recommended Operating Conditions (Note 6) (@ TA = +25°C, unless otherwise specified.)

| Symbol   |                                    | Parameter                       | Min        | Max        | Unit   |
|----------|------------------------------------|---------------------------------|------------|------------|--------|
| VCC      | Operating Voltage                  | Operating                       | 1.65       | 5.5        | V      |
| VCC      | Operating Voltage                  | Data retention only             | 1.5        | -          | V      |
| VIH      | High-Level Input Voltage           | VCC = 1.65V to 1.95V            | 0.65 × VCC | -          | V      |
| VIH      | High-Level Input Voltage           | VCC = 2.3V to 2.7V              | 1.7        | -          | V      |
| VIH      | High-Level Input Voltage           | VCC = 3V to 3.6V                | 2          | -          | V      |
| VIH      | High-Level Input Voltage           | VCC = 4.5V to 5.5V              | 0.7 × VCC  | -          | V      |
| VIL      | Low-Level Input Voltage            | VCC = 1.65V to 1.95V            | -          | 0.35 × VCC | V      |
| VIL      | Low-Level Input Voltage            | VCC = 2.3V to 2.7V              | -          | 0.7        | V      |
| VIL      | Low-Level Input Voltage            | VCC = 3V to 3.6V                | -          | 0.8        | V      |
| VIL      | Low-Level Input Voltage            | VCC = 4.5V to 5.5V              | -          | 0.3 × VCC  | V      |
| VI       | Input Voltage                      | Input Voltage                   | 0          | 5.5        | V      |
| VO       | Output Voltage                     | Output Voltage                  | 0          | 5.5        | V      |
| IOL      | Low-Level Output Current           | VCC = 1.65V                     | -          | 4          | mA     |
| IOL      | Low-Level Output Current           | VCC = 2.3V                      | -          | 8          | mA     |
| IOL      | Low-Level Output Current           | VCC = 2.7V                      | -          | 12         | mA     |
| IOL      | Low-Level Output Current           | VCC = 3V                        | -          | 16         | mA     |
| IOL      | Low-Level Output Current           |                                 | -          | 24         | mA     |
| IOL      | Low-Level Output Current           | VCC = 4.5V                      | -          | 32         | mA     |
| Δt/ΔV    | Input Transition Rise or Fall Rate | VCC = 1.8V ± 0.15V, 2.5V ± 0.2V | -          | 20         | ns/V   |
| Δt/ΔV    | Input Transition Rise or Fall Rate | VCC = 3.3V ± 0.3V               | -          | 10         | ns/V   |
| Δt/ΔV    | Input Transition Rise or Fall Rate | VCC = 5V ± 0.5V                 | -          | 5          | ns/V   |
| TA       | Operating Free-Air Temperature     | -                               | -40        | +125       | °C     |

Note: 6. Unused inputs should be held at VCC or Ground.

<!-- image -->

DIODES

## Electrical Characteristics (All typical values are at VCC = 3.3V, TA = +25°C.)

| Symbol   | Parameter                  | Test Conditions         | VCC           | -40°C to +85°C - Min   | -40°C to +85°C - Typ   | -40°C to +85°C - Max   | -40°C to +125°C - Min   | -40°C to +125°C - Max   | Unit   |
|----------|----------------------------|-------------------------|---------------|------------------------|------------------------|------------------------|-------------------------|-------------------------|--------|
| VOL      | Low Level Output Voltage   | IOL = 100μA             | 1.65V to 5.5V | -                      | -                      | 0.1                    | -                       | 0.1                     | V      |
| VOL      | Low Level Output Voltage   | IOL = 4mA               | 1.65V         | -                      | -                      | 0.45                   | -                       | 0.45                    | V      |
| VOL      | Low Level Output Voltage   | IOL = 8mA               | 2.3V          | -                      | -                      | 0.3                    | -                       | 0.3                     | V      |
| VOL      | Low Level Output Voltage   | IOL = 12mA              | 2.7V          | -                      | -                      | 0.4                    | -                       | 0.6                     | V      |
| VOL      | Low Level Output Voltage   | IOL = 16mA              | 3V            | -                      | -                      | 0.4                    | -                       | 0.4                     | V      |
| VOL      | Low Level Output Voltage   | IOL = 24mA              | 3V            | -                      | -                      | 0.55                   | -                       | 0.55                    | V      |
| VOL      | Low Level Output Voltage   | IOL = 32mA              | 4.5V          | -                      | -                      | 0.55                   | -                       | 0.55                    | V      |
| II       | Input Current              | VI = 5.5V or GND        | 0 to 5.5V     | -                      | ±0.1                   | ±5                     | -                       | ±5                      | μA     |
| IOFF     | Power Down Leakage Current | VI or VO = 5.5V         | 0V            | -                      | -                      | ±10                    | -                       | ±10                     | μA     |
| ICC      | Supply Current             | VI = 5.5V or GND IO = 0 | 5.5V          | -                      | 0.1                    | 10                     | -                       | 10                      | μA     |
| ΔICC     | Additional Supply Current  | Input at VCC - 0.6V     | 3V to 5.5V    | -                      | -                      | 500                    | -                       | 500                     | μA     |
| CI       | Input Capacitance          | VI = VCC or GND         | 3.3V          | -                      | 5                      | -                      | -                       | -                       | pF     |

## Package Characteristics (All typical values are at VCC = 3.3V, TA = +25°C.)

| Symbol   | Parameter                              | Test Conditions       | VCC      | Min   |   Typ | Max   | Unit   |
|----------|----------------------------------------|-----------------------|----------|-------|-------|-------|--------|
| θJA      | Thermal Resistance Junction-to-Ambient | SOT25                 | (Note 7) | -     |   204 | -     | °C/W   |
| θJA      | Thermal Resistance Junction-to-Ambient | SOT353                | (Note 7) | -     |   371 | -     | °C/W   |
| θJA      | Thermal Resistance Junction-to-Ambient | SOT553                | (Note 7) | -     |   231 | -     | °C/W   |
| θJA      | Thermal Resistance Junction-to-Ambient | X2-DFN0808-4          | (Note 7) | -     |   400 | -     | °C/W   |
| θJA      | Thermal Resistance Junction-to-Ambient | X1-DFN1010-6 (Type B) | (Note 7) | -     |   435 | -     | °C/W   |
| θJA      | Thermal Resistance Junction-to-Ambient | X2-DFN1010-6          | (Note 7) | -     |   445 | -     | °C/W   |
| θJA      | Thermal Resistance Junction-to-Ambient | X2-DFN1409-6          | (Note 7) | -     |   470 | -     | °C/W   |
| θJA      | Thermal Resistance Junction-to-Ambient | X2-DFN1410-6          | (Note 7) | -     |   460 | -     | °C/W   |
| θJC      | Thermal Resistance Junction-to-Case    | SOT25                 | (Note 7) | -     |    52 | -     | °C/W   |
| θJC      | Thermal Resistance Junction-to-Case    | SOT353                | (Note 7) | -     |   143 | -     | °C/W   |
| θJC      | Thermal Resistance Junction-to-Case    | SOT553                | (Note 7) | -     |   105 | -     | °C/W   |
| θJC      | Thermal Resistance Junction-to-Case    | X2-DFN0808-4          | (Note 7) | -     |   225 | -     | °C/W   |
| θJC      | Thermal Resistance Junction-to-Case    | X1-DFN1010-6 (Type B) | (Note 7) | -     |   250 | -     | °C/W   |
| θJC      | Thermal Resistance Junction-to-Case    | X2-DFN1010-6          | (Note 7) | -     |   250 | -     | °C/W   |
| θJC      | Thermal Resistance Junction-to-Case    | X2-DFN1409-6          | (Note 7) | -     |   275 | -     | °C/W   |
| θJC      | Thermal Resistance Junction-to-Case    | X2-DFN1410-6          | (Note 7) | -     |   265 | -     | °C/W   |

Note: 7. Test condition for each of the 8 package types: Device mounted on FR-4 substrate PC board, 2oz copper, with minimum recommended pad layout.

<!-- image -->

DIODES

74LVC1G07

## Switching Characteristics

Figure 1 Typical Values at TA = +25°C and nominal voltages 1.8V, 2.5V, 2.7V, 3.3V, and 5.0V.

| Parameter   | From - Input   | To - Output   | VCC          |   TA = -40°C to +85°C - Min |   TA = -40°C to +85°C - Typ |   TA = -40°C to +85°C - Max |   TA = -40°C to +125°C - Min |   Unit - Max |    |
|-------------|----------------|---------------|--------------|-----------------------------|-----------------------------|-----------------------------|------------------------------|--------------|----|
| tPD         | A or B         | Y             | 1.8V ± 0.15V |                         1.0 |                         3.0 |                         6.5 |                          1.0 |          8.5 | ns |
| tPD         | A or B         | Y             | 2.5V ± 0.2V  |                         0.5 |                         1.9 |                         4.0 |                          0.5 |          5.5 | ns |
| tPD         | A or B         | Y             | 2.7V         |                         0.5 |                         2.5 |                         4.5 |                          0.5 |          6.0 | ns |
| tPD         | A or B         | Y             | 3.3 V ± 0.3V |                         0.5 |                         2.3 |                         4.0 |                          0.5 |          5.5 | ns |
| tPD         | A or B         | Y             | 5.0V ± 0.5V  |                         0.5 |                         1.7 |                         3.0 |                          0.5 |          4.0 | ns |

## Operating Characteristics

TA = +25°C

| Parameter   | Test Conditions               |           |   VCC = 1.8V - Typ |   VCC = 2.5V - Typ |   VCC = 3.3V - Typ |   VCC = 5V - Typ | Unit   |
|-------------|-------------------------------|-----------|--------------------|--------------------|--------------------|------------------|--------|
| CPD         | Power Dissipation Capacitance | f = 10MHz |                  3 |                  3 |                  4 |                6 | pF     |

<!-- image -->

DIODES

74LVC1G07

## Parameter Measurement Information

<!-- image -->

| TEST               | Condition   |
|--------------------|-------------|
| tPLZ (Notes D & F) | VLOAD       |
| tPZL (Notes D & E) | VLOAD       |

| VCC        | Inputs - VI   | Inputs - tR/tF   | VM    | VLOAD   | CL   | RL   | V∆    |
|------------|---------------|------------------|-------|---------|------|------|-------|
| 1.8V±0.15V | VCC           | ≤2ns             | VCC/2 | 2 × VCC | 30pF | 1kΩ  | 0.15V |
| 2.5V±0.2V  | VCC           | ≤2ns             | VCC/2 | 2 × VCC | 30pF | 500Ω | 0.15V |
| 2.7V       | 2.7V          | ≤2.5ns           | 1.5V  | 6V      | 50pF | 500Ω | 0.3V  |
| 3.3V±0.3V  | 3V            | ≤2.5ns           | 1.5V  | 6V      | 50pF | 500Ω | 0.3V  |
| 5V±0.5V    | VCC           | ≤2.5ns           | VCC/2 | 2 × VCC | 50pF | 500Ω | 0.3V  |

<!-- image -->

Figure 1. Load Circuit and Voltage Waveforms

<!-- image -->

## Notes:

A. Includes test lead and test apparatus capacitance.

- B. All pulses are supplied at pulse repetition rate ≤ 10MHz.
- C. The inputs are measured one at a time with one transition per measurement.
- D. For the open drain device tPLZ and tPZL are the same as tPD.
- E. tPZL is measured at VM.

F. tPLZ is measured at VOL + V∆.

Pulse Duration DIODES

<!-- image -->

74LVC1G07

## Ordering Information (Note 8)

## 74 LVC 1G 07 XXX - 7

Logic Device Function

## Package

Packing

74 : Logic Prefix

LVC : 1.65V to 5.5V

Logic Family

1G : One Gate

07 : 1-Input Buffer with open drain output

7 : 7" Tape &amp; Reel

W5 : SOT25

SE : SOT353

Z : SOT553

FS3 : X2-DFN0808-4

FW5 : X1-DFN1010-6 (Type B)

FW4 : X2-DFN1010-6

FX4 : X2- DFN1409-6

FZ4 : X2- DFN1410-6

| Part Number    | Package - Code   | Package - (Notes 9 & 10)            | 7" Tape and Reel - Quantity   |   7" Tape and Reel - Part Number Suffix |
|----------------|------------------|-------------------------------------|-------------------------------|-----------------------------------------|
| 74LVC1G07W5-7  | W5               | SOT25                               | 3,000/Tape & Reel             |                                      -7 |
| 74LVC1G07SE-7  | SE               | SOT353                              | 3,000/Tape & Reel             |                                      -7 |
| 74LVC1G07Z-7   | Z                | SOT553                              | 4,000/Tape & Reel             |                                      -7 |
| 74LVC1G07FS3-7 | FS3              | X2-DFN0808-4                        | 5,000/Tape & Reel             |                                      -7 |
| 74LVC1G07FW5-7 | FW5              | X1-DFN1010-6 (Type B)               | 5,000/Tape & Reel             |                                      -7 |
| 74LVC1G07FW4-7 | FW4              | X2-DFN1010-6                        | 5,000/Tape & Reel             |                                      -7 |
| 74LVC1G07FX4-7 | FX4              | X2-DFN1409-6 Chip scale alternative | 5,000/Tape & Reel             |                                      -7 |
| 74LVC1G07FZ4-7 | FZ4              | X2-DFN1410-6                        | 5,000/Tape & Reel             |                                      -7 |

## Notes:

8. For packaging details, go to our website at https://www.diodes.com/design/support/packaging/diodes-packaging/.

9. Pad layout as shown in Diodes Incorporated's package outline PDFs, which can be found on our website at http://www.diodes.com/package-outlines.html. 10. The taping orientation is located on our website at https://www.diodes.com/assets/Packaging-Support-Docs/ap02007.pdf.

<!-- image -->

DIODES

74LVC1G07

## Marking Information

## (1) SOT25, SOT353 and SOT553

<!-- image -->

| Part Number   | Package   | Identification Code   |
|---------------|-----------|-----------------------|
| 74LVC1G07W5-7 | SOT25     | UN                    |
| 74LVC1G07SE-7 | SOT353    | UN                    |
| 74LVC1G07Z-7  | SOT553    | UN                    |

<!-- image -->

| Part Number    | Package               | Identification Code   |
|----------------|-----------------------|-----------------------|
| 74LVC1G07FS3-7 | X2-DFN0808-4          | WN                    |
| 74LVC1G07FW5-7 | X1-DFN1010-6 (Type B) | V6                    |
| 74LVC1G07FW4-7 | X2-DFN1010-6          | UN                    |
| 74LVC1G07FX4-7 | X2-DFN1409-6          | ME                    |
| 74LVC1G07FZ4-7 | X2-DFN1410-6          | UN                    |

## (2) DFN Packages

<!-- image -->

DIODES

74LVC1G07

## Package Outline Dimensions

Please see http://www.diodes.com/package-outlines.html for the latest version.

## (1) Package Type: SOT25

<!-- image -->

## (2) Package Type: SOT353

<!-- image -->

| SOT25 - Dim   | SOT25 - Min   | SOT25 - Max   | SOT25 - Typ   |
|---------------|---------------|---------------|---------------|
| A             | 0.35          | 0.50          | 0.38          |
| B             | 1.50          | 1.70          | 1.60          |
| C             | 2.70          | 3.00          | 2.80          |
| D             | -             | -             | 0.95          |
| H             | 2.90          | 3.10          | 3.00          |
| J             | 0.013         | 0.10          | 0.05          |
| K             | 1.00          | 1.30          | 1.10          |
| L             | 0.35          | 0.55          | 0.40          |
| M             | 0.10          | 0.20          | 0.15          |
| N             | 0.70          | 0.80          | 0.75          |
| α All         | 0° Dimensions | 8° in         | - mm          |

| SOT353 - Dim         | SOT353 - Min         | SOT353 - Max         | SOT353 - Typ         |
|----------------------|----------------------|----------------------|----------------------|
| A1                   | 0.00                 | 0.10                 | 0.05                 |
| A2                   | 0.90                 | 1.00                 | 0.95                 |
| b                    | 0.10                 | 0.30                 | 0.25                 |
| c                    | 0.10                 | 0.22                 | 0.11                 |
| D                    | 1.80                 | 2.20                 | 2.15                 |
| E                    | 2.00                 | 2.20                 | 2.10                 |
| E1                   | 1.15                 | 1.35                 | 1.30                 |
| e                    | 0.650 BSC            | 0.650 BSC            | 0.650 BSC            |
| F                    | 0.40                 | 0.45                 | 0.425                |
| L                    | 0.25                 | 0.40                 | 0.30                 |
| a                    | 0°                   | 8°                   | --                   |
| All Dimensions in mm | All Dimensions in mm | All Dimensions in mm | All Dimensions in mm |

<!-- image -->

DIODES

## Package Outline Dimensions (continued)

Please see http://www.diodes.com/package-outlines.html for the latest version.

## (3) Package Type: SOT553

<!-- image -->

## (4) Package Type: X2-DFN0808-4

<!-- image -->

| SOT553 - Dim         | SOT553 - Min         | SOT553 - Max         | SOT553 - Typ         |
|----------------------|----------------------|----------------------|----------------------|
| A                    | 0.55                 | 0.62                 | 0.60                 |
| b                    | 0.15                 | 0.30                 | 0.20                 |
| c                    | 0.10                 | 0.18                 | 0.15                 |
| D                    | 1.50                 | 1.70                 | 1.60                 |
| E                    | 1.55                 | 1.70                 | 1.60                 |
| E1                   | 1.10                 | 1.25                 | 1.20                 |
| e                    | 0.50 BSC             | 0.50 BSC             | 0.50 BSC             |
| e1                   | 1.00 BSC             | 1.00 BSC             | 1.00 BSC             |
| F                    | 0.00                 | 0.10                 | --                   |
| L                    | 0.10                 | 0.30                 | 0.20                 |
| a                    | 6°                   | 8°                   | 7°                   |
| All Dimensions in mm | All Dimensions in mm | All Dimensions in mm | All Dimensions in mm |

| X2-DFN0808-4 - Dim   | X2-DFN0808-4 - Min   | X2-DFN0808-4 - Max   | X2-DFN0808-4 - Typ   |
|----------------------|----------------------|----------------------|----------------------|
| A                    | 0.25                 | 0.35                 | 0.30                 |
| A1                   | 0                    | 0.04                 | 0.02                 |
| A3                   | -                    | -                    | 0.13                 |
| b                    | 0.17                 | 0.27                 | 0.22                 |
| D                    | 0.75                 | 0.85                 | 0.80                 |
| D2                   | 0.15                 | 0.35                 | 0.25                 |
| E                    | 0.75                 | 0.85                 | 0.80                 |
| E2                   | 0.15                 | 0.35                 | 0.25                 |
| e                    | -                    | -                    | 0.48                 |
| k                    | 0.20                 | -                    | -                    |
| L                    | 0.17                 | 0.27                 | 0.22                 |
| L1                   | 0.02                 | 0.12                 | 0.07                 |
| z                    | -                    | -                    | 0.05                 |
| All Dimensions in mm | All Dimensions in mm | All Dimensions in mm | All Dimensions in mm |

<!-- image -->

DIODES

## Package Outline Dimensions (continued)

Please see http://www.diodes.com/package-outlines.html for the latest version.

## (5) Package Type: X1-DFN1010-6 (Type B)

<!-- image -->

## (6) Package Type: X2-DFN1010-6

<!-- image -->

| X1-DFN1010-6 (Type B) - Dim   | X1-DFN1010-6 (Type B) - Min   | X1-DFN1010-6 (Type B) - Max   | X1-DFN1010-6 (Type B) - Typ   |
|-------------------------------|-------------------------------|-------------------------------|-------------------------------|
| A                             | -                             | 0.50                          | 0.39                          |
| A1                            | -                             | 0.04                          | -                             |
| b                             | 0.12                          | 0.20                          | 0.15                          |
| D                             | 0.95                          | 1.050                         | 1.00                          |
| E                             | 0.95                          | 1.050                         | 1.00                          |
| e                             | 0.35 BSC                      | 0.35 BSC                      | 0.35 BSC                      |
| e1                            | 0.55 BSC                      | 0.55 BSC                      | 0.55 BSC                      |
| L3                            | 0.27                          | 0.30                          | 0.30                          |
| L3a                           | 0.32                          | 0.40                          | 0.35                          |
| All Dimensions in mm          | All Dimensions in mm          | All Dimensions in mm          | All Dimensions in mm          |

| X2-DFN1010-6 - Dim   | X2-DFN1010-6 - Min   | X2-DFN1010-6 - Max   | X2-DFN1010-6 - Typ   |
|----------------------|----------------------|----------------------|----------------------|
| A                    | -                    | 0.40                 | 0.39                 |
| A1                   | 0.00                 | 0.05                 | 0.02                 |
| A3                   | -                    | -                    | 0.13                 |
| b                    | 0.14                 | 0.20                 | 0.17                 |
| b1                   | 0.05                 | 0.15                 | 0.10                 |
| D                    | 0.95                 | 1.05                 | 1.00                 |
| E                    | 0.95                 | 1.05                 | 1.00                 |
| e                    | -                    | -                    | 0.35                 |
| L                    | 0.35                 | 0.45                 | 0.40                 |
| K                    | 0.15                 | -                    | -                    |
| Z                    | - Dimensions         | - in                 | 0.065                |

<!-- image -->

DIODES

74LVC1G07

## Package Outline Dimensions (continued)

Please see http://www.diodes.com/package-outlines.html for the latest version.

## (7) Package Type: X2-DFN1409-6

<!-- image -->

## (8) Package Type: X2-DFN1410-6

<!-- image -->

| X2-DFN1409-6 - Dim   | X2-DFN1409-6 - Min   | X2-DFN1409-6 - Max   | X2-DFN1409-6 - Typ   |
|----------------------|----------------------|----------------------|----------------------|
| A                    | -                    | 0.40                 | 0.39                 |
| A1                   | 0                    | 0.05                 | 0.02                 |
| A3                   | -                    | -                    | 0.13                 |
| Ø                    | 0.20                 | 0.30                 | 0.25                 |
| D                    | 1.35                 | 1.45                 | 1.40                 |
| E                    | 0.85                 | 0.95                 | 0.90                 |
| e1                   | -                    | -                    | 0.50                 |
| e2                   | -                    | -                    | 0.50                 |
| Z1                   | -                    | -                    | 0.075                |
| Z2 All               | - Dimensions         | -                    | 0.075 mm             |

| X2-DFN1410-6 - Dim   | X2-DFN1410-6 - Min   | X2-DFN1410-6 - Max   | X2-DFN1410-6 - Typ   |
|----------------------|----------------------|----------------------|----------------------|
| A                    | --                   | 0.40                 | 0.39                 |
| A1                   | 0.00                 | 0.05                 | 0.02                 |
| A3                   | --                   | --                   | 0.13                 |
| b                    | 0.15                 | 0.25                 | 0.20                 |
| D                    | 1.35                 | 1.45                 | 1.40                 |
| E                    | 0.95                 | 1.05                 | 1.00                 |
| e                    | --                   | --                   | 0.50                 |
| L                    | 0.25                 | 0.35                 | 0.30                 |
| Z                    | --                   | --                   | 0.10                 |
| Z1                   | 0.045                | 0.105                | 0.075                |
| All Dimensions in mm | All Dimensions in mm | All Dimensions in mm | All Dimensions in mm |

<!-- image -->

DIODES

## Suggested Pad Layout

Please see http://www.diodes.com/package-outlines.html for the latest version.

## (1) Package Type: SOT25

<!-- image -->

## (2) Package Type: SOT353

<!-- image -->

## (3) Package Type: SOT553

<!-- image -->

| Dimensions   |   Value |
|--------------|---------|
| Z            |    3.20 |
| G            |    1.60 |
| X            |    0.55 |
| Y            |    0.80 |
| C1           |    2.40 |
| C2           |    0.95 |

| Dimensions   |   Value (in mm) |
|--------------|-----------------|
| C            |           0.650 |
| C1           |           1.900 |
| G            |           1.300 |
| X            |           0.420 |
| X1           |           1.720 |
| Y            |           0.600 |
| Y1           |           2.500 |

| Dimensions   |   Value |
|--------------|---------|
| Z            |     2.2 |
| G            |     1.2 |
| X            |   0.375 |
| Y            |     0.5 |
| C1           |     1.7 |
| C2           |     0.5 |

<!-- image -->

DIODES

## Suggested Pad Layout (continued)

Please see http://www.diodes.com/package-outlines.html for the latest version.

## (4) Package Type: X2-DFN0808-4

<!-- image -->

## (5) Package Type: X1-DFN1010-6 (Type B)

<!-- image -->

## (6) Package Type: X2-DFN1010-6

<!-- image -->

| Dimensions   |   Value |
|--------------|---------|
| C            |   0.480 |
| X            |   0.320 |
| X1           |   0.300 |
| X2           |   0.106 |
| X3           |   0.800 |
| Y            |   0.320 |
| Y1           |   0.300 |
| Y2           |   0.106 |
| Y3           |   0.900 |

| Dimensions   |   Value (in mm) |
|--------------|-----------------|
| C            |           0.350 |
| G            |           0.150 |
| G1           |           0.150 |
| X            |           0.200 |
| X1           |           0.900 |
| Y            |           0.500 |
| Y1           |           0.525 |
| Y2           |           0.475 |
| Y3           |           1.150 |

| Dimensions   |   Value (in mm) |
|--------------|-----------------|
| C            |           0.350 |
| G            |           0.150 |
| X            |           0.200 |
| X1           |           0.900 |
| Y            |           0.550 |
| Y1           |           1.250 |

<!-- image -->

DIODES

74LVC1G07

## Suggested Pad Layout (continued)

Please see http://www.diodes.com/package-outlines.html for the latest version.

## (7) Package Type: X2-DFN1409-6

<!-- image -->

## (8) Package Type: X2-DFN1410-6

<!-- image -->

| Dimensions   |   Value (in mm) |
|--------------|-----------------|
| C            |           1.000 |
| C1           |           0.500 |
| D            |           0.300 |
| G            |           0.200 |
| G1           |           0.200 |
| X            |           0.400 |
| Y            |           0.150 |

| Dimensions   |   Value (in mm) |
|--------------|-----------------|
| C            |           0.500 |
| G            |           0.250 |
| X            |           0.250 |
| X1           |           1.250 |
| Y            |           0.525 |
| Y1           |           1.250 |

<!-- image -->

DIODES

74LVC1G07

## Mechanical Data

## SOT25

- Moisture Sensitivity: Level 1 per J-STD-020
- Terminals: Finish - Mate Tin Plated Leads, Solderable per MIL-STD-202, Method 208
- Weight: 0.016 grams (Approximate)

## SOT353

- Moisture Sensitivity: Level 1 per J-STD-020
- Terminals: Finish - Mate Tin Plated Leads, Solderable per MIL-STD-202, Method 208
- Weight: 0.006 grams (Approximate)

## SOT553

- Moisture Sensitivity: Level 1 per J-STD-020
- Terminals: Finish - Mate Tin Plated Leads, Solderable per MIL-STD-202, Method 208
- Weight: 0.003 grams (Approximate)

## X2-DFN0808-4

- Moisture Sensitivity: Level 1 per J-STD-020
- Terminals: Finish - NiPdAu Nickel Palladium Gold, Solderable per MIL-STD-202, Method 208
- Weight: 0.001 grams (Approximate)

## X1-DFN1010-6 (Type B)

- Moisture Sensitivity: Level 1 per J-STD-020
- Terminals: Finish - NiPdAu Nickel Palladium Gold, Solderable per MIL-STD-202, Method 208
- Weight: 0.001 grams (Approximate)

## X2-DFN1010-6

- Moisture Sensitivity: Level 1 per J-STD-020
- Terminals: Finish - NiPdAu Nickel Palladium Gold, Solderable per MIL-STD-202, Method 208
- Weight: 0.001 grams (Approximate)

## X2-DFN1409-6

- Moisture Sensitivity: Level 1 per J-STD-020
- Terminals: Finish - NiPdAu Nickel Palladium Gold, Solderable per MIL-STD-202, Method 208
- Weight: 0.002 grams (Approximate)

## X2-DFN1410-6

- Moisture Sensitivity: Level 1 per J-STD-020
- Terminals: Finish - NiPdAu Nickel Palladium Gold, Solderable per MIL-STD-202, Method 208
- Weight: 0.002 grams (Approximate)

<!-- image -->

DIODES

74LVC1G07

## IMPORTANT NOTICE

1. DIODES INCORPORATED AND ITS SUBSIDIARIES ("DIODES") MAKE NO WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, WITH REGARDS TO ANY INFORMATION CONTAINED IN THIS DOCUMENT, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE OR NON-INFRINGEMENT OF THIRD PARTY INTELLECTUAL PROPERTY RIGHTS (AND THEIR EQUIVALENTS UNDER THE LAWS OF ANY JURISDICTION).
2. The Information contained herein is for informational purpose only and is provided only to illustrate the operation of Diodes products described herein and application examples. Diodes does not assume any liability arising out of the application or use of this document or any product described herein. This document is intended for skilled and technically trained engineering customers and users who design with Diodes products. Diodes products may be used to facilitate safety-related applications; however, in all instances customers and users are responsible for (a) selecting the appropriate Diodes products for their applications, (b) evaluating the suitability of the Diodes products for their intended applications, (c) ensuring their applications, which incorporate Diodes products, comply the applicable legal and regulatory requirements as well as safety and functional-safety related standards, and (d) ensuring they design with appropriate safeguards (including testing, validation, quality control techniques, redundancy, malfunction prevention, and appropriate treatment for aging degradation) to minimize the risks associated with their applications.
3. Diodes assumes no liability for any application-related information, support, assistance or feedback that may be provided by Diodes from time to time. Any customer or user of this document or products described herein will assume all risks and liabilities associated with such use, and will hold Diodes and all companies whose products are represented herein or on Diodes' websites, harmless against all damages and liabilities.
4. Products described herein may be covered by one or more United States, international or foreign patents and pending patent applications. Product names and markings noted herein may also be covered by one or more United States, international or foreign trademarks and trademark applications. Diodes does not convey any license under any of its intellectual property rights or the rights of any third parties (including third parties whose products and services may be described in this document or on Diodes' website) under this document.
5. Diodes products are provided subject to Diodes' Standard Terms and Conditions of Sale (https://www.diodes.com/about/company/terms-and-conditions/terms-and-conditions-of-sales/) or other applicable terms. This document does not alter or expand the applicable warranties provided by Diodes. Diodes does not warrant or accept any liability whatsoever in respect of any products purchased through unauthorized sales channel.
6. Diodes products and technology may not be used for or incorporated into any products or systems whose manufacture, use or sale is prohibited under any applicable laws and regulations. Should customers or users use Diodes products in contravention of any applicable laws or regulations, or for any unintended or unauthorized application, customers and users will (a) be solely responsible for any damages, losses or penalties arising in connection therewith or as a result thereof, and (b) indemnify and hold Diodes and its representatives and agents harmless against any and all claims, damages, expenses, and attorney fees arising out of, directly or indirectly, any claim relating to any noncompliance with the applicable laws and regulations, as well as any unintended or unauthorized application.
7. While efforts have been made to ensure the information contained in this document is accurate, complete and current, it may contain technical inaccuracies, omissions and typographical errors. Diodes does not warrant that information contained in this document is error-free and Diodes is under no obligation to update or otherwise correct this information. Notwithstanding the foregoing, Diodes reserves the right to make modifications, enhancements, improvements, corrections or other changes without further notice to this document and any product described herein. This document is written in English but may be translated into multiple languages for reference. Only the English version of this document is the final and determinative format released by Diodes.
8. Any unauthorized copying, modification, distribution, transmission, display or other use of this document (or any portion hereof) is prohibited. Diodes assumes no responsibility for any losses incurred by the customers or users or any third parties arising from any such unauthorized use.

Copyright © 2021 Diodes Incorporated

www.diodes.com