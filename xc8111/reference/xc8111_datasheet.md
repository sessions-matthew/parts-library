OR circuit: backup circuit, etc.

Ideal Diode : VF=20mV

\_ VIN

1

0.9

## XC8110/XC8111 Series

Vss

## Load switch IC with ideal diode function

Ideal Diode : VF=20mV

## ■ GENERAL DESCRIPTION

= 06

· 0.5

ouput

0.3

The XC8110/XC8111 series are load switch ICs that reproduce ideal diodes and equipped with functions including chip enable (CE), over current limit, inrush current limit, and thermal shutdown.

0.1uF

0.1uF or more

These ICs perform regulation control to ensure that their VOUT pin voltage is a value of VIN - 20mV, so they can suppress heat generation to a greater extent than general diodes. -XC8111 - - - Schottky barrier diode

When a voltage is applied at the VOUT pin and it becomes equal to or higher than VIN - 20mV, the driver FET will turn OFF. Furthermore, when the VOUT pin voltage becomes equal to or higher than VIN + 20mV, the IC's internal power supply will switch from VIN to VOUT, which can prevent backflow current flowing from the VOUT pin through the parasitic diode to the VIN pin, while also interrupting current flowing from VIN to the IC.

This makes it possible to easily achieve an output voltage OR circuit, and to reduce battery consumption for backup purposes.

This IC has been certified by the international standard IEC 62368-1 that defines safety requirements, and it is possible to simplify the single failure test of the subsequent circuits.

By adopting the foldback method for over current limiting, the short-circuit current can be suppressed to 50mA, and it can be used safely even in the event of a short-circuit.

In addition, the thermal shutdown function can prevent the IC from being destroyed by heat.

## ■ APPLICATIONS

- Wearable devices
- Smart card devices
- IoT devices
- OR Application
- Backup power supply
- Replacement from diode
- Power Multiplexer

## ■ TYPICAL APPLICATION CIRCUIT

## Diode / substitute for load switch

<!-- image -->

## OR circuit: backup circuit, etc.

C

F

<!-- image -->

## ■ FEATURES

Input Voltage Range Output Current

1.5V ~ 6.0V

XC8110 : 500mA (VIN &gt; 1.7V)

XC8111 : 1000mA (VIN &gt;2.0V)

Stand-by Current

0.65μA

Quiescent Current

3.6μA

Reverse Bias Current

0.8μA

Forward Voltage

20mV

Over current limit

XC8110 : 850mA

XC8111 : 1700mA

Short current

50mA

Function

Ideal diode function

Reverse Protection

Inrush current prevention

Protective function

Standard Operating Ambient Temperature Package

Over current limit

Thermal shutdown function IEC 62368-1:2023 Certified

-40 ℃ ~ 105 ℃

WLP-4-02 (0.82 x 0.82 x 0.5mm)

SOT-25 (2.8 x 2.9 x 1.3mm)

USP-6B06 (1.5 x 1.8 x 0.33mm)

## ■ TYPICAL PERFORMANCE CHARACTERISTICS

Forward characteristics

<!-- image -->

C

F

F

=

C

Forward characteristics

TOREX

<!-- image -->

ETR33017-006b

☆ Green  Operation  Compatible

## XC8110/XC8111 Series

## ■ BLOCK DIAGRAM

*Diodes inside the circuit are ESD protection diodes and parasitic diodes.

<!-- image -->

## ■ PRODUCT CLASSIFICATION

## ● Ordering Information

XC811 ①②③④⑤⑥⑦ -⑧ (*1)

(*1)  The '-G' suffix denotes Halogen and Antimony free as well as being fully EU RoHS compliant.

| DESIGNATOR   | DESCRIPTION              | SYMBOL      | DESCRIPTION                   |
|--------------|--------------------------|-------------|-------------------------------|
| ①            | Product                  | 0           | 0.5A Output Current           |
| ①            | Product                  | 1           | 1.0A Output Current           |
| ②            | CE pin logic             | A           | CE High Active                |
| ③            | Function                 | A           | Ideal Diode function Equipped |
| ④⑤           | Internal Standard Number | 01          | -                             |
| ⑥⑦ - ⑧       | Packages Taping Type     | 0R-G        | WLP-4-02 (5,000pcs/Reel)      |
| ⑥⑦ - ⑧       | Packages Taping Type     | MR-G (* ２ ) | SOT-25 (3,000pcs/Reel)        |
| ⑥⑦ - ⑧       | Packages Taping Type     | 8R-G        | USP-6B06 (5,000pcs/Reel)      |

(*2)  SOT-25 uses Cu bonding wires.

1.5V ~ 6.0V

1.5V ~ 6.0V

1.5V ~ 6.0V

OV ~ 1.5V

1.5V ~ 6.0V

ON

OFF

OFF

OFF

OFF

1.5V - 6.OV

1.5V - 6.OV

OFF

-

Undefined

OV ~ 1.5V

-

Undefined

OV ~ 1.5V

-

Undefined

## ■ PIN CONFIGURATION

Yes

Yes

Yes

Undefined

Undefined

Undefined

5

<!-- image -->

2

* The heat dissipation pad of the USP-6B06 package is recommended to solder as shown in the recommended mount pattern and metal mask pattern for mounting strength. To take the potential of the heat dissipation plate, please connect to VSS (No.3) pin.

## ■ PIN ASSIGNMENT

| PIN NUMBER   | PIN NUMBER   | PIN NUMBER   | PIN NAME   | FUNCTION           |
|--------------|--------------|--------------|------------|--------------------|
| WLP-4-02     | SOT-25       | USP-6B06     | PIN NAME   | FUNCTION           |
| 1            | 1            | 6            | V IN       | Power Supply Input |
| 2            | 3            | 4            | CE         | Enable pin         |
| 3            | 2            | 3            | V SS       | Ground Pin         |
| 4            | 5            | 1            | V OUT      | Output pin         |
| -            | 4            | 2,5          | NC         | No Connection      |

## ■ PIN FUNCTIONS ASSIGNMENT

