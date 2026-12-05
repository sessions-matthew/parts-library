<!-- image -->

Version:  1.0

Issued Date: 2025/07/21

## Approval Sheet

( 產品承認書 )

產品名稱 (Product)

Low-Power Wi-Fi Module

解決方案 (Solution)

Nordic nRF7002 QFN Package

產品型號

(Model No.)

AN7002Q (Chip Antenna)

產品料號 (Part No.)

see 3.3 Order code

T.U.

0.4.

4.3.1. General characteristics

3.2.1. Tray Packaging

4.3.2. Electric current consumption

## Index

4.3.6. Transmitter power variation over temperature

17

14

1 г

18

19

19

19

20

| 1. Overall introduction ......................................................................................................   | 1. Overall introduction ......................................................................................................   | 1. Overall introduction ......................................................................................................   | 5                                                                                               |
|----------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|
|                                                                                                                                  | 1.1.                                                                                                                             | Features ...............................................................................................................         | 5                                                                                               |
|                                                                                                                                  | 1.2.                                                                                                                             | Application ............................................................................................................         | 6                                                                                               |
|                                                                                                                                  | 1.3.                                                                                                                             | General parameters ..............................................................................................                | 6                                                                                               |
|                                                                                                                                  | Product dimension ........................................................................................................ 7     | Product dimension ........................................................................................................ 7     |                                                                                                 |
| 2.                                                                                                                               | 2.1.                                                                                                                             | PCB dimensions & pin indication ..........................................................................                       | 7                                                                                               |
|                                                                                                                                  | 2.2.                                                                                                                             | Recommended layout of solder pad                                                                                                 | ..................................................................... 8                         |
|                                                                                                                                  | 2.3.                                                                                                                             | RF layout suggestion (AKA, antenna keep-out                                                                                      | area) ......................................... 10                                              |
|                                                                                                                                  | 2.4.                                                                                                                             | Footprint & design guide .....................................................................................                   | 12                                                                                              |
|                                                                                                                                  | 2.5.                                                                                                                             | Pin assignment ...................................................................................................               | 12                                                                                              |
| 3.                                                                                                                               | Shipment packaging information ............................................................................... 13                | Shipment packaging information ............................................................................... 13                |                                                                                                 |
|                                                                                                                                  | 3.1.                                                                                                                             | Marking on metal shield ......................................................................................                   | 14                                                                                              |
|                                                                                                                                  | 3.2.                                                                                                                             | Packaging Info ....................................................................................................              | 14                                                                                              |
|                                                                                                                                  | 3.3.                                                                                                                             | Order code ..........................................................................................................            | 15                                                                                              |
| 4.                                                                                                                               |                                                                                                                                  |                                                                                                                                  |                                                                                                 |
|                                                                                                                                  |                                                                                                                                  | Specification ................................................................................................................   | 16                                                                                              |
|                                                                                                                                  | 4.1.                                                                                                                             | Absolute maximum ratings .................................................................................                       | 16                                                                                              |
|                                                                                                                                  | 4.2.                                                                                                                             | Recommended operating conditions Electrical specifications                                                                       | .................................................................. 17 17                        |
|                                                                                                                                  | 4.3.                                                                                                                             | .......................................................................................                                          |                                                                                                 |
| 5.                                                                                                                               | Block diagram ..............................................................................................................     | Block diagram ..............................................................................................................     | 21                                                                                              |
| 6.                                                                                                                               | Host connection ..........................................................................................................       | Host connection ..........................................................................................................       | 22                                                                                              |
| 7.                                                                                                                               | Power and clock management ...................................................................................                   | Power and clock management ...................................................................................                   | 23                                                                                              |
|                                                                                                                                  | 7.1.                                                                                                                             | Power states .......................................................................................................             | 23                                                                                              |
|                                                                                                                                  | 7.2. 7.3.                                                                                                                        | Power state operation Clock accuracy considerations ...........................................................................  | ......................................................................................... 24 25 |
| 8.                                                                                                                               | Coexistence .................................................................................................................    | Coexistence .................................................................................................................    | 26                                                                                              |
|                                                                                                                                  | 8.1. Bluetooth LE/IEEE 802.15.4 timing ....................................................................                      | 8.1. Bluetooth LE/IEEE 802.15.4 timing ....................................................................                      | 28                                                                                              |

IT.U.

1T.L•

vapall

14.1.1. FCC - 2.4GHz band .

14.2.1. CE - 2.4GHz band.....

14.3.1. Japan - 2.4GHz band

15.1.1. FCC Maximum SAR (1g) Values Summary

14.1.2. FCC - 5GHz band

14.2.2. CE - 5GHz band

14.3.2. Japan - 5GHz band vU

71

58

63

67

59

64

68

66

68

| 9.   | OTP memory programming ........................................................................................                  | OTP memory programming ........................................................................................                  | 31                                                                                           |
|------|----------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| 10.  | FICR - factory information configuration registers ..................................................                            | FICR - factory information configuration registers ..................................................                            | 33                                                                                           |
| 11.  | Antenna ........................................................................................................................ | Antenna ........................................................................................................................ | 34                                                                                           |
| 12.  | Reference circuit .........................................................................................................      | Reference circuit .........................................................................................................      | 35                                                                                           |
| 13.  | Certification .................................................................................................................  | Certification .................................................................................................................  | 36                                                                                           |
|      | 13.1.                                                                                                                            | Wi-Fi alliance certification ...................................................................................                 | 36                                                                                           |
|      | 13.2.                                                                                                                            | FCC certificate (USA)                                                                                                            | ......................................................................................... 37 |
|      | 13.3.                                                                                                                            | TELEC certificate (Japan) ...................................................................................                    | 41                                                                                           |
|      | 13.4.                                                                                                                            | NCC certificate (Taiwan) .....................................................................................                   | 42                                                                                           |
|      | 13.5.                                                                                                                            | CE (EU) & RCM (Australia & New Zealand) test report ......................................                                       | 43                                                                                           |
|      | 13.6.                                                                                                                            | IC certificate (Canada) ........................................................................................                 | 52                                                                                           |
|      | 13.7.                                                                                                                            | SRRC certificate (China)                                                                                                         | .................................................................................... 53      |
|      | 13.8.                                                                                                                            | KC certificate (South Korea)                                                                                                     | ............................................................................... 54           |
|      | 13.9.                                                                                                                            | RoHS & REACH report .......................................................................................                      | 55                                                                                           |
|      | 13.10.                                                                                                                           | End-Product label ...............................................................................................                | 55                                                                                           |
|      | 13.11. FCC (USA) .........................................................................................................       | 13.11. FCC (USA) .........................................................................................................       | 55                                                                                           |
|      | 13.12. TELEC (Japan) ...................................................................................................         | 13.12. TELEC (Japan) ...................................................................................................         | 55                                                                                           |
|      | 13.13.NCC (Taiwan) .....................................................................................................         | 13.13.NCC (Taiwan) .....................................................................................................         | 56                                                                                           |
|      | 13.14. IC (Canada) ........................................................................................................      | 13.14. IC (Canada) ........................................................................................................      | 56                                                                                           |
|      | 13.15.UKCAand EU Declarations of Conformity ..........................................................                           | 13.15.UKCAand EU Declarations of Conformity ..........................................................                           | 57                                                                                           |
|      | 13.16. Wi-Fi ................................................................................................................... | 13.16. Wi-Fi ................................................................................................................... | 57                                                                                           |
| 14.  | Certification Power table ............................................................................................           | Certification Power table ............................................................................................           | 58                                                                                           |
|      | 14.1. FCC / IC / NCC ...................................................................................................         | 14.1. FCC / IC / NCC ...................................................................................................         | 58                                                                                           |
|      | 14.2. CE (EU) and RCM ..............................................................................................             | 14.2. CE (EU) and RCM ..............................................................................................             | 63                                                                                           |
|      | 14.3. Japan ..................................................................................................................   | 14.3. Japan ..................................................................................................................   | 67                                                                                           |
|      | 14.4. Korea (KC) ..........................................................................................................      | 14.4. Korea (KC) ..........................................................................................................      | 68                                                                                           |
|      | 15. Module SAR ................................................................................................................. | 15. Module SAR ................................................................................................................. | 71                                                                                           |
|      | 15.1. FCC - AN7002Q and AN7002Q-P ......................................................................                         | 15.1. FCC - AN7002Q and AN7002Q-P ......................................................................                         | 71                                                                                           |

| 15.2.                                                                                                                                | CE - AN7002Q and AN7002Q-P ........................................................................                                  |   72 |
|--------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|------|
| 17.                                                                                                                                  | Useful links ..................................................................................................................      |   74 |
| Full list of Raytac's Wi-Fi modules ....................................................................................             | Full list of Raytac's Wi-Fi modules ....................................................................................             |   75 |
| Full list of Raytac's Bluetooth modules ............................................................................                 | Full list of Raytac's Bluetooth modules ............................................................................                 |   76 |
| Release note ....................................................................................................................... | Release note ....................................................................................................................... |   81 |

## 1. Overall introduction

Raytac's AN7002Q family consists of low-power Wi-Fi 6 modules based on Nordic's nRF7002 companion solution, supporting dual-band at 2.4 GHz and 5 GHz. The antenna port is single-ended 50 Ω, supporting 20 MHz channel bandwidth, 1x1 Single-Input SingleOutput (SISO) operation, and a PHY data rate of 86 Mbps (MCS7).

The AN7002Q family is designed to interface with a System on Chip (SoC), Microprocessor Unit (MPU), or Microcontroller Unit (MCU). These modules are fully compatible with IEEE 802.11ax (Wi-Fi 6), as well as legacy standards including IEEE 802.11 a/b/g/n/ac.

Optimized for IoT applications, the AN7002Q modules are ideal for integrating modern Wi-Fi 6 functionality to platforms based on Bluetooth® Low Energy, Thread®, Zigbee®, or Matter. especially when used alongside Raytac's MDBT53 family modules. Communication with the host SoC or MCU is achieved via Serial Peripheral Interface (SPI) or Quad SPI (QSPI), with optional encryption.

The AN7002Q modules have a highly configurable coexistence hardware to help mitigate interference between WLAN and Bluetooth LE/IEEE 802.15.4 devices (Thread, Zigbee). The coexistence hardware enables flexible output signals that support through a dedicated 3-wire or 4-wire coexistence interface. The modules support multiple operating modes, including Station and Wi-Fi Direct. They also support Software-Enabled Access Point (Soft AP) functionality (Wi-Fi 4 only), as well as concurrent Station + Soft AP or Wi-Fi Direct + Station operation.

## 1.1. Features

1. Wi-Fi® 6 companion IC with integrated RF.
2. Supports IEEE 802.11 ax and earlier standards (IEEE 802.11 a/b/g/n/ac).
3. Supports Target Wake Time (TWT), Orthogonal Frequency Division Multiple Access (OFDMA), Basic Service Set (BSS) Coloring.
4. Supports Wi-Fi CERTIFIED 6™, Wi-Fi CERTIFIED™, Wi-Fi Enhanced Open™.
5. Supports WPA3™, WPA2™, WPA™ (Personal and Enterprise), Protected Management Frames.
6. Supports WMM®, WMM - Power Save, Wi-Fi Agile Multiband™, Wi-Fi Direct®
7. Dual-band operation at 2.4 GHz and 5 GHz with 1x1 Single -Input-Sigle-Output (SISO).
8. 3-wire or 4-wire coexistence interface and compatible with Raytac MDBT53 series module.

## 1.2. Application

- ‧ Internet of Things (IoT)
- ‧ Smart Home application
- ‧ Gateways and Border Routers
- ‧ Industrial IoT sensors and controllers
- ‧ Sports and Fitness sensor and monitor devices
- ‧ Wireless payment enabled devices
- ‧ Health monitor devices
- ‧ Wi-Fi positioning based on SSID scanning

## 1.3. General parameters

| Model name            | AN7002Q-P                 | AN7002Q-P                                                                                                     | AN7002Q                                                                                                       | AN7002Q-U                                                                                                     |
|-----------------------|---------------------------|---------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|
| Dimension (L x WxH)   | 17.1 x 10.8 x 2.1mm 17.1  | 17.1 x 10.8 x 2.1mm 17.1                                                                                      | x 10.8 x 2.1mm                                                                                                | 16.4 x 10.8 x 2.1mm                                                                                           |
| Weight (g)            | 0.78 (±0.02g)             | 0.78 (±0.02g)                                                                                                 | 0.79 (±0.02g)                                                                                                 | 0.85 (±0.02g)                                                                                                 |
| Interface             | SPI / QSPI                | SPI / QSPI                                                                                                    | SPI / QSPI                                                                                                    | SPI / QSPI                                                                                                    |
| Supply voltage        | 2.9V to 4.5V              | 2.9V to 4.5V                                                                                                  | 2.9V to 4.5V                                                                                                  | 2.9V to 4.5V                                                                                                  |
| Operating temperature | -40 to +85°C              | -40 to +85°C                                                                                                  | -40 to +85°C                                                                                                  | -40 to +85°C                                                                                                  |
| Support antenna       | 1 x 1 (SISO)              | 1 x 1 (SISO)                                                                                                  | 1 x 1 (SISO)                                                                                                  | 1 x 1 (SISO)                                                                                                  |
| RF channels           | 2.4G                      | Ch1-Ch14*                                                                                                     | Ch1-Ch14*                                                                                                     | Ch1-Ch14*                                                                                                     |
| RF channels           | 5G                        | Ch36/40/44/48/52/56/60/64 Ch100/104/108/112/116/120/124/128/132/136/140/144 Ch149/153/157/161/165/169/173/177 | Ch36/40/44/48/52/56/60/64 Ch100/104/108/112/116/120/124/128/132/136/140/144 Ch149/153/157/161/165/169/173/177 | Ch36/40/44/48/52/56/60/64 Ch100/104/108/112/116/120/124/128/132/136/140/144 Ch149/153/157/161/165/169/173/177 |
| IEEE WLAN Standard    | IEEE 802.11 a/b/g/n/ac/ax | IEEE 802.11 a/b/g/n/ac/ax                                                                                     | IEEE 802.11 a/b/g/n/ac/ax                                                                                     | IEEE 802.11 a/b/g/n/ac/ax                                                                                     |

* Channel 14 is only available for use in Japan, and it only supports the IEEE 802.11b standard (DSSS modulation).

- 17,1

GND

GND

GND

GND

GND

VBAT

GND

- 10.8

- 7.55 -

## 2. Product dimension

## 2.1. PCB dimensions &amp; pin indication

## ‧ AN7002Q

Top

Top View

29

30

31]

1

2

<!-- image -->

1.2

4.45

J-

Top View

Top View (Unit: mm)

--L---L---

Top View (Unit: mm)

10,8

8

## 2.2. Recommended layout of solder pad

4.45

## Graphs are all in Top View, Unit in mm.

17.1

<!-- image -->

F

ZZ, Antenna area

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

2.9

17.1 --

12.35 --

11.15 -

10.35 -

1,55-

0.5 --

0-

- 10.2

<!-- image -->

Top View (Unit: mm)

- 10,8

10.8mm

8mm

## 2.3. RF layout suggestion (AKA, antenna keep-out area)

Please ensure that no ground pad overlaps the 'No Ground-Pad Area', as shown in the images below. This is important to maintain antenna performance and to prevent potential short circuits within the module.

You are welcome to send us your design files for review at sales@raytac.com or to your Raytac contact with email subject titled: 'Layout Review - Raytac Model No. - Your company name'.

Ground Area

No Ground Pad Area

Top Layer No Ground Pad

Top View

<!-- image -->

<!-- image -->

<!-- image -->

Please add via holes in GROUND area as many as possible, especially around the four corners.

10.8mm

8mm

<!-- image -->

17.1mm

Ground Area

Top View

No Ground Pad Area

Perpective View

<!-- image -->

## 2.4. Footprint &amp; design guide

Please visit 'Support' page of our website to download. The package includes footprint, 2D/3D drawing, and reflow graph/solder profile.

## 2.5. Pin assignment

