<!-- image -->

DIODES

## Description

The AP2127 Series are positive voltage regulator ICs fabricated by CMOS process.

The AP2127 Series have features of low dropout voltage, low noise, high output voltage accuracy, and low current consumption which make them ideal for use in various battery-powered devices.

The AP2127 has 1.0V, 1.2V, 1.5V, 1.8V, 2.5V, 2.8V, 3.0V, 3.3V, 4.2V, and 4.75V fixed voltage versions and 0.8V to 5.5V adjustable voltage versions.

The AP2127 Series are available in SOT-23 (for fixed versions only), SOT-23-3 (for fixed versions only), SOT-23-5, SOT-89 (for fixed versions only) packages.

## Features

- Wide Operating Voltage: 2.5V to 6V
- High Output Voltage Accuracy: ±2%
- High Ripple Rejection: 68dB @ f = 1kHz, 54dB @ f = 10kHz
- Low Standby Current: 0.1μA
- Low Dropout Voltage: 170mV @ 300mA for VOUT = 3.3V, 140mV @ 300mA for VOUT = 4.75V
- Low Quiescent Current: 60μA Typical
- Low Output Noise: 60μVRMS @VOUT = 0.8V
- Short Current Limit: 50mA
- Over Temperature Protection
- Compatible with Low ESR Ceramic Capacitor: 1μF for CIN and COUT
- Excellent Line/Load Regulation
- Soft Start Time: 50μs
- Auto Discharge Resistance: RDS(ON) = 60Ω
- Totally Lead-Free &amp; Fully RoHS Compliant (Notes 1 &amp; 2)
- Halogen and Antimony Free. "Green" Device (Note 3)

## Notes:

1. No purposely added lead. Fully EU Directive 2002/95/EC (RoHS) &amp; 2011/65/EU (RoHS 2) compliant.
2. See http://www.diodes.com/quality/lead\_free.html for more information about Diodes Incorporated's definitions of Halogen- and Antimony-free, "Green" and Lead-free.
3. Halogen- and Antimony-free "Green" products are defined as those which contain &lt;900ppm bromine, &lt;900ppm chlorine (&lt;1500ppm total Br + Cl) and &lt;1000ppm antimony compounds.

<!-- image -->

AP2127

## 300mA HIGH SPEED, EXTREMELY LOW NOISE CMOS LDO REGULATOR

## Pin Assignments

(Top View)

(Top View)

<!-- image -->

SOT-23/SOT-23-3

(Top View)

<!-- image -->

SOT-89

<!-- image -->

## Applications

- Datacom
- Notebook Computers
- Mother Board

<!-- image -->

DIODES

## Typical Applications Circuit

VIN

O

1

3

CIN

1µF

VIN

VOUT

AP2127

Shutdown

GND

ADJ

2

VOUT = 0.8(1+R1/R2)V

<!-- image -->

For Fixed Voltage Versions

5

4

W

WW

R1

R2

●

VOUT

O

COUT

1µF

<!-- image -->

DIODES

## Pin Descriptions

| Pin Name   | Pin Number - SOT-23 SOT-23-3   | Pin Number - SOT-23-5   | Pin Number - SOT-89   | Function                                                       |
|------------|--------------------------------|-------------------------|-----------------------|----------------------------------------------------------------|
| VIN        | 3                              | 1                       | 2                     | Power Input                                                    |
| VOUT       | 2                              | 5                       | 3                     | Power Output                                                   |
| GND        | 1                              | 2                       | 1                     | Ground                                                         |
| NC/ADJ     | -                              | 4                       | -                     | No Connection / VOUT feedback input, connect resistor divider. |
| Shutdown   | -                              | 3                       | -                     | Enable Input.                                                  |
| PAD        | -                              | -                       | -                     | Exposed PAD for thermal performance improvement connect to GND |

## Functional Block Diagram

Adjustable Version (SOT-23-5 Package)

<!-- image -->

<!-- image -->

DIODES

AP2127

## Absolute Maximum Ratings (Note 4) (@TA = +25°C, unless otherwise specified.)