| PIN NAME   | SIGNAL   | STATUS   | Applied voltage to V IN   | Applied voltage to V OUT   | Pch Driver FET   | Reverse Protection   |
|------------|----------|----------|---------------------------|----------------------------|------------------|----------------------|
| CE         | H        | Active   | 1.5V ~ 6.0V               | -                          | ON               | -                    |
| CE         | H        | Active   | V IN - V REV ≦ V OUT      | 1.5V ~ 6.0V                | OFF              | Yes                  |
| CE         | H        | Active   | 0V ~ 1.5V                 | -                          | Undefined        | Undefined            |
| CE         | H        | Active   | -                         | 0V ~ 1.5V                  | Undefined        | Undefined            |
| CE         | L        | Stand-by | 1.5V ~ 6.0V               | -                          | OFF              | -                    |
| CE         | L        | Stand-by | V IN - V REV ≦ V OUT      | 1.5V ~ 6.0V                | OFF              | Yes                  |
| CE         | L        | Stand-by | 0V ~ 1.5V                 | -                          | Undefined        | Undefined            |
| CE         | L        | Stand-by | -                         | 0V ~ 1.5V                  | Undefined        | Undefined            |
| CE         | OPEN     | Stand-by | 1.5V ~ 6.0V               | -                          | OFF              | -                    |
| CE         | OPEN     | Stand-by | V IN - V REV ≦ V OUT      | 1.5V ~ 6.0V                | OFF              | Yes                  |
| CE         | OPEN     | Stand-by | 0V ~ 1.5V                 | -                          | Undefined        | Undefined            |
| CE         | OPEN     | Stand-by | -                         | 0V ~ 1.5V                  | Undefined        | Undefined            |

6

5

4

TOREX

1

2

- [ ] VOUT

- [ ] VIN

- [ ] NC

- [ ] NC

- [ ] VSS

- [ ] CE

3

## XC8110/XC8111

## Series

## ■ ABSOLUTE MAXIMUM RATINGS

| PARAMETER                    | PARAMETER            | SYMBOL   | RATINGS                               | UNITS   |
|------------------------------|----------------------|----------|---------------------------------------|---------|
| V IN Pin Voltage             | V IN Pin Voltage     | V IN     | -0.3 ~ 6.6                            | V       |
| CE Pin Voltage               | CE Pin Voltage       | V CE     | -0.3 ~ 6.6 (*1)                       | V       |
| V OUT Pin Voltage            | V OUT Pin Voltage    | V OUT    | -0.3 ~ 6.6                            | V       |
| Power Dissipation (Ta=25 ℃ ) | WLP-4-02             | Pd       | 660 (40mm x 40mm Standard board) (*2) | mW      |
| Power Dissipation (Ta=25 ℃ ) | SOT-25               | Pd       | 760 (JESD51-7 board) (*2)             | mW      |
| Power Dissipation (Ta=25 ℃ ) | USP-6B06             | Pd       | 900 (40mm x 40mm Standard board) (*2) | mW      |
| Junction Temperature         | Junction Temperature | T ｊ      | -40 ~ 125                             | ℃       |
| Storage Temperature          | Storage Temperature  | Tstg     | -55 ~ 125                             | ℃       |

All voltages are based on the VSS

(*1)  Please refer to NOTES ON USE.

(*2)  The power dissipation figure shown is PCB mounted and is for reference only.

Please refer to PACKAGING INFORMATION for the mounting condition.

## ■ RECOMMENDED OPERATING CONDITIONS

