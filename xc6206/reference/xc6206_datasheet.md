## XC6206 Series

Low ESR Cap.Compatible Positive Voltage Regulators

## ■GENERAL DESCRIPTION

The XC6206 series are highly precise, low power consumption, 3 terminal, positive voltage regulators manufactured using CMOS and laser trimming technologies. The series provides large currents with a significantly small dropout voltage.

The XC6206 consists of a current limiter circuit, a driver transistor, a precision reference voltage and an error correction circuit.

The series is compatible with low ESR ceramic capacitors. The currrent limiter's foldback circuit operates as a short circuit protection as well as the output current limiter for the output pin.

Output voltages are internally by laser trimming technologies. It is selectable in 0.1V increments within a range of 1.2V to 5.0V.

SOT-23, SOT-89, TO-92 and USP-6B packages are available.

## ■APPLICATIONS

- ●Battery powered equipment
- ●Reference voltage sources
- ●Cameras, video cameras
- ●Portable AV systems
- ●Mobile phones
- ●Portable games
- ●Cordless phones, wireless communication equipment

## ■TYPICAL APPLICATION CIRCUIT

<!-- image -->

<!-- image -->

ETR0305\_004b

## ■FEATURES

Maximum Output Current

Dropout Voltage

Maximum Operating Voltage

Output Voltage Range

Highly Accurate

Low Power Consumption

Low ESR Capacitor

Protection

Operating Ambient Temperature

Packages

Environmentally Friendly

: 200mA (3.0V type)

: 250mV @ 100mA (3.0V type)

: 6.0V

: 1.2V ~ 5.0V (0.1V increments)

:±2%@VOUT≧1.5V

+30mV@VOUT&lt;1.5V

(+1% @VOUT&gt;2.0V)

: 1.0μA (TYP.)

: Ceramic capacitor compatible

: Current Limit Circuit Built-in

: -40℃~ +85℃

: SOT-23

SOT-89

TO-92

USP-6B

: EU RoHS Compliant, Pb Free

## ■TYPICAL PERFORMANCE CHARACTERISTICS

XC6206P302

<!-- image -->

## ■PIN CONFIGURATION

<!-- image -->

SOT-89 (TOP VIEW)

<!-- image -->

## ■PIN ASSIGNMENT

| PIN NUMBER - SOT-23   | PIN NUMBER - SOT-89   | PIN NUMBER - USP-6B   | PIN NUMBER - TO-92   | PIN NAME   | FUNCTIONS     |
|-----------------------|-----------------------|-----------------------|----------------------|------------|---------------|
| 1                     | 1                     | 2                     | 1                    | VSS        | Ground        |
| 3                     | 2                     | 4                     | 2                    | VIN        | Power Input   |
| 2                     | 3                     | 6                     | 3                    | VOUT       | Output        |
| -                     | -                     | 1, 3, 5               | -                    | NC         | No Connection |

## ■PRODUCT CLASSIFICATION

## ●Ordering Information

XC6206P ①②③④⑤-⑥ (*1)

| DESIGNATOR   | ITEM                  | SYMBOL   | DESCRIPTION                             |
|--------------|-----------------------|----------|-----------------------------------------|
| ①②           | Output Voltage        | 12~50    | e.g. VOUT: 3.0V→①=3, ②=0                |
| ③            | Accuracy              | 2        | + 2% (VOUT≧1.5V), +30mV (VOUT<1.5V)     |
| ③            | Accuracy              | 1        | +1% (VOUT≧2.0V)                         |
| ④⑤-⑥         | Packages (Order Unit) | MR       | SOT-23 (3,000/Reel)                     |
| ④⑤-⑥         | Packages (Order Unit) | MR-G     | SOT-23 (3,000/Reel)                     |
| ④⑤-⑥         | Packages (Order Unit) | PR       | SOT-89 (1,000/Reel)                     |
| ④⑤-⑥         | Packages (Order Unit) | PR-G     | SOT-89 (1,000/Reel)                     |
| ④⑤-⑥         | Packages (Order Unit) | DR       | USP-6B (3,000/Reel)                     |
| ④⑤-⑥         | Packages (Order Unit) | DR-G     | USP-6B (3,000/Reel)                     |
| ④⑤-⑥         | Packages (Order Unit) | TH       | TO-92 (T type), Paper type (2,000/Tape) |
| ④⑤-⑥         | Packages (Order Unit) | TH-G     | TO-92 (T type), Paper type (2,000/Tape) |
| ④⑤-⑥         | Packages (Order Unit) | TB       | TO-92 (T type), Bag type (500/Bag)      |
| ④⑤-⑥         | Packages (Order Unit) | TB-G     | TO-92 (T type), Bag type (500/Bag)      |