| Symbol   | Parameter                                | Value            | Value            | Unit   |
|----------|------------------------------------------|------------------|------------------|--------|
| VIN      | Input Voltage                            | 6.5              | 6.5              | V      |
| VCE      | Shutdown Input Voltage                   | -0.3 to VIN +0.3 | -0.3 to VIN +0.3 | V      |
| IOUT     | Output Current                           | 450              | 450              | mA     |
| TJ       | Junction Temperature                     | +150             | +150             | °C     |
| TSTG     | Storage Temperature Range                | -65 to +150      | -65 to +150      | °C     |
| TLEAD    | Lead Temperature (Soldering, 10sec)      | +260             | +260             | °C     |
| θJA      | Thermal Resistance (Junction to Ambient) | SOT-23           | 180              | °C/W   |
| θJA      | Thermal Resistance (Junction to Ambient) | SOT-23-3         | 250              | °C/W   |
| θJA      | Thermal Resistance (Junction to Ambient) | SOT-23-5         | 250              | °C/W   |
| θJA      | Thermal Resistance (Junction to Ambient) | SOT-89           | 100              | °C/W   |
| ESD      | ESD (Human Body Model)                   | 6000             | 6000             | V      |
| ESD      | ESD (Machine Model)                      | 200              | 200              | V      |

Note: 4. Stresses greater than those listed under "Absolute Maximum Ratings" may cause permanent damage to the device. These are stress ratings only, and functional operation of the device at these or any other conditions beyond those indicated under "Recommended Operating Conditions" is not implied. Exposure to "Absolute Maximum Ratings" for extended periods may affect device reliability.

## Recommended Operating Conditions (@TA = +25°C, unless otherwise specified.)

| Symbol   | Parameter                           |   Min |   Max | Unit   |
|----------|-------------------------------------|-------|-------|--------|
| VIN      | Input Voltage                       |   2.5 |     6 | V      |
| TA       | Operating Ambient Temperature Range |   -40 |   +85 | °C     |

<!-- image -->

DIODES

AP2127

Electrical Characteristics (VIN = 2.5V (for 0.8V to 1.8V voltage versions), VIN = VOUT +1V (for 2.5V to 4.75V voltage versions), VIN = 6V @ VOUT = 4.75V, TA = +25°C, CIN = 1μF, COUT = 1μF, Bold typeface applies over -40°C ≤ TA ≤ +85°C, unless otherwise specified.)