| PARAMETER                          | PARAMETER                              | SYMBOL   | MIN.   | TYP.   | MAX.     | UNITS   |
|------------------------------------|----------------------------------------|----------|--------|--------|----------|---------|
| Input Voltage                      | Applied voltage to V OUT : 0V ~ 1.5V   | V IN     | 1.5    | -      | 6.0      | V       |
| Input Voltage                      | Applied voltage to V OUT : 1.5V ~ 6.0V | V IN     | 0.0    | -      | 6.0      | V       |
| Output Voltage                     | Applied voltage to V IN : 0V ~ 1.5V    | V OUT    | 1.5    | -      | 6.0      | V       |
| Output Voltage                     | Applied voltage to V IN : 1.5V ~ 6.0V  | V OUT    | 0.0    | -      | 6.0      | V       |
| Output (Ta=25                      | XC8110 Series : 1.5V ≦ V IN ≦ 1.7V     | I OUT    | -      | -      | 300      | mA      |
| Output (Ta=25                      | XC8110 Series : 1.7V < V IN ≦ 6.0V     | I OUT    | -      | -      | 500      | mA      |
| Output (Ta=25                      | XC8111 Series : 1.5V ≦ V IN ≦ 2.0V     | I OUT    | -      | -      | 300      | mA      |
| Output (Ta=25                      | XC8111 Series : 2.0V < V IN ≦ 6.0V     | I OUT    | -      | -      | 1000     | mA      |
| CE Pin Voltage                     | CE Pin Voltage                         | V CE     | 0.0    | -      | 6.0      | V       |
| Operating Ambient Temperature      | Operating Ambient Temperature          | Topr     | -40    | -      | 105      | ℃       |
| Input Capacitor (Effective Value)  | Input Capacitor (Effective Value)      | C IN     | 0.033  | 0.1    | -        | μF      |
| Output Capacitor (Effective Value) | Output Capacitor (Effective Value)     | C L      | 0.033  | 0.1    | 470 (*2) | μF      |

All voltages are based on the VSS

(*1)  Depending on the output current, the junction temperature may exceed the maximum junction temperature.

Please use within the range that does not exceed the maximum junction temperature.

(*2)  If a large capacitor is used for the output capacity and the device is started under a heavy load, the output voltage may not rise.

## ■ ELECTRICAL CHARACTERISTICS

I

I

L

I

M

TOIREX

℃

Ta=25

| PARAMETER                   | SYMBOL    | CONDITIONS                                   | MIN.   | TYP.   | MAX.   | UNIT   | CIRCUIT   |
|-----------------------------|-----------|----------------------------------------------|--------|--------|--------|--------|-----------|
| Input Voltage Range         | V IN      | -                                            | 1.5    | -      | 6.0    | V      | -         |
| Quiescent Current           | I Q       | V IN =6.0V,V OUT =OPEN, V CE =6.0V           | -      | 3.6    | 6.5    | μA     | ①         |
| Stand-by Current            | I STB     | V IN =3.6V, V OUT =0V, V CE =0V              | -      | 0.65   | 1.30   | μA     | ②         |
| Reverse Bias Current (*1)   | I RBC     | V IN =3.6V, V OUT =3.7V, V CE =3.7V          | -      | 0.80   | 1.50   | μA     | ③         |
| Input Turn-Off Current (*2) | I TOFF    | V IN =3.6V, V OUT =3.7V, V CE =3.7V          | -0.1   | 0.0    | 0.1    | μA     | ②         |
| Reverse Current (*3)        | I REV     | V IN =0V, V OUT =6.0V, V CE =6.0V            | -0.1   | 0.0    | 0.1    | μA     | ②         |
| Output Current              | I OUT     | XC8110 Series 1.5V ≦ V IN ≦ 1.7V, V CE =V IN | 300    | -      | -      | mA     | ④         |
| Output Current              | I OUT     | XC8110 Series 1.7V < V IN ≦ 6.0V, V CE =V IN | 500    | -      | -      | mA     | ④         |
| Output Current              | I OUT     | XC8111 Series 1.5V ≦ V IN ≦ 2.0V, V CE =V IN | 300    | -      | -      | mA     | ④         |
| Output Current              | I OUT     | XC8111 Series 2.0V < V IN ≦ 6.0V, V CE =V IN | 1000   | -      | -      | mA     | ④         |
| Over Current Limit (*5)     | I LIM     | XC8110 Series V IN =6.0V, V OUT =5.0V        | 550    | 850    | 1200   | mA     | ③         |
| Over Current Limit (*5)     | I LIM     | XC8111 Series V IN =6.0V, V OUT =5.0V        | 1100   | 1700   | 2400   | mA     | ③         |
| Short Current               | I SHORT   | XC8110 Series, V OUT =0V                     | 30     | 50     | 100    | mA     | ③         |
| Short Current               | I SHORT   | XC8111 Series, V OUT =0V                     | 30     | 50     | 100    | mA     | ③         |
| Forward Voltage             | V FORWARD | V IN - V OUT , I OUT =0.1mA                  | 0 (*6) | 20     | 35     | mV     | ④         |
| Reverse Detect Voltage (*4) | V REV     | V OUT - V IN                                 | 0 (*6) | 20     | 47     | mV     | ②         |

Unless specified otherwise, VSS is standard, VIN=3.6V, IOUT=0.1mA and VCE=VIN

(*1)  When VOUT voltage is higher than VIN voltage, the current flowing from the output side to the VOUT pin.

(*2)  When VOUT voltage is higher than VIN voltage, the current flowing from the input side to the VIN pin.

(*3)  When VOUT voltage is higher than VIN voltage, the current flowing from the VIN pin to the input side.

- (*4)  When VOUT voltage becomes higher than VIN voltage, the voltage at which the internal power supply switches from VIN voltage to VOUT voltage
- (*5)  The RON which has an input voltage dependency, can impose a foldback current limit before reaching ILIM.

(*6)  Design value at Ta=-40~105 ℃

<!-- image -->

## XC8110/XC8111 Series

## ■ ELECTRICAL CHARACTERISTICS

Ta=25 ℃

| PARAMETER                    | SYMBOL   | CONDITIONS             | CONDITIONS              | MIN.   | TYP.   | MAX.   | UNIT   | CIRCUIT   |
|------------------------------|----------|------------------------|-------------------------|--------|--------|--------|--------|-----------|
| Switch On Resistor           |          | WLP-4-02               | V IN =1.5V I OUT =100mA | -      | 0.38   | 0.85   | Ω      | ④         |
| Switch On Resistor           |          | WLP-4-02               | V IN =3.6V I OUT =200mA | -      | 0.15   | 0.29   | Ω      | ④         |
| Switch On Resistor           |          | WLP-4-02               | V IN =6.0V I OUT =200mA | -      | 0.12   | 0.23   | Ω      | ④         |
| Switch On Resistor           |          | SOT-25                 | V IN =1.5V I OUT =100mA | -      | 0.43   | 0.88   | Ω      | ④         |
| Switch On Resistor           | R ON     | SOT-25                 | V IN =3.6V I OUT =200mA | -      | 0.20   | 0.32   | Ω      | ④         |
| Switch On Resistor           |          | SOT-25                 | V IN =6.0V I OUT =200mA | -      | 0.17   | 0.26   | Ω      | ④         |
| Switch On Resistor           |          | USP-6B06               | V IN =1.5V I OUT =100mA | -      | 0.41   | 0.88   | Ω      | ④         |
| Switch On Resistor           |          | USP-6B06               | V IN =3.6V I OUT =200mA | -      | 0.18   | 0.32   | Ω      | ④         |
| Switch On Resistor           |          | USP-6B06               | V IN =6.0V I OUT =200mA | -      | 0.15   | 0.26   | Ω      | ④         |
| Thermal Shutdown Temperature | T TSD    | V IN =3.6V             | V IN =3.6V              | -      | 150    | -      | ℃      | ④         |
| Thermal Hysteresis Width     | T HYS    | V IN =3.6V             | V IN =3.6V              | -      | 25     | -      | ℃      | ④         |
| CE 'H' Current (*7)          | I CEH    | V IN =6.0V, V CE =6.0V | V IN =6.0V, V CE =6.0V  | 0.04   | 0.48   | 1.50   | μA     | ①         |
| CE 'L' Current               | I CEL    | V IN =6.0V, V CE =0V   | V IN =6.0V, V CE =0V    | -0.1   | 0.0    | 0.1    | μA     | ①         |
| CE 'H' Voltage               | V CEH    | V CE = Step up         | Ta=25 ℃                 | 1.2    | -      | 6.0    | V      | ①         |
| CE 'H' Voltage               |          | V CE = Step up         | Ta=-40~105 ℃ (*8)       | 1.2    | -      | 6.0    | V      | ①         |
| CE 'L' Voltage               | V CEL    | V CE = Step down       | Ta=25 ℃                 | V SS   | -      | 0.3    | V      | ①         |
| CE 'L' Voltage               |          | V CE = Step down       | Ta=-40~105 ℃ (*8)       | V SS   | -      | 0.3    | V      | ①         |

Unless specified otherwise, VSS is standard, VIN=3.6V, IOUT=0.1mA and VCE=VIN.

(*5)  CE pin pull-down current

(*6)  Design value

## ■ TEST CIRCUITS

Test CIRCUITS ①

<!-- image -->

## Test CIRCUITS ②

<!-- image -->

Test CIRCUITS ③

<!-- image -->

Test CIRCUITS ④

<!-- image -->

TOREX

3.50A

3.00

2.50

2.00

1.50

1.00

500m

## XC8110/XC8111 Series

VBAT (1V/div)

## ■ TYPICAL APPLICATION CIRCUIT

C

<!-- image -->

5ms/div

5.00m

【 Typical Examples 】 (*1)

15.0n

|      | MANUFACTURER   | PRODUCT NUMBER   | VALUE                 | SIZE (L × W × T)   |
|------|----------------|------------------|-----------------------|--------------------|
| C IN | -              | -                | 0.1 μ F / 10V or more | -                  |
| C L  | -              | -                | 0.1 μ F / 10V or more | -                  |

(*1)  Select the appropriate parts according to the operating conditions (ambient temperature, input / output voltage).

## ■ EXAMPLES OF APPLICATION CIRCUITS

## (1-1) OR connection circuit ① : Backup circuit, etc.

This is an example of OR connection circuit using the XC8110 / XC8111 series.

This is an example of circuit that realizes switching between two or more power supplies such as an internal power supply and an external power supply without voltage drop.

C

C

<!-- image -->

F

F

- ・ COUT=47μF (RDEC71E476MWK1H03B)

C

F

C

F

C

U

O

T

F

R

C

## ■ EXAMPLES OF APPLICATION CIRCUITS

(1-2) OR connection circuit ② : Example of shipment function (ship function)

This is an example of OR connection circuit equipped with a shipment function (ship function).

The XC8110 / XC8111 can be put into standby by inputting the 'H' voltage to the 'Shutdown Signal' when the product is stopped and shipped. As a result, the current consumption of the battery can be suppressed to ISTB (TYP. 0.65μA), and the battery drive time can be extended.

<!-- image -->

Current consumption at no load under each operating condition

| IC2 Operating mode            | Applied voltage to V IN   | Applied voltage to V OUT   | Shutdown Signal   | IC2 CE            | I IN           | I VOUT        | I CE          | Pch Driver FET   | Reverse Protection   |
|-------------------------------|---------------------------|----------------------------|-------------------|-------------------|----------------|---------------|---------------|------------------|----------------------|
| External power supply applied | V IN + V REV ≦ V OUT      | V OUT                      | 'L'               | 'H' (V OUT )      | 0μA            | I RBC (0.8μA) | I CEH (0.5μA) | OFF              | Yes                  |
| Backup Operation              | 1.5V ~ 6.0V               | -                          | 'L'               | 'H' (V OUT )      | I Q (3.6μA)    | 0μA           | I CEH (0.5μA) | ON               | -                    |
| Backup Operation → Ship Mode  | 1.5V ~ 6.0V               | -                          | 'H' Pulse         | 'L' Pulse (GND)   | I STB (0.65μA) | 0μA           | I CEL (0μA)   | OFF              | -                    |
| Ship Mode                     | 1.5V ~ 6.0V               | -                          | 'L'               | ' L ' (V OUT =0V) | I STB (0.65μA) | 0μA           | I CEL (0μA)   | OFF              | -                    |

TOREX

700nA

0.20

600n

0.15

500m

400m

0.10

0V

0.05

200m

Forward Voltage [V]

100г

0.00

-0.0

## XC8110/XC8111 Series

## ■ EXAMPLES OF APPLICATION CIRCUITS

- (2) Supports large current output by parallel connection (* 1)

This is an example of circuit in which multiple XC8111 series are connected in parallel.

Normally, the maximum output current of XC8111 is 1A, but the maximum value of the output current can be increased to 1A or more by arranging multiple units in parallel.

* When connected in parallel, the amount of current flowing through each IC will differ due to IC variations and wiring impedance. For this reason, the output current and calorific value at which the current limit of each IC operates will differ. Make sure that there is no problem with the actual machine.

5.00m

C

F

25.0m

<!-- image -->

C

F

## XC8111AA018

- ・ VIN=3.6V ,IOUT=3μA → 1A
- ・ CIN=CL=1.0μF (GRM155C71A105ME11D)

## (3) Reverse connection prevention circuit

This is an example of circuit equipped with a reverse connection prevention function using a Schottky barrier diode. In normal operation, the low VF operation as an ideal diode reduces the consumption of the entire system, and when a negative overvoltage is applied to the input voltage, the entire circuit can be protected.

C

C

<!-- image -->

## XC8111AA018

- ・ VIN=3.6V → -3.6V → 3.6V (0.1V/ms), RLOAD=36Ω
- ・ CIN=1.0μF (GRM155C71A105ME11D)
- ・ CL=4.7μF (GRM188C71A475ME11D)

<!-- image -->

C

F

F

C

C

C

F

F

F

F

R

=

<!-- image -->

Ideal diode and Schottky diode

## ■ OPERATIONAL EXPLANATION

The XC8110/XC8111 series are load switch ICs that replicate ideal diodes and equipped with functions including chip enable (CE), over current limit, inrush current limit, and thermal shutdown.

<!-- image -->

&lt;Normal operation: Ideal diode functions&gt;

The XC8110/XC8111 series can achieve the functions of ideal diodes with ultra-low VF by the following functions (a) and (b).

## (a) Forward bias operation

When the CE voltage is 'H', the internal Pch driver FET (hereafter referred to as 'internal switch') will be controlled to output the value of 'VIN pin voltage - VFORWARD' (TYP. 20mV)' to the VOUT pin.

As the output current increases, the VOUT pin voltage decreases due to the on resistance of the internal switch.

- (b) Reverse bias operation (during reverse current protection) / Internal power supply switching function

When the VOUT pin voltage becomes equal to or higher than 'VIN pin voltage - VFORWARD', the internal switch will turn off.

Furthermore, When the VOUT pin voltage becomes higher than the VIN pin voltage by the amount of VREV (TYP. 20mV) or more, the internal power supply will switch from VIN to VOUT.

As a result, the cathode of the internal switch body diode becomes VOUT, to prevent backflow current from the VOUT pin to the VIN pin.

Ideal diode and Schottky diode

<!-- image -->

TOREX

<!-- image -->

1.5V ~ 6.0V

1.5V ~ 6.0V

1.5V ~ 6.0V

1.5V ~ 6.OV

ON

OFF

OFF

OFF

1.5V ~ 6.OV

OFF

1.5V ~ 6.OV

OFF

## XC8110/XC8111 Series

## ■ OPERATIONAL EXPLANATION

## &lt;CE function&gt;

- (a) During forward bias (VIN pin voltage - VREV &gt; VOUT pin voltage)

When an 'H' voltage (V CEH) is input to the CE pin, after the output voltage has been raised in association with Startup mode (inrush current prevention function), the operation will become normal.

When an 'L' voltage ( VCEL) is input to the CE pin, it goes into standby mode and the quiescent current will be suppressed.

- (b) During reverse bias (VIN pin voltage - VREV ≤ VOUT pin voltage)

Regardless of the CE pin voltage, the internal switch will be in turned off.

When the CE pin has an 'H' voltage (VCEH) and the VIN pin voltage has increased, operation will shift from 'reverse bias operation' to 'forward bias operation'.

When the CE pin has an 'L' voltage ( VCEL), even if the VIN pin voltage increases, the internal switch will be turned off, so the output voltage will not increase.

| PIN NAME   | SIGNAL   | STATUS   | Applied voltage to V IN   | Applied voltage to V OUT   | Pch Driver FET   | Reverse Protection   |
|------------|----------|----------|---------------------------|----------------------------|------------------|----------------------|
| CE         | H        | Active   | 1.5V ~ 6.0V               | -                          | ON               | -                    |
| CE         | H        | Active   | V IN - V REV ≦ V OUT      | 1.5V ~ 6.0V                | OFF              | Yes                  |
| CE         | H        | Active   | 0V ~ 1.5V                 | -                          | Undefined        | Undefined            |
| CE         | H        | Active   | -                         | 0V ~ 1.5V                  | Undefined        | Undefined            |
| CE         | L        | Stand-by | 1.5V ~ 6.0V               | -                          | OFF              | -                    |
| CE         | L        | Stand-by | V IN - V REV ≦ V OUT      | 1.5V ~ 6.0V                | OFF              | Yes                  |
| CE         | L        | Stand-by | 0V ~ 1.5V                 | -                          | Undefined        | Undefined            |
| CE         | L        | Stand-by | -                         | 0V ~ 1.5V                  | Undefined        | Undefined            |
| CE         | OPEN     | Stand-by | 1.5V ~ 6.0V               | -                          | OFF              | -                    |
| CE         | OPEN     | Stand-by | V IN - V REV ≦ V OUT      | 1.5V ~ 6.0V                | OFF              | Yes                  |
| CE         | OPEN     | Stand-by | 0V ~ 1.5V                 | -                          | Undefined        | Undefined            |
| CE         | OPEN     | Stand-by | -                         | 0V ~ 1.5V                  | Undefined        | Undefined            |

-

-

-

Yes

Yes

Yes

Undefined

Undefined

Undefined

## ■ OPERATIONAL EXPLANATION

- &lt;Startup mode / Inrush current prevention function&gt;

During forward bias, changing the CE pin from an 'L' voltage to an 'H' voltage will operate the inrush current prevention function and raise the output voltage.

The operation of the inrush current prevention function and output voltage rise will be as described below.

- (1) Over a duration of 500μs (TYP.), the current supplied from the input to the output via the internal switch will be limited to approximately 150mA.
- (2) After (1), over an additional duration of 650μs (TYP.), the current supplied from the input to the output via the internal switch will be limited to ILIM.

*For the XC8110, ILIM is 850mA (TYP.), and for the XC8111 it is 1700mA (TYP.).

- (3) After the durations of (1) and (2) have ended, or when the difference between the VOUT pin voltage and VIN pin voltage becomes equal to or lower than 50mV, the operation will shift from Startup mode to Normal mode.

<!-- image -->

As the output capacitor is large-capacity, or during heavy loads

When a large-capacity output capacitor is used, or a heavy load is applied during startup, the output voltage will not rise during Startup mode, and operation will shift from Startup mode to Normal mode.

After shifting to Normal mode, the over current limit function will be operated to raise the output voltage.

<!-- image -->

TOREX

## ■ OPERATIONAL EXPLANATION

## ＜ Over current limit function ＞

The over current limit function uses constant-current limit and foldback current limit.

When the load becomes equal to or higher than the over current limit ILIM, the constant-current limit circuit will limit the current and will decrease the VOUT pin voltage. When the VOUT pin voltage decreases to 1.1V (TYP.), the foldback current limit will operate, reducing both the VOUT pin voltage and the output current. If the VOUT pin voltage reaches a short-circuit state of 0V, the output current will be suppressed to ISHORT (TYP. 50mA), so it is possible to control heat generation from the IC even during a shortcircuit condition.

Also, When the VOUT pin voltage becomes lower than 0V, the function will change to constant-current limit according to ISHORT. Therefore, it can be started without any problems even when a negative voltage is applied to the VOUT pin voltage due to the effect of the startup sequence.

<!-- image -->

## ＜ Thermal shutdown function ＞

When the junction temperature becomes equal to or higher than TTSD (TYP. 150°C), the thermal shutdown function will detect an overheat state, and will turn the internal switch off.

When the junction temperature decreases from TTSD by the amount of THYS (TYP. 25°C), the thermal shutdown function will be cancelled and normal operation will resume.

<!-- image -->

## ■ NOTES ON USE

- 1) For  the  phenomenon  of  temporal  and  transitional  voltage  decrease  or  voltage  increase,  the  IC  may  be  damaged  or deteriorated if IC is used beyond the absolute MAX. specifications. Also, if used under conditions outside the recommended operating range, the IC may not operate normally or may cause deterioration.
- 2) If a voltage of -0.2V or less is continuously applied to the CE pin for 200μs or more during forward bias, there is a possibility that the internal switch may be turned on or the overcurrent limit value may be low. Once in this state, the IC will no longer function as the original load switch.

Do not apply a voltage other than the recommended operating conditions to the CE pin.

- 3)    If the external power supply is cut off or the voltage drops while the voltage is being applied from the output side in the active state (CE="H"), the output voltage drops momentarily due to the delay time when the driver FET transitions from OFF state to ON state.

Especially when the output voltage drop is 10mV/μs or more, the output voltage drop will be large.

Set an appropriate output capacitance value so that the drop in output voltage becomes small.

- 4)    If a large-capacity capacitor is used for the output capacity and the device is started under a heavy load, the output voltage
2. may not rise.