(*1) The "-G" suffix denotes Halogen and Antimony free as well as being fully RoHS compliant.

*The dissipation pad for the USP-6B package should be solder-plated in recommended mount pattern and metal masking so as to enhance mounting strength and heat release. If the pad needs to be connected to other pins, it should be connected to the pin number 4 (VIN).

<!-- image -->

<!-- image -->

## ■BLOCK DIAGRAM

<!-- image -->

*Diodes inside the circuit are an ESD protection diode and a parasitic diode.

## ■ABSOLUTE MAXIMUM RATINGS

Ta=25 O C

| PARAMETER                     | PARAMETER                     | SYMBOL   | RATINGS               | UNITS   |
|-------------------------------|-------------------------------|----------|-----------------------|---------|
| Input Voltage                 | Input Voltage                 | VIN      | 7.0                   | V       |
| Output Current                | Output Current                | IOUT     | 500 *                 | mA      |
| Output Voltage                | Output Voltage                | VOUT     | VSS - 0.3 ~ VIN + 0.3 | V       |
|                               | SOT-23                        | Pd       | 250                   | mW      |
|                               | SOT-89 Power Dissipation      | Pd       | 500                   | mW      |
|                               | USP-6B                        | Pd       | 100                   | mW      |
|                               | TO-92                         | Pd       | 300                   | mW      |
| Operating Ambient Temperature | Operating Ambient Temperature | Topr     | - 40 ~ + 85           | O C     |
| Storage Temperature           | Storage Temperature           | Tstg     | - 55 ~ + 125          | O C     |

* IOUT=Pd / (VIN-VOUT)

## ■ELECTRICAL CHARACTERISTICS

## ●XC6206P series

Ta=25 O C

| PARAMETER                                  | SYMBOL           | CONDITIONS (*1)                                                         | MIN.   | TYP.         | MAX.   | UNIT S   | CIRCUIT   |
|--------------------------------------------|------------------|-------------------------------------------------------------------------|--------|--------------|--------|----------|-----------|
| Output Voltage (*4)                        | VOUT(E) (*3)     | IOUT=30mA                                                               | x 0.98 | VOUT(T) (*2) | x 1.02 | V        | ①         |
| Output Voltage (*4)                        | VOUT(E) (*3)     | IOUT=30mA                                                               | E-1    | E-1          | E-1    | V        | ①         |
| Maximum Output Current                     | IOUTMAX          | -                                                                       | E-2    | -            | -      | mA       | ①         |
| Load Regulation                            | △VOUT            | VOUT(T)>1.8V: 1mA≦IOUT≦100mA VOUT(T)<1.8V: 1mA≦IOUT≦50mA                | -      | -            | E-3    | mV       | ①         |
| Dropout Voltage (*5)                       | Vdif1            | IOUT=30mA                                                               | -      | E-4          | E-4    | mV       | ①         |
| Dropout Voltage (*5)                       | Vdif2            | VOUT(T)>1.8V: IOUT=100mA VOUT(T)<1.8V: IOUT=60mA                        | -      | E-5          | E-5    | mV       | ①         |
| Supply Current                             | IDD              | VCE=VIN                                                                 | -      | 1.0          | 3.0    | μA       | ②         |
| Line Regulation                            | △VOUT △VIN･VOUT  | VOUT(T)<4.5V:VOUT(T)+1.0V≦VIN≦6.0V VOUT(T)>4.5V:5.5V≦VIN≦6.0V IOUT=30mA | -      | 0.05         | 0.25   | %/V      | ①         |
| Input Voltage                              | VIN              | -                                                                       | 1.8    | -            | 6.0    | V        | -         |
| Output Voltage Temperature Characteristics | △VOUT △Topr･VOUT | IOUT=30mA -40 O C≦Topr≦85 O C                                           | -      | +100         | -      | ppm/ O C | ①         |
| Short Circuit Current                      | Ishort           | VIN=VOUT+1.5V, VOUT=VSS                                                 | -      | E-6          | -      | mA       | ①         |