| Symbol         | Parameter                              | Conditions                                        | Conditions                                        | Min        | Typ   | Max         | Unit   |
|----------------|----------------------------------------|---------------------------------------------------|---------------------------------------------------|------------|-------|-------------|--------|
| VREF           | Reference Voltage                      | VIN = VOUT +1V 1mA ≤ IOUT ≤ 300mA                 | VIN = VOUT +1V 1mA ≤ IOUT ≤ 300mA                 | 0.784      | 0.8   | 0.816       | V      |
| VOUT           | Output Voltage                         | VIN = VOUT +1V 1mA ≤ IOUT ≤ 300mA                 | VIN = VOUT +1V 1mA ≤ IOUT ≤ 300mA                 | 98% x VOUT | -     | 102% x VOUT | V      |
| VIN            | Input Voltage                          | -                                                 | -                                                 | 2.5        | -     | 6           | V      |
| IOUT(MAX)      | Maximum Output Current                 | VIN - VOUT = 1V VOUT = 0.98 x VOUT                | VIN - VOUT = 1V VOUT = 0.98 x VOUT                | 300        | 400   | -           | mA     |
| ΔVOUT          | Load Regulation                        | VIN - VOUT = 1V 1mA ≤ IOUT ≤ 300mA                | VIN - VOUT = 1V 1mA ≤ IOUT ≤ 300mA                | -          | 4     | 10          | mV     |
| ΔVOUT          | Line Regulation                        | VOUT + 0.5V ≤ VIN ≤ 6V IOUT = 30mA                | VOUT + 0.5V ≤ VIN ≤ 6V IOUT = 30mA                | -          | 0.5   | 5           | mV     |
| VDROP          | Dropout Voltage                        | VOUT = 1.0V, IOUT = 300mA                         | VOUT = 1.0V, IOUT = 300mA                         | -          | 1400  | 1500        | mV     |
|                |                                        | VOUT = 1.2V, IOUT = 300mA                         | VOUT = 1.2V, IOUT = 300mA                         | -          | 1200  | 1300        |        |
|                |                                        | VOUT = 1.5V, IOUT = 300mA                         | VOUT = 1.5V, IOUT = 300mA                         | -          | 900   | 1000        |        |
|                |                                        | VOUT = 1.8V, IOUT = 300mA                         | VOUT = 1.8V, IOUT = 300mA                         | -          | 600   | 700         |        |
|                |                                        | VOUT = 2.5V, 2.8V, 3.0V, 3.3V, 4.2V, IOUT = 300mA | VOUT = 2.5V, 2.8V, 3.0V, 3.3V, 4.2V, IOUT = 300mA | -          | 170   | 300         |        |
|                |                                        | VOUT = 4.75V, IOUT = 300mA                        | VOUT = 4.75V, IOUT = 300mA                        | -          | 140   | 300         |        |
| IQ             | Quiescent Current                      | VIN = VOUT +1V, IOUT = 0mA                        | VIN = VOUT +1V, IOUT = 0mA                        | -          | 60    | 90          | µA     |
| ISTD           | Standby Current                        | VIN = VOUT +1V VSHUTDOWN in off mode              | VIN = VOUT +1V VSHUTDOWN in off mode              | -          | 0.1   | 1.0         | µA     |
|                |                                        | AP2127-1.0V to                                    | f = 100Hz                                         | -          | 68    | -           | dB     |
|                |                                        | 4.2V, Ripple 1VP-P                                | f = 1kHz                                          | -          | 68    | -           | dB     |
|                | Power Supply Rejection                 | VIN = VOUT +1V                                    | f = 10kHz                                         | -          | 54    | -           | dB     |
| PSRR           | Ration                                 | AP2127-4.75V,                                     | f = 100Hz                                         | -          | 63    | -           | dB     |
|                |                                        | Ripple 0.5VP-P                                    | f = 1kHz                                          | -          | 63    | -           | dB     |
|                |                                        | VIN = VOUT +1V                                    | f = 10kHz                                         | -          | 45    | -           | dB     |
| ΔVOUT/VOUT /ΔT | Output Voltage Temperature Coefficient | IOUT = 30mA, -40°C ≤ TA ≤ +85°C                   | IOUT = 30mA, -40°C ≤ TA ≤ +85°C                   | -          | ±100  | -           | ppm/°C |
| ISHORT         | Short Current Limit                    | VOUT = 0V                                         | VOUT = 0V                                         | -          | 50    | -           | mA     |
| tSS            | Soft Start Time                        | -                                                 | -                                                 | -          | 50    | -           | µs     |
| VNOISE         | RMS Output Noise                       | TA = +25°C, 10Hz ≤ f ≤ 100kHz, VOUT = 0.8V        | TA = +25°C, 10Hz ≤ f ≤ 100kHz, VOUT = 0.8V        | -          | 60    | -           | µVRMS  |
| -              | Shutdown High Voltage                  | Shutdown Input Voltage High                       | Shutdown Input Voltage High                       | 1.5        | -     | -           | V      |
| -              | Shutdown Low Voltage                   | Shutdown Input Voltage Low                        | Shutdown Input Voltage Low                        | -          | -     | 0.5         | V      |
| -              | VOUT Discharge MOSFET RDS(ON)          | Shutdown Input Voltage Low                        | Shutdown Input Voltage Low                        | -          | 60    | -           | Ω      |
| -              | Shutdown Pull Down Resistance          | -                                                 | -                                                 | -          | 3     | -           | MΩ     |
| -              | Thermal Shutdown                       | -                                                 | -                                                 | -          | +165  | -           |        |
| -              | Thermal Shutdown Hysteresis            | -                                                 | -                                                 | -          | +30   | -           | °C     |
|                |                                        | SOT-23                                            | SOT-23                                            | -          | 100   | -           |        |
|                |                                        | SOT-23-3                                          | SOT-23-3                                          | -          | 150   | -           |        |
| θJC            | Thermal Resistance                     | SOT-23-5                                          | SOT-23-5                                          | -          | 150   | -           | °C/W   |
|                |                                        | SOT-89                                            | SOT-89                                            | -          | 75    | -           |        |

<!-- image -->

AP2127

## Performance Characteristics (Note 5)

## Output Voltage vs. Case Temperature