Since the foldback current limit is used for the overcurrent limit, if a heavy load is applied while the output voltage is 1.1V (TYP.) Or less, the output voltage will not rise during the start mode and the current limit state will be maintained. Especially when the output capacitance value is 100μF or more and a heavy load is applied during the start mode, the output voltage does not rise is likely to occur.

- Please use it after setting the output capacity value and designing the startup sequence.
- 5)    Please place a low ESR capacitor such as a ceramic capacitor to the input capacitor (CIN) and the output capacitor (CL) as close to the IC as possible. For the input or output capacitor, a capacitance of 1.0μF or higher is recommended. If a low-ESR capacitor is not connected in close to the IC, the IC internal circuit may malfunction due to external switching noise.
- 6)    After the thermal shutdown function has been cancelled, startup will begin in Normal mode rather than Startup mode, so the inrush current prevention function will not operate.
- 7)    Torex places an importance on improving our products and their reliability. We request that users incorporate fail-safe designs and post-aging protection treatment when using Torex products in their systems.
- 8)    Precautions for mounting (WLP)
- a) Please designs mount pads so that they are optimal for actual conditions.
- b) The external pins on the package use Sn-Ag-Cu soldering. If mounting with eutectic solder paste, it may affect the reliability of the mounting, so please refrain from using eutectic solder paste.
- c) If underfill material is applied to strengthen the solder joints of the package, the reliability of mounting may actually decrease depending on the underfill material type or coating conditions, so please do sufficient evaluations before use.
- d) Silicon is exposed on the stamped face and side faces of the package, so its mechanical strength is lower than normal plastic packages. Therefore, please be sufficiently careful when handling it, in order to chipping, cracking, or other forms of damage do not occur.
- e) Silicon is exposed on the stamped face and side faces of the package, so it should be made electrically open before use.
- f) The package is coated with a semi-transparent resin on its circuit face, so if the circuit face will be exposed during use under a strong light source, it may affect the characteristics of the device.