| Pin No.                                                                       | Name                | Pin Function            | Description                      |
|-------------------------------------------------------------------------------|---------------------|-------------------------|----------------------------------|
| (1) (2) (4) (5) (6) (7) (8) (10) (11) (24) (25) (26) (27) (28) (29) (30) (31) | GND                 | Power                   | Ground                           |
| (3)                                                                           | VBAT                | Power                   |                                  |
| (9)                                                                           | BUCKEN              | Digital I/O             | PWR IP enable pin                |
| (12)                                                                          | QSPI_CLK            | Digital I/O             | QSIP Clock                       |
| (13)                                                                          | QSPI_SS             | Digital I/O             | QSIP Slave select                |
| (14)                                                                          | QSPI_DATD0          | Digital I/O             | QSIP data                        |
| (15)                                                                          | SPI_MOSI QSPI_DATD1 | Digital I/O             | SIP data                         |
|                                                                               | SPI_MISO QSPI_DATD2 | Digital I/O Digital I/O | QSIP data SIP data               |
| (16)                                                                          |                     | Digital I/O             | QSIP data                        |
| (17)                                                                          | QSPI_DATD3          | Debug                   | QSIP data                        |
| (18)                                                                          | COEX_STATUS0        | Digital I/O             | Coex interface                   |
| (19)                                                                          | COEX_REQ            | Reset                   | Coex interface                   |
| (20)                                                                          |                     |                         | External switch                  |
|                                                                               | COEX_GRANT          | Digital I/O             | Coex interface                   |
| (21)                                                                          | SW_CTRL1            | Digital I/O             | control (4 wire coex interface)  |
| (22)                                                                          | HOST_IRQ            | Digital I/O             | Host processor interrupt request |
| (23)                                                                          | VDDIO               | GND                     | I/O Power level                  |

## 3. Shipment packaging information

Model

AN7002Q-P

AN7002Q

AN7002Q-U

- Unit weight of module:

AN7002Q : 0.78 g ( ± 0.02 g) ; AN7002Q-P : 0.79 g ( ± 0.02 g) ; AN7002Q-U : 0.85 g ( ± 0.02 g) ;

- Packaging type: Anti-static Tray

|                                     | Tray            |
|-------------------------------------|-----------------|
| MPQ (Min. Package Q'ty)             | 88 pcs per tray |
| Carton Contents (per carton)        | 1,760 pcs       |
| Carton Dimension (L) x (W) x (H) cm | 37 x 21 x 13    |
| Gross Weight                        | about 3.2 kgs   |

Antenna

PCB antenna

Chip antenna u.FL Connector

## Photo

<!-- image -->

3.2.1.

Raytac Corporation

FCC ID: SH6AN7002Q

## 3.1. Marking on metal shield

The purple area shown in the image below indicates the location where the Wi-Fi MAC address label will be applied, but only for modules programmed with the MAC address via Raytac's programming service. For modules not using this service, the area will remain blank.

<!-- image -->

## 3.2. Packaging Info

## Tray Packaging

Anti-static tray is specifically designed for mass production. It can be used directly on SMT automatic machine.

<!-- image -->

30

## 3.3. Order code

Each model has two options for packaging. Please use the following part no. when placing orders with us.

Tray packaging MPQ: 88 pcs.

| Model                              | Tray         |
|------------------------------------|--------------|
| AN7002Q-P (without MAC pre-loaded) | WD-500A1-001 |
| AN7002Q-P (with MAC pre-loaded)    | WD-500A1-002 |
| AN7002Q (without MAC pre-loaded)   | WD-500A1-003 |
| AN7002Q (with MAC pre-loaded)      | WD-500A1-004 |
| AN7002Q-U (without MAC pre-loaded) | WD-500A1-005 |
| AN7002Q-U (with MAC pre-loaded)    | WD-500A1-006 |

Supply voltages

VBAT

IOVDD

## 4. Specification

1/0 pin voltage

Any technical spec shall refer to Nordic's official documents as final reference. Contents below are from 'nRF7002 Product Specification v1.2', please click to download full spec.

BUCKEN

Radio

-0.3

VBAT + 0.3

## 4.1. Absolute maximum ratings

RF input level

Environmental QFN package

Storage temperature

Moisture Sensitivity Level (MSL)

ESD Human Body Model (HBM)

ESD Charged Device Model (CDM)

-10

V

dBm

| -40  125  2  750  1000  °C  V  V   |
|------------------------------------|

Min.

Max.

4.5

3.6

Unit

V

V

Symbol

4.3.1. General characteristics

VBAT

Symbol

IOVDD

fOP,2.4GHz

OTPVDD

fOP,5GHz

OTPVDD

TA

fMOD,MIN

fMOD,MAX

fTOL

fSTA,TEMP

ESRxo

Max.

4.5

Note

3.6

1.98

Units

V

V

V

U-NII-1/U-NII-2A sub-bands

Parameter

VDD supply voltage

Parameter

VDD supply voltage for IO pins

Min.

Nom.

Min.

2.9

Max.

Nom.

3.6

Units

## 4.2. Recommended operating conditions

Operating frequencies 5 GHz

| Operating temperature -40 5490       | 25   | 85 U-NII-2C sub-band      |
|--------------------------------------|------|---------------------------|
| 5735                                 |      | U-NII-3/U-NII-4 sub-bands |
| Minimum modulation rate 1DSSS        |      | 2.4 GHz 5 GHz             |
| Maximum modulation rate 6 Mbps MCS7  |      |                           |
| Crystal frequency tolerance at 25°C' | ppm  |                           |

VDD supply voltage for OTP memory (write mode)

Crystal frequency stability over temperature and aging

XO load capacitance

## 4.3. Electrical specifications

SLEEP-ACTIVE

## General characteristics

8

400

6.7

2.5

ppm pF

ohm ms

ms

2.25

13

100

2.75

V

Depends on patch size and interface speed

4.3.2. Electric current consumption

Symbol

'RX, 2.4GHz

IRX 5GHz

I5GHz,DTIM1

15GHz,DTIM3

loFF

ISLEEP

ISCAN

Parameter

Min.

Nom. Max. Units Note

## Electric current consumption

Receive current listen (5 GHz)

mA

56

mA

| Average current consumption (2.4GHz,DTIM=1, beacon                               | 3.47   | mA    |                           |
|----------------------------------------------------------------------------------|--------|-------|---------------------------|
| duration 3.8 ms)                                                                 |        |       |                           |
| Average current consumption (2.4GHz,DTIM=3, beacon                               | 1.12   | mA    |                           |
| duration 3.8 ms) Average current consumption (2.4GHz,DTIM=10, beacon 0.34        |        | mA    |                           |
| duration 3.8 ms) Average current consumption (5GHz,DTIM=1, beacon 1.70           |        | mA    |                           |
| duration 0.7 ms) Average current consumption (5GHz,DTIM=3, beacon 0.56           |        | mA    |                           |
| duration 0.7 ms) Average current consumption (5GHz,DTIM=10, beacon 0.19          |        | mA    |                           |
| duration 0.7 ms) Average current consumption (2.4GHz, TWT, target                | 29.5   | UA    |                           |
| wake interval 1 min)? Average current consumption (2.4GHz, TWT, target 18.4      |        | uA    |                           |
| wake interval 1 hour)? Average current consumption (2.4GHz, TWT, target          | 18.2   | uA    |                           |
| wake interval 1 day)? Average current consumption (5GHz, TWT, target wake        | 28.9   | uA    |                           |
| interval 1 min)? Average current consumption (5GHz, TWT, target wake             | 18.2   | uA    |                           |
| interval 1 hour) Average current consumption (5GHz, TWT, target wake 18.0        |        | UA    |                           |
| interval 1 day)? Shutdown current 1.7                                            |        |       |                           |
| Sleep current (with RTC) Average current consumption during scan operation 15 60 |        | HA mA | The exact current depends |
|                                                                                  |        |       | on the number of          |
|                                                                                  |        |       | Aps detected during scan. |
|                                                                                  |        |       | The value quoted aligns   |

with ~100 APs.

2 Min wake duration 8.192 ms, transmit packet duration 100 μs.

4.3.5. Transmitter characteristics

4.3.3. Receiver characteristics

4.3.4. Transmit current consumption

Symbol

Symbol

Parameter

Min.

Symbol

Parameter

Parameter

## Receiver characteristics PSENS, 2.4GHz, 1DSSS ITX, 1DSSS,2.4GHZ

PSENS, 2.4GH2,11CCK

ITX,MSC0,2.4GHz

PTXMAX, 2.4GHz,MCSO

PSENS, 2.4GH2, 6MBPS

ITX MCS7,2.4GHz

PSENS,2.4GH2,54MBPS

ITX,MSC0,5GHZ

PTXMAX,2.4GHz,MCS7

PSENS,2.4GHz,HT-MCSO

ITX,MCS7,5GHz

PSENS,2.4GHz,HT-MCS7

PTXMAX,5GHz, MCSO

PSENS,5GHz,VHT-MCSO

PSENS,5GHz,VHT-MCS7

PTXMAX,5GHz,MCS7

PSENS,5GHz,HE-MCSO

PSENS,5GHz,HE-MCS7

Sensitivity 2.4GHz (11 Mbps CCK)

Units

Units

Units dBm

mA

dBm dBm

Transmit current (2.4 GHz, MSCO, max output power)

mA

| Sensitivity 2.4GHz (6 Mbps) Transmit current (2.4 GHz, MCS7, max output power) MCSO/HE-MCSO)                              |   -91.6 | 191    | dBm mA     |
|---------------------------------------------------------------------------------------------------------------------------|---------|--------|------------|
| Sensitivity 2.4GHz (54 Mbps) Transmit current (5 GHz, MSCO, max output power) Maximum transmit power 2.4 GHz (54 Mbps/HT- |   -75.4 | 260 15 | dBm mA dBm |
| Sensitivity 2.4GHz (HT-MCSO) Transmit current (5 GHz, MCS7, max output power) MCS7/HE-MCS7)                               |   -90   | 260    | dBm mA     |
| Sensitivity 2.4GHz (HT-MCS7) Maximum transmit power 5 GHz (6 Mbps/HT-                                                     |   -71.5 | 13     | dBm dBm    |
| Sensitivity 5.0GHz (VHT-MCSO) MCSO/VHT-MCSO/HE-MCSO)                                                                      |   -89.3 |        | dBm        |
| Sensitivity 5.0GHz (VHT-MCS7) Maximum transmit power 5 GHz (54 Mbps/HT-                                                   |   -71   | 13     | dBm dBm    |
| Sensitivity 5.0GHz (HE-MCSO) MCS7/VHT-MCS7/HE-MCS7)                                                                       |   -89.3 |        | dBm        |
| Sensitivity 5.0GHz (HE-MCS7)                                                                                              |   -70.6 |        | dBm        |

Nom.

Min.

Min.

-98.6

-90.4