## Output Voltage vs. Case Temperature

<!-- image -->

<!-- image -->

## Output Voltage vs. Case Temperature

Output Voltage vs. Input Voltage

<!-- image -->

Output Voltage vs. Input Voltage

<!-- image -->

## Output Voltage vs. Input Voltage

<!-- image -->

<!-- image -->

Note 5: Maximum output of 4.75V passed qualification test. Performance Characteristics for 5.2V are for reference only.

<!-- image -->

AP2127

## Performance Characteristics (Cont.) (Note 5)

## Output Voltage vs. Output Current

## Output Voltage vs. Output Current

<!-- image -->

<!-- image -->

## Output Voltage vs. Output Current

## Output Voltage vs. Output Current

<!-- image -->

<!-- image -->

## Quiescent Current vs. Input Voltage

## Quiescent Current vs. Input Voltage

Note 5: Maximum output of 4.75V passed qualification test. Performance Characteristics for 5.2V are for reference only.

<!-- image -->

<!-- image -->

<!-- image -->

DIODES

AP2127

## Performance Characteristics (Cont.) (Note 5)

## Quiescent Current vs. Input Voltage

## Quiescent Current vs. Output Current

Quiescent Current vs. Output Current

<!-- image -->

<!-- image -->

Quiescent Current vs. Output Current

<!-- image -->

## Quiescent Current vs. Case Temperature

<!-- image -->

## Quiescent Current vs. Case Temperature

Note 5: Maximum output of 4.75V passed qualification test. Performance Characteristics for 5.2V are for reference only.

<!-- image -->

<!-- image -->

<!-- image -->

AP2127

## Performance Characteristics (Cont.) (Note 5)

## Quiescent Current vs. Case Temperature

## Dropout Voltage vs. Output Current

<!-- image -->

<!-- image -->

## Dropout Voltage vs. Output Current

## Dropout Voltage vs. Case Temperature

<!-- image -->

<!-- image -->

## Dropout Voltage vs. Case Temperature

## Power Dissipation vs. Case Temperature

Note 5: Maximum output of 4.75V passed qualification test. Performance Characteristics for 5.2V are for reference only.

<!-- image -->

<!-- image -->

<!-- image -->

AP2127

## Performance Characteristics (Cont.) (Note 5)

Line Transient (Condition: CIN = COUT =1µF, IOUT=10mA, VIN=2.5V to 3.3V, VOUT=1V)

Load Transient (Condition: CIN=COUT=1µF, IOUT=10mA to 300mA, VIN=4.3V, VOUT=3.3V)

<!-- image -->

Load Transient (Condition: CIN=COUT=1µF, Slew Rate=20mA/µs, VIN=2.5V, VOUT=1V, IOUT=10mA to 300mA)

<!-- image -->

PSRR vs. Frequency (Condition: CIN=COUT=1µF, VIN=2.5V, VOUT=1V Ripple=1VPP)

<!-- image -->

Load Transient (Condition: CIN=COUT=1µF, Slew Rate=20mA/µs, VIN=6V, VOUT=5.2V, IOUT=10mA to 300mA)

<!-- image -->

<!-- image -->

PSRR vs. Frequency (Condition: CIN=COUT=1µF, VIN=4.3V, VOUT=3.3V, Ripple=1VPP)

<!-- image -->

Note 5: Maximum output of 4.75V passed qualification test. Performance Characteristics for 5.2V are for reference only.

<!-- image -->

DIODES

AP2127

## Performance Characteristics (Cont.) (Note 5)

## (Condition: CIN=COUT=1µF, VIN=6V, VOUT=5.2V,

PSRR vs. Frequency Ripple=0.5VPP)

<!-- image -->

Region of Stable COUT ESR vs. Output Current (COUT = 4.7µF)

<!-- image -->

Note 5: Maximum output of 4.75V passed qualification test. Performance Characteristics for 5.2V are for reference only.

Region of Stable COUT ESR vs. Output Current (COUT = 1µF)

<!-- image -->

<!-- image -->

DIODES

## Application Notes

## Input Capacitor

A 1µF ceramic capacitor is recommended to connect between VIN and GND pins to decouple input power supply glitch and noise. The amount of the capacitance may be increased without limit. This input capacitor must be located as close as possible to the device to assure input stability and less noise. For PCB layout, a wide copper trace is required for both VIN and GND.