TOREX

## XC8110/XC8111 Series

## ■ CHARACTERISTICS

(1-1) Stand-by Current vs Input Voltage XC8110/XC8111Series

VOUT=CE=0V, CIN=CL=0.1μF (CGA2B3X7R1V104K050BB)

<!-- image -->

(2-1) Quiescent Current vs Input Voltage

XC8110/XC8111 Series

VOUT=OPEN, CE='H', CIN=CL=0.1μF (CGA2B3X7R1V104K050BB)

<!-- image -->

(1-2) Stand-by Current vs Ambient Temperature

XC8110/XC8111Series

VOUT=CE=0V, CIN=CL=0.1μF (CGA2B3X7R1V104K050BB)

<!-- image -->

(2-2) Quiescent Current vs Ambient Temperature

XC8110/XC8111 Series

VOUT=OPEN, CE='H', CIN=CL=0.1μF (CGA2B3X7R1V104K050BB)

<!-- image -->

## ■ CHARACTERISTICS

(3-1) Reverse Current vs Output Voltage

XC8110/XC8111 Series

VIN=0V, CE='H', CIN=CL=0.1μF (CGA2B3X7R1V104K050BB)

<!-- image -->

## (4-1) Reverse Bias Current vs Output Voltage

XC8110/XC8111 Series