Maximum transmit power 2.4 GHz (6 Mbps/HT-

## Transmit current consumption

## Transmitter characteristics

dBm

Nom.

Max.

Nom.

252

20

187

15

Max.

Max.

Note

Note

Note

4.3.6. Transmitter power variation over temperature

4.3.7. Transmitter power variation over supply voltage

2.9V&lt;VBAT&lt;=3.1V

-40C&lt;TA&lt;=-20C

-20C&lt;TA&lt;=0C

OC&lt;TA&lt;=60C

60C&lt;TA&lt;=85C

3.1V&lt;VBAT&lt;=3.4V

3.4V&lt;VBAT&lt;=4.5V

## Transmitter power variation over temperature

-2dB

-1dB

OdB

-2dB

-2 dB

-1dB

OdB

## Transmitter power variation over supply voltage

2.4GHz

2.4GHz

5GHZ

5GHz

Y

AN7002Q Series

AN7002Q Series

RF

MAC/PHY

## 5. Block diagram

PHY

Data

RX

ACCELERATOR

TX

PHY

MAC/PHY

MCU

CRYPTO

MAC

GPIOS

Host control bus

Host control bus

MDBT53

QSPI/SPI

MAC

MCU

Series

JLink

QSPI/SPI

Clock

Control

Interface

Power

Management

<!-- image -->

ACCELERATOR

AN7002Q modules

This is a block diagram using MDBT53 (nRF5340) module as host MCU paired with AN7002Q(Wi-Fi module).

AN7002Q family modules are companion alongside MDBT53 module

<!-- image -->

Control

Interface

5 GHz

AFE

ANT 5 GHZ

## 6. Host connection

-BUCKEN-

ANT 5 GHz

Diplexer

AN7002Q

Diplexer

AN7002Q is a wireless companion device that is connected to a host MCU or application processor. It is connected to the host through a QSPI (6-wire) or SPI (4-wire) for data and a 3-wire or 4-wire coexistence control interface for hosts that include a Bluetooth LE/IEEE 802.15.4 radio. In addition, two lines (HOST\_IRQ and BUCKEN) are required. The user application executes on the host MCU. interface interface

The following figure shows a system with AN7002Q and a host MCU.

MDBT53 ANT

<!-- image -->

AN7002Q is designed to support radio coexistence and can be used together with another nRF Series device. The following figure shows AN7002Q together with Raytac MDBT53 series to achieve a combined Bluetooth LE and Wi-Fi solution. nRF5340 functions as a host and common interface to the wireless system.

<!-- image -->

## 7.  Power and clock management

The power and clock management system in AN7002Q is optimized for ultra-low power applications to ensure maximum power efficiency.

## 7.1. Power states

AN7002Q series has three power states: Shutdown, Sleep, and Active.

## ⚫ Shutdown

A fully inactive state where no state information is retained except for the contents of the One Time Programmable (OTP) memory . AN7002Q will only respond to a BUCKEN assertion (input to Power Management Unit (PMU) ).

The following conditions occur during Shutdown state:

- PMU: Off
- Analog circuits: All circuits off
- Retention RAMs: Off
- SPI/QSPI: Off

- Baseband logic and scratch RAMs: Off

## ⚫ Sleep

A low-power state where state information is retained and transitioning to Active state can occur rapidly. The device may be in the Sleep state during both pre-association (device idle waiting for host command) and post-association period as part of the Wi-Fi Power Save mode (that is, maintain association with an Access Point but without data traffic). In this state, the device is clocked through the internal 32KHz RC oscillator (Real-time Clock (RTC)), and can be awakened through the host interface or the internal sleep timer expiry.

The following conditions occur during Sleep state:

- PMU: Low-power mode (Pulse-Frequency Modulation (PFM))
- Analog circuits: RTC active, register state retained. All other circuits are powered down.
- Baseband logic and scratch RAMs: Off

- Retention RAMs: Off

- SPI/QSPI: On

## ⚫ Active

In the Active state, the device will be in one of the Active sub-states: Transmit, Receive, or Idle. The high frequency crystal oscillator derived clocks are active and the appropriate RF section components are enabled as required. The Idle sub-state is a short-term transitory state used when Receive is not required, but Sleep cannot be exploited (for example, upon early termination of an RX packet).

The following conditions occur during Active state:

- PMU: High-power mode (Pulse-Width Modulation (PWM))
- Analog circuits: All circuits powered (including crystal oscillator). The circuits are enabled according to Active sub-state (TX, RX, or IDLE)
- Baseband logic and scratch RAMs: On
- Retention RAMs: Active
- SPI/QSPI: On

## 7.2. Power state operation

Apart from transitions in or out of Shutdown state through the BUCKEN pin, all transitions between Sleep and Active states are automatic and do not rely on any control pin assertion or de-assertion.

Shutdown state is achieved by de-assertion on the BUCKEN pin. Asserting BUCKEN will result in the Active (IDLE sub-state) state being entered. The host will initiate the boot sequence through SPI/QSPI, culminating in the Sleep state being entered. This is the lowest power non-Shutdown state that can be achieved. Transitions from Active to Sleep are fully controlled by AN7002Q. Transitions from Sleep to Active are determined by both the host and AN7002Q. In a pre-association condition, Sleep is entered opportunistically whenever there is no activity initiated from the host (for example, a scan request). In a post-association condition, Sleep opportunities are determined by the negotiated Power Save mode of the Access Point. No host interactions are required to enter Sleep, while the host invokes a transition from Sleep to Active as part of any SPI/QSPI command transaction.

1. Switch the Power Management Unit (PMU) to high power mode (PWM).
2. Apply power to the digital logic, RAMs, and analog circuits.
3. Start the 40 MHz crystal oscillator and allow it to settle.
4. Start the baseband PLL and allow it to settle.

5. Boot all processor cores.
6. Execute baseband initializations.
7. Execute RF initializations and calibrations.

The initial steps consume equal duration whether originating in Shutdown or Sleep, while the baseband and RF initializations are dependent on the originating state. In particular: Full baseband initializations are required from Shutdown (including transferring the Factory Information Configuration Registers (FICR) information from OTP memory into retention RAM), while in Sleep some of the state is retained in retention RAMs.

- Full baseband initializations are required from Shutdown (including transferring the Factory Information Configuration Registers (FICR) information from OTP memory into retention RAM), while in Sleep some of the state is retained in retention RAMs.
- Complete RF calibrations are required from Shutdown, including across channels to support scanning. From Sleep, only minimal initialization or calibration on the operating channel is required.

See Electrical specification on page 34 for timing information.

## 7.3. Clock accuracy considerations

The crystal oscillator is active during normal operation, and is the clock reference for the RF synthesizer, the Analog-to-Digital Converter (ADC)/Digital-to-Analog Converter (DAC) sample clocks, and the baseband logic. The RTC is active during sleep state, and is used to run the wakeup timer used as part of Wi-Fi Power Save. The crystal oscillator is inactive during sleep.

The IEEE 802.11 specification defines the accuracy of the Wi-Fi carrier frequency to be within ± 20 ppm (in 5 GHz), which in turn defines the required accuracy of the external crystal. There is a provision to trim the crystal oscillator through a value programmed into the OTP memory on the AN7002Q device (or any other available non-volatile memory). This trimming will compensate for the combined frequency offset resulting from the crystal itself as well as any crystal oscillator variation at room temperature. The crystal and crystal oscillator will both exhibit frequency drift across temperature, and the crystal will also be subject to aging. The combination of these temperature and aging effects, along with the trimming accuracy, will consume the majority of the ± 20 ppm allowance, assuming a crystal with ± 10 ppm stability over temperature. The crystal tolerance (that is, accuracy at room temperature) is less important since this will be trimmed out by the crystal oscillator trim function (up to ± 20 ppm). The crystal oscillator/crystal is typically trimmed by transmitting Wi-Fi packets through the antenna connector and using a Vector Signal Analyzer (VSA) to

AN7002Q

## 8.  Coexistence

AN7002Q Series devices have a highly configurable coexistence hardware to help mitigate interference between WLAN and Bluetooth LE/IEEE 802.15.4 devices (Thread, Zigbee).

A Packet Traffic Arbitration (PTA) module, connected to the CH logic function, facilitates the mitigation of various interference scenarios through a highly-programmable fabric. The coexistence hardware enables the output signal that supports interface configurations 4-wire. The primary schemes supported are:

- Separate Antenna mode - The PTA makes priority decisions, granting TX/RX requests from Bluetooth LE/IEEE 802.15.4. Each interface is permanently connected to its own antenna.

The following figure shows the architecture of the coexistence hardware with details about the PTA control lines.

<!-- image -->

COEX HW

measure the frequency offset. Alternatively, a generic spectrum analyzer can be used to measure the frequency offset on a transmitted Carrier Wave (CW).

The RTC is automatically calibrated against the trimmed 40 MHz crystal oscillator reference at runtime, and as such nothing needs to be done on the production line. During sleep, the RTC clocked wakeup timer is used to time wakeup intervals (since the last Delivery Traffic Indication Message (DTIM) beacon in regular Wi-Fi Power Save), and as such any residual inaccuracy is not accumulated. Ant Switch

Control

Signal name

COEX\_REQ

COEX\_STATUSO

COEX\_GRANT

COEX\_STATUS1/

SW\_CTRL1

Bluetooth LE/

IEEE 802.15.4

signal (3-wire/4-

| Bluetooth LE/IEEE                                                                                                                                                                          |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| RX transaction Indicates if the Bluetooth LE/ IEEE 802.15.4                                                                                                                                |
| transaction is TX or RX. If the device supports a Priority signal, Priority is muxed with TX/RX on this signal based on the timing diagrams. Indicates that the Bluetooth LE/IEEE 802.15.4 |
| device is granted access for this transaction. In 4-wire mode, this carries the Bluetooth LE/                                                                                              |
| IEEE 802.15.4 1 bit priority signal. In 3-wire Shared Antenna mode, this can be optionally used as a second antenna switch control signal.                                                 |

Note: Please consider the firmware set up details through coexistence configuration from Nordic Semiconductor.

1/0

Requirement

Description

PTA timing parameter

Parameter

.. T1..

Description

Relation with Bluetooth LE/IEEE 802.15.4 timing parameter

•.•SR\_REQUEST lead time •...

•Transaction time••...

## 8.1. Bluetooth LE/IEEE 802.15.4 timing

This section provides Bluetooth LE/IEEE 802.15.4 timing diagrams and parameters considered by the Bluetooth LE/IEEE 802.15.4 device.

## 3-wire with multiplexed priority

Grant

The following diagram shows external Bluetooth LE/IEEE 802.15.4 timing parameters when SR\_STATUS

carries both priority and TX/RX information in a time multiplexed manner.

<!-- image -->

The Bluetooth LE/IEEE 802.15.4 timing parameters are used to derive PTA timing parameters. The following table describes the relationship between PTA timing parameters and Bluetooth LE/IEEE 802.15.4 timing parameters.

4...3...

Time instance t1

Description

----------------------•-•*•---•==•

....R\_REQUEST lead..................Transactiontime.....

t2

SR\_STATUS

SR\_GRANT

The time instance when SR\_REQUEST is asserted.

The time instance when SR\_STATUS is sampled to get SR\_PTI information. This can be

| any time during T2. Tx/Rx                                                                                                                                                                                                                                                                                                                            |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| The time instance when PTA takes an arbitration decision and posts SR_GRANT to the ... T3..                                                                                                                                                                                                                                                          |
| Bluetooth LE/IEEE 802.15.4 device. This is chosen a couple of microseconds before the start of the SR grant lead time period. This ensures that SR_GRANT is asserted as close to SR grant lead time period and is stable by the time the Bluetooth LE/IEEE Grant                                                                                     |
| 802.15.4 device uses this information to continue or abort the transaction. The time instance when the SR grant lead time period starts. This is the time when SR GRANT must be stable to be considered by the Bluetooth LE/IEEE 802.15.4 device. The time instance when the actual transaction of the Bluetooth LE/IEEE 802.15.4 t1 t3 t4 t5 • time |
| device starts. This is the time when the signaling period ends and the transaction period starts. Bluetooth LE/IEEE 802.15.4 Tx and Rx information is provided by                                                                                                                                                                                    |
| changing the SR_STATUS signal level appropriately. PTA should track SR_STATUS if SR_REQUEST is high and update the information SR_TX _RX.                                                                                                                                                                                                            |

## 3-wire without multiplexed priority

If SR\_STATUS carries only one parameter information (3-wire, no priority mode), then the default information that it carries is SR\_TX\_RX. In this case, SR\_STATUS is set to TX or RX when SR\_REQUEST is HIGH. The following diagram shows SR\_STATUS only carrying TX/RX information. The signals are represented as a bus even though they are single bit ports to indicate transitions happening on the ports.

<!-- image -->

During the transaction, the Bluetooth LE/IEEE 802.15.4 device changes SR\_STATUS appropriately to indicate TX and RX information. PTA continuously tracks SR\_STATUS while SR\_REQUEST is high and updates SR\_TX\_RX status internally for corresponding COEX behavior.

## 4-wire timing

In the following diagram, Bluetooth LE/IEEE 802.15.4 priority is explicitly signaled on the BT\_COEX\_STATUS1 pin. Priority

14...13....•

<!-- image -->

SR\_GRANT

..T1........

......

SR REQUEST lead time...............

....

...Transaction timer-•.

## 9.  OTP memory programming

AN7002Q includes a 128 x 32-bit OTP memory. This memory is partitioned into two regions, a factory programmed region, and a customer programmed region, each containing 64 x 32bit locations.

The factory programmed region contains information related to production and trim values. The customer programmed region contains:

- Encryption key used to protect the QSPI traffic (4 words)
- MAC addresses for VIF0 and VIF1 (4 words)
- Module level calibration coefficient (1 word)
- OTP memory protection control (4 words)
- Default register control (1 word)
- Reserved (24 words)
- User data region (26 words)

QSPI encryption is optional. This is enabled at runtime through a QSPI command. If this feature is not required, the OTP memory locations can remain unprogrammed. For security reasons, the encryption key cannot be read once programmed.

The MAC address fields in the OTP memory are accessed by firmware when powering up the device and presented to the host through an SPI/QSPI-based event as part of the boot phase. The host driver is responsible for configuring the MAC addresses as part of device configuration. As such, the MAC addresses stored in OTP memory can be overwritten by the host. Using this mechanism, the MAC addresses in the OTP memory can remain unprogrammed if an alternate host side storage is used.

The only module level calibration coefficient is the crystal oscillator trim. This is required to minimize the frequency offset resulting from the external 40 MHz crystal. See Device Commissioning and Characterization for information related to calibration.

Although the OTP memory is one time programmable, any bit still in a 1 state can be reprogrammed into a 0 state. To avoid deliberate or inadvertent modification of the OTP memory data, a protection mechanism is provided. The protection registers initially need to be programmed to 0x50FA50FA in order to activate programming of the remaining locations. Once OTP memory programming is complete, the protection registers should be programmed to 0x00000000, at which point the OTP memory can never be modified.

In addition to the logical protection mechanism described above, a programming voltage needs to be applied to the OTPVDD pin in order to enable programming. The programming voltage is 2.5 V, while for reads it is 1.8 V. To coordinate the OTPVDD supply voltage with read and write operations, it is recommended to drive this supply from the POWERIOVDD output pin on AN7002Q. This also ensures there will be no leakage associated with the OTP memory across sleep cycles, where the digital supply rail is removed.

The OTP memory is indirectly mapped, and as such read and writes are achieved using address, data, and mode registers. The OTP memory programming utility implements this programming, along with appropriate control of the OTPVDD supply through the POWERIOVDD output.

Register group

CALIB

OxFFFFFFFF

Ox50FA50FA

R/W

0x00000000

-

## 10. FICR - factory information configuration registers

R/W

R

The Factory Information Configuration Registers (FICR) are stored in the OTP memory. FICR has two regions:

- A factory-programmed region that contains device information and has the INFO group registers.
- A customer -programmable region that contains empty registers for the customer to write data to. It has the QSPI, MAC, and CALIB group registers.Access to the customerprogrammable region is controlled using the PROTECTION register.The PROTECTION scenarios are:
- When PROTECTION is unprogrammed, neither read no r write is enabled.
- When PROTECTION is programmed to 0x50FA50FA, full read and write access is enabled.
- When PROTECTION is programmed to 0x00000000, access protection is applied and readout of QSPI.KEY is prevented.

The following table shows the access protection for the different register groups.

You can download the complete specification via the 'nRF7002 Product Specification' link in Chapter 4: Specification.

Frequency (MHz))

EIRP (2450 MHz) - XY cut

Free Space

Free Space

2400

EIRP (5290 MHz) - XY cut

Tot. Rad. Pwr. (dBm)

Peak EIRP (dBm)

Directivty (dBi)

2420

-3.75

-0.26

5290 MH2 /

[2450 MHz|

2430

-3.25

0.14

3.39

4.97

Total

-1.21

Total

3.76

2410

4.32

-0.67

3.65

3.49

4.97

4.32

-3.25

Efficiency (dB)

-3.75

## 11.  Antenna

Frequency (MHz)

5230

5250

270

Tot. Rad. Pwr. (dBm)

-1.42

-1.12

ower

Directivity (dBi)

## ‧ AN7002Q

Wamee

Mar: 5

Eficiency (dB)

Mint 20

Min: -20

150

Scale: 5/div

5290

-0.88

4.66

5.54

-0.88

Min: -20

Max: 5

Centar tis

81.64

Test Result

Free Space

Free Space

2450

EIRP (5290 MHz) - XZ cut

2470

2440

2460

EIRP (2450 MHz) - XZ cut

-2.80

-2.62

-2.53

-2.52

Total

Total

0.62

3.41

-2.80

52.53

5310

-0.95

4.57

5.52

120

120

-0.95

80.39

0.88

3.40

-2.52

0.94

3.47

-2.53

55.92

55.89

Test Result

5330

5350

-1.22

4.24

5.46

-1.22

75.46

-1.61

3.76

5.37

-1.61

210

210

69.00

180

150

Efficiency (%)

72.09

77.22

5270

-1.06

4.68

5.73

-1.06

78.41

Scale: Sidiv

210

180

150

210

## Antenna Gain and Efficiency

Frequency (MHz))

Tot. Rad. Pwr. (dBm)

Peak EIRP (dBm)

Directivity (dBi)

Efficiency (dB)

Efficiency (%)

5190

2500

Free Space

Free Space

5150

EIRP (2450 MHz) - YZ cut

EIRP (5290 MHz) - YZ cut

-3.71

5170

-2.68

Total

0.03

Total

3.74

-3.71

42.54

5540

-1.40

3.80

5.19

120

-1.40

72.51

5820

-2.69

2.66

5.35

-2.69

53.84

270

5600

-1.17

4.19

5.36

240

240

-1.17

76.45

5880

5210

-2.23

3.35

5290 MHz |

5.58

2450 MHz

-2.23

59.86

5620

-1.60

3.68

5.28

-1.60

69.15

5890

5680

2.67

5.35

-2.68

54.01

5560

-1.27

4.03

5.30

150

-1.27

150

74.60

180

Anglo 17

180

Angle (7

5840

-2.67

2.57

330

5.25

-2.67

54.05

5580

-1.10

4.12

5.22

-1.10

210

77.62

210

5860

5740

2480

-2.98

0.63

3.61

2450 MHz

5290 MH

-2.98

50.39

5500

-1.81

3.58

5.39

-1.81

65.93

5780

2490

-3.40

0.34

3.74

-3.40

45.70

5520

-1.39

3.77

5.16

Max-e

-1.39

Vax:S

Minss

Min: -20

Scale: 5/div

72.61

Scale: Sidiv

5800

5700

5720

0.92

3.54

-2.62

54.69

270

5480

-2.27

3.01

5.29

240

240

-2.27

59.23

5760

5640

5660

| -1.66 -1.94 -1.60 -1.67 -1.75 -1.54 3.34 -1.76 3.07 -1.87 3.03   |   -1.66 -1.94 -1.60 -1.67 -1.75 -1.54 3.34 -1.76 3.07 -1.87 3.03 |   -1.66 -1.94 -1.60 -1.67 -1.75 -1.54 3.34 -1.76 3.07 -1.87 3.03 |   -1.66 -1.94 -1.60 -1.67 -1.75 -1.54 3.34 -1.76 3.07 -1.87 3.03 |   -1.66 -1.94 -1.60 -1.67 -1.75 -1.54 3.34 -1.76 3.07 -1.87 3.03 |   -1.66 -1.94 -1.60 -1.67 -1.75 -1.54 3.34 -1.76 3.07 -1.87 3.03 |   -1.66 -1.94 -1.60 -1.67 -1.75 -1.54 3.34 -1.76 3.07 -1.87 3.03 |   -1.66 -1.94 -1.60 -1.67 -1.75 -1.54 3.34 -1.76 3.07 -1.87 3.03 |   -1.66 -1.94 -1.60 -1.67 -1.75 -1.54 3.34 -1.76 3.07 -1.87 3.03 |   -1.66 -1.94 -1.60 -1.67 -1.75 -1.54 3.34 -1.76 3.07 -1.87 3.03 |   -1.66 -1.94 -1.60 -1.67 -1.75 -1.54 3.34 -1.76 3.07 -1.87 3.03 | -1.66 -1.94 -1.60 -1.67 -1.75 -1.54 3.34 -1.76 3.07 -1.87 3.03   | -1.66 -1.94 -1.60 -1.67 -1.75 -1.54 3.34 -1.76 3.07 -1.87 3.03   | -1.66 -1.94 -1.60 -1.67 -1.75 -1.54 3.34 -1.76 3.07 -1.87 3.03   | -1.66 -1.94 -1.60 -1.67 -1.75 -1.54 3.34 -1.76 3.07 -1.87 3.03   | -1.66 -1.94 -1.60 -1.67 -1.75 -1.54 3.34 -1.76 3.07 -1.87 3.03   |
|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|------------------------------------------------------------------|
| 3.66                                                             |                                                             3.75 |                                                             3.71 |                                                             3.75 |                                                             4.25 |                                                             4.18 |                                                             3.67 |                                                             3.25 |                                                             3.53 |                                                             3.37 |                                                             3.24 |                                                                  |                                                                  |                                                                  |                                                                  |                                                                  |
| 5.24 -1.58                                                       |                                                             5.18 |                                                             5.25 |                                                             5.29 |                                                             5.53 |                                                             5.28 |                                                             5.32 |                                                             5.19 |                                                             5.13 |                                                             5.04 |                                                             4.98 | 4.88                                                             | 4.82                                                             | 4.91                                                             |                                                                  |                                                                  |
|                                                                  |                                                            -1.43 |                                                            -1.54 |                                                            -1.54 |                                                            -1.28 |                                                            -1.1  |                                                            -1.66 |                                                            -1.94 |                                                            -1.6  |                                                            -1.67 |                                                            -1.75 | -1.54                                                            | -1.76                                                            | -1.87                                                            |                                                                  |                                                                  |
| 69.49                                                            |                                                            72    |                                                            70.14 |                                                            70.15 |                                                            74.49 |                                                            17.63 |                                                            68.3  |                                                            63.97 |                                                            69.23 |                                                            68.05 |                                                            66.89 | 70.23                                                            | 66.75                                                            | 64.95                                                            |                                                                  |                                                                  |

## Antenna 2D Plot-2450MHz

<!-- image -->

## Antenna 2D Plot-5290MHz

<!-- image -->

Power (dBm)

150

AN7002Q-DB-C5340 Schematic

## 12. Reference circuit

DPO.27

PO31О-

11.140

10 050H

P0 060—

OP1.10

-OPI.I3

-OPIO1

-OP0.04

AN7002Q module compatible with MDBT53 Series module.

C21

T

NC 0402)|

GND

<!-- image -->

2eg5235

PI.0SO-

Battery Pad

SWDIOO-

BUCKENO

OSPI SSC

OSPI DATAOG

PLOSC

OSPI\_ DATA2O

-ORESET

OSW\_CTRLI\_=$

OPI.O

OP1.07

O HOST\_IRQ\_n53

7881

RELE

Wi Fi)