## NOTE:

* 1 Unless otherwise stated, VIN = VOUT(T) + 1.0V

* 2 VOUT(T) :Nominal voltage

* 3 VOUT(E) :Effective output voltage (le. The output voltage when "VOUT(T)+1.0V" is provided at the VIN pin while maintaining a certain IOUT value.)

* 4 For output voltage accuracy, Please refer to E-1 table.

* 5 Vdif =VIN1 -VOUT1

VOUT1 :A voltage equal to 98% of the output voltage whenever an amply stabilized {VOUT(T) + 1.0V} is input with each IOUT.

VIN1 :The input voltage when VOUT1 appears as input voltage is gradually decreased.

## ■ELECTRICAL CHARACTERISTICS (Continued)

## ●Electrical Characteristics Chart

|   PARAMETER - NOMINAL VOLTAGE VOUT(T) |   E-1 - OUTPUT VOLTAGE - 2% ACCURACY - VOUT(E) (V) - MIN. |   E-1 - OUTPUT VOLTAGE - 2% ACCURACY - VOUT(E) (V) - MAX. | E-1 - OUTPUT VOLTAGE - 1% ACCURACY - VOUT(E) (V) - MIN.   | E-1 - OUTPUT VOLTAGE - 1% ACCURACY - VOUT(E) (V) - MAX.   |   E-2 - MAX. OUTPUT CURRENT - IOUTMAX (mA) - MIN. |   E-3 - LOAD REGULATIO N - UVOUT (mV) - MAX. |   E-4 - DROPOUT - VOLTAGE 1 - Vdif1 (mV) - TYP. |   E-4 - DROPOUT - VOLTAGE 1 - Vdif1 (mV) - MAX. |   E-5 - DROPOUT VOLTAGE 2 - Vdif2 (mV) - TYP. |   E-5 - DROPOUT VOLTAGE 2 - Vdif2 (mV) - MAX. |   E-6 - SHORT CURRENT - Ishort (mA) - TYP. |
|---------------------------------------|-----------------------------------------------------------|-----------------------------------------------------------|-----------------------------------------------------------|-----------------------------------------------------------|---------------------------------------------------|----------------------------------------------|-------------------------------------------------|-------------------------------------------------|-----------------------------------------------|-----------------------------------------------|--------------------------------------------|
|                                   1.2 |                                                     1.170 |                                                     1.230 |                                                           |                                                           |                                                   |                                              |                                             460 |                                             760 |                                               |                                               |                                            |
|                                   1.3 |                                                     1.270 |                                                     1.330 |                                                           |                                                           |                                                   |                                           40 |                                             400 |                                             650 |                                           700 |                                           960 |                                        180 |
|                                   1.4 |                                                     1.370 |                                                     1.430 |                                                           |                                                           |                                                60 |                                              |                                             350 |                                             590 |                                               |                                               |                                            |
|                                   1.5 |                                                     1.470 |                                                     1.530 |                                                           |                                                           |                                                   |                                              |                                             300 |                                             510 |                                           580 |                                           860 |                                            |
|                                   1.6 |                                                     1.568 |                                                     1.632 | Not                                                       | Available                                                 |                                                   |                                              |                                             250 |                                             450 |                                               |                                               |                                        155 |
|                                   1.7 |                                                     1.666 |                                                     1.734 |                                                           |                                                           |                                                   |                                           45 |                                             200 |                                             410 |                                           450 |                                           810 |                                            |
|                                   1.8 |                                                     1.764 |                                                     1.836 |                                                           |                                                           |                                                80 |                                              |                                             150 |                                             390 |                                               |                                               |                                            |
|                                   1.9 |                                                     1.862 |                                                     1.938 |                                                           |                                                           |                                                   |                                              |                                                 |                                                 |                                               |                                           780 |                                            |
|                                   2.0 |                                                     1.960 |                                                     2.040 | 1.980                                                     | 2.020                                                     |                                                   |                                              |                                                 |                                                 |                                               |                                               |                                        130 |
|                                   2.1 |                                                     2.058 |                                                     2.042 | 2.079                                                     | 2.121                                                     |                                                   |                                              |                                                 |                                                 |                                               |                                               |                                            |
|                                   2.2 |                                                     2.156 |                                                     2.244 | 2.178                                                     | 2.222                                                     |                                               120 |                                           50 |                                                 |                                                 |                                               |                                               |                                            |
|                                   2.3 |                                                     2.254 |                                                     2.346 | 2.277                                                     | 2.323                                                     |                                                   |                                              |                                                 |                                                 |                                               |                                               |                                            |
|                                   2.4 |                                                     2.352 |                                                     2.448 | 2.376                                                     | 2.424                                                     |                                                   |                                              |                                             100 |                                             370 |                                           350 |                                               |                                            |
|                                   2.5 |                                                     2.450 |                                                     2.550 | 2.475                                                     | 2.525                                                     |                                                   |                                              |                                                 |                                                 |                                               |                                           710 |                                            |
|                                   2.6 |                                                     2.548 |                                                     2.652 | 2.574                                                     | 2.626                                                     |                                                   |                                              |                                                 |                                                 |                                               |                                               |                                            |
|                                   2.7 |                                                     2.646 |                                                     2.754 | 2.673                                                     | 2.727                                                     |                                               150 |                                           55 |                                                 |                                                 |                                               |                                               |                                            |
|                                   2.8 |                                                     2.744 |                                                     2.856 | 2.772                                                     | 2.828                                                     |                                                   |                                              |                                                 |                                                 |                                               |                                               |                                            |
|                                   2.9 |                                                     2.842 |                                                     2.958 | 2.871                                                     | 2.929                                                     |                                                   |                                              |                                                 |                                                 |                                               |                                               |                                            |
|                                   3.0 |                                                     2.940 |                                                     3.060 | 2.970                                                     | 3.030                                                     |                                                   |                                              |                                                 |                                                 |                                               |                                               |                                            |
|                                   3.1 |                                                     3.038 |                                                     3.162 | 3.069                                                     | 3.131                                                     |                                                   |                                              |                                                 |                                                 |                                               |                                               |                                            |
|                                   3.2 |                                                     3.136 |                                                     3.264 | 3.168                                                     | 3.232                                                     |                                                   |                                           60 |                                                 |                                                 |                                               |                                               |                                            |
|                                   3.3 |                                                     3.234 |                                                     3.366 | 3.267                                                     | 3.333                                                     |                                                   |                                              |                                                 |                                                 |                                               |                                               |                                            |
|                                   3.4 |                                                     3.332 |                                                     3.468 | 3.366                                                     | 3.434                                                     |                                                   |                                              |                                                 |                                                 |                                               |                                               |                                            |
|                                   3.5 |                                                     3.430 |                                                     3.570 | 3.465                                                     | 3.535                                                     |                                               200 |                                              |                                              75 |                                             350 |                                           250 |                                           680 |                                            |
|                                   3.6 |                                                     3.528 |                                                     3.672 | 3.564                                                     | 3.636                                                     |                                                   |                                              |                                                 |                                                 |                                               |                                               |                                            |
|                                   3.7 |                                                     3.626 |                                                     3.774 | 3.663                                                     | 3.737                                                     |                                                   |                                           65 |                                                 |                                                 |                                               |                                               |                                        100 |
|                                   3.8 |                                                     3.724 |                                                     3.876 | 3.762                                                     | 3.838                                                     |                                                   |                                              |                                                 |                                                 |                                               |                                               |                                            |
|                                   3.9 |                                                     3.822 |                                                     3.978 | 3.861                                                     | 3.939                                                     |                                                   |                                              |                                                 |                                                 |                                               |                                               |                                            |
|                                   4.0 |                                                     3.920 |                                                     4.080 | 3.960                                                     | 4.040                                                     |                                                   |                                              |                                                 |                                                 |                                               |                                               |                                            |
|                                   4.1 |                                                     4.018 |                                                     4.182 | 4.059                                                     | 4.141                                                     |                                                   |                                           70 |                                                 |                                                 |                                               |                                               |                                            |
|                                   4.2 |                                                     4.116 |                                                     4.284 | 4.158                                                     | 4.242                                                     |                                                   |                                              |                                                 |                                                 |                                               |                                               |                                            |
|                                   4.3 |                                                     4.214 |                                                     4.386 | 4.257                                                     | 4.343                                                     |                                                   |                                              |                                                 |                                                 |                                               |                                               |                                            |
|                                   4.4 |                                                     4.312 |                                                     4.488 | 4.356                                                     | 4.444                                                     |                                                   |                                              |                                                 |                                                 |                                               |                                               |                                            |
|                                   4.5 |                                                     4.410 |                                                     4.590 | 4.455                                                     | 4.545                                                     |                                               250 |                                              |                                              60 |                                             320 |                                           200 |                                           630 |                                            |
|                                   4.6 |                                                     4.508 |                                                     4.692 | 4.554                                                     | 4.646                                                     |                                                   |                                              |                                                 |                                                 |                                               |                                               |                                            |
|                                   4.7 |                                                     4.606 |                                                     4.794 | 4.653                                                     | 4.747                                                     |                                                   |                                           75 |                                                 |                                                 |                                               |                                               |                                            |
|                                   4.8 |                                                     4.704 |                                                     4.896 | 4.752                                                     | 4.848                                                     |                                                   |                                              |                                                 |                                                 |                                               |                                               |                                            |
|                                   4.9 |                                                     4.802 |                                                     4.998 | 4.851                                                     | 4.949                                                     |                                                   |                                              |                                                 |                                                 |                                               |                                               |                                            |
|                                   5.0 |                                                     4.900 |                                                     5.100 | 4.950                                                     | 5.050                                                     |                                                   |                                           80 |                                              50 |                                             290 |                                           175 |                                           600 |                                            |

## ■TEST CIRCUITS

Circuit ①

<!-- image -->

Circuit ②

<!-- image -->

## ■TYPICAL PERFORMANCE CHARACTERISTICS

## (1) Output Voltage vs. Output Current

XC6206P122

VIN=2.2V

CIN=1μF(ceramic), CL=1μF(ceramic)

Topr=85℃

-40℃

Output Voltage:VouT (V)

1.3

3.1

1.2

1.1

1.0

0.9

0

30

60

25℃

90

120

3.0

2.9

2.8

Output Voltage:VouT (V)

2.7

0

40

80

120

VIN=4.0V

XC6206P302

XC6206P502

CIN=1μF(ceramic), CL=1μF(ceramic)

Topr=85℃

-40℃

25℃.

160

200

Output Current:louT (mA)

## (2) Current Limit

XC6206P122

VIN=2.2V

CIN=1μF(ceramic), CL=1μ F(ceramic)

Output Current:louT (mA)

XC6206P122

5.1

5.0

4.9

4.8

4.7

0

40

80

120

VIN=6V

CIN=1μF(ceramic), CL=1μF(ceramic)

Topr=85℃

-40℃

25℃

160

200

4.0

3.5

3.0

2.5

2.0

1.5

1.0

0.5

0.0

0

100

200

300

400

Output Current:louT (mA)

XC6206P302

Topr=25℃

CIN=1μF(ceramic), CL=1μF(ceramic)

·-40℃

25℃

85℃

1.5

1.5

1.2

0.9

0.6

0.3

0

1.2

0.9

0.6

0.3

0

0

40

80

120

160

200

0

40

80

1

120

VIN=1.6

VIN=2.2

- VIN=3

· VIN=6

160

200

Output Current:louT (mA)

Output Current:louT (mA)

VIN=4.0V

CIN=1μF(ceramic), CL=1μF(ceramic)

-40℃

25℃

85℃

500

600

6

5

4

3

2

1

0

Output Current:louT (mA)

<!-- image -->

XC6206P502

VIN=6V

CIN=1μF(ceramic), CL=1μF(ceramic)

-40℃

6

5

4

3

2

1

85℃

0

0

100

200

300

25℃

400

500

0

100

200

300

XC6206P502

Topr=25℃

CIN=1μF(ceramic), CL=1μF(ceramic)

—·VIN=5.3

VIN=5.5

VIN=6.0

400

500

Output Current:louT (mA)

Output Current:louT (mA)

Output Voltage:VouT (V)

(V)

ut:t oUuT)

Output Voltage:VouT (V)

O(Λu)tot:vlrt Vu)

Output Voltage:VouT (V)

Output Voltage:VouT (V)

## ■TYPICAL PERFORMANCE CHARACTERISTICS (Continued)

## (3) Output Voltage vs. Input Voltage

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## (4) Dropout Voltage vs. Output Current

<!-- image -->

<!-- image -->

<!-- image -->

## ■TYPICAL PERFORMANCE CHARACTERISTICS (Continued)

## (5) Supply Current vs. Input Voltage

<!-- image -->

## ■TYPICAL PERFORMANCE CHARACTERISTICS (Continued)

## (7) Output Voltage vs. Ambient Temperature

<!-- image -->

## ■TYPICAL PERFORMANCE CHARACTERISTICS (Continued)

## (9) Input Transient Response 2

<!-- image -->

Output Voltage:VouT (V)

## ■TYPICAL PERFORMANCE CHARACTERISTICS (Continued)

## (11) Ripple Rejection Rate

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## ■PACKAGING INFORMATION

## ●SOT-23

●SOT-89

Unit : mm

<!-- image -->

●TO-92

Unit : mm

<!-- image -->

●USP-6B

<!-- image -->

13/17 TOIREX

## ■PACKAGING INFORMATION (Continued)

## ●USP-6B Reference Pattern Layout

- ●USP-6B Reference Metal Mask Design

<!-- image -->

<!-- image -->

## ■MARKING RULE

## ●SOT-23, SOT-89

<!-- image -->

- ① represents product number
- ② represents 3 pins regulator

|   MARK | PRODUCT SERIES   |
|--------|------------------|
|      6 | XC6206P*****     |

| MARK               | MARK               | PRODUCT SERIES   |
|--------------------|--------------------|------------------|
| VOLTAGE＝0.1 ~ 3.0V | VOLTAGE＝3.1 ~ 6.0V | PRODUCT SERIES   |
| 5                  | 6                  | XC6206P*****     |

## ③ represents output voltage

| MARK   | VOLTAGE   |   VOLTAGE | (V)   | MARK   |   OUTPUT VOLTAGE (V) | OUTPUT VOLTAGE (V)   | OUTPUT VOLTAGE (V)   |
|--------|-----------|-----------|-------|--------|----------------------|----------------------|----------------------|
| 0      | -         |       3.1 | -     | F      |                  1.6 | 4.6                  | -                    |
| 1      | -         |       3.2 | -     | H      |                  1.7 | 4.7                  | -                    |
| 2      | -         |       3.3 | -     | K      |                  1.8 | 4.8                  | -                    |
| 3      | -         |       3.4 | -     | L      |                  1.9 | 4.9                  | -                    |
| 4      | -         |       3.5 | -     | M      |                  2.0 | 5.0                  | -                    |
| 5      | -         |       3.6 | -     | N      |                  2.1 | -                    | -                    |
| 6      | -         |       3.7 | -     | P      |                  2.2 | -                    | -                    |
| 7      | -         |       3.8 | -     | R      |                  2.3 | -                    | -                    |
| 8      | -         |       3.9 | -     | S      |                  2.4 | -                    | -                    |
| 9      | -         |       4.0 | -     | T      |                  2.5 | -                    | -                    |
| A      |           |       4.1 | -     | U      |                  2.6 | -                    | -                    |
| B      | 1.2       |       4.2 | -     | V      |                  2.7 | -                    | -                    |
| C      | 1.3       |       4.3 | -     | X      |                  2.8 | -                    | -                    |
| D      | 1.4       |       4.4 | -     | Y      |                  2.9 | -                    | -                    |
| E      | 1.5       |       4.5 | -     | Z      |                  3.0 | -                    | -                    |

