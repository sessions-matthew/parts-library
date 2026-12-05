<!-- image -->

## General Description

SY8089A1  is  a  high  efficiency  1.5MHz  synchronous step down DC/DC regulator capable of delivering up to 2A  output  current.  It  can  operate  over  a  wide  input voltage  range  from  2.5V  to  5.5V  and  integrate  main switch  and  synchronous  switch  with  very  low  R DS(ON) to minimize the conduction loss.

The  low  output  voltage  ripple, the small external inductor  and  the  capacitor  sizes  are  achieved  with 1.5MHz switching frequency.

## Ordering Information

<!-- image -->

| Ordering Number   | Package type   | Note   |
|-------------------|----------------|--------|
| SY8089A1AAC       | SOT23-5        | --     |

## Typical Applications

Figure1. Schematic Diagram

<!-- image -->

## Inductor and COUT Selection Table

Note: ' ☆ ' means recommended for most applications.

|               | L [µ H]   | V [V]   | V [V]   | V [V]   | V [V]   |
|---------------|-----------|---------|---------|---------|---------|
|               | L [µ H]   |         | 10      | 22      | 2× 22   |
| 1.2/ 1.8 /3.3 | 0.47      |         | √       | √       | √       |
| 1.2/ 1.8 /3.3 | 1.0       |         | ☆       | √       | √       |
| 1.2/ 1.8 /3.3 | 2.2       |         |         | √       | √       |

## Application Note: SY8089A1

High Efficiency, 1.5MHz, 2A

Synchronous Step Down Regulator

Advanced Design Specification

## Features

-  2.5V to 5.5V Input Voltage Range
-  50μA Low Quiescent Current
-  Low RDS(ON) for Internal Switches (Top/Bottom) 130mΩ /85mΩ
-  High Switching Frequency 1.5MHz Minimizes the External Components
-  Internal Soft-start Limits the Inrush Current
-  100% Dropout Operation
-  Hic-cup for Short Circuit Protection
-  Output Auto Discharge Function
-  RoHS Compliant and Halogen Free
-  Compact Package: SOT23-5

## Applications

-  Set Top Box
-  USB Dongle
-  Media Player
-  Smart Phone

Figure2. Efficiency vs. Output Current

<!-- image -->

<!-- image -->

## Pinout (Top View)

<!-- image -->

Top Mark: qH xyz ( device code: qH, x=year code, y=week code, z= lot number code)

| Pin Name   |   Pin Number | Pin Description                                                                                                                                                           |
|------------|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| EN         |            1 | Enable control. Pull high to turn on. Do not leave it floating.                                                                                                           |
| GND        |            2 | Ground pin.                                                                                                                                                               |
| LX         |            3 | Inductor pin. Connect this pin to the switching node of the inductor.                                                                                                     |
| IN         |            4 | Input pin. Decouple this pin to the GND pin with at least a 10µ F ceramic capacitor.                                                                                      |
| FB         |            5 | Output feedback pin. Connect this pin to the center point of the output resistor divider (as shown in Figure 1) to program the output voltage: V OUT =0.6× (1+R H /R L ). |

## Block Diagram

Figure3. Block Diagram

<!-- image -->

<!-- image -->

## Absolute Maximum Ratings (Note 1)

## AN\_SY8089A1