Wi-Fi CERTIFIED ™ Certificate

This certificate lists the features that have successfully completed Wi-Fi Alliance

## 13. Certification

Certification ID: WFA131003

## 13.1.  Wi-Fi alliance certification

Date of Certification

Company

Product Name

Product Model Variant

<!-- image -->

Model Number

Category

February 18, 2025

## Raytac Corporation

AN7002Q AN7002Q

AN7002Q

Other

Sub-category

Embedded Module

Summary of Certifications

CLASSIFICATION

Network management

Security

Wi-Fi (MAC/PHY)

CERTIFICATION

WMM®

Wi-Fi Agile Multiband™

Protected Management Frames

WPA2 ™-Personal 2021-01

WPA3™-Personal 2024-10

2.4 GHz Spectrum Capabilities

## 5 GHz Spectrum Capabilities

Wi-Fi CERTIFIED 68 Release 2

Wi-Fi CERTIFIED™ a

Wi-Fi CERTIFIED™ ac

Wi-Fi CERTIFIED™ b

Wi-Fi CERTIFIED™ g

Wi-Fi CERTIFIED™ n

This certificate was downloaded on 2025-05-08 at 08:23:46 UTC

Wi-Fi®

, Wi-Fi Alliance®

, the Wi-Fi logo, the Wi-Fi CERTIFIED logo, and other marks are trademarks of Wi-Fi Alliance. Matter ™ is a trademark of the Connectivity Standards Alliance.

, Wi-Fi CERTIFIED®

Wi Fi)

CERTIFIED

<!-- image -->

## 13.2.  FCC certificate (USA)

TCB

AUTHORIZATION

Certification

2.4G

Issued Under the Authority of the

Federal Communications Commission

By:

Kiwa Nederland B.V.

Apeldoorn, NL-7300 AC

Wilmersdorf 50

Netherlands

8F, No.788-1, Zhongzheng Rd., Zhonghe Dist.,

<!-- image -->

Raytac Corp.

New Taipei City,, 235

Taiwan

<!-- image -->

Attention: Lyon Liu , President

NOT TRANSFERABLE

EQUIPMENT AUTHORIZATION is hereby issued to the named use under the Commission's Rules and Regulations listed below.

GRANTEE, and is VALID ONLY for the equipment identified hereon for

SH6AN7002Q

FCC IDENTIFIER:

Equipment Class:

Name of Grantee:

Notes:

Modular Type:

Grant Notes

CC

Raytac Corp. Digital Transmission System WiFi Low Energy &amp; IEEE 802.11 a/b/g/n/ac/ax Module Single Modular FCC Rule Parts

15C

Range (MHZ)

Frequency

2412.0 - 2462.0

Output Frequency Emission

Watts

0.17

Modular Approval. Power Output is conducted. This grant is valid only when the module is sold to OEM integrators and must be installed by the OEM or OEM integrators. The antenna's as listed in this application must not be colocated or operating in conjunction with any other antenna or transmitter except in accordance with FCC multitransmitter procedures. End-users may not be provided with the module installation instructions. OEM integrators

and end-users must be provided with transmitter operating conditions for satisfying RF exposure compliance. This device supports 20 MHz bandwidth modes. AN7002Q-U is for mobile condition. AN7002Q and AN7002Q-P are for

respectively.

Certificate No.: 252180651/AA/00 Ron Scheepers Managing director

portable condition. The highest reported SAR for stand-alone transmission exposure conditions is 0.93 W/kg,

CC: This device is certified pursuant to two different Part 15 rules sections.

<!-- image -->

PRODUCIS

RvA C 002

TCB

Date of Grant: 04/25/2025

Application

Dated: 04/23/2025

Tolerance Designator

<!-- image -->

<!-- image -->

TCB

Raytac Corp.

8F, No.788-1, Zhongzheng Rd., Zhonghe Dist.,

Taiwan

New Taipei City,, 235

<!-- image -->

Attention: Lyon Liu, President

NOT TRANSFERABLE

EQUIPMENT AUTHORIZATION is hereby issued to the named use under the Commission's Rules and Regulations listed below.

GRANTEE, and is VALID ONLY for the equipment identified hereon for

SH6AN7002Q

FCC IDENTIFIER:

Name of Grantee:

Equipment Class:

Notes:

Modular Type:

Grant Notes

CC

CC ND

CC ND

CC

CC

Raytac Corp. Unlicensed National Information Infrastructure TX WiFi Low Energy &amp; IEEE 802.11 a/b/g/n/ac/ax Module Single Modular

FCC Rule Parts

15E

15E

15E

15E

15E

Range (MHZ)

Frequency

5180.0 - 5240.0

5260.0 - 5320.0

## 5500.0 - 5720.0

Output Frequency Emission

Watts

0.031

0.031

0.031

5745.0 - 5825.0 5845.0 - 5885.0 0.031 0.1

Modular Approval. Power Output is conducted. This grant is valid only when the module is sold to OEM integrators

CC: This device is certified pursuant to two different Part 15 rules sections.

requirements in Section 15.407(h).

| and must be installed by the OEM or OEM integrators. The antenna's as listed in this application must not be co-                                                                                                                                                                                                                                 |                                                                                                                                                                                                                                                                                                                                                  |                                                                                                                                                                                                                                                                                                                                                  |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| located or operating in conjunction with any other antenna or transmitter except in accordance with FCC multi- transmitter procedures. End-users may not be provided with the module installation instructions. OEM integrators and end-users must be provided with transmitter operating conditions for satisfying RF exposure compliance. This | located or operating in conjunction with any other antenna or transmitter except in accordance with FCC multi- transmitter procedures. End-users may not be provided with the module installation instructions. OEM integrators and end-users must be provided with transmitter operating conditions for satisfying RF exposure compliance. This | located or operating in conjunction with any other antenna or transmitter except in accordance with FCC multi- transmitter procedures. End-users may not be provided with the module installation instructions. OEM integrators and end-users must be provided with transmitter operating conditions for satisfying RF exposure compliance. This |
| device supports 20 MHz bandwidth modes. AN7002Q-U is for mobile condition. AN7002Q and AN7002Q-P are for portable condition. The highest reported SAR for stand-alone transmission exposure conditions is 0.73 W/kg.                                                                                                                             |                                                                                                                                                                                                                                                                                                                                                  |                                                                                                                                                                                                                                                                                                                                                  |
| CC: This device is certified pursuant to two different Part 15 rules sections.                                                                                                                                                                                                                                                                   |                                                                                                                                                                                                                                                                                                                                                  |                                                                                                                                                                                                                                                                                                                                                  |
|                                                                                                                                                                                                                                                                                                                                                  | ND. This UNI device complies with the Transmit Power Control (TPC) and Dynamic Frequency Selection (DFS)                                                                                                                                                                                                                                         |                                                                                                                                                                                                                                                                                                                                                  |

Certificate No.: 252180653/AA/00 Ron Scheepers Managing director

<!-- image -->

AUTHORIZATION

Certification

Issued Under the Authority of the

Federal Communications Commission

By:

Kiwa Nederland B.V.

Apeldoorn, NL-7300 AC

Wilmersdorf 50

Netherlands

PRODUCTS

RvA C 002

TCB

Date of Grant: 04/25/2025

Application

Dated: 04/23/2025

Tolerance Designator

<!-- image -->

<!-- image -->

<!-- image -->

Applicant:

Manufacturer:

<!-- image -->

Product Name:

Brand Name:

Model No.:

Family Model No.

Model Difference:

FCC ID

Date of EUT Received: Sep. 05, 2025

Issue Date:

We hereby certify that:

Raytac Corp.

8F, No.788-1, Zhongzheng Rd., Zhonghe Dist., New Taipei

Raytac Corp.

City, 235, Taiwan

8F, No. 788-1, Zhongzheng Rd., Zhonghe Dist., New Taipei

City, 235, Taiwan

## WiFi Low Energy &amp; IEEE 802.11 a/b/g/n/ac/ax Module Raytac

AN7002Q-U

AN7002Q-P, AN7002Q

Refer to Section 1.2

SH6AN7002Q

Apr. 09, 2025

John Teh

Approved By.

John Yeh

The above equipment was evaluated by SGS Taiwan Ltd. The evaluation in this report is in

compliance with FCC Rule Part §2.1091, KDB 447498 D01 v06.

The results of this report relate only to the sample identified in this report.

<!-- image -->

Report No.: TESA2503000202ES

Page: 1 of 9

## RF Exposure report

TAF

Testing E aborate

3702

<!-- image -->

<!-- image -->

Product Name

Brand Name

Model No.

Family Model No.

Applicant

<!-- image -->

Standards

FCC ID

Date of EUT Receipt

Date of Tests)

Date of Issue

Remarks:

approved by SGS Taiwan Ltd. Central RF Lab in writing.

Signed on behalf of SGS

Clerk / Cindy Chou

Report No.: TESA2412000931ES

Page: 1 of 52

RF Exposure report

## SAR report

WiFi Low Energy &amp; IEEE 802.11 a/b/g/n/ac/ax Module

Raytac

AN7002Q-U

AN7002Q-P, AN7002Q

Raytac Corp.

## 8F, No.788-1, Zhongzheng Rd., Zhonghe Dist., New Taipei City, 235, Taiwan

IEEE/ANSI C95.1-1992, IEEE 1528-2013 SH6AN7002Q

Jan. 09, 2025

Feb. 23, 2025 ~ Feb. 28, 2025

Apr. 09, 2025

In the configuration tested, the EUT complied with the standards specified above.

This report details the results of the testing carried out on one sample, the results contained in this test report do not relate to other samples of the same product. The manufacturer should ensure that all products

in series production are in conformity with the product sample detailed in this report.

This report may only be reproduced and distributed in full. If the product in this report is used in any configuration other than that detailed in the report, the manufacturer must ensure the new system complies

with all relevant standards. Any mention of SGS Taiwan Ltd. Central RF Lab or testing done by SGS Taiwan

Ltd. Central RF Lab in connection with distribution or use of the product described in this report must be

Approved By / John Yeh

PM / Bond Tsai

Cindy Chou Bondsui John Teh

Date: Apr. 09, 2025

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

Mac-MRA

TAF

Testing Laberator:

3702

## 13.3.  TELEC certificate (Japan)

201-250154 / 00

Issued

06 March 2025

Page

1 of 6

This certificate has THREE Annexes

Kiwa Nederland B.V., operating as Japan Conformity Assessment Body (CAB ID Number: 201),

## Conformity Certification of Specified Radio equipment (ordinance of MPT N° 37,1981) Product description: WiFi Low Energy &amp; IEEE 802.11 a/b/g/n/ac/ax Module

according procedure RD\_

<!-- image -->

Trademark:

Type designation:

Hardware / Software:

Variants:

Manufacturer:

\_740, declares that the listed product complies with the Technical Regulations

Raytac

v0.9 / v2.5.2

See Annex 3

AN7002Q-U

Raytac Corp.

## Address: City: Country: This certificate is granted to: Name: Address: City: Country: Ron Scheepers Managing director

8F, No.788-1, Zhongzheng Rd., Zhonghe Dist.,

235 New Taipei City Taiwan

Raytac Corp

235 New Taipei City

Taiwan

BF, No.788-1, Zhongzheng Rd., Zhonghe Dist.

<!-- image -->

<!-- image -->

## 2.4G &amp; 5G

CERTIFICATE

Kiwa Nederland B.V.

Wilmersdorf 50

Postbus 137

7300 AC Apeldoorn

The Netherlands https://www.kiwa.com/nl/en/markets/

radio-wireless-and-electrical- equipment/

Chamber of commerce

08090048

PRODUCIS

RvA C 002

kiwa

<!-- image -->

## 13.4.  NCC certificate (Taiwan)

=• t m • 3 *t 2 t : WIFI ** XH

E = Ft

Kf : Raytac

<!-- image -->

* • #

**: AN7002Q

t # 0 #: 114÷05 028

- +• **A**m**:

TAF

Product Certification

# *T*AM3

<!-- image -->

8: t 5

(CCCAM25Y10122T8

1N********1*********M*

- ··M2ER*MÃ»

- **'**************°

- 5.*/
- I* ·#*R**********&lt;7*· 2#****2*1
- 1** : CCAM25Y10122T8 *0 1 a

Report No.: TERF2409002664ER

Page: 1 of 101

## 13.5.  CE (EU) &amp; RCM (Australia &amp; New Zealand) test report

ETSI EN 300 328 V2.2.2: 2019

TEST REPORT

Applicant:

Manufacturer:

Raytac Corp.

8F, No.788-1, Zhongzheng Rd., Zhonghe Dist., New Taipei

City, 235, Taiwan

Raytac Corp.

TAF

lesting Laborator

3701

8F, No.788-1, Zhongzheng Rd., Zhonghe Dist., New Taipei

## City, 235, Taiwan WiFi Low Energy &amp; IEEE 802.11 a/b/g/n/ac/ax Module Raytac

AN7002Q-U

<!-- image -->

Product Name:

Brand Name:

Model No.:

Family Model No.:

Model Difference:

Report Number:

Date of EUT Received: September 05, 2024

Date of Test:

Issue Date:

We hereby certify that:

<!-- image -->

AN7002Q-P, AN7002Q

Refer to section 1.2

TERF2409002664ER

September 06, 2024 ~ February 12, 2025

April 14, 2025

Approved By

Jay Li

Jay Lin

The above equipment was tested by SGS Taiwan Ltd., Central RF Lab for compliance

with the requirements set forth in the European Standard ETSI EN 300 328 V2.2.2: 2019

under 2014/53/EU and Australian/New Zealand Standard AS/NZS 4268:2017, Row 59.

The results of testing in this report apply to the product system that was tested only.

Other similar equipment will not necessarily produce the same results due to production tolerance and measurement uncertainties.

<!-- image -->

HaC MRA

2.4G

<!-- image -->

AS/NZS 4268:2017

ETSI EN 301 893 V2.1.1: 2017

TEST REPORT

Applicant:

Manufacturer:

Raytac Corp.

City, 235, Taiwan

Report No.: TERF2409002665ER

Page: 1 of 85

TAF

Testing Laboratory

3702

8F, No.788-1, Zhongzheng Rd., Zhonghe Dist., New Taipei

Raytac Corp.

## City, 235, Taiwan WiFi Low Energy &amp; IEEE 802.11 a/b/g/n/ac/ax Module Raytac

8F, No. 788-1, Zhongzheng Rd., Zhonghe Dist., New Taipei

AN7002Q-U

<!-- image -->

Product Name:

Brand Name:

Model No.:

Family Model No.:

Model Difference:

Report Number:

Date of EUT Received: September 05, 2024

Date of Test:

Issue Date:

We hereby certify that:

<!-- image -->

AN7002Q-P, AN7002Q

Refer to section 1.2

TERF2409002665ER

September 06, 2024 ~ February 12, 2025

April 14, 2025

Jay ti

Approved By

Jay Lin

The above equipment was tested by SGS Taiwan Lta., Central RF Lab for compliance

with the requirements set forth in the European Standard ETSI EN 301 893 V2.1.1: 2017

under 2014/53/EU and Australian/New Zealand Standard AS/NZS 4268:2017, Row

61,62,63. The results of testing in this report apply to the product system that was

tested only. Other similar equipment will not necessarily produce the same results due

to production tolerance and measurement uncertainties.

<!-- image -->

<!-- image -->

Applicant:

Manufacturer:

Raytac Corp.

8F, No.788-1, Zhongzheng Rd., Zhonghe Dist., New Taipei

City, 235, Taiwan

Raytac Corp.

## City, 235, Taiwan WiFi Low Energy &amp; IEEE 802.11 a/b/g/n/ac/ax Module Raytac

Report No.: TERF2409002667ER

Page: 1 of 18

TAF

Testing Laboratory

3702

8F, No. 788-1, Zhongzheng Rd., Zhonghe Dist., New Taipei

AN7002Q-U

<!-- image -->

Product Name:

Brand Name:

Model No.:

Family Model No.:

Model Difference:

Report Number:

Date of EUT Received: September 05, 2024

Date of Test:

Issue Date:

We hereby certify that:

<!-- image -->

<!-- image -->

AN7002Q-P, AN7002Q

Refer to section 1.2

TERF2409002667ER

September 06, 2024 ~ February 05, 2025

April 14, 2025

Jay tu

Approved By

- Jay Lin

The above equipment was tested by SGS Taiwan Ltd., Central RF Lab for compliance

with the requirements set forth in the European Standard ETSI EN 301 893 V2.1.1: 2017

under 2014/53/EU and Australian/New Zealand Standard AS/NZS 4268:2017, Row

62,63.. The results of testing in this report apply to the product system that was tested

only. Other similar equipment will not necessarily produce the same results due to

production tolerance and measurement uncertainties.

AS/NZS 4268:2017

## 5G for DFS-Slave

<!-- image -->

AS/NZS 4268:2017

ETSI EN 300 440 v2.2.1: 2018

TEST REPORT

Applicant:

Manufacturer:

Raytac Corp.

8F, No. 788-1, Zhongzheng Rd., Zhonghe Dist., New Taipei

City, 235, Taiwan

Raytac Corp.

Report No.: TERF2409002666ER

Page: 1 of 73

TAF

Testing Laboratory

3702

8F, No. 788-1, Zhongzheng Rd., Zhonghe Dist., New Taipei

## City, 235, Taiwan WiFi Low Energy &amp; IEEE 802.11 a/b/g/n/ac/ax Module Raytac

AN7002Q-U

<!-- image -->

Product Name:

Brand Name:

Model No.:

Family Model No.:

Model Difference:

Report Number:

Date of EUT Received: September 05, 2024

Date of Test:

Issue Date:

We hereby certify that:

<!-- image -->

<!-- image -->

AN7002Q-P, AN7002Q

Refer to section 1.2

TERF2409002666ER

September 06, 2024 ~ February 12, 2025

April 14, 2025

Jay Li

Approved By

Jay Lin

The above equipment was tested by SGS Taiwan Ltd., Central RF Lab for compliance

with the requirements set forth in the European Standard ETSI EN 300 440 V2.2.1: 2018

under 2014/53/EU and Australian/New Zealand Standard AS/NZS 4268:2017, Row 60.

The results of testing in this report apply to the product system that was tested only.

Other similar equipment will not necessarily produce the same results due to production tolerance and measurement uncertainties.

<!-- image -->

Applicant:

Manufacturer:

Raytac Corp.

8F, No.788-1, Zhongzheng Rd., Zhonghe Dist., New Taipei

City, 235, Taiwan

Raytac Corp.

8F, No.788-1, Zhongzheng Rd., Zhonghe Dist., New Taipei

City, 235, Taiwan

<!-- image -->

Product Name:

Brand Name:

Model No.:

Family Model No.

WiFi Low Energy &amp; IEEE 802.11 a/b/g/n/ac/ax Module

## Raytac

AN7002Q-U

AN7002Q-P, AN7002Q

Model Difference:

Date of EUT Received: Sep. 05, 2025

Issue Date:

We hereby certify that:

EN 50665: 2017.

Refer to Section 1.2

Apr. 09, 2025

John Teh

John Yeh

Approved By\_

The above equipment was evaluated by SGS Taiwan Ltd. for compliance with the

requirements set forth in the European Standard EN 62311:2008 or EN IEC 62311:2020,

The results in this report apply to this specific product system.

<!-- image -->

<!-- image -->

<!-- image -->

Report No.: TESA2503000204ES

Page: 1 of 15

## RF Exposure report (CE)

TAF

Festing E abaralory

3702

<!-- image -->

Applicant:

Manufacturer:

Report No.: TESA2503000205ES

Page: 1 of 10

## RF Exposure report (RCM)

Raytac Corp.

City, 235, Taiwan

8F, No. 788-1, Zhongzheng Rd., Zhonghe Dist., New Taipei

Raytac Corp.

City, 235, Taiwan

8F, No. 788-1, Zhongzheng Rd., Zhonghe Dist., New Taipei

<!-- image -->

Product Name:

Brand Name:

Model No.:

Family Model No.

WiFi Low Energy &amp; IEEE 802.11 a/b/g/n/ac/ax Module

## Raytac

AN7002Q-U

AN7002Q-P, AN7002Q

Model Difference:

Date of EUT Received: Sep. 05, 2025

Issue Date:

We hereby certify that:

Refer to Section 1.2

Apr. 09, 2025

John Yeh

John Yeh

Approved By

The above equipment was evaluated by SGS Taiwan Ltd. for compliance with the

requirements set forth in the Australia/New Zealand Standard AS/NZS 2772.2:2016,

Radiocommunications Equipment (General) Rules 2021, ARPANSA RPS S-

1(Rev.1):2021.

The results in this report apply to this specific product system.

<!-- image -->

<!-- image -->

<!-- image -->

RF Exposure report

Report No.: TESA2412000933ES

Page: 1 of 38

Hac-MRA

## SAR report (CE)

WiFi Low Energy &amp; IEEE 802.11 a/b/g/n/ac/ax Module

Raytac

AN7002Q-U

AN7002Q-P, AN7002Q

Raytac Corp.

## 8F, No.788-1, Zhongzheng Rd., Zhonghe Dist., New Taipei City, 235, Taiwan

EN 50566:2017/A1:2023 / EN 62209-2:2010+A1:2019

Product Name

Brand Name

Model No.

Family Model No.

Applicant

<!-- image -->

Standards

Date of EUT Receipt Jan. 09, 2025

Date of Tests)

Date of Issue

Remarks:

approved by SGS Taiwan Ltd. Central RF Lab in writing.

Signed on behalf of SGS

Clerk / Cindy Chou

Feb. 23, 2025 ~ Feb. 28, 2025

Apr. 09, 2025

In the configuration tested, the EUT complied with the standards specified above.

This report details the results of the testing carried out on one sample, the results contained in this test

report do not relate to other samples of the same product. The manufacturer should ensure that all products

in series production are in conformity with the product sample detailed in this report.

This report may only be reproduced and distributed in full. If the product in this report is used in any configuration other than that detailed in the report, the manufacturer must ensure the new system complies

with all relevant standards. Any mention of SGS Taiwan Ltd. Central RF Lab or testing done by SGS Taiwan Ltd. Central RF Lab in connection with distribution or use of the product described in this report must be

Approved By / John Yeh

PM / Bond Tsai

Cindy Chou Bond sai John Teh

Date: Apr. 09, 2025

<!-- image -->

<!-- image -->

TAF

Testing I aberatory

3702

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

Report No.: TESA2412000934ES

Page: 1 of 37

RF Exposure report

## SAR report (RCM)

The following samples were submitted and identified on behalf of the client as:

Product Name

Brand Name

Model No.

Family Model No.

Applicant

<!-- image -->

Standards

Date of EUT Receipt

Date of Test(s)

Date of Issue

Remarks:

approved by SGS Taiwan Ltd. Central RF Lab in writing.

Signed on behalf of SGS

Clerk / Cindy Chou

WiFi Low Energy &amp; IEEE 802.11 a/b/g/n/ac/ax Module

Raytac

AN7002Q-U

AN7002Q-P, AN7002Q

Raytac Corp.

## 8F, No. 788-1, Zhongzheng Rd., Zhonghe Dist., New Taipei City, 235, Taiwan

Radiocommunications Equipment (General) Rules 2021 /

EN 62209-2:2010+A1:2019

Jan. 09, 2025

Feb. 23, 2025 ~ Feb. 28, 2025

Apr. 09, 2025

In the configuration tested, the EUT complied with the standards specified above.

This report details the results of the testing carried out on one sample, the results contained in this test

report do not relate to other samples of the same product. The manufacturer should ensure that all products

in series production are in conformity with the product sample detailed in this report.

This report may only be reproduced and distributed in full. If the product in this report is used in any

configuration other than that detailed in the report, the manufacturer must ensure the new system complies with all relevant standards. Any mention of SGS Taiwan Ltd. Central RF Lab or testing done by SGS Taiwan Ltd. Central RF Lab in connection with distribution or use of the product described in this report must be

Approved By / John Yeh

PM / Bond Tsai

Cindy Chou Bond ai John Teh

Date: Apr. 09, 2025

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

Mac-MRA

TAF

Tooting Laborator;

3702

Issue Date:

Applicant:

Address:

Manufacturer:

Address:

Product:

Model/Type:

Added Model(s):

<!-- image -->

Applicable Standards:

Test Laboratory:

Test Report No.:

with the test report as detailed above.

SGS Reference No. : VTMHY2412002493YEA/2025

Page: 1 of 1

VERIFICATION OF COMPLIANCE

Apr. 10, 2025

Raytac Corp

8F, No. 788-1, Zhongzheng Rd., Zhonghe Dist., New Taipei City, 235,

Taiwan

Raytac Corp.

8F, No. /88-1, Zhongzheng Rd., Zhonghe Dist., New Taipei City, 235,

Taiwan

WiFi Low Energy &amp; IEEE 802.11 a/b/g/n/ac/ax Module

Raytac

AN7002Q-U

## AN7002Q-P, AN7002Q EN 301 489 -1 v2.2.3: 2019-11

EN 301 489 -17 v3.3.1: 2024-09

EN 55032: 2015+A11:2020

EN 61000-4-2: 2009

EN IEC 61000-4-3: 2020 EN 61000-4-4: 2012

EN 61000-4-6: 2014+AC:2015

SGS Taiwan Ltd

Electromagnetic Compatibility Laboratory

No.2, Keji 1st Rd., Guishan District, Taoyuan City, Taiwan THY2412002493YE, dated on Apr. 10, 2025

Conclusion: Based upon a review of the Test Reports), the tested sample of the product mentioned

above is deemed to comply with the requirements of the above standards.

Note: This verification is only valid for the product and configuration described and in conjunction

Authorised Signatory:

Eady Chery

SGS Taiwan Ltd.

Eddy Cheng Asst. Supervisor

<!-- image -->

Kiwa Nederland B.V.

Wilmersdorf 50

Postbus 137

7300 AC Apeldoorn

The Netherlands https://www.kiwa.com/nl/en/markets/

radio-wireless-and-electrical- equipment/

Chamber of commerce

08090048

PRODUCTS

RvA C 002

Innovation, Science

Innovation, Sciences

## 13.6.  IC certificate (Canada)

CERTIFICATION No

Issued

25 April 2025

Page

## 2.4G &amp; 5.8G &amp; DFS Slave

1 of 2

This certificate has ONE Annex

No. DE KIWA

TEST SITE No.

No. DE LABORATOIRE

<!-- image -->

ISSUED TO

<!-- image -->

DÉLIVRÉ A

TYPE OF EQUIPMENT

GENRE DE MATERIEL

<!-- image -->

252170219/AA/00

Raytac Corp.

8F, No.788-1, Zhongzheng Rd., Zhonghe Dist. New Taipei City 235

Taiwan

Local Area Network (LAN) Device

Spread Spectrum or Digital Device (2400-2483.5 MHz)

Raytac / AN7002Q-P TRADE NAME AND MODEL Raytac / AN7002Q

MARQUE ET MODELE

Raytac / AN7002Q-U

SPECIFICATION

Certification of equipment means only that the equipment has met the requirements of the above-noted specification. Licence applications, where applicable to use certified equipment, are

acted on accordingly by the ISED issuing office and will depend operation. This certificate is issued on condition that the holder

on the existing radio environment, service and location of complies and will continue to comply with the requirements and

procedures issued by ISED. The equipment for which this

J'atteste, par la présente, que le matériel a fait l'objet d'essai et a été jugé conforme à la spécification ci-dessus

## CERTIFIED TO CERTIFIÉ SELON LE procedures issued by ISED. CANADA (CB-02). Ron Scheepers Managing director

CAHIER DES CHARGES

RSS-247

EDITION

3

La certification du matériel signifie seulement que le matériel a

satisfait aux exigences de la norme indiquée ci-dessus. Les

demandes de licences nécessaires pour l'utilisation du matériel

certifié sont traitées en conséquence par le bureau de délivrance

d'ISDE et dépendent des conditions radio ambiantes, du service et de l'emplacement d'exploitation. Le présent certificat est délivré à la condition que le titulaire satisfasse et continue de satisfaire aux exigences et aux procédures d'ISDE. Le matériel à l'égard

certificate is issued shall not be manufactured, imported, duquel le présent certificat est délivré ne doit pas être fabriqué, distributed, leased, offered for sale or sold unless the equipment importé, distribué, loué, mis en vente ou vendu à moins d'être complies with the applicable technical specifications and conforme aux procédures et aux spécifications techniques applicables publiées par ISDE.

ISSUED BY KIWA NEDERLAND B.V. (NL0001), RECOGNIZED CERTIFICATION BODY BY INNOVATION, SCIENCE AND ECONOMIC DEVELOPMENT CANADA, ACCORDING THE CANADIAN CERTIFICATION BODY SCHEME (CB-02).

DELIVRE PAR KIWA NEDERLAND B.V. (NL0001), ORGANISME DE CERTIFICATION RECONNU PAR INNOVATION,

SCIENCES ET DEVELOPPEMENT ÉCONOMIQUE CANADA, SELON LE SYSTÈME D'ORGANISME DE CERTIFICATION DE

I hereby attest that the subject equipment was tested and found in compliance with the above-noted specification.

<!-- image -->

<!-- image -->

kiwa

RSS-102

ISSUE

6

## 13.7.  SRRC certificate (China)

Radio Transmission Equipment Type Approval Certificate

## In accordance with the Radio Regulations of the People's Republic of China, after examination, the Radio Transmission Equipment Type Approval Certificate

is granted to the following equipment.

R7Z#:

Equipment Name AN7002Q-P

Equipment Type

25J71R80P702

CMIIT ID

Main Functions

Validity

Additional Items as Seen in Attachments.

seated

assuing

2025 ÷ 03017E

Year Month Date

Issued by the Ministry of Industry and Information Technology of the People's Republic of China

<!-- image -->

AE41-BA85-B6A5-C28D

## 13.8.  KC certificate (South Korea)

Trade Name or Registrant

Eauipment Name

Equipment code

/Additional Equipment code

Basic Model Number

Series Model Number

Registration No.

Manufacturer/Country of Origin

Date of Registration

Others

Waves Act.

| AN7002Q-U                                                                                             |
|-------------------------------------------------------------------------------------------------------|
| AN7002Q, AN7002Q-P                                                                                    |
| Raytac Corporation/4 E                                                                                |
| It is verified that foregoing equipment has been registered under the Clause 3, Article 58-2 of Radio |

- Director General of National Radio Research Agency

Raytac Corporation

WiFi Low Energy &amp; IEEE 802.11 a/b/g/n/ac/ax Module

LARN5 / LARN8

<!-- image -->

## 13.9.  RoHS &amp; REACH report

Please visit 'Support' page of our website to download.

## 13.10. End-Product label

It is suggested using following content adding to package or user manual or label to obey the regulation. Any rules of end-product label shall refer to each certification for final reference.

## 13.11. FCC (USA)

The FCC statement should be included in the user manual when there is no enough space on label. Otherwise, it should be included on the label.

'This device complies with part 15 of the FCC rules. Operation is subject to the following two conditions. (1) This device may not cause harmful interference. (2) This device must accept any interference received, including interference that may cause undesired operation.'

The final end product must be labeled in a visible area with the following: 'Contain FCC ID: SH6AN7002Q'.

## 13.12. TELEC (Japan)

When manufacturer is placing the product on the Japanese market, the product must be affixed with the following Specified Radio Equipment marking:

<!-- image -->

(CCAM25Y10121T6

(CCAM25Y10122T8

(CCAM25Y10120T4

## 13.13. NCC (Taiwan)

請依下列標籤式樣自製標籤，標貼或印鑄於器材本體明顯處，始得販賣或公開陳列。

<!-- image -->

| Series           | 標籤樣式      |
|------------------|-----------|
| AN7002Q Series   |           |
| AN7002Q-P Series |           |
| Series           | AN7002Q-U |

以 AN7002Q 為例，平台廠商必須於平台上標示字樣「本產品內含射頻模組： ID 編號 CCAM25Y10122T8 」 。

「平台」定義如下：若器材組裝本案模組，消費者仍能正常使用該器材主要功能，該器材得視 為平台。若器材不組裝本案模組，消費者不能正常使用該器材主要功能，該器材不能視為平 台。該類不同廠牌型號器材組裝本案審驗模組後，須分別申請型式認證。

## 13.14. IC (Canada)

The IC statement should be included in the user manual when there is no enough space on label. Otherwise, it should be included on the label.

'This device complies with Industry Canada license-exempt RSS Standard(s). Operation is subject to the following two conditions. (1) This device may not cause harmful interference. (2) This device must accept any interference received, including interference that may cause undesired operation.

Le présent appareil est conforme aux CNR d'Industrie Canada applicables aux appareils radio exempts de licence.L'exploitation est autorisée aux deux conditions suivantes: (1) l'appareil ne doit pas produire de brouillage, et (2) l'utilisateur de l'appareil doit accepter tout brouillage radioélectrique subi, même si le brouillage est susceptible d'en compromettre le fonctionnement.'

The final end product must be labeled in a visible area with the following: 'Contain IC ID: 8017A-AN7002Q'.

## 13.15. UKCA and EU Declarations of Conformity

The product is in conformity with relevant UK Statutory Instruments that adopt European Union harmonized standards, specifically:

- Radio Equipment Directive: 2014/53/EU
- RoHS Directive: 2011/65/EU and its amendment Directive (EU) 2015/863

Conformity is demonstrated with reference to the following harmonized standards, based on test reports issued by SGS Taiwan Ltd.:

- EN 300 328 V2.2.2:2019
- EN 301 489-1 V2.2.3:2019-11
- EN 301 489-17 V3.3.1:2024-09
- EN 301 893 V2.1.1
- EN 55032:2015 + A11:2020
- EN 61000-4-2:2009
- EN 61000-4-3:2020
- IEC 62368-1:2018 + A11:2020

RoHS compliance reports were issued by TÜV Rheinland Hong Kong Ltd., covering Directive 2011/65/EU and its amendment Directive (EU) 2015/863.

## 13.16. Wi-Fi

This product is certified by the Wi-Fi Alliance under Certification ID (CID): WFA131003. The Wi-Fi logo may be printed on the product label, packaging, or user manual. When label space is not enough, the Certification ID (CID) is not required to be printed on the product body or label.

## 14. Certification Power table

## 14.1.  FCC / IC / NCC

## FCC -2.4GHz band

## Test Condition:

- ⚫

- Radio test mode: Wi-Fi: Radio Test

- ⚫ Subcommand lists: Radio Test Subcommands

- ⚫ Backoff subcommands :

- Ch1 and Ch11 ： wifi\_radio\_test set\_edge\_bo 5

- Ch6 ： wifi\_radio\_test set\_ant\_gain 5

See the link for detailed documentation on the examples and their functionality.

## 802.11b (FCC)

| 802.11b - WLAN 2.4GHz   | 802.11b - WLAN 2.4GHz   | 802.11b - WLAN 2.4GHz   | 802.11b - WLAN 2.4GHz   |
|-------------------------|-------------------------|-------------------------|-------------------------|
| Channel No.             | Frequency (MHz)         | Data Rate               | Power Setting           |
| 1                       | 2412                    | 1                       | 18                      |
| 6                       | 2437                    | 1                       | 18                      |
| 11                      | 2462                    | 1                       | 18                      |

## 802.11g (FCC)

| 802.11g - WLAN 2.4GHz   | 802.11g - WLAN 2.4GHz   | 802.11g - WLAN 2.4GHz   | 802.11g - WLAN 2.4GHz   |
|-------------------------|-------------------------|-------------------------|-------------------------|
| Channel No.             | Frequency (MHz)         | Data Rate               | Power Setting           |
| 1                       | 2412                    | 6                       | 18                      |
| 6                       | 2437                    | 6                       | 18                      |
| 11                      | 2462                    | 6                       | 18                      |

## 802.11n (FCC)

| 802.11n - WLAN 2.4GHz   | 802.11n - WLAN 2.4GHz   | 802.11n - WLAN 2.4GHz   | 802.11n - WLAN 2.4GHz   |
|-------------------------|-------------------------|-------------------------|-------------------------|
| Channel No.             | Frequency (MHz)         | Data Rate               | Power Setting           |
| 1                       | 2412                    | MCS0                    | 18                      |
| 6                       | 2437                    | MCS0                    | 18                      |
| 11                      | 2462                    | MCS0                    | 18                      |

802.11ax HE (FCC)

| 802.11ax HE20 - WLAN 2.4GHz   | 802.11ax HE20 - WLAN 2.4GHz   | 802.11ax HE20 - WLAN 2.4GHz   | 802.11ax HE20 - WLAN 2.4GHz   | 802.11ax HE20 - WLAN 2.4GHz   |
|-------------------------------|-------------------------------|-------------------------------|-------------------------------|-------------------------------|
| Channel No.                   | Frequency (MHz)               | Data Rate                     | RU Config                     | Power Setting                 |
| 1                             | 2412                          | MCS0                          | full                          | 18                            |
| 1                             | 2412                          | MCS0                          | 26/0                          | 18                            |
| 1                             | 2412                          | MCS0                          | 52/37                         | 18                            |
| 1                             | 2412                          | MCS0                          | 106/53                        | 18                            |
| 6                             | 2437                          | MCS0                          | full                          | 18                            |
| 11                            | 2462                          | MCS0                          | full                          | 18                            |
| 11                            | 2462                          | MCS0                          | 26/8                          | 18                            |
| 11                            | 2462                          | MCS0                          | 52/40                         | 18                            |
| 11                            | 2462                          | MCS0                          | 106/54                        | 18                            |

## FCC -5GHz band

## Test Condition:

- ⚫

Radio test mode: Wi-Fi: Radio Test

- ⚫

Subcommand lists: Radio Test Subcommands

- ⚫ Backoff subcommands :

NA

See the link for detailed documentation on the examples and their functionality.

802.11a (FCC)

| 802.11a - WLAN 5GHz   | 802.11a - WLAN 5GHz   | 802.11a - WLAN 5GHz   | 802.11a - WLAN 5GHz   |
|-----------------------|-----------------------|-----------------------|-----------------------|
| Channel No.           | Frequency (MHz)       | Data Rate             | Power Setting         |
| 36                    | 5180                  | 6                     | 15                    |
| 44                    | 5220                  | 6                     | 15                    |
| 48                    | 5240                  | 6                     | 15                    |
| 52                    | 5260                  | 6                     | 15                    |
| 60                    | 5300                  | 6                     | 15                    |
| 64                    | 5320                  | 6                     | 15                    |
| 100                   | 5500                  | 6                     | 15                    |
| 116                   | 5580                  | 6                     | 15                    |
| 140                   | 5700                  | 6                     | 15                    |

| 802.11a - WLAN 5GHz   | 802.11a - WLAN 5GHz   | 802.11a - WLAN 5GHz   | 802.11a - WLAN 5GHz   |
|-----------------------|-----------------------|-----------------------|-----------------------|
| Channel No.           | Channel No.           | Channel No.           | Channel No.           |
| 144                   | 5720 (U-NII 2C)       | 6                     | 15                    |
| 144                   | 5720 (U-NII 3)        | 6                     | 15                    |
| 149                   | 5745                  | 6                     | 15                    |
| 157                   | 5785                  | 6                     | 15                    |
| 165                   | 5825                  | 6                     | 15                    |
| 169                   | 5845 (U-NII 3)        | 6                     | 15                    |
| 169                   | 5845 (U-NII 4)        | 6                     | 15                    |
| 173                   | 5865                  | 6                     | 15                    |
| 177                   | 5885                  | 6                     | 15                    |

802.11n (FCC)

| 802.11n - WLAN 5GHz   | 802.11n - WLAN 5GHz   | 802.11n - WLAN 5GHz   | 802.11n - WLAN 5GHz   |
|-----------------------|-----------------------|-----------------------|-----------------------|
| Channel No.           | Frequency (MHz)       | Data Rate             | Power Setting         |
| 36                    | 5180                  | MCS0                  | 15                    |
| 44                    | 5220                  | MCS0                  | 15                    |
| 48                    | 5240                  | MCS0                  | 15                    |
| 52                    | 5260                  | MCS0                  | 15                    |
| 60                    | 5300                  | MCS0                  | 15                    |
| 64                    | 5320                  | MCS0                  | 15                    |
| 100                   | 5500                  | MCS0                  | 15                    |
| 116                   | 5580                  | MCS0                  | 15                    |
| 140                   | 5700                  | MCS0                  | 15                    |
| 144                   | 5720 (U-NII 2C)       | MCS0                  | 15                    |
| 144                   | 5720 (U-NII 3)        | MCS0                  | 15                    |
| 149                   | 5745                  | MCS0                  | 15                    |
| 157                   | 5785                  | MCS0                  | 15                    |
| 165                   | 5825                  | MCS0                  | 15                    |
| 169                   | 5845 (U-NII 3)        | MCS0                  | 15                    |
| 169                   | 5845 (U-NII 4)        | MCS0                  | 15                    |
| 173                   | 5865                  | MCS0                  | 15                    |
| 177                   | 5885                  | MCS0                  | 15                    |

802.11ac VHT (FCC)

| 802.11ac VHT20 - WLAN 5GHz   | 802.11ac VHT20 - WLAN 5GHz   | 802.11ac VHT20 - WLAN 5GHz   | 802.11ac VHT20 - WLAN 5GHz   |
|------------------------------|------------------------------|------------------------------|------------------------------|
| Channel No.                  | Frequency (MHz)              | Data Rate                    | Power Setting                |
| 36                           | 5180                         | MCS0                         | 15                           |
| 44                           | 5220                         | MCS0                         | 15                           |
| 48                           | 5240                         | MCS0                         | 15                           |
| 52                           | 5260                         | MCS0                         | 15                           |
| 60                           | 5300                         | MCS0                         | 15                           |
| 64                           | 5320                         | MCS0                         | 15                           |
| 100                          | 5500                         | MCS0                         | 15                           |
| 116                          | 5580                         | MCS0                         | 15                           |
| 140                          | 5700                         | MCS0                         | 15                           |
| 144                          | 5720 (U-NII 2C)              | MCS0                         | 15                           |
| 144                          | 5720 (U-NII 3)               | MCS0                         | 15                           |
| 149                          | 5745                         | MCS0                         | 15                           |
| 157                          | 5785                         | MCS0                         | 15                           |
| 165                          | 5825                         | MCS0                         | 15                           |
| 169                          | 5845 (U-NII 3)               | MCS0                         | 15                           |
| 169                          | 5845 (U-NII 4)               | MCS0                         | 15                           |
| 173                          | 5865                         | MCS0                         | 15                           |
| 177                          | 5885                         | MCS0                         | 15                           |

802.11ax HE (FCC)

| 802.11ax HE20 - WLAN 5GHz   | 802.11ax HE20 - WLAN 5GHz   | 802.11ax HE20 - WLAN 5GHz   | 802.11ax HE20 - WLAN 5GHz   | 802.11ax HE20 - WLAN 5GHz   |
|-----------------------------|-----------------------------|-----------------------------|-----------------------------|-----------------------------|
| Channel No.                 | Frequency (MHz)             | Data Rate                   | RU config.                  | Power Setting               |
| 36                          | 5180                        | MCS0                        | full                        | 15                          |
| 36                          | 5180                        | MCS0                        | 26/0                        | 8                           |
| 36                          | 5180                        | MCS0                        | 53/37                       | 10                          |
| 36                          | 5180                        | MCS0                        | 106/53                      | 12                          |
| 44                          | 5220                        | MCS0                        | full                        | 15                          |
| 48                          | 5240                        | MCS0                        | full                        | 15                          |
| 52                          | 5260                        | MCS0                        | full                        | 15                          |
| 60                          | 5300                        | MCS0                        | full                        | 15                          |

| 802.11ax HE20 - WLAN 5GHz   | 802.11ax HE20 - WLAN 5GHz   | 802.11ax HE20 - WLAN 5GHz   | 802.11ax HE20 - WLAN 5GHz   | 802.11ax HE20 - WLAN 5GHz   |
|-----------------------------|-----------------------------|-----------------------------|-----------------------------|-----------------------------|
| Channel No.                 | Channel No.                 | Channel No.                 | Channel No.                 | Channel No.                 |
| 64                          | 5320                        | MCS0                        | full                        | 1 5                         |
| 64                          | 5320                        | MCS0                        | 26/8                        | 14                          |
| 64                          | 5320                        | MCS0                        | 52/40                       | 16                          |
| 64                          | 5320                        | MCS0                        | 106/54                      | 15                          |
| 100                         | 5500                        | MCS0                        | full                        | 1 5                         |
| 100                         | 5500                        | MCS0                        | 26/0                        | 14                          |
| 100                         | 5500                        | MCS0                        | 52/37                       | 16                          |
| 100                         | 5500                        | MCS0                        | 106/53                      | 15                          |
| 116                         | 5580                        | MCS0                        | full                        | 15                          |
| 140                         | 5700                        | MCS0                        | full                        | 14                          |
| 140                         | 5700                        | MCS0                        | 26/8                        | 12                          |
| 140                         | 5700                        | MCS0                        | 52/40                       | 13                          |
| 140                         | 5700                        | MCS0                        | 106/54                      | 14                          |
| 144                         | 5720 (U-NII 2C)             | MCS0                        | full                        | 14                          |
| 144                         | 5720 (U-NII 3)              | MCS0                        | full                        | 14                          |
| 149                         |                             | MCS0                        | full                        | 15                          |
| 149                         | 5745                        | MCS0                        | 26/0                        | 16                          |
| 149                         |                             | MCS0                        | 52/37                       | 16                          |
|                             |                             | MCS0                        | 106/53                      | 15                          |
| 165                         |                             | MCS0                        | full                        | 15                          |
|                             | 5825                        |                             |                             |                             |
|                             | 5825                        | MCS0                        | 26/8                        | 16                          |
|                             | 5825                        | MCS0                        | 52/40                       | 16                          |
| 169                         | 5845 (U-NII 3)              | MCS0                        | full                        | 1 5                         |
| 169                         | 5845 (U-NII 4)              | MCS0                        | full                        | 1 5                         |
| 173                         | 5865                        | MCS0                        | full                        | 1 5                         |
|                             |                             | MCS0                        | 26/0                        | 16                          |
|                             |                             | MCS0                        | 52/37                       | 16                          |
|                             |                             | MCS0                        | 106/53                      | 15                          |
| 177                         |                             | MCS0                        | full                        | 15                          |
| 177                         | 5885                        | MCS0                        | 26/8                        | 16                          |
| 177                         |                             | MCS0                        | 52/40                       | 16                          |
|                             |                             | MCS0                        | 106/54                      | 15                          |

## 14.2.  CE (EU) and RCM

## CE -2.4GHz band

802.11b (CE)

| 802.11b - WLAN 2.4GHz   | 802.11b - WLAN 2.4GHz   | 802.11b - WLAN 2.4GHz   |
|-------------------------|-------------------------|-------------------------|
| Channel No.             | Frequency (MHz)         | Power Setting           |
| 1                       | 2412                    | 16                      |
| 7                       | 2442                    | 16                      |
| 13                      | 2472                    | 16                      |

802.11g (CE)

| 802.11g - WLAN 2.4GHz   | 802.11g - WLAN 2.4GHz   | 802.11g - WLAN 2.4GHz   |
|-------------------------|-------------------------|-------------------------|
| Channel No.             | Frequency (MHz)         | Power Setting           |
| 1                       | 2412                    | 16                      |
| 7                       | 2442                    | 16                      |
| 13                      | 2472                    | 16                      |

802.11n (CE)

| 802.11n - WLAN 2.4GHz   | 802.11n - WLAN 2.4GHz   | 802.11n - WLAN 2.4GHz   |
|-------------------------|-------------------------|-------------------------|
| Channel No.             | Frequency (MHz)         | Power Setting           |
| 1                       | 2412                    | 16                      |
| 7                       | 2442                    | 16                      |
| 13                      | 2472                    | 16                      |

802.11ax HE (CE)

| 802.11ax HE20 - WLAN 2.4GHz   | 802.11ax HE20 - WLAN 2.4GHz   | 802.11ax HE20 - WLAN 2.4GHz   | 802.11ax HE20 - WLAN 2.4GHz   |
|-------------------------------|-------------------------------|-------------------------------|-------------------------------|
| Channel No.                   | Frequency (MHz)               | RU config.                    | Power Setting                 |
| 1                             | 2412                          | full                          | 16                            |
| 1                             | 2412                          | 26/0                          | 12                            |
| 1                             | 2412                          | 52/37                         | 14                            |
| 1                             | 2412                          | 106/53                        | 16                            |
| 7                             | 2442                          | full                          | 16                            |
| 13                            | 2472                          | full                          | 16                            |
| 13                            | 2472                          | 26/8                          | 12                            |
| 13                            | 2472                          | 52/40                         | 14                            |
| 13                            | 2472                          | 106/54                        | 16                            |

## CE -5GHz band

802.11a (CE)

| 802.11a - WLAN 5GHz   | 802.11a - WLAN 5GHz   | 802.11a - WLAN 5GHz   |
|-----------------------|-----------------------|-----------------------|
| Channel No.           | Frequency (MHz)       | Power Setting         |
| 36                    | 5180                  | 15                    |
| 64                    | 5320                  | 15                    |
| 100                   | 5500                  | 15                    |
| 140                   | 5700                  | 15                    |

802.11n (CE)

| 802.11n - WLAN 5GHz   | 802.11n - WLAN 5GHz   | 802.11n - WLAN 5GHz   |
|-----------------------|-----------------------|-----------------------|
| Channel No.           | Frequency (MHz)       | Power Setting         |
| 36                    | 5180                  | 15                    |
| 64                    | 5320                  | 15                    |
| 100                   | 5500                  | 15                    |
| 140                   | 5700                  | 15                    |

802.11ac VHT (CE)

| 802.11ac VHT20 - WLAN 5GHz   | 802.11ac VHT20 - WLAN 5GHz   | 802.11ac VHT20 - WLAN 5GHz   |
|------------------------------|------------------------------|------------------------------|
| Channel No.                  | Frequency (MHz)              | Power Setting                |
| 36                           | 5180                         | 15                           |
| 64                           | 5320                         | 15                           |
| 100                          | 5500                         | 15                           |
| 140                          | 5700                         | 15                           |

802.11ax HE (CE)

| 802.11ax HE20 - WLAN 5GHz   | 802.11ax HE20 - WLAN 5GHz   | 802.11ax HE20 - WLAN 5GHz   | 802.11ax HE20 - WLAN 5GHz   |
|-----------------------------|-----------------------------|-----------------------------|-----------------------------|
| Channel No.                 | Frequency (MHz)             | RU config.                  | Power Setting               |
| 36                          | 5180                        | full                        | 15                          |
| 36                          | 5180                        | 26/0                        | 10                          |
| 36                          | 5180                        | 52/37                       | 12                          |
| 36                          | 5180                        | 106/53                      | 15                          |
| 64                          | 5320                        | full                        | 15                          |
| 64                          | 5320                        | 26/8                        | 10                          |
| 64                          | 5320                        | 52/40                       | 12                          |
| 64                          | 5320                        | 106/54                      | 15                          |
| 100                         | 5500                        | full                        | 15                          |
| 100                         | 5500                        | 26/0                        | 10                          |
| 100                         | 5500                        | 52/37                       | 12                          |
| 100                         | 5500                        | 106/53                      | 15                          |
| 140                         | 5700                        | full                        | 15                          |
|                             |                             | 26/8                        | 10                          |
|                             |                             | 52/40                       | 12                          |
|                             |                             | 106/54                      | 15                          |

## CE -5.8GHz band

802.11a (CE)

| 802.11a - WLAN 5.8GHz   | 802.11a - WLAN 5.8GHz   | 802.11a - WLAN 5.8GHz   |
|-------------------------|-------------------------|-------------------------|
| Channel No.             | Frequency (MHz)         | Power Setting           |
| 149                     | 5745                    | 8                       |
| 161                     | 5805                    | 8                       |
| 173                     | 5865                    | 8                       |

802.11n (CE)

| 802.11n - WLAN 5.8GHz   | 802.11n - WLAN 5.8GHz   | 802.11n - WLAN 5.8GHz   |
|-------------------------|-------------------------|-------------------------|
| Channel No.             | Frequency (MHz)         | Power Setting           |
| 149                     | 5745                    | 8                       |
| 161                     | 5805                    | 8                       |
| 173                     | 5865                    | 8                       |

802.11ac VHT (CE)

| 802.11ac VHT20 - WLAN 5.8GHz   | 802.11ac VHT20 - WLAN 5.8GHz   | 802.11ac VHT20 - WLAN 5.8GHz   |
|--------------------------------|--------------------------------|--------------------------------|
| Channel No.                    | Frequency (MHz)                | Power Setting                  |
| 149                            | 5745                           | 8                              |
| 161                            | 5805                           | 8                              |
| 173                            | 5865                           | 8                              |

802.11ax HE (CE)

| 802.11ax HE20 - WLAN 5.8GHz   | 802.11ax HE20 - WLAN 5.8GHz   | 802.11ax HE20 - WLAN 5.8GHz   | 802.11ax HE20 - WLAN 5.8GHz   |
|-------------------------------|-------------------------------|-------------------------------|-------------------------------|
| Channel No.                   | Frequency (MHz)               | RU config.                    | Power Setting                 |
| 149                           | 5745                          | full                          | 8                             |
| 149                           | 5745                          | 26/0                          | 8                             |
| 149                           | 5745                          | 52/37                         | 8                             |
| 149                           | 5745                          | 106/53                        | 8                             |
| 161                           | 5805                          | full                          | 8                             |

| 802.11ax HE20 - WLAN 5.8GHz   | 802.11ax HE20 - WLAN 5.8GHz   | 802.11ax HE20 - WLAN 5.8GHz   | 802.11ax HE20 - WLAN 5.8GHz   |
|-------------------------------|-------------------------------|-------------------------------|-------------------------------|
| Channel No.                   | Channel No.                   | Channel No.                   | Channel No.                   |
| 173                           | 5865                          | full                          | 8                             |
| 173                           | 5865                          | 26/8                          | 8                             |
| 173                           | 5865                          | 52/40                         | 8                             |
| 173                           | 5865                          | 106/54                        | 8                             |

## 14.3.  Japan

## Japan -2.4GHz band

802.11b (Japan)

| 802.11b - WLAN 2.4GHz   | 802.11b - WLAN 2.4GHz   | 802.11b - WLAN 2.4GHz   |
|-------------------------|-------------------------|-------------------------|
| Channel No.             | Frequency (MHz)         | Power Setting           |
| 1                       | 2412                    | 18                      |
| 7                       | 2442                    | 18                      |
| 13                      | 2472                    | 18                      |
| 14                      | 2484                    | 18                      |

## 802.11g/n (Japan)

| 802.11g/n - WLAN 2.4GHz   | 802.11g/n - WLAN 2.4GHz   | 802.11g/n - WLAN 2.4GHz   |
|---------------------------|---------------------------|---------------------------|
| Channel No.               | Frequency (MHz)           | Power Setting             |
| 1                         | 2412                      | 18                        |
| 7                         | 2442                      | 18                        |
| 13                        | 2472                      | 18                        |

802.11ax HE (Japan)

| 802.11ax HE20 - WLAN 2.4GHz   | 802.11ax HE20 - WLAN 2.4GHz   | 802.11ax HE20 - WLAN 2.4GHz   | 802.11ax HE20 - WLAN 2.4GHz   |
|-------------------------------|-------------------------------|-------------------------------|-------------------------------|
| Channel No.                   | Frequency (MHz)               | RU config.                    | Power Setting                 |
| 1                             | 2412                          | full                          | 16                            |
| 7                             | 2442                          | full                          | 16                            |
| 13                            | 2472                          | full                          | 16                            |

## Japan -5GHz band

802.11a/n/ac VHT/ax HE (Japan)

| 802.11a/n/ac VHT20/ax HE20 - WLAN 5GHz   | 802.11a/n/ac VHT20/ax HE20 - WLAN 5GHz   | 802.11a/n/ac VHT20/ax HE20 - WLAN 5GHz   |
|------------------------------------------|------------------------------------------|------------------------------------------|
| Channel No.                              | Frequency (MHz)                          | Power Setting                            |
| 36                                       | 5180                                     | 13                                       |
| 44                                       | 5220                                     | 13                                       |
| 48                                       | 5240                                     | 13                                       |
| 52                                       | 5260                                     | 13                                       |
| 60                                       | 5300                                     | 13                                       |
| 64                                       | 5320                                     | 13                                       |
| 100                                      | 5500                                     | 13                                       |
| 116                                      | 5600                                     | 13                                       |
| 140                                      | 5700                                     | 13                                       |
| 144                                      | 5720                                     | 13                                       |

## 14.4.  Korea (KC)

## Korea -2.4GHz band

802.11b/g/n (KC)

| 802.11b/g/n - WLAN 2.4GHz   | 802.11b/g/n - WLAN 2.4GHz   | 802.11b/g/n - WLAN 2.4GHz   |
|-----------------------------|-----------------------------|-----------------------------|
| Channel No.                 | Frequency (MHz)             | Power Setting               |
| 1                           | 2412                        | 17                          |
| 7                           | 2442                        | 17                          |
| 13                          | 2472                        | 17                          |

802.11ax HE (KC)

| 802.11ax HE20 - WLAN 2.4GHz   | 802.11ax HE20 - WLAN 2.4GHz   | 802.11ax HE20 - WLAN 2.4GHz   | 802.11ax HE20 - WLAN 2.4GHz   | 802.11ax HE20 - WLAN 2.4GHz   |
|-------------------------------|-------------------------------|-------------------------------|-------------------------------|-------------------------------|
| Channel No.                   | Frequency (MHz)               | Tone                          | Data Rata                     | Power Setting                 |
| 1                             |                               | 26T                           | MCS0                          | 7                             |
| 1                             |                               | 52T                           | MCS0                          | 9                             |
| 1                             | 2412                          | 106T                          | MCS0                          | 12                            |
| 1                             |                               | 242T                          | MCS0                          | 16                            |
| 1                             |                               | SU                            | MCS0                          | 16                            |
| 7                             | 2442                          | 26T                           | MCS0                          | 7                             |
| 7                             | 2442                          | 52T                           | MCS0                          | 9                             |
| 7                             | 2442                          | 106T                          | MCS0                          | 12                            |
| 7                             | 2442                          | 242T                          | MCS0                          | 16                            |
| 7                             | 2442                          | SU                            | MCS0                          | 16                            |
| 13                            | 2472                          | 26T                           | MCS0                          | 7                             |
| 13                            | 2472                          | 52T                           | MCS0                          | 9                             |
| 13                            | 2472                          | 106T                          | MCS0                          | 12                            |
| 13                            | 2472                          | 242T                          | MCS0                          | 16                            |
| 13                            | 2472                          | SU                            | MCS0                          | 16                            |

## Korea -5GHz band

802.11a (KC)

| 802.11a - WLAN 5GHz   | 802.11a - WLAN 5GHz   | 802.11a - WLAN 5GHz   | 802.11a - WLAN 5GHz   |
|-----------------------|-----------------------|-----------------------|-----------------------|
| Channel No.           | Frequency (MHz)       | Data Rata             | Power Setting         |
| 36                    | 5180                  | 6 Mbps                | 15                    |
| 48                    | 5240                  | 6 Mbps                | 15                    |
| 52                    | 5260                  | 6 Mbps                | 15                    |
| 64                    | 5320                  | 6 Mbps                | 15                    |
| 100                   | 5500                  | 6 Mbps                | 15                    |
| 132                   | 5660                  | 6 Mbps                | 15                    |
| 165                   | 5825                  | 6 Mbps                | 15                    |

802.11n/ac VHT (KC)

| 802.11 n/ac VHT20 - WLAN 5GHz   | 802.11 n/ac VHT20 - WLAN 5GHz   | 802.11 n/ac VHT20 - WLAN 5GHz   | 802.11 n/ac VHT20 - WLAN 5GHz   |
|---------------------------------|---------------------------------|---------------------------------|---------------------------------|
| Channel No.                     | Frequency (MHz)                 | Data Rata                       | Power Setting                   |
| 36                              | 5180                            | MCS0                            | 15                              |
| 48                              | 5240                            | MCS0                            | 15                              |
| 52                              | 5260                            | MCS0                            | 15                              |
| 64                              | 5320                            | MCS0                            | 15                              |
| 100                             | 5500                            | MCS0                            | 15                              |
| 132                             | 5660                            | MCS0                            | 15                              |
| 165                             | 5825                            | MCS0                            | 15                              |

## 802.11ax HE (KC)

| 802.11ax HE20 - WLAN 5GHz   | 802.11ax HE20 - WLAN 5GHz   | 802.11ax HE20 - WLAN 5GHz   | 802.11ax HE20 - WLAN 5GHz   | 802.11ax HE20 - WLAN 5GHz   |
|-----------------------------|-----------------------------|-----------------------------|-----------------------------|-----------------------------|
| Channel No.                 | Frequency (MHz)             | Tone                        | Data Rata                   | Power Setting               |
| 36                          | 5180                        | 26T                         | MCS0                        | 6                           |
| 36                          | 5180                        | 52T                         | MCS0                        | 8                           |
| 36                          | 5180                        | 106T                        | MCS0                        | 11                          |
| 36                          | 5180                        | 242T                        | MCS0                        | 15                          |
| 48                          |                             | SU                          | MCS0                        | 15                          |
|                             | 5240                        | 26T                         | MCS0                        | 6                           |
|                             | 5240                        | 52T                         | MCS0                        | 8                           |
|                             | 5240                        | 106T                        | MCS0                        | 11                          |
|                             | 5240                        | 242T                        | MCS0                        | 15                          |
|                             | 5240                        | SU                          | MCS0                        | 15                          |
| 52                          |                             | 26T                         | MCS0                        | 6                           |
| 52                          |                             | 52T                         | MCS0                        | 8                           |
| 52                          | 5260                        | 106T                        | MCS0                        | 11                          |
| 52                          |                             | 242T                        | MCS0                        | 15                          |
| 52                          |                             | SU                          | MCS0                        | 15                          |
| 64                          |                             | 26T                         | MCS0                        | 6                           |
| 64                          |                             | 52T                         | MCS0                        | 8                           |
| 64                          | 5320                        | 106T                        | MCS0                        | 11                          |
| 64                          |                             | 242T                        | MCS0                        | 15                          |
| 64                          |                             | SU                          | MCS0                        | 15                          |

| 802.11ax HE20 - WLAN 5GHz   | 802.11ax HE20 - WLAN 5GHz   | 802.11ax HE20 - WLAN 5GHz   | 802.11ax HE20 - WLAN 5GHz   | 802.11ax HE20 - WLAN 5GHz   |
|-----------------------------|-----------------------------|-----------------------------|-----------------------------|-----------------------------|
| Channel No.                 | Frequency (MHz)             | Tone                        | Data Rata                   | Power Setting               |
| 100                         |                             | 26T                         | MCS0                        | 6                           |
| 100                         |                             | 52T                         | MCS0                        | 8                           |
| 100                         | 5500                        | 106T                        | MCS0                        | 11                          |
| 100                         |                             | 242T                        | MCS0                        | 15                          |
| 100                         |                             | SU                          | MCS0                        | 15                          |
| 132                         |                             | 26T                         | MCS0                        | 6                           |
| 132                         |                             | 52T                         | MCS0                        | 8                           |
| 132                         | 5660                        | 106T                        | MCS0                        | 11                          |
| 132                         |                             | 242T                        | MCS0                        | 15                          |
| 132                         |                             | SU                          | MCS0                        | 15                          |
|                             |                             | 26T                         | MCS0                        | 6                           |
|                             |                             | 52T                         | MCS0                        | 8                           |
| 165                         | 5825                        | 106T                        | MCS0                        | 11                          |
|                             |                             | 242T                        | MCS0                        | 15                          |
|                             |                             | SU                          | MCS0                        | 15                          |

## 15. Module SAR

## 15.1.  FCC -AN7002Q and AN7002Q-P

If your product requires SAR testing , the SAR certification of the end-product can leverage Raytac's module SAR report - meaning the SAR testing is not required - if the end-product designs comply with the module's test conditions, which are as follows:

- (a) The power settings comply with the AN7002Q and AN7002Q-P power tables.
- (b) The shortest distance between the module antenna and the human body is &gt;= 5mm.

## FCC Maximum SAR (1g) Values Summary

| Mode      |   AN7002Q (W/kg) |   AN7002Q-P (W/kg) |
|-----------|------------------|--------------------|
| 2.4G WLAN |             0.83 |               0.93 |
| 5G WLAN   |             0.67 |               0.73 |

## 15.2.  CE -AN7002Q and AN7002Q-P

I f your product requires SAR testing , the CE SAR certification must be conducted using the final product. Raytac provides the AN7002Q CE SAR reports for reference. The module's CE SAR test conditions are as follows:

- (a) The power settings comply with the AN7002Q and AN7002Q-P power tables.
- (b) The shortest distance between the module antenna and the human body is &gt;= 5mm.

## CE Maximum SAR (10g) Values Summary

| Device    | Antenna Type   | Band         |   Measured SAR (W/kg) |   Reported SAR (W/kg) |   Channel | Position     |
|-----------|----------------|--------------|-----------------------|-----------------------|-----------|--------------|
| AN7002Q   | Chip Antenna   | WLAN 802.11b |                 0.407 |                 0.438 |        13 | Back Surface |
| AN7002Q-P | PCB Antenna    | WLAN 802.11b |                 0.371 |                 0.399 |        13 | Back Surface |

## 16. Notes and cautions

Modules are not designed to last for a lifetime. Like general products, it is expected to be worn out after continuous usage through the years. To assure that product will perform better and last longer, please make sure you:

- A. Follow the guidelines of this document while designing circuit/end-product. Any discrepancy of core Wi-Fi technology and technical specification of IC should refer to definition of Wi-Fi Organization and Nordic Semiconductor as final reference.
- B. Do not supply voltage that is not within range of specification.
- C. Eliminate static electricity at any cost when working with the module as it may cause damage. It is highly recommended adding anti-ESD components to circuit design to prevent damage from real-life ESD events. Anti-ESD methods can be also applied in mechanical design.
- D. Do not expose modules under direct sunlight for long duration. Modules should be kept away from humid and salty air conditions, and any corrosive gasses or substances. Store it within -40 ℃ to +125 ℃ before and after installation.
- E. Avoid any physical shock, intense stress to the module or its surface.
- F. Do not wash the module. No-Clean Paste is used in production. Washing it will oxidize the metal shield and have chemistry reaction with No-Clean Paste. Functions of the module are not guaranteed if it has been washed.

The module is not suitable for life support device or system and not allowed to be used in destructive device or systems in any direct or indirect ways. The customer agrees to indemnify Raytac for any losses when applying modules in applications such as the ones described above.

## 17. Useful links

- ⚫ Nordic infocenter: https://docs.nordicsemi.com/

All the necessary technical files and software development kits of Nordic's chip are on

- this website.
- Nordic DevZone: https://devzone.nordicsemi.com/questions/
- ⚫

A highly recommended website for firmware developer. Interact, discuss and consult with other fellow developers and Nordic's employees to get answers to your questions. The site also includes tutorials in detail to help you get started.

- ⚫ Official page of nRF7002 : https://www.nordicsemi.com/Products/nRF7002
- A brief introduction to nRF7002 and download links for Nordic's developing software and SoftDevices.

## Full l ist of Raytac's Wi-Fi modules

## ⚫ AN7002Q series (QFN package IC)

| Series   | Nordic Solution   | Raytac No.   |   IC Ver. | Antenna        | Size                 | Weight        |
|----------|-------------------|--------------|-----------|----------------|----------------------|---------------|
| AN7002Q  | nRF7002           | AN7002Q      |         1 | Chip Antenna   | 17.1 x 10.8 x 2.1 mm | 0.78 (±0.02g) |
| AN7002Q  | nRF7002           | AN7002Q-P    |         1 | PCB Antenna    | 17.1 x 10.8 x 2.1 mm | 0.79 (±0.02g) |
| AN7002Q  | nRF7002           | AN7002Q-U    |         1 | u.FL Connector | 16.4 x 10.8 x 2.1 mm | 0.85 (±0.02g) |

## Full l ist of Raytac's Bluetooth modules

## ⚫ AN54LQ series (QFN package IC)

| Series   | Nordic Solution   | Raytac No.   |   IC Ver. | Antenna        | RAM    | NVM    |
|----------|-------------------|--------------|-----------|----------------|--------|--------|
| AN54LQ   | nRF54L15          | AN54LQ-15    |         1 | Chip Antenna   | 256 kB | 1.5 MB |
| AN54LQ   | nRF54L10          | AN54LQ-10    |         1 | Chip Antenna   | 192 kB | 1MB    |
| AN54LQ   | nRF54L05          | AN54LQ-05    |         1 | Chip Antenna   | 96 kB  | 0.5MB  |
| AN54LQ-P | nRF54L15          | AN54LQ-P15   |         1 | PCB Antenna    | 256 kB | 1.5 MB |
| AN54LQ-P | nRF54L10          | AN54LQ-P10   |         1 | PCB Antenna    | 192 kB | 1MB    |
| AN54LQ-P | nRF54L05          | AN54LQ-P05   |         1 | PCB Antenna    | 96 kB  | 0.5MB  |
| AN54LQ-U | nRF54L15          | AN54LQ-U15   |         1 | u.FL Connector | 256 kB | 1.5 MB |
| AN54LQ-U | nRF54L10          | AN54LQ-U10   |         1 | u.FL Connector | 192 kB | 1MB    |
| AN54LQ-U | nRF54L05          | AN54LQ-U05   |         1 | u.FL Connector | 96 kB  | 0.5MB  |

## ⚫ AN54LV series (WLCSP package IC)

| Series   | Nordic Solution   | Raytac No.   |   IC Ver. | Antenna                  | RAM    | NVM    |
|----------|-------------------|--------------|-----------|--------------------------|--------|--------|
| AN54LV   | nRF54L15          | AN54LV-15    |         1 | Chip Antenna PCB Antenna | 256 kB | 1.5 MB |
| AN54LV-P | nRF54L15          | AN54LV-P15   |         1 | Chip Antenna PCB Antenna | 256 kB | 1.5 MB |

## ⚫ MDBT53 series (WLCSP package IC)

| Series   | Nordic Solution   | Raytac No.   |   IC Ver. | Antenna        | RAM    | Flash Memory   |
|----------|-------------------|--------------|-----------|----------------|--------|----------------|
| MDBT53   | nRF5340           | MDBT53-1M    |         1 | Chip Antenna   | 512 kB | 1 MB           |
| MDBT53-P | nRF5340           | MDBT53-P1M   |         1 | PCB Antenna    | 512 kB | 1 MB           |
| MDBT53-U | nRF5340           | MDBT53-U1M   |         1 | u.FL Connector | 512 kB | 1 MB           |

## ⚫ MDBT53V series (WLCSP package IC)

| Series    | Nordic Solution   | Raytac No.   |   IC Ver. | Antenna      | RAM    | Flash Memory   |
|-----------|-------------------|--------------|-----------|--------------|--------|----------------|
| MDBT53V   | nRF5340           | MDBT53V-1M   |         1 | Chip Antenna | 512 kB | 1 MB           |
| MDBT53V-P | nRF5340           | MDBT53V-P1M  |         1 | PCB Antenna  | 512 kB | 1 MB           |

## ⚫ MDBT50 series (QFN package IC)

| Series   | Nordic Solution   | Raytac No.   |   IC Ver. | Antenna      | RAM    | Flash Memory   |
|----------|-------------------|--------------|-----------|--------------|--------|----------------|
| MDBT50   | nRF52820          | MDBT50-256R  |         1 | Chip Antenna | 32 kB  | 256 kB         |
| MDBT50   | nRF52833          | MDBT50-512K  |         1 | Chip Antenna | 128 kB | 512 kB         |
| MDBT50-P | nRF52820          | MDBT50-P256R |         1 | PCB Antenna  | 32 kB  | 256 kB         |
| MDBT50-P | nRF52833          | MDBT50-P512K |         1 | PCB Antenna  | 128 kB | 512 kB         |

## ⚫ MDBT50Q series (aQFN package IC)

| Series    | Nordic Solution   | Raytac No.    | IC Ver.   | Antenna        | RAM    | Flash Memory   |
|-----------|-------------------|---------------|-----------|----------------|--------|----------------|
| MDBT50Q   | nRF52840          | MDBT50Q-1MEN  | 3         | Chip Antenna   | 256 kB | 1 MB           |
| MDBT50Q   | nRF52840          | MDBT50Q-1MV2  | 2         | Chip Antenna   | 256 kB | 1 MB           |
| MDBT50Q   | nRF52833          | MDBT50Q-512K  | 1         | Chip Antenna   | 128 kB | 512 kB         |
| MDBT50Q-P | nRF52840          | MDBT50Q-P1MEN | 3         | PCB Antenna    | 256 kB | 1 MB           |
| MDBT50Q-P | nRF52840          | MDBT50Q-P1MV2 | 2         | PCB Antenna    | 256 kB | 1 MB           |
| MDBT50Q-P | nRF52833          | MDBT50Q-P512K | 1         | PCB Antenna    | 128 kB | 512 kB         |
| MDBT50Q-U | nRF52840          | MDBT50Q-U1MEN | 3         | u.FL Connector | 256 kB | 1 MB           |
| MDBT50Q-U | nRF52840          | MDBT50Q-U1MV2 | 2         | u.FL Connector | 256 kB | 1 MB           |
| MDBT50Q-U | nRF52833          | MDBT50Q-U512K | 1         | u.FL Connector | 128 kB | 512 kB         |
| Dongle    | nRF52840          | MDBT50Q-RX    | 1, 2      | PCB Antenna    | 256 kB | 1 MB           |
| Dongle    |                   | MDBT50Q-CX-40 | 1         | PCB Antenna    | 256 kB | 1 MB           |
| Dongle    | nRF52833          | MDBT50Q-CX-33 | 1         | PCB Antenna    | 128 kB | 512 kB         |

## ⚫ MDBT42T series (WLCSP package IC)

| Series    | Nordic Solution   | Raytac No.    | IC Ver.   | Antenna                  | RAM   | Flash Memory   |
|-----------|-------------------|---------------|-----------|--------------------------|-------|----------------|
| MDBT42T   | nRF52805          | MDBT42T-192K  | 1         | Chip Antenna PCB Antenna | 24 kB | 192 kB         |
| MDBT42T-P |                   | MDBT42T-P192K |           |                          |       |                |

## ⚫ MDBT42TV series (WLCSP package IC)

| Series     | Nordic Solution   | Raytac No.     | IC Ver.   | Antenna          | RAM   | Flash Memory   |
|------------|-------------------|----------------|-----------|------------------|-------|----------------|
| MDBT42TV   | nRF52805          | MDBT42TV-192K  | 1         | Chip Antenna PCB | 24 kB | 192 kB         |
| MDBT42TV-P |                   | MDBT42TV-P192K |           | Antenna          |       |                |

## ⚫ MDBT42 series (WLCSP package IC)

| Series   | Nordic Solution   | Raytac No.     |   IC Ver. | Antenna                  | RAM   | Flash Memory   |
|----------|-------------------|----------------|-----------|--------------------------|-------|----------------|
| MDBT42   | nRF52832          | MDBT42-512KV2  |         2 | Chip Antenna PCB Antenna | 64 kB | 512 kB         |
| MDBT42-P | nRF52832          | MDBT42-P512KV2 |         2 |                          | 64 kB | 512 kB         |

## ⚫ MDBT42V series (WLCSP package IC)

| Series    | Nordic Solution   | Raytac No.      |   IC Ver. | Antenna                  | RAM   | Flash Memory   |
|-----------|-------------------|-----------------|-----------|--------------------------|-------|----------------|
| MDBT42V   | nRF52832          | MDBT42V-512KV2  |         2 | Chip Antenna PCB Antenna | 64 kB | 512 kB         |
| MDBT42V-P | nRF52832          | MDBT42V-P512KV2 |         2 |                          | 64 kB | 512 kB         |

## ⚫ MDBT42Q series (QFN package IC)

| Series    | Nordic Solution   | Raytac No.      |   IC Ver. | Antenna        | RAM   | Flash Memory   |
|-----------|-------------------|-----------------|-----------|----------------|-------|----------------|
| MDBT42Q   | nRF52832          | MDBT42Q-512KEN  |         3 | Chip Antenna   | 64 kB | 512 kB         |
| MDBT42Q   | nRF52832          | MDBT42Q-512KV2  |         2 | Chip Antenna   | 64 kB | 512 kB         |
| MDBT42Q   | nRF52810          | MDBT42Q-192KV2  |         2 | Chip Antenna   | 24 kB | 192 kB         |
| MDBT42Q   | nRF52811          | MDBT42Q-192KL   |         1 | Chip Antenna   | 24 kB | 192 kB         |
| MDBT42Q-P | nRF52832          | MDBT42Q-P512KEN |         3 | PCB Antenna    | 64 kB | 512 kB         |
| MDBT42Q-P | nRF52832          | MDBT42Q-P512KV2 |         2 | PCB Antenna    | 64 kB | 512 kB         |
| MDBT42Q-P | nRF52810          | MDBT42Q-P192KV2 |         2 | PCB Antenna    | 24 kB | 192 kB         |
| MDBT42Q-P | nRF52811          | MDBT42Q-P192KL  |         1 | PCB Antenna    | 24 kB | 192 kB         |
| MDBT42Q-U | nRF52832          | MDBT42Q-U512KEN |         3 | u.FL Connector | 64 kB | 512 kB         |
| MDBT42Q-U | nRF52832          | MDBT42Q-U512KV2 |         2 | u.FL Connector | 64 kB | 512 kB         |

## ⚫ MDBT40 series

| Series   | Nordic Solution   | Raytac No.     |   IC Ver. | Antenna      | RAM   | Flash Memory   |
|----------|-------------------|----------------|-----------|--------------|-------|----------------|
| MDBT40   | nRF51822          | MDBT40-256V3   |         3 | Chip Antenna | 16 kB | 256 kB         |
| MDBT40   | nRF51822          | MDBT40-256RV3  |         3 | Chip Antenna | 32 kB | 256 kB         |
| MDBT40-P | nRF51822          | MDBT40-P256V3  |         3 | PCB Antenna  | 16 kB | 256 kB         |
| MDBT40-P | nRF51822          | MDBT40-P256RV3 |         3 | PCB Antenna  | 32 kB | 256 kB         |

## Release note

- ⚫ 2025/07/21 Version 1.0: 1 st  release