## Output Capacitor

The output capacitor is required to stabilize and help transient response for LDO. The AP2127 is stable with very small ceramic output capacitor with a low ESR 1µF or higher of X7R or X5R MLCC capacitor, which will be sufficient at full temperature ranges. Additional capacitance helps to reduce undershoot and overshoot during transient. Place output capacitor as close as possible to VOUT and GND pins, and keep the leads as short as possible.

## Adjustable Operation

For adjustable version, the output voltage is calculated by:

Where VREF = 0.8V (the internal reference voltage)

Rearranging the equation will give the following that is used for adjusting the output to a particular voltage:

<!-- formula-not-decoded -->

For AP2127, the resistor at the low side (R2) can be selected from 5kΩ to 200kΩ.

In order to improve the stability and to decrease the noise level of the adjustable version, a feed-forward capacitor is suggested to be placed between VOUT and ADJ pins (Figure 1). It's recommended that this feed-forward capacitor value can be calculated as:

<!-- formula-not-decoded -->

The recommended value of the feed-forward capacitor for different resistor divider ratios is shown in the table below.

Table 1. Output Voltage Setting Guide

| Output Voltage   | R1     | R2     | Cff   |
|------------------|--------|--------|-------|
| 1.2V             | 7.5kΩ  | 15kΩ   | 2.7nF |
| 1.6V             | 7.5kΩ  | 7.5kΩ  | 2.7nF |
| 1.8V             | 22.5kΩ | 18kΩ   | 1nF   |
| 1.9V             | 7.5kΩ  | 5.49kΩ | 2.7nF |
| 2.5V             | 38.3kΩ | 18kΩ   | 560pF |
| 3.3V             | 56.2kΩ | 18kΩ   | 390pF |
| 4.0V             | 120kΩ  | 30.1kΩ | 180pF |

<!-- formula-not-decoded -->

<!-- image -->

DIODES

## Application Notes (Cont.)

Figure 1. Application Circuit with Feed-forward Capacitor

<!-- image -->

## Current Limit Protection

When output current at VOUT pin is higher than current limit threshold, the current limit protection will be triggered and clamp the output current to prevent over-current and to protect the regulator and load from damaged due to overheating.

## Short Circuit Protection

When VOUT pin is shorted to GND, short circuit protection will be triggered and clamp the output current to approximately 50mA.

## Auto discharge with Shutdown Version

For shutdown version, an auto discharge MOSFET with RDS(ON) of 60Ω typical is integrated between VOUT and GND pins, which can discharge the charge of the output capacitors quickly when turning off AP2127 with Shutdown pin.

## Thermal Consideration

Internal thermal protection circuitry of AP2127 is used to protect device during overload conditions. For continuous operation, ensure not to exceed the operating junction temperature range of +125°C.

The power dissipation definition in the device is:

<!-- formula-not-decoded -->

The maximum power dissipation depends on the thermal resistance of IC package, PCB layout and the surrounding airflow. The maximum power dissipation can also be calculated as:

PD(MAX) = (TJ(MAX) - TA) / θJA

The maximum power dissipation for SOT-23-5 package (least copper size) at TA = +25°C can be calculated as:

PD(MAX) = (125°C - 25°C) / (250°C/W) = 0.4W

<!-- image -->

DIODES

AP2127

## Ordering Information

<!-- image -->