| Supply Input Voltage ---------------------------------------------------------------------------------------------- -0.3V to 6.0V FB, EN Voltage------------------------------------------------------------------------------------------- -0.3V to V IN +0.6V LX Voltage------------------------------------------------------------------------------------------------------- -0.3V (*1) to 6.0V (*2)   |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Recommended Operating Conditions (Note 3)                                                                                                                                                                                                                                                                                                                                                                   |
| Temperature Range -------------------------------------------------------------------------------------- -65° C to 150° C LX Voltage Tested Down to -3V<40ns LX Voltage Tested Up to +7V<40ns                                                                                                                                                                                                               |
| Power Dissipation, P D @ T A = 25° C -------------------------------------------------------------------------------0.83W                                                                                                                                                                                                                                                                                   |
| Package Thermal Resistance (Note 2)                                                                                                                                                                                                                                                                                                                                                                         |
| θ JA ------------------------------------------------------------------------ ------------------------------120° C/W                                                                                                                                                                                                                                                                                        |
| θ JC ----------------------------------------------------------------------------------------------- --------------20° C/W                                                                                                                                                                                                                                                                                  |
| Junction Temperature Range ------------------------------------------------------------------------------------- -40 o C to 150° C                                                                                                                                                                                                                                                                          |
| Lead Temperature (Soldering, 10 sec.) ------------------------------------------------------------------------------------ 260° C                                                                                                                                                                                                                                                                           |
| Storage (*1)                                                                                                                                                                                                                                                                                                                                                                                                |
| (*2)                                                                                                                                                                                                                                                                                                                                                                                                        |
| Supply Input Voltage ------------------------------------------------------------------------------------------------- 2.5V to 5.5V                                                                                                                                                                                                                                                                         |
| Temperature Range ------------------------------------------------------------------------------------- -40° C to 125°                                                                                                                                                                                                                                                                                      |
| Junction                                                                                                                                                                                                                                                                                                                                                                                                    |
| C                                                                                                                                                                                                                                                                                                                                                                                                           |
| Temperature Range --------------------------------------------------------------------------------------- -40° C to 85° C                                                                                                                                                                                                                                                                                   |
| Ambient                                                                                                                                                                                                                                                                                                                                                                                                     |

<!-- image -->

## Electrical Characteristics

(VIN = 5V, VOUT = 1.8V, L = 1.0μH, COUT = 10μF, TA = 25° C, unless otherwise specified)

| Parameter                    | Symbol    | Test Conditions                    | Min   | Typ   | Max   | Unit   |
|------------------------------|-----------|------------------------------------|-------|-------|-------|--------|
| Input Voltage Range          | V IN      |                                    | 2.5   |       | 5.5   | V      |
| Input UVLO Threshold         | V UVLO    |                                    |       |       | 2.5   | V      |
| Input UVLO Hysteresis        | V HYS     |                                    |       | 150   |       | mV     |
| Quiescent Current            | I Q       | V FB =V REF ×105%                  |       | 50    | 70    | µA     |
| Shutdown Current             | I SHDN    | V EN =0V                           |       | 0.1   | 1     | µA     |
| Feedback Reference Voltage   | V REF     | I OUT =0.5A, CCM                   | 591   | 600   | 609   | mV     |
| LX Node Discharge Resistance | R DIS     |                                    |       | 50    |       | Ω      |
| Top FET R ON                 | R DS(ON)1 |                                    |       | 130   |       | mΩ     |
| Bottom FET R ON              | R DS(ON)2 |                                    |       | 85    |       | mΩ     |
| EN Input Voltage High        | V EN,H    |                                    | 1.2   |       |       | V      |
| EN Input Voltage Low         | V EN,L    |                                    |       |       | 0.4   | V      |
| Min On Time                  | t ON,MIN  |                                    |       | 60    |       | ns     |
| Maximum Duty Cycle           | D MAX     |                                    | 100   |       |       | %      |
| Turn On Delay                | t ON,DLY  | from EN high to LX start switching |       | 350   |       | µs     |
| Soft-start Time              | t SS      |                                    |       | 1     |       | ms     |
| Switching Frequency          | f SW      | I OUT =0.5A, CCM                   |       | 1.5   |       | MHz    |
| Top FET Current Limit        | I LMT,TOP |                                    | 3.5   |       |       | A      |
| Thermal Shutdown Temperature | T SD      |                                    |       | 150   |       | ° C    |
| Thermal Shutdown Hysteresis  | T HYS     |                                    |       | 20    |       | ° C    |

Note 1 :  Stresses beyond the 'Absolute Maximum Ratings' may cause permanent damage to the device. These are stress ratings only. Functional operation of the device at these or any other conditions beyond those indicated in the operational  sections  of  the  specification  is  not  implied.  Exposure  to  absolute  maximum  rating  conditions  for extended periods may affect device reliability.

Note 2 : Ѳ JA of SY8089A1 is measured in the natural convection at TA = 25 o C on a 2OZ two-layer Silergy evaluation board. Pin 3 is the case position for Ѳ JC measurement.

Note 3: The device is not guaranteed to function outside its operating conditions.

(VIN=5.OV,

, VOuT=1.OV,

2V/div

AVout

50mV/div

VEN

VOUT

1V/div

SILERGY

VLx

VLx

2.0V/div

2V/div

, louT=2A)

VEN 2V/div

Vout: 1V/div

VLx

2V/div

<!-- image -->

2A/div

## Typical Performance Characteristics

<!-- image -->

SILERGY

VU I

2V/div

50mV/div

50mV/div

2V/div

1A/div

1A/div

Load Transient (VIN=5.0V, VOUT=1.8V,IOUT=0~1A)

<!-- image -->

Time (100 μ s/div)

<!-- image -->

Short Circuit Protection (VIN=5.0V,VOUT=1.8V, IOUT=0~Short)

<!-- image -->

## AN\_SY8089A1

Load Transient (VIN=5.0V, VOUT=1.8V,IOUT=0.2~2A)

<!-- image -->

Time (100 μ s/div)

<!-- image -->

<!-- image -->

## Operation

SY8089A1 is a high efficiency 1.5MHz synchronous step down DC/DC regulator capable of delivering up to 2A output current. It can operate over a wide input voltage range from 2.5V to 5.5V and integrate main switch and synchronous switch with very low RDS(ON) to minimize the conduction loss.

The  low  output  voltage  ripple,  the  small  external inductor  and  the  capacitor  sizes  are  achieved  with 1.5MHz switching frequency.

## Applications Information

Because  of  the  high  integration  in  SY8089A1,  the application circuit based on this regulator IC is rather simple.  Only  input  capacitor  C IN ,  output  capacitor COUT,  output  inductor  L  and  feedback  resistors  (R H and RL) need to be selected for the targeted applications specifications.

## Feedback Resistor Dividers RH and RL

Choose  RH  and  RL  to  program  the  proper  output voltage.  To  minimize  the  power  consumption  under light  loads,  it  is  desirable  to  choose  large  resistance values  for  both  R H  and  R L .  A  value  of  between  10k and 200k is highly recommended for RL. If RL=100k is chosen, then RH can be calculated to be:

<!-- formula-not-decoded -->

## Input Capacitor CIN

A typical X5R or better grade ceramic capacitor with 6.3V  rating  and  greater  than  10µ F  capacitance  is recommended.  This  ceramic  capacitor  need  to  be placed  really  close  to  the  IN  and  GND  pins  to minimize the potential noise problem. Care should be taken  to  minimize the loop area formed by CIN, and IN/GND pins.

## Output Capacitor COUT

The output capacitor is selected to handle the output ripple  noise  requirements.  Both  steady  state  ripple and transient requirements must be taken into consideration  when  selecting  this  capacitor.  For  the best  performance,  it  is  recommended  to  use  X5R  or better  grade  ceramic  capacitor  with  10V  rating  and greater than 10µ F capacitance.

## Output Inductor L

There  are  several  considerations  in  choosing  this inductor.

- 1) Choose  the  inductance  to  provide  the  desired ripple current. It is suggested to choose the ripple current to be about 40% of the maximum output current. The inductance is calculated as:

<!-- formula-not-decoded -->

Where FSW is the switching frequency and IOUT,MAX is the maximum load current.

The  SY8089A1  regulator  IC  is  quite  tolerant  of different  ripple  current  amplitude.  Consequently, the final  choice  of  inductance  can  be  slightly  off  the calculation value  without significantly impacting the performance.

- 2) The saturation current rating of the inductor must be  selected  to  be  greater  than  the  peak  inductor current under full load conditions.

<!-- formula-not-decoded -->

- 3) The DCR of the inductor and the core loss at the switching  frequency  must  be  low  enough  to achieve  the  desired  efficiency  requirement.  It  is desirable to choose an inductor with DCR&lt;30mΩ to achieve a good overall efficiency.

## Load Transient Considerations

The SY8089A1 integrates the compensation components to achieve good stability and fast transient  responses.  In  some  application,  adding  a ceramic  capacitor  (feed-forward  capacitor,  C ff ) in parallel  with  RH  may  further  speed  up  the  load transient  responses  and  is  thus  recommended  for applications with large load transient step requirements. Typically ， for 1.2V/1.8V/3.3V output, the RH, RL, C ff is recommended as below:

## Table1. Recommended Component Selection

| V OUT   | R H    | R L    | C ff   |
|---------|--------|--------|--------|
| 1.2V    | 49.9kΩ | 49.9kΩ | 22pF   |
| 1.8V    | 100kΩ  | 49.9kΩ | 22pF   |
| 3.3V    | 100kΩ  | 22.1kΩ | 22pF   |

## OCP and SCP Protection Method

With load current increasing, as soon as the high side FET  current  gets higher  than  peak  current limit threshold, the high side FET will turn off. If the load current continues to increase, the output voltage will drop. When the output voltage falls below 50% of the

<!-- image -->

regulation level, the output UVP will be detected and SY8089A1  will  operate  in  hip-cup  mode.  The  hipcup  frequency  is  190Hz,  the  hip-cup  duty  cycle  is 50%. If the hard short is removed, the IC will return to normal operation.

## Layout Design

The layout design of SY8089A1 regulator is relatively simple. For the best efficiency and minimum noise problems, we should place the following components close to the IC: CIN, L, RH and RL.

- 1) It is desirable to maximize the PCB copper area connecting  to  GND  pin  to  achieve  the  best thermal  and  noise  performance.    If  the  board space allowed, a ground plane is highly desirable.

## AN\_SY8089A1

- 2) CIN must be close to Pins IN and GND. The loop area formed by CIN and GND must be minimized.
- 3) The  PCB  copper  area  associated  with  LX  pin must be minimized to avoid the potential noise problem.
- 4) The  components  RH  and  RL,  and  the  trace connecting to the FB pin must NOT be adjacent to  the  LX  net  on  the  PCB  layout  to  avoid  the noise problem.
- 5) If  the  system  chip  interfacing  with  the  EN  pin has  a  high  impedance  state  at  shutdown  mode and the IN pin is connected directly to a power source such as a Li-Ion battery, it is desirable to add a pull down 1MΩ resistor between the EN and GND pins to prevent the noise from falsely turning  on  the  regulator  at  shutdown  mode.

Figure4. PCB Layout Suggestion

<!-- image -->

1.10-1.30

SILERGY

0.01-0.10

2.40

2.70-3.00

- 1.90

2.80-3.10

0.30-0.50 —|

<!-- image -->

-| 0.95(Typ.)

## SOT23-5 Package Outline &amp; PCB layout

F 0.10-0.15

<!-- image -->

0.95

Notes:

All dimension in millimeter and exclude mold flash &amp; metal burr.

1.65/1.85

SILERGY

18.3

Powered by TCPDF (www.tcpdf.org)

-3.9/4.1 -

<!-- image -->

## 1. Taping orientation

## SOT23-5

<!-- image -->

## 2. Carrier Tape &amp; Reel specification for packages

<!-- image -->

| Package type   |   Tape width (mm) |   Pocket pitch(mm) | Reel size (Inch)   |   Trailer length(mm) |   Leader length (mm) |   Qty per reel |
|----------------|-------------------|--------------------|--------------------|----------------------|----------------------|----------------|
| SOT23-5        |                 8 |                  4 | 7"                 |                  280 |                  160 |           3000 |

## 3. Others:  NA

1.45/1,55

2.97/3.37-

## Taping &amp; Reel Specification

1.20/1,80-