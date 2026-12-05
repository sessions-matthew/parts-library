<!-- image -->

ÎNSTRUMENTS

## 1 Features

- For a more updated portfolio device, see the TPS7A20
- Input voltage range: 2.2V to 5.5V
- Output voltage range: 1.2V to 4.5V
- Stable with 1-µF ceramic input and output capacitors
- No noise bypass capacitor required
- Remote output capacitor placement
- Thermal-overload and short-circuit protection
- Operating junction temperature: -40°C to 125°C
- Low output voltage noise: &lt; 6.5µVRMS
- PSRR: 82dB at 1kHz
- Output voltage tolerance: ±2%
- Very low I Q (enabled): 12μA
- Low dropout: 120mV (typical)
- Create a custom design using the LP5907 with the WEBENCH ®  Power Designer

## 2 Applications

- [Smartphones](https://www.ti.com/solution/smartphone)
- [Tablets](https://www.ti.com/applications/personal-electronics/tablets/overview.html)
- [Communications equipment](https://www.ti.com/applications/communications-equipment/overview.html)
- [Digital still cameras](https://www.ti.com/solution/digital-still-camera)
- [Factory automation](https://www.ti.com/applications/industrial/factory-automation/overview.html)

<!-- image -->

## LP5907 250mA, Low-Noise, Low-IQ LDO

## 3 Description

The  LP5907  is  a  low-noise  LDO  that  can  supply up  to  250mA  output  current.  Designed  to  meet  the requirements  of  RF  and  analog  circuits,  the  LP5907 provides low noise, high PSRR, low quiescent current, and low line or load transient response figures. Using innovative design techniques, the LP5907 offers class-leading noise performance without a noise bypass  capacitor  and  the  ability  for  remote  output capacitor placement.

The device is designed to work with a 1µF input and a  1µF  output  ceramic  capacitor  (no  separate  noise bypass capacitor is required).

This  device  is  available  with  fixed  output  voltages from  1.2V  to  4.5V  in  25mV  steps.  Contact  Texas Instruments Sales for specific voltage option needs.

## Package Information

| PART NUMBER   | PACKAGE (1)                   | PACKAGE SIZE (2)   |
|---------------|-------------------------------|--------------------|
| LP5907        | YKE, YKG, YKM, YCR (DSBGA, 4) | 0.685mm × 0.685mm  |
| LP5907        | DBV (SOT-23, 5)               | 2.9mm × 2.8mm      |
| LP5907        | DQN (X2SON, 4)                | 1mm × 1mm          |

- (1) For more information, see the Mechanical, Packaging, and Orderable Information .
- (2) The package size (length × width) is a nominal value and includes pins, where applicable.

<!-- image -->

<!-- image -->

## Table of Contents

| 1 Features ............................................................................1   | 6.4 Device Functional Modes..........................................12             |
|--------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|
| 2 Applications .....................................................................1      | 7 Application and Implementation ..................................13               |
| 3 Description .......................................................................1     | 7.1 Application Information............................................. 13         |
| 4 Pin Configuration and Functions ...................................3                     | 7.2 Typical Application....................................................13       |
| 5 Specifications ..................................................................4       | 7.3 Power Supply Recommendations.............................16                     |
| 5.1 Absolute Maximum Ratings........................................ 4                     | 7.4 Layout.......................................................................17 |
| 5.2 ESD Ratings............................................................... 4           | 8 Device and Documentation Support ............................19                   |
| 5.3 Recommended Operating Conditions.........................4                             | 8.1 Documentation Support............................................19             |
| 5.4 Thermal Information....................................................5               | 8.2 Receiving Notification of Documentation Updates....19                           |
| 5.5 Electrical Characteristics.............................................5               | 8.3 Support Resources...................................................19          |
| 5.6 Output and Input Capacitors.......................................6                    | 8.4 Trademarks...............................................................19     |
| 5.7 Typical Characteristics................................................7               | 8.5 Electrostatic Discharge Caution................................19               |
| 6 Detailed Description ......................................................11            | 8.6 Glossary....................................................................19  |
| 6.1 Overview................................................................... 11         | 9 Revision History ............................................................20   |
| 6.2 Functional Block Diagram......................................... 11                   | 10 Mechanical, Packaging, and Orderable                                             |
| 6.3 Feature Description...................................................11               | Information .................................................................... 20 |

<!-- image -->

<!-- image -->

## 4 Pin Configuration and Functions

Figure 4-1. YKE, YKG, YKM, and YCR Packages, 4-Pin DSBGA

<!-- image -->

## Table 4-1. Pin Functions: DSBGA

Figure 4-2. DQN Package, 4-Pin X2SON (Bottom View)

| PIN   | PIN   | TYPE   |                                                                                                                                                                                                                                                                                                                    |
|-------|-------|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| DSBGA | NAME  |        | DESCRIPTION                                                                                                                                                                                                                                                                                                        |
| A1    | IN    | I      | Input voltage supply. Connect a 1µF capacitor at this input.                                                                                                                                                                                                                                                       |
| A2    | OUT   | O      | Regulated output voltage. Connect a minimum 1µF low-ESR capacitor to this pin. Connect this output to the load circuit. An internal 230Ω (typical) pulldown resistor prevents a charge remaining on V OUT when the regulator is in the shutdown mode (V EN low).                                                   |
| B1    | EN    | I      | Enable input. A low voltage (< V IL ) on this pin turns the regulator off and discharges the output pin to GND through an internal 230Ω pulldown resistor. A high voltage (> V IH ) on this pin enables the regulator output. This pin has an internal 1MΩ pulldown resistor to hold the regulator off by default. |
| B2    | GND   | -      | Common ground                                                                                                                                                                                                                                                                                                      |

<!-- image -->

Figure 4-3. DBV Package, 5-Pin SOT-23 (Top View)

<!-- image -->

Table 4-2. Pin Functions: X2SON, SOT-23

| PIN         | PIN   | PIN    | TYPE   | DESCRIPTION                                                                                                                                                                                                                                                                                                        |
|-------------|-------|--------|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| NAME        | X2SON | SOT-23 | TYPE   | DESCRIPTION                                                                                                                                                                                                                                                                                                        |
| EN          | 3     | 3      | I      | Enable input. A low voltage (< V IL ) on this pin turns the regulator off and discharges the output pin to GND through an internal 230Ω pulldown resistor. A high voltage (> V IH ) on this pin enables the regulator output. This pin has an internal 1MΩ pulldown resistor to hold the regulator off by default. |
| GND         | 2     | 2      | -      | Common ground.                                                                                                                                                                                                                                                                                                     |
| IN          | 4     | 1      | I      | Input voltage supply. Connect a 1µF capacitor at this input.                                                                                                                                                                                                                                                       |
| N/C         | -     | 4      | -      | No internal electrical connection.                                                                                                                                                                                                                                                                                 |
| OUT         | 1     | 5      | O      | Regulated output voltage. Connect a minimum 1µF low-ESR capacitor to this pin. Connect this output to the load circuit. An internal 230Ω (typical) pulldown resistor prevents a charge remaining on V OUT when the regulator is in shutdown mode (V EN low).                                                       |
| Thermal Pad | 5     | -      | -      | Thermal pad for the X2SON package, connect to GND or leave floating. Do not connect to any potential other than GND.                                                                                                                                                                                               |

## 5 Specifications

## 5.1 Absolute Maximum Ratings

over operating free-air temperature range (unless otherwise noted) (1)   (3)

|        |                                  | MIN                | MAX     | UNIT   |
|--------|----------------------------------|--------------------|---------|--------|
| V IN   | Input voltage                    | -0.3               | 6       | V      |
| V OUT  | Output voltage                   | -0.3               | See (2) | V      |
| V EN   | Enable input voltage             | -0.3               | 6       | V      |
|        | Continuous power dissipation (4) | Internally limited |         | W      |
| T JMAX | Junction temperature             |                    | 150     | °C     |
| T stg  | Storage temperature              | -65                | 150     | °C     |

- (2) Abs Max VOUT is the lessor of VIN + 0.3V, or 6V.

(3) All voltages are with respect to the GND pin.

- (4) Internal thermal shutdown circuitry protects the device from permanent damage.

## 5.2 ESD Ratings

|         |                                                                     | VALUE   | UNIT   |
|---------|---------------------------------------------------------------------|---------|--------|
| V (ESD) | Human-body model (HBM), per ANSI/ESDA/JEDEC JS-001 (1)              | ±2000   | V      |
| V (ESD) | Charged-device model (CDM), per JEDEC specification JESD22-C101 (2) | ±1000   | V      |

- (1) JEDEC document JEP155 states that 500V HBM allows safe manufacturing with a standard ESD control process.

(2) JEDEC document JEP157 states that 250V CDM allows safe manufacturing with a standard ESD control process.

## 5.3 Recommended Operating Conditions

over operating free-air temperature range (unless otherwise noted) (1)   (2)

|       |                         |   MIN |   MAX | UNIT   |
|-------|-------------------------|-------|-------|--------|
| V IN  | Input supply voltage    |   2.2 |   5.5 | V      |
| V EN  | Enable input voltage    |     0 |   5.5 | V      |
| I OUT | Output current          |     0 |   250 | mA     |
| T J   | Junction temperature    |   -40 |   125 | °C     |
| T A   | Ambient temperature (3) |   -40 |    85 | °C     |

<!-- image -->

<!-- image -->

## 5.4 Thermal Information

|                    |                                              | LP5907       | LP5907      | LP5907      | LP5907      | LP5907      | LP5907      |      |
|--------------------|----------------------------------------------|--------------|-------------|-------------|-------------|-------------|-------------|------|
| THERMAL METRIC (1) | THERMAL METRIC (1)                           | DBV (SOT-23) | DQN (X2SON) | YCR (DSBGA) | YKE (DSBGA) | YKG (DSBGA) | YKM (DSBGA) | UNIT |
|                    |                                              | 5 PINS       | 4 PINS      | 4 PINS      | 4 PINS      | 4 PINS      | 4 PINS      |      |
| R θJA              | Junction-to-ambient thermal resistance       | 193.4        | 216.1       | 189.4       | 206.1       | 191.6       | 194.1       | °C/W |
| R θJC(top)         | Junction-to-case (top) thermal resistance    | 102.1        | 161.7       | 2.4         | 1.5         | 2.4         | 3.0         | °C/W |
| R θJB              | Junction-to-board thermal resistance         | 45.8         | 162.1       | 56.6        | 37.0        | 58.9        | 62.7        | °C/W |
| ψ JT               | Junction-to-top characterization parameter   | 8.4          | 5.1         | 1.1         | 15.0        | 1.1         | 1.1         | °C/W |
| ψ JB               | Junction-to-board characterization parameter | 45.3         | 161.7       | 56.5        | 36.8        | 58.9        | 62.7        | °C/W |
| R θJC(bot)         | Junction-to-case (bottom) thermal resistance | n/a          | 123.0       | n/a         | n/a         | n/a         | n/a         | °C/W |

## 5.5 Electrical Characteristics

VIN = VOUT(NOM) + 1V, VEN = 1.2V, I OUT  = 1mA, C IN  = 1µF, and C OUT  = 1µF (unless otherwise noted) (1)   (2)   (3)

| PARAMETER              | PARAMETER                                      | TEST CONDITIONS                                                                               | TEST CONDITIONS                                                                               | MIN TYP                | MAX                    | UNIT                   |                        |
|------------------------|------------------------------------------------|-----------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|------------------------|------------------------|------------------------|------------------------|
| V IN                   | Input voltage                                  | T A = 25°C                                                                                    | T A = 25°C                                                                                    | 2.2                    | 5.5                    | V                      |                        |
| ΔV OUT                 | Output voltage tolerance                       | V IN = (V OUT(NOM) + 1V) to 5.5V, I OUT = 1mA to 250mA                                        | V IN = (V OUT(NOM) + 1V) to 5.5V, I OUT = 1mA to 250mA                                        | -2                     | 2                      | %V OUT                 |                        |
| ΔV OUT                 | Output voltage tolerance                       | V IN = (V OUT(NOM) + 1V) to 5.5V, I OUT = 1mA to 250mA (V OUT < 1.8V, SOT-23, X2SON packages) | V IN = (V OUT(NOM) + 1V) to 5.5V, I OUT = 1mA to 250mA (V OUT < 1.8V, SOT-23, X2SON packages) | -3                     | 3                      | %V OUT                 |                        |
| ΔV OUT                 | Line regulation                                | V IN = (V OUT(NOM) + 1V) to 5.5V, I OUT = 1mA                                                 | V IN = (V OUT(NOM) + 1V) to 5.5V, I OUT = 1mA                                                 | 0.02                   |                        | %/V                    |                        |
| ΔV OUT                 | Load regulation                                | I OUT = 1mA to 250mA                                                                          | I OUT = 1mA to 250mA                                                                          | 0.001                  |                        | %/mA                   |                        |
| I LOAD                 | Load current                                   | See (4)                                                                                       | See (4)                                                                                       | 0                      | 250                    | mA                     |                        |
| I LOAD                 | Maximum output current                         |                                                                                               |                                                                                               | 250                    |                        | mA                     |                        |
| I Q                    | Quiescent current (5)                          | V EN = 1.2V, I OUT = 0mA                                                                      | V EN = 1.2V, I OUT = 0mA                                                                      | 12                     | 25                     | μA                     |                        |
| I Q                    | Quiescent current (5)                          | V EN = 1.2V, I OUT = 250mA                                                                    | V EN = 1.2V, I OUT = 250mA                                                                    | 250                    | 425                    | μA                     |                        |
| I Q                    | Quiescent current (5)                          | V EN = 0.3V (disabled)                                                                        | V EN = 0.3V (disabled)                                                                        | 0.2                    | 1                      | μA                     |                        |
| I G                    | Ground current (6)                             | V EN = 1.2V, I OUT = 0mA                                                                      | V EN = 1.2V, I OUT = 0mA                                                                      | 14                     |                        | μA                     |                        |
| V DO                   | Dropout voltage (7)                            | I OUT = 100mA                                                                                 | I OUT = 100mA                                                                                 | 50                     |                        | mV                     |                        |
| V DO                   | Dropout voltage (7)                            | I OUT = 250mA (DSBGA package)                                                                 | I OUT = 250mA (DSBGA package)                                                                 | 120                    | 200                    | mV                     |                        |
| V DO                   | Dropout voltage (7)                            | I OUT = 250mA (SOT-23, X2SON packages)                                                        | I OUT = 250mA (SOT-23, X2SON packages)                                                        |                        | 250                    | mV                     |                        |
| I SC                   | Short-circuit current limit                    | T A = 25°C (8)                                                                                | T A = 25°C (8)                                                                                | 250 500                |                        | mA                     |                        |
| PSRR                   | Power-supply rejection ratio (9)               | f = 100Hz, I OUT = 20mA                                                                       | f = 100Hz, I OUT = 20mA                                                                       | 90                     |                        | dB                     |                        |
| PSRR                   | Power-supply rejection ratio (9)               | f = 1kHz, I OUT = 20mA                                                                        | f = 1kHz, I OUT = 20mA                                                                        | 82                     |                        | dB                     |                        |
| PSRR                   | Power-supply rejection ratio (9)               | f = 10kHz, I OUT = 20mA                                                                       | f = 10kHz, I OUT = 20mA                                                                       | 65                     |                        | dB                     |                        |
| PSRR                   | Power-supply rejection ratio (9)               | f = 100kHz, I OUT = 20mA                                                                      | f = 100kHz, I OUT = 20mA                                                                      | 60                     |                        | dB                     |                        |
| e N                    | Output noise voltage (9)                       | BW = 10Hz to 100kHz                                                                           | I OUT = 1mA                                                                                   | 10                     |                        | µV RMS                 |                        |
| e N                    | Output noise voltage (9)                       | BW = 10Hz to 100kHz                                                                           | I OUT = 250mA                                                                                 | 6.5                    |                        | µV RMS                 |                        |
| R AD                   | Output automatic discharge pulldown resistance | V EN < V IL (output disabled)                                                                 | V EN < V IL (output disabled)                                                                 | 230                    |                        | Ω                      |                        |
| T SD                   | Thermal shutdown                               | T J rising                                                                                    | T J rising                                                                                    | 160                    |                        | °C                     |                        |
| T SD                   | Thermal hysteresis                             | T J falling from shutdown                                                                     | T J falling from shutdown                                                                     | 15                     |                        | °C                     |                        |
| LOGIC INPUT THRESHOLDS | LOGIC INPUT THRESHOLDS                         | LOGIC INPUT THRESHOLDS                                                                        | LOGIC INPUT THRESHOLDS                                                                        | LOGIC INPUT THRESHOLDS | LOGIC INPUT THRESHOLDS | LOGIC INPUT THRESHOLDS | LOGIC INPUT THRESHOLDS |

## 5.5 Electrical Characteristics (continued)

VIN = VOUT(NOM) + 1V, VEN = 1.2V, I OUT  = 1mA, C IN  = 1µF, and C OUT  = 1µF (unless otherwise noted) (1)   (2)   (3)

| PARAMETER                 | PARAMETER                         | TEST CONDITIONS                                                                                                                                    | MIN                       | TYP                       | MAX                       | UNIT                      |
|---------------------------|-----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|---------------------------|---------------------------|---------------------------|
| V IL                      | Low input threshold               | V IN = 2.2V to 5.5V, V EN falling until the output is disabled                                                                                     |                           |                           | 0.4                       | V                         |
| V IH                      | High input threshold              | V IN = 2.2V to 5.5V V EN rising until the output is enabled                                                                                        | 1.2                       |                           |                           | V                         |
| I EN                      | Input current at EN pin (10)      | V EN = 5.5V and V IN = 5.5V                                                                                                                        | 5.5                       | 5.5                       |                           | μA                        |
| I EN                      | Input current at EN pin (10)      | V EN = 0V and V IN = 5.5V                                                                                                                          | 0.001                     | 0.001                     |                           | μA                        |
| TRANSIENT CHARACTERISTICS | TRANSIENT CHARACTERISTICS         | TRANSIENT CHARACTERISTICS                                                                                                                          | TRANSIENT CHARACTERISTICS | TRANSIENT CHARACTERISTICS | TRANSIENT CHARACTERISTICS | TRANSIENT CHARACTERISTICS |
| ΔV OUT                    | Line transient (9)                | V IN = (V OUT(NOM) + 1V) to (V OUT(NOM ) + 1.6V) in 30µs                                                                                           | -1                        |                           |                           | mV                        |
| ΔV OUT                    | Line transient (9)                | V IN = (V OUT(NOM) + 1.6V) to (V OUT(NOM ) + 1.6V) in 30µs                                                                                         |                           |                           | 1                         | mV                        |
| ΔV OUT                    | Load transient (9)                | I OUT = 1mA to 250mA in 10µs                                                                                                                       | -40                       |                           |                           | mV                        |
| ΔV OUT                    | Load transient (9)                | I OUT = 250mA to 1mA in 10µs                                                                                                                       |                           |                           | 40                        | mV                        |
| ΔV OUT                    | Overshoot on start-up (9)         | Stated as a percentage of V OUT(NOM)                                                                                                               |                           |                           | 5%                        |                           |
| ΔV OUT                    | Overshoot on start-up with EN (9) | Stated as a percentage of V OUT(NOM) , V IN = V OUT + 1V to 5.5V, 0.7µF < C OUT < 10µF, 0mA < I OUT < 250mA, EN rising until the output is enabled |                           |                           | 1%                        |                           |
| t ON                      | Turn-on time                      | From V EN > V IH to V OUT = 95% of V OUT(NOM) , T A = 25°C                                                                                         |                           | 80                        | 150                       | µs                        |

- (3) In applications where high power dissipation or poor package thermal resistance is present, the maximum ambient temperature can possibly have to be derated. Maximum ambient temperature (TA-MAX) is dependent on the maximum operating junction temperature (TJ-MAX-OP = 125°C), the maximum power dissipation of the device in the application (P D-MAX ), and the junction-to ambient thermal resistance of the device or package in the application R θJA  ), as given by the following equation: T A-MAX = TJ-MAX-OP - (RθJA × PD-MAX). See the Application and Implementation section.
- (4) The device maintains a stable, regulated output voltage without a load current.
- (5) Quiescent current is defined here as the difference in current between the input voltage source and the load at V OUT .
- (6) Ground current is defined here as the total current flowing to ground as a result of all input voltages applied to the device.
- (7) Dropout voltage is the voltage difference between the input and the output at which the output voltage drops to 100mV below the nominal value.
- (8) Short-circuit current (I SC) for the LP5907 is equivalent to current limit. To minimize thermal effects during testing, ISC is measured with VOUT pulled to 100mV below the nominal voltage.
- (9) This specification is verified by design.
- (10) There is a 1MΩ resistor between EN and ground on the device.

## 5.6 Output and Input Capacitors

over operating free-air temperature range (unless otherwise noted)

| PARAMETER   | PARAMETER                    | TEST CONDITIONS           |   MIN (1) |   TYP |   MAX | UNIT   |
|-------------|------------------------------|---------------------------|-----------|-------|-------|--------|
| C IN        | Input capacitance (2)        | Capacitance for stability |       0.7 |     1 |       | µF     |
| C OUT       | Output capacitance (2)       | Capacitance for stability |       0.7 |     1 |    10 | µF     |
| ESR         | Output/input capacitance (2) |                           |         5 |       |   500 | mΩ     |

- (2) This specification is verified by design.

<!-- image -->

<!-- image -->

## 5.7 Typical Characteristics

VIN = 3.7V, V OUT  = 2.8V, IOUT = 1mA, CIN = 1µF, COUT = 1µF, and TA = 25°C (unless otherwise noted)

<!-- image -->

Figure 5-1. Quiescent Current vs Input Voltage

<!-- image -->

Figure 5-3. VOUT vs VIN

<!-- image -->

Figure 5-5. Ground Current vs Output Current

<!-- image -->

D001

Figure 5-2. VEN Thresholds vs VIN

<!-- image -->

Figure 5-4. VOUT vs VIN

<!-- image -->

SVA-30180567

Figure 5-6. Load Regulation

<!-- image -->

## 5.7 Typical Characteristics (continued)

VIN = 3.7V, V OUT  = 2.8V, IOUT = 1mA, CIN = 1µF, COUT = 1µF, and TA = 25°C (unless otherwise noted)

<!-- image -->

Figure 5-7. ΔVOUT vs Temperature

<!-- image -->

Figure 5-9. Inrush Current

<!-- image -->

Figure 5-11. Line Transient

<!-- image -->

Figure 5-8. Line Regulation

<!-- image -->

Figure 5-10. Line Transient

<!-- image -->

<!-- image -->

<!-- image -->

## 5.7 Typical Characteristics (continued)

VIN = 3.7V, V OUT  = 2.8V, IOUT = 1mA, CIN = 1µF, COUT = 1µF, and TA = 25°C (unless otherwise noted)

<!-- image -->

Figure 5-13. Load Transient

<!-- image -->

Figure 5-15. Start-Up

<!-- image -->

Figure 5-17. Noise Density Test

<!-- image -->

Load = 0mA ↔ 250mA, 25°C

Figure 5-14. Load Transient

<!-- image -->

Figure 5-16. Start-Up

Figure 5-18. Dropout Voltage vs Load Current

<!-- image -->

<!-- image -->

## 5.7 Typical Characteristics (continued)

VIN = 3.7V, V OUT  = 2.8V, IOUT = 1mA, CIN = 1µF, COUT = 1µF, and TA = 25°C (unless otherwise noted)

<!-- image -->

Figure 5-19. PSRR Loads Averaged 100Hz to 100kHz

<!-- image -->

Figure 5-20. PSRR Loads Averaged 10Hz to 10MHz

<!-- image -->

<!-- image -->

## 6 Detailed Description

## 6.1 Overview

Designed to meet the needs of sensitive RF and analog circuits, the LP5907 provides low noise, high PSRR, low quiescent current, and low line and load transient response figures. Using innovative design techniques, the LP5907 offers class leading noise performance without the need for a separate noise filter capacitor.

The LP5907 is designed to perform with a single 1µF input capacitor and a single 1µF ceramic output capacitor. With a reasonable PCB layout, the single 1µF ceramic output capacitor can be placed up to 10cm away from the LP5907 device.

## 6.2 Functional Block Diagram

<!-- image -->

## 6.3 Feature Description

## 6.3.1 Enable (EN)

The LP5907 EN pin is internally held low by a 1MΩ resistor to GND. The EN pin voltage must be higher than the VIH  threshold to make sure that the device is fully enabled under all operating conditions. The EN pin voltage must be lower than the VIL threshold to make sure that the device is fully disabled and the automatic output discharge is activated.

## 6.3.2 Low Output Noise

Any internal noise at the LP5907 reference voltage is reduced by a first-order, low-pass RC filter before being passed to the output buffer stage. The low-pass RC filter has a -3-dB cut-off frequency of approximately 0.1Hz.

## 6.3.3 Output Automatic Discharge

The LP5907 output employs an internal 230Ω (typical) pulldown resistance to discharge the output when the EN pin is low and the device is disabled.

## 6.3.4 Remote Output Capacitor Placement

The LP5907 requires at least a 1µF capacitor at the OUT pin, but there are no strict requirements about the location of the capacitor in regards the OUT pin. In practical designs, the output capacitor can be located up to 10cm away from the LDO.

## 6.3.5 Thermal Overload Protection (TSD)

Thermal  shutdown  disables  the  output  when  the  junction  temperature  rises  to  approximately  160°C,  which allows  the  device  to  cool.  When  the  junction  temperature  cools  to  approximately  145°C,  the  output  circuitry enables. Based on power dissipation, thermal resistance, and ambient temperature, the thermal protection circuit can cycle on and off. This thermal cycling limits the dissipation of the regulator, and protects the regulator from damage as a result of overheating.

The  thermal  shutdown  circuitry  of  the  LP5907  is  designed  to  protect  against  temporary  thermal  overload conditions. The TSD circuitry is not intended to replace proper heat-sinking. Continuously running the LP5907 into thermal shutdown can degrade device reliability.

## 6.4 Device Functional Modes

## 6.4.1 Enable (EN)

The LP5907 enable (EN) pin is internally held low by a 1MΩ resistor to GND. The EN pin voltage must be higher than the VIH  threshold to make sure that the device is fully enabled under all operating conditions.

When the EN pin is pulled low, and the output is disabled, the output automatic discharge circuitry is activated. Any charge on the OUT pin is discharged to GND through the internal 230Ω (typical) pulldown resistance.

## 6.4.2 Minimum Operating Input Voltage (VIN)

The LP5907 does not include any dedicated UVLO circuitry. The LP5907 internal circuitry is not fully functional until V IN is at least 2.2V. The output voltage is not regulated until V IN  has reached at least the greater of 2.2V or (VOUT + VDO).

<!-- image -->

<!-- image -->

## 7 Application and Implementation

## Note

Information  in  the  following  applications  sections  is  not  part  of  the  TI  component  specification, and  TI does  not  warrant its accuracy  or completeness.  TI's customers  are  responsible  for determining suitability of components for their purposes, as well as validating and testing their design implementation to confirm system functionality.

## 7.1 Application Information

The  LP5907  is  designed  to  meet  the  requirements  of  RF  and  analog  circuits,  by  providing  low  noise,  high PSRR, low quiescent current, and low line or load transient response figures. The device offers excellent noise performance without the need for a noise bypass capacitor and is stable with input and output capacitors with a value of 1µF. The LP5907 delivers this performance in industry standard packages such as DSBGA, X2SON, and SOT-23 which, for this device, are specified with an operating junction temperature (T J ) of -40°C to 125°C.

## 7.2 Typical Application

Figure 7-1 shows the typical application circuit for the LP5907. Input and output capacitances can be increased, if needed, above the 1µF minimum for some applications.

Figure 7-1. LP5907 Typical Application

<!-- image -->

## 7.2.1 Design Requirements

Table 7-1 summarizes the design requirements for Figure 7-1.

Table 7-1. Design Parameters

| DESIGN PARAMETER                 | EXAMPLE VALUE   |
|----------------------------------|-----------------|
| Input voltage range              | 2.2V to 5.5V    |
| Output voltage                   | 1.8V            |
| Output current                   | 200mA           |
| Output capacitor range           | 0.7µF to 10µF   |
| Input/output capacitor ESR range | 5mΩ to 500mΩ    |

## 7.2.2 Detailed Design Procedure

## 7.2.2.1 Custom Design With WEBENCH® Tools

Click here to create a custom design using the LP5907 device with the WEBENCH® Power Designer.

1. Start by entering the input voltage (V IN ), output voltage (V OUT), and output current (IOUT) requirements.
2. Optimize the design for key parameters such as efficiency, footprint, and cost using the optimizer dial.
3. Compare the generated design with other possible solutions from Texas Instruments.

The WEBENCH Power Designer provides a customized schematic along with a list of materials with real-time pricing and component availability.

In most cases, these actions are available:

- Run electrical simulations to see important waveforms and circuit performance
- Run thermal simulations to understand board thermal performance
- Export customized schematic and layout into popular CAD formats
- Print PDF reports for the design, and share the design with colleagues

Get more information about WEBENCH tools at www.ti.com/WEBENCH.

## 7.2.2.2 Power Dissipation and Device Operation

The permissible power dissipation for any package is a measure of the capability of the device to pass heat from the power source, the junctions of the device, to the ultimate heat sink, the ambient environment. Thus, the power dissipation is dependent on the ambient temperature and the thermal resistance across the various interfaces between the die junction and ambient air.

The maximum allowable power dissipation for the device in a given package can be calculated using Equation 1:

<!-- formula-not-decoded -->

The actual power being dissipated in the device can be represented by Equation 2:

<!-- formula-not-decoded -->

These two equations establish the relationship between the maximum power dissipation allowed in regards to thermal consideration, the voltage drop across the device, and the continuous current capability of the device. Use these two equations to determine the optimum operating conditions for the device in the application.

In applications where lower power dissipation (PD) or excellent package thermal resistance (RθJA) is present, the maximum ambient temperature (TA-MAX) can be increased.

In  applications  where  high  power  dissipation  or  poor  package  thermal  resistance  is  present,  the  maximum ambient  temperature  (TA-MAX)  can  be  derated.  TA-MAX  is  dependent  on  the  maximum  operating  junction temperature  (TJ-MAX-OP  =  125°C),  the  maximum  allowable  power  dissipation  in  the  device  package  in  the application (P D-MAX ), and the junction-to ambient thermal resistance of the device or package in the application (RθJA), as given by Equation 3:

<!-- formula-not-decoded -->

Alternately, if TA-MAX cannot be derated, the PD value must be reduced. This reduction can be accomplished by reducing VIN in the VIN-VOUT term as long as the minimum VIN is met, or by reducing the IOUT term, or by some combination of the two.

## 7.2.2.3 External Capacitors

Like most low-dropout regulators, the LP5907 requires external capacitors for regulator stability. The device is specifically designed for portable applications requiring minimum board space and smallest components. These capacitors must be correctly selected for good performance.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 7.2.2.4 Input Capacitor

An input capacitor is required for stability.  The  input  capacitor  must  be  at  least  equal  to,  or  greater  than,  the output  capacitor  for  good  load  transient  performance.  Connect  at  least  a  1µF  capacitor  between  the  LP5907 input  pin  and  ground  for  stable  operation  over  the  full  load  current  range.  Basically,  having  more  output capacitance than input is acceptable, as long as the input is at least 1µF.

The input capacitor must be located a distance of not more than 1cm from the input pin and returned to a clean analog ground. Any good quality ceramic, tantalum, or film capacitor can be used at the input.

## Note

To provide stable operation, good PCB practices must be used to minimize ground impedance and to keep input inductance low. If these conditions cannot be met, or if long leads are used to connect the battery or other power source to the LP5907, increase the input capacitor to at least 10µF. Also, tantalum capacitors can suffer catastrophic failures resulting from surge current when connected to a low-impedance source of power (such as a battery or a very large capacitor). If a tantalum capacitor is used at the input, verify by the manufacturer that the capacitor has a surge current rating sufficient for the application. The initial tolerance, applied voltage derating, and temperature coefficient must all be considered when selecting the input capacitor to make sure that the actual capacitance is never less than 0.7µF over the entire operating range.

## 7.2.2.5 Output Capacitor

The LP5907 is designed specifically to work with a very small ceramic output capacitor, typically 1µF. A ceramic capacitor (dielectric types X5R or X7R) in the 1µF to 10µF range, and with ESR between 5mΩ to 500mΩ, is suitable in the LP5907 application circuit. For this device, connect the output capacitor between the OUT pin with a good connection back to the GND pin.

Tantalum  or  film  capacitors  can  also  be  used  at  the  device  output,  V OUT,  but  these  are  not  as  attractive  for reasons of size and cost (see the Capacitor Characteristics section).

The output capacitor must meet the requirement for the minimum value of capacitance and have an ESR value that  is  within  the  range  of  5mΩ  to  500mΩ  for  stability.  Like  the  input  capacitor,  the  initial  tolerance,  applied voltage derating, and temperature coefficient must all be considered when selecting the input capacitor to make sure that the actual capacitance is never less than 0.7µF over the entire operating range.

## 7.2.2.6 Capacitor Characteristics

The  LP5907  is  designed  to  work  with  ceramic  capacitors  on  the  input  and  output  to  take  advantage  of  the benefits these components offer. For capacitance values in the range of 1µF to 10µF, ceramic capacitors are the smallest, least expensive and have the lowest ESR values, thus making them best for eliminating high-frequency noise. The ESR of a typical 1µF ceramic capacitor is in the range of 20mΩ to 40mΩ, which easily meets the ESR requirement for stability for the LP5907.

A  better  choice  for  temperature  coefficient  in  a  ceramic  capacitor  is  X7R.  This  type  of  capacitor  is  the most  stable  and  holds  the  capacitance  within  ±15%  over  the  temperature  range.  Tantalum  capacitors  are less  desirable  than  ceramic  for  use  as  output  capacitors  because  they  are  more  expensive  when  comparing equivalent capacitance and voltage ratings in the 1µF to 10µF range.

Another  important  consideration  is  that  tantalum  capacitors  have  higher  ESR  values  than  equivalent  size ceramics.  Which  means  that  although  a  tantalum  capacitor  can  possibly  be  found  with  an  ESR  value  within the  stable  range,  the  capacitor  must  be  larger  in  capacitance  (which  means  bigger  and  more  costly)  than  a ceramic capacitor with the same ESR value. The ESR of a typical tantalum increases by approximately 2:1 when the temperature goes from 25°C down to -40°C, so some guard band must be allowed.

## 7.2.2.7 Remote Capacitor Operation

The LP5907 requires at least a 1µF capacitor at the OUT pin, but there are no strict requirements about the location of the capacitor in regards to the pin. In practical designs the output capacitor can be located up to 10cm away from the LDO. Which means that there is no need to have a special capacitor close to the output pin if there is already respective capacitors in the system (such as a capacitor at the input of supplied device). The remote capacitor feature helps minimize the number of capacitors in the system.

In general, keep the wiring parasitic inductance at a minimum, which means use traces as wide as possible from the LDO output to the capacitors, thus keeping the LDO output trace layer as close to ground layer as possible and avoiding  vias  on  the  path.  If  vias  must  be  used,  use  as  many  vias  as  possible  between  the  connection layers. Keep parasitic wiring inductance less than 35nH. For applications with fast load transients, use an input capacitor equal to or larger to the sum of the capacitance at the output node for best load transient performance.

## 7.2.2.8 No-Load Stability

The LP5907 remains stable, and in regulation, with no external load.

## 7.2.2.9 Enable Control

The LP5907 can be switched on or off by a logic input at the EN pin. A voltage on this pin greater than V IH  turns the device on, and a voltage less than V IL  turns the device off.

When the EN pin is low, the regulator output is off and the device typically consumes less than 1μA. Additionally, an output pulldown circuit is activated that makes sure any charge stored on C OUT  is discharged to ground.

If the application does not require the shutdown feature, the EN pin can be tied directly to the IN pin to keep the regulator output permanently on.

An internal 1MΩ pulldown resistor ties the EN input to ground, making sure the device remains off if the EN pin is left open circuit. To provide proper operation, the signal source used to drive the EN pin must be able to swing above and below the specified turn-on or turn-off voltage thresholds listed in the Electrical Characteristics under VIL  and V IH .

## 7.2.3 Application Curves

<!-- image -->

## 7.3 Power Supply Recommendations

This device is designed to operate from an input supply voltage range of 2.2V to 5.5V. The input supply must be well regulated and free of spurious noise. To make sure that the LP5907 output voltage is well regulated and dynamic performance is optimum, the input supply must be at least VOUT + 1V. A minimum capacitor value of 1µF is required to be within 1cm of the IN pin.

<!-- image -->

<!-- image -->

<!-- image -->

## 7.4 Layout

## 7.4.1 Layout Guidelines

The dynamic performance of the LP5907 is dependent on the layout of the PCB. PCB layout practices that are adequate for typical LDOs can degrade the PSRR, noise, or transient performance of the LP5907.

Best performance is achieved by placing CIN and COUT on the same side of the PCB as the LP5907, and as close to the package as practical. The ground connections for CIN and COUT must route back to the LP5907 ground pin using as wide and short of a copper trace as practical.

Connections  using  long  trace  lengths,  narrow  trace  widths,  and  connections  through  vias  must  be  avoided. These  connections  add  parasitic  inductances  and  resistance  that  results  in  inferior  performance,  especially during transient conditions.

## 7.4.1.1 X2SON Mounting

The  X2SON  package  thermal  pad  must  be  soldered  to  the  printed  circuit  board  for  proper  thermal  and mechanical performance. For more information, see the QFN/SON PCB Attachment application note.

## 7.4.1.2 DSBGA Mounting

The DSBGA package requires specific mounting techniques, which are detailed in AN-1112 DSBGA Wafer Level Chip Scale Package application note. For best results during assembly, alignment ordinals on the PC board can be used to facilitate placement of the DSBGA device.

## 7.4.1.3 DSBGA Light Sensitivity

Exposing  the  DSBGA  device  to  direct  light  can  cause  incorrect  operation  of  the  device.  Light  sources  such as  halogen  lamps  can  affect  electrical  performance  if  these  sources  are  situated  in  proximity  to  the  device. Light with wavelengths in the red and infrared part of the spectrum have the most detrimental effect; thus, the fluorescent lighting used inside most buildings has very little effect on performance.

## 7.4.2 Layout Examples

Figure 7-4. SOT-23 Typical Layout

<!-- image -->

<!-- image -->

<!-- image -->

Figure 7-5. X2SON Typical Layout

<!-- image -->

Figure 7-6. DSBGA Typical Layout

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 8 Device and Documentation Support

## 8.1 Documentation Support

## 8.1.1 Custom Design With WEBENCH® Tools

Click here to create a custom design using the LP5907 device with the WEBENCH® Power Designer.

1. Start by entering the input voltage (V IN ), output voltage (V OUT), and output current (IOUT) requirements.
2. Optimize the design for key parameters such as efficiency, footprint, and cost using the optimizer dial.
3. Compare the generated design with other possible solutions from Texas Instruments.

The WEBENCH Power Designer provides a customized schematic along with a list of materials with real-time pricing and component availability.

In most cases, these actions are available:

- Run electrical simulations to see important waveforms and circuit performance
- Run thermal simulations to understand board thermal performance
- Export customized schematic and layout into popular CAD formats
- Print PDF reports for the design, and share the design with colleagues

Get more information about WEBENCH tools at www.ti.com/WEBENCH.

## 8.1.2 Related Documentation

For related documentation, see the following:

- [Texas Instruments, AN-1112 DSBGA Wafer Level Chip Scale Package application note](https://www.ti.com/lit/pdf/SNVA009)
- [Texas Instruments, QFN/SON PCB Attachment application note](https://www.ti.com/lit/pdf/SLUA271)

## 8.2 Receiving Notification of Documentation Updates

To  receive  notification  of  documentation  updates,  navigate  to  the  device  product  folder  on  ti.com.  Click  on Notifications to  register and receive a weekly digest of any product information that has changed. For change details, review the revision history included in any revised document.

## 8.3 Support Resources

TI E2E ™  support forums are an engineer's go-to source for fast, verified answers and design help - straight from the experts. Search existing answers or ask your own question to get the quick design help you need.

Linked content is provided "AS IS" by the respective contributors. They do not constitute TI specifications and do not necessarily reflect TI's views; see TI's Terms of Use.

## 8.4 Trademarks

TI E2E ™  is a trademark of Texas Instruments.

WEBENCH ®  is a registered trademark of Texas Instruments.

All trademarks are the property of their respective owners.

## 8.5 Electrostatic Discharge Caution

<!-- image -->

This integrated circuit can be damaged by ESD. Texas Instruments recommends that all integrated circuits be handled with appropriate precautions. Failure to observe proper handling and installation procedures can cause damage.

ESD damage can range from subtle performance degradation to complete device failure. Precision integrated circuits may be more susceptible to damage because very small parametric changes could cause the device not to meet its published specifications.

## 8.6 Glossary

[TI Glossary](https://www.ti.com/lit/pdf/SLYZ022)

This glossary lists and explains terms, acronyms, and definitions.

<!-- image -->

## 9 Revision History

NOTE: Page numbers for previous revisions may differ from page numbers in the current version.

| Changes from Revision P (January 2024) to Revision Q (July 2025)                                                                               | Page   |
|------------------------------------------------------------------------------------------------------------------------------------------------|--------|
| • Changed 0.5µF to 0.7µF in footnote 1 of Output and Input Capacitors table.....................................................6              |        |
| Changes from Revision O (June 2020) to Revision P (January 2024)                                                                               | Page   |
| • Updated the numbering format for tables, figures, and cross-references throughout the document.................                              | 1      |
| • Added YCR to pinout caption of Pin Configuration and Functions section.........................................................3             |        |
| • Added YCR column to Thermal Information table..............................................................................................5 |        |

## 10 Mechanical, Packaging, and Orderable Information

The  following  pages  include  mechanical,  packaging,  and  orderable  information.  This  information  is  the  most current data available for the designated devices. This data is subject to change without notice and revision of this document. For browser-based versions of this data sheet, refer to the left-hand navigation.

<!-- image -->

<!-- image -->

ÍNSTRUMENTS

www.ti.com

## PACKAGING INFORMATION

| Orderable part number   | Status (1)   | Material type (2)   | Package &#124; Pins   | Package qty &#124; Carrier   | RoHS (3)   | Lead finish/ Ball material (4)   | MSL rating/ Peak reflow (5)   | Op temp (°C)   | Part marking (6)   |
|-------------------------|--------------|---------------------|-----------------------|------------------------------|------------|----------------------------------|-------------------------------|----------------|--------------------|
| LP5907A28YKMR           | Active       | Production          | DSBGA (YKM) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | Q                  |
| LP5907A28YKMR.B         | Active       | Production          | DSBGA (YKM) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | Q                  |
| LP5907A33YKMR           | Active       | Production          | DSBGA (YKM) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | N                  |
| LP5907A33YKMR.B         | Active       | Production          | DSBGA (YKM) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | N                  |
| LP5907MFX-1.2/NOPB      | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU &#124; SN                 | Level-1-260C-UNLIM            | -40 to 125     | LLTB               |
| LP5907MFX-1.2/NOPB.A    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | LLTB               |
| LP5907MFX-1.2/NOPB.B    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | LLTB               |
| LP5907MFX-1.5/NOPB      | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU &#124; SN                 | Level-1-260C-UNLIM            | -40 to 125     | LN8B               |
| LP5907MFX-1.5/NOPB.A    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | LN8B               |
| LP5907MFX-1.5/NOPB.B    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | LN8B               |
| LP5907MFX-1.8/NOPB      | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU &#124; SN                 | Level-1-260C-UNLIM            | -40 to 125     | LLUB               |
| LP5907MFX-1.8/NOPB.A    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | LLUB               |
| LP5907MFX-1.8/NOPB.B    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | LLUB               |
| LP5907MFX-2.5/NOPB      | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU &#124; SN                 | Level-1-260C-UNLIM            | -40 to 125     | LN7B               |
| LP5907MFX-2.5/NOPB.A    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | LN7B               |
| LP5907MFX-2.5/NOPB.B    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | LN7B               |
| LP5907MFX-2.8/NOPB      | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU &#124; SN                 | Level-1-260C-UNLIM            | -40 to 125     | LLYB               |
| LP5907MFX-2.8/NOPB.A    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | LLYB               |
| LP5907MFX-2.8/NOPB.B    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | LLYB               |
| LP5907MFX-2.85/NO.A     | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | LN4B               |
| LP5907MFX-2.85/NOPB     | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU &#124; SN                 | Level-1-260C-UNLIM            | -40 to 125     | LN4B               |
| LP5907MFX-2.9/NOPB      | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU &#124; SN                 | Level-1-260C-UNLIM            | -40 to 125     | 1E5X               |
| LP5907MFX-2.9/NOPB.A    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | 1E5X               |
| LP5907MFX-2.9/NOPB.B    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | 1E5X               |
| LP5907MFX-3.0/NOPB      | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU &#124; SN                 | Level-1-260C-UNLIM            | -40 to 125     | LLZB               |
| LP5907MFX-3.0/NOPB.A    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | LLZB               |
| LP5907MFX-3.0/NOPB.B    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | LLZB               |
| LP5907MFX-3.1/NOPB      | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU &#124; SN                 | Level-1-260C-UNLIM            | -40 to 125     | LN5B               |
| LP5907MFX-3.1/NOPB.A    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | LN5B               |

<!-- image -->

ÍNSTRUMENTS

www.ti.com

## PACKAGE OPTION ADDENDUM

7-Nov-2025

| Orderable part number   | Status (1)   | Material type (2)   | Package &#124; Pins   | Package qty &#124; Carrier   | RoHS (3)   | Lead finish/ Ball material (4)   | MSL rating/ Peak reflow (5)   | Op temp (°C)   | Part marking (6)   |
|-------------------------|--------------|---------------------|-----------------------|------------------------------|------------|----------------------------------|-------------------------------|----------------|--------------------|
| LP5907MFX-3.1/NOPB.B    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | LN5B               |
| LP5907MFX-3.2/NOPB      | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU &#124; SN                 | Level-1-260C-UNLIM            | -40 to 125     | LN6B               |
| LP5907MFX-3.2/NOPB.A    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | LN6B               |
| LP5907MFX-3.2/NOPB.B    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | LN6B               |
| LP5907MFX-3.3/NOPB      | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU &#124; SN                 | Level-1-260C-UNLIM            | -40 to 125     | LLVB               |
| LP5907MFX-3.3/NOPB.A    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | LLVB               |
| LP5907MFX-3.3/NOPB.B    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | LLVB               |
| LP5907MFX-4.5/NOPB      | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU &#124; SN                 | Level-1-260C-UNLIM            | -40 to 125     | LLXB               |
| LP5907MFX-4.5/NOPB.A    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | LLXB               |
| LP5907MFX-4.5/NOPB.B    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | LLXB               |
| LP5907MFX1.2NOPBG4.A    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | -          | Call TI                          | Call TI                       | -40 to 125     |                    |
| LP5907MFX1.2NOPBG4.B    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | -          | Call TI                          | Call TI                       | -40 to 125     |                    |
| LP5907MFX1.8NOPBG4.A    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | -          | Call TI                          | Call TI                       | -40 to 125     |                    |
| LP5907MFX1.8NOPBG4.B    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | -          | Call TI                          | Call TI                       | -40 to 125     |                    |
| LP5907MFX2.5NOPBG4.A    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | -          | Call TI                          | Call TI                       | -40 to 125     |                    |
| LP5907MFX2.5NOPBG4.B    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | -          | Call TI                          | Call TI                       | -40 to 125     |                    |
| LP5907MFX2.8NOPBG4.A    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | -          | Call TI                          | Call TI                       | -40 to 125     |                    |
| LP5907MFX2.8NOPBG4.B    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | -          | Call TI                          | Call TI                       | -40 to 125     |                    |
| LP5907MFX3.0NOPBG4.A    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | -          | Call TI                          | Call TI                       | -40 to 125     |                    |
| LP5907MFX3.0NOPBG4.B    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | -          | Call TI                          | Call TI                       | -40 to 125     |                    |
| LP5907MFX3.1NOPBG4.A    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | -          | Call TI                          | Call TI                       | -40 to 125     |                    |
| LP5907MFX3.1NOPBG4.B    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | -          | Call TI                          | Call TI                       | -40 to 125     |                    |
| LP5907MFX3.2NOPBG4.A    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | -          | Call TI                          | Call TI                       | -40 to 125     |                    |
| LP5907MFX3.2NOPBG4.B    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | -          | Call TI                          | Call TI                       | -40 to 125     |                    |
| LP5907MFX3.3NOPBG4.A    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | -          | Call TI                          | Call TI                       | -40 to 125     |                    |
| LP5907MFX3.3NOPBG4.B    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | -          | Call TI                          | Call TI                       | -40 to 125     |                    |
| LP5907MFX4.5NOPBG4.A    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | -          | Call TI                          | Call TI                       | -40 to 125     |                    |
| LP5907MFX4.5NOPBG4.B    | Active       | Production          | SOT-23 (DBV) &#124; 5 | 3000 &#124; LARGE T&R        | -          | Call TI                          | Call TI                       | -40 to 125     |                    |
| LP5907SNX-1.2/NOPB      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CF                 |
| LP5907SNX-1.2/NOPB.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CF                 |
| LP5907SNX-1.2/NOPB.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CF                 |

<!-- image -->

ÍNSTRUMENTS

www.ti.com

## PACKAGE OPTION ADDENDUM

7-Nov-2025

| Orderable part number   | Status (1)   | Material type (2)   | Package &#124; Pins   | Package qty &#124; Carrier   | RoHS (3)   | Lead finish/ Ball material (4)   | MSL rating/ Peak reflow (5)   | Op temp (°C)   | Part marking (6)   |
|-------------------------|--------------|---------------------|-----------------------|------------------------------|------------|----------------------------------|-------------------------------|----------------|--------------------|
| LP5907SNX-1.8/NOPB      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CG                 |
| LP5907SNX-1.8/NOPB.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CG                 |
| LP5907SNX-1.8/NOPB.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CG                 |
| LP5907SNX-1.9           | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | 3Z                 |
| LP5907SNX-1.9.A         | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | 3Z                 |
| LP5907SNX-1.9.B         | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | 3Z                 |
| LP5907SNX-2.2/NOPB      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | EP                 |
| LP5907SNX-2.2/NOPB.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | EP                 |
| LP5907SNX-2.2/NOPB.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | EP                 |
| LP5907SNX-2.5/NOPB      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | F9                 |
| LP5907SNX-2.5/NOPB.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | F9                 |
| LP5907SNX-2.5/NOPB.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | F9                 |
| LP5907SNX-2.7/NOPB      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CH                 |
| LP5907SNX-2.7/NOPB.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CH                 |
| LP5907SNX-2.7/NOPB.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CH                 |
| LP5907SNX-2.75          | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | HI                 |
| LP5907SNX-2.75.A        | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | HI                 |
| LP5907SNX-2.75.B        | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | HI                 |
| LP5907SNX-2.8/NOPB      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CI                 |
| LP5907SNX-2.8/NOPB.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CI                 |
| LP5907SNX-2.8/NOPB.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CI                 |
| LP5907SNX-2.85/G4       | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CJ                 |
| LP5907SNX-2.85/G4.A     | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CJ                 |
| LP5907SNX-2.85/G4.B     | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CJ                 |
| LP5907SNX-2.85/NO.A     | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CJ                 |
| LP5907SNX-2.85/NOPB     | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CJ                 |
| LP5907SNX-2.9/NOPB      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | GV                 |
| LP5907SNX-2.9/NOPB.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | GV                 |
| LP5907SNX-2.9/NOPB.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | GV                 |
| LP5907SNX-3.0/NOPB      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CK                 |
| LP5907SNX-3.0/NOPB.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CK                 |

<!-- image -->

ÍNSTRUMENTS

www.ti.com

## PACKAGE OPTION ADDENDUM

7-Nov-2025

| Orderable part number   | Status (1)   | Material type (2)   | Package &#124; Pins   | Package qty &#124; Carrier   | RoHS (3)   | Lead finish/ Ball material (4)   | MSL rating/ Peak reflow (5)   | Op temp (°C)   | Part marking (6)   |
|-------------------------|--------------|---------------------|-----------------------|------------------------------|------------|----------------------------------|-------------------------------|----------------|--------------------|
| LP5907SNX-3.0/NOPB.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CK                 |
| LP5907SNX-3.1/NOPB      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CL                 |
| LP5907SNX-3.1/NOPB.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CL                 |
| LP5907SNX-3.1/NOPB.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CL                 |
| LP5907SNX-3.2/NOPB      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CM                 |
| LP5907SNX-3.2/NOPB.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CM                 |
| LP5907SNX-3.2/NOPB.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CM                 |
| LP5907SNX-3.3/NOPB      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CN                 |
| LP5907SNX-3.3/NOPB.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CN                 |
| LP5907SNX-3.3/NOPB.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CN                 |
| LP5907SNX-4.0/NOPB      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | GU                 |
| LP5907SNX-4.0/NOPB.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | GU                 |
| LP5907SNX-4.0/NOPB.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | GU                 |
| LP5907SNX-4.5/NOPB      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CO                 |
| LP5907SNX-4.5/NOPB.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CO                 |
| LP5907SNX-4.5/NOPB.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CO                 |
| LP5907SNX1.2NOPBG4      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CF                 |
| LP5907SNX1.2NOPBG4.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CF                 |
| LP5907SNX1.2NOPBG4.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CF                 |
| LP5907SNX1.8NOPBG4      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CG                 |
| LP5907SNX1.8NOPBG4.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CG                 |
| LP5907SNX1.8NOPBG4.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CG                 |
| LP5907SNX2.2NOPBG4      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | EP                 |
| LP5907SNX2.2NOPBG4.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | EP                 |
| LP5907SNX2.2NOPBG4.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | EP                 |
| LP5907SNX2.5NOPBG4      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | F9                 |
| LP5907SNX2.5NOPBG4.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | F9                 |
| LP5907SNX2.5NOPBG4.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | F9                 |
| LP5907SNX2.7NOPBG4      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CH                 |
| LP5907SNX2.7NOPBG4.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CH                 |
| LP5907SNX2.7NOPBG4.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CH                 |

<!-- image -->

ÍNSTRUMENTS

www.ti.com

## PACKAGE OPTION ADDENDUM

7-Nov-2025

| Orderable part number   | Status (1)   | Material type (2)   | Package &#124; Pins   | Package qty &#124; Carrier   | RoHS (3)   | Lead finish/ Ball material (4)   | MSL rating/ Peak reflow (5)   | Op temp (°C)   | Part marking (6)   |
|-------------------------|--------------|---------------------|-----------------------|------------------------------|------------|----------------------------------|-------------------------------|----------------|--------------------|
| LP5907SNX2.8NOPBG4      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CI                 |
| LP5907SNX2.8NOPBG4.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CI                 |
| LP5907SNX2.8NOPBG4.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CI                 |
| LP5907SNX2.9NOPBG4      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | GV                 |
| LP5907SNX2.9NOPBG4.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | GV                 |
| LP5907SNX2.9NOPBG4.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | GV                 |
| LP5907SNX3.0NOPBG4      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CK                 |
| LP5907SNX3.0NOPBG4.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CK                 |
| LP5907SNX3.0NOPBG4.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CK                 |
| LP5907SNX3.1NOPBG4      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CL                 |
| LP5907SNX3.1NOPBG4.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CL                 |
| LP5907SNX3.1NOPBG4.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CL                 |
| LP5907SNX3.2NOPBG4      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CM                 |
| LP5907SNX3.2NOPBG4.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CM                 |
| LP5907SNX3.2NOPBG4.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CM                 |
| LP5907SNX3.3NOPBG4      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CN                 |
| LP5907SNX3.3NOPBG4.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CN                 |
| LP5907SNX3.3NOPBG4.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CN                 |
| LP5907SNX4.0NOPBG4      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | GU                 |
| LP5907SNX4.0NOPBG4.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | GU                 |
| LP5907SNX4.0NOPBG4.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | GU                 |
| LP5907SNX4.5NOPBG4      | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CO                 |
| LP5907SNX4.5NOPBG4.A    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CO                 |
| LP5907SNX4.5NOPBG4.B    | Active       | Production          | X2SON (DQN) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | NIPDAU                           | Level-1-260C-UNLIM            | -40 to 125     | CO                 |
| LP5907UVE-1.2/NOPB      | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | R                  |
| LP5907UVE-1.2/NOPB.A    | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | R                  |
| LP5907UVE-1.2/NOPB.B    | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | R                  |
| LP5907UVE-1.8/NOPB      | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | S                  |
| LP5907UVE-1.8/NOPB.A    | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | S                  |
| LP5907UVE-1.8/NOPB.B    | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | S                  |
| LP5907UVE-2.8/NOPB      | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | U                  |

<!-- image -->

ÍNSTRUMENTS

www.ti.com

## PACKAGE OPTION ADDENDUM

7-Nov-2025

| Orderable part number   | Status (1)   | Material type (2)   | Package &#124; Pins   | Package qty &#124; Carrier   | RoHS (3)   | Lead finish/ Ball material (4)   | MSL rating/ Peak reflow (5)   | Op temp (°C)   | Part marking (6)   |
|-------------------------|--------------|---------------------|-----------------------|------------------------------|------------|----------------------------------|-------------------------------|----------------|--------------------|
| LP5907UVE-2.8/NOPB.A    | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | U                  |
| LP5907UVE-2.8/NOPB.B    | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | U                  |
| LP5907UVE-2.85/NO.A     | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | V                  |
| LP5907UVE-2.85/NOPB     | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | V                  |
| LP5907UVE-3.0/NOPB      | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | B                  |
| LP5907UVE-3.0/NOPB.A    | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | B                  |
| LP5907UVE-3.0/NOPB.B    | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | B                  |
| LP5907UVE-3.1/NOPB      | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | X                  |
| LP5907UVE-3.1/NOPB.A    | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | X                  |
| LP5907UVE-3.2/NOPB      | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | C                  |
| LP5907UVE-3.2/NOPB.A    | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | C                  |
| LP5907UVE-3.2/NOPB.B    | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | C                  |
| LP5907UVE-3.3/NOPB      | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | D                  |
| LP5907UVE-3.3/NOPB.A    | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | D                  |
| LP5907UVE-3.3/NOPB.B    | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | D                  |
| LP5907UVE-4.5/NOPB      | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | Z                  |
| LP5907UVE-4.5/NOPB.A    | Active       | Production          | DSBGA (YKE) &#124; 4  | 250 &#124; SMALL T&R         | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | Z                  |
| LP5907UVX-1.2/NOPB      | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | R                  |
| LP5907UVX-1.2/NOPB.A    | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | R                  |
| LP5907UVX-1.2/NOPB.B    | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | R                  |
| LP5907UVX-1.8/NOPB      | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | S                  |
| LP5907UVX-1.8/NOPB.A    | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | S                  |
| LP5907UVX-1.8/NOPB.B    | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | S                  |
| LP5907UVX-2.5/NOPB      | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | E                  |
| LP5907UVX-2.5/NOPB.A    | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | E                  |
| LP5907UVX-2.5/NOPB.B    | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | E                  |
| LP5907UVX-2.8/NOPB      | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | U                  |
| LP5907UVX-2.8/NOPB.A    | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | U                  |
| LP5907UVX-2.8/NOPB.B    | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | U                  |
| LP5907UVX-2.85/NO.A     | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | V                  |
| LP5907UVX-2.85/NOPB     | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | V                  |

<!-- image -->

ÍNSTRUMENTS

www.ti.com

## PACKAGE OPTION ADDENDUM

7-Nov-2025

| Orderable part number   | Status (1)   | Material type (2)   | Package &#124; Pins   | Package qty &#124; Carrier   | RoHS (3)   | Lead finish/ Ball material (4)   | MSL rating/ Peak reflow (5)   | Op temp (°C)   | Part marking (6)   |
|-------------------------|--------------|---------------------|-----------------------|------------------------------|------------|----------------------------------|-------------------------------|----------------|--------------------|
| LP5907UVX-3.0/NOPB      | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | B                  |
| LP5907UVX-3.0/NOPB.A    | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | B                  |
| LP5907UVX-3.0/NOPB.B    | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | B                  |
| LP5907UVX-3.1/NOPB      | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | X                  |
| LP5907UVX-3.1/NOPB.A    | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | X                  |
| LP5907UVX-3.2/NOPB      | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | C                  |
| LP5907UVX-3.2/NOPB.A    | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | C                  |
| LP5907UVX-3.2/NOPB.B    | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | C                  |
| LP5907UVX-3.3/NOPB      | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | D                  |
| LP5907UVX-3.3/NOPB.A    | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | D                  |
| LP5907UVX-3.3/NOPB.B    | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | D                  |
| LP5907UVX-4.5/NOPB      | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | Z                  |
| LP5907UVX-4.5/NOPB.A    | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | Z                  |
| LP5907UVX19/NOPB        | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | 8                  |
| LP5907UVX19/NOPB.A      | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | 8                  |
| LP5907UVX19/NOPB.B      | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | 8                  |
| LP5907UVX37/NOPB        | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | 9                  |
| LP5907UVX37/NOPB.A      | Active       | Production          | DSBGA (YKE) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | 9                  |
| LP5907YKGR-2.8          | Active       | Production          | DSBGA (YKG) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | 3                  |
| LP5907YKGR-2.8.B        | Active       | Production          | DSBGA (YKG) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | 3                  |
| LP5907YKGR-2.825        | Active       | Production          | DSBGA (YKG) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | 5                  |
| LP5907YKGR-2.825.B      | Active       | Production          | DSBGA (YKG) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | 5                  |
| LP5907YKGR-2.85         | Active       | Production          | DSBGA (YKG) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | P                  |
| LP5907YKGR-2.85.B       | Active       | Production          | DSBGA (YKG) &#124; 4  | 3000 &#124; LARGE T&R        | Yes        | SNAGCU                           | Level-1-260C-UNLIM            | -40 to 125     | P                  |

<!-- image -->

ÍNSTRUMENTS

www.ti.com

## PACKAGE OPTION ADDENDUM

7-Nov-2025

- (4) Lead finish/Ball material: Parts may have multiple material finish options. Finish options are separated by a vertical ruled line. Lead finish/Ball material values may wrap to two lines if the finish value exceeds the maximum column width.
- (5) MSL rating/Peak reflow: The moisture sensitivity level ratings and peak solder (reflow) temperatures. In the event that a part has multiple moisture sensitivity ratings, only the lowest level per JEDEC standards is shown. Refer to the shipping label for the actual reflow temperature that will be used to mount the part to the printed circuit board.
- (6) Part marking: There may be an additional marking, which relates to the logo, the lot trace code information, or the environmental category of the part.

Multiple part markings will be inside parentheses. Only one part marking contained in parentheses and separated by a "~" will appear on a part. If a line is indented then it is a continuation of the previous line and the two combined represent the entire part marking for that device.

Important Information and Disclaimer: The information provided on this page represents TI's knowledge and belief as of the date that it is provided. TI bases its knowledge and belief on information provided by third parties, and makes no representation or warranty as to the accuracy of such information. Efforts are underway to better integrate information from third parties. TI has taken and continues to take reasonable steps to provide representative and accurate information but may not have conducted destructive testing or chemical analysis on incoming materials and chemicals. TI and TI suppliers consider certain information to be proprietary, and thus CAS numbers and other limited information may not be available for release.

In no event shall TI's liability arising out of such information exceed the total purchase price of the TI part(s) at issue in this document sold by TI to Customer on an annual basis.

## OTHER QUALIFIED VERSIONS OF LP5907 :

- ·

- Automotive : LP5907-Q1

NOTE: Qualified Version Definitions:

- Automotive - Q100 devices qualified for high-reliability automotive applications targeting zero defects

<!-- image -->

ÎNSTRUMENTS

www.ti.com

## TAPE AND REEL INFORMATION

<!-- image -->

QUADRANT ASSIGNMENTS FOR PIN 1 ORIENTATION IN TAPE

<!-- image -->

| Device             | Package Type   | Package Drawing   |   Pins |   SPQ |   Reel Diameter (mm) |   Reel Width W1 (mm) |   A0 (mm) |   B0 (mm) |   K0 (mm) |   P1 (mm) |   W (mm) | Pin1 Quadrant   |
|--------------------|----------------|-------------------|--------|-------|----------------------|----------------------|-----------|-----------|-----------|-----------|----------|-----------------|
| LP5907A28YKMR      | DSBGA          | YKM               |      4 |  3000 |                178.0 |                  8.4 |      0.74 |      0.74 |      0.54 |       4.0 |      8.0 | Q1              |
| LP5907A33YKMR      | DSBGA          | YKM               |      4 |  3000 |                178.0 |                  8.4 |      0.74 |      0.74 |      0.54 |       4.0 |      8.0 | Q1              |
| LP5907MFX-1.2/NOPB | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-1.2/NOPB | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-1.2/NOPB | SOT-23         | DBV               |      5 |  3000 |                178.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-1.5/NOPB | SOT-23         | DBV               |      5 |  3000 |                178.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-1.5/NOPB | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-1.5/NOPB | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-1.8/NOPB | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-1.8/NOPB | SOT-23         | DBV               |      5 |  3000 |                178.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-1.8/NOPB | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-2.5/NOPB | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-2.5/NOPB | SOT-23         | DBV               |      5 |  3000 |                178.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-2.5/NOPB | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-2.8/NOPB | SOT-23         | DBV               |      5 |  3000 |                178.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-2.8/NOPB | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |

## *All dimensions are nominal

## PACKAGE MATERIALS INFORMATION

15-Jul-2026

<!-- image -->

ÎNSTRUMENTS

www.ti.com

## PACKAGE MATERIALS INFORMATION

15-Jul-2026

| Device              | Package Type   | Package Drawing   |   Pins |   SPQ |   Reel Diameter (mm) |   Reel Width W1 (mm) |   A0 (mm) |   B0 (mm) |   K0 (mm) |   P1 (mm) |   W (mm) | Pin1 Quadrant   |
|---------------------|----------------|-------------------|--------|-------|----------------------|----------------------|-----------|-----------|-----------|-----------|----------|-----------------|
| LP5907MFX-2.8/NOPB  | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-2.85/NOPB | SOT-23         | DBV               |      5 |  3000 |                178.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-2.85/NOPB | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-2.85/NOPB | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-2.9/NOPB  | SOT-23         | DBV               |      5 |  3000 |                178.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-2.9/NOPB  | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-2.9/NOPB  | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-3.0/NOPB  | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-3.0/NOPB  | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-3.0/NOPB  | SOT-23         | DBV               |      5 |  3000 |                178.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-3.1/NOPB  | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-3.1/NOPB  | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-3.1/NOPB  | SOT-23         | DBV               |      5 |  3000 |                178.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-3.2/NOPB  | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-3.2/NOPB  | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-3.2/NOPB  | SOT-23         | DBV               |      5 |  3000 |                178.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-3.3/NOPB  | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-3.3/NOPB  | SOT-23         | DBV               |      5 |  3000 |                178.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-3.3/NOPB  | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-4.5/NOPB  | SOT-23         | DBV               |      5 |  3000 |                180.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907MFX-4.5/NOPB  | SOT-23         | DBV               |      5 |  3000 |                178.0 |                  8.4 |       3.2 |       3.2 |       1.4 |       4.0 |      8.0 | Q3              |
| LP5907SNX-1.2/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  9.5 |      1.16 |      1.16 |      0.63 |       4.0 |      8.0 | Q2              |
| LP5907SNX-1.2/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX-1.8/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  9.5 |      1.16 |      1.16 |      0.63 |       4.0 |      8.0 | Q2              |
| LP5907SNX-1.8/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX-1.9       | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX-1.9       | X2SON          | DQN               |      4 |  3000 |                180.0 |                  9.5 |      1.16 |      1.16 |      0.63 |       4.0 |      8.0 | Q2              |
| LP5907SNX-2.2/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX-2.2/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  9.5 |      1.16 |      1.16 |      0.63 |       4.0 |      8.0 | Q2              |
| LP5907SNX-2.5/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  9.5 |      1.16 |      1.16 |      0.63 |       4.0 |      8.0 | Q2              |
| LP5907SNX-2.5/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX-2.7/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX-2.7/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  9.5 |      1.16 |      1.16 |      0.63 |       4.0 |      8.0 | Q2              |
| LP5907SNX-2.75      | X2SON          | DQN               |      4 |  3000 |                180.0 |                  9.5 |      1.16 |      1.16 |      0.63 |       4.0 |      8.0 | Q2              |
| LP5907SNX-2.75      | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX-2.8/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  9.5 |      1.16 |      1.16 |      0.63 |       4.0 |      8.0 | Q2              |
| LP5907SNX-2.8/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX-2.85/G4   | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX-2.85/NOPB | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX-2.85/NOPB | X2SON          | DQN               |      4 |  3000 |                180.0 |                  9.5 |      1.16 |      1.16 |      0.63 |       4.0 |      8.0 | Q2              |
| LP5907SNX-2.9/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  9.5 |      1.16 |      1.16 |      0.63 |       4.0 |      8.0 | Q2              |

<!-- image -->

ÎNSTRUMENTS

www.ti.com

## PACKAGE MATERIALS INFORMATION

15-Jul-2026

| Device              | Package Type   | Package Drawing   |   Pins |   SPQ |   Reel Diameter (mm) |   Reel Width W1 (mm) |   A0 (mm) |   B0 (mm) |   K0 (mm) |   P1 (mm) |   W (mm) | Pin1 Quadrant   |
|---------------------|----------------|-------------------|--------|-------|----------------------|----------------------|-----------|-----------|-----------|-----------|----------|-----------------|
| LP5907SNX-2.9/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX-3.0/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX-3.0/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  9.5 |      1.16 |      1.16 |      0.63 |       4.0 |      8.0 | Q2              |
| LP5907SNX-3.1/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  9.5 |      1.16 |      1.16 |      0.63 |       4.0 |      8.0 | Q2              |
| LP5907SNX-3.1/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX-3.2/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX-3.2/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  9.5 |      1.16 |      1.16 |      0.63 |       4.0 |      8.0 | Q2              |
| LP5907SNX-3.3/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  9.5 |      1.16 |      1.16 |      0.63 |       4.0 |      8.0 | Q2              |
| LP5907SNX-3.3/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX-4.0/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  9.5 |      1.16 |      1.16 |      0.63 |       4.0 |      8.0 | Q2              |
| LP5907SNX-4.0/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX-4.5/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  9.5 |      1.16 |      1.16 |      0.63 |       4.0 |      8.0 | Q2              |
| LP5907SNX-4.5/NOPB  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX1.2NOPBG4  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX1.8NOPBG4  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX2.2NOPBG4  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX2.5NOPBG4  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX2.7NOPBG4  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX2.8NOPBG4  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX2.9NOPBG4  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX3.0NOPBG4  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  9.5 |      1.16 |      1.16 |      0.63 |       4.0 |      8.0 | Q2              |
| LP5907SNX3.1NOPBG4  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX3.2NOPBG4  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX3.3NOPBG4  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX4.0NOPBG4  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907SNX4.5NOPBG4  | X2SON          | DQN               |      4 |  3000 |                180.0 |                  8.4 |      1.16 |      1.16 |       0.5 |       4.0 |      8.0 | Q2              |
| LP5907UVE-1.2/NOPB  | DSBGA          | YKE               |      4 |   250 |                178.0 |                  8.4 |      0.71 |      0.71 |      0.51 |       2.0 |      8.0 | Q1              |
| LP5907UVE-1.8/NOPB  | DSBGA          | YKE               |      4 |   250 |                178.0 |                  8.4 |      0.71 |      0.71 |      0.51 |       2.0 |      8.0 | Q1              |
| LP5907UVE-2.8/NOPB  | DSBGA          | YKE               |      4 |   250 |                178.0 |                  8.4 |      0.71 |      0.71 |      0.51 |       2.0 |      8.0 | Q1              |
| LP5907UVE-2.85/NOPB | DSBGA          | YKE               |      4 |   250 |                178.0 |                  8.4 |      0.71 |      0.71 |      0.51 |       2.0 |      8.0 | Q1              |
| LP5907UVE-3.0/NOPB  | DSBGA          | YKE               |      4 |   250 |                178.0 |                  8.4 |      0.71 |      0.71 |      0.51 |       2.0 |      8.0 | Q1              |
| LP5907UVE-3.1/NOPB  | DSBGA          | YKE               |      4 |   250 |                178.0 |                  8.4 |      0.71 |      0.71 |      0.51 |       2.0 |      8.0 | Q1              |
| LP5907UVE-3.2/NOPB  | DSBGA          | YKE               |      4 |   250 |                178.0 |                  8.4 |      0.71 |      0.71 |      0.51 |       2.0 |      8.0 | Q1              |
| LP5907UVE-3.3/NOPB  | DSBGA          | YKE               |      4 |   250 |                178.0 |                  8.4 |      0.71 |      0.71 |      0.51 |       2.0 |      8.0 | Q1              |
| LP5907UVE-4.5/NOPB  | DSBGA          | YKE               |      4 |   250 |                178.0 |                  8.4 |      0.71 |      0.71 |      0.51 |       2.0 |      8.0 | Q1              |
| LP5907UVX-1.2/NOPB  | DSBGA          | YKE               |      4 |  3000 |                178.0 |                  8.4 |      0.71 |      0.71 |      0.51 |       2.0 |      8.0 | Q1              |
| LP5907UVX-1.8/NOPB  | DSBGA          | YKE               |      4 |  3000 |                178.0 |                  8.4 |      0.71 |      0.71 |      0.51 |       2.0 |      8.0 | Q1              |
| LP5907UVX-2.5/NOPB  | DSBGA          | YKE               |      4 |  3000 |                178.0 |                  8.4 |      0.71 |      0.71 |      0.51 |       2.0 |      8.0 | Q1              |
| LP5907UVX-2.8/NOPB  | DSBGA          | YKE               |      4 |  3000 |                178.0 |                  8.4 |      0.71 |      0.71 |      0.51 |       2.0 |      8.0 | Q1              |
| LP5907UVX-2.85/NOPB | DSBGA          | YKE               |      4 |  3000 |                178.0 |                  8.4 |      0.71 |      0.71 |      0.51 |       2.0 |      8.0 | Q1              |
| LP5907UVX-3.0/NOPB  | DSBGA          | YKE               |      4 |  3000 |                178.0 |                  8.4 |      0.71 |      0.71 |      0.51 |       2.0 |      8.0 | Q1              |

<!-- image -->

ÎNSTRUMENTS

www.ti.com

## PACKAGE MATERIALS INFORMATION

15-Jul-2026

| Device             | Package Type   | Package Drawing   |   Pins |   SPQ |   Reel Diameter (mm) |   Reel Width W1 (mm) |   A0 (mm) |   B0 (mm) |   K0 (mm) |   P1 (mm) |   W (mm) | Pin1 Quadrant   |
|--------------------|----------------|-------------------|--------|-------|----------------------|----------------------|-----------|-----------|-----------|-----------|----------|-----------------|
| LP5907UVX-3.1/NOPB | DSBGA          | YKE               |      4 |  3000 |                178.0 |                  8.4 |      0.71 |      0.71 |      0.51 |       2.0 |      8.0 | Q1              |
| LP5907UVX-3.2/NOPB | DSBGA          | YKE               |      4 |  3000 |                178.0 |                  8.4 |      0.71 |      0.71 |      0.51 |       2.0 |      8.0 | Q1              |
| LP5907UVX-3.3/NOPB | DSBGA          | YKE               |      4 |  3000 |                178.0 |                  8.4 |      0.71 |      0.71 |      0.51 |       2.0 |      8.0 | Q1              |
| LP5907UVX-4.5/NOPB | DSBGA          | YKE               |      4 |  3000 |                178.0 |                  8.4 |      0.71 |      0.71 |      0.51 |       2.0 |      8.0 | Q1              |
| LP5907UVX19/NOPB   | DSBGA          | YKE               |      4 |  3000 |                178.0 |                  8.4 |      0.71 |      0.71 |      0.51 |       2.0 |      8.0 | Q1              |
| LP5907UVX37/NOPB   | DSBGA          | YKE               |      4 |  3000 |                178.0 |                  8.4 |      0.71 |      0.71 |      0.51 |       2.0 |      8.0 | Q1              |
| LP5907YKGR-2.8     | DSBGA          | YKG               |      4 |  3000 |                178.0 |                  9.2 |      0.72 |      0.72 |      0.39 |       4.0 |      8.0 | Q1              |
| LP5907YKGR-2.825   | DSBGA          | YKG               |      4 |  3000 |                178.0 |                  9.2 |      0.72 |      0.72 |      0.39 |       4.0 |      8.0 | Q1              |
| LP5907YKGR-2.85    | DSBGA          | YKG               |      4 |  3000 |                178.0 |                  9.2 |      0.72 |      0.72 |      0.39 |       4.0 |      8.0 | Q1              |

<!-- image -->

ÎNSTRUMENTS

www.ti.com

<!-- image -->

*All dimensions are nominal

| Device              | Package Type   | Package Drawing   |   Pins |   SPQ |   Length (mm) |   Width (mm) |   Height (mm) |
|---------------------|----------------|-------------------|--------|-------|---------------|--------------|---------------|
| LP5907A28YKMR       | DSBGA          | YKM               |      4 |  3000 |         220.0 |        220.0 |          35.0 |
| LP5907A33YKMR       | DSBGA          | YKM               |      4 |  3000 |         220.0 |        220.0 |          35.0 |
| LP5907MFX-1.2/NOPB  | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-1.2/NOPB  | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-1.2/NOPB  | SOT-23         | DBV               |      5 |  3000 |         208.0 |        191.0 |          35.0 |
| LP5907MFX-1.5/NOPB  | SOT-23         | DBV               |      5 |  3000 |         208.0 |        191.0 |          35.0 |
| LP5907MFX-1.5/NOPB  | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-1.5/NOPB  | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-1.8/NOPB  | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-1.8/NOPB  | SOT-23         | DBV               |      5 |  3000 |         208.0 |        191.0 |          35.0 |
| LP5907MFX-1.8/NOPB  | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-2.5/NOPB  | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-2.5/NOPB  | SOT-23         | DBV               |      5 |  3000 |         208.0 |        191.0 |          35.0 |
| LP5907MFX-2.5/NOPB  | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-2.8/NOPB  | SOT-23         | DBV               |      5 |  3000 |         208.0 |        191.0 |          35.0 |
| LP5907MFX-2.8/NOPB  | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-2.8/NOPB  | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-2.85/NOPB | SOT-23         | DBV               |      5 |  3000 |         208.0 |        191.0 |          35.0 |

## PACKAGE MATERIALS INFORMATION

15-Jul-2026

<!-- image -->

ÎNSTRUMENTS

www.ti.com

## PACKAGE MATERIALS INFORMATION

15-Jul-2026

| Device              | Package Type   | Package Drawing   |   Pins |   SPQ |   Length (mm) |   Width (mm) |   Height (mm) |
|---------------------|----------------|-------------------|--------|-------|---------------|--------------|---------------|
| LP5907MFX-2.85/NOPB | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-2.85/NOPB | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-2.9/NOPB  | SOT-23         | DBV               |      5 |  3000 |         208.0 |        191.0 |          35.0 |
| LP5907MFX-2.9/NOPB  | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-2.9/NOPB  | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-3.0/NOPB  | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-3.0/NOPB  | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-3.0/NOPB  | SOT-23         | DBV               |      5 |  3000 |         208.0 |        191.0 |          35.0 |
| LP5907MFX-3.1/NOPB  | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-3.1/NOPB  | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-3.1/NOPB  | SOT-23         | DBV               |      5 |  3000 |         208.0 |        191.0 |          35.0 |
| LP5907MFX-3.2/NOPB  | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-3.2/NOPB  | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-3.2/NOPB  | SOT-23         | DBV               |      5 |  3000 |         208.0 |        191.0 |          35.0 |
| LP5907MFX-3.3/NOPB  | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-3.3/NOPB  | SOT-23         | DBV               |      5 |  3000 |         208.0 |        191.0 |          35.0 |
| LP5907MFX-3.3/NOPB  | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-4.5/NOPB  | SOT-23         | DBV               |      5 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907MFX-4.5/NOPB  | SOT-23         | DBV               |      5 |  3000 |         208.0 |        191.0 |          35.0 |
| LP5907SNX-1.2/NOPB  | X2SON          | DQN               |      4 |  3000 |         184.0 |        184.0 |          19.0 |
| LP5907SNX-1.2/NOPB  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX-1.8/NOPB  | X2SON          | DQN               |      4 |  3000 |         184.0 |        184.0 |          19.0 |
| LP5907SNX-1.8/NOPB  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX-1.9       | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX-1.9       | X2SON          | DQN               |      4 |  3000 |         184.0 |        184.0 |          19.0 |
| LP5907SNX-2.2/NOPB  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX-2.2/NOPB  | X2SON          | DQN               |      4 |  3000 |         184.0 |        184.0 |          19.0 |
| LP5907SNX-2.5/NOPB  | X2SON          | DQN               |      4 |  3000 |         184.0 |        184.0 |          19.0 |
| LP5907SNX-2.5/NOPB  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX-2.7/NOPB  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX-2.7/NOPB  | X2SON          | DQN               |      4 |  3000 |         184.0 |        184.0 |          19.0 |
| LP5907SNX-2.75      | X2SON          | DQN               |      4 |  3000 |         184.0 |        184.0 |          19.0 |
| LP5907SNX-2.75      | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX-2.8/NOPB  | X2SON          | DQN               |      4 |  3000 |         184.0 |        184.0 |          19.0 |
| LP5907SNX-2.8/NOPB  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX-2.85/G4   | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX-2.85/NOPB | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX-2.85/NOPB | X2SON          | DQN               |      4 |  3000 |         184.0 |        184.0 |          19.0 |
| LP5907SNX-2.9/NOPB  | X2SON          | DQN               |      4 |  3000 |         184.0 |        184.0 |          19.0 |
| LP5907SNX-2.9/NOPB  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX-3.0/NOPB  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX-3.0/NOPB  | X2SON          | DQN               |      4 |  3000 |         184.0 |        184.0 |          19.0 |
| LP5907SNX-3.1/NOPB  | X2SON          | DQN               |      4 |  3000 |         184.0 |        184.0 |          19.0 |

<!-- image -->

ÎNSTRUMENTS

www.ti.com

## PACKAGE MATERIALS INFORMATION

15-Jul-2026

| Device              | Package Type   | Package Drawing   |   Pins |   SPQ |   Length (mm) |   Width (mm) |   Height (mm) |
|---------------------|----------------|-------------------|--------|-------|---------------|--------------|---------------|
| LP5907SNX-3.1/NOPB  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX-3.2/NOPB  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX-3.2/NOPB  | X2SON          | DQN               |      4 |  3000 |         184.0 |        184.0 |          19.0 |
| LP5907SNX-3.3/NOPB  | X2SON          | DQN               |      4 |  3000 |         184.0 |        184.0 |          19.0 |
| LP5907SNX-3.3/NOPB  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX-4.0/NOPB  | X2SON          | DQN               |      4 |  3000 |         184.0 |        184.0 |          19.0 |
| LP5907SNX-4.0/NOPB  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX-4.5/NOPB  | X2SON          | DQN               |      4 |  3000 |         184.0 |        184.0 |          19.0 |
| LP5907SNX-4.5/NOPB  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX1.2NOPBG4  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX1.8NOPBG4  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX2.2NOPBG4  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX2.5NOPBG4  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX2.7NOPBG4  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX2.8NOPBG4  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX2.9NOPBG4  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX3.0NOPBG4  | X2SON          | DQN               |      4 |  3000 |         184.0 |        184.0 |          19.0 |
| LP5907SNX3.1NOPBG4  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX3.2NOPBG4  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX3.3NOPBG4  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX4.0NOPBG4  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907SNX4.5NOPBG4  | X2SON          | DQN               |      4 |  3000 |         210.0 |        185.0 |          35.0 |
| LP5907UVE-1.2/NOPB  | DSBGA          | YKE               |      4 |   250 |         208.0 |        191.0 |          35.0 |
| LP5907UVE-1.8/NOPB  | DSBGA          | YKE               |      4 |   250 |         208.0 |        191.0 |          35.0 |
| LP5907UVE-2.8/NOPB  | DSBGA          | YKE               |      4 |   250 |         208.0 |        191.0 |          35.0 |
| LP5907UVE-2.85/NOPB | DSBGA          | YKE               |      4 |   250 |         208.0 |        191.0 |          35.0 |
| LP5907UVE-3.0/NOPB  | DSBGA          | YKE               |      4 |   250 |         208.0 |        191.0 |          35.0 |
| LP5907UVE-3.1/NOPB  | DSBGA          | YKE               |      4 |   250 |         208.0 |        191.0 |          35.0 |
| LP5907UVE-3.2/NOPB  | DSBGA          | YKE               |      4 |   250 |         208.0 |        191.0 |          35.0 |
| LP5907UVE-3.3/NOPB  | DSBGA          | YKE               |      4 |   250 |         208.0 |        191.0 |          35.0 |
| LP5907UVE-4.5/NOPB  | DSBGA          | YKE               |      4 |   250 |         208.0 |        191.0 |          35.0 |
| LP5907UVX-1.2/NOPB  | DSBGA          | YKE               |      4 |  3000 |         208.0 |        191.0 |          35.0 |
| LP5907UVX-1.8/NOPB  | DSBGA          | YKE               |      4 |  3000 |         208.0 |        191.0 |          35.0 |
| LP5907UVX-2.5/NOPB  | DSBGA          | YKE               |      4 |  3000 |         208.0 |        191.0 |          35.0 |
| LP5907UVX-2.8/NOPB  | DSBGA          | YKE               |      4 |  3000 |         208.0 |        191.0 |          35.0 |
| LP5907UVX-2.85/NOPB | DSBGA          | YKE               |      4 |  3000 |         208.0 |        191.0 |          35.0 |
| LP5907UVX-3.0/NOPB  | DSBGA          | YKE               |      4 |  3000 |         208.0 |        191.0 |          35.0 |
| LP5907UVX-3.1/NOPB  | DSBGA          | YKE               |      4 |  3000 |         208.0 |        191.0 |          35.0 |
| LP5907UVX-3.2/NOPB  | DSBGA          | YKE               |      4 |  3000 |         208.0 |        191.0 |          35.0 |
| LP5907UVX-3.3/NOPB  | DSBGA          | YKE               |      4 |  3000 |         208.0 |        191.0 |          35.0 |
| LP5907UVX-4.5/NOPB  | DSBGA          | YKE               |      4 |  3000 |         208.0 |        191.0 |          35.0 |
| LP5907UVX19/NOPB    | DSBGA          | YKE               |      4 |  3000 |         208.0 |        191.0 |          35.0 |
| LP5907UVX37/NOPB    | DSBGA          | YKE               |      4 |  3000 |         208.0 |        191.0 |          35.0 |

<!-- image -->

ÎNSTRUMENTS

www.ti.com

## PACKAGE MATERIALS INFORMATION

15-Jul-2026

| Device           | Package Type   | Package Drawing   |   Pins |   SPQ |   Length (mm) |   Width (mm) |   Height (mm) |
|------------------|----------------|-------------------|--------|-------|---------------|--------------|---------------|
| LP5907YKGR-2.8   | DSBGA          | YKG               |      4 |  3000 |         220.0 |        220.0 |          35.0 |
| LP5907YKGR-2.825 | DSBGA          | YKG               |      4 |  3000 |         220.0 |        220.0 |          35.0 |
| LP5907YKGR-2.85  | DSBGA          | YKG               |      4 |  3000 |         220.0 |        220.0 |          35.0 |

<!-- image -->

SCALE  4.0

0

<!-- image -->

## PACKAGE OUTLINE

## SOT-23 - 1.45 mm max height

## SMALL OUTLINE TRANSISTOR

<!-- image -->

## NOTES:

1. All linear dimensions are in millimeters. Any dimensions in parenthesis are for reference only. Dimensioning and tolerancing per ASME Y14.5M.
2. This drawing is subject to change without notice.
3. Refernce JEDEC MO-178.
4. Body dimensions do not include mold flash, protrusions, or gate burrs. Mold flash, protrusions, or gate burrs shall not exceed 0.25 mm per side.
5. Support pin may differ or may not be present.

SMALL OUTLINE TRANSISTOR

<!-- image -->

NOTES: (continued)

6. Publication IPC-7351 may have alternate designs.
7. Solder mask tolerances between and around signal pads can vary based on board fabrication site.

<!-- image -->

DBV0005A

NOTES: (continued)

8. Laser cutting apertures with trapezoidal walls and rounded corners may offer better paste release. IPC-7525 may have alternate design recommendations.
9. Board assembly site may have different recommendations for stencil design.

<!-- image -->

## EXAMPLE STENCIL DESIGN

## SOT-23 - 1.45 mm max height

SMALL OUTLINE TRANSISTOR

<!-- image -->

SOLDER PASTE EXAMPLE

BASED ON 0.125 mm THICK STENCIL

SCALE:15X

4214839/K   08/2024

<!-- image -->

田

SCALE  15.0

<!-- image -->

DIE SIZE BALL GRID ARRAY

<!-- image -->

## NOTES:

1. All linear dimensions are in millimeters. Dimensions in parenthesis are for reference only. Dimensioning and tolerancing per ASME Y14.5M.
2. This drawing is subject to change without notice.

## EXAMPLE BOARD LAYOUT

DIE SIZE BALL GRID ARRAY

<!-- image -->

NOTES: (continued)

3. Final dimensions may vary due to manufacturing tolerance considerations and also routing constraints. Refer to Texas Instruments Literature No. SNVA009 (www.ti.com/lit/snva009).

<!-- image -->

NOTES: (continued)

4. Laser cutting apertures with trapezoidal walls and rounded corners may offer better paste release.

<!-- image -->

## DSBGA - 0.33mm MAX HEIGHT

DIE SIZE BALL GRID ARRAY

SOLDERPASTE EXAMPLE BASED ON 0.075 mm THICK STENCIL SCALE:80X

<!-- image -->

4218366/E   05/2020

<!-- image -->

SCALE  12.0

0

<!-- image -->

DIE SIZE BALL GRID ARRAY

<!-- image -->

## NOTES:

1. All linear dimensions are in millimeters. Any dimensions in parenthesis are for reference only. Dimensioning and tolerancing per ASME Y14.5M.
2. This drawing is subject to change without notice.

## EXAMPLE BOARD LAYOUT

## DSBGA - 0.495 mm max height

<!-- image -->

NOTES: (continued)

3. Final dimensions may vary due to manufacturing tolerance considerations and also routing constraints. Refer to Texas Instruments Literature No. SNVA009 (www.ti.com/lit/snva009).

<!-- image -->

NOTES: (continued)

4. Laser cutting apertures with trapezoidal walls and rounded corners may offer better paste release.

<!-- image -->

TYP

## EXAMPLE STENCIL DESIGN

## DSBGA - 0.495 mm max height

DIE SIZE BALL GRID ARRAY

SOLDER PASTE EXAMPLE BASED ON 0.075 - 0.1mm THICK STENCIL SCALE:40X

<!-- image -->

4223494/A   11/2014

<!-- image -->

SCALE  12.0

0

<!-- image -->

DIE SIZE BALL GRID ARRAY

<!-- image -->

## NOTES:

1. All linear dimensions are in millimeters. Any dimensions in parenthesis are for reference only. Dimensioning and tolerancing per ASME Y14.5M.
2. This drawing is subject to change without notice.

## EXAMPLE BOARD LAYOUT

## DSBGA - 0.445mm max height

<!-- image -->

NOTES: (continued)

3. Final dimensions may vary due to manufacturing tolerance considerations and also routing constraints. Refer to Texas Instruments Literature No. SNVA009 (www.ti.com/lit/snva009).

<!-- image -->

NOTES: (continued)

4. Laser cutting apertures with trapezoidal walls and rounded corners may offer better paste release.

<!-- image -->

TYP

## EXAMPLE STENCIL DESIGN

## DSBGA - 0.445mm max height

DIE SIZE BALL GRID ARRAY

<!-- image -->

SOLDER PASTE EXAMPLE

BASED ON 0.075 - 0.1mm THICK STENCIL

SCALE:40X

4220102/A   11/2014

PLASTIC SMALL OUTLINE - NO LEAD

<!-- image -->

## NOTES:

1. All linear dimensions are in millimeters. Any dimensions in parenthesis are for reference only. Dimensioning and tolerancing per ASME Y14.5M.
2. This drawing is subject to change without notice.
3. The package thermal pad must be soldered to the printed circuit board for optimal thermal and mechanical performance.
4. Features may not exist. Recommend use of pin 1 marking on top of package for orientation purposes.
5. Shape of exposed side leads may differ.
6. Number and location of exposed tie bars may vary.

<!-- image -->

PLASTIC SMALL OUTLINE - NO LEAD

<!-- image -->

## NOTES: (continued)

7. This package is designed to be soldered to a thermal pad on the board. For more information, see Texas Instruments literature number SLUA271 (www.ti.com/lit/slua271) .
8. If any vias are implemented, it is recommended that vias under paste be filled, plugged or tented.

<!-- image -->

PLASTIC SMALL OUTLINE - NO LEAD

<!-- image -->

NOTES: (continued)

9. Laser cutting apertures with trapezoidal walls and rounded corners may offer better paste release. IPC-7525 may have alternate design recommendations.

<!-- image -->

## IMPORTANT NOTICE AND DISCLAIMER

TI PROVIDES TECHNICAL AND RELIABILITY DATA (INCLUDING DATASHEETS), DESIGN RESOURCES (INCLUDING REFERENCE DESIGNS), APPLICATION OR OTHER DESIGN ADVICE, WEB TOOLS, SAFETY INFORMATION, AND OTHER RESOURCES 'AS IS' AND WITH ALL FAULTS, AND DISCLAIMS ALL WARRANTIES, EXPRESS AND IMPLIED, INCLUDING WITHOUT LIMITATION ANY IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE OR NON-INFRINGEMENT OF THIRD PARTY INTELLECTUAL PROPERTY RIGHTS.

These resources are intended for skilled developers designing with TI products. You are solely responsible for (1) selecting the appropriate TI products for your application, (2) designing, validating and testing your application, and (3) ensuring your application meets applicable standards, and any other safety, security, regulatory or other requirements.

These resources are subject to change without notice. TI grants you permission to use these resources only for development of an application that uses the TI products described in the resource. Other reproduction and display of these resources is prohibited. No license is granted to any other TI intellectual property right or to any third party intellectual property right. TI disclaims responsibility for, and you fully indemnify TI and its representatives against any claims, damages, costs, losses, and liabilities arising out of your use of these resources.

TI's products are provided subject to TI's Terms of Sale, TI's General Quality Guidelines, or other applicable terms available either on ti.com or provided in conjunction with such TI products. TI's provision of these resources does not expand or otherwise alter TI's applicable warranties or warranty disclaimers for TI products. Unless TI explicitly designates a product as custom or customer-specified, TI products are standard, catalog, general purpose devices.

TI objects to and rejects any additional or different terms you may propose.

IMPORTANT NOTICE

Copyright © 202 6 , Texas Instruments Incorporated Last updated 10/2025