| Part Number      | Marking ID   | Temperature Range   | Package   | Packaging        |
|------------------|--------------|---------------------|-----------|------------------|
| AP2127N-1.0TRG1  | GU8          | -40°C to +85°C      | SOT-23    | 3000/Tape & Reel |
| AP2127N-1.2TRG1  | GS8          |                     | SOT-23    | 3000/Tape & Reel |
| AP2127N-1.5TRG1  | GV8          |                     | SOT-23    | 3000/Tape & Reel |
| AP2127N-1.8TRG1  | GW8          |                     | SOT-23    | 3000/Tape & Reel |
| AP2127N-2.5TRG1  | GT9          |                     | SOT-23    | 3000/Tape & Reel |
| AP2127N-2.8TRG1  | GU9          |                     | SOT-23    | 3000/Tape & Reel |
| AP2127N-3.0TRG1  | GV9          |                     | SOT-23    | 3000/Tape & Reel |
| AP2127N-3.3TRG1  | GW9          |                     | SOT-23    | 3000/Tape & Reel |
| AP2127N3-1.2TRG1 | GU2          |                     | SOT-23-3  | 3000/Tape & Reel |
| AP2127N3-1.5TRG1 | GU3          |                     | SOT-23-3  | 3000/Tape & Reel |
| AP2127K-ADJTRG1  | GEH          |                     | SOT-23-3  | 3000/Tape & Reel |
| AP2127K-1.0TRG1  | GEG          |                     | SOT-23-3  | 3000/Tape & Reel |
| AP2127K-1.2TRG1  | GEI          |                     | SOT-23-3  | 3000/Tape & Reel |
| AP2127K-1.5TRG1  | GEP          |                     | SOT-23-3  | 3000/Tape & Reel |
| AP2127K-1.8TRG1  | GEQ          |                     | SOT-23-3  | 3000/Tape & Reel |
| AP2127K-2.5TRG1  | GER          |                     | SOT-23-5  | 3000/Tape & Reel |
| AP2127K-2.8TRG1  | GES          |                     | SOT-23-3  | 3000/Tape & Reel |
| AP2127K-3.0TRG1  | GHF          |                     | SOT-23-3  | 3000/Tape & Reel |
| AP2127K-3.3TRG1  | GET          |                     | SOT-23-3  | 3000/Tape & Reel |
| AP2127K-4.2TRG1  | GEU          |                     | SOT-23-3  | 3000/Tape & Reel |
| AP2127K-4.75TRG1 | GEZ          |                     | SOT-23-3  | 3000/Tape & Reel |
| AP2127R-3.3TRG1  | G42P         |                     | SOT-89    | 1000/Tape & Reel |

<!-- image -->

DIODES

AP2127

## Marking Information

## (1) SOT-23, SOT-23-3

## (2) SOT-23-5

## (3) SOT-89

<!-- image -->

<!-- image -->

(Top View)

<!-- image -->

(Top View)

<!-- image -->

<!-- image -->

: Logo

XXX : Marking ID (See Ordering Information)

<!-- image -->

: Logo

XXX : Marking ID (See Ordering Information)

XXX : Marking ID (See Ordering Information) Y : Year 0 to 9

W : Week : A to Z : 1 to 26 week;

a to z : 27 to 52 week; z represents

52 and 53 week

X : Internal Code

First Line: Logo and Marking ID (See Ordering Information) Second Line: Date Code

Y: Year WW: Work Week of Molding A: Assembly House Code

XX: 7th and 8th Digits of Batch Number

<!-- image -->

DIODES

AP2127

## Package Outline Dimensions (All dimensions in mm.)

## (1) Package Type: SOT-23

<!-- image -->

<!-- image -->

DIODES

AP2127

## Package Outline Dimensions (Cont.) (All dimensions in mm.)

## (2) Package Type: SOT-23-3

<!-- image -->

<!-- image -->

DIODES

AP2127

## Package Outline Dimensions (Cont.) (All dimensions in mm.)

## (3) Package Type: SOT-23-5

<!-- image -->

<!-- image -->

DIODES

## Package Outline Dimensions (Cont.) (All dimensions in mm.)

## (4) Package Type: SOT-89

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

DIODES

AP2127

## Suggested Pad Layout

## (1) Package Type: SOT-23

<!-- image -->

| Dimensions   | Z (mm)/(inch)   | G (mm)/(inch)   | X (mm)/(inch)   | Y (mm)/(inch)   | E (mm)/(inch)   |
|--------------|-----------------|-----------------|-----------------|-----------------|-----------------|
| Value        | 2.900/0.114     | 1.100/0.043     | 0.800/0.031     | 0.900/0.035     | 0.950/0.037     |

<!-- image -->

DIODES

AP2127

## Suggested Pad Layout (Cont.)

## (2) Package Type: SOT-23-3

<!-- image -->

| Dimensions   | Z (mm)/(inch)   | G (mm)/(inch)   | X (mm)/(inch)   | Y (mm)/(inch)   | E1 (mm)/(inch)   | E2 (mm)/(inch)   |
|--------------|-----------------|-----------------|-----------------|-----------------|------------------|------------------|
| Value        | 3.600/0.142     | 1.600/0.063     | 0.700/0.028     | 1.000/0.039     | 0.950/0.037      | 1.900/0.075      |

<!-- image -->

DIODES

AP2127

## Suggested Pad Layout (Cont.)

## (3) Package Type: SOT-23-5

<!-- image -->

| Dimensions   | Z (mm)/(inch)   | G (mm)/(inch)   | X (mm)/(inch)   | Y (mm)/(inch)   | E1 (mm)/(inch)   | E2 (mm)/(inch)   |
|--------------|-----------------|-----------------|-----------------|-----------------|------------------|------------------|
| Value        | 3.600/0.142     | 1.600/0.063     | 0.700/0.028     | 1.000/0.039     | 0.950/0.037      | 1.900/0.075      |

<!-- image -->

DIODES

AP2127

## Suggested Pad Layout (Cont.)

## (4) Package Type: SOT-89

<!-- image -->

| Dimensions   | Z (mm)/(inch)   | X (mm)/(inch)   | X1 (mm)/(inch)   | X2 (mm)/(inch)   | Y (mm)/(inch)   | Y1 (mm)/(inch)   | E (mm)/(inch)   |
|--------------|-----------------|-----------------|------------------|------------------|-----------------|------------------|-----------------|
| Value        | 4.600/0.181     | 0.550/0.022     | 1.850/0.073      | 0.800/0.031      | 1.300/0.051     | 1.475/0.058      | 1.500/0.059     |

<!-- image -->

DIODES

## IMPORTANT NOTICE

DIODES INCORPORATED MAKES NO WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, WITH REGARDS TO THIS DOCUMENT, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE (AND THEIR EQUIVALENTS UNDER THE LAWS OF ANY JURISDICTION).

Diodes Incorporated and its subsidiaries reserve the right to make modifications, enhancements, improvements, corrections or other changes without further notice to this document and any product described herein. Diodes Incorporated does not assume any liability arising out of the application or use of this document or any product described herein; neither does Diodes Incorporated convey any license under its patent or trademark rights, nor the rights of others. Any Customer or user of this document or products described herein in such applications shall assume all risks of such use and will agree to hold Diodes Incorporated and all the companies whose products are represented on Diodes Incorporated website, harmless against all damages.

Diodes Incorporated does not warrant or accept any liability whatsoever in respect of any products purchased through unauthorized sales channel. Should Customers purchase or use Diodes Incorporated products for any unintended or unauthorized application, Customers shall indemnify and hold Diodes Incorporated and its representatives harmless against all claims, damages, expenses, and attorney fees arising out of, directly or indirectly, any claim of personal injury or death associated with such unintended or unauthorized application.

Products described herein may be covered by one or more United States, international or foreign patents pending. Product names and markings noted herein may also be covered by one or more United States, international or foreign trademarks.

This document is written in English but may be translated into multiple languages for reference. Only the English version of this document is the final and determinative format released by Diodes Incorporated.

## LIFE SUPPORT

Diodes Incorporated products are specifically not authorized for use as critical components in life support devices or systems without the express written approval of the Chief Executive Officer of Diodes Incorporated. As used herein:

- A. Life support devices or systems are devices or systems which:
1. are intended to implant into the body, or
2. support or sustain life and whose failure to perform when properly used in accordance with instructions for use provided in the labeling can be reasonably expected to result in significant injury to the user.
- B. A critical component is any component in a life support device or system whose failure to perform can be reasonably expected to cause the failure of the life support device or to affect its safety or effectiveness.

Customers represent that they have all necessary expertise in the safety and regulatory ramifications of their life support devices or systems, and acknowledge and agree that they are solely responsible for all legal, regulatory and safety-related requirements concerning their products and any use of Diodes Incorporated products in such safety-critical, life support devices or systems, notwithstanding any devices- or systems-related information or support that may be provided by Diodes Incorporated. Further, Customers must fully indemnify Diodes Incorporated and its representatives against any damages arising out of the use of Diodes Incorporated products in such safety-critical, life support devices or systems.

Copyright © 2017, Diodes Incorporated

www.diodes.com

AP2127