VIN=VOUT-0.1V, CE='H', CIN=CL=0.1μF (CGA2B3X7R1V104K050BB)

<!-- image -->

## (5-1) Input Turn-Off Current vs Output Voltage

XC8110/XC8111 Series

VIN=VOUT-0.1V, CE='H', CIN=CL=0.1μF (CGA2B3X7R1V104K050BB)

<!-- image -->

- (3-2) Reverse Current vs Ambient Temperature

XC8110/XC8111 Series

VIN=0V, CE='H', CIN=CL=0.1μF (CGA2B3X7R1V104K050BB)

<!-- image -->

- (4-2) Reverse Bias Current vs Ambient Temperature

XC8110/XC8111 Series

VIN=VOUT-0.1V, CE='H', CIN=CL=0.1μF (CGA2B3X7R1V104K050BB)

<!-- image -->

(5-2) Input Turn-Off Current vs Ambient Temperature

XC8110/XC8111 Series

VIN=VOUT-0.1V, CE='H', CIN=CL=0.1μF (CGA2B3X7R1V104K050BB)

<!-- image -->

<!-- image -->

TOREX

## XC8110/XC8111 Series

## ■ CHARACTERISTICS

(6-1-1) Forward Voltage vs Output Current XC8111AA010 (WLP-4-02)

VIN=1.5V, CIN=CL=1.0μF (GRM155C71A105ME11D)

(6-1-2) Forward Voltage vs Output Current XC8111AA010 (WLP-4-02)

<!-- image -->

VIN=3.6V, CIN=CL=1.0μF (GRM155C71A105ME11D)

(6-1-3) Forward Voltage vs Output Current XC8111AA010 (WLP-4-02)

<!-- image -->

VIN=6.0V, CIN=CL=1.0μF (GRM155C71A105ME11D)

<!-- image -->

(6-2-1) Forward Voltage vs Ambient Temperature XC8111AA010 (WLP-4-02)

IOUT=0.1mA, CIN=CL=1.0μF (GRM155C71A105ME11D)

(6-2-2) Forward Voltage vs Ambient Temperature XC8111AA010 (WLP-4-02)

<!-- image -->

IOUT=1mA, CIN=CL=1.0μF (GRM155C71A105ME11D)

(6-2-3) Forward Voltage vs Ambient Temperature XC8111AA010 (WLP-4-02)

<!-- image -->

IOUT=100mA, CIN=CL=1.0μF (GRM155C71A105ME11D)

<!-- image -->

## ■ CHARACTERISTICS

(7-1-1) Forward Voltage vs Output Current XC8111AA01M (SOT-25)

<!-- image -->

(7-1-2) Forward Voltage vs Output Current XC8111AA01M (SOT-25)

VIN=3.6V, CIN=CL=1.0μF (GRM155C71A105ME11D)

(7-1-3) Forward Voltage vs Output Current XC8111AA01M (SOT-25)

<!-- image -->

VIN=6.0V, CIN=CL=1.0μF (GRM155C71A105ME11D)

<!-- image -->

TOREX

(7-2-1) Forward Voltage vs Ambient Temperature XC8111AA01M (SOT-25)

<!-- image -->

(7-2-2) Forward Voltage vs Ambient Temperature XC8111AA01M (SOT-25)

IOUT=1mA, CIN=CL=1.0μF (GRM155C71A105ME11D)

(7-2-3) Forward Voltage vs Ambient Temperature XC8111AA01M (SOT-25)

<!-- image -->

IOUT=100mA, CIN=CL=1.0μF (GRM155C71A105ME11D)

<!-- image -->

## XC8110/XC8111 Series

## ■ CHARACTERISTICS

(8-1-1) Forward Voltage vs Output Current XC8111AA018 (USP-6B06)

VIN=1.5V, CIN=CL=1.0μF (GRM155C71A105ME11D)

(8-1-2) Forward Voltage vs Output Current XC8111AA018 (USP-6B06)

<!-- image -->

VIN=3.6V, CIN=CL=1.0μF (GRM155C71A105ME11D)

(8-1-3) Forward Voltage vs Output Current XC8111AA018 (USP-6B06)

<!-- image -->

VIN=6.0V, CIN=CL=1.0μF (GRM155C71A105ME11D)

<!-- image -->

(8-2-1) Forward Voltage vs Ambient Temperature XC8111AA018 (USP-6B06)

IOUT=1mA, CIN=CL=1.0μF (GRM155C71A105ME11D)

(8-2-2) Forward Voltage vs Ambient Temperature XC8111AA018 (USP-6B06)

<!-- image -->

IOUT=1mA, CIN=CL=1.0μF (GRM155C71A105ME11D)

(8-2-3) Forward Voltage vs Ambient Temperature XC8111AA018 (USP-6B06)

<!-- image -->

IOUT=100mA, CIN=CL=1.0μF (GRM155C71A105ME11D)

<!-- image -->

## ■ CHARACTERISTICS

(9) Output Current vs Forward Voltage XC8111 Series, Ta=25 ℃

CIN=CL=1.0μF (GRM155C71A105ME11D)

VIN=1.5V

<!-- image -->

VIN=6.0V

<!-- image -->

TOREX

<!-- image -->

<!-- image -->

## XC8110/XC8111 Series

## ■ CHARACTERISTICS

(10-1-1) Output Voltage vs Output Current

XC8110 Series, Ta=25 ℃ CIN=CL=1.0μF (GRM155C71A105ME11D)

<!-- image -->

(10-1-2) Output Voltage vs Output Current

XC8110 Series

CIN=CL=1.0μF (GRM155C71A105ME11D)

VIN=1.5V

<!-- image -->

<!-- image -->

VIN=6.0V

<!-- image -->

## ■ CHARACTERISTICS

(10-2-1) Output Voltage vs Output Current

XC8111 Series, Ta=25 ℃

CIN=CL=1.0μF (GRM155C71A105ME11D)

<!-- image -->

(10-2-2) Output Voltage vs Output Current

XC8111 Series

CIN=CL=1.0μF (GRM155C71A105ME11D)

VIN=1.5V

<!-- image -->

VIN=6.0V

<!-- image -->

TOREX

<!-- image -->

laco ll l seres

0.6

0.5

0.4

0.3

0.2

0.1

## XC8110/XC8111 Series

## ■ CHARACTERISTICS

(11-1) CE 'H' Voltage vs Ambient Temperature XC8110/XC8111 Series

(11-3) CE 'H', 'L' Voltage vs Ambient Temperature XC8110/XC8111 Series

<!-- image -->

VIN=3.6V

<!-- image -->

(12) CE 'H' Current vs Ambient Temperature XC8110/XC8111 Series

<!-- image -->

CE "H" Current [uA]

(11-2) CE 'L' Voltage vs Ambient Temperature XC8110/XC8111 Series

<!-- image -->

VIN=3.6V, VouT=OV, CL=10uF (C3225X7R1H106M250AC)

1.40A

|700mA

2.00v

600m

3011:20rm

10. 0.

1.00

500m

-2.00

800m

400m

-4.00

600m

2, 300m

-6.00

200m

2400m

22-8.00

200m

100m

-10.0

41-12.0

CE Voltage (2V/div)

CE Voltage (2V/div)

pmen...

## ■ CHARACTERISTICS

(13) VIN and CE are launched at the same time XC8111 Series

VIN (1V/div)

VIN (1V/div)

## VCE=VIN, IOUT=10mA, CL=10μF (C3225X7R1H106M250AC)

-150u

7.00A

30800

5.00

4.00

3.00

22.00

(14-1) Startup mode (at light load)

<!-- image -->

XC8111 Series

VIN=3.6V, IOUT=1mA, CL=10μF (C3225X7R1H106M250AC)

150us/div

150u

450u

(14-2) Startup mode (at heavy load)

XC8111 Series

VIN=3.6V, IOUT=1000mA, CL=10μF (C3225X7R1H106M250AC)

<!-- image -->

(14-3) Startup mode (at output short-circuit)

XC8111 Series

VIN=3.6V, VOUT=0V, CL=10μF (C3225X7R1H106M250AC)

<!-- image -->

VIN (1V/div)

Vour (1V/div)

Input Current (1A/div)

750u

1.05ms

TOREX

25/30

VouT=5.0V→OPEN

VouT=OPEN→5.0V

louT=1mA→500mA (100mA/us)

3.80V

2OUnA

500mA

16.00V

3.70

400n

5.00

32 600n

4.00

300n

3,60

500л

3.00

200m

3,50

2.00

400n

ARRA

3.40

0.0

3.30

300л

3.20

2--100m

Eo.o

-1.00

-200%

43.10

100л

## ■ CHARACTERISTICS

(15) Output drops due to CE

XC8110/XC8111 Series louT=500mA→1mA (100mA/us)

13.80V

CE Voltage (2V/div)

Vour (1V/div)

3.70

## XC8110/XC8111 Series

3.60

VIN (1V/div)

3,50

3.40

3.30

VIN=3.6V, IOUT=1mA~100mA, CL=10μF (C3225X7R1H106M250AC)

<!-- image -->

## (16) Reverse Current Protection

XC8110/XC8111 Series, VIN=3.6V, VCE=VIN, IOUT=100mA, CIN=1.0μF (GRM155C71A105ME11D), CL=10μF (C3225X7R1H106M250AC)

<!-- image -->

## (17) Load Transient Response

XC8110/XC8111 Series, VIN=3.6V, CL=4.7μF (GRM188C71A475ME11D)

<!-- image -->

VIN (100mV/div)

Vout (100mV/div)

Input Current (500mA/div)

10us/div

20 . 0u

40. 0u

60 .Dus

louT=UmA → Short

19.00V

2.10A

6.00-

1.80

3.00

-50

120

-3.00

300n

-6.00

:00n

-9.00

300 n

4572.0

## ■ CHARACTERISTICS

louT=200mA → Short

35.0A

30.0-

Output Current : lour (300mA/div)

25.0

2, 20.0

## (18) Short-circuit operation waveform

15.0

XC8111 Series, VIN=6.0V, VCE=VIN, CIN=1000μF (xxx), CL=OPEN

10.0

<!-- image -->

## (19) Thermal Shutdown Operation

<!-- image -->

<!-- image -->

TOREX

Vour (3V/div)

## ■ PACKAGING INFORMATION

For the latest package information, please visit www.torex.co.jp/technical-support/packages/

| PACKAGE   | OUTLINE / LAND PATTERN   | THERMAL CHARACTERISTICS    |
|-----------|--------------------------|----------------------------|
| SOT-25    | SOT-25 PKG               | SOT-25 Power Dissipation   |
| USP-6B06  | USP-6B06 PKG             | USP-6B06 Power Dissipation |
| WLP-4-02  | WLP-4-02 PKG             | WLP-4-02 Power Dissipation |

2

3

4

3

## ■ MARKING RULE

126

5

34

2

3

<!-- image -->

1

## ①②③ represents products series.

|   ① |   ② |   ③ | PRODUCT SERIES                                 |
|-----|-----|-----|------------------------------------------------|
|   1 |   3 |   1 | XC8110AA01M*-G, XC8110AA018*-G, XC8110AA010*-G |
|   1 |   3 |   2 | XC8111AA01M*-G, XC8111AA018*-G, XC8111AA010*-G |

④ , ⑤ represents production lot number.

01 to 09, 0A to 0Z, 11 to 9Z, A1 to A9, AA to AZ, B1 to ZZ in order.

(G, I, J, O, Q, W excepted)

*No character inversion used.

TOREX

1. The  product  and  product  specifications  contained  herein  are  subject  to  change  without  notice  to improve performance characteristics. Consult us, or our representatives before use, to confirm that the information in this datasheet is up to date.
2. The information in  this  datasheet  is  intended  to  illustrate  the  operation  and  characteristics  of  our products.  We  neither  make  warranties  or  representations with respect to the  accuracy  or completeness of the information contained in this datasheet nor grant any license to any intellectual property rights of ours or any third party concerning with the information in this datasheet.
3. Applicable export control laws and regulations should be complied and the procedures required by such laws and regulations should also be followed, when the product or any information contained in this datasheet is exported.
4. The  product  is  neither  intended  nor  warranted  for  use  in  equipment  of  systems  which  require extremely high levels of quality and/or reliability and/or a malfunction or failure which may cause loss of human life, bodily injury, serious property damage including but not limited to devices or equipment used in 1) nuclear facilities, 2) aerospace industry, 3) medical facilities, 4) automobile industry and other transportation industry and 5) safety devices and safety equipment to control combustions and explosions. Do not use the product for the above use unless agreed by us in writing in advance.
5. Although  we  make  continuous  efforts  to  improve  the  quality  and  reliability  of  our  products; nevertheless Semiconductors are likely to fail with a certain probability. So in order to prevent personal injury  and/or  property  damage  resulting  from  such  failure,  customers  are  required  to  incorporate adequate safety measures in their designs, such as system fail safes, redundancy and fire prevention features.
6. Our products are not designed to be Radiation-resistant.
7. Please use the product listed in this datasheet within the specified ranges.
8. We assume no responsibility for damage or loss due to abnormal use.
9. All rights reserved. No part of this datasheet may be copied or reproduced unless agreed by Torex Semiconductor Ltd in writing in advance.

TOREX SEMICONDUCTOR LTD.