- ④ represents production lot number

0 to 9, A to Z, and inverted 0 to 9, A to Z repeated. (G, I, J, O, Q, W excepted.)

## ■MARKING RULE (Continued)

## ●USP-6B

USP-6B (TOP VIEW)

<!-- image -->

## ● TO-92

<!-- image -->

- ①② represents product number
- ③ represents 3 pins regulator
- ④⑤ represents output voltage
- ⑥ represents production lot number

|   MARK - ① |   MARK - ② | PRODUCT SERIES   |
|------------|------------|------------------|
|          0 |          6 | XC6206P***D*     |

| MARK   | PRODUCT SERIES   |
|--------|------------------|
| P      | XC6206P***D*     |

|   MARK - ④ |   MARK - ⑤ |   OUTPUT VOLTAGE(V) | PRODUCT SERIES   |
|------------|------------|---------------------|------------------|
|          3 |          3 |                 3.3 | XC6206P33*D*     |
|          5 |          0 |                 5.0 | XC6206P50*D*     |

0 to 9, A to Z repeated. (G, I, J, O, Q, W excluded)

*No character inversion used.

- ① represents type of regulator

| MARK   | PRODUCT SERIES   |
|--------|------------------|
| P      | XC6206P*****     |

## ②③ represents output voltage

|   MARK - ② |   MARK - ③ |   VOLTAGE (V) | PRODUCT SERIES   |
|------------|------------|---------------|------------------|
|          3 |          3 |           3.3 | XC6206P33***     |
|          5 |          0 |             5 | XC6206P50***     |

## ④ represents output voltage accuracy

|   MARK | OUTPUT VOLTAGE ACCURACY   | PRODUCT SERIES   |
|--------|---------------------------|------------------|
|      1 | ±1%                       | XC6206P**1**     |
|      2 | ±2%                       | XC6206P**2**     |

- ⑤ represents least significant digit of the production year
- ⑥ represents production lot number

|   MARK |   PRODUCTION YEAR |
|--------|-------------------|
|      3 |              2003 |
|      4 |              2004 |

0 to 9, A to Z repeated. (G, I, J, O, Q, W excluded)

*No character inversion used.

1. The products and product specifications contained herein are subject to change without notice to improve performance characteristics. Consult us, or our representatives before use, to confirm that the information in this datasheet is up to date.
2. We assume no responsibility for any infringement of patents, patent rights, or other rights arising from the use of any information and circuitry in this datasheet.
3. Please ensure suitable shipping controls (including fail-safe designs and aging protection) are in force for equipment employing products listed in this datasheet.
4. The products in this datasheet are not developed, designed, or approved for use with such equipment whose failure of malfunction can be reasonably expected to directly endanger the life of, or cause significant injury to, the user.
5. (e.g. Atomic energy; aerospace; transport; combustion and associated safety equipment thereof.)
5. Please use the products listed in this datasheet within the specified ranges.

Should you wish to use the products under conditions exceeding the specifications,

- please consult us or our representatives.
6. We assume no responsibility for damage or loss due to abnormal use.
7. All rights reserved. No part of this datasheet may be copied or reproduced without the prior permission of TOREX SEMICONDUCTOR LTD.

## TOREX SEMICONDUCTOR LTD.