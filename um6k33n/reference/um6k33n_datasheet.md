(1) Tr1 Source

ROHM

(2) Tr1 Gate

(3) Tr2 Drain

SEMICONDUCTOR

(4) Tr2 Source

(5) Tr2 Gate

<!-- image -->

(6) Tr1 Drain

(1)

(2)

(3)

*1 ESD Protection Diode

*2 Body Diode

(1)

(2)

(3)

| V DSS           | 50V    |
|-----------------|--------|
| R DS(on) (Max.) | 2.2Ω   |
| I D             | ±200mA |
| P D             | 150mW  |

## l Features

- 1) High speed switching.
- 2) Small package(UMT6)
- 3) Ultra low voltage drive(1.2V drive)

## l Application

Switching

## l Outline

<!-- image -->

## l Inner circuit

<!-- image -->

## l Packaging specifications

| Type   | Packing                   | Embossed Tape   |
|--------|---------------------------|-----------------|
| Type   | Reel size (mm)            | 180             |
| Type   | Tape width (mm)           | 8               |
| Type   | Basic ordering unit (pcs) | 3000            |
| Type   | Taping code               | TR              |
| Type   | Marking                   | K33             |

## l Absolute maximum ratings (T a  = 25°C ,unless otherwise specified)  &lt;Tr1 and Tr2&gt;

| Parameter                                        | Parameter                                        | Symbol   | Value       | Unit   |
|--------------------------------------------------|--------------------------------------------------|----------|-------------|--------|
| Drain - Source voltage                           | Drain - Source voltage                           | V DSS    | 50          | V      |
| Continuous drain current                         | Continuous drain current                         | I D      | ±200        | mA     |
| Pulsed drain current                             | Pulsed drain current                             | I DP *1  | ±800        | mA     |
| Gate - Source voltage                            | Gate - Source voltage                            | V GSS    | ±8          | V      |
| Power dissipation                                | total                                            | P D *2   | 150         | mW     |
| Power dissipation                                | element                                          | P D *2   | 120         | mW     |
| Junction temperature                             | Junction temperature                             | T j      | 150         | ℃      |
| Operating junction and storage temperature range | Operating junction and storage temperature range | T stg    | -55 to +150 | ℃      |

(6)

(6)

*27

(5)

(4)

## l Thermal resistance

|                                |         | Values   | Values   | Values   |      |
|--------------------------------|---------|----------|----------|----------|------|
|                                |         | Min.     | Typ.     | Max.     |      |
| Thermal resistance, junction - | total   | -        | -        | 833      | ℃ /W |
| ambient                        | element | -        | -        | 1042     | ℃ /W |

## l Electrical characteristics (T a = 25°C) &lt;Tr1 and Tr2&gt;

| Parameter                                      | Symbol           | Conditions                   | Values   | Values   | Values   | Unit   |
|------------------------------------------------|------------------|------------------------------|----------|----------|----------|--------|
|                                                |                  |                              | Min.     | Typ.     | Max.     |        |
| Drain - Source breakdown voltage               | V (BR)DSS        | V GS = 0V, I D = 1mA         | 50       | -        | -        | V      |
| Breakdown voltage temperature coefficient      | Δ V (BR)DSS ΔT j | I D = 1mA referenced to 25 ℃ | -        | 53.7     | -        | mV/ ℃  |
| Zero gate voltage drain current                | I DSS            | V DS = 50V, V GS = 0V        | -        | -        | 1        | μA     |
| Gate - Source leakage current                  | I GSS            | V DS = 0V, V GS = ±8V        | -        | -        | ±10      | μA     |
| Gate threshold voltage                         | V GS(th)         | V DS = 10V, I D = 1mA        | 0.3      | -        | 1.0      | V      |
| Gate threshold voltage temperature coefficient | Δ V GS(th) ΔT j  | I D = 1mA referenced to 25 ℃ | -        | -1.4     | -        | mV/ ℃  |
| Static drain - source on - state resistance    | R DS(on) *3      | V GS = 4.5V, I D = 200mA     | -        | 1.6      | 2.2      | Ω      |
| Static drain - source on - state resistance    | R DS(on) *3      | V GS = 2.5V, I D = 200mA     | -        | 1.7      | 2.4      | Ω      |
| Static drain - source on - state resistance    | R DS(on) *3      | V GS = 1.8V, I D = 100mA     | -        | 1.9      | 2.7      | Ω      |
| Static drain - source on - state resistance    | R DS(on) *3      | V GS = 1.5V, I D = 40mA      | -        | 2.0      | 4.0      | Ω      |
| Static drain - source on - state resistance    | R DS(on) *3      | V GS = 1.2V, I D = 20mA      | -        | 2.4      | 7.2      | Ω      |
| Forward Transfer Admittance                    | |Y fs | *3       | V DS = 10V, I D = 200mA      | 400      | -        | -        | mS     |

<!-- image -->

## l Electrical characteristics (Ta = 25°C) &lt;Tr1 and Tr2&gt;

| Parameter                    |             | Conditions             | Values   | Values   | Values   | Unit   |
|------------------------------|-------------|------------------------|----------|----------|----------|--------|
|                              | Symbol      |                        | Min.     | Typ.     | Max.     |        |
| Input capacitance            | C iss       | V GS = 0V              | -        | 25       | -        | pF     |
| Output capacitance           | C oss       | V DS = 10V             | -        | 6        | -        | pF     |
| Reverse transfer capacitance | C rss       | f = 1MHz               | -        | 3        | -        | pF     |
| Turn - on delay time         | t d(on) *3  | V DD ⋍ 30V,V GS = 4.5V | -        | 4        | -        | ns     |
| Rise time                    | t r *3      | I D = 100mA            | -        | 6        | -        | ns     |
| Turn - off delay time        | t d(off) *3 | R L = 300Ω             | -        | 15       | -        | ns     |
| Fall time                    | t f *3      | R G = 10Ω              | -        | 55       | -        | ns     |

## l Body diode electrical characteristics (Source-Drain) (Ta = 25°C)

## &lt;Tr1 and Tr2&gt;

|                            |         | Conditions             | Values   | Values   | Values   | Unit   |
|----------------------------|---------|------------------------|----------|----------|----------|--------|
| Parameter                  | Symbol  |                        | Min.     | Typ.     | Max.     |        |
| Continuous forward current | I S     | T a = 25 ℃             | -        | -        | 125      | mA     |
| Pulse forward current      | I SP *1 | T a = 25 ℃             | -        | -        | 800      | mA     |
| Forward voltage            | V SD *3 | V GS = 0V, I S = 200mA | -        | -        | 1.2      | V      |

*1 Pw ≦ 10μs , Duty cycle ≦ 1%

*2 Each terminal mounted on a reference land.

*3 Pulsed

<!-- image -->

ROHM

0.4

SEMICONDUCTOR

Drain Current : I [A]

## l Electrical characteristic curves

80

60

0.2

40

0.1

20

Vos= 1.2V

Fig.1 Power Dissipation Derating Curve

Vos= 1.0V

<!-- image -->

Fig.3 Typical Output Characteristics(I)

<!-- image -->

Ves =1.5V

Power Dissipation : P/P, max. [%]

0.4

100

0.3

80

60

0.2

40

0.1

20

0 -25 0 0

VGs= 2.5V

VGs=1.8V

VGs=1.5V

VGS=1.2V

Fig.2 Drain Current Derating Curve

VGs=1.0V

<!-- image -->

Fig.4 Typical Output Characteristics(II)

<!-- image -->

<!-- image -->

ROHM

80

1

SEMICONDUCTOR

Gate Threshold Voltage : VGs(th) M

0.8

Pulsed

## l Electrical characteristic curves

70

0.6

0.5

0.4

60

0.3

Drain-Source Breakdown Voltage : V BR)Dss [V]

Fig.5 Breakdown Voltage vs. Junction Temperature

Vos = 10V

Drain Current : lo [A]

1

0.1

0.01

VDs= 10V

Pulsed

VDs= 10V

Pulsed

Ta= -25°C

Ta=25°C

Ta=75°C

Ta= 125°C

Fig.6 Typical Transfer Characteristics

Ta= - 25°C

0.1

0.001

Forward Transfer Admittance : |Yfs| [S]

0.001

-25

<!-- image -->

Fig.7 Gate Threshold Voltage vs. Junction Temperature

<!-- image -->

<!-- image -->

Fig.8 Forward Transfer Admittance vs. Drain Current

<!-- image -->

<!-- image -->

ROHM

SEMICONDUCTOR

Static Drain - Source On-State Resistance

Static Drain - Source On-State Resistance

: RDs(on) [S]

: RDs(on) [S]

10

100

Pulsed

## l Electrical characteristic curves

10

1

Vos= 2.5V

b=200mA

: VGs= 4.5V

Fig.9 Static Drain - Source On - State Resistance vs. Gate Source Voltage

3

2

1

0.1

<!-- image -->

Fig.11 Static Drain - Source On - State Resistance vs. Drain Current (I)

<!-- image -->

3

100

2.5

10

2

1.5

1

1

0.5

0.1

0.01

-50

Ta=125°C

Ta=75°C

Ta=25°C

Ta= -25°C

Fig.10 Static Drain - Source On - State Resistance vs. Junction Temperature

/

<!-- image -->

Fig.12 Static Drain - Source On - State Resistance vs. Drain Current (II)

<!-- image -->

<!-- image -->

VGs = 4.5V

Pulsed

Pulsed

VGs = 4.5V

ROHM

SEMICONDUCTOR

Static Drain - Source On-State Resistance

Static Drain - Source On-State Resistance

: RDs(on) [S]

: RDs(on) [S]

100

100

Pulsed

- 1/

Ta=125°C

Pulsed

## l Electrical characteristic curves

10

10

1

Ta= -25°C

Ta=-25°C

Fig.13 Static Drain - Source On - State Resistance vs. Drain Current (lII)

0.1

<!-- image -->

0.1

Fig.15 Static Drain - Source On - State Resistance vs. Drain Current (V)

<!-- image -->

100

100

10

10

1

1

0.1 0.01 0.1 0.01

Ta=75°C

Ta=25°C

Ta= -25°C

Fig.14 Static Drain - Source On - State Resistance vs. Drain Current (IV)

Ta=75°C

Ta=25°C

<!-- image -->

Fig.16 Static Drain - Source On - State Resistance vs. Drain Current (VI)

<!-- image -->

<!-- image -->

VGs= 1.2V

Pulsed

Vos= 1.8V

Pulsed

ROHM

1000

SEMICONDUCTOR

Capacitance : C [pF]

f=1MHz

Pulsed

## l Electrical characteristic curves

10

Fig.17 Typical Capacitance vs. Drain - Source Voltage

0.1

1

Source Current : Is [A]

0.01

0.1

Ta=75°C

<!-- image -->

Fig.19 Source Current vs. Source Drain Voltage

<!-- image -->

Coss

Switching Time : t [ns]

1000

100

10

1

0.01

Takoff)

VDD=30V

VGs=4.5V

RG=100

Pulsed

Fig.18 Switching Characteristics

L, ta(on)

0.1

Drain Current : I [A]

<!-- image -->

tr

1

ROHM

SEMICONDUCTOR

Vos

O VDS

Pulse width

VGs

90% 50%

RL

10%

D.U.T.

/ 10%

## l Measurement circuits

taron).

Talot).

Fig. 1-1 SWITCHING TIME MEASUREMENT CIRCUIT

<!-- image -->

## l Notice

This product might cause chip aging and breakdown under the large electrified environment. Please consider to design ESD protection circuit.

<!-- image -->

)

Fig. 1-2 SWITCHING WAVEFORMS

<!-- image -->

Dimensions

ROHM

SEMICONDUCTOR

SC-88

## l Dimensions

D

Le.

-

<!-- image -->

A1

A

A3

00

E

e

HE

L1

Lp

Q

x

DIM

b2

e1

11

0.00

0.80

0.15

0.25

0.10

1.00

0.30

0.031 0.000 0.010 0.039 0.004

0.012

| 0.10 1.90   | 0.20 0.004   | 0.20 0.004   | 0003   | 0003   |
|-------------|--------------|--------------|--------|--------|
| 0.10 1.90   | 2.10         | 0.075        |        |        |
| 1.15        | 1.35         | 0.045        | 0.053  |        |
|             | 0.65         |              | 0.026  |        |
| 2.00        | 2.20 0.079   | 2.20 0.079   | 0.087  | 0.087  |
| 0.10        | 0.40         | 0.004        | 0.016  |        |
| 0.25        | 0.55         |              | 0.022  |        |
| 0.10        | 0.30         |              | 0.012  |        |
|             | 0.10         |              | 0.004  |        |
|             | 0.10         | 0.10         |        |        |
|             | MILIMETERS   |              | INCHES |        |
| MIN         | MAX          | MIN          | MAX    |        |
| -           | 0.40         |              | 0.016  |        |
|             | 1.55         |              | 0.061  |        |
| -           | - 0.65       |              | 0.026  |        |

Dimension in mm/inches

<!-- image -->

0.006

## Precaution on using ROHM Products

1. Our Products are designed and manufactured for application in ordinary electronic equipments (such as AV equipment, OA  equipment,  telecommunication  equipment,  home  electronic  appliances,  amusement  equipment,  etc.).    If  you intend to use our Products in devices requiring extremely high reliability (such as medical equipment (Note 1) , transport equipment, traffic equipment, aircraft/spacecraft, nuclear power controllers, fuel controllers, car equipment including car accessories,  safety  devices,  etc.)  and  whose  malfunction  or  failure  may  cause  loss  of  human  life,  bodily  injury  or serious damage to property ('Specific Applications'), please consult with the ROHM sales representative in advance. Unless otherwise agreed in writing by ROHM in advance, ROHM shall not be in any way responsible or liable for any damages, expenses or losses incurred by you or third parties arising from the use of any ROHM's Products for Specific Applications.
2.    ROHM  designs  and  manufactures  its  Products  subject  to  strict  quality  control  system.  However,  semiconductor products can fail or malfunction at a certain rate. Please be sure to implement, at your own responsibilities, adequate safety measures including but not limited to fail-safe design against the physical injury, damage to any property, which a failure or malfunction of our Products may cause. The following are examples of safety measures:
3. [a] Installation of protection circuits or other protective devices to improve system safety
4. [b] Installation of redundant circuits to reduce the impact of single or multiple circuit failure
3. Our  Products  are  designed  and  manufactured  for  use  under  standard  conditions  and  not  under  any  special  or extraordinary  environments  or  conditions,  as  exemplified  below.  Accordingly,  ROHM  shall  not  be  in  any  way responsible or liable for any damages, expenses or losses arising from the use of any ROHM's  Products under any special  or  extraordinary  environments  or  conditions.    If  you  intend  to  use  our  Products  under  any  special  or extraordinary  environments  or  conditions  (as  exemplified  below),  your  independent  verification  and  confirmation  of product performance, reliability, etc, prior to use, must be necessary:
6. [a] Use of our Products in any types of liquid, including water, oils, chemicals, and organic solvents
7. [b] Use of our Products outdoors or in places where the Products are exposed to direct sunlight or dust
8. [c] Use of our Products in places where the Products are exposed to sea wind or corrosive gases, including Cl2, H2S, NH3, SO2, and NO2
9. [d] Use of our Products in places where the Products are exposed to static electricity or electromagnetic waves
10. [e] Use of our Products in proximity to heat-producing components, plastic cords, or other flammable items
11. [f] Sealing or coating our Products with resin or other coating materials
12. [g] Use of our Products without cleaning residue of flux (even if you use no-clean type fluxes, cleaning residue of flux is recommended); or Washing our Products by using water or water-soluble cleaning agents for cleaning residue after soldering
13. [h] Use of the Products in places subject to dew condensation
4. The Products are not subject to radiation-proof design.
5. Please verify and confirm characteristics of the final or mounted products in using the Products.
6.    In particular, if a transient load (a large amount of load applied in a short period of time, such as pulse. is applied, confirmation of performance characteristics after on-board mounting is strongly recommended. Avoid applying power exceeding normal rated power; exceeding the power rating under steady-state loading condition may negatively affect product performance and reliability.
7.    De-rate Power Dissipation depending on ambient temperature. When used in sealed area, confirm that it is the use in the range that does not exceed the maximum junction temperature.
8.    Confirm that operation temperature is within the specified range described in the product specification.
9.    ROHM shall not be in any way responsible or liable for failure induced under deviant condition from what is defined in this document.

(Note1) Medical Equipment Classification of the Specific Applications

| JAPAN   | USA     | EU        | CHINA   |
|---------|---------|-----------|---------|
| CLASS Ⅲ | CLASS Ⅲ | CLASS Ⅱ b | CLASS Ⅲ |
| CLASS Ⅳ | CLASS Ⅲ | CLASS Ⅲ   | CLASS Ⅲ |

## Precaution for Mounting / Circuit board design

1. When a highly active halogenous (chlorine, bromine, etc.) flux is used, the residue of flux may negatively affect product performance and reliability.
2.    In principle, the reflow soldering method must be used on a surface-mount products, the flow soldering method must be used on a through hole mount products. If the flow soldering method is preferred on a surface-mount products, please consult with the ROHM representative in advance.

For details, please refer to ROHM Mounting specification

## Notice

## Precautions Regarding Application Examples and External Circuits

1. If change is made to the constant of an external circuit, please allow a sufficient margin considering variations of the characteristics  of  the  Products  and  external  components,  including  transient  characteristics,  as  well  as  static characteristics.
2. You agree that application notes, reference designs, and associated data and information contained in this document are  presented  only  as  guidance  for  Products  use.    Therefore,  in  case  you  use  such  information,  you  are  solely responsible for it and you must exercise your own independent verification and judgment in the use of such information contained in this document.    ROHM shall not be in any way responsible or liable for any damages, expenses or losses incurred by you or third parties arising from the use of such information.

## Precaution for Electrostatic

This Product is electrostatic sensitive product, which may be damaged due to electrostatic discharge. Please take proper caution  in  your  manufacturing  process  and  storage  so  that  voltage  exceeding  the  Products  maximum  rating  will  not  be applied to Products. Please take special care under dry condition (e.g. Grounding of human body / equipment / solder iron, isolation from charged objects, setting of Ionizer, friction prevention and temperature / humidity control).

## Precaution for Storage / Transportation

1. Product performance and soldered connections may deteriorate if the Products are stored in the places where:
2. [a] the Products are exposed to sea winds or corrosive gases, including Cl2, H2S, NH3, SO2, and NO2
3. [b] the temperature or humidity exceeds those recommended by ROHM
4. [c] the Products are exposed to direct sunshine or condensation
5. [d] the Products are exposed to high Electrostatic
2. Even under ROHM recommended storage condition, solderability of products out of recommended storage time period may be degraded. It is strongly recommended to confirm solderability before using Products of which storage time is exceeding the recommended storage time period.
3.    Store / transport cartons in the correct direction, which is indicated on a carton  with a symbol. Otherwise bent leads may occur due to excessive stress applied when dropping of a carton.
4.    Use Products within the specified time after opening a humidity barrier bag. Baking is required before using Products of which storage time is exceeding the recommended storage time period.

## Precaution for Product Label

A two-dimensional barcode printed on ROHM Products label is for ROHM's internal use only.

## Precaution for Disposition

When disposing Products please dispose them properly using an authorized industry waste company.

## Precaution for Foreign Exchange and Foreign Trade act

Since concerned goods might be fallen under listed items of export control prescribed by Foreign exchange and Foreign trade act, please consult with ROHM in case of export.

## Precaution Regarding Intellectual Property Rights

1. All  information and data including but not limited to application example contained in this document is for reference only. ROHM does not warrant that foregoing information or data will not infringe any intellectual property rights or any other rights of any third party regarding such information or data.
2. ROHM shall  not  have  any  obligations  where  the  claims,  actions  or  demands  arising  from  the  combination  of  the Products with other articles such as components, circuits, systems or external equipment (including software).
3. No license, expressly or implied, is granted hereby under any intellectual property rights or other rights of ROHM or any third parties with respect to the Products or the information contained in this document. Provided, however, that ROHM will not assert its intellectual property rights or other rights against you or your customers to the extent  necessary to manufacture or sell products containing the Products, subject to the terms and conditions herein.

## Other Precaution

1. This document may not be reprinted or reproduced, in whole or in part, without prior written consent of ROHM.
2. The Products may not be disassembled, converted, modified, reproduced or otherwise changed without prior written consent of ROHM.
3. In no event shall you use in any way whatsoever the Products and the related technical information contained in the Products or this document for any military purposes, including but not limited to, the development of mass-destruction weapons.
4. The proper names of companies or products described in this document are trademarks or registered trademarks of ROHM, its affiliated companies or third parties.