S7

LSM6DSOX

<!-- image -->

LGA-14L

(2.5 x 3.0 x 0.83 mm) typ.

<!-- image -->

## Product status link

LSM6DSOX

<!-- image -->

| Product summary        | Product summary               | Product summary               |
|------------------------|-------------------------------|-------------------------------|
| Order code             | LSM6DSOX                      | LSM6DSOXTR                    |
| Temperature range [°C] | -40 to +85                    | -40 to +85                    |
| Package                | LGA-14L (2.5 x 3.0 x 0.83 mm) | LGA-14L (2.5 x 3.0 x 0.83 mm) |
| Packing                | Tray                          | Tape and reel                 |

## Product resources

AN5272 (device application note)

AN5273 (finite state machine)

AN5259 (machine learning core)

TN0018 (design and soldering)

<!-- image -->

## LSM6DSOX

## Datasheet

## 6-axis IMU (inertial measurement unit) with embedded AI: always-on 3-axis accelerometer and 3-axis gyroscope

## Features

- Supply current: 0.55 mA in combo high-performance mode
- 'Always-on" experience with low power consumption for both accelerometer and gyroscope
- Smart FIFO up to 9 KB
- Android compliant
- ±2/±4/±8/±16 g full scale
- ±125/±250/±500/±1000/±2000 dps full scale
- Analog supply voltage: 1.71 V to 3.6 V
- Independent IO supply (1.62 V)
- Compact footprint: 2.5 mm x 3 mm x 0.83 mm
- SPI / I²C &amp; MIPI I3C SM  serial interface with main processor data synchronization
- Auxiliary SPI for OIS data output for gyroscope and accelerometer
- OIS configurable from aux SPI, primary interface (SPI / I²C &amp; MIPI I3C SM )
- Advanced pedometer, step detector, and step counter
- Significant motion detection, tilt detection
- Standard interrupts: free-fall, wake-up, 6D/4D orientation, click and doubleclick
- Programmable finite state machine: accelerometer, gyroscope, and external sensors
- Machine learning core
- S4S data synchronization
- Embedded temperature sensor
- ECOPACK and RoHS compliant

## Applications

- Motion tracking and gesture detection
- Sensor hub
- Indoor navigation
- IoT and connected devices
- Smart power saving for handheld devices
- EIS and OIS for camera applications
- Vibration monitoring and compensation

## Description

The LSM6DSOX is a 6-axis IMU (inertial measurement unit) system-in-package featuring a 3-axis digital accelerometer and a 3-axis digital gyroscope, boosting performance at 0.55 mA in high-performance mode and enabling always-on lowpower features for an optimal motion experience for the consumer.

<!-- image -->

DS12814 - Rev 4

The LSM6DSOX supports the main OS requirements, offering real, virtual, and batch sensors with 9 KB for dynamic data batching. ST's family of MEMS sensor modules leverages the robust and mature manufacturing processes already used for the production of micromachined accelerometers and gyroscopes. The various sensing elements are manufactured using specialized micromachining processes, while the IC interfaces are developed using CMOS technology that allows the design of a dedicated circuit, which is trimmed to better match the characteristics of the sensing element.

The LSM6DSOX has a full-scale acceleration range of ±2/±4/±8/±16 g and an angular rate range of ±125/±250/±500/±1000/±2000 dps.

The LSM6DSOX fully supports EIS and OIS applications as the module includes a dedicated configurable signal processing path for the OIS and auxiliary SPI, configurable for both the gyroscope and accelerometer. The LSM6DSOX OIS can be configured from the auxiliary SPI and primary interface (SPI / I²C &amp; MIPI I3C SM  ).

High robustness to mechanical shock makes the LSM6DSOX the preferred choice of system designers for the creation and manufacturing of reliable products. The LSM6DSOX is available in a plastic, land grid array (LGA) package.

<!-- image -->

## 1 Overview

The LSM6DSOX is a system-in-package featuring a high-performance 3-axis digital accelerometer and 3-axis digital gyroscope.

The LSM6DSOX delivers best-in-class motion sensing that can detect orientation and gestures in order to empower application developers and consumers with features and capabilities that are more sophisticated than simply orienting their devices to portrait and landscape mode.

The event-detection interrupts enable efficient and reliable motion tracking and contextual awareness, implementing hardware recognition of free-fall events, 6D orientation, click and double-click sensing, activity or inactivity, stationary/motion detection, and wake-up events.

The LSM6DSOX supports the main OS requirements, offering real, virtual, and batch mode sensors. In addition, the LSM6DSOX can efficiently run the sensor-related features specified in Android, saving power and enabling faster reaction time. In particular, the LSM6DSOX has been designed to implement hardware features such as significant motion detection, stationary/motion detection, tilt, pedometer functions, timestamping and to support the data acquisition of an external magnetometer.

The LSM6DSOX offers hardware flexibility to connect the pins with different mode connections to external sensors to expand functionalities such as adding a sensor hub, auxiliary SPI, and so forth.

Up to 9 KB of FIFO with compression and dynamic allocation of significant data (that is, external sensors, timestamp, etc.) allows overall power saving of the system.

Like the entire portfolio of MEMS sensor modules, the LSM6DSOX leverages the robust and mature in-house manufacturing processes already used for the production of micromachined accelerometers and gyroscopes. The various sensing elements are manufactured using specialized micromachining processes, while the IC interfaces are developed using CMOS technology that allows the design of a dedicated circuit, which is trimmed to better match the characteristics of the sensing element.

The LSM6DSOX is available in a small plastic, land grid array (LGA) package of 2.5 x 3.0 x 0.83 mm to address ultracompact solutions.

DS12814 - Rev 4

<!-- image -->

## 2 Embedded low-power features

The LSM6DSOX has been designed to be fully compliant with Android, featuring the following on-chip functions:

- 9 KB data buffering, data can be compressed two or three times
- -100% efficiency with flexible configurations and partitioning
- -Possibility to store timestamp
- Event-detection interrupts (fully configurable)
- -Free-fall
- -Wake-up
- -6D orientation
- -Click and double-click sensing
- -Activity/inactivity recognition
- -Stationary/motion detection
- Specific IP blocks with negligible power consumption and high-performance
- -Pedometer functions: step detector and step counters
- -Tilt
- -Significant motion detection
- -Finite state machine (FSM) for accelerometer, gyroscope, and external sensors
- -Machine learning core (MLC)
- Sensor hub
- -Up to six total sensors: two internal (accelerometer and gyroscope) and four external sensors
- S4S data rate synchronization with external trigger for reduced sensor access and enhanced fusion

## 2.1 Tilt detection

The tilt function helps to detect activity change and has been implemented in hardware using only the accelerometer to achieve targets of both ultralow power consumption and robustness during the short duration of dynamic accelerations.

The tilt function is based on a trigger of an event each time the device's tilt changes and can be used with different scenarios, for example:

- Triggers when the phone is in a front pants pocket and the user goes from sitting to standing or standing to sitting
- Does not trigger when the phone is in a front pants pocket and the user is walking, running, or going upstairs

## 2.2 Significant motion detection

The significant motion detection (SMD) function generates an interrupt when a 'significant motion', that could be due to a change in user location, is detected. In the LSM6DSOX device this function has been implemented in hardware using only the accelerometer.

The SMD functionality can be used in location-based applications in order to receive a notification indicating when the user is changing location.

DS12814 - Rev 4

<!-- image -->

No

+(

START STATE

Yes

STATE #1

Condition 1 satisfied?

## 2.3 Finite state machine

The LSM6DSOX can be configured to generate interrupt signals activated by user-defined motion patterns. To do this, up to 16 embedded finite state machines can be programmed independently for motion detection such as glance gestures, absolute wrist tilt, shake and double-shake detection.

## Definition of finite state machine

A state machine is a mathematical abstraction used to design logic connections. It is a behavioral model composed of a finite number of states and transitions between states, similar to a flow chart in which one can inspect the way logic runs when certain conditions are met. The state machine begins with a start state, goes to different states through transitions dependent on the inputs, and can finally end in a specific state (called stop state). The current state is determined by the past states of the system. The following figure shows a generic state machine.

Figure 1. Generic state machine

<!-- image -->

## Finite state machine in the LSM6DSOX

The LSM6DSOX works as a combo accelerometer-gyroscope sensor, generating acceleration and angular rate output data. It is also possible to connect an external sensor (magnetometer) by using the sensor hub feature (mode 2). These data can be used as the input of up to 16 programs in the embedded finite state machine (Figure 2. State machine in the LSM6DSOX).

All 16 finite state machines are independent: each one has its dedicated memory area and it is independently executed. An interrupt is generated when the end state is reached or when some specific command is performed.

Figure 2. State machine in the LSM6DSOX

<!-- image -->

<!-- image -->

## 2.4 Machine learning core

The LSM6DSOX embeds a dedicated core for machine learning processing that provides system flexibility, allowing some algorithms run in the application processor to be moved to the MEMS sensor with the advantage of consistent reduction in power consumption.

Machine learning core logic allows identifying if a data pattern (for example motion, pressure, temperature, magnetic data, and so forth) matches a user-defined set of classes. Typical examples of applications could be activity detection like running, walking, driving, and so forth.

The LSM6DSOX machine learning core works on data patterns coming from the accelerometer and gyroscope sensors, but it is also possible to connect and process external sensor data (like magnetometer) by using the sensor hub feature (mode 2).

The input data can be filtered using a dedicated configurable computation block containing filters and features computed in a fixed time window defined by the user.

Machine learning processing is based on logical processing composed of a series of configurable nodes characterized by "if-then-else" conditions where the "feature" values are evaluated against defined thresholds.

Figure 3. Machine learning core in the LSM6DSOX

<!-- image -->

The LSM6DSOX can be configured to run up to eight flows simultaneously and independently and every flow can generate up to 16 results. The total number of nodes can be up to 256.

The results of the machine learning processing are available in dedicated output registers readable from the application processor at any time.

The LSM6DSOX machine learning core can be configured to generate an interrupt when a change in the result occurs.

DS12814 - Rev 4

<!-- image -->

## 3

## Pin description

<!-- image -->

Direction of detectable acceleration (top view)

<!-- image -->

Figure 4. Pin connections

<!-- image -->

P

Direction of detectable angular rate (top view)

<!-- image -->

## 3.1 Pin connections

The LSM6DSOX offers flexibility to connect the pins in order to have four different mode connections and functionalities. In detail:

- Mode 1 : I²C / MIPI I3C SM  slave interface or SPI (3- and 4-wire) serial interface is available;
- Mode 2 : I²C / MIPI I3C SM  slave interface or SPI (3- and 4-wire) serial interface and I²C master interface for external sensor connections are available;
- Mode 3: I²C / MIPI I3C SM  slave interface or SPI (3- and 4-wire) serial interface is available for the application processor interface while an auxiliary SPI (3- and 4-wire) serial interface for external sensor connections is available for the gyroscope ONLY;
- Mode 4: I²C / MIPI I3C SM  slave interface or SPI (3- and 4-wire) serial interface is available for the application processor interface while an auxiliary SPI (3- and 4-wire) serial interface for external sensor connections is available for the accelerometer and gyroscope.

Figure 5. LSM6DSOX connection modes

<!-- image -->

<!-- image -->

<!-- image -->

In the following table, each mode is described for the pin connections and function.

Table 1. Pin description

|   Pin# | Name      | Mode 1 function                                                                                                                                             | Mode 2 function                                                                                                                                             | Mode 3 / mode 4 function                                                                                                                                    |
|--------|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
|      1 | SDO/SA0   | SPI 4-wire interface serial data output (SDO) I²C least significant bit of the device address (SA0)                                                         | SPI 4-wire interface serial data output (SDO) I²C least significant bit of the device address (SA0)                                                         | SPI 4-wire interface serial data output (SDO) I²C least significant bit of the device address (SA0)                                                         |
|      2 | SDx       | Connect to VDDIO or GND                                                                                                                                     | I²C master serial data (MSDA)                                                                                                                               | Auxiliary SPI 3/4-wire interface serial data input (SDI) and SPI 3-wire serial data output (SDO)                                                            |
|      3 | SCx       | Connect to VDDIO or GND                                                                                                                                     | I²C master serial clock (MSCL)                                                                                                                              | Auxiliary SPI 3/4-wire interface serial port clock (SPC_Aux)                                                                                                |
|      4 | INT1      | Programmable interrupt in I²C and SPI                                                                                                                       | Programmable interrupt in I²C and SPI                                                                                                                       | Programmable interrupt in I²C and SPI                                                                                                                       |
|      5 | VDDIO (1) | Power supply for I/O pins                                                                                                                                   | Power supply for I/O pins                                                                                                                                   | Power supply for I/O pins                                                                                                                                   |
|      6 | GND       | 0 V supply                                                                                                                                                  | 0 V supply                                                                                                                                                  | 0 V supply                                                                                                                                                  |
|      7 | GND       | 0 V supply                                                                                                                                                  | 0 V supply                                                                                                                                                  | 0 V supply                                                                                                                                                  |
|      8 | VDD (1)   | Power supply                                                                                                                                                | Power supply                                                                                                                                                | Power supply                                                                                                                                                |
|      9 | INT2      | Programmable interrupt 2 (INT2) / Data enabled (DEN)                                                                                                        | Programmable interrupt 2 (INT2) / Data enabled (DEN) / I²C master external synchronization signal (MDRDY)                                                   | Programmable interrupt 2 (INT2) / Data enabled (DEN)                                                                                                        |
|     10 | OCS_Aux   | Leave unconnected (2)                                                                                                                                       | Leave unconnected (2)                                                                                                                                       | Auxiliary SPI 3/4-wire interface enabled                                                                                                                    |
|     11 | SDO_Aux   | Connect to VDDIO or leave unconnected (2)                                                                                                                   | Connect to VDDIO or leave unconnected (2)                                                                                                                   | Auxiliary SPI 3-wire interface: leave unconnected (2) Auxiliary SPI 4-wire interface: serial data output (SDO_Aux)                                          |
|     12 | CS        | I²C / MIPI I3C SM / SPI mode selection (1: SPI idle mode / I²C / MIPI I3C SM communication enabled; 0: SPI communication mode / I²C / MIPI I3C SM disabled) | I²C / MIPI I3C SM / SPI mode selection (1: SPI idle mode / I²C / MIPI I3C SM communication enabled; 0: SPI communication mode / I²C / MIPI I3C SM disabled) | I²C / MIPI I3C SM / SPI mode selection (1: SPI idle mode / I²C / MIPI I3C SM communication enabled; 0: SPI communication mode / I²C / MIPI I3C SM disabled) |
|     13 | SCL       | I²C / MIPI I3C SM serial clock (SCL) SPI serial port clock (SPC)                                                                                            | I²C / MIPI I3C SM serial clock (SCL) SPI serial port clock (SPC)                                                                                            | I²C / MIPI I3C SM serial clock (SCL) SPI serial port clock (SPC)                                                                                            |
|     14 | SDA       | I²C / MIPI I3C SM serial data (SDA) SPI serial data input (SDI) 3-wire interface serial data output                                                         | I²C / MIPI I3C SM serial data (SDA) SPI serial data input (SDI) 3-wire interface serial data output                                                         | I²C / MIPI I3C SM serial data (SDA) SPI serial data input (SDI) 3-wire interface serial data                                                                |

1. Recommended 100 nF filter capacitor.

2. Leave pin electrically unconnected and soldered to PCB.

DS12814 -

Rev 4

<!-- image -->

<!-- image -->

## 4 Module specifications

## 4.1 Mechanical characteristics

@VDD = 1.8 V, T = 25°C, unless otherwise noted.

Table 2. Mechanical characteristics

| Symbol   | Parameter                                                       | Test conditions     | Min.   | Typ. (1)   | Max.   | Unit      |
|----------|-----------------------------------------------------------------|---------------------|--------|------------|--------|-----------|
|          |                                                                 |                     |        | ±2         |        |           |
| LA_FS    | Linear acceleration measurement range                           |                     |        | ±4         |        | g         |
|          |                                                                 |                     |        | ±8         |        | g         |
|          |                                                                 |                     |        | ±16        |        |           |
|          |                                                                 |                     |        | ±125       |        |           |
|          |                                                                 |                     |        | ±250       |        | dps       |
| G_FS     | Angular rate measurement range                                  |                     |        | ±500       |        | dps       |
| G_FS     |                                                                 |                     |        | ±1000      |        | dps       |
| G_FS     |                                                                 |                     |        | ±2000      |        |           |
| LA_So    | Linear acceleration sensitivity (2)                             | FS = ±2 g           |        | 0.061      |        | m g /LSB  |
|          |                                                                 | FS = ±4 g           |        | 0.122      |        | m g /LSB  |
|          |                                                                 | FS = ±8 g           |        | 0.244      |        | m g /LSB  |
|          |                                                                 | FS = ±16 g          |        | 0.488      |        | m g /LSB  |
| G_So     | Angular rate sensitivity (2)                                    | FS = ±125 dps       |        | 4.375      |        | mdps/LSB  |
| G_So     |                                                                 | FS = ±250 dps       |        | 8.75       |        | mdps/LSB  |
| G_So     |                                                                 | FS = ±500 dps       |        | 17.50      |        |           |
| G_So     |                                                                 | FS = ±1000 dps      |        | 35         |        |           |
| G_So     |                                                                 | FS = ±2000 dps      |        | 70         |        |           |
| G_So%    | Sensitivity tolerance (3)                                       | at component level  |        | ±1         |        | %         |
| LA_SoDr  | Linear acceleration sensitivity change vs. temperature (4)      | from -40°C to +85°C |        | ±0.01      |        | %/°C      |
| G_SoDr   | Angular rate sensitivity change vs. temperature (4)             | from -40°C to +85°C |        | ±0.007     |        | %/°C      |
| LA_TyOff | Linear acceleration zero- g level offset accuracy (5)           |                     |        | ±20        |        | m g       |
| G_TyOff  | Angular rate zero-rate level (5)                                |                     |        | ±1         |        | dps       |
| LA_OffDr | Linear acceleration zero- g level change vs. temperature (4)    |                     |        | ±0.1       |        | m g /°C   |
| G_OffDr  | Angular rate typical zero-rate level change vs. temperature (4) |                     |        | ±0.010     |        | dps/°C    |
| Rn       | Rate noise density in high-performance mode (6)                 |                     |        | 3.8        |        | mdps/√Hz  |
| RnRMS    | Gyroscope RMS noise in normal/low-power mode (7)                |                     |        | 75         |        | mdps      |
| An       | (8)                                                             | FS = ±2 g           |        | 70         |        | µ g /√Hz  |
|          | Acceleration noise density in high-performance mode             | FS = ±4 g           |        | 75         |        | µ g /√Hz  |
|          |                                                                 | FS = ±8 g           |        | 80         |        | µ g /√Hz  |
|          |                                                                 | FS = ±16 g          |        | 110        |        | µ g /√Hz  |
| RMS      |                                                                 | FS = ±2 g           |        | 1.8        |        | m g (RMS) |
|          | Acceleration RMS noise in normal/low-power mode (9) (10)        | FS = ±4 g           |        | 2.0        |        | m g (RMS) |
|          |                                                                 | FS = ±8 g           |        | 2.4        |        | m g (RMS) |

DS12814 - Rev 4

page 10/182

<!-- image -->

## LSM6DSOX

## Module specifications

| Symbol   | Parameter                                                                               | Test conditions   | Min.   | Typ. (1)                                           | Max.   | Unit      |
|----------|-----------------------------------------------------------------------------------------|-------------------|--------|----------------------------------------------------|--------|-----------|
| RMS      | Acceleration RMS noise in normal/low-power mode (9) (10)                                | FS = ±16 g        |        | 3.0                                                |        | m g (RMS) |
| RMS      | Acceleration RMS noise in ultralow-power mode (9)(10)                                   | FS = ±2 g         |        | 5.5                                                |        | m g (RMS) |
| LA_ODR   | Linear acceleration output data rate                                                    |                   |        | 1.6 (11) 12.5 26 52 104 208 416 833 1666 3332 6664 |        | Hz        |
| G_ODR    | Angular rate output data rate Linear acceleration self-test output change (12)(13) (14) |                   | 50     | 208 416 833 1666 3332 6664                         | 1700   | m g       |
| Vst      | Angular rate self-test output change (15)(16)                                           |                   | 20     |                                                    | 80     | dps       |
| Vst      |                                                                                         | FS = ±250 dps     |        |                                                    |        |           |
| Vst      |                                                                                         | FS = ±2000 dps    | 150    |                                                    | 700    | dps       |
| Top      | Operating temperature range                                                             |                   | -40    |                                                    | +85    | °C        |

1. Typical specifications are not guaranteed.

2. Sensitivity values after factory calibration test and trimming.
3. Subject to change.
4. Measurements are performed in a uniform temperature setup and they are based on characterization data in a limited number of samples. Not measured during final test for production.
5. Values after factory calibration test and trimming.
6. Gyroscope rate noise density in high-performance mode is independent of the ODR and FS setting.
7. Gyroscope RMS noise in normal/low-power mode is independent of the ODR and FS setting.
8. Accelerometer noise density in high-performance mode is independent of the ODR.
9. Accelerometer RMS noise in normal/low-power/ultralow-power mode is independent of the ODR.
10. Noise RMS related to BW = ODR/2.
11. This ODR is available when the accelerometer is in low-power mode.
12. The sign of the linear acceleration self-test output change is defined by the STx\_XL bits in a dedicated register for all axes.
13. The linear acceleration self-test output change is defined with the device in stationary condition as the absolute value of: OUTPUT[LSb] (self-test enabled) - OUTPUT[LSb] (self-test disabled). 1LSb = 0.061 mg at ±2 g full scale.
14. Accelerometer self-test limits are full-scale independent.
15. The sign of the angular rate self-test output change is defined by the STx\_G bits in a dedicated register for all axes.
16. The angular rate self-test output change is defined with the device in stationary condition as the absolute value of: OUTPUT[LSb] (self-test enabled) - OUTPUT[LSb] (self-test disabled). 1LSb = 70 mdps at ±2000 dps full scale.

DS12814 - Rev 4

page 11/182

<!-- image -->

## 4.2 Electrical characteristics

@VDD = 1.8 V, T = 25°C, unless otherwise noted.

Table 3. Electrical characteristics

| Symbol    | Parameter                                                           | Test conditions          | Min.        | Typ. (1)   | Max.        | Unit   |
|-----------|---------------------------------------------------------------------|--------------------------|-------------|------------|-------------|--------|
| VDD       | Supply voltage                                                      |                          | 1.71        | 1.8        | 3.6         | V      |
| VDDIO     | Power supply for I/O                                                |                          | 1.62        |            | 3.6         | V      |
| IddHP     | Gyroscope and accelerometer supply current in high-performance mode |                          |             | 0.55       |             | mA     |
| LA_IddHP  | Accelerometer supply current in high-performance mode               |                          |             | 170        |             | µA     |
| LA_IddLP  | Accelerometer supply current in low-power mode                      | ODR = 50 Hz ODR = 1.6 Hz |             | 26 4.5     |             | µA     |
| LA_IddULP | Accelerometer supply current in ultralow-power mode                 | ODR = 50 Hz ODR = 1.6 Hz |             | 9.5 4.4    |             | µA     |
| IddPD     | Gyroscope and accelerometer supply current during power-down        |                          |             | 3          |             | µA     |
| Ton       | Turn-on time                                                        |                          |             | 35         |             | ms     |
| V IH      | Digital high-level input voltage                                    |                          | 0.7 * VDDIO |            |             | V      |
| V IL      | Digital low-level input voltage                                     |                          |             |            | 0.3 * VDDIO | V      |
| V OH      | High-level output voltage                                           | I OH = 4 mA (2)          | VDDIO - 0.2 |            |             | V      |
| V OL      | Low-level output voltage                                            | I OL = 4 mA (2)          |             |            | 0.2         | V      |
| Top       | Operating temperature range                                         |                          | -40         |            | +85         | °C     |

1. Typical specifications are not guaranteed.

2. 4 mA is the maximum driving capability, that is, the maximum DC current that can be sourced/sunk by the digital pin in order to guarantee the correct digital output voltage levels V OH  and V OL .

## 4.3 Temperature sensor characteristics

@VDD = 1.8 V, T = 25°C unless otherwise noted.

Table 4. Temperature sensor characteristics

| Symbol    | Parameter                          | Test condition   | Min.   | Typ. (1)   | Max.   | Unit   |
|-----------|------------------------------------|------------------|--------|------------|--------|--------|
| TODR (2)  | Temperature refresh rate           |                  |        | 52         |        | Hz     |
| Toff      | Temperature offset (3)             |                  | -15    |            | +15    | °C     |
| TSen      | Temperature sensitivity            |                  |        | 256        |        | LSB/°C |
| TST       | Temperature stabilization time (4) |                  |        |            | 500    | µs     |
| T_ADC_res | Temperature ADC resolution         |                  |        | 16         |        | bit    |
| Top       | Operating temperature range        |                  | -40    |            | +85    | °C     |

1. Typical specifications are not guaranteed

2. When the accelerometer is in low-power mode or ultralow-power mode and the gyroscope part is turned off, the TODR value is equal to the accelerometer ODR.

3. The output of the temperature sensor is 0 LSB (typ.) at 25°C.
4. Time from power ON to valid data based on characterization data.

DS12814 - Rev 4

CS

SPC

SDI

SDO

tsu(cs)

<!-- image -->

th(sI)

## 4.4 Communication interface characteristics

MSB IN

## 4.4.1 SPI - serial peripheral interface

Subject to general operating conditions for VDD and Top.

MSB OUT

TC(SPC)

th(cs)

LSB IN

LSB OUT

Table 5. SPI slave timing values (in mode 3)

| Symbol    | Parameter               | Value (1)   | Value (1)   | Unit   |
|-----------|-------------------------|-------------|-------------|--------|
|           |                         | Min         | Max         |        |
| t c(SPC)  | SPI clock cycle         | 100         |             | ns     |
| f c(SPC)  | SPI clock frequency     |             | 10          | MHz    |
| t su(CS)  | CS setup time           | 5           |             |        |
| t h(CS)   | CS hold time            | 20          |             |        |
| t su(SI)  | SDI input setup time    | 5           |             |        |
| t h(SI)   | SDI input hold time     | 15          |             | ns     |
| t v(SO)   | SDO valid output time   |             | 50          |        |
| t h(SO)   | SDO output hold time    | 5           |             |        |
| t dis(SO) | SDO output disable time |             | 50          |        |

1. Values are guaranteed at 10 MHz clock frequency for SPI with both 4 and 3 wires, based on characterization results, not tested in production

Figure 6. SPI slave timing diagram (in mode 3)

<!-- image -->

Note: Measurement points are done at 0.3·VDDIO and 0.7·VDDIO for both input and output ports.

DS12814 - Rev 4

<!-- image -->

## 4.4.2 I²C - inter-IC control interface

Subject to general operating conditions for VDD and Top.

Table 6. I²C slave timing values

| Symbol     | Parameter                                      | I²C fast mode (1)(2)   | I²C fast mode (1)(2)   | I²C fast mode + (1)(2)   | I²C fast mode + (1)(2)   | Unit   |
|------------|------------------------------------------------|------------------------|------------------------|--------------------------|--------------------------|--------|
| Symbol     | Parameter                                      | Min                    | Max                    | Min                      | Max                      | Unit   |
| f (SCL)    | SCL clock frequency                            | 0                      | 400                    | 0                        | 1000                     | kHz    |
| t w(SCLL)  | SCL clock low time                             | 1.3                    |                        | 0.5                      |                          | µs     |
| t w(SCLH)  | SCL clock high time                            | 0.6                    |                        | 0.26                     |                          | µs     |
| t su(SDA)  | SDA setup time                                 | 100                    |                        | 50                       |                          | ns     |
| t h(SDA)   | SDA data hold time                             | 0                      | 0.9                    | 0                        |                          |        |
| t h(ST)    | START/REPEATED START condition hold time       | 0.6                    |                        | 0.26                     |                          |        |
| t su(SR)   | REPEATED START condition setup time            | 0.6                    |                        | 0.26                     |                          |        |
| t su(SP)   | STOP condition setup time                      | 0.6                    |                        | 0.26                     |                          | µs     |
| t w(SP:SR) | Bus free time between STOP and START condition | 1.3                    |                        | 0.5                      |                          | µs     |
|            | Data valid time                                |                        | 0.9                    |                          | 0.45                     |        |
|            | Data valid acknowledge time                    |                        | 0.9                    |                          | 0.45                     |        |
| C B        | Capacitive load for each bus line              |                        | 400                    |                          | 550                      | pF     |

1. Data based on standard I²C protocol requirement, not tested in production.

2. Data for I²C fast mode and I²C fast mode + have been validated by characterization, not tested in production.

Figure 7. I²C slave timing diagram

<!-- image -->

Note: Measurement points are done at 0.3·VDDIO and 0.7·VDDIO for both ports.

<!-- image -->

## 4.5 Absolute maximum ratings

Stresses above those listed as 'absolute maximum ratings' may cause permanent damage to the device. This is a stress rating only and functional operation of the device under these conditions is not implied. Exposure to maximum rating conditions for extended periods may affect device reliability.

Table 7. Absolute maximum ratings

| Symbol   | Ratings                                                                        | Maximum value      | Unit   |
|----------|--------------------------------------------------------------------------------|--------------------|--------|
| VDD      | Supply voltage                                                                 | -0.3 to +4.8       | V      |
| T STG    | Storage temperature range                                                      | -40 to +125        | °C     |
| Sg       | Acceleration g for 0.2 ms                                                      | 20,000             | g      |
| ESD      | Electrostatic discharge protection (HBM)                                       | 2                  | kV     |
| Vin      | Input voltage on any control pin (including CS, SCL/SPC, SDA/SDI/SDO, SDO/SA0) | -0.3 to VDDIO +0.3 | V      |

## Note: The supply voltage on any pin should never exceed 4.8 V.

<!-- image -->

<!-- image -->

This device is sensitive to mechanical shock, improper handling can cause permanent damage to the part.

This device is sensitive to electrostatic discharge (ESD), improper handling can cause permanent damage to the part.

page 15/182

DS12814 - Rev 4

<!-- image -->

## 4.6 Terminology

## 4.6.1 Sensitivity

Linear acceleration sensitivity can be determined, for example, by applying 1 g acceleration to the device. Because the sensor can measure DC accelerations, this can be done easily by pointing the selected axis towards the ground, noting the output value, rotating the sensor 180 degrees (pointing towards the sky), and noting the output value again. By doing so, ±1 g acceleration is applied to the sensor. Subtracting the larger output value from the smaller one, and dividing the result by 2, leads to the actual sensitivity of the sensor. This value changes very little over temperature and over time. The sensitivity tolerance describes the range of sensitivities of a large number of sensors (see Table 2).

An angular rate gyroscope is a device that produces a positive-going digital output for counterclockwise rotation around the axis considered. Sensitivity describes the gain of the sensor and can be determined by applying a defined angular velocity to it. This value changes very little over temperature and time (see Table 2).

## 4.6.2 Zerog and zero-rate level

Linear acceleration zerog level offset (TyOff) describes the deviation of an actual output signal from the ideal output signal if no acceleration is present. A sensor in a steady state on a horizontal surface measures 0 g on both the X-axis and Y-axis, whereas the Z-axis measures 1 g . Ideally, the output is in the middle of the dynamic range of the sensor (content of OUT registers 00h, data expressed as two's complement number). A deviation from the ideal value in this case is called zerog offset.

Offset is to some extent a result of stress to the MEMS sensor and therefore the offset can slightly change after mounting the sensor onto a printed circuit board or exposing it to extensive mechanical stress. Offset changes little over temperature, see 'Linear acceleration zerog level change vs. temperature' in Table 2. The zerog level tolerance (TyOff) describes the standard deviation of the range of zerog levels of a group of sensors.

The zero level describes the actual output signal if there is no angular rate present. The zero-rate level of precise MEMS sensors is, to some extent, a result of stress to the sensor and therefore the zero-rate level can slightly change after mounting the sensor onto a printed circuit board or after exposing it to extensive mechanical stress. This value changes very little over temperature and time (see Table 2).

DS12814 - Rev 4

<!-- image -->

## 5 Digital interfaces

## 5.1 I²C/SPI interface

The registers embedded inside the LSM6DSOX may be accessed through both the I²C and SPI serial interfaces. The latter may be software configured to operate either in 3-wire or 4-wire interface mode. The device is compatible with SPI modes 0 and 3.

The serial interfaces are mapped onto the same pins. To select/exploit the I²C interface, the CS line must be tied high (that is, connected to VDDIO).

Table 8. Serial interface pin description

| Pin name    | Pin description                                                                                                            |
|-------------|----------------------------------------------------------------------------------------------------------------------------|
| CS          | Enable SPI I²C/SPI mode selection (1: SPI idle mode / I²C communication enabled; 0: SPI communication mode / I²C disabled) |
| SCL/SPC     | I²C serial clock (SCL) SPI serial port clock (SPC)                                                                         |
| SDA/SDI/SDO | I²C serial data (SDA) SPI serial data input (SDI) 3-wire interface serial data output (SDO)                                |
| SDO/SA0     | SPI serial data output (SDO) I²C less significant bit of the device address                                                |

## 5.1.1 I²C serial interface

The LSM6DSOX I²C is a bus slave. The I²C is employed to write the data to the registers, whose content can also be read back.

The relevant I²C terminology is provided in the table below.

Table 9. I²C terminology

| Term        | Description                                                                              |
|-------------|------------------------------------------------------------------------------------------|
| Transmitter | The device that sends data to the bus                                                    |
| Receiver    | The device that receives data from the bus                                               |
| Master      | The device that initiates a transfer, generates clock signals, and terminates a transfer |
| Slave       | The device addressed by the master                                                       |

There are two signals associated with the I²C bus: the serial clock line (SCL) and the serial data line (SDA). The latter is a bidirectional line used for sending and receiving the data to/from the interface. Both the lines must be connected to VDDIO through external pull-up resistors. When the bus is free, both the lines are high.

The I²C interface is implemented with fast mode (400 kHz) I²C standards as well as with the standard mode. In order to disable the I²C block, (I2C\_disable) = 1 must be written in CTRL4\_C (13h).

## 5.1.2 I²C operation

The transaction on the bus is started through a start (ST) signal. A start condition is defined as a high to low transition on the data line while the SCL line is held high. After this has been transmitted by the master, the bus is considered busy. The next byte of data transmitted after the start condition contains the address of the slave in the first 7 bits and the eighth bit tells whether the master is receiving data from the slave or transmitting data to the slave. When an address is sent, each device in the system compares the first seven bits after a start condition with its address. If they match, the device considers itself addressed by the master.

DS12814 - Rev 4

<!-- image -->

<!-- image -->

DS12814 - Rev 4

The slave address (SAD) associated to the LSM6DSOX is 110101xb. The SDO/SA0 pin can be used to modify the less significant bit of the device address. If the SDO/SA0 pin is connected to the supply voltage, LSb is 1 (address 1101011b); else if the SDO/SA0 pin is connected to ground, the LSb value is 0 (address 1101010b). This solution permits to connect and address two different inertial modules to the same I²C bus.

Data transfer with acknowledge is mandatory. The transmitter must release the SDA line during the acknowledge pulse. The receiver must then pull the data line low so that it remains stable low during the high period of the acknowledge clock pulse. A receiver that has been addressed is obliged to generate an acknowledge after each byte of data received.

The I²C embedded inside the LSM6DSOX behaves like a slave device and the following protocol must be adhered to. After the start condition (ST) a slave address is sent, once a slave acknowledge (SAK) has been returned, an 8-bit subaddress (SUB) is transmitted. The increment of the address is configured by the CTRL3\_C (12h) (IF\_INC).

The slave address is completed with a read/write bit. If the bit is 1 (read), a repeated start (SR) condition must be issued after the two subaddress bytes; if the bit is 0 (write) the master transmits to the slave with direction unchanged. Table 10 explains how the SAD+read/write bit pattern is composed, listing all the possible configurations.

Table 10. SAD+read/write patterns

| Command   |   SAD[6:1] |   SAD[0] = SA0 |   R/W | SAD+R/W        |
|-----------|------------|----------------|-------|----------------|
| Read      |     110101 |              0 |     1 | 11010101 (D5h) |
| Write     |     110101 |              0 |     0 | 11010100 (D4h) |
| Read      |     110101 |              1 |     1 | 11010111 (D7h) |
| Write     |     110101 |              1 |     0 | 11010110 (D6h) |

## Table 11. Transfer when master is writing one byte to slave

| Master   | ST   | SAD+W   |     | SUB   |     | DATA   |     | SP   |
|----------|------|---------|-----|-------|-----|--------|-----|------|
| Slave    |      |         | SAK |       | SAK |        | SAK |      |

## Table 12. Transfer when master is writing multiple bytes to slave

| Master   | ST   | SAD+W   |     | SUB   |     | DATA   |     | DATA   |     | SP   |
|----------|------|---------|-----|-------|-----|--------|-----|--------|-----|------|
| Slave    |      |         | SAK |       | SAK |        | SAK |        | SAK |      |

## Table 13. Transfer when master is receiving (reading) one byte of data from slave

| Master   | ST   | SAD+W   |     | SUB   |     | SR   | SAD + R   |     |      | NMAK   | SP   |
|----------|------|---------|-----|-------|-----|------|-----------|-----|------|--------|------|
| Slave    |      |         | SAK |       | SAK |      |           | SAK | DATA |        |      |

## Table 14. Transfer when master is receiving (reading) multiple bytes of data from slave

| Master   | ST   | SAD+ W   |     | SUB   |     | SR   | SAD+ R   |     |      | MAK   |      | MAK   |      | NMAK   | SP   |
|----------|------|----------|-----|-------|-----|------|----------|-----|------|-------|------|-------|------|--------|------|
| Slave    |      |          | SAK |       | SAK |      |          | SAK | DATA |       | DATA |       | DATA |        |      |

Data are transmitted in byte format (DATA). Each data transfer contains 8 bits. The number of bytes transferred per transfer is unlimited. Data is transferred with the most significant bit (MSb) first. If a slave receiver does not acknowledge the slave address (that is, it is not able to receive because it is performing some real-time function) the data line must be left high by the slave. The master can then abort the transfer. A low to high transition on the SDA line while the SCL line is high is defined as a stop condition. Each data transfer must be terminated by the generation of a stop (SP) condition.

In the presented communication format MAK is master acknowledge and NMAK is no master acknowledge.

page 18/182

<!-- image -->

## 5.1.3 SPI bus interface

The LSM6DSOX SPI is a bus slave. The SPI allows writing and reading the registers of the device. The serial interface communicates to the application using four wires: CS , SPC , SDI , and SDO .

Figure 8. Read and write protocol (in mode 3)

<!-- image -->

CS enables the serial port and it is controlled by the SPI master. It goes low at the start of the transmission and goes back high at the end. SPC is the serial port clock and it is controlled by the SPI master. It is stopped high when CS is high (no transmission). SDI and SDO are, respectively, the serial port data input and output. Those lines are driven at the falling edge of SPC and should be captured at the rising edge of SPC .

Both the read register and write register commands are completed in 16 clock pulses or in multiples of 8 in case of multiple read/write bytes. Bit duration is the time between the two falling edges of SPC . The first bit (bit 0) starts at the first falling edge of SPC after the falling edge of CS while the last bit (bit 15, bit 23, ...) starts at the last falling edge of SPC just before the rising edge of CS .

bit 0 : RW bit. When 0, the data DI(7:0) is written into the device. When 1, the data DO(7:0) from the device is read. In the latter case, the chip drives SDO at the start of bit 8.

bit 1-7 : address AD(6:0). This is the address field of the indexed register.

bit 8-15 : data DI(7:0) (write mode). This is the data that is written into the device (MSb first).

bit 8-15 : data DO(7:0) (read mode). This is the data that is read from the device (MSb first).

In multiple read/write commands further blocks of eight clock periods are added. When the CTRL3\_C (12h) (IF\_INC) bit is 0, the address used to read/write data remains the same for every block. When the CTRL3\_C (12h) (IF\_INC) bit is 1, the address used to read/write data is increased at every block.

The function and the behavior of SDI and SDO remain unchanged.

DS12814 - Rev 4

<!-- image -->

page 19/182

<!-- image -->

## 5.1.3.1 SPI read

Figure 9. SPI read protocol (in mode 3)

<!-- image -->

The SPI read command is performed with 16 clock pulses. A multiple byte read command is performed by adding blocks of 8 clock pulses to the previous one.

bit 0 : READ bit. The value is 1.

bit 1-7 : address AD(6:0). This is the address field of the indexed register.

bit 8-15 : data DO(7:0) (read mode). This is the data that is read from the device (MSb first).

bit 16-... : data DO(...-8). Further data in multiple byte reads.

Figure 10. Multiple byte SPI read protocol (2-byte example) (in mode 3)

<!-- image -->

<!-- image -->

<!-- image -->

## 5.1.3.2 SPI write

Figure 11. SPI write protocol (in mode 3)

<!-- image -->

The SPI write command is performed with 16 clock pulses. A multiple byte write command is performed by adding blocks of 8 clock pulses to the previous one.

bit 0 : WRITE bit. The value is 0.

bit 1-7 : address AD(6:0). This is the address field of the indexed register.

bit 8-15 : data DI(7:0) (write mode). This is the data that is written inside the device (MSb first).

bit 16-...

: data DI(...-8). Further data in multiple byte writes.

Figure 12. Multiple byte SPI write protocol (2-byte example) (in mode 3)

<!-- image -->

## 5.1.3.3 SPI read in 3-wire mode

A 3-wire mode is entered by setting the CTRL3\_C (12h) (SIM) bit equal to 1 (SPI serial interface mode selection).

Figure 13. SPI read protocol in 3-wire mode (in mode 3)

<!-- image -->

The SPI read command is performed with 16 clock pulses:

bit 0 : READ bit. The value is 1.

bit 1-7 : address AD(6:0). This is the address field of the indexed register.

bit 8-15 : data DO(7:0) (read mode). This is the data that is read from the device (MSb first).

A multiple read command is also available in 3-wire mode.

<!-- image -->

<!-- image -->

## 5.2 MIPI I3C SM  interface

## 5.2.1 MIPI I3C SM  slave interface

The LSM6DSOX interface includes an MIPI I3C SM  SDR only slave interface (compliant with release 1.0 of the specification) with MIPI I3C SM  SDR embedded features:

- CCC command
- Direct CCC communication (SET and GET)
- Broadcast CCC communication
- Private communications
- Private read and write for single byte
- Multiple read and write
- In-band interrupt request
- Error detection and recovery methods (S0-S6)

Refer to Section 5.3: I²C/I3C coexistence in LSM6DSOX for details regarding the choice of the interface when powering up the device.

## 5.2.2 MIPI I3C SM  CCC supported commands

The list of MIPI I3C SM  CCC commands supported by the device is detailed in the following table.

Table 15. MIPI I3C SM  CCC commands

| Command   | Command code   | Default                 | Description                                                                |
|-----------|----------------|-------------------------|----------------------------------------------------------------------------|
| ENTDAA    | 0x07           |                         | DAA procedure                                                              |
| SETDASA   | 0x87           |                         | Assign dynamic address using static address 0x6B/0x6A depending on SDO pin |
| ENEC      | 0x80 / 0x00    |                         | Slave activity control (direct and broadcast)                              |
| DISEC     | 0x81/ 0x01     |                         | Slave activity control (direct and broadcast)                              |
| ENTAS0    | 0x82 / 0x02    |                         | Enter activity state (direct and broadcast)                                |
| ENTAS1    | 0x83 / 0x03    |                         | Enter activity state (direct and broadcast)                                |
| ENTAS2    | 0x84 / 0x04    |                         | Enter activity state (direct and broadcast)                                |
| ENTAS3    | 0x85 / 0x05    |                         | Enter activity state (direct and broadcast)                                |
| SETXTIME  | 0x98 / 0x28    |                         | Timing information exchange                                                |
| GETXTIME  | 0x99           | 0x07 0x00 0x05 0x92     | Timing information exchange                                                |
| RSTDAA    | 0x86 / 0x06    |                         | Reset the assigned dynamic address (direct and broadcast)                  |
| SETMWL    | 0x89 / 0x08    |                         | Define maximum write length during private write (direct and broadcast)    |
| SETMRL    | 0x8A / 0x09    |                         | Define maximum read length during private read (direct and broadcast)      |
| SETNEWDA  | 0x88           |                         | Change dynamic address                                                     |
| GETMWL    | 0x8B           | 0x00 0x08 (2 byte)      | Get maximum write length during private write                              |
| GETMRL    | 0x8C           | 0x00 0x10 0x09 (3 byte) | Get maximum read length during private read                                |

DS12814 - Rev 4

<!-- image -->

<!-- image -->

| Command   | Command code   | Default                  | Description                                |
|-----------|----------------|--------------------------|--------------------------------------------|
| GETPID    | 0x8D           | 0x02 0x08 0x00 0x6C 0x10 | Device ID register                         |
| GETBCR    | 0x8E           | 0x07 (1 byte)            | Bus characteristics register               |
| GETDCR    | 0x8F           | 0x44 default             | MIPI I3C SM device characteristic register |
| GETSTATUS | 0x90           | 0x00 0x00 (2 byte)       | Status register                            |
| GETMXDS   | 0x94           | 0x00 0x20 (2 byte)       | Return max data speed                      |

DS12814 - Rev 4

<!-- image -->

## 5.3 I²C/I3C coexistence in LSM6DSOX

In the LSM6DSOX, the SDA and SCL lines are common to both I²C and I3C. The I²C bus requires antispike filters on the SDA and SCL pins that are not compatible with I3C timing.

The device can be connected to both I²C and I3C or only to the I3C bus depending on the connection of the INT1 pin when the device is powered up:

- INT1 pin floating (internal pull-down): I²C/I3C both active, see Figure 14
- INT1 pin connected to VDDIO: only I3C active, see Figure 15
1. Address assignment (DAA or ENTDA) must be performed with I²C fast mode plus timing. When the slave is addressed, the I²C slave is disabled and the timing is compatible with I3C specifications.
1. When the slave is I3C only, the I²C slave is always disabled. The address can be assigned using I3C SDR timing.

Figure 14. I²C and I3C both active (INT1 pin not connected)

<!-- image -->

Figure 15. Only I3C active (INT1 pin connected to VDDIO)

<!-- image -->

<!-- image -->

<!-- image -->

## 5.4 Master I²C interface

If the LSM6DSOX is configured in mode 2, a master I²C line is available. The master serial interface is mapped to the following dedicated pins.

Table 16. Master I²C pin details

| Pin name   | Pin description                            |
|------------|--------------------------------------------|
| MSCL       | I²C master serial clock                    |
| MSDA       | I²C master serial data                     |
| MDRDY      | I²C master external synchronization signal |

## 5.5 Auxiliary SPI interface

If the LSM6DSOX is configured in mode 3 or mode 4, the auxiliary SPI is available. The auxiliary SPI interface is mapped to the following dedicated pins.

Table 17. Auxiliary SPI pin details

| Pin name   | Pin description                                                                  |
|------------|----------------------------------------------------------------------------------|
| OCS_Aux    | Auxiliary SPI 3/4-wire enable                                                    |
| SDx        | Auxiliary SPI 3/4-wire data input (SDI_Aux) and SPI 3-wire data output (SDO_Aux) |
| SCx        | Auxiliary SPI 3/4-wire interface serial port clock                               |
| SDO_Aux    | Auxiliary SPI 4-wire data output (SDO_Aux)                                       |

When the LSM6DSOX is configured in mode 3 or mode 4, the auxiliary SPI can be connected to a camera module for OIS/EIS support.

DS12814 - Rev 4

<!-- image -->

<!-- image -->

## 6 Functionality

## 6.1 Operating modes

In the LSM6DSOX, the accelerometer and the gyroscope can be turned on/off independently of each other and are allowed to have different ODRs and power modes.

The LSM6DSOX has three operating modes available:

- Only accelerometer active and gyroscope in power-down
- Only gyroscope active and accelerometer in power-down
- Both accelerometer and gyroscope sensors active with independent ODR

The accelerometer is activated from power-down by writing ODR\_XL[3:0] in CTRL1\_XL (10h) while the gyroscope is activated from power-down by writing ODR\_G[3:0] in CTRL2\_G (11h). In combo mode, the ODRs are totally independent.

## 6.2 Accelerometer power modes

In the LSM6DSOX, the accelerometer can be configured in five different operating modes: power-down, ultralowpower, low-power, normal mode, and high-performance mode. The operating mode selected depends on the value of the XL\_HM\_MODE bit in CTRL6\_C (15h). If XL\_HM\_MODE is set to 0, high-performance mode is valid for all ODRs (from 12.5 Hz up to 6.66 kHz).

To enable the low-power and normal mode, the XL\_HM\_MODE bit has to be set to 1. Low-power mode is available for lower ODRs (1.6, 12.5, 26, 52 Hz) while normal mode is available for ODRs equal to 104 and 208 Hz.

## 6.2.1 Accelerometer ultralow-power mode

The LSM6DSOX can be configured in ultralow-power (ULP) mode by setting the XL\_ULP\_EN bit to 1 in the CTRL5\_C (14h) register. This mode can be used in accelerometer-only mode (gyroscope sensor must be configured in power-down mode) and for ODR\_XL values between 1.6 Hz and 208 Hz.

When ULP mode is intended to be used, the bit XL\_HM\_MODE must be set to 0.

When ULP mode is switched ON/OFF, the accelerometer must be configured in power-down condition.

ULP mode cannot be used in mode 3 or mode 4 connection modes.

The embedded functions based on accelerometer data (free-fall, 6D/4D, tap, double tap, wake-up, activity/ inactivity, stationary/motion, step counter, step detection, significant motion, tilt) and the FIFO batching functionality are still supported when ULP mode is enabled.

## 6.3 Gyroscope power modes

In the LSM6DSOX, the gyroscope can be configured in four different operating modes: power-down, low-power, normal mode, and high-performance mode. The operating mode selected depends on the value of the G\_HM\_MODE bit in CTRL7\_G (16h). If G\_HM\_MODE is set to 0, high-performance mode is valid for all ODRs (from 12.5 Hz up to 6.66 kHz).

To enable the low-power and normal mode, the G\_HM\_MODE bit has to be set to 1. Low-power mode is available for lower ODRs (12.5, 26, 52 Hz) while normal mode is available for ODRs equal to 104 and 208 Hz.

DS12814 - Rev 4

<!-- image -->

## 6.4 Block diagram of filters

Figure 16. Block diagram of filters

<!-- image -->

## 6.4.1 Block diagrams of the accelerometer filters

In the LSM6DSOX, the filtering chain for the accelerometer part is composed of the following:

- Analog filter (antialiasing)
- Digital filter (LPF1)
- Composite filter

Details of the block diagram appear in the following figure.

Figure 17. Accelerometer UI chain

<!-- image -->

<!-- image -->

<!-- image -->

Figure 18. Accelerometer composite filter

<!-- image -->

1. The cutoff value of the LPF1 output is ODR/2 when the accelerometer is in high-performance mode. This value is equal to 700 Hz when the accelerometer is in low-power or normal mode.

Note: Advanced functions include pedometer, step detector and step counter, significant motion detection, and tilt functions.

The accelerometer filtering chain when mode 4 is enabled is illustrated in the following figure.

Figure 19. Accelerometer chain with mode 4 enabled

<!-- image -->

<!-- image -->

Note:

DS12814 -

Rev 4

Mode 4 is enabled when Mode4\_EN = 1 and OIS\_EN\_SPI2 = 1 in UI\_CTRL1\_OIS (70h) / SPI2\_CTRL1\_OIS (70h).

The configuration of the accelerometer UI chain is not affected by enabling mode 4.

Accelerometer output values are available in the following registers with ODR at 6.66 kHz:

- UI\_OUTX\_L\_A\_OIS (50h) and UI\_OUTX\_H\_A\_OIS (51h) through UI\_OUTZ\_L\_A\_OIS (54h) and UI\_OUTZ\_H\_A\_OIS (55h)
- SPI2\_OUTX\_L\_A\_OIS (28h) and SPI2\_OUTX\_H\_A\_OIS (29h) through SPI2\_OUTZ\_L\_A\_OIS (2Ch) and SPI2\_OUTZ\_H\_A\_OIS (2Dh)

Accelerometer full-scale management between the UI chain and OIS chain depends on the setting of the XL\_FS\_MODE bit in register CTRL8\_XL (17h).

page 29/182

<!-- image -->

## 6.4.2 Block diagrams of the gyroscope filters

In the LSM6DSOX, the gyroscope filtering chain depends on the mode configuration:

- Mode 1 (for user interface (UI) and electronic image stabilization (EIS) functionality through primary interface) and mode 2

Figure 20. Gyroscope digital chain - mode 1 (UI/EIS) and mode 2

<!-- image -->

In this configuration, the gyroscope ODR is selectable from 12.5 Hz up to 6.66 kHz. A low-pass filter (LPF1) is available if the auxiliary SPI is disabled, for more details about the filter characteristics see Table 67. Gyroscope LPF1 bandwidth selection.

The digital LPF2 filter cannot be configured by the user and its cutoff frequency depends on the selected gyroscope ODR, as indicated in the following table.

Table 18. Gyroscope LPF2 bandwidth selection

|   Gyroscope ODR [Hz] |   LPF2 cutoff [Hz] |
|----------------------|--------------------|
|                 12.5 |                4.2 |
|                 26   |                8.3 |
|                 52   |               16.6 |
|                104   |               33   |
|                208   |               66.8 |
|                417   |              135.9 |
|                833   |              295.5 |
|               1667   |             1108.1 |
|               3333   |             1320.7 |
|               6667   |             1441.8 |

Note: Data can be acquired from the output registers and FIFO over the primary I²C/I³C/SPI interface.

DS12814 - Rev 4

<!-- image -->

## Note:

## · Mode 3 / mode 4 (for OIS and EIS functionality)

Figure 21. Gyroscope digital chain - mode 3 / mode 4 (OIS/EIS)

<!-- image -->

1. When mode 3/4 is enabled, the LPF1 filter is not available in the gyroscope UI chain.
2. It is recommended to avoid using the LPF1 filter in mode1/2 when mode3/4 is intended to be used.
3. HP\_EN\_OIS can be used to select the HPF on the OIS path only if the HPF is not used in the UI chain. If both the HP\_EN\_G bit and HP\_EN\_OIS bit are set to 1, the HP filter is applied to the UI chain only.

When S4S is enabled in the UI chain, the HPF is not available in the OIS chain.

The auxiliary interface needs to be enabled in UI\_CTRL1\_OIS (70h) / SPI2\_CTRL1\_OIS (70h). In mode 3/4 configuration, there are two paths:

- The chain for user interface (UI) where the ODR is selectable from 12.5 Hz up to 6.66 kHz
- The chain for OIS/EIS where the ODR is at 6.66 kHz and the LPF1 is available. The LPF1 configuration depends on the setting of the FTYPE\_[1;0] \_OIS bit in register UI\_CTRL2\_OIS (71h) / SPI2\_CTRL2\_OIS (71h); for more details about the filter characteristics see Table 182. Gyroscope OIS chain digital LPF1 filter bandwidth selection. Gyroscope output values are in registers 22h to 27h if read from the aux, SPI or in registers 4Ah to 4Fh if read from the primary interface with the selected full scale (FS[1:0]\_G\_OIS bit in UI\_CTRL1\_OIS (70h) / SPI2\_CTRL1\_OIS (70h)).

<!-- image -->

<!-- image -->

## 6.5 OIS

This paragraph describes OIS functionality. There is a dedicated gyroscope and accelerometer DSP for OIS. Other features can be configured:

- Self-test on OIS side
- DEN on OIS side

## 6.5.1 Enabling OIS functionality and connection schemes

There are three different ways in order to enable and configure OIS functionality:

- Auxiliary SPI full control : enabling and configuration done from the auxiliary SPI
- Enabling primary interface : enable from the primary interface, configuration from the auxiliary SPI
- Primary interface full control : enabling and configuration done from the primary interface

The configurations that allow selecting these three different options are done using the OIS\_CTRL\_FROM\_UI bit in FUNC\_CFG\_ACCESS (01h) and the OIS\_ON\_EN bit in CTRL7\_G (16h) as described in the following table.

Table 19. OIS configurations

|   OIS_CTRL_ FROM_UI | OIS_ON_EN   | OIS configuration option       |
|---------------------|-------------|--------------------------------|
|                   0 | 0           | Auxiliary SPI full control     |
|                   0 | 1           | Enabling primary interface     |
|                   1 | x           | Primary interface full control |

## 6.5.1.1 Auxiliary SPI full control

This is the default condition of the device. The camera module is completely independent from the application processor as shown in Figure 22.

The auxiliary SPI can configure OIS functionality over SPI2\_INT\_OIS (6Fh), SPI2\_CTRL1\_OIS (70h), SPI2\_CTRL2\_OIS (71h), SPI2\_CTRL3\_OIS (72h).

Reading from the auxiliary SPI is enabled only when the OIS\_EN\_SPI2 bit in the SPI2\_CTRL1\_OIS (70h) register is set to 1. This bit also turns on the gyroscope OIS chain.

The primary interface can access the OIS control registers (UI\_INT\_OIS (6Fh), UI\_CTRL1\_OIS (70h), UI\_CTRL2\_OIS (71h), UI\_CTRL3\_OIS (72h)) in read mode.

If the accelerometer ultralow-power mode is intended to be used on the primary chain, it is recommended to use the primary IF enabling option instead, in order to make sure that the device is set in power-down (from ULP mode) before enabling the OIS chain.

Note:

DS12814 - Rev 4

<!-- image -->

DS12814 - Rev 4

Figure 22. Auxiliary SPI full control (a) and enabling primary interface (b)

<!-- image -->

## 6.5.1.2 Enabling primary interface

This option allows the application processor to enable/disable the OIS functionality from the primary interface. An example of this option is shown in Figure 22.

In order to enable/disable the OIS chain from the primary interface, the OIS\_ON\_EN bit in the CTRL7\_G (16h) register must be set to 1 from the primary interface.

Then, enabling OIS functionalities and reading from the auxiliary SPI can be done from the primary interface by setting the OIS\_ON bit in CTRL7\_G (16h) to 1. This bit also turns on the gyroscope OIS chain.

The configuration of the OIS functionalities must be implemented from the auxiliary SPI over the SPI2\_INT\_OIS (6Fh), SPI2\_CTRL1\_OIS (70h), SPI2\_CTRL2\_OIS (71h), and SPI2\_CTRL3\_OIS (72h) registers. The camera module can verify that the AP has enabled the LSM6DSOX OIS chain by reading the SPI2\_WHO\_AM\_I (0Fh) register. The bit OIS\_EN\_SPI2 is kept under reset.

The primary interface can access the OIS control registers (UI\_INT\_OIS (6Fh), UI\_CTRL1\_OIS (70h), UI\_CTRL2\_OIS (71h), UI\_CTRL3\_OIS (72h)) in read mode.

Note: If the accelerometer ultralow-power mode is active when activation of the OIS is required, the device must be set in power-down mode before enabling the OIS chain.

The OIS\_ON\_EN bit is reset from the software reset procedure.

<!-- image -->

## 6.5.1.3 Primary interface full control

This option allows the application processor to configure all OIS functionalities from the primary interface. This option allows using embedded OIS data for both the main and front camera, connecting them to the application processor (eventually adding a context hub) as shown in Figure 23: the AP can also do some processing on the data before sending them to the cameras.

In order to place the device in this mode, the OIS\_CTRL\_FROM\_UI bit in the FUNC\_CFG\_ACCESS (01h) register must be set to 1 from the primary interface.

Figure 23. OIS primary interface full control

<!-- image -->

Then, the AP can configure OIS functionalities through UI\_INT\_OIS (6Fh), UI\_CTRL1\_OIS (70h), UI\_CTRL2\_OIS (71h), UI\_CTRL3\_OIS (72h).

The OIS\_EN\_SPI2 bit in the UI\_CTRL1\_OIS (70h) register enables the gyroscope OIS chain.

Reading from the auxiliary SPI can be enabled by setting the SPI2\_ READ\_EN bit in the UI\_INT\_OIS (6Fh) register to 1 in order to directly read OIS data (as shown in Figure 23 (b)). The auxiliary SPI can access the SPI2\_INT\_OIS (6Fh), SPI2\_CTRL1\_OIS (70h), SPI2\_CTRL2\_OIS (71h), and SPI2\_CTRL3\_OIS (72h) registers in read-only mode.

Note: If the accelerometer ultralow-power mode is active when activation of the OIS is required, the device must be set in power-down mode before enabling the OIS chain.

The OIS\_CTRL\_FROM\_UI bit is reset from the software reset procedure.

S4S is not available in the primary interface full-control mode.

<!-- image -->

## 6.6 FIFO

The presence of a FIFO allows consistent power saving for the system since the host processor does not need continuously poll data from the sensor, but it can wake up only when needed and burst the significant data out from the FIFO.

The LSM6DSOX embeds 3 KB of data in FIFO to store the following data:

- Gyroscope
- Accelerometer
- External sensors (up to four)
- Step counter
- Timestamp
- Temperature

Writing data in the FIFO can be configured to be triggered by the:

- Accelerometer / gyroscope data-ready signal
- Sensor hub data-ready signal
- Step detection signal

The applications have maximum flexibility in choosing the rate of batching for physical sensors with FIFOdedicated configurations: accelerometer, gyroscope, and temperature sensor batch rates can be selected by the user. External sensor writing in FIFO can be triggered by the accelerometer data-ready signal or by an external sensor interrupt. The step counter can be stored in FIFO with an associated timestamp each time a step is detected. It is possible to select decimation for timestamp batching in FIFO with a factor of 1, 8, or 32.

The reconstruction of a FIFO stream is a simple task thanks to the FIFO\_DATA\_OUT\_TAG byte that allows recognizing the meaning of a word in FIFO.

FIFO allows correct reconstruction of the timestamp information for each sensor stored in FIFO. If a change in the ODR or BDR (batch data rate) configuration is performed, the application can correctly reconstruct the timestamp and know exactly when the change was applied without disabling FIFO batching. FIFO stores information of the new configuration and timestamp in which the change was applied in the device.

Finally, FIFO embeds a compression algorithm that the user can enable in order to have up to 9 KB data stored in FIFO and take advantage of interface communication length for FIFO flushing and communication power consumption.

The programmable FIFO watermark threshold can be set in FIFO\_CTRL1 (07h) and FIFO\_CTRL2 (08h) using the WTM[8:0] bits. To monitor the FIFO status, dedicated registers (FIFO\_STATUS1 (3Ah), FIFO\_STATUS2 (3Bh)) can be read to detect FIFO overrun events, FIFO full status, FIFO empty status, FIFO watermark status, and the number of unread samples stored in the FIFO. To generate dedicated interrupts on the INT1 and INT2 pins of these status events, the configuration can be set in INT1\_CTRL (0Dh) and INT2\_CTRL (0Eh).

The FIFO buffer can be configured according to six different modes:

- Bypass mode
- FIFO mode
- Continuous mode
- Continuous-to-FIFO mode
- Bypass-to-continuous mode
- Bypass-to-FIFO mode

Each mode is selected by the FIFO\_MODE\_[2:0] bits in the FIFO\_CTRL4 (0Ah) register.

## 6.6.1 Bypass mode

In bypass mode (FIFO\_CTRL4 (0Ah)(FIFO\_MODE\_[2:0] = 000), the FIFO is not operational and it remains empty. Bypass mode is also used to reset the FIFO when in FIFO mode.

DS12814 - Rev 4

<!-- image -->

## 6.6.2 FIFO mode

In FIFO mode (FIFO\_CTRL4 (0Ah)(FIFO\_MODE\_[2:0] = 001) data from the output channels are stored in the FIFO until it is full.

To reset FIFO content, bypass mode should be selected by writing FIFO\_CTRL4 (0Ah)(FIFO\_MODE\_[2:0]) to 000. After this reset command, it is possible to restart FIFO mode by writing FIFO\_CTRL4 (0Ah) (FIFO\_MODE\_[2:0]) to 001.

The FIFO buffer memorizes up to 9 KB of data (with compression enabled) but the depth of the FIFO can be resized by setting the WTM[8:0] bits in FIFO\_CTRL1 (07h) and FIFO\_CTRL2 (08h). If the STOP\_ON\_WTM bit in FIFO\_CTRL2 (08h) is set to 1, FIFO depth is limited up to the WTM[8:0] bits in FIFO\_CTRL1 (07h) and FIFO\_CTRL2 (08h).

## 6.6.3 Continuous mode

Continuous mode (FIFO\_CTRL4 (0Ah)(FIFO\_MODE\_[2:0] = 110) provides a continuous FIFO update: as new data arrives, the older data is discarded.

A FIFO threshold flag FIFO\_STATUS2 (3Bh)(FIFO\_WTM\_IA) is asserted when the number of unread samples in FIFO is greater than or equal to FIFO\_CTRL1 (07h) and FIFO\_CTRL2 (08h)(WTM[8:0]).

It is possible to route the FIFO\_WTM\_IA flag to FIFO\_CTRL2 (08h) to the INT1 pin by writing in register INT1\_CTRL (0Dh)(INT1\_FIFO\_TH) = 1 or to the INT2 pin by writing in register INT2\_CTRL (0Eh) (INT2\_FIFO\_TH) = 1.

A full-flag interrupt can be enabled, INT1\_CTRL (0Dh)(INT1\_FIFO\_FULL) = 1 or INT2\_CTRL (0Eh) (INT2\_FIFO\_FULL) = 1, in order to indicate FIFO saturation and eventually read its content all at once.

If an overrun occurs, at least one of the oldest samples in FIFO has been overwritten and the FIFO\_OVR\_IA flag in FIFO\_STATUS2 (3Bh) is asserted.

In order to empty the FIFO before it is full, it is also possible to pull from FIFO the number of unread samples available in FIFO\_STATUS1 (3Ah) and FIFO\_STATUS2 (3Bh)(DIFF\_FIFO\_[9:0]).

## 6.6.4 Continuous-to-FIFO mode

In continuous-to-FIFO mode (FIFO\_CTRL4 (0Ah)(FIFO\_MODE\_[2:0] = 011), FIFO behavior changes according to the trigger event detected in one of the following interrupt events:

- Single tap
- Double tap
- Wake-up
- Free-fall
- D6D

When the selected trigger bit is equal to 1, FIFO operates in FIFO mode.

When the selected trigger bit is equal to 0, FIFO operates in continuous mode.

## 6.6.5 Bypass-to-continuous mode

In bypass-to-continuous mode (FIFO\_CTRL4 (0Ah)(FIFO\_MODE\_[2:0] = 100), data measurement storage inside FIFO operates in continuous mode when selected triggers are equal to 1, otherwise FIFO content is reset (bypass mode).

FIFO behavior changes according to the trigger event detected in one of the following interrupt events:

- Single tap
- Double tap
- Wake-up
- Free-fall
- D6D

DS12814 -

Rev 4

<!-- image -->

## 6.6.6 Bypass-to-FIFO mode

In bypass-to-FIFO mode (FIFO\_CTRL4 (0Ah)(FIFO\_MODE\_[2:0] = 111), data measurement storage inside FIFO operates in FIFO mode when selected triggers are equal to 1, otherwise FIFO content is reset (bypass mode). FIFO behavior changes according to the trigger event detected in one of the following interrupt events:

- Single tap
- Double tap
- Wake-up
- Free-fall
- D6D

## 6.6.7 FIFO reading procedure

The data stored in FIFO are accessible from dedicated registers and each FIFO word is composed of 7 bytes: one tag byte (FIFO\_DATA\_OUT\_TAG (78h), in order to identify the sensor, and 6 bytes of fixed data (FIFO\_DATA\_OUT registers from (79h) to (7Eh)).

The DIFF\_FIFO\_[9:0] field in the FIFO\_STATUS1 (3Ah) and FIFO\_STATUS2 (3Bh) registers contains the number of words (1 byte TAG + 6 bytes DATA) collected in FIFO.

In addition, it is possible to configure a counter of the batch events of accelerometer or gyroscope sensors. The flag COUNTER\_BDR\_IA in FIFO\_STATUS2 (3Bh) alerts that the counter reaches a selectable threshold (CNT\_BDR\_TH\_[10:0] field in COUNTER\_BDR\_REG1 (0Bh) and COUNTER\_BDR\_REG2 (0Ch)). This allows triggering the reading of FIFO with the desired latency of one single sensor. The sensor is selectable using the TRIG\_COUNTER\_BDR bit in COUNTER\_BDR\_REG1 (0Bh). As for the other FIFO status events, the flag COUNTER\_BDR\_IA can be routed to the INT1 or INT2 pins by asserting the corresponding bits (INT1\_CNT\_BDR of INT1\_CTRL (0Dh) and INT2\_CNT\_BDR of INT2\_CTRL (0Eh)).

In order to maximize the amount of accelerometer and gyroscope data in FIFO, the user can enable the compression algorithm by setting to 1 both the FIFO\_COMPR\_EN bit in EMB\_FUNC\_EN\_B (05h) (embedded functions registers bank) and the FIFO\_COMPR\_RT\_EN bit in FIFO\_CTRL2 (08h). When compression is enabled, it is also possible to force writing noncompressed data at a selectable rate using the UNCOPTR\_RATE\_[1:0] field in FIFO\_CTRL2 (08h).

Meta information about accelerometer and gyroscope sensor configuration changes can be managed by enabling the ODR\_CHG\_EN bit in FIFO\_CTRL2 (08h).

page 37/182

DS12814 -

Rev 4

<!-- image -->

## 7 Application hints

## 7.1 LSM6DSOX electrical connections in Mode 1

Figure 24. LSM6DSOX electrical connections in mode 1

<!-- image -->

## 1. Leave pin electrically unconnected and soldered to PCB.

The device core is supplied through the VDD line. Power supply decoupling capacitors (C1, C2 = 100 nF ceramic) should be placed as near as possible to the supply pin of the device (common design practice).

The functionality of the device and the measured acceleration/angular rate data is selectable and accessible through the SPI/I²C/MIPI I3C SM  interface.

The functions, the threshold, and the timing of the two interrupt pins for each sensor can be completely programmed by the user through the SPI/I²C/MIPI I3C SM  interface.

<!-- image -->

<!-- image -->

## 7.2 LSM6DSOX electrical connections in Mode 2

Figure 25. LSM6DSOX electrical connections in mode 2

<!-- image -->

## 1. Leave pin electrically unconnected and soldered to PCB.

The device core is supplied through the VDD line. Power supply decoupling capacitors (C1, C2 = 100 nF ceramic) should be placed as near as possible to the supply pin of the device (common design practice).

The functionality of the device and the measured acceleration/angular rate data is selectable and accessible through the SPI/I²C/MIPI I3C SM  primary interface.

The functions, the threshold, and the timing of the two interrupt pins for each sensor can be completely programmed by the user over the SPI/I²C/MIPI I3C SM  primary interface.

<!-- image -->

<!-- image -->

## 7.3 LSM6DSOX electrical connections in Mode 3 and Mode 4

Figure 26. LSM6DSOX electrical connections in mode 3 and mode 4 (auxiliary 3/4-wire SPI)

<!-- image -->

## 1. Leave pin electrically unconnected and soldered to PCB.

When mode 3 and 4 are used, the pull-up on pins 10 and 11 can be disabled (refer to Table 20. Internal pin status). To avoid leakage current, it is recommended to not leave the SPI lines floating (also when the OIS system is off).

The device core is supplied through the VDD line. Power supply decoupling capacitors (C1, C2 = 100 nF ceramic) should be placed as near as possible to the supply pin of the device (common design practice).

The functionality of the device is selectable and accessible through the SPI/I²C/I³C primary interface.

Measured acceleration/angular rate data is selectable and accessible through the SPI/I²C/MIPI I3C SM  primary interface and auxiliary SPI.

The functions, the threshold, and the timing of the two interrupt pins for each sensor can be completely programmed by the user through the SPI/I²C/MIPI I3C SM  interface.

Note:

<!-- image -->

Table 20. Internal pin status

| pin#   | Name    | Mode 1 function                                                                                        | Mode 2 function                                                                                                | Mode 3 / mode 4 function                                                                                         | Pin status mode 1                                                                                                                       | Pin status mode 2                                                                                                                                        | Pin status mode 3/4 (1)                                                                                                                                  |
|--------|---------|--------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
|        | SDO     | SPI 4-wire interface serial data output (SDO) I²C least significant bit of the device address (SA0)    | SPI 4-wire interface serial data output (SDO) I²C least significant bit of the device address (SA0)            | SPI 4-wire interface serial data output (SDO) I²C least significant bit of the device address (SA0)              | Default: input without pull-up Pull-up is enabled if bit SDO_PU_EN = 1 in PIN_CTRL (02h).                                               | Default: input without pull-up Pull-up is enabled if bit SDO_PU_EN = 1 in PIN_CTRL (02h).                                                                | Default: Input without pull-up. Pull-up is enabled if bit SDO_PU_EN = 1 in PIN_CTRL (02h).                                                               |
| 1 2    | SA0     | MIPI I3C SM least significant bit of the static address (SA0)                                          | MIPI I3C SM least significant bit of the static address (SA0)                                                  | MIPI I3C SM least significant bit of the static address (SA0)                                                    | Default: input without pull-up Pull-up is enabled if bit SHUB_PU_EN = 1 in MASTER_CONFIG (14h) in the sensor hub registers (see Note to | Default: input without pull-up Pull-up is enabled if bit SHUB_PU_EN = 1 in MASTER_CONFIG (14h) in the sensor hub registers (see Note to enable pull-up). | Default: input without pull-up Pull-up is enabled if bit SHUB_PU_EN = 1 in MASTER_CONFIG (14h) in the sensor hub registers (see Note to enable pull-up). |
|        | SDx     | Connect to VDDIO or GND                                                                                | I²C master serial data (MSDA)                                                                                  | Auxiliary SPI 3/4-wire interface serial data input (SDI) and SPI 3-wire serial data output (SDO)                 | enable pull-up). Default: input without pull-up                                                                                         | Default: input without pull-up Pull-up is enabled if bit SHUB_PU_EN = 1 in                                                                               |                                                                                                                                                          |
| 3      | SCx     | Connect to VDDIO or GND                                                                                | I²C master serial clock (MSCL)                                                                                 | Auxiliary SPI 3/4-wire interface serial port clock (SPC_Aux)                                                     | Pull-up is enabled if bit SHUB_PU_EN = 1 in MASTER_CONFIG (14h) in the sensor hub registers (see Note to enable pull-up).               | MASTER_CONFIG (14h) in the sensor hub registers (see Note to enable pull-up).                                                                            | Default: input without pull-up Pull-up is enabled if bit SHUB_PU_EN = 1 in MASTER_CONFIG (14h) in the sensor hub registers (see Note to enable pull-up)  |
| 4      | INT1    | Programmable interrupt 1 / If the device is used as MIPI I3C SM pure slave, this pin must be set to 1. | Programmable interrupt 1 / If the device is used as MIPI I3C SM pure slave, this pin must be set to 1.         | Programmable interrupt 1 / If the device is used as MIPI I3C SM pure slave, this pin must be set to 1.           | Default: input with pull-down (2)                                                                                                       | Default: input with pull-down (2)                                                                                                                        | Default: input with pull-down (2)                                                                                                                        |
| 5      | VDDIO   | Power supply for I/O pins                                                                              | Power supply for I/O pins                                                                                      | Power supply for I/O pins                                                                                        |                                                                                                                                         |                                                                                                                                                          |                                                                                                                                                          |
| 6      | GND     | 0 V supply                                                                                             | 0 V supply                                                                                                     | 0 V supply                                                                                                       |                                                                                                                                         |                                                                                                                                                          |                                                                                                                                                          |
| 7      | GND     | 0 V supply                                                                                             | 0 V supply                                                                                                     | 0 V supply                                                                                                       |                                                                                                                                         |                                                                                                                                                          |                                                                                                                                                          |
| 8      | VDD     | Power supply                                                                                           | Power supply                                                                                                   | Power supply                                                                                                     |                                                                                                                                         |                                                                                                                                                          |                                                                                                                                                          |
| 9      | INT2    | Programmable interrupt 2 (INT2) / Data enabled (DEN)                                                   | Programmable interrupt 2 (INT2) / Data enabled (DEN) / I²C master external synchronization signal (MDRDY)      | Programmable interrupt 2 (INT2) / Data enabled (DEN)                                                             | Default: output forced to ground                                                                                                        | Default: output forced to ground                                                                                                                         | Default: output forced to ground                                                                                                                         |
| 10     | OCS_Aux | Leave unconnected                                                                                      | Leave unconnected                                                                                              | Auxiliary SPI 3/4-wire interface enabled                                                                         | Default: input with pull-up Pull-up is disabled if bit OIS_PU_DIS = 1 in PIN_CTRL (02h).                                                | Default: input with pull-up Pull-up is disabled if bit OIS_PU_DIS = 1 in PIN_CTRL (02h).                                                                 | Default: input without pull-up (regardless of the value of bit OIS_PU_DIS in PIN_CTRL (02h))                                                             |
| 11     | SDO_Aux | Connect to VDDIO or leave unconnected                                                                  | Connect to VDDIO or leave unconnected                                                                          | Auxiliary SPI 3-wire interface: leave unconnected / Auxiliary SPI 4-wire interface: serial data output (SDO_Aux) | Default: input with pull-up Pull-up is disabled if bit OIS_PU_DIS = 1 in PIN_CTRL (02h).                                                | Default: input with pull-up Pull-up is disabled if bit OIS_PU_DIS = 1 in PIN_CTRL (02h).                                                                 | Default: input without pull-up Pull-up is enabled if bit SIM_OIS = 1 (Aux_SPI 3-wire) in UI_CTRL1_OIS (70h) and bit OIS_PU_DIS = 0 in PIN_CTRL (02h).    |
| 12     | CS      | I²C/SPI mode selection (1:SPI idle mode / I²C communication enabled;                                   | I²C/SPI mode selection (1:SPI idle mode / I²C communication enabled; 0: SPI communication mode / I²C disabled) | I²C/SPI mode selection (1:SPI idle mode / I²C communication enabled; 0: SPI communication mode / I²C disabled)   | Default: input with pull-up Pull-up is disabled if bit I2C_disable = 1 in CTRL4_C (13h) and I3C_disable = 1 in CTRL9_XL (18h).          | Default: input with pull-up Pull-up is disabled if bit I2C_disable = 1 in CTRL4_C (13h) and I3C_disable = 1 in CTRL9_XL (18h).                           | Default: input with pull-up Pull-up is disabled if bit I2C_disable = 1 in CTRL4_C (13h) and I3C_disable = 1 in CTRL9_XL (18h).                           |

<!-- image -->

LSM6DSOX

Application hints

| pin#   | Name   | Mode 1 function                                                                                             | Mode 2 function                                                                                             | Mode 3 / mode 4 function                                                                                    | Pin status mode 1              | Pin status mode 2              | Pin status mode 3/4 (1)        |
|--------|--------|-------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|--------------------------------|--------------------------------|--------------------------------|
|        |        | 0: SPI communication mode / I²C disabled)                                                                   |                                                                                                             |                                                                                                             |                                |                                |                                |
| 13     | SCL    | I²C/MIPI I3C SM serial clock (SCL) / SPI serial port clock (SPC)                                            | I²C/MIPI I3C SM serial clock (SCL) / SPI serial port clock (SPC)                                            | I²C/MIPI I3C SM serial clock (SCL) / SPI serial port clock (SPC)                                            | Default: input without pull-up | Default: input without pull-up | Default: input without pull-up |
| 14     | SDA    | I²C/MIPI I3C SM serial data (SDA) / SPI serial data input (SDI) / 3-wire interface serial data output (SDO) | I²C/MIPI I3C SM serial data (SDA) / SPI serial data input (SDI) / 3-wire interface serial data output (SDO) | I²C/MIPI I3C SM serial data (SDA) / SPI serial data input (SDI) / 3-wire interface serial data output (SDO) | Default: input without pull-up | Default: input without pull-up | Default: input without pull-up |

1. Mode 3 is enabled when the OIS\_EN\_SPI2 bit in the UI\_CTRL1\_OIS (70h) / SPI2\_CTRL1\_OIS (70h) registers is set to 1. Mode 4 is enabled when both the OIS\_EN\_SPI2 bit and the Mode4\_EN bit in the UI\_CTRL1\_OIS (70h) / SPI2\_CTRL1\_OIS (70h) registers are set to 1.
2. INT1 must be set to 0 or left unconnected during power-on if the I²C/SPI interfaces are used.

The internal pull-up value is from 30 kΩ to 50 kΩ, depending on VDDIO.

Note:

The procedure to enable the pull-up on pins 2 and 3 is as follows:

1. From the primary I²C/I³C/SPI interface: write 40h in the register at address 01h (enable access to the sensor hub registers)
2. From the primary I²C/I³C/SPI interface: write 08h in the register at address 14h (enable the pull-up on pins 2 and 3)
3. From the primary I²C/I³C/SPI interface: write 00h in the register at address 01h (disable access to the sensor hub registers)

<!-- image -->

<!-- image -->

## 8 Register mapping

The table given below provides a list of the 8/16-bit registers embedded in the device and the corresponding addresses.

All these registers are accessible from the primary SPI/I²C/MIPI I3C SM  interface only.

Table 21. Registers address map

|                  | Type   | Register address   | Register address   | Default   | Comment   |
|------------------|--------|--------------------|--------------------|-----------|-----------|
| Name             |        | Hex                | Binary             |           |           |
| FUNC_CFG_ACCESS  | R/W    | 01                 | 00000001           | 00000000  |           |
| PIN_CTRL         | R/W    | 02                 | 00000010           | 00111111  |           |
| RESERVED         | -      | 03                 | 00000011           |           |           |
| S4S_TPH_L        | R/W    | 04                 | 00000100           | 00000000  |           |
| S4S_TPH_H        | R/W    | 05                 | 00000101           | 00000000  |           |
| S4S_RR           | R/W    | 06                 | 00000110           | 00000000  |           |
| FIFO_CTRL1       | R/W    | 07                 | 00000111           | 00000000  |           |
| FIFO_CTRL2       | R/W    | 08                 | 00001000           | 00000000  |           |
| FIFO_CTRL3       | R/W    | 09                 | 00001001           | 00000000  |           |
| FIFO_CTRL4       | R/W    | 0A                 | 00001010           | 00000000  |           |
| COUNTER_BDR_REG1 | R/W    | 0B                 | 00001011           | 00000000  |           |
| COUNTER_BDR_REG2 | R/W    | 0C                 | 00001100           | 00000000  |           |
| INT1_CTRL        | R/W    | 0D                 | 00001101           | 00000000  |           |
| INT2_CTRL        | R/W    | 0E                 | 00001110           | 00000000  |           |
| WHO_AM_I         | R      | 0F                 | 00001111           | 01101100  | R (SPI2)  |
| CTRL1_XL         | R/W    | 10                 | 00010000           | 00000000  | R (SPI2)  |
| CTRL2_G          | R/W    | 11                 | 00010001           | 00000000  | R (SPI2)  |
| CTRL3_C          | R/W    | 12                 | 00010010           | 00000100  | R (SPI2)  |
| CTRL4_C          | R/W    | 13                 | 00010011           | 00000000  | R (SPI2)  |
| CTRL5_C          | R/W    | 14                 | 00010100           | 00000000  | R (SPI2)  |
| CTRL6_C          | R/W    | 15                 | 00010101           | 00000000  | R (SPI2)  |
| CTRL7_G          | R/W    | 16                 | 00010110           | 00000000  | R (SPI2)  |
| CTRL8_XL         | R/W    | 17                 | 0001 0111          | 00000000  | R (SPI2)  |
| CTRL9_XL         | R/W    | 18                 | 00011000           | 11100000  | R (SPI2)  |
| CTRL10_C         | R/W    | 19                 | 00011001           | 00000000  | R (SPI2)  |
| ALL_INT_SRC      | R      | 1A                 | 00011010           | output    |           |
| WAKE_UP_SRC      | R      | 1B                 | 00011011           | output    |           |
| TAP_SRC          | R      | 1C                 | 00011100           | output    |           |
| D6D_SRC          | R      | 1D                 | 00011101           | output    |           |
| STATUS_REG       | R      | 1E                 | 00011110           | output    |           |
| RESERVED         | -      | 1F                 | 00011111           |           |           |
| OUT_TEMP_L       | R      | 20                 | 00100000           | output    |           |
| OUT_TEMP_H       | R      | 21                 | 00100001           | output    |           |
| OUTX_L_G         | R      | 22                 | 00100010           | output    |           |

DS12814 - Rev 4

<!-- image -->

## LSM6DSOX

## Register mapping

| Name                     | Type   | Register address   | Register address   | Default   | Comment   |
|--------------------------|--------|--------------------|--------------------|-----------|-----------|
|                          |        | Hex                | Binary             |           |           |
| OUTX_H_G                 | R      | 23                 | 00100011           | output    |           |
| OUTY_L_G                 | R      | 24                 | 00100100           | output    |           |
| OUTY_H_G                 | R      | 25                 | 00100101           | output    |           |
| OUTZ_L_G                 | R      | 26                 | 00100110           | output    |           |
| OUTZ_H_G                 | R      | 27                 | 00100111           | output    |           |
| OUTX_L_A                 | R      | 28                 | 00101000           | output    |           |
| OUTX_H_A                 | R      | 29                 | 00101001           | output    |           |
| OUTY_L_A                 | R      | 2A                 | 00101010           | output    |           |
| OUTY_H_A                 | R      | 2B                 | 00101011           | output    |           |
| OUTZ_L_A                 | R      | 2C                 | 00101100           | output    |           |
| OUTZ_H_A                 | R      | 2D                 | 00101101           | output    |           |
| RESERVED                 | -      | 2E-34              |                    |           |           |
| EMB_FUNC_STATUS_MAINPAGE | R      | 35                 | 00110101           | output    |           |
| FSM_STATUS_A_MAINPAGE    | R      | 36                 | 00110110           | output    |           |
| FSM_STATUS_B_MAINPAGE    | R      | 37                 | 00110111           | output    |           |
| MLC_STATUS_MAINPAGE      | R      | 38                 | 00111000           | output    |           |
| STATUS_MASTER_MAINPAGE   | R      | 39                 | 00111001           | output    |           |
| FIFO_STATUS1             | R      | 3A                 | 00111010           | output    |           |
| FIFO_STATUS2             | R      | 3B                 | 00111011           | output    |           |
| RESERVED                 | -      | 3C-3F              |                    |           |           |
| TIMESTAMP0               | R      | 40                 | 01000000           | output    | R (SPI2)  |
| TIMESTAMP1               | R      | 41                 | 01000001           | output    | R (SPI2)  |
| TIMESTAMP2               | R      | 42                 | 01000010           | output    | R (SPI2)  |
| TIMESTAMP3               | R      | 43                 | 01000011           | output    | R (SPI2)  |
| RESERVED                 | -      | 44-48              |                    |           |           |
| UI_STATUS_REG_OIS        | R      | 49                 | 01001001           | output    |           |
| UI_OUTX_L_G_OIS          | R      | 4A                 | 01001010           | output    |           |
| UI_OUTX_H_G_OIS          | R      | 4B                 | 01001011           | output    |           |
| UI_OUTY_L_G_OIS          | R      | 4C                 | 01001100           | output    |           |
| UI_OUTY_H_G_OIS          | R      | 4D                 | 01001101           | output    |           |
| UI_OUTZ_L_G_OIS          | R      | 4E                 | 01001110           | output    |           |
| UI_OUTZ_H_G_OIS          | R      | 4F                 | 01001111           | output    |           |
| UI_OUTX_L_A_OIS          | R      | 50                 | 01010000           | output    |           |
| UI_OUTX_H_A_OIS          | R      | 51                 | 01010001           | output    |           |
| UI_OUTY_L_A_OIS          | R      | 52                 | 01010010           | output    |           |
| UI_OUTY_H_A_OIS          | R      | 53                 | 01010011           | output    |           |
| UI_OUTZ_L_A_OIS          | R      | 54                 | 01010100           | output    |           |
| UI_OUTZ_H_A_OIS          | R      | 55                 | 01010101           | output    |           |
| TAP_CFG0                 | R/W    | 56                 | 01010110           | 00000000  |           |
| TAP_CFG1                 | R/W    | 57                 | 01010111           | 00000000  |           |

DS12814 - Rev 4

<!-- image -->

## LSM6DSOX

## Register mapping

|                    | Type                                                          | Register address   | Register address   | Default   |         |
|--------------------|---------------------------------------------------------------|--------------------|--------------------|-----------|---------|
| Name               |                                                               | Hex                | Binary             |           | Comment |
| TAP_CFG2           | R/W                                                           | 58                 | 01011000           | 00000000  |         |
| TAP_THS_6D         | R/W                                                           | 59                 | 01011001           | 00000000  |         |
| INT_DUR2           | R/W                                                           | 5A                 | 01011010           | 00000000  |         |
| WAKE_UP_THS        | R/W                                                           | 5B                 | 01011011           | 00000000  |         |
| WAKE_UP_DUR        | R/W                                                           | 5C                 | 01011100           | 00000000  |         |
| FREE_FALL          | R/W                                                           | 5D                 | 01011101           | 00000000  |         |
| MD1_CFG            | R/W                                                           | 5E                 | 01011110           | 00000000  |         |
| MD2_CFG            | R/W                                                           | 5F                 | 01011111           | 00000000  |         |
| S4S_ST_CMD_CODE    | R/W                                                           | 60                 | 01100000           | 00000000  |         |
| S4S_DT_REG         | R/W                                                           | 61                 | 01100001           | 00000000  |         |
| I3C_BUS_AVB        | R/W                                                           | 62                 | 01100010           | 00000000  |         |
| INTERNAL_FREQ_FINE | R                                                             | 63                 | 01100011           | output    |         |
| RESERVED           | -                                                             | 64-6E              |                    |           |         |
| UI_INT_OIS         | R (SPI2 full-control mode) RW (primary IF full-control mode)  | 6F                 | 01101111           | 00000000  |         |
| UI_CTRL1_OIS       | R (SPI2 full-control mode) RW (primary IF full-control mode)  | 70                 | 01110000           | 00000000  |         |
| UI_CTRL2_OIS       | R (SPI2 full-control mode) RW (primary IF full-control mode)  | 71                 | 01110001           | 00000000  |         |
| UI_CTRL3_OIS       | R (SPI2 full-control mode) R/W (primary IF full-control mode) | 72                 | 01110010           | 00000000  |         |
| X_OFS_USR          | R/W                                                           | 73                 | 01110011           | 00000000  |         |
| Y_OFS_USR          | R/W                                                           | 74                 | 01110100           | 00000000  |         |
| Z_OFS_USR          | R/W                                                           | 75                 | 01110101           | 00000000  |         |
| RESERVED           | -                                                             | 76-77              |                    |           |         |
| FIFO_DATA_OUT_TAG  | R                                                             | 78                 | 01111000           | output    |         |
| FIFO_DATA_OUT_X_L  | R                                                             | 79                 | 01111001           | output    |         |
| FIFO_DATA_OUT_X_H  | R                                                             | 7A                 | 01111010           | output    |         |
| FIFO_DATA_OUT_Y_L  | R                                                             | 7B                 | 01111011           | output    |         |
| FIFO_DATA_OUT_Y_H  | R                                                             | 7C                 | 01111100           | output    |         |
| FIFO_DATA_OUT_Z_L  | R                                                             | 7D                 | 01111101           | output    |         |
| FIFO_DATA_OUT_Z_H  | R                                                             | 7E                 | 01111110           | output    |         |

Reserved registers must not be changed. Writing to those registers may cause permanent damage to the device.

The content of the registers that are loaded at boot should not be changed. They contain the factory calibration values. Their content is automatically restored when the device is powered up.

DS12814 - Rev 4

<!-- image -->

## 9 Register description

The device contains a set of registers which are used to control its behavior and to retrieve linear acceleration, angular rate and temperature data. The register addresses, made up of 7 bits, are used to identify them and to write the data through the serial interface.

## 9.1 FUNC\_CFG\_ACCESS (01h)

Enable embedded functions register (R/W)

## Table 22. FUNC\_CFG\_ACCESS register

<!-- image -->

| FUNC_CFG_ ACCESS   | SHUB_REG _ACCESS   | 0 (1)   | 0 (1)   | 0 (1)   | 0 (1)   | 0 (1)   | OIS_CTRL _FROM_UI   |
|--------------------|--------------------|---------|---------|---------|---------|---------|---------------------|

1. This bit must be set to 0 for the correct operation of the device.
1. Details concerning the embedded functions configuration registers are available in Section 12: Embedded functions register mapping and Section 13: Embedded functions register description.
2. Details concerning the sensor hub registers are available in Section 16: Sensor hub register mapping and Section 17: Sensor hub register description.

Table 23. FUNC\_CFG\_ACCESS register description

<!-- image -->

| FUNC_CFG_ACCESS   | Enables access to the embedded functions configuration registers. (1) Default value: 0                                                                                                                                    |
|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SHUB_REG_ACCESS   | Enables access to the sensor hub (I²C master) registers. (2) Default value: 0                                                                                                                                             |
| OIS_CTRL_FROM_UI  | Enables full control of the OIS configurations from the primary interface. Default value: 0 (0: OIS chain full control from the primary interface disabled; 1: OIS chain full control from the primary interface enabled) |

## 9.2 PIN\_CTRL (02h)

Enable/disable pull-up of SDO, OCS\_AUX, SDO\_AUX pins register (R/W)

## Table 24. PIN\_CTRL register

| OIS_ PU_DIS   | SDO_ PU_EN   | 1 (1)   | 1 (1)   | 1 (1)   | 1 (1)   | 1 (1)   | 1 (1)   |
|---------------|--------------|---------|---------|---------|---------|---------|---------|

1. This bit must be set to 1 for the correct operation of the device.

Table 25. PIN\_CTRL register description

| OIS_PU_DIS   | Disables pull-up on both OCS_Aux and SDO_Aux pins (for mode 1 and mode 2). For further details about the configuration of the pull-up resistors in mode 3 and mode 4, refer to Table 20. (0: OCS_Aux and SDO_Aux pins with pull-up; 1: OCS_Aux and SDO_Aux pins pull-up disconnected)   |
|--------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SDO_PU_EN    | Enables pull-up on SDO pin (0: SDO pin pull-up disconnected (default); 1: SDO pin with pull-up)                                                                                                                                                                                         |

DS12814 - Rev 4

<!-- image -->

## 9.3 S4S\_TPH\_L (04h)

Sensor synchronization time frame register (R/W)

## Table 26. S4S\_TPH\_L register

| TPH_H_ SEL   | TPH_L_6   | TPH_L_5   | TPH_L_4   | TPH_L_3   | TPH_L_2   | TPH_L_1   | TPH_L_0   |
|--------------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|

## Table 27. S4S\_TPH\_L register description

| TPH_H_SEL   | Chooses if the TPH formula must be taken into account (see equation below).                                                             |
|-------------|-----------------------------------------------------------------------------------------------------------------------------------------|
| TPH_L_[6:0] | S4S time frame expressed in number of samples as described in the equation below. If TPH_H_SEL=0 and TPH_L_[6:0] = d0, S4S is disabled. |

When TPH\_H\_SEL = 0:

TPH [#Samples] = 2 x TPH\_L[6:0]

When TPH\_H\_SEL = 1:

TPH [#Samples] = 2 x TPH\_L[6:0] + 256 x TPH\_H[7:0]

## 9.4 S4S\_TPH\_H (05h)

Sensor synchronization time frame register (R/W)

## Table 28. S4S\_TPH\_H register

| TPH_H_7   | TPH_H_6   | TPH_H_5   | TPH_H_4   | TPH_H_3   | TPH_H_2   | TPH_H_1   | TPH_H_0   |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|

## Table 29. S4S\_TPH\_H register description

S4S time frame expressed in number of samples. Only if the TPH\_H\_SEL bit in S4S\_TPH\_L (04h) is high, is the value of this register taken into account as described in the equation in S4S\_TPH\_L (04h)

TPH\_H\_[7:0]

## 9.5 S4S\_RR (06h)

Sensor synchronization resolution ratio register (R/W)

## Table 30. S4S\_RR register

| 0 (1)   | 0 (1)   | 0 (1)   | 0 (1)   | 0 (1)   | 0 (1)   | RR_1   | RR_0   |
|---------|---------|---------|---------|---------|---------|--------|--------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 31. S4S\_RR register description

| RR_[1:0]   | (00: S4S, DT resolution 2 11 ; 12   |
|------------|-------------------------------------|
| RR_[1:0]   | 01: S4S, DT resolution 2 ;          |
| RR_[1:0]   | 10: S4S, DT resolution 2 13 ;       |
| RR_[1:0]   | 11: S4S, DT resolution 2 14 )       |

<!-- image -->

## 9.6 FIFO\_CTRL1 (07h)

FIFO control register 1 (R/W)

DS12814 - Rev 4

## Table 32. FIFO\_CTRL1 register

| WTM7   | WTM6   | WTM5   | WTM4   | WTM3   | WTM2   | WTM1   | WTM0   |
|--------|--------|--------|--------|--------|--------|--------|--------|

## Table 33. FIFO\_CTRL1 register description

| WTM[7:0]   | FIFO watermark threshold, in conjunction with WTM8 in FIFO_CTRL2 (08h) 1 LSB = 1 sensor (6 bytes) + TAG (1 byte) written in FIFO   |
|------------|------------------------------------------------------------------------------------------------------------------------------------|

## 9.7 FIFO\_CTRL2 (08h)

FIFO control register 2 (R/W)

## Table 34. FIFO\_CTRL2 register

| STOP_ON _WTM   | FIFO_ COMPR_RT_ EN   | 0 (1)   | ODRCHG _EN   | 0 (1)   | UNCOPTR _RATE_1   | UNCOPTR _RATE_0   | WTM8   |
|----------------|----------------------|---------|--------------|---------|-------------------|-------------------|--------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 35. FIFO\_CTRL2 register description

| STOP_ON_WTM          | Sensing chain FIFO stop values memorization at threshold level (0: FIFO depth is not limited (default); 1: FIFO depth is limited to threshold level, defined in FIFO_CTRL1 (07h) and FIFO_CTRL2 (08h))                                                                                 |
|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| FIFO_COMPR_RT_EN (1) | Enables/disables compression algorithm runtime                                                                                                                                                                                                                                         |
| ODRCHG_EN            | Enables ODR CHANGE virtual sensor to be batched in FIFO                                                                                                                                                                                                                                |
| UNCOPTR_RATE_[1:0]   | This field configures the compression algorithm to write noncompressed data at each rate. (0: writing noncompressed data is not forced; 1: noncompressed data every 8 batch data rate; 2: noncompressed data every 16 batch data rate; 3: noncompressed data every 32 batch data rate) |
| WTM8                 | FIFO watermark threshold, in conjunction with WTM_FIFO[7:0] in FIFO_CTRL1 (07h) 1 LSB = 1 sensor (6 bytes) + TAG (1 byte) written in FIFO The watermark flag rises when the number of bytes written in the FIFO is greater than or equal to the threshold level.                       |

1. This bit is active if the FIFO\_COMPR\_EN bit of EMB\_FUNC\_EN\_B (05h) is set to 1.

<!-- image -->

## 9.8 FIFO\_CTRL3 (09h)

FIFO control register 3 (R/W)

DS12814 - Rev 4

## Table 36. FIFO\_CTRL3 register

| BDR_GY_3   | BDR_GY_2   | BDR_GY_1   | BDR_GY_0   | BDR_XL_3   | BDR_XL_2   | BDR_XL_1   | BDR_XL_0   |
|------------|------------|------------|------------|------------|------------|------------|------------|

## Table 37. FIFO\_CTRL3 register description

<!-- image -->

| BDR_GY_[3:0]   | Selects batch data rate (write frequency in FIFO) for gyroscope data. (0000: gyroscope not batched in FIFO (default); 0001: 12.5 Hz; 0010: 26 Hz; 0011: 52 Hz; 0100: 104 Hz; 0101: 208 Hz; 0110: 417 Hz; 0111: 833 Hz; 1000: 1667 Hz; 1001: 3333 Hz; 1010: 6667 Hz; 1011: 6.5 Hz;                                 |
|----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| BDR_XL_[3:0]   | Selects batch data rate (write frequency in FIFO) for accelerometer data. (0000: accelerometer not batched in FIFO (default); 0001: 12.5 Hz; 0010: 26 Hz; 0011: 52 Hz; 0100: 104 Hz; 0101: 208 Hz; 0110: 417 Hz; 0111: 833 Hz; 1000: 1667 Hz; 1001: 3333 Hz; 1010: 6667 Hz; 1011: 1.6 Hz; 1100-1111: not allowed) |

<!-- image -->

## 9.9 FIFO\_CTRL4 (0Ah)

FIFO control register 4 (R/W)

DS12814 - Rev 4

## Table 38. FIFO\_CTRL4 register

| DEC_TS_ BATCH_1   | DEC_TS_ BATCH_0   | ODR_T_ BATCH_1   | ODR_T_ BATCH_0   | 0 (1)   | FIFO_ MODE2   | FIFO_ MODE1   | FIFO_ MODE0   |
|-------------------|-------------------|------------------|------------------|---------|---------------|---------------|---------------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 39. FIFO\_CTRL4 register description

| DEC_TS_BATCH_[1:0]   | Selects decimation for timestamp batching in FIFO. Write rate is the maximum rate between the accelerometer and gyroscope BDR divided by the decimation decoder. (00: timestamp not batched in FIFO (default); 01: decimation 1: max(BDR_XL[Hz],BDR_GY[Hz]) [Hz]; 10: decimation 8: max(BDR_XL[Hz],BDR_GY[Hz])/8 [Hz]; 11: decimation 32: max(BDR_XL[Hz],BDR_GY[Hz])/32 [Hz])                                                                                                                                              |
|----------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ODR_T_BATCH_[1:0]    | Selects batch data rate (write frequency in FIFO) for temperature data (00: temperature not batched in FIFO (default); 01: 1.6 Hz; 10: 12.5 Hz; 11: 52 Hz)                                                                                                                                                                                                                                                                                                                                                                 |
| FIFO_MODE[2:0]       | FIFO mode selection (000: bypass mode: FIFO disabled; 001: FIFO mode: stops collecting data when FIFO is full; 010: reserved; 011: continuous-to-FIFO mode: continuous mode until the trigger is deasserted, then FIFO mode; 100: bypass-to-continuous mode: bypass mode until the trigger is deasserted, then continuous mode; 101: reserved; 110: continuous mode: if the FIFO is full, the new sample overwrites the older one; 111: bypass-to-FIFO mode: bypass mode until the trigger is deasserted, then FIFO mode.) |

<!-- image -->

## 9.10 COUNTER\_BDR\_REG1 (0Bh)

Counter batch data rate register 1 (R/W)

## Table 40. COUNTER\_BDR\_REG1 register

| dataready_ pulsed   | RST_COUNT ER_BDR   | TRIG_COUN TER_BDR   | 0 (1)   | 0 (1)   | CNT_ BDR_TH_10   | CNT_ BDR_TH_9   | CNT_ BDR_TH_8   |
|---------------------|--------------------|---------------------|---------|---------|------------------|-----------------|-----------------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 41. COUNTER\_BDR\_REG1 register description

| dataready_pulsed   | Enables pulsed data-ready mode (0: data-ready latched mode (returns to 0 only after an interface reading) (default); 1: data-ready pulsed mode (the data ready pulses are 75 µs long)                                                                        |
|--------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| RST_COUNTER_BDR    | Resets the internal counter of batching events for a single sensor. This bit is automatically reset to zero if it was set to 1.                                                                                                                              |
| TRIG_COUNTER_BDR   | Selects the trigger for the internal counter of batching events between the accelerometer and gyroscope. (0: accelerometer batch event; 1: gyroscope batch event)                                                                                            |
| CNT_BDR_TH_[10:8]  | In conjunction with CNT_BDR_TH_[7:0] in COUNTER_BDR_REG2 (0Ch), sets the threshold for the internal counter of batching events. When this counter reaches the threshold, the counter is reset and the COUNTER_BDR_IA flag in FIFO_STATUS2 (3Bh) is set to 1. |

## 9.11 COUNTER\_BDR\_REG2 (0Ch)

Counter batch data rate register 2 (R/W)

## Table 42. COUNTER\_BDR\_REG2 register

| CNT_     | CNT_     | CNT_     | CNT_     | CNT_     | CNT_     | CNT_     | CNT_     |
|----------|----------|----------|----------|----------|----------|----------|----------|
| BDR_TH_7 | BDR_TH_6 | BDR_TH_5 | BDR_TH_4 | BDR_TH_3 | BDR_TH_2 | BDR_TH_1 | BDR_TH_0 |

Table 43. COUNTER\_BDR\_REG2 register description

| CNT_BDR_TH_[7:0]   | In conjunction with CNT_BDR_TH_[10:8] in COUNTER_BDR_REG1 (0Bh), sets the threshold for the internal counter of batch events. When this counter reaches the threshold, the counter is reset and the COUNTER_BDR_IA flag in FIFO_STATUS2 (3Bh) is set to 1.   |
|--------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

DS12814 - Rev 4

<!-- image -->

## 9.12 INT1\_CTRL (0Dh)

INT1 pin control register (R/W)

Each bit in this register enables a signal to be carried over INT1 when the MIPI I3C SM dynamic address is not assigned (I²C or SPI is used). Some bits can be also used to trigger an IBI (in-band interrupt) when the MIPI I3C SM  interface is used. The output of the pin is the OR combination of the signals selected here and in MD1\_CFG (5Eh).

Table 44. INT1\_CTRL register

| DEN_DRDY _flag   | INT_1 CNT_BDR   | INT1_ FIFO_FULL   | INT1_ FIFO_OVR   | INT1_ FIFO_TH   | INT1_ BOOT   | INT1_ DRDY_G   | INT1_ DRDY_XL   |
|------------------|-----------------|-------------------|------------------|-----------------|--------------|----------------|-----------------|

## Table 45. INT1\_CTRL register description

| DEN_DRDY_flag   | Sends DEN_DRDY (DEN stamped on the sensor data flag) to the INT1 pin                                                                         |
|-----------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| INT1_CNT_BDR    | Enables a COUNTER_BDR_IA interrupt on INT1                                                                                                   |
| INT1_FIFO_FULL  | Enables FIFO full flag interrupt on the INT1 pin. It can be also used to trigger an IBI when the MIPI I3C SM interface is used.              |
| INT1_FIFO_OVR   | Enables a FIFO overrun interrupt on the INT1 pin. It can be also used to trigger an IBI when the MIPI I3C SM interface is used.              |
| INT1_FIFO_TH    | Enables a FIFO threshold interrupt on the INT1 pin. It can be also used to trigger an IBI when the MIPI I3C SM interface is used.            |
| INT1_BOOT       | Enables the boot status on the INT1 pin                                                                                                      |
| INT1_DRDY_G     | Enables a gyroscope data-ready interrupt on the INT1 pin. It can be also used to trigger an IBI when the MIPI I3C SM interface is used.      |
| INT1_DRDY_XL    | Enables an accelerometer data-ready interrupt on the INT1 pin. It can be also used to trigger an IBI when the MIPI I3C SM interface is used. |

DS12814 - Rev 4

<!-- image -->

## 9.13 INT2\_CTRL (0Eh)

INT2 pin control register (R/W)

Each bit in this register enables a signal to be carried over INT2 when the MIPI I3C SM  dynamic address is not assigned (I²C or SPI is used). Some bits can be also used to trigger an IBI when the I3C interface is used. The output of the pin is the OR combination of the signals selected here and in MD2\_CFG (5Fh).

Table 46. INT2\_CTRL register

| 0 (1)   | INT2_ CNT_BDR   | INT2_ FIFO_FULL   | INT2_ FIFO_OVR   | INT2_ FIFO_TH   | INT2_ DRDY_TEMP   | INT2_ DRDY_G   | INT2_ DRDY_XL   |
|---------|-----------------|-------------------|------------------|-----------------|-------------------|----------------|-----------------|

1. This bit must be set to 0 for the correct operation of the device.

Table 47. INT2\_CTRL register description

| INT2_CNT_BDR   | Enables a COUNTER_BDR_IA interrupt on INT2                                                                                                                                             |
|----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| INT2_FIFO_FULL | Enables a FIFO full flag interrupt on the INT2 pin                                                                                                                                     |
| INT2_FIFO_OVR  | Enables a FIFO overrun interrupt on the INT2 pin                                                                                                                                       |
| INT_FIFO_TH    | Enables a FIFO threshold interrupt on the INT2 pin                                                                                                                                     |
| INT2_DRDY_TEMP | Enables a temperature sensor data-ready interrupt on the INT2 pin. It can be also used to trigger an IBI when the MIPI I3C SM interface is used and INT2_ON_INT1 = 1 in CTRL4_C (13h). |
| INT2_DRDY_G    | Gyroscope data-ready interrupt on the INT2 pin                                                                                                                                         |
| INT2_DRDY_XL   | Accelerometer data-ready interrupt on the INT2 pin                                                                                                                                     |

## 9.14 WHO\_AM\_I (0Fh)

WHO\_AM\_I register (R). This is a read-only register. Its value is fixed at 6Ch.

Table 48. WhoAmI register

| 0   | 1   | 1   | 0   | 1   | 1   | 0   | 0   |
|-----|-----|-----|-----|-----|-----|-----|-----|

DS12814 - Rev 4

<!-- image -->

## 9.15 CTRL1\_XL (10h)

Accelerometer control register 1 (R/W)

DS12814 - Rev 4

Table 49. CTRL1\_XL register

| ODR_XL3   | ODR_XL2   | ODR_XL1   | ODR_XL0   | FS1_XL   | FS0_XL   | LPF2_XL_EN   | 0 (1)   |
|-----------|-----------|-----------|-----------|----------|----------|--------------|---------|

1. This bit must be set to 0 for the correct operation of the device.

Table 50. CTRL1\_XL register description

| ODR_XL[3:0]   | Accelerometer ODR selection (see Table 51)                                                                             |
|---------------|------------------------------------------------------------------------------------------------------------------------|
| FS[1:0]_XL    | Accelerometer full-scale selection (see Table 52)                                                                      |
| LPF2_XL_EN    | (0: output from first stage digital filtering selected (default); 1: output from LPF2 second filtering stage selected) |

Table 51. Accelerometer ODR register setting

|   ODR_XL3 |   ODR_XL2 | ODR_XL1   | ODR_XL0   | ODR selection [Hz] when XL_HM_MODE = 1 in CTRL6_C (15h)   | ODR selection [Hz] when XL_HM_MODE = 0 in CTRL6_C (15h)   |
|-----------|-----------|-----------|-----------|-----------------------------------------------------------|-----------------------------------------------------------|
|         0 |         0 | 0         | 0         | Power-down                                                | Power-down                                                |
|         1 |         0 | 1         | 1         | 1.6 Hz (low-power mode only)                              | 12.5 Hz (high-performance mode)                           |
|         0 |         0 | 0         | 1         | 12.5 Hz (low-power mode)                                  | 12.5 Hz (high-performance mode)                           |
|         0 |         0 | 1         | 0         | 26 Hz (low-power mode)                                    | 26 Hz (high-performance mode)                             |
|         0 |         0 | 1         | 1         | 52 Hz (low-power mode)                                    | 52 Hz (high-performance mode)                             |
|         0 |         1 | 0         | 0         | 104 Hz (normal mode)                                      | 104 Hz (high-performance mode)                            |
|         0 |         1 | 0         | 1         | 208 Hz (normal mode)                                      | 208 Hz (high-performance mode)                            |
|         0 |         1 | 1         | 0         | 416 Hz (high-performance mode)                            | 416 Hz (high-performance mode)                            |
|         0 |         1 | 1         | 1         | 833 Hz (high-performance mode)                            | 833 Hz (high-performance mode)                            |
|         1 |         0 | 0         | 0         | 1.66 kHz (high-performance mode)                          | 1.66 kHz (high-performance mode)                          |
|         1 |         0 | 0         | 1         | 3.33 kHz (high-performance mode)                          | 3.33 kHz (high-performance mode)                          |
|         1 |         0 | 1         | 0         | 6.66 kHz (high-performance mode)                          | 6.66 kHz (high-performance mode)                          |
|         1 |         1 | x         | x         | Not allowed                                               | Not allowed                                               |

Table 52. Accelerometer full-scale selection

| FS[1:0]_XL   | XL_FS_MODE = 0 in CTRL8_XL (17h)   | XL_FS_MODE = 1 in CTRL8_XL (17h)   |
|--------------|------------------------------------|------------------------------------|
| 00 (default) | ±2 g                               | ±2 g                               |
| 01           | ±16 g                              | ±2 g                               |
| 10           | ±4 g                               | ±4 g                               |
| 11           | ±8 g                               | ±8 g                               |

<!-- image -->

## 9.16 CTRL2\_G (11h)

Gyroscope control register 2 (R/W)

## Table 53. CTRL2\_G register

| ODR_G3   | ODR_G2   | ODR_G1   | ODR_G0   | FS1_G   | FS0_G   | FS_125   | 0 (1)   |
|----------|----------|----------|----------|---------|---------|----------|---------|

1. This bit must be set to 0 for the correct operation of the device.

Table 54. CTRL2\_G register description

| ODR_G[3:0]   | Gyroscope output data rate selection. Default value: 0000 (Refer to Table 55)                                 |
|--------------|---------------------------------------------------------------------------------------------------------------|
| FS[1:0]_G    | Gyroscope UI chain full-scale selection (00: ±250 dps; 01: ±500 dps; 10: ±1000 dps; 11: ±2000 dps)            |
| FS_125       | Selects gyroscope UI chain full-scale ±125 dps (0: FS selected through bits FS[1:0]_G; 1: FS set to ±125 dps) |

Table 55. Gyroscope ODR configuration setting

|   ODR_G3 |   ODR_G2 |   ODR_G1 |   ODR_G0 | ODR [Hz] when G_HM_MODE = 1 in CTRL7_G (16h)   | ODR [Hz] when G_HM_MODE = 0 in CTRL7_G (16h)   |
|----------|----------|----------|----------|------------------------------------------------|------------------------------------------------|
|        0 |        0 |        0 |        0 | Power down                                     | Power down                                     |
|        0 |        0 |        0 |        1 | 12.5 Hz (low-power mode)                       | 12.5 Hz (high-performance mode)                |
|        0 |        0 |        1 |        0 | 26 Hz (low-power mode)                         | 26 Hz (high-performance mode)                  |
|        0 |        0 |        1 |        1 | 52 Hz (low-power mode)                         | 52 Hz (high-performance mode)                  |
|        0 |        1 |        0 |        0 | 104 Hz (normal mode)                           | 104 Hz (high-performance mode)                 |
|        0 |        1 |        0 |        1 | 208 Hz (normal mode)                           | 208 Hz (high performance)                      |
|        0 |        1 |        1 |        0 | 416 Hz (high-performance mode)                 | 416 Hz (high-performance mode)                 |
|        0 |        1 |        1 |        1 | 833 Hz (high-performance mode)                 | 833 Hz (high-performance mode)                 |
|        1 |        0 |        0 |        0 | 1.66 kHz (high-performance mode)               | 1.66 kHz (high-performance mode)               |
|        1 |        0 |        0 |        1 | 3.33 kHz (high-performance mode)               | 3.33 kHz (high-performance mode)               |
|        1 |        0 |        1 |        0 | 6.66 kHz (high-performance mode)               | 6.66 kHz (high-performance mode)               |
|        1 |        0 |        1 |        1 | Not available                                  | Not available                                  |

DS12814 - Rev 4

<!-- image -->

## 9.17 CTRL3\_C (12h)

Control register 3 (R/W)

DS12814 - Rev 4

## Table 56. CTRL3\_C register

| BOOT   | BDU   | H_LACTIVE   | PP_OD   | SIM   | IF_INC   | 0 (1)   | SW_RESET   |
|--------|-------|-------------|---------|-------|----------|---------|------------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 57. CTRL3\_C register description

| BOOT      | Reboots memory content. Default value: 0 (0: normal mode; 1: reboot memory content) This bit is automatically cleared.                                    |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| BDU       | Block data update. Default value: 0 (0: continuous update; 1: output registers are not updated until MSB and LSB have been read)                          |
| H_LACTIVE | Interrupt activation level. Default value: 0 (0: interrupt output pins active high; 1: interrupt output pins active low)                                  |
| PP_OD     | Push-pull/open-drain selection on the INT1 and INT2 pins. Default value: 0 (0: push-pull mode; 1: open-drain mode)                                        |
| SIM       | SPI serial interface mode selection. Default value: 0 (0: 4-wire interface; 1: 3-wire interface)                                                          |
| IF_INC    | Register address automatically incremented during a multiple byte access with a serial interface (I²C or SPI). Default value: 1 (0: disabled; 1: enabled) |
| SW_RESET  | Software reset. Default value: 0 (0: normal mode; 1: reset device) This bit is automatically cleared.                                                     |

<!-- image -->

## 9.18 CTRL4\_C (13h)

Control register 4 (R/W)

<!-- image -->

## Table 58. CTRL4\_C register

| 0 (1)   | SLEEP_G   | INT2_on _INT1   | 0 (1)   | DRDY_ MASK   | I2C_disable   | LPF1_ SEL_G   | 0 (1)   |
|---------|-----------|-----------------|---------|--------------|---------------|---------------|---------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 59. CTRL4\_C register description

| SLEEP_G      | Enables gyroscope sleep mode. Default value: 0 (0: disabled; 1: enabled)                                                                                                                  |
|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| INT2_on_INT1 | Enables all interrupt signals available on the INT1 pin. Default value: 0 (0: interrupt signals divided between the INT1 and INT2 pins; 1: all interrupt signals in logic or on INT1 pin) |
| DRDY_MASK    | Enables data available (0: disabled; 1: mask DRDY on pin (both accelerometer and gyroscope) until filter settling ends (accelerometer and gyroscope independently masked).                |
| I2C_disable  | Disables I²C interface. Default value: 0 (0: SPI, I²C, and MIPI I3C SM interfaces enabled (default); 1: I²C interface disabled)                                                           |
| LPF1_SEL_G   | Enables gyroscope digital LPF1 if the auxiliary SPI is disabled; the bandwidth can be selected through FTYPE [2:0] in CTRL6_C (15h). (0: disabled; 1: enabled)                            |

DS12814 - Rev 4

<!-- image -->

## 9.19 CTRL5\_C (14h)

Control register 5 (R/W)

DS12814 - Rev 4

## Table 60. CTRL5\_C register

| XL_ULP_EN   | ROUNDING1   | ROUNDING0   | ROUNDING_ STATUS   | ST1_G   | ST0_G   | ST1_XL   | ST0_XL   |
|-------------|-------------|-------------|--------------------|---------|---------|----------|----------|

## Table 61. CTRL5\_C register description

| XL_ULP_EN        | Enables accelerometer ultralow-power mode. Default value: 0 (1) (0: ultralow-power mode disabled; 1: ultralow-power mode enabled)                                                                                                                                                                                                                                                           |
|------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ROUNDING[1:0]    | Circular burst mode (wraparound) read from the output registers. Default value: 00 (00: no wraparound; 01: accelerometer only; 10: gyroscope only; 11: gyroscope + accelerometer)                                                                                                                                                                                                           |
| ROUNDING_ STATUS | Source register wraparound function in ALL_INT_SRC (1Ah), WAKE_UP_SRC (1Bh), TAP_SRC (1Ch), D6D_SRC (1Dh), STATUS_REG (1Eh) and EMB_FUNC_STATUS_MAINPAGE (35h), FSM_STATUS_A_MAINPAGE (36h), FSM_STATUS_B_MAINPAGE (37h), MLC_STATUS_MAINPAGE (38h), STATUS_MASTER_MAINPAGE (39h), FIFO_STATUS1 (3Ah), FIFO_STATUS2 (3Bh). Default value: 0 (0: wraparound disabled; 1: wraparound enabled) |
| ST[1:0]_G        | Enables angular rate sensor self-test. Default value: 00 (00: self-test disabled; other: refer to Table 62)                                                                                                                                                                                                                                                                                 |
| ST[1:0]_XL       | Enables linear acceleration sensor self-test. Default value: 00 (00: self-test disabled; other: refer to Table 63)                                                                                                                                                                                                                                                                          |

1. Further details about the accelerometer ultra-low-power mode are provided in Section 6.2.1: Accelerometer ultralow-power mode.

Table 62. Angular rate sensor self-test mode selection

|   ST1_G |   ST0_G | Self-test mode          |
|---------|---------|-------------------------|
|       0 |       0 | Normal mode             |
|       0 |       1 | Positive sign self-test |
|       1 |       0 | Not allowed             |
|       1 |       1 | Negative sign self-test |

Table 63. Linear acceleration sensor self-test mode selection

|   ST1_XL |   ST0_XL | Self-test mode          |
|----------|----------|-------------------------|
|        0 |        0 | Normal mode             |
|        0 |        1 | Positive sign self-test |
|        1 |        0 | Negative sign self-test |
|        1 |        1 | Not allowed             |

<!-- image -->

## 9.20 CTRL6\_C (15h)

Control register 6 (R/W)

## Table 64. CTRL6\_C register

| TRIG_EN   | LVL1_EN   | LVL2_EN   | XL_HM_ MODE   | USR_ OFF_W   | FTYPE_2   | FTYPE_1   | FTYPE_0   |
|-----------|-----------|-----------|---------------|--------------|-----------|-----------|-----------|

Table 65. CTRL6\_C register description

| TRIG_EN    | Enables DEN data edge-sensitive trigger mode. Refer to Table 66.                                                                                                       |
|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| LVL1_EN    | Enables DEN data level-sensitive trigger mode. Refer to Table 66.                                                                                                      |
| LVL2_EN    | Enables DEN level-sensitive latched mode. Refer to Table 66.                                                                                                           |
| XL_HM_MODE | Disables high-performance operating mode for accelerometer. Default value: 0 (0: high-performance operating mode enabled; 1: high-performance operating mode disabled) |
| USR_OFF_W  | Weight of accelerometer user offset bits of registers X_OFS_USR (73h), Y_OFS_USR (74h), Z_OFS_USR (75h) 0 = 2 -10 g/LSB 1 = 2 -6 g/LSB                                 |
| FTYPE[2:0] | Gyroscope low-pass filter (LPF1) bandwidth selection Table 67 shows the selectable bandwidth values (available if the auxiliary SPI is disabled).                      |

Table 66. Trigger mode selection

|   TRIG_EN, LVL1_EN, LVL2_EN | Trigger mode                                 |
|-----------------------------|----------------------------------------------|
|                         100 | Edge-sensitive trigger mode is selected      |
|                         010 | Level-sensitive trigger mode is selected     |
|                         011 | Level-sensitive latched mode is selected     |
|                         110 | Level-sensitive FIFO enable mode is selected |

Table 67. Gyroscope LPF1 bandwidth selection

|   FTYPE [2:0] |   12.5 Hz |   26 Hz |   52 Hz |   104 Hz |   208 Hz |   416 Hz |   833 Hz |   1.67 kHz | 3.33 kHz   | 6.67 kHz   |
|---------------|-----------|---------|---------|----------|----------|----------|----------|------------|------------|------------|
|           000 |       4.2 |     8.3 |    16.6 |     33   |     67   |    136.6 |    239.2 |      304.2 | 328.5      | 335.5      |
|           001 |       4.2 |     8.3 |    16.6 |     33   |     67   |    130.5 |    192.4 |      220.7 | 229.6      | 232.0      |
|           010 |       4.2 |     8.3 |    16.6 |     33   |     67   |    120.3 |    154.2 |      166.6 | 170.1      | 171.1      |
|           011 |       4.2 |     8.3 |    16.6 |     33   |     67   |    137.1 |    281.8 |      453.2 | 559.2      | 609.0      |
|           100 |       4.2 |     8.3 |    16.7 |     33   |     62.4 |     86.7 |     96.6 |       99.6 | NA         | NA         |
|           101 |       4.2 |     8.3 |    16.8 |     31   |     43.2 |     48   |     49.4 |       49.8 | NA         | NA         |
|           110 |       4.1 |     7.8 |    13.4 |     19   |     23.1 |     24.6 |     25   |       25.1 | NA         | NA         |
|           111 |       3.9 |     6.7 |     9.7 |     11.5 |     12.2 |     12.4 |     12.5 |       12.5 | NA         | NA         |

<!-- image -->

## 9.21 CTRL7\_G (16h)

Control register 7 (R/W)

DS12814 - Rev 4

## Table 68. CTRL7\_G register

| G_HM_ MODE   | HP_EN_G   | HPM1_G   | HPM0_G   | 0 (1)   | OIS_ON_EN   | USR_OFF _ON_OUT   | OIS_ON   |
|--------------|-----------|----------|----------|---------|-------------|-------------------|----------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 69. CTRL7\_G register description

| G_HM_MODE       | Disables high-performance operating mode for gyroscope. Default: 0 (0: high-performance operating mode enabled; 1: high-performance operating mode disabled)                                                                                                            |
|-----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| HP_EN_G         | Enables gyroscope digital high-pass filter. The filter is enabled only if the gyroscope is in HP mode. Default value: 0 (0: HPF disabled; 1: HPF enabled)                                                                                                               |
| HPM_G[1:0]      | Gyroscope digital HP filter cutoff selection. Default: 00 (00: 16 mHz; 01: 65 mHz; 10: 260 mHz; 11: 1.04 Hz)                                                                                                                                                            |
| OIS_ON_EN (1)   | Selects how to enable and disable the OIS chain, after first configuration and enabling through SPI2. (0: OIS chain is enabled/disabled with SPI2 interface; 1: OIS chain is enabled/disabled with primary interface)                                                   |
| USR_OFF_ON_ OUT | Enables accelerometer user offset correction block; it is valid for the low-pass path - see Figure 18. Accelerometer composite filter. Default value: 0 (0: accelerometer user offset correction block bypassed; 1: accelerometer user offset correction block enabled) |
| OIS_ON (1)      | Enables/disables the OIS chain from the primary interface when the OIS_ON_EN bit is 1. (0: OIS disabled; 1: OIS enabled)                                                                                                                                                |

1. First, enabling OIS and OIS configurations must be done through SPI2, with OIS\_ON\_EN and OIS\_ON set to 0.

<!-- image -->

## 9.22 CTRL8\_XL (17h)

Control register 8 (R/W)

## Table 70. CTRL8\_XL register

| HPCF_ XL_2   | HPCF_ XL_1   | HPCF_ XL_0   | HP_REF_ MODE_XL   | FASTSETTL_ MODE_XL   | HP_SLOPE_ XL_EN   | XL_ FS_MODE   | LOW_PASS_ ON_6D   |
|--------------|--------------|--------------|-------------------|----------------------|-------------------|---------------|-------------------|

## Table 71. CTRL8\_XL register description

| HPCF_XL_[2:0]      | Accelerometer LPF2 and HP filter configuration and cutoff setting. Refer to Table 72.                                                                                                                                                                                                                                                                                                |
|--------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| HP_REF_MODE_XL     | Enables accelerometer high-pass filter reference mode (valid for high-pass path - HP_SLOPE_XL_EN bit must be 1). Default value: 0 (1) (0: disabled, 1: enabled)                                                                                                                                                                                                                      |
| FASTSETTL_ MODE_XL | Enables accelerometer LPF2 and HPF fast-settling mode. The filter sets the second samples after writing this bit. Active only during device exit from power-down mode. Default value: 0 (0: disabled, 1: enabled)                                                                                                                                                                    |
| HP_SLOPE_XL_EN     | Accelerometer slope filter / high-pass filter selection. Refer to Figure 27.                                                                                                                                                                                                                                                                                                         |
| XL_FS_MODE         | Accelerometer full-scale management between UI chain and OIS chain (0: old full-scale mode. When the accelerometer UI is on, the full scale is the same between UI/OIS and is chosen by the UI CTRL registers; when the accelerometer UI is in PD, the OIS can choose the FS. 1: new full-scale mode. Full scales are independent between the UI/OIS chain but both bound to ±8 g .) |
| LOW_PASS_ON_6D     | LPF2 on 6D function selection. Refer to Figure 27. Default value: 0 (0: ODR/2 low-pass filtered data sent to 6D interrupt function; 1: LPF2 output data sent to 6D interrupt function)                                                                                                                                                                                               |

1. When enabled, the first output data have to be discarded.

Table 72. Accelerometer bandwidth configurations

| Filter type   |   HP_SLOPE_ XL_EN | LPF2_XL_EN   | HPCF_XL_[2:0]   | Bandwidth     |
|---------------|-------------------|--------------|-----------------|---------------|
| Low pass      |                 0 | 0            | -               | ODR/2         |
| Low pass      |                 0 |              | 000             | ODR/4         |
| Low pass      |                 0 |              | 001             | ODR/10        |
| Low pass      |                 0 |              | 010             | ODR/20        |
| Low pass      |                 0 |              | 011             | ODR/45        |
| Low pass      |                 0 | 1            | 100             | ODR/100       |
| Low pass      |                 0 |              | 101             | ODR/200       |
| Low pass      |                 0 |              | 110             | ODR/400       |
| Low pass      |                 0 |              | 111             | ODR/800       |
|               |                 1 | -            | 000             | SLOPE (ODR/4) |
|               |                 1 |              | 001             | ODR/10        |
|               |                 1 |              | 010             | ODR/20        |
| High pass     |                 1 |              | 011             | ODR/45        |
|               |                 1 |              | 100             | ODR/100       |
|               |                 1 |              | 101             | ODR/200       |
|               |                 1 |              | 110             | ODR/400       |
|               |                 1 |              | 111             | ODR/800       |

DS12814 - Rev 4

<!-- image -->

Figure 27. Accelerometer block diagram

<!-- image -->

<!-- image -->

## 9.23 CTRL9\_XL (18h)

Control register 9 (R/W)

DS12814 - Rev 4

## Table 73. CTRL9\_XL register

| DEN_X   | DEN_Y   | DEN_Z   | DEN_XL_G   | DEN_XL_EN   | DEN_LH   | I3C_disable   | 0 (1)   |
|---------|---------|---------|------------|-------------|----------|---------------|---------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 74. CTRL9\_XL register description

| DEN_X       | DEN value stored in LSB of X-axis. Default value: 1 (0: DEN not stored in X-axis LSB; 1: DEN stored in X-axis LSB)                                                                               |
|-------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| DEN_Y       | DEN value stored in LSB of Y-axis. Default value: 1 (0: DEN not stored in Y-axis LSB; 1: DEN stored in Y-axis LSB)                                                                               |
| DEN_Z       | DEN value stored in LSB of Z-axis. Default value: 1 (0: DEN not stored in Z-axis LSB; 1: DEN stored in Z-axis LSB)                                                                               |
| DEN_XL_G    | DEN stamping sensor selection. Default value: 0 (0: DEN pin info stamped in the gyroscope axis selected by bits [7:5]; 1: DEN pin info stamped in the accelerometer axis selected by bits [7:5]) |
| DEN_XL_EN   | Extends DEN functionality to accelerometer sensor. Default value: 0 (0: disabled; 1: enabled)                                                                                                    |
| DEN_LH      | DEN active level configuration. Default value: 0 (0: active low; 1: active high)                                                                                                                 |
| I3C_disable | Disables MIPI I3C SM communication protocol (1) (0: SPI, I²C, MIPI I3C SM interfaces enabled (default); 1: MIPI I3C SM interface disabled)                                                       |

1. It is recommended to set this bit to 1 during the initial device configuration phase, when the I3C interface is not used.

## 9.24 CTRL10\_C (19h)

Control register 10 (R/W)

## Table 75. CTRL10\_C register

<!-- image -->

1. This bit must be set to 0 for the correct operation of the device.

## Table 76. CTRL10\_C register description

| TIMESTAMP_EN   | Enables timestamp counter. Default value: 0 (0: disabled; 1: enabled)   |
|----------------|-------------------------------------------------------------------------|

<!-- image -->

## 9.25 ALL\_INT\_SRC (1Ah)

Source register for all interrupts (R)

DS12814 - Rev 4

Table 77. ALL\_INT\_SRC register

| TIMESTAMP _ENDCOUNT   | 0   | SLEEP_ CHANGE_IA   | D6D_IA   | DOUBLE_ TAP   | SINGLE_ TAP   | WU_IA   | FF_IA   |
|-----------------------|-----|--------------------|----------|---------------|---------------|---------|---------|

Table 78. ALL\_INT\_SRC register description

| TIMESTAMP_ENDCOUNT   | Alerts timestamp overflow within 6.4 ms                                                                                                                                   |
|----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SLEEP_CHANGE_IA      | Detects change event in activity/inactivity status. Default value: 0 (0: change status not detected; 1: change status detected)                                           |
| D6D_IA               | Interrupt active for change in position of portrait, landscape, face-up, face-down. Default value: 0 (0: change in position not detected; 1: change in position detected) |
| DOUBLE_TAP           | Double-tap event status. Default value: 0 (0: event not detected, 1: event detected)                                                                                      |
| SINGLE_TAP           | Single-tap event status. Default value: 0 (0: event not detected, 1: event detected)                                                                                      |
| WU_IA                | Wake-up event status. Default value: 0 (0: event not detected, 1: event detected)                                                                                         |
| FF_IA                | Free-fall event status. Default value: 0 (0: event not detected, 1: event detected)                                                                                       |

<!-- image -->

## 9.26 WAKE\_UP\_SRC (1Bh)

Wake-up interrupt source register (R)

DS12814 - Rev 4

## Table 79. WAKE\_UP\_SRC register

| 0   | SLEEP_ CHANGE_IA   | FF_IA   | SLEEP_ STATE   | WU_IA   | X_WU   | Y_WU   | Z_WU   |
|-----|--------------------|---------|----------------|---------|--------|--------|--------|

## Table 80. WAKE\_UP\_SRC register description

| SLEEP_CHANGE_IA   | Detects change event in activity/inactivity status. Default value: 0 (0: change status not detected; 1: change status detected)           |
|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| FF_IA             | Free-fall event detection status. Default: 0 (0: free-fall event not detected; 1: free-fall event detected)                               |
| SLEEP_STATE       | Sleep status bit. Default value: 0 (0: activity status; 1: inactivity status)                                                             |
| WU_IA             | Wake-up event detection status. Default value: 0 (0: wake-up event not detected; 1: wake-up event detected.)                              |
| X_WU              | Wake-up event detection status on X-axis. Default value: 0 (0: wake-up event on X-axis not detected; 1: wake-up event on X-axis detected) |
| Y_WU              | Wake-up event detection status on Y-axis. Default value: 0 (0: wake-up event on Y-axis not detected; 1: wake-up event on Y-axis detected) |
| Z_WU              | Wake-up event detection status on Z-axis. Default value: 0 (0: wake-up event on Z-axis not detected; 1: wake-up event on Z-axis detected) |

<!-- image -->

## 9.27 TAP\_SRC (1Ch)

Tap source register (R)

DS12814 - Rev 4

## Table 81. TAP\_SRC register

| 0   | TAP_IA   | SINGLE_ TAP   | DOUBLE_ _TAP   | TAP_SIGN   | X_TAP   | Y_TAP   | Z_TAP   |
|-----|----------|---------------|----------------|------------|---------|---------|---------|

## Table 82. TAP\_SRC register description

| TAP_IA     | Tap event detection status. Default: 0 (0: tap event not detected; 1: tap event detected)                                                                               |
|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SINGLE_TAP | Single-tap event status. Default value: 0 (0: single tap event not detected; 1: single tap event detected)                                                              |
| DOUBLE_TAP | Double-tap event detection status. Default value: 0 (0: double-tap event not detected; 1: double-tap event detected.)                                                   |
| TAP_SIGN   | Sign of acceleration detected by tap event. Default: 0 (0: positive sign of acceleration detected by tap event; 1: negative sign of acceleration detected by tap event) |
| X_TAP      | Tap event detection status on the X-axis. Default value: 0 (0: tap event on the X-axis not detected; 1: tap event on the X-axis detected)                               |
| Y_TAP      | Tap event detection status on the Y-axis. Default value: 0 (0: tap event on the Y-axis not detected; 1: tap event on the Y-axis detected)                               |
| Z_TAP      | Tap event detection status on the Z-axis. Default value: 0 (0: tap event on the Z-axis not detected; 1: tap event on the Z-axis detected)                               |

<!-- image -->

## 9.28 D6D\_SRC (1Dh)

Portrait, landscape, face-up, and face-down source register (R)

## Table 83. D6D\_SRC register

| DEN_DRDY   | D6D_IA   | ZH   | ZL   | YH   | YL   | XH   | XL   |
|------------|----------|------|------|------|------|------|------|

## Table 84. D6D\_SRC register description

| DEN_DRDY   | DEN data-ready signal. It is set high when data output is related to the data coming from a DEN active condition. (1)                                         |
|------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| D6D_IA     | Interrupt active for change position portrait, landscape, face-up, face-down. Default value: 0 (0: change position not detected; 1: change position detected) |
| ZH         | Z-axis high event (over threshold). Default value: 0 (0: event not detected; 1: event (over threshold) detected)                                              |
| ZL         | Z-axis low event (under threshold). Default value: 0 (0: event not detected; 1: event (under threshold) detected)                                             |
| YH         | Y-axis high event (over threshold). Default value: 0 (0: event not detected; 1: event (over threshold) detected)                                              |
| YL         | Y-axis low event (under threshold). Default value: 0 (0: event not detected; 1: event (under threshold) detected)                                             |
| XH         | X-axis high event (over threshold). Default value: 0 (0: event not detected; 1: event (over threshold) detected)                                              |
| XL         | X-axis low event (under threshold). Default value: 0 (0: event not detected; 1: event (under threshold) detected)                                             |

1. The DEN data-ready signal can be latched or pulsed depending on the value of the dataready\_pulsed bit of the COUNTER\_BDR\_REG1 (0Bh) register.

## 9.29 STATUS\_REG (1Eh)

The STATUS\_REG register is read by the primary interface SPI/I²C &amp; MIPI I3C SM  (R)

## Table 85. STATUS\_REG register

| 0   | 0   | 0   | 0   | 0   | TDA   | GDA   | XLDA   |
|-----|-----|-----|-----|-----|-------|-------|--------|

## Table 86. STATUS\_REG register description

| TDA   | Temperature new data available. Default: 0 (0: no set of data is available at temperature sensor output; 1: a new set of data is available at temperature sensor output)   |
|-------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| GDA   | Gyroscope new data available. Default value: 0 (0: no set of data available at gyroscope output; 1: a new set of data is available at gyroscope output)                    |
| XLDA  | Accelerometer new data available. Default value: 0 (0: no set of data available at accelerometer output; 1: a new set of data is available at accelerometer output)        |

DS12814 - Rev 4

<!-- image -->

## 9.30 OUT\_TEMP\_L (20h), OUT\_TEMP\_H (21h)

Temperature data output register (R). L and H registers together express a 16-bit word in two's complement.

## Table 87. OUT\_TEMP\_L register

Temp7

Temp6

Temp5

Temp4

Temp3

Temp2

Temp1

Temp0

## Table 88. OUT\_TEMP\_H register

Temp15

Temp14

Temp13

Temp12

Temp11

Temp10

Temp9

Temp8

## Table 89. OUT\_TEMP register description

Temp[15:0]

Temperature sensor output data

The value is expressed as two's complement sign extended on the MSB.

## 9.31 OUTX\_L\_G (22h) and OUTX\_H\_G (23h)

Angular rate sensor pitch axis (X) angular rate output register (R). The value is expressed as a 16-bit word in two's complement.

Data are according to the full-scale and ODR settings (CTRL2\_G (11h)) of the gyroscope user interface.

## Table 90. OUTX\_L\_G register

D7

D6

D5

D4

D3

D2

D1

D0

Table 91. OUTX\_H\_G register

D15

D14

D13

D12

D11

D10

D9

D8

Table 92. OUTX\_H\_G register description

D[15:0]

Gyroscope UI chain pitch axis (X) angular rate output value

DS12814 - Rev 4

<!-- image -->

## 9.32 OUTY\_L\_G (24h) and OUTY\_H\_G (25h)

Angular rate sensor roll axis (Y) angular rate output register (R). The value is expressed as a 16-bit word in two's complement.

Data are according to the full-scale and ODR settings (CTRL2\_G (11h)) of the gyroscope user interface.

Table 93. OUTY\_L\_G register

D7

D6

D5

D4

D3

D2

D1

D0

Table 94. OUTY\_H\_G register

D15

D14

D13

D12

D11

D10

D9

D8

Table 95. OUTY\_H\_G register description

D[15:0]

Gyroscope UI chain roll axis (Y) angular rate output value

## 9.33 OUTZ\_L\_G (26h) and OUTZ\_H\_G (27h)

Angular rate sensor yaw axis (Z) angular rate output register (R). The value is expressed as a 16-bit word in two's complement.

Data are according to the full-scale and ODR settings (CTRL2\_G (11h)) of the gyroscope user interface.

Table 96. OUTZ\_L\_G register

D7

D6

D5

D4

D3

D2

D1

D0

Table 97. OUTZ\_H\_G register

D15

D14

D13

D12

D11

D10

D9

D8

Table 98. OUTZ\_H\_G register description

D[15:0]

Gyroscope UI chain yaw axis (Z) angular rate output value

DS12814 - Rev 4

<!-- image -->

## 9.34 OUTX\_L\_A (28h) and OUTX\_H\_A (29h)

Linear acceleration sensor X-axis output register (R). The value is expressed as a 16-bit word in two's complement.

Data are according to the full-scale and ODR settings (CTRL1\_XL (10h)) of the accelerometer user interface.

Table 99. OUTX\_L\_A register

D7

D6

D5

D4

D3

D2

D1

D0

Table 100. OUTX\_H\_A register

D15

D14

D13

D12

D11

D10

D9

D8

Table 101. OUTX\_H\_A register description

Accelerometer UI chain X-axis linear acceleration output value

D[15:0]

## 9.35 OUTY\_L\_A (2Ah) and OUTY\_H\_A (2Bh)

Linear acceleration sensor Y-axis output register (R). The value is expressed as a 16-bit word in two's complement.

Data are according to the full-scale and ODR settings (CTRL1\_XL (10h)) of the accelerometer user interface.

Table 102. OUTY\_L\_A register

D7

D6

D5

D4

D3

D2

D1

D0

Table 103. OUTY\_H\_A register

D15

D14

D13

D12

D11

D10

D9

D8

Table 104. OUTY\_H\_A register description

D[15:0]

Accelerometer UI chain Y-axis linear acceleration output value

page 70/182

DS12814 - Rev 4

<!-- image -->

## 9.36 OUTZ\_L\_A (2Ch) and OUTZ\_H\_A (2Dh)

Linear acceleration sensor Z-axis output register (R). The value is expressed as a 16-bit word in two's complement.

Data are according to the full-scale and ODR settings (CTRL1\_XL (10h)) of the accelerometer user interface.

## Table 105. OUTZ\_L\_A register

D4

D3

Table 106. OUTZ\_H\_A register

| D15   | D14   | D13   | D12   | D11   | D10   | D9   | D8   |
|-------|-------|-------|-------|-------|-------|------|------|

Table 107. OUTZ\_H\_A register description

Accelerometer UI chain Z-axis linear acceleration output value

D[15:0]

## 9.37 EMB\_FUNC\_STATUS\_MAINPAGE (35h)

Embedded function status register (R)

## Table 108. EMB\_FUNC\_STATUS\_MAINPAGE register

<!-- image -->

| IS_FSM_LC   | 0   | IS_ SIGMOT   | IS_TILT   | IS_ STEP_DET   | 0   | 0   | 0   |
|-------------|-----|--------------|-----------|----------------|-----|-----|-----|

## Table 109. EMB\_FUNC\_STATUS\_MAINPAGE register description

| IS_FSM_LC   | Interrupt status bit for FSM long counter timeout interrupt event (1: interrupt detected; 0: no interrupt)   |
|-------------|--------------------------------------------------------------------------------------------------------------|
| IS_SIGMOT   | Interrupt status bit for significant motion detection (1: interrupt detected; 0: no interrupt)               |
| IS_TILT     | Interrupt status bit for tilt detection (1: interrupt detected; 0: no interrupt)                             |
| IS_STEP_DET | Interrupt status bit for step detection (1: interrupt detected; 0: no interrupt)                             |

page 71/182

DS12814 - Rev 4

D7

D6

D5

D2

D1

D0

<!-- image -->

## 9.38 FSM\_STATUS\_A\_MAINPAGE (36h)

Finite state machine status register (R)

Table 110. FSM\_STATUS\_A\_MAINPAGE register

<!-- image -->

| IS_FSM8   | Interrupt status bit for FSM8 interrupt event (1: interrupt detected; 0: no interrupt)   |
|-----------|------------------------------------------------------------------------------------------|
| IS_FSM7   | Interrupt status bit for FSM7 interrupt event (1: interrupt detected; 0: no interrupt)   |
| IS_FSM6   | Interrupt status bit for FSM6 interrupt event (1: interrupt detected; 0: no interrupt)   |
| IS_FSM5   | Interrupt status bit for FSM5 interrupt event (1: interrupt detected; 0: no interrupt)   |
| IS_FSM4   | Interrupt status bit for FSM4 interrupt event (1: interrupt detected; 0: no interrupt)   |
| IS_FSM3   | Interrupt status bit for FSM3 interrupt event (1: interrupt detected; 0: no interrupt)   |
| IS_FSM2   | Interrupt status bit for FSM2 interrupt event (1: interrupt detected; 0: no interrupt)   |
| IS_FSM1   | Interrupt status bit for FSM1 interrupt event (1: interrupt detected; 0: no interrupt)   |

## 9.39 FSM\_STATUS\_B\_MAINPAGE (37h)

Finite state machine status register (R)

Table 112. FSM\_STATUS\_B\_MAINPAGE register

<!-- image -->

| IS_FSM16                                              | IS_FSM15                                                                                | IS_FSM14                                                                                | IS_FSM13                                                                                | IS_FSM12                                                                                | IS_FSM11                                                                                | IS_FSM10                                                                                | IS_FSM9                                                                                 |
|-------------------------------------------------------|-----------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|
| Table 113. FSM_STATUS_B_MAINPAGE register description | Table 113. FSM_STATUS_B_MAINPAGE register description                                   | Table 113. FSM_STATUS_B_MAINPAGE register description                                   | Table 113. FSM_STATUS_B_MAINPAGE register description                                   | Table 113. FSM_STATUS_B_MAINPAGE register description                                   | Table 113. FSM_STATUS_B_MAINPAGE register description                                   | Table 113. FSM_STATUS_B_MAINPAGE register description                                   | Table 113. FSM_STATUS_B_MAINPAGE register description                                   |
| IS_FSM16                                              | Interrupt status bit for FSM16 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM16 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM16 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM16 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM16 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM16 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM16 interrupt event (1: interrupt detected; 0: no interrupt) |
| IS_FSM15                                              | Interrupt status bit for FSM15 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM15 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM15 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM15 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM15 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM15 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM15 interrupt event (1: interrupt detected; 0: no interrupt) |
| IS_FSM14                                              | Interrupt status bit for FSM14 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM14 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM14 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM14 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM14 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM14 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM14 interrupt event (1: interrupt detected; 0: no interrupt) |
| IS_FSM13                                              | Interrupt status bit for FSM13 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM13 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM13 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM13 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM13 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM13 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM13 interrupt event (1: interrupt detected; 0: no interrupt) |
| IS_FSM12                                              | Interrupt status bit for FSM12 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM12 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM12 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM12 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM12 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM12 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM12 interrupt event (1: interrupt detected; 0: no interrupt) |
| IS_FSM11                                              | Interrupt status bit for FSM11 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM11 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM11 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM11 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM11 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM11 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM11 interrupt event (1: interrupt detected; 0: no interrupt) |
| IS_FSM10                                              | Interrupt status bit for FSM10 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM10 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM10 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM10 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM10 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM10 interrupt event (1: interrupt detected; 0: no interrupt) | Interrupt status bit for FSM10 interrupt event (1: interrupt detected; 0: no interrupt) |
| IS_FSM9                                               | Interrupt status bit for FSM9 interrupt event (1: interrupt detected; 0: no interrupt)  | Interrupt status bit for FSM9 interrupt event (1: interrupt detected; 0: no interrupt)  | Interrupt status bit for FSM9 interrupt event (1: interrupt detected; 0: no interrupt)  | Interrupt status bit for FSM9 interrupt event (1: interrupt detected; 0: no interrupt)  | Interrupt status bit for FSM9 interrupt event (1: interrupt detected; 0: no interrupt)  | Interrupt status bit for FSM9 interrupt event (1: interrupt detected; 0: no interrupt)  | Interrupt status bit for FSM9 interrupt event (1: interrupt detected; 0: no interrupt)  |

page 72/182

DS12814 - Rev 4

<!-- image -->

## 9.40 MLC\_STATUS\_MAINPAGE (38h)

Machine learning core status register (R)

## Table 114. MLC\_STATUS \_MAINPAGE register

| IS_MLC8   | IS_MLC7   | IS_MLC6   | IS_MLC5   | IS_MLC4   | IS_MLC3   | IS_MLC2   | IS_MLC1   |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|

## Table 115. MLC\_STATUS\_MAINPAGE register description

| IS_MLC8   | Interrupt status bit for MLC8 interrupt event (1: interrupt detected; 0: no interrupt)   |
|-----------|------------------------------------------------------------------------------------------|
| IS_MLC7   | Interrupt status bit for MLC7 interrupt event (1: interrupt detected; 0: no interrupt)   |
| IS_MLC6   | Interrupt status bit for MLC6 interrupt event (1: interrupt detected; 0: no interrupt)   |
| IS_MLC5   | Interrupt status bit for MLC5 interrupt event (1: interrupt detected; 0: no interrupt)   |
| IS_MLC4   | Interrupt status bit for MLC4 interrupt event (1: interrupt detected; 0: no interrupt)   |
| IS_MLC3   | Interrupt status bit for MLC3 interrupt event (1: interrupt detected; 0: no interrupt)   |
| IS_MLC2   | Interrupt status bit for MLC2 interrupt event (1: interrupt detected; 0: no interrupt)   |
| IS_MLC1   | Interrupt status bit for MLC1 interrupt event (1: interrupt detected; 0: no interrupt)   |

## 9.41 STATUS\_MASTER\_MAINPAGE (39h)

Sensor hub source register (R)

Table 116. STATUS\_MASTER\_MAINPAGE register

| WR_ONCE_ DONE   | SLAVE3_ NACK   | SLAVE2_ NACK   | SLAVE1_ NACK   | SLAVE0_ NACK   | 0   | 0   | SENS_HUB _ENDOP   |
|-----------------|----------------|----------------|----------------|----------------|-----|-----|-------------------|

Table 117. STATUS\_MASTER\_MAINPAGE register description

| WR_ONCE_DONE   | When the bit WRITE_ONCE in MASTER_CONFIG (14h) is configured as 1, this bit is set to 1 when the write operation on slave 0 has been performed and completed. Default value: 0   |
|----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SLAVE3_NACK    | This bit is set to 1 if not acknowledge occurs on slave 3 communication. Default value: 0                                                                                        |
| SLAVE2_NACK    | This bit is set to 1 if not acknowledge occurs on slave 2 communication. Default value: 0                                                                                        |
| SLAVE1_NACK    | This bit is set to 1 if not acknowledge occurs on slave 1 communication. Default value: 0                                                                                        |
| SLAVE0_NACK    | This bit is set to 1 if not acknowledge occurs on slave 0 communication. Default value: 0                                                                                        |
| SENS_HUB_ENDOP | Sensor hub communication status. Default value: 0 (0: sensor hub communication not concluded; 1: sensor hub communication concluded)                                             |

## 9.42 FIFO\_STATUS1 (3Ah)

FIFO status register 1 (R)

DS12814 - Rev 4

## Table 118. FIFO\_STATUS1 register

| DIFF_ FIFO_7   | DIFF_ FIFO_6   | DIFF_ FIFO_5   | DIFF_ FIFO_4   | DIFF_ FIFO_3   | DIFF_ FIFO_2   | DIFF_ FIFO_1   | DIFF_ FIFO_0   |
|----------------|----------------|----------------|----------------|----------------|----------------|----------------|----------------|

## Table 119. FIFO\_STATUS1 register description

DIFF\_FIFO\_[7:0] Number of unread sensor data (TAG + 6 bytes) stored in FIFO in conjunction with DIFF\_FIFO[9:8] in FIFO\_STATUS2 (3Bh)

page 73/182

<!-- image -->

## 9.43 FIFO\_STATUS2 (3Bh)

FIFO status register 2 (R)

DS12814 - Rev 4

## Table 120. FIFO\_STATUS2 register

| FIFO_ WTM_IA   | FIFO_ OVR_IA   | FIFO_ FULL_IA   | COUNTER_ BDR_IA   | FIFO_OVR_ LATCHED   | 0   | DIFF_ FIFO_9   | DIFF_ FIFO_8   |
|----------------|----------------|-----------------|-------------------|---------------------|-----|----------------|----------------|

## Table 121. FIFO\_STATUS2 register description

| FIFO_WTM_IA      | FIFO watermark status. Default value: 0 (0: FIFO filling is lower than WTM; 1: FIFO filling is equal to or greater than WTM) The watermark is set through bits WTM[8:0] in FIFO_CTRL2 (08h) and FIFO_CTRL1 (07h).   |
|------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| FIFO_OVR_IA      | FIFO overrun status. Default value: 0 (0: FIFO is not completely filled; 1: FIFO is completely filled)                                                                                                              |
| FIFO_FULL_IA     | Smart FIFO full status. Default value: 0 (0: FIFO is not full; 1: FIFO is full at the next ODR)                                                                                                                     |
| COUNTER_BDR_IA   | Counter BDR reaches the CNT_BDR_TH_[10:0] threshold set in COUNTER_BDR_REG1 (0Bh) and COUNTER_BDR_REG2 (0Ch). Default value: 0 This bit is reset when these registers are read.                                     |
| FIFO_OVR_LATCHED | Latched FIFO overrun status. Default value: 0 This bit is reset when this register is read.                                                                                                                         |
| DIFF_FIFO_[9:8]  | Number of unread sensor data (TAG + 6 bytes) stored in FIFO in conjunction with DIFF_FIFO[7:0] in FIFO_STATUS1 (3Ah). Default value: 00                                                                             |

<!-- image -->

## 9.44 TIMESTAMP0 (40h), TIMESTAMP1 (41h), TIMESTAMP2 (42h), and TIMESTAMP3 (43h)

Timestamp first data output register (R). The value is expressed as a 32-bit word and the bit resolution is 25 µs.

## Table 122. TIMESTAMP output registers

| D31   | D30   | D29   | D28   | D27   | D26   | D25   | D24   |
|-------|-------|-------|-------|-------|-------|-------|-------|
| D23   | D22   | D21   | D20   | D19   | D18   | D17   | D16   |
| D15   | D14   | D13   | D12   | D11   | D10   | D9    | D8    |
| D7    | D6    | D5    | D4    | D3    | D2    | D1    | D0    |

## Table 123. TIMESTAMP output register description

| D[31:0]   | Timestamp output registers: 1LSB = 25 µs   |
|-----------|--------------------------------------------|

## 9.45 UI\_STATUS\_REG\_OIS (49h)

OIS status register (R)

## Table 124. UI\_STATUS\_REG\_OIS register

| 0   | 0   | 0   | 0   | 0   | GYRO_ SETTLING   | GDA   | XLDA   |
|-----|-----|-----|-----|-----|------------------|-------|--------|

## Table 125. UI\_STATUS\_REG\_OIS register description

| GYRO_SETTLING   | High when the gyroscope output is in the settling phase                                    |
|-----------------|--------------------------------------------------------------------------------------------|
| GDA             | Gyroscope data available (reset when one of the high bytes of the output data is read)     |
| XLDA            | Accelerometer data available (reset when one of the high bytes of the output data is read) |

page 75/182

DS12814 - Rev 4

<!-- image -->

## 9.46 UI\_OUTX\_L\_G\_OIS (4Ah) and UI\_OUTX\_H\_G\_OIS (4Bh)

Angular rate sensor pitch axis (X) angular rate output register (R). The value is expressed as a 16-bit word in two's complement.

Data are according to the gyroscope full-scale and ODR (6.66 kHz) settings of the OIS gyroscope.

Table 126. UI\_OUTX\_L\_G\_OIS register

D7

D6

D5

D4

D3

D2

D1

D0

Table 127. UI\_OUTX\_H\_G\_OIS register

D15

D14

D13

D12

D11

D10

D9

D8

Table 128. UI\_OUTX\_H\_G\_OIS register description

D[15:0]

Gyroscope OIS chain pitch axis (X) angular rate output value

## 9.47 UI\_OUTY\_L\_G\_OIS (4Ch) and UI\_OUTY\_H\_G\_OIS (4Dh)

Angular rate sensor roll axis (Y) angular rate output register (R). The value is expressed as a 16-bit word in two's complement.

Data are according to the gyroscope full-scale and ODR (6.66 kHz) settings of the OIS gyroscope.

Table 129. UI\_OUTY\_L\_G\_OIS register

D7

D6

D5

D4

D3

D2

D1

D0

Table 130. UI\_OUTY\_H\_G\_OIS register

D15

D14

D13

D12

D11

D10

D9

D8

Table 131. UI\_OUTY\_H\_G\_OIS description

D[15:0]

Gyroscope OIS chain roll axis (Y) angular rate output value

DS12814 - Rev 4

page 76/182

<!-- image -->

## 9.48 UI\_OUTZ\_L\_G\_OIS (4Eh) and UI\_OUTZ\_H\_G\_OIS (4Fh)

Angular rate sensor yaw axis (Z) angular rate output register (R). The value is expressed as a 16-bit word in two's complement.

Data are according to the gyroscope full-scale and ODR (6.66 kHz) settings of the OIS gyroscope.

Table 132. UI\_OUTZ\_L\_G\_OIS register

D7

D6

D5

D4

D3

D2

D1

D0

Table 133. UI\_OUTZ\_H\_G\_OIS register

D15

D14

D13

D12

D11

D10

D9

D8

Table 134. UI\_OUTZ\_H\_G\_OIS register description

D[15:0]

Gyroscope OIS chain yaw axis (Z) angular rate output value

## 9.49 UI\_OUTX\_L\_A\_OIS (50h) and UI\_OUTX\_H\_A\_OIS (51h)

Linear acceleration sensor X-axis output register (R). The value is expressed as a 16-bit word in two's complement.

Data are according to the accelerometer full-scale and ODR (6.66 kHz) settings of the OIS accelerometer.

Table 135. UI\_OUTX\_L\_A\_OIS register

D7

D6

D5

D4

D3

D2

D1

D0

Table 136. UI\_OUTX\_H\_A\_OIS register

D15

D14

D13

D12

D11

D10

D9

D8

Table 137. UI\_OUTX\_H\_A\_OIS register description

D[15:0]

Accelerometer OIS chain X-axis linear acceleration output value

DS12814 - Rev 4

page 77/182

<!-- image -->

## 9.50 UI\_OUTY\_L\_A\_OIS (52h) and UI\_OUTY\_H\_A\_OIS (53h)

Linear acceleration sensor Y-axis output register (R). The value is expressed as a 16-bit word in two's complement.

Data are according to the accelerometer full-scale and ODR (6.66 kHz) settings of the OIS accelerometer.

Table 138. UI\_OUTY\_L\_A\_OIS register

D7

D6

D5

D4

D3

D2

D1

D0

Table 139. UI\_OUTY\_H\_A\_OIS register

D15

D14

D13

D12

D11

D10

D9

D8

Table 140. UI\_OUTY\_H\_A\_OIS register description

D[15:0]

Accelerometer OIS chain Y-axis linear acceleration output value

## 9.51 UI\_OUTZ\_L\_A\_OIS (54h) and UI\_OUTZ\_H\_A\_OIS (55h)

Linear acceleration sensor Z-axis output register (R). The value is expressed as a 16-bit word in two's complement.

Data are according to the accelerometer full-scale and ODR (6.66 kHz) settings of the OIS accelerometer.

Table 141. UI\_OUTZ\_L\_A\_OIS register

D7

D6

D5

D4

D3

D2

D1

D0

Table 142. UI\_OUTZ\_H\_A\_OIS register

D15

D14

D13

D12

D11

D10

D9

D8

Table 143. UI\_OUTZ\_H\_A\_OIS register description

D[15:0]

Accelerometer OIS chain Z-axis linear acceleration output value

page 78/182

DS12814 - Rev 4

<!-- image -->

## 9.52 TAP\_CFG0 (56h)

Activity/inactivity functions, configuration of filtering, and tap recognition functions (R/W)

## Table 144. TAP\_CFG0 register

| 0 (1)   | INT_CLR_ ON_READ   | SLEEP_ STATUS_ ON_INT   | SLOPE_ FDS   | TAP_X_EN   | TAP_Y_EN   | TAP_Z_EN   | LIR   |
|---------|--------------------|-------------------------|--------------|------------|------------|------------|-------|

1. This bit must be set to 0 for the correct operation of the device.

Table 145. TAP\_CFG0 register description

| INT_CLR_ON_READ     | This bit allows immediately clearing the latched interrupts of an event detection upon the read of the corresponding status register. It must be set to 1 together with LIR. Default value: 0 (0: latched interrupt signal cleared at the end of the ODR period; 1: latched interrupt signal immediately cleared)   |
|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SLEEP_STATUS_ON_INT | Activity/inactivity interrupt mode configuration. If INT1_SLEEP_CHANGE or INT2_SLEEP_CHANGE bits are enabled, drives the sleep status or sleep change on the INT pins. Default value: 0 (0: sleep change notification on INT pins; 1: sleep status reported on INT pins)                                            |
| SLOPE_FDS           | HPF or SLOPE filter selection on wake-up and activity/inactivity functions. Default value: 0 ( 0: SLOPE filter applied; 1: HPF applied)                                                                                                                                                                             |
| TAP_X_EN            | Enables X direction in tap recognition. Default value: 0 (0: X direction disabled; 1: X direction enabled)                                                                                                                                                                                                          |
| TAP_Y_EN            | Enables Y direction in tap recognition. Default value: 0 (0: Y direction disabled; 1: Y direction enabled)                                                                                                                                                                                                          |
| TAP_Z_EN            | Enables Z direction in tap recognition. Default value: 0 (0: Z direction disabled; 1: Z direction enabled)                                                                                                                                                                                                          |
| LIR                 | Latched interrupt. Default value: 0 (0: interrupt request not latched; 1: interrupt request latched)                                                                                                                                                                                                                |

page 79/182

DS12814 - Rev 4

<!-- image -->

## 9.53 TAP\_CFG1 (57h)

Tap configuration register (R/W)

DS12814 - Rev 4

Table 146. TAP\_CFG1 register

| TAP_ PRIORITY_2   | TAP_ PRIORITY_1   | TAP_ PRIORITY_0   | TAP_ THS_X_4   | TAP_ THS_X_3   | TAP_ THS_X_2   | TAP_ THS_X_1   | TAP_ THS_X_0   |
|-------------------|-------------------|-------------------|----------------|----------------|----------------|----------------|----------------|

Table 147. TAP\_CFG1 register description

| TAP_PRIORITY_[2:0]   | Selection of axis priority for TAP detection (see Table 148)              |
|----------------------|---------------------------------------------------------------------------|
| TAP_THS_X_[4:0]      | X-axis tap recognition threshold. Default value: 0 1 LSB = FS_XL / (2 5 ) |

Table 148. TAP priority decoding

|   TAP_PRIORITY_[2:0] | Max. priority   | Mid. priority   | Min. priority   |
|----------------------|-----------------|-----------------|-----------------|
|                  000 | X               | Y               | Z               |
|                  001 | Y               | X               | Z               |
|                  010 | X               | Z               | Y               |
|                  011 | Z               | Y               | X               |
|                  100 | X               | Y               | Z               |
|                  101 | Y               | Z               | X               |
|                  110 | Z               | X               | Y               |
|                  111 | Z               | Y               | X               |

## 9.54 TAP\_CFG2 (58h)

Enables interrupt and inactivity functions, and tap recognition functions (R/W)

Table 149. TAP\_CFG2 register

| INTERRUPTS _ENABLE   | INACT_EN1   | INACT_EN0   | TAP_ THS_Y_4   | TAP_ THS_Y_3   | TAP_ THS_Y_2   | TAP_ THS_Y_1   | TAP_ THS_Y_0   |
|----------------------|-------------|-------------|----------------|----------------|----------------|----------------|----------------|

Table 150. TAP\_CFG2 register description

| INTERRUPTS_ENABLE   | Enables basic interrupts (6D/4D, free-fall, wake-up, tap, inactivity). Default value: 0 (0: interrupt disabled; 1: interrupt enabled)                                                                                                                                                                                                                                                                                  |
|---------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| INACT_EN[1:0]       | Enables activity/inactivity (sleep) function. Default value: 00 (00: stationary/motion-only interrupts generated, accelerometer and gyroscope do not change; 01: sets accelerometer ODR to 12.5 Hz (low-power mode), gyroscope does not change; 10: sets accelerometer ODR to 12.5 Hz (low-power mode), gyroscope to sleep mode; 11: sets accelerometer ODR to 12.5 Hz (low-power mode), gyroscope to power-down mode) |
| TAP_THS_Y_[4:0]     | Y-axis tap recognition threshold. Default value: 0 1 LSB = FS_XL / (2 5 )                                                                                                                                                                                                                                                                                                                                              |

<!-- image -->

## 9.55 TAP\_THS\_6D (59h)

Portrait/landscape position and tap function threshold register (R/W)

## Table 151. TAP\_THS\_6D register

| D4D_EN   | SIXD_THS1   | SIXD_THS0   | TAP_ THS_Z_4   | TAP_ THS_Z_3   | TAP_ THS_Z_2   | TAP_ THS_Z_1   | TAP_ THS_Z_0   |
|----------|-------------|-------------|----------------|----------------|----------------|----------------|----------------|

## Table 152. TAP\_THS\_6D register description

| D4D_EN          | Enables 4D orientation detection. Z-axis position detection is disabled. Default value: 0 (0: disabled; 1: enabled)   |
|-----------------|-----------------------------------------------------------------------------------------------------------------------|
| SIXD_THS[1:0]   | Threshold for 4D/6D function. Default value: 00 For details, refer to Table 153.                                      |
| TAP_THS_Z_[4:0] | Z-axis recognition threshold. Default value: 0 1 LSB = FS_XL / (2 5 )                                                 |

Table 153. Threshold for D4D/D6D function

|   SIXD_THS[1:0] | Threshold value   |
|-----------------|-------------------|
|              00 | 80 degrees        |
|              01 | 70 degrees        |
|              10 | 60 degrees        |
|              11 | 50 degrees        |

DS12814 - Rev 4

<!-- image -->

## 9.56 INT\_DUR2 (5Ah)

Tap recognition function setting register (R/W)

## Table 154. INT\_DUR2 register

| DUR3   | DUR2   | DUR1   | DUR0   | QUIET1   | QUIET0   | SHOCK1   | SHOCK0   |
|--------|--------|--------|--------|----------|----------|----------|----------|

## Table 155. INT\_DUR2 register description

| DUR[3:0]   | Duration of maximum time gap for double-tap recognition. Default: 0000 When double-tap recognition is enabled, this register expresses the maximum time between two consecutive detected taps to determine a double-tap event. The default value of these bits is 0000b, which corresponds to 16/ODR_XL time. If the DUR[3:0] bits are set to a different value, 1LSB corresponds to 32/ODR_XL time.   |
|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| QUIET[1:0] | Expected quiet time after a tap detection. Default value: 00 Quiet time is the time after the first detected tap in which there must not be any overthreshold event. The default value of these bits is 00b, which corresponds to 2/ODR_XL time. If the QUIET[1:0] bits are set to a different value, 1LSB corresponds to 4/ODR_XL time.                                                               |
| SHOCK[1:0] | Maximum duration of overthreshold event. Default value: 00 Maximum duration is the maximum time of an overthreshold signal detection to be recognized as a tap event. The default value of these bits is 00b, which corresponds to 4/ODR_XL time. If the SHOCK[1:0] bits are set to a different value, 1LSB corresponds to 8/ODR_XL time.                                                              |

## 9.57 WAKE\_UP\_THS (5Bh)

Single/double-tap selection and wake-up configuration (R/W)

## Table 156. WAKE\_UP\_THS register

| SINGLE_ DOUBLE_TAP   | USR_OFF _ON_WU   | WK_THS5   | WK_THS4   | WK_THS3   | WK_THS2   | WK_THS1   | WK_THS0   |
|----------------------|------------------|-----------|-----------|-----------|-----------|-----------|-----------|

## Table 157. WAKE\_UP\_THS register description

| SINGLE_DOUBLE_TAP   | Enables single/double-tap event. Default value: 0 (0: only single-tap event enabled; 1: both single and double-tap events enabled)                       |
|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| USR_OFF_ON_WU       | Drives the low-pass filtered data with user offset correction (instead of high-pass filtered data) to the wake-up and the activity/inactivity functions. |
| WK_THS[5:0]         | Threshold for wake-up: 1 LSB weight depends on WAKE_THS_W in WAKE_UP_DUR (5Ch). Default value: 000000                                                    |

DS12814 - Rev 4

<!-- image -->

## 9.58 WAKE\_UP\_DUR (5Ch)

Free-fall, wake-up, and sleep mode functions duration setting register (R/W)

## Table 158. WAKE\_UP\_DUR register

| FF_DUR5   | WAKE_DUR1   | WAKE_DUR0   | WAKE_THS_W   | SLEEP_DUR3   | SLEEP_DUR2   | SLEEP_DUR1   | SLEEP_DUR0   |
|-----------|-------------|-------------|--------------|--------------|--------------|--------------|--------------|

## Table 159. WAKE\_UP\_DUR register description

| FF_DUR5        | Free-fall duration event. Default: 0 For the complete configuration of the free-fall duration, refer to FF_DUR[4:0] in the FREE_FALL (5Dh) configuration. 1 LSB = 1 ODR_time   |
|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| WAKE_DUR[1:0]  | Wake-up duration event. Default: 00 1LSB = 1 ODR_time                                                                                                                          |
| WAKE_THS_W     | Weight of 1 LSB of wake-up threshold. Default: 0 (0: 1 LSB = FS_XL / (2 6 ); 1: 1 LSB = FS_XL / (2 8 ) )                                                                       |
| SLEEP_DUR[3:0] | Duration to go in sleep mode. Default value: 0000 (this corresponds to 16 ODR) 1 LSB = 512 ODR                                                                                 |

DS12814 - Rev 4

<!-- image -->

## 9.59 FREE\_FALL (5Dh)

Free-fall function duration setting register (R/W)

## Table 160. FREE\_FALL register

| FF_DUR4   | FF_DUR3   | FF_DUR2   | FF_DUR1   | FF_DUR0   | FF_THS2   | FF_THS1   | FF_THS0   |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|

## Table 161. FREE\_FALL register description

| FF_DUR[4:0]   | Free-fall duration event. Default: 0 For the complete configuration of the free-fall duration, refer to FF_DUR5 in the WAKE_UP_DUR (5Ch) configuration.   |
|---------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| FF_THS[2:0]   | Free-fall threshold setting. Default: 000 For details refer to Table 162.                                                                                 |

Table 162. Threshold for free-fall function

|   FF_THS[2:0] | Threshold value   |
|---------------|-------------------|
|           000 | 156 m g           |
|           001 | 219 m g           |
|           010 | 250 m g           |
|           011 | 312 m g           |
|           100 | 344 m g           |
|           101 | 406 m g           |
|           110 | 469 m g           |
|           111 | 500 m g           |

DS12814 - Rev 4

<!-- image -->

## 9.60 MD1\_CFG (5Eh)

Routing functions to INT1 register (R/W)

DS12814 - Rev 4

## Table 163. MD1\_CFG register

| INT1_ SLEEP_CHANGE   | INT1_ SINGLE_TAP   | INT1_WU   | INT1_FF   | INT1_ DOUBLE_TAP   | INT1_6D   | INT1_ EMB_FUNC   | INT1_ SHUB   |
|----------------------|--------------------|-----------|-----------|--------------------|-----------|------------------|--------------|

## Table 164. MD1\_CFG register description

| INT1_SLEEP_CHANGE (1)   | Routing activity/inactivity recognition event to INT1. Default: 0 (0: routing activity/inactivity event to INT1 disabled; 1: routing activity/inactivity event to INT1 enabled)                                        |
|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| INT1_SINGLE_TAP         | Routing single-tap recognition event to INT1. Default: 0 (0: routing single-tap event to INT1 disabled; 1: routing single-tap event to INT1 enabled)                                                                   |
| INT1_WU                 | Routing wake-up event to INT1. Default value: 0 (0: routing wake-up event to INT1 disabled; 1: routing wake-up event to INT1 enabled)                                                                                  |
| INT1_FF                 | Routing free-fall event to INT1. Default value: 0 (0: routing free-fall event to INT1 disabled; 1: routing free-fall event to INT1 enabled)                                                                            |
| INT1_DOUBLE_TAP         | Routing tap event to INT1. Default value: 0 (0: routing double-tap event to INT1 disabled; 1: routing double-tap event to INT1 enabled)                                                                                |
| INT1_6D                 | Routing 6D event to INT1. Default value: 0 (0: routing 6D event to INT1 disabled; 1: routing 6D event to INT1 enabled)                                                                                                 |
| INT1_EMB_FUNC           | Routing embedded functions event to INT1. Default value: 0 (0: routing embedded functions event to INT1 disabled; 1: routing embedded functions event to INT1 enabled)                                                 |
| INT1_SHUB               | Routing sensor hub communication concluded event to INT1. Default value: 0 (0: routing sensor hub communication concluded event to INT1 disabled; 1: routing sensor hub communication concluded event to INT1 enabled) |

1. Activity/inactivity interrupt mode (sleep change or sleep status) depends on the SLEEP\_STATUS\_ON\_INT bit in the TAP\_CFG0 (56h) register.

<!-- image -->

## 9.61 MD2\_CFG (5Fh)

Routing functions to INT2 register (R/W)

DS12814 - Rev 4

## Table 165. MD2\_CFG register

| INT2_ SLEEP_CHANGE   | INT2_ SINGLE_TAP   | INT2_WU   | INT2_FF   | INT2_ DOUBLE_TAP   | INT2_6D   | INT2_ EMB_FUNC   | INT2_ TIMESTAMP   |
|----------------------|--------------------|-----------|-----------|--------------------|-----------|------------------|-------------------|

## Table 166. MD2\_CFG register description

| INT2_SLEEP_CHANGE (1)   | Routing activity/inactivity recognition event to INT2. Default: 0 (0: routing activity/inactivity event to INT2 disabled; 1: routing activity/inactivity event to INT2 enabled)   |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| INT2_SINGLE_TAP         | Routing single-tap recognition to INT2. Default: 0 (0: routing single-tap event to INT2 disabled; 1: routing single-tap event to INT2 enabled)                                    |
| INT2_WU                 | Routing wake-up event to INT2. Default value: 0 (0: routing wake-up event to INT2 disabled; 1: routing wake-up event to INT2 enabled)                                             |
| INT2_FF                 | Routing free-fall event to INT2. Default value: 0 (0: routing free-fall event to INT2 disabled; 1: routing of free-fall event to INT2 enabled)                                    |
| INT2_DOUBLE_TAP         | Routing of tap event to INT2. Default value: 0 (0: routing double-tap event to INT2 disabled; 1: routing double-tap event to INT2 enabled)                                        |
| INT2_6D                 | Routing 6D event to INT2. Default value: 0 (0: routing 6D event to INT2 disabled; 1: routing 6D event to INT2 enabled)                                                            |
| INT2_EMB_FUNC           | Routing embedded functions event to INT2. Default value: 0 (0: routing embedded functions event to INT2 disabled; 1: routing embedded functions event to INT2 enabled)            |
| INT2_TIMESTAMP          | Enables routing the alert for timestamp overflow within 6.4 ms to the INT2 pin.                                                                                                   |

1. Activity/inactivity interrupt mode (sleep change or sleep status) depends on the SLEEP\_STATUS\_ON\_INT bit in the TAP\_CFG0 (56h) register.

<!-- image -->

## 9.62 S4S\_ST\_CMD\_CODE (60h)

S4S master command register (R/W)

## Table 167. S4S\_ST\_CMD\_CODE register

| ST_CMD_ CODE7   | ST_CMD_ CODE6   | ST_CMD_ CODE5   | ST_CMD_ CODE4   | ST_CMD_ CODE3   | ST_CMD_ CODE2   | ST_CMD_ CODE1   | ST_CMD_ CODE0   |
|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|

## Table 168. S4S\_ST\_CMD\_CODE register description

| ST_CMD_CODE[7:0]   | Master command code used for S4S. Default value: 0   |
|--------------------|------------------------------------------------------|

## 9.63 S4S\_DT\_REG (61h)

S4S DT register (R/W)

DS12814 - Rev 4

## Table 169. S4S\_DT\_REG register

| DT7   | DT6   | DT5   | DT4   | DT3   | DT2   | DT1   | DT0   |
|-------|-------|-------|-------|-------|-------|-------|-------|

## Table 170. S4S\_DT\_REG register description

| DT[7:0]   | DT used for S4S. Default value: 0   |
|-----------|-------------------------------------|

## 9.64 I3C\_BUS\_AVB (62h)

I3C\_BUS\_AVB register (R/W)

## Table 171. I3C\_BUS\_AVB register

<!-- image -->

| 0 (1)   | 0 (1)   | 0 (1)   | I3C_Bus_ Avb_Sel1   | I3C_Bus_ Avb_Sel0   | 0 (1)   | 0 (1)   | PD_DIS_ INT1   |
|---------|---------|---------|---------------------|---------------------|---------|---------|----------------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 172. I3C\_BUS\_AVB register description

| I3C_Bus_Avb_Sel[1:0]   | These bits are used to select the bus available time when I3C IBI is used. Default value: 00 (00: bus available time equal to 50 µsec (default); 01: bus available time equal to 2 µsec; 10: bus available time equal to 1 msec; 11: bus available time equal to 25 msec)   |
|------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| PD_DIS_INT1            | This bit allows disabling the INT1 pull-down. (0: pull-down on INT1 enabled (pull-down is effectively connected only when no interrupts are routed to the INT1 pin or when the I3C dynamic address is assigned); 1: pull-down on INT1 disabled (pull-down not connected)    |

<!-- image -->

## 9.65 INTERNAL\_FREQ\_FINE (63h)

Internal frequency register (R)

## Table 173. INTERNAL\_FREQ\_FINE register

| FREQ_ FINE7   | FREQ_ FINE6   | FREQ_ FINE5   | FREQ_ FINE4   | FREQ_ FINE3   | FREQ_ FINE2   | FREQ_ FINE1   | FREQ_ FINE0   |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|

Table 174. INTERNAL\_FREQ\_FINE register description

| FREQ_FINE[7:0]   | Difference in percentage of the effective ODR (and timestamp rate) with respect to the typical. Step: 0.15%. 8-bit format, two's complement.   |
|------------------|------------------------------------------------------------------------------------------------------------------------------------------------|

## 9.66 UI\_INT\_OIS (6Fh)

OIS interrupt configuration register and enable accelerometer self-test setting. The primary interface can write this register when the OIS\_CTRL\_FROM\_UI bit in the FUNC\_CFG\_ACCESS (01h) register is equal to 1 (primary IF full-control mode); this register is read-only when the OIS\_CTRL\_FROM\_UI bit is equal to 0 (SPI2 full-control mode) and shows the content of the SPI2\_INT\_OIS (6Fh) register.

## Table 175. UI\_INT\_OIS register

| INT2_ DRDY_OIS   | LVL2_OIS   | DEN_LH_OIS   | 0 (1)   | SPI2_ READ_EN   | 0 (1)   | 0 (1)   | 0 (1)   |
|------------------|------------|--------------|---------|-----------------|---------|---------|---------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 176. UI\_INT\_OIS register description

| INT2_DRDY_OIS   | Enables OIS chain DRDY on the INT2 pin. This setting has priority over all other INT2 settings.                                                                                                                                                                                                                                      |
|-----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| LVL2_OIS        | Enables level-sensitive latched mode on the OIS chain. Default value: 0                                                                                                                                                                                                                                                              |
| DEN_LH_OIS      | Indicates polarity of DEN signal on the OIS chain (0: DEN pin is active-low; 1: DEN pin is active-high)                                                                                                                                                                                                                              |
| SPI2_READ_EN    | In primary IF full control mode, enables auxiliary SPI for reading OIS data in registers SPI2_OUTX_L_G_OIS (22h) and SPI2_OUTX_H_G_OIS (23h) through SPI2_OUTZ_L_A_OIS (2Ch) and SPI2_OUTZ_H_A_OIS (2Dh). Default value: 0 (0: reading OIS data from the auxiliary SPI disabled; 1: reading OIS data from the auxiliary SPI enabled) |

DS12814 - Rev 4

<!-- image -->

## 9.67 UI\_CTRL1\_OIS (70h)

OIS configuration register. The primary interface can write this register when the OIS\_CTRL\_FROM\_UI bit in the FUNC\_CFG\_ACCESS (01h) register is equal to 1 (primary IF full-control mode); this register is read-only when the OIS\_CTRL\_FROM\_UI bit is equal to 0 (SPI2 full-control mode) and shows the content of the SPI2\_CTRL1\_OIS (70h) register.

Table 177. UI\_CTRL1\_OIS register

| 0 (1)   | LVL1_OIS   | SIM_OIS   | Mode4_EN   | FS1_G_OIS   | FS0_G_OIS   | FS_125_OIS   | OIS_EN_SPI2   |
|---------|------------|-----------|------------|-------------|-------------|--------------|---------------|

1. This bit must be set to 0 for the correct operation of the device.

Table 178. UI\_CTRL1\_OIS register description

| LVL1_OIS      | Enables level-sensitive trigger mode on OIS chain. Default value: 0                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|---------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SIM_OIS       | SPI2 3- or 4-wire interface. Default value: 0 (0: 4-wire SPI2; 1: 3-wire SPI2)                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| Mode4_EN      | Enables accelerometer OIS chain. When the OIS_CTRL_FROM_UI bit in the FUNC_CFG_ACCESS (01h) register is equal to 1 (primary IF full-control mode enabled), the accelerometer OIS outputs are available over the primary interface in registers UI_OUTX_L_A_OIS (50h) and UI_OUTX_H_A_OIS (51h) through UI_OUTZ_L_A_OIS (54h) and UI_OUTZ_H_A_OIS (55h) and UI_STATUS_REG_OIS (49h). Note: OIS_EN_SPI2 must be enabled (that is, set to 1) to enable also the accelerometer OIS chain.                                         |
| FS[1:0]_G_OIS | Selects gyroscope OIS chain full-scale (00: ±250 dps; 01: ±500 dps; 10: ±1000 dps; 11: ±2000 dps)                                                                                                                                                                                                                                                                                                                                                                                                                             |
| FS_125_OIS    | Selects gyroscope OIS chain full-scale ±125 dps (0: FS selected through bits FS[1:0]_OIS_G; 1: ±125 dps)                                                                                                                                                                                                                                                                                                                                                                                                                      |
| OIS_EN_SPI2   | Enables OIS chain data processing for gyroscope in mode 3 and mode 4 (mode4_en = 1) and accelerometer data in and mode 4 (mode4_en = 1). When the OIS_CTRL_FROM_UI bit in the FUNC_CFG_ACCESS (01h) register is equal to 1 (primary IF full- control mode enabled), the gyroscope OIS outputs are available over the primary interface in registers UI_OUTX_L_G_OIS (4Ah) and UI_OUTX_H_G_OIS (4Bh) through UI_OUTZ_L_G_OIS (4Eh) and UI_OUTZ_H_G_OIS (4Fh) and UI_STATUS_REG_OIS (49h), and LPF1 is dedicated to this chain. |

DEN mode selection can be done using the LVL1\_OIS bit of register UI\_CTRL1\_OIS (70h) and the LVL2\_OIS bit of register UI\_INT\_OIS (6Fh).

DEN mode on the OIS path is active in the gyroscope only.

Table 179. DEN mode selection

|   LVL1_OIS, LVL2_OIS | DEN mode                                 |
|----------------------|------------------------------------------|
|                   10 | Level-sensitive trigger mode is selected |
|                   11 | Level-sensitive latched mode is selected |

DS12814 - Rev 4

<!-- image -->

## 9.68 UI\_CTRL2\_OIS (71h)

OIS configuration register. The primary interface can write this register when the OIS\_CTRL\_FROM\_UI bit in the FUNC\_CFG\_ACCESS (01h) register is equal to 1 (primary IF full-control mode); this register is read-only when the OIS\_CTRL\_FROM\_UI bit is equal to 0 (SPI2 full-control mode) and shows the content of the SPI2\_CTRL2\_OIS (71h) register.

## Table 180. UI\_CTRL2\_OIS register

| -   | -   | HPM1_OIS   | HPM0_OIS   | 0 (1)   | FTYPE_1_OIS   | FTYPE_0_OIS   | HP_EN_OIS   |
|-----|-----|------------|------------|---------|---------------|---------------|-------------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 181. UI\_CTRL2\_OIS register description

| HPM[1:0]_OIS    | Selects gyroscope OIS chain digital high-pass filter cutoff. Default value: 00 (00: 16 mHz; 01: 65 mHz; 10: 260 mHz; 11: 1.04 Hz)   |
|-----------------|-------------------------------------------------------------------------------------------------------------------------------------|
| FTYPE_[1:0]_OIS | Selects gyroscope digital LPF1 filter bandwidth. Table 182 shows cutoff and phase values obtained with all configurations.          |
| HP_EN_OIS       | Enables gyroscope OIS chain digital high-pass filter.                                                                               |

Table 182. Gyroscope OIS chain digital LPF1 filter bandwidth selection

|   FTYPE_[1:0]_OIS |   Cutoff [Hz] |   Phase @20 Hz [°] |
|-------------------|---------------|--------------------|
|                00 |         335.5 |              -6.69 |
|                01 |         232   |              -8.78 |
|                10 |         171.1 |             -11.18 |
|                11 |         609   |              -4.91 |

DS12814 - Rev 4

<!-- image -->

## 9.69 UI\_CTRL3\_OIS (72h)

OIS configuration register. The primary interface can write this register when the OIS\_CTRL\_FROM\_UI bit in the FUNC\_CFG\_ACCESS (01h) register is equal to 1 (primary IF full-control mode); this register is read-only when the OIS\_CTRL\_FROM\_UI bit is equal to 0 (SPI2 full-control mode) and shows the content of the SPI2\_CTRL3\_OIS (72h) register.

Table 183. UI\_CTRL3\_OIS register

<!-- image -->

| FS1_XL_OIS   | FS0_XL_OIS   | FILTER_XL_ CONF_OIS_2   | FILTER_XL_ CONF_OIS_1   | FILTER_XL_ CONF_OIS_0   | 0 (1)   | 0 (1)   | ST_OIS_ CLAMPDIS   |
|--------------|--------------|-------------------------|-------------------------|-------------------------|---------|---------|--------------------|

1. This bit must be set to 0 for the correct operation of the device.

Table 184. UI\_CTRL3\_OIS register description

<!-- image -->

| FS[1:0]_XL_OIS           | Selects accelerometer OIS channel full-scale. See Table 185.                                                                       |
|--------------------------|------------------------------------------------------------------------------------------------------------------------------------|
| FILTER_XL_CONF_OIS_[2:0] | Selects accelerometer OIS channel bandwidth. See Table 186.                                                                        |
| ST_OIS_CLAMPDIS          | Disables OIS chain clamp (0: all OIS chain outputs = 8000h during self-test; 1: OIS chain self-test outputs as shown in Table 187. |

Table 185. Accelerometer OIS channel full-scale selection

| FS[1:0]_XL_OIS   | XL_FS_MODE = 0                          | XL_FS_MODE = 0   | XL_FS_MODE = 1   |
|------------------|-----------------------------------------|------------------|------------------|
| FS[1:0]_XL_OIS   | XL UI ON                                | XL UI PD         | -                |
| 00 (default)     | Full-scale selected from user interface | ±2 g             | ±2 g             |
| 01               | Full-scale selected from user interface | ±16 g            | ±2 g             |
| 10               | Full-scale selected from user interface | ±4 g             | ±4 g             |
| 11               | Full-scale selected from user interface | ±8 g             | ±8 g             |

Note: The XL\_FS\_MODE bit is in CTRL8\_XL (17h).

Note: When the accelerometer full-scale value is selected only from the UI side it is readable also from the OIS side.

Table 186. Accelerometer OIS channel bandwidth and phase

|   FILTER_XL_CONF_OIS[2:0] |   Typ. overall bandwidth [Hz] | Typ. overall phase [°]   |
|---------------------------|-------------------------------|--------------------------|
|                       000 |                        289    | -5.72 @20 Hz             |
|                       001 |                        258    | -6.80 @20 Hz             |
|                       010 |                        120    | -13.2 @20 Hz             |
|                       011 |                         65.1  | -21.5 @20 Hz             |
|                       100 |                         33.2  | -19.1 @10 Hz             |
|                       101 |                         16.6  | -33.5 @10 Hz             |
|                       110 |                          8.3  | -26.7 @4Hz               |
|                       111 |                          4.14 | -26.2 @2Hz               |

Table 187. Self-test nominal output variation

| Full scale   | Output variation [dps]   |
|--------------|--------------------------|
| ±2000        | ±400                     |
| ±1000        | ±200                     |
| ±500         | ±100                     |
| ±250         | ±50                      |
| ±125         | ±25                      |

DS12814 - Rev 4

<!-- image -->

## 9.70 X\_OFS\_USR (73h)

Accelerometer X-axis user offset correction (R/W). The offset value set in the X\_OFS\_USR offset register is internally subtracted from the acceleration value measured on the X-axis.

Table 188. X\_OFS\_USR register

| X_OFS_ USR_7   | X_OFS_ USR_6   | X_OFS_ USR_5   | X_OFS_ USR_4   | X_OFS_ USR_3   | X_OFS_ USR_2   | X_OFS_ USR_1   | X_OFS_ USR_0   |
|----------------|----------------|----------------|----------------|----------------|----------------|----------------|----------------|

## Table 189. X\_OFS\_USR register description

Accelerometer X-axis user offset correction expressed in two's complement, weight depends on USR\_OFF\_W in CTRL6\_C (15h). The value must be in the range [-127 127].

X\_OFS\_USR\_[7:0]

## 9.71 Y\_OFS\_USR (74h)

Accelerometer Y-axis user offset correction (R/W). The offset value set in the Y\_OFS\_USR offset register is internally subtracted from the acceleration value measured on the Y-axis.

## Table 190. Y\_OFS\_USR register

| Y_OFS_ USR_7   | Y_OFS_ USR_6   | Y_OFS_ USR_5   | Y_OFS_ USR_4   | Y_OFS_ USR_3   | Y_OFS_ USR_2   | Y_OFS_ USR_1   | Y_OFS_ USR_0   |
|----------------|----------------|----------------|----------------|----------------|----------------|----------------|----------------|

## Table 191. Y\_OFS\_USR register description

Accelerometer Y-axis user offset calibration expressed in two's complement, weight depends on USR\_OFF\_W in CTRL6\_C (15h). The value must be in the range [-127, +127].

Y\_OFS\_USR\_[7:0]

## 9.72 Z\_OFS\_USR (75h)

Accelerometer Z-axis user offset correction (R/W). The offset value set in the Z\_OFS\_USR offset register is internally subtracted from the acceleration value measured on the Z-axis.

## Table 192. Z\_OFS\_USR register

| Z_OFS_ USR_7   | Z_OFS_ USR_6   | Z_OFS_ USR_5   | Z_OFS_ USR_4   | Z_OFS_ USR_3   | Z_OFS_ USR_2   | Z_OFS_ USR_1   | Z_OFS_ USR_0   |
|----------------|----------------|----------------|----------------|----------------|----------------|----------------|----------------|

## Table 193. Z\_OFS\_USR register description

Accelerometer Z-axis user offset calibration expressed in two's complement, weight depends on USR\_OFF\_W in CTRL6\_C (15h). The value must be in the range [-127, +127].

Z\_OFS\_USR\_[7:0]

<!-- image -->

## 9.73 FIFO\_DATA\_OUT\_TAG (78h)

FIFO tag register (R)

## Table 194. FIFO\_DATA\_OUT\_TAG register

| TAG_ SENSOR_4   | TAG_ SENSOR_3   | TAG_ SENSOR_2   | TAG_ SENSOR_1   | TAG_ SENSOR_0   | TAG_CNT_1   | TAG_CNT_0   | TAG_ PARITY   |
|-----------------|-----------------|-----------------|-----------------|-----------------|-------------|-------------|---------------|

## Table 195. FIFO\_DATA\_OUT\_TAG register description

| TAG_SENSOR_[4:0]   | FIFO tag. Identifies the sensor in: FIFO_DATA_OUT_X_L (79h) and FIFO_DATA_OUT_X_H (7Ah), FIFO_DATA_OUT_Y_L (7Bh) and FIFO_DATA_OUT_Y_H (7Ch), and FIFO_DATA_OUT_Z_L (7Dh) and FIFO_DATA_OUT_Z_H (7Eh) For details, refer to Table 196   |
|--------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| TAG_CNT_[1:0]      | 2-bit counter that identifies the sensor time slot                                                                                                                                                                                      |
| TAG_PARITY         | Parity check of TAG content                                                                                                                                                                                                             |

Table 196. FIFO tag

| TAG_SENSOR_[4:0]   | Sensor name          |
|--------------------|----------------------|
| 0x01               | Gyroscope NC         |
| 0x02               | Accelerometer NC     |
| 0x03               | Temperature          |
| 0x04               | Timestamp            |
| 0x05               | CFG_Change           |
| 0x06               | Accelerometer NC_T_2 |
| 0x07               | Accelerometer NC_T_1 |
| 0x08               | Accelerometer 2xC    |
| 0x09               | Accelerometer 3xC    |
| 0x0A               | Gyroscope NC_T_2     |
| 0x0B               | Gyroscope NC_T_1     |
| 0x0C               | Gyroscope 2xC        |
| 0x0D               | Gyroscope 3xC        |
| 0x0E               | Sensor Hub Slave 0   |
| 0x0F               | Sensor Hub Slave 1   |
| 0x10               | Sensor Hub Slave 2   |
| 0x11               | Sensor Hub Slave 3   |
| 0x12               | Step Counter         |
| 0x19               | Sensor Hub Nack      |

DS12814 - Rev 4

<!-- image -->

## 9.74 FIFO\_DATA\_OUT\_X\_L (79h) and FIFO\_DATA\_OUT\_X\_H (7Ah)

FIFO data output X (R)

Table 197. FIFO\_DATA\_OUT\_X\_H and FIFO\_DATA\_OUT\_X\_L registers

<!-- image -->

Table 198. FIFO\_DATA\_OUT\_X\_H and FIFO\_DATA\_OUT\_X\_L register description

D[15:0]

FIFO X-axis output

## 9.75 FIFO\_DATA\_OUT\_Y\_L (7Bh) and FIFO\_DATA\_OUT\_Y\_H (7Ch)

FIFO data output Y (R)

Table 199. FIFO\_DATA\_OUT\_Y\_H and FIFO\_DATA\_OUT\_Y\_L registers

<!-- image -->

Table 200. FIFO\_DATA\_OUT\_Y\_H and FIFO\_DATA\_OUT\_Y\_L register description

D[15:0]

FIFO Y-axis output

## 9.76 FIFO\_DATA\_OUT\_Z\_L (7Dh) and FIFO\_DATA\_OUT\_Z\_H (7Eh)

FIFO data output Z (R)

Table 201. FIFO\_DATA\_OUT\_Z\_H and FIFO\_DATA\_OUT\_Z\_L registers

<!-- image -->

Table 202. FIFO\_DATA\_OUT\_Z\_H and FIFO\_DATA\_OUT\_Z\_L register description

| D[15:0]   | FIFO Z-axis output   |
|-----------|----------------------|

DS12814 - Rev 4

<!-- image -->

## 10 SPI2 register mapping

The table given below provides a list of the 8/16-bit registers embedded in the device and the corresponding addresses.

All these registers are accessible from the auxiliary SPI interface only.

Table 203. SPI2 register address map

| Name                | Type                                                         | Register address   | Register address   | Default   | Comment   |
|---------------------|--------------------------------------------------------------|--------------------|--------------------|-----------|-----------|
|                     |                                                              | Hex                | Binary             |           |           |
| SPI2_WHO_AM_I       | R                                                            | 0F                 | 00001111           | output    |           |
| SPI2_STATUS_REG_OIS | R                                                            | 1E                 | 00011110           | output    |           |
| SPI2_OUT_TEMP_L     | R                                                            | 20                 | 00100000           | output    |           |
| SPI2_OUT_TEMP_H     | R                                                            | 21                 | 00100001           | output    |           |
| SPI2_OUTX_L_G_OIS   | R                                                            | 22                 | 00100010           | output    |           |
| SPI2_OUTX_H_G_OIS   | R                                                            | 23                 | 00100011           | output    |           |
| SPI2_OUTY_L_G_OIS   | R                                                            | 24                 | 00100100           | output    |           |
| SPI2_OUTY_H_G_OIS   | R                                                            | 25                 | 00100101           | output    |           |
| SPI2_OUTZ_L_G_OIS   | R                                                            | 26                 | 00100110           | output    |           |
| SPI2_OUTZ_H_G_OIS   | R                                                            | 27                 | 00100111           | output    |           |
| SPI2_OUTX_L_A_OIS   | R                                                            | 28                 | 00101000           | output    |           |
| SPI2_OUTX_H_A_OIS   | R                                                            | 29                 | 00101001           | output    |           |
| SPI2_OUTY_L_A_OIS   | R                                                            | 2A                 | 00101010           | output    |           |
| SPI2_OUTY_H_A_OIS   | R                                                            | 2B                 | 00101011           | output    |           |
| SPI2_OUTZ_L_A_OIS   | R                                                            | 2C                 | 00101100           | output    |           |
| SPI2_OUTZ_H_A_OIS   | R                                                            | 2D                 | 00101101           | output    |           |
| SPI2_INT_OIS        | R/W (SPI2 full-control mode) R (primary IF full-control mode | 6F                 | 01101111           | 00000000  |           |
| SPI2_CTRL1_OIS      | R/W (SPI2 full-control mode) R (primary IF full-control mode | 70                 | 01110000           | 00000000  |           |
| SPI2_CTRL2_OIS      | R/W (SPI2 full-control mode) R (primary IF full-control mode | 71                 | 01110001           | 00000000  |           |
| SPI2_CTRL3_OIS      | R/W (SPI2 full-control mode) R (primary IF full-control mode | 72                 | 01110010           | 00000000  |           |

Reserved registers must not be changed. Writing to those registers may cause permanent damage to the device.

The content of the registers that are loaded at boot should not be changed. They contain the factory calibration values. Their content is automatically restored when the device is powered up.

DS12814 - Rev 4

<!-- image -->

## 11 SPI2 register description

## 11.1 SPI2\_WHO\_AM\_I (0Fh)

WHO\_AM\_I register (R). This is a read-only register. Its value is fixed at 6Ch.

## Table 204. SPI2\_WhoAmI register

| 0   | 1   | 1   | 0   | 1   | 1   | 0   | 0   |
|-----|-----|-----|-----|-----|-----|-----|-----|

## 11.2 SPI2\_STATUS\_REG\_OIS (1Eh)

The SPI2\_STATUS\_REG\_OIS register is read by the auxiliary SPI (R)

## Table 205. SPI\_STATUS\_REG\_OIS register

| 0   | 0   | 0   | 0   | 0   | GYRO_ SETTLING   | GDA   | XLDA   |
|-----|-----|-----|-----|-----|------------------|-------|--------|

## Table 206. SPI\_STATUS\_REG\_OIS description

| GYRO_SETTLING   | High when the gyroscope output is in the settling phase                                    |
|-----------------|--------------------------------------------------------------------------------------------|
| GDA             | Gyroscope data available (reset when one of the high bytes of the output data is read)     |
| XLDA            | Accelerometer data available (reset when one of the high bytes of the output data is read) |

## 11.3 SPI2\_OUT\_TEMP\_L (20h) and SPI2\_OUT\_TEMP\_H (21h)

Temperature data output register (R). L and H registers together express a 16-bit word in two's complement.

## Table 207. SPI2\_OUT\_TEMP\_L register

| Temp7   | Temp6   | Temp5   | Temp4   | Temp3   | Temp2   | Temp1   | Temp0   |
|---------|---------|---------|---------|---------|---------|---------|---------|

## Table 208. SPI2\_OUT\_TEMP\_H register

| Temp15   | Temp14   | Temp13   | Temp12   | Temp11   | Temp10   | Temp9   | Temp8   |
|----------|----------|----------|----------|----------|----------|---------|---------|

## Table 209. SPI2\_OUT\_TEMP register description

Temperature sensor output data

The value is expressed as two's complement sign extended on the MSB.

DS12814 - Rev 4

Temp[15:0]

<!-- image -->

## 11.4 SPI2\_OUTX\_L\_G\_OIS (22h) and SPI2\_OUTX\_H\_G\_OIS (23h)

Angular rate sensor pitch axis (X) angular rate output register (R). The value is expressed as a 16-bit word in two's complement.

Data are according to the gyroscope full scale and ODR (6.66 kHz) settings of the OIS gyroscope.

Table 210. SPI2\_OUTX\_L\_G\_OIS register

D7

D6

D5

D4

D3

D2

D1

D0

Table 211. SPI2\_OUTX\_H\_G\_OIS register

D15

D14

D13

D12

D11

D10

D9

D8

Table 212. SPI2\_OUTX\_H\_G\_OIS register description

D[15:0]

Gyroscope OIS chain pitch axis (X) angular rate output value

## 11.5 SPI2\_OUTY\_L\_G\_OIS (24h) and SPI2\_OUTY\_H\_G\_OIS (25h)

Angular rate sensor roll axis (Y) angular rate output register (R). The value is expressed as a 16-bit word in two's complement.

Data are according to the gyroscope full scale and ODR (6.66 kHz) settings of the OIS gyroscope.

Table 213. SPI2\_OUTY\_L\_G\_OIS register

D7

D6

D5

D4

D3

D2

D1

D0

Table 214. SPI2\_OUTY\_H\_G\_OIS register

D15

D14

D13

D12

D11

D10

D9

D8

Table 215. SPI2\_OUTY\_H\_G\_OIS register description

D[15:0]

Gyroscope OIS chain roll axis (Y) angular rate output value

DS12814 - Rev 4

<!-- image -->

## 11.6 SPI2\_OUTZ\_L\_G\_OIS (26h) and SPI2\_OUTZ\_H\_G\_OIS (27h)

Angular rate sensor yaw axis (Z) angular rate output register (R). The value is expressed as a 16-bit word in two's complement.

Data are according to the gyroscope full scale and ODR (6.66 kHz) settings of the OIS gyroscope.

Table 216. SPI2\_OUTZ\_L\_G\_OIS register

D7

D6

D5

D4

D3

D2

D1

D0

Table 217. SPI2\_OUTZ\_H\_G\_OIS register

D15

D14

D13

D12

D11

D10

D9

D8

Table 218. SPI2\_OUTZ\_H\_G\_OIS register description

D[15:0]

Gyroscope OIS chain yaw axis (Z) angular rate output value

## 11.7 SPI2\_OUTX\_L\_A\_OIS (28h) and SPI2\_OUTX\_H\_A\_OIS (29h)

Linear acceleration sensor X-axis output register (R). The value is expressed as a 16-bit word in two's complement.

Data are according to the accelerometer full scale and ODR (6.66 kHz) settings of the OIS accelerometer.

Table 219. SPI2\_OUTX\_L\_A\_OIS register

D7

D6

D5

D4

D3

D2

D1

D0

Table 220. SPI2\_OUTX\_H\_A\_OIS register

D15

D14

D13

D12

D11

D10

D9

D8

Table 221. SPI2\_OUTX\_H\_A\_OIS register description

D[15:0]

Accelerometer UI chain X-axis linear acceleration output value

DS12814 - Rev 4

<!-- image -->

## 11.8 SPI2\_OUTY\_L\_A\_OIS (2Ah) and SPI2\_OUTY\_H\_A\_OIS (2Bh)

Linear acceleration sensor Y-axis output register (R). The value is expressed as a 16-bit word in two's complement.

Data are according to the accelerometer full scale and ODR (6.66 kHz) settings of the OIS accelerometer.

Table 222. SPI2\_OUTY\_L\_A\_OIS register

D7

D6

D5

D4

D3

D2

D1

D0

Table 223. SPI2\_OUTY\_H\_A\_OIS register

D15

D14

D13

D12

D11

D10

D9

D8

Table 224. SPI2\_OUTY\_H\_A\_OIS register description

D[15:0]

Accelerometer UI chain Y-axis linear acceleration output value

## 11.9 SPI2\_OUTZ\_L\_A\_OIS (2Ch) and SPI2\_OUTZ\_H\_A\_OIS (2Dh)

Linear acceleration sensor Z-axis output register (R). The value is expressed as a 16-bit word in two's complement.

Data are according to the accelerometer full scale and ODR (6.66 kHz) settings of the OIS accelerometer.

Table 225. SPI2\_OUTZ\_L\_A\_OIS register

D7

D6

D5

D4

D3

D2

D1

D0

Table 226. SPI2\_OUTZ\_H\_A\_OIS register

D15

D14

D13

D12

D11

D10

D9

D8

Table 227. SPI2\_OUTZ\_H\_A\_OIS register description

D[15:0]

Accelerometer UI chain Z-axis linear acceleration output value

DS12814 - Rev 4

<!-- image -->

## 11.10 SPI2\_INT\_OIS (6Fh)

OIS interrupt configuration register and enable accelerometer self-test setting. The auxiliary SPI interface can write this register when the OIS\_CTRL\_FROM\_UI bit in the FUNC\_CFG\_ACCESS (01h) register is equal to 0 (SPI2 full-control mode); this register is read-only when the OIS\_CTRL\_FROM\_UI bit is equal to 1 (primary IF fullcontrol mode) and shows the content of the UI\_INT\_OIS (6Fh) register.

## Table 228. SPI\_INT\_OIS register

<!-- image -->

| INT2_ DRDY_OIS   | LVL2_OIS   | DEN_LH_OIS   | -   | -   | 0 (1)   | ST1_XL_OIS   | ST0_XL_OIS   |
|------------------|------------|--------------|-----|-----|---------|--------------|--------------|

1. This bit must be set to 0 for the correct operation of the device.

Table 229. SPI\_INT\_OIS register description

| INT2_DRDY_OIS   | Enables OIS chain DRDY on INT2 pin. This setting has priority over all other INT2 settings.                                                                                                  |
|-----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| LVL2_OIS        | Enables level-sensitive latched mode on the OIS chain. Default value: 0                                                                                                                      |
| DEN_LH_OIS      | Indicates polarity of DEN signal on OIS chain (0: DEN pin is active-low; 1: DEN pin is active-high)                                                                                          |
| ST[1:0]_XL_OIS  | Selects accelerometer self-test - active only if the XL OIS chain is enabled. Default value: 00 (00: normal mode; 01: positive sign self-test; 10: negative sign self-test; 11: not allowed) |

page 100/182

DS12814 - Rev 4

<!-- image -->

## 11.11 SPI2\_CTRL1\_OIS (70h)

OIS configuration register. The auxiliary SPI interface can write this register when the OIS\_CTRL\_FROM\_UI bit in the FUNC\_CFG\_ACCESS (01h) register is equal to 0 (SPI2 full-control mode); this register is read-only when the OIS\_CTRL\_FROM\_UI bit is equal to 1 (primary IF full-control mode) and shows the content of the UI\_INT\_OIS (6Fh) register.

## Table 230. SPI\_CTRL1\_OIS register

| 0 (1)   | LVL1_OIS   | SIM_OIS   | Mode4_EN   | FS1_G_OIS   | FS0_G_OIS   | FS_125_OIS   | OIS_EN_SPI2   |
|---------|------------|-----------|------------|-------------|-------------|--------------|---------------|

1. This bit must be set to 0 for the correct operation of the device.

Table 231. SPI\_CTRL1\_OIS register description

| LVL1_OIS      | Enables level-sensitive trigger mode on the OIS chain. Default value: 0                                                                                                                                                                                                                                                                                                                                                                      |
|---------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SIM_OIS       | SPI2 3- or 4-wire interface. Default value: 0 (0: 4-wire SPI2; 1: 3-wire SPI2)                                                                                                                                                                                                                                                                                                                                                               |
| Mode4_EN      | Enables accelerometer OIS chain. OIS outputs are available through SPI2 in registers SPI2_OUTX_L_A_OIS (28h) and SPI2_OUTX_H_A_OIS (29h) through SPI2_OUTZ_L_A_OIS (2Ch) and SPI2_OUTZ_H_A_OIS (2Dh) and SPI2_STATUS_REG_OIS (1Eh). Note: OIS_EN_SPI2 must be enabled (that is, set to 1) to enable also the XL OIS chain.                                                                                                                   |
| FS[1:0]_G_OIS | Selects gyroscope OIS chain full-scale (00: ±250 dps; 01: ±500 dps; 10: ±1000 dps; 11: ±2000 dps)                                                                                                                                                                                                                                                                                                                                            |
| FS_125_OIS    | Selects gyroscope OIS chain full-scale ±125 dps (0: FS selected through bits FS[1:0]_OIS_G; 1: ±125 dps)                                                                                                                                                                                                                                                                                                                                     |
| OIS_EN_SPI2   | Enables OIS chain data processing for gyroscope in mode 3 and mode 4 (mode4_en = 1) and accelerometer data in and mode 4 (mode4_en = 1). When the OIS chain is enabled, the OIS outputs are available through the SPI2 in registers SPI2_OUTX_L_G_OIS (22h) and SPI2_OUTX_H_G_OIS (23h) through SPI2_OUTZ_L_G_OIS (26h) and SPI2_OUTZ_H_G_OIS (27h) and STATUS_REG (1Eh) and SPI2_STATUS_REG_OIS (1Eh), and LPF1 is dedicated to this chain. |

DEN mode selection can be done using the LVL1\_OIS bit of register UI\_CTRL1\_OIS (70h) and the LVL2\_OIS bit of register UI\_INT\_OIS (6Fh).

DEN mode on the OIS path is active in the gyroscope only.

Table 232. DEN mode selection

|   LVL1_OIS, LVL2_OIS | DEN mode                                 |
|----------------------|------------------------------------------|
|                   10 | Level-sensitive trigger mode is selected |
|                   11 | Level-sensitive latched mode is selected |

page 101/182

DS12814 - Rev 4

<!-- image -->

## 11.12 SPI2\_CTRL2\_OIS (71h)

OIS configuration register. The auxiliary SPI interface can write this register when the OIS\_CTRL\_FROM\_UI bit in the FUNC\_CFG\_ACCESS (01h) register is equal to 0 (SPI2 full-control mode); this register is read-only when the OIS\_CTRL\_FROM\_UI bit is equal to 1 (primary IF full-control mode) and shows the content of the UI\_INT\_OIS (6Fh) register.

## Table 233. SPI\_CTRL2\_OIS register

| -   | -   | HPM1_OIS   | HPM0_OIS   | 0 (1)   | FTYPE_1_OIS   | FTYPE_0_OIS   | HP_EN_OIS   |
|-----|-----|------------|------------|---------|---------------|---------------|-------------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 234. SPI\_CTRL2\_OIS register description

| HPM[1:0]_OIS    | Selects gyroscope OIS chain digital high-pass filter cutoff. Default value: 00 (00: 16 mHz; 01: 65 mHz; 10: 260 mHz; 11: 1.04 Hz)   |
|-----------------|-------------------------------------------------------------------------------------------------------------------------------------|
| FTYPE_[1:0]_OIS | Selects gyroscope digital LPF1 filter bandwidth. Table 182 shows cutoff and phase values obtained with all configurations.          |
| HP_EN_OIS       | Enables gyroscope OIS chain digital high-pass filter                                                                                |

Table 235. Gyroscope OIS chain digital LPF1 filter bandwidth selection

|   FTYPE_[1:0]_OIS |   Cutoff [Hz] |   Phase @20 Hz [°] |
|-------------------|---------------|--------------------|
|                00 |        351.39 |              -6.88 |
|                01 |        236.63 |              -8.97 |
|                10 |        172.7  |             -11.37 |
|                11 |        937.91 |              -5.1  |

page 102/182

DS12814 - Rev 4

<!-- image -->

## 11.13 SPI2\_CTRL3\_OIS (72h)

OIS configuration register. The auxiliary SPI interface can write this register when the OIS\_CTRL\_FROM\_UI bit in the FUNC\_CFG\_ACCESS (01h) register is equal to 0 (SPI2 full-control mode); this register is read-only when the OIS\_CTRL\_FROM\_UI bit is equal to 1 (primary IF full-control mode) and shows the content of the UI\_INT\_OIS (6Fh) register.

Table 236. SPI2\_CTRL3\_OIS register

| FS1_XL_OIS   | FS0_XL_OIS   | FILTER_ XL_CONF_OIS_2   | FILTER_ XL_CONF_OIS_1   | FILTER_ XL_CONF_OIS_0   | ST1_OIS   | ST0_OIS   | ST_OIS_ CLAMPDIS   |
|--------------|--------------|-------------------------|-------------------------|-------------------------|-----------|-----------|--------------------|

Table 237. SPI2\_CTRL3\_OIS register description

| FS[1:0]_XL_OIS           | Selects accelerometer OIS channel full-scale. See Table 185.                                                                                                                                                                                      |
|--------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| FILTER_XL_CONF_OIS_[2:0] | Selects accelerometer OIS channel bandwidth. See Table 186.                                                                                                                                                                                       |
| ST[1:0]_OIS              | Selects gyroscope OIS chain self-test. Default value: 00 Table 187 lists the output variation when the self-test is enabled and ST_OIS_CLAMPDIS = 1. (00: normal mode; 01: positive sign self-test; 10: normal mode; 11: negative sign self-test) |
| ST_OIS_CLAMPDIS          | Disables OIS chain clamp (0: all OIS chain outputs = 8000h during self-test; 1: OIS chain self-test outputs as shown in Table 187.                                                                                                                |

Table 238. Accelerometer OIS channel full-scale selection

| FS[1:0]_XL_OIS   | XL_FS_MODE = 0                          | XL_FS_MODE = 0   | XL_FS_MODE = 1   |
|------------------|-----------------------------------------|------------------|------------------|
| FS[1:0]_XL_OIS   | XL UI ON                                | XL UI PD         | -                |
| 00 (default)     | Full-scale selected from user interface | ±2 g             | ±2 g             |
| 01               | Full-scale selected from user interface | ±16 g            | ±2 g             |
| 10               | Full-scale selected from user interface | ±4 g             | ±4 g             |
| 11               | Full-scale selected from user interface | ±8 g             | ±8 g             |

Note:

XL\_FS\_MODE bit is in CTRL8\_XL (17h).

When the accelerometer full-scale value is selected only from the UI side, it is readable also from the OIS side.

DS12814 - Rev 4

<!-- image -->

## 12 Embedded functions register mapping

The table given below provides a list of the registers for the embedded functions available in the device and the corresponding addresses. Embedded functions registers are accessible when FUNC\_CFG\_EN is set to 1 in FUNC\_CFG\_ACCESS (01h).

Table 239. Register address map - embedded functions

| Name                   | Type   | Register address   | Register address   | Default   |
|------------------------|--------|--------------------|--------------------|-----------|
|                        |        | Hex                | Binary             |           |
| PAGE_SEL               | R/W    | 02                 | 00000010           | 00000001  |
| EMB_FUNC_EN_A          | R/W    | 04                 | 00000100           | 00000000  |
| EMB_FUNC_EN_B          | R/W    | 05                 | 00000101           | 00000000  |
| PAGE_ADDRESS           | R/W    | 08                 | 00001000           | 00000000  |
| PAGE_VALUE             | R/W    | 09                 | 00001001           | 00000000  |
| EMB_FUNC_INT1          | R/W    | 0A                 | 00001010           | 00000000  |
| FSM_INT1_A             | R/W    | 0B                 | 00001011           | 00000000  |
| FSM_INT1_B             | R/W    | 0C                 | 00001100           | 00000000  |
| MLC_INT1               | R/W    | 0D                 | 00001101           | 00000000  |
| EMB_FUNC_INT2          | R/W    | 0E                 | 00001110           | 00000000  |
| FSM_INT2_A             | R/W    | 0F                 | 00001111           | 00000000  |
| FSM_INT2_B             | R/W    | 10                 | 00010000           | 00000000  |
| MLC_INT2               | R/W    | 11                 | 00010001           | 00000000  |
| EMB_FUNC_STATUS        | R      | 12                 | 00010010           | output    |
| FSM_STATUS_A           | R      | 13                 | 00010011           | output    |
| FSM_STATUS_B           | R      | 14                 | 00010100           | output    |
| MLC_STATUS             | R      | 15                 | 00010101           | output    |
| PAGE_RW                | R/W    | 17                 | 00010111           | 00000000  |
| RESERVED               | -      | 18-43              | 00011000           |           |
| EMB_FUNC_FIFO_CFG      | R/W    | 44                 | 01000100           | 00000000  |
| FSM_ENABLE_A           | R/W    | 46                 | 01000110           | 00000000  |
| FSM_ENABLE_B           | R/W    | 47                 | 01000111           | 00000000  |
| FSM_LONG_COUNTER_L     | R/W    | 48                 | 01001000           | 00000000  |
| FSM_LONG_COUNTER_H     | R/W    | 49                 | 01001001           | 00000000  |
| FSM_LONG_COUNTER_CLEAR | R/W    | 4A                 | 01001010           | 00000000  |
| FSM_OUTS1              | R      | 4C                 | 01001100           | output    |
| FSM_OUTS2              | R      | 4D                 | 01001101           | output    |
| FSM_OUTS3              | R      | 4E                 | 01001110           | output    |
| FSM_OUTS4              | R      | 4F                 | 01001111           | output    |
| FSM_OUTS5              | R      | 50                 | 01010000           | output    |
| FSM_OUTS6              | R      | 51                 | 01010001           | output    |
| FSM_OUTS7              | R      | 52                 | 01010010           | output    |
| FSM_OUTS8              | R      | 53                 | 01010011           | output    |
| FSM_OUTS9              | R      | 54                 | 01010100           | output    |

DS12814 - Rev 4

<!-- image -->

DS12814 - Rev 4

## LSM6DSOX

## Embedded functions register mapping

| Name               | Type   | Register address   | Register address   | Default   | Comment   |
|--------------------|--------|--------------------|--------------------|-----------|-----------|
|                    |        | Hex                | Binary             |           |           |
| FSM_OUTS10         | R      | 55                 | 01010101           | output    |           |
| FSM_OUTS11         | R      | 56                 | 01010110           | output    |           |
| FSM_OUTS12         | R      | 57                 | 01010111           | output    |           |
| FSM_OUTS13         | R      | 58                 | 01011000           | output    |           |
| FSM_OUTS14         | R      | 59                 | 01011001           | output    |           |
| FSM_OUTS15         | R      | 5A                 | 01011010           | output    |           |
| FSM_OUTS16         | R      | 5B                 | 01011011           | output    |           |
| RESERVED           | -      | 5E                 | 01011110           |           |           |
| EMB_FUNC_ODR_CFG_B | R/W    | 5F                 | 01011111           | 01001011  |           |
| EMB_FUNC_ODR_CFG_C | R/W    | 60                 | 01100000           | 00010101  |           |
| STEP_COUNTER_L     | R      | 62                 | 01100010           | output    |           |
| STEP_COUNTER_H     | R      | 63                 | 01100011           | output    |           |
| EMB_FUNC_SRC       | R/W    | 64                 | 01100100           | output    |           |
| EMB_FUNC_INIT_A    | R/W    | 66                 | 01100110           | 00000000  |           |
| EMB_FUNC_INIT_B    | R/W    | 67                 | 01100111           | 00000000  |           |
| MLC0_SRC           | R      | 70                 | 01110000           | output    |           |
| MLC1_SRC           | R      | 71                 | 01110001           | output    |           |
| MLC2_SRC           | R      | 72                 | 01110010           | output    |           |
| MLC3_SRC           | R      | 73                 | 01110011           | output    |           |
| MLC4_SRC           | R      | 74                 | 01110100           | output    |           |
| MLC5_SRC           | R      | 75                 | 01110101           | output    |           |
| MLC6_SRC           | R      | 76                 | 01110110           | output    |           |
| MLC7_SRC           | R      | 77                 | 01110111           | output    |           |

Reserved registers must not be changed. Writing to those registers may cause permanent damage to the device.

The content of the registers that are loaded at boot should not be changed. They contain the factory calibration values. Their content is automatically restored when the device is powered up.

page 105/182

<!-- image -->

## 13 Embedded functions register description

## 13.1 PAGE\_SEL (02h)

Enables advanced features dedicated page (R/W)

## Table 240. PAGE\_SEL register

<!-- image -->

1. This bit must be set to 0 for the correct operation of the device.
2. This bit must be set to 1 for the correct operation of the device.

## Table 241. PAGE\_SEL register description

| PAGE_SEL[3:0]   | Selects the advanced features dedicated page Default value: 0000   |
|-----------------|--------------------------------------------------------------------|

## 13.2 EMB\_FUNC\_EN\_A (04h)

Enables embedded functions register (R/W)

## Table 242. EMB\_FUNC\_EN\_A register

<!-- image -->

1. This bit must be set to 0 for the correct operation of the device.

## Table 243. EMB\_FUNC\_EN\_A register description

| SIGN_MOTION_EN   | Enables the significant motion detection function. Default value: 0 (0: significant motion detection function disabled; 1: significant motion detection function enabled)   |
|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| TILT_EN          | Enables the tilt calculation. Default value: 0 (0: tilt algorithm disabled; 1: tilt algorithm enabled)                                                                      |
| PEDO_EN          | Enables the pedometer algorithm. Default value: 0 (0: pedometer algorithm disabled; 1: pedometer algorithm enabled)                                                         |

<!-- image -->

## 13.3 EMB\_FUNC\_EN\_B (05h)

Enable embedded functions register (R/W)

## Table 244. EMB\_FUNC\_EN\_B register

| 0 (1)   | 0 (1)   | 0 (1)   | MLC_EN   | FIFO_ COMPR_EN   | 0 (1)   | 0 (1)   | FSM_EN   |
|---------|---------|---------|----------|------------------|---------|---------|----------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 245. EMB\_FUNC\_EN\_B register description

| MLC_EN            | Enables machine learning core feature. Default value: 0 (0: machine learning core feature disabled; 1: machine learning core feature enabled)   |
|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| FIFO_COMPR_EN (1) | Enables FIFO compression feature. Default value: 0 (0: FIFO compression feature disabled; 1: FIFO compression feature enabled)                  |
| FSM_EN            | Enables finite state machine (FSM) feature. Default value: 0 (0: FSM feature disabled; 1: FSM feature enabled)                                  |

1. This bit is active if the FIFO\_COMPR\_RT\_EN bit of FIFO\_CTRL2 (08h) is set to 1.

## 13.4 PAGE\_ADDRESS (08h)

Page address register (R/W)

Table 246. PAGE\_ADDRESS register

| PAGE_ ADDR7   | PAGE_ ADDR6   | PAGE_ ADDR5   | PAGE_ ADDR4   | PAGE_ ADDR3   | PAGE_ ADDR2   | PAGE_ ADDR1   | PAGE_ ADDR0   |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|

## Table 247. PAGE\_ADDRESS register description

| PAGE_ADDR[7:0]   | After setting the bit PAGE_WRITE / PAGE_READ in register PAGE_RW (17h), this register is used to set the address of the register to be written/read in the advanced features page selected through the bits PAGE_SEL[3:0] in register PAGE_SEL (02h).   |
|------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

page 107/182

<!-- image -->

## 13.5 PAGE\_VALUE (09h)

Page value register (R/W)

## Table 248. PAGE\_VALUE register

| PAGE_ VALUE7   | PAGE_ VALUE6   | PAGE_ VALUE5   | PAGE_ VALUE4   | PAGE_ VALUE3   | PAGE_ VALUE2   | PAGE_ VALUE1   | PAGE_ VALUE0   |
|----------------|----------------|----------------|----------------|----------------|----------------|----------------|----------------|

## Table 249. PAGE\_VALUE register description

PAGE\_VALUE[7:0] These bits are used to write (if the bit PAGE\_WRITE = 1 in register PAGE\_RW (17h)) or read (if the bit PAGE\_READ = 1 in register PAGE\_RW (17h)) the data at the address PAGE\_ADDR[7:0] of the selected advanced features page.

## 13.6 EMB\_FUNC\_INT1 (0Ah)

INT1 pin control register (R/W)

Each bit in this register enables a signal to be carried over INT1. The pin's output supplies the OR combination of the selected signals.

Table 250. EMB\_FUNC\_INT1 register

<!-- image -->

1. This bit must be set to 0 for the correct operation of the device.
1. This bit is active if the INT1\_EMB\_FUNC bit of MD1\_CFG (5Eh) is set to 1.

Table 251. EMB\_FUNC\_INT1 register description

| INT1_FSM_LC (1)        | Routing FSM long counter timeout interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)   |
|------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| INT1_SIG_MOT (1)       | Routing significant motion event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)                   |
| INT1_TILT (1)          | Routing tilt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)                                 |
| INT1_STEP_DETECTOR (1) | Routing pedometer step recognition event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)           |

page 108/182

<!-- image -->

## 13.7 FSM\_INT1\_A (0Bh)

INT1 pin control register (R/W)

Each bit in this register enables a signal to be carried over INT1. The pin's output supplies the OR combination of the selected signals.

Table 252. FSM\_INT1\_A register

<!-- image -->

| INT1_FSM8                                  | INT1_FSM7                                  | INT1_FSM7                                                                                                           | INT1_FSM6                                                                                                           | INT1_FSM5                                                                                                           | INT1_FSM4                                                                                                           | INT1_FSM3                                                                                                           | INT1_FSM2                                                                                                           | INT1_FSM1                                                                                                           |
|--------------------------------------------|--------------------------------------------|---------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| Table 253. FSM_INT1_A register description | Table 253. FSM_INT1_A register description | Table 253. FSM_INT1_A register description                                                                          | Table 253. FSM_INT1_A register description                                                                          | Table 253. FSM_INT1_A register description                                                                          | Table 253. FSM_INT1_A register description                                                                          | Table 253. FSM_INT1_A register description                                                                          | Table 253. FSM_INT1_A register description                                                                          | Table 253. FSM_INT1_A register description                                                                          |
| INT1_FSM8 (1)                              | INT1_FSM8 (1)                              | Routing FSM8 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM8 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM8 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM8 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM8 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM8 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM8 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    |
| INT1_FSM7 (1)                              | INT1_FSM7 (1)                              | Routing FSM7 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM7 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM7 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM7 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM7 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM7 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM7 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    |
| INT1_FSM6 (1)                              | INT1_FSM6 (1)                              | Routing FSM6 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM6 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM6 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM6 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM6 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM6 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM6 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    |
| INT1_FSM5 (1)                              | INT1_FSM5 (1)                              | Routing FSM5 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM5 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM5 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM5 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM5 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM5 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM5 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    |
| INT1_FSM4 (1)                              | INT1_FSM4 (1)                              | Routing of FSM4 interrupt event on INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing of FSM4 interrupt event on INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing of FSM4 interrupt event on INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing of FSM4 interrupt event on INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing of FSM4 interrupt event on INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing of FSM4 interrupt event on INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing of FSM4 interrupt event on INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) |
| INT1_FSM3 (1)                              | INT1_FSM3 (1)                              | Routing FSM3 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM3 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM3 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM3 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM3 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM3 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM3 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    |
| INT1_FSM2 (1)                              | INT1_FSM2 (1)                              | Routing FSM2 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM2 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM2 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM2 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM2 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM2 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM2 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    |
| INT1_FSM1 (1)                              | INT1_FSM1 (1)                              | Routing FSM1 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM1 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM1 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM1 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM1 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM1 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    | Routing FSM1 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    |

1. This bit is active if the INT1\_EMB\_FUNC bit of MD1\_CFG (5Eh) is set to 1.

DS12814 - Rev 4

<!-- image -->

## 13.8 FSM\_INT1\_B (0Ch)

INT1 pin control register (R/W)

Each bit in this register enables a signal to be carried over INT1. The pin's output supplies the OR combination of the selected signals.

## Table 254. FSM\_INT1\_B register

| INT1_ FSM16   | INT1_ FSM15   | INT1_ FSM14   | INT1_ FSM13   | INT1_ FSM12   | INT1_ FSM11   | INT1_ FSM10   | INT1_ FSM9   |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|--------------|

## Table 255. FSM\_INT1\_B register description

| INT1_FSM16 (1)   | Routing FSM16 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)   |
|------------------|---------------------------------------------------------------------------------------------------------------------|
| INT1_FSM15 (1)   | Routing FSM15 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)   |
| INT1_FSM14 (1)   | Routing FSM14 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)   |
| INT1_FSM13 (1)   | Routing FSM13 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)   |
| INT1_FSM12 (1)   | Routing FSM12 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)   |
| INT1_FSM11 (1)   | Routing FSM11 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)   |
| INT1_FSM10 (1)   | Routing FSM10 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)   |
| INT1_FSM9 (1)    | Routing FSM9 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled)    |

1. This bit is active if the INT1\_EMB\_FUNC bit of MD1\_CFG (5Eh) is set to 1.

DS12814 - Rev 4

page 110/182

<!-- image -->

## 13.9 MLC\_INT1 (0Dh)

INT1 pin control register (R/W)

Each bit in this register enables a signal to be carried over INT1. The pin's output supplies the OR combination of the selected signals.

Table 256. MLC\_INT1 register

| INT1_MLC8                                | INT1_MLC7                                | INT1_MLC7                                                                                                        | INT1_MLC6                                                                                                        | INT1_MLC5                                                                                                        | INT1_MLC4                                                                                                        | INT1_MLC3                                                                                                        | INT1_MLC2                                                                                                        | INT1_MLC1                                                                                                        |
|------------------------------------------|------------------------------------------|------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|
| Table 257. MLC_INT1 register description | Table 257. MLC_INT1 register description | Table 257. MLC_INT1 register description                                                                         | Table 257. MLC_INT1 register description                                                                         | Table 257. MLC_INT1 register description                                                                         | Table 257. MLC_INT1 register description                                                                         | Table 257. MLC_INT1 register description                                                                         | Table 257. MLC_INT1 register description                                                                         | Table 257. MLC_INT1 register description                                                                         |
| INT1_MLC8                                | INT1_MLC8                                | Routing MLC8 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC8 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC8 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC8 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC8 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC8 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC8 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) |
| INT1_MLC7                                | INT1_MLC7                                | Routing MLC7 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC7 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC7 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC7 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC7 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC7 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC7 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) |
| INT1_MLC6                                | INT1_MLC6                                | Routing MLC6 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC6 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC6 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC6 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC6 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC6 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC6 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) |
| INT1_MLC5                                | INT1_MLC5                                | Routing MLC5 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC5 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC5 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC5 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC5 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC5 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC5 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) |
| INT1_MLC4                                | INT1_MLC4                                | Routing MLC4 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC4 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC4 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC4 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC4 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC4 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC4 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) |
| INT1_MLC3                                | INT1_MLC3                                | Routing MLC3 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC3 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC3 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC3 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC3 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC3 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC3 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) |
| INT1_MLC2                                | INT1_MLC2                                | Routing MLC2 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC2 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC2 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC2 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC2 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC2 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC2 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) |
| INT1_MLC1                                | INT1_MLC1                                | Routing MLC1 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC1 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC1 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC1 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC1 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC1 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) | Routing MLC1 interrupt event to INT1. Default value: 0 (0: routing to INT1 disabled; 1: routing to INT1 enabled) |

page 111/182

DS12814 - Rev 4

<!-- image -->

## 13.10 EMB\_FUNC\_INT2 (0Eh)

INT2 pin control register (R/W)

Each bit in this register enables a signal to be carried over INT2. The pin's output supplies the OR combination of the selected signals.

## Table 258. EMB\_FUNC\_INT2 register

<!-- image -->

1. This bit must be set to 0 for the correct operation of the device.

Table 259. EMB\_FUNC\_INT2 register description

| INT2_FSM_LC (1)        | Routing FSM long counter timeout interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)   |
|------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| INT2_SIG_MOT (1)       | Routing significant motion event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)                   |
| INT2_TILT (1)          | Routing tilt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)                                 |
| INT2_STEP_DETECTOR (1) | Routing pedometer step recognition event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)           |

1. This bit is active if the INT2\_EMB\_FUNC bit of MD2\_CFG (5Fh) is set to 1.

DS12814 - Rev 4

page 112/182

<!-- image -->

## 13.11 FSM\_INT2\_A (0Fh)

INT2 pin control register (R/W)

Each bit in this register enables a signal to be carried over INT2. The pin's output supplies the OR combination of the selected signals.

Table 260. FSM\_INT2\_A register

<!-- image -->

| INT2_FSM8                                  | INT2_FSM7                                  | INT2_FSM7                                                                                                           | INT2_FSM6                                                                                                           | INT2_FSM5                                                                                                           | INT2_FSM4                                                                                                           | INT2_FSM3                                                                                                           | INT2_FSM2                                                                                                           | INT2_FSM1                                                                                                           |
|--------------------------------------------|--------------------------------------------|---------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| Table 261. FSM_INT2_A register description | Table 261. FSM_INT2_A register description | Table 261. FSM_INT2_A register description                                                                          | Table 261. FSM_INT2_A register description                                                                          | Table 261. FSM_INT2_A register description                                                                          | Table 261. FSM_INT2_A register description                                                                          | Table 261. FSM_INT2_A register description                                                                          | Table 261. FSM_INT2_A register description                                                                          | Table 261. FSM_INT2_A register description                                                                          |
| INT2_FSM8 (1)                              | INT2_FSM8 (1)                              | Routing FSM8 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM8 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM8 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM8 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM8 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM8 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM8 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    |
| INT2_FSM7 (1)                              | INT2_FSM7 (1)                              | Routing FSM7 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM7 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM7 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM7 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM7 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM7 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM7 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    |
| INT2_FSM6 (1)                              | INT2_FSM6 (1)                              | Routing FSM6 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM6 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM6 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM6 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM6 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM6 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM6 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    |
| INT2_FSM5 (1)                              | INT2_FSM5 (1)                              | Routing of FSM5 interrupt event on INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing of FSM5 interrupt event on INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing of FSM5 interrupt event on INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing of FSM5 interrupt event on INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing of FSM5 interrupt event on INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing of FSM5 interrupt event on INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing of FSM5 interrupt event on INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) |
| INT2_FSM4 (1)                              | INT2_FSM4 (1)                              | Routing FSM4 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM4 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM4 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM4 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM4 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM4 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM4 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    |
| INT2_FSM3 (1)                              | INT2_FSM3 (1)                              | Routing FSM3 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM3 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM3 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM3 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM3 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM3 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM3 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    |
| INT2_FSM2 (1)                              | INT2_FSM2 (1)                              | Routing FSM2 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM2 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM2 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM2 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM2 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM2 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM2 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    |
| INT2_FSM1 (1)                              | INT2_FSM1 (1)                              | Routing FSM1 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM1 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM1 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM1 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM1 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM1 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    | Routing FSM1 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)    |

1. This bit is active if the INT2\_EMB\_FUNC bit of MD2\_CFG (5Fh) is set to 1.

DS12814 - Rev 4

page 113/182

<!-- image -->

## 13.12 FSM\_INT2\_B (10h)

INT2 pin control register (R/W)

Each bit in this register enables a signal to be carried over INT2. The pin's output supplies the OR combination of the selected signals.

Table 262. FSM\_INT2\_B register

<!-- image -->

| INT2_FSM16                                 | INT2_FSM15                                 | INT2_FSM15                                                                                                        | INT2_FSM14                                                                                                        | INT2_FSM13                                                                                                        | INT2_FSM12                                                                                                        | INT2_FSM11                                                                                                        | INT2_FSM10                                                                                                        | INT2_FSM9                                                                                                         |
|--------------------------------------------|--------------------------------------------|-------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| Table 263. FSM_INT2_B register description | Table 263. FSM_INT2_B register description | Table 263. FSM_INT2_B register description                                                                        | Table 263. FSM_INT2_B register description                                                                        | Table 263. FSM_INT2_B register description                                                                        | Table 263. FSM_INT2_B register description                                                                        | Table 263. FSM_INT2_B register description                                                                        | Table 263. FSM_INT2_B register description                                                                        | Table 263. FSM_INT2_B register description                                                                        |
| INT2_FSM16 (1)                             | INT2_FSM16 (1)                             | Routing FSM16 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM16 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM16 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM16 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM16 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM16 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM16 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) |
| INT2_FSM15 (1)                             | INT2_FSM15 (1)                             | Routing FSM15 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM15 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM15 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM15 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM15 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM15 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM15 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) |
| INT2_FSM14 (1)                             | INT2_FSM14 (1)                             | Routing FSM14 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM14 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM14 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM14 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM14 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM14 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM14 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) |
| INT2_FSM13 (1)                             | INT2_FSM13 (1)                             | Routing FSM13 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM13 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM13 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM13 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM13 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM13 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM13 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) |
| INT2_FSM12 (1)                             | INT2_FSM12 (1)                             | Routing FSM12 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM12 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM12 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM12 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM12 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM12 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM12 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) |
| INT2_FSM11 (1)                             | INT2_FSM11 (1)                             | Routing FSM11 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM11 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM11 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM11 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM11 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM11 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM11 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) |
| INT2_FSM10 (1)                             | INT2_FSM10 (1)                             | Routing FSM10 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM10 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM10 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM10 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM10 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM10 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing FSM10 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) |
| INT2_FSM9 (1)                              | INT2_FSM9 (1)                              | Routing FSM9 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)  | Routing FSM9 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)  | Routing FSM9 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)  | Routing FSM9 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)  | Routing FSM9 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)  | Routing FSM9 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)  | Routing FSM9 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled)  |

1. This bit is active if the INT2\_EMB\_FUNC bit of MD2\_CFG (5Fh) is set to 1.

DS12814 - Rev 4

page 114/182

<!-- image -->

## 13.13 MLC\_INT2 (11h)

INT2 pin control register (R/W)

Each bit in this register enables a signal to be carried over INT2. The pin's output supplies the OR combination of the selected signals.

Table 264. MLC\_INT2 register

| INT2_MLC8                                | INT2_MLC7                                | INT2_MLC7                                                                                                        | INT2_MLC6                                                                                                        | INT2_MLC5                                                                                                        | INT2_MLC4                                                                                                        | INT2_MLC3                                                                                                        | INT2_MLC2                                                                                                        | INT2_MLC1                                                                                                        |
|------------------------------------------|------------------------------------------|------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|
| Table 265. MLC_INT2 register description | Table 265. MLC_INT2 register description | Table 265. MLC_INT2 register description                                                                         | Table 265. MLC_INT2 register description                                                                         | Table 265. MLC_INT2 register description                                                                         | Table 265. MLC_INT2 register description                                                                         | Table 265. MLC_INT2 register description                                                                         | Table 265. MLC_INT2 register description                                                                         | Table 265. MLC_INT2 register description                                                                         |
| INT2_MLC8                                | INT2_MLC8                                | Routing MLC8 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC8 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC8 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC8 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC8 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC8 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC8 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) |
| INT2_MLC7                                | INT2_MLC7                                | Routing MLC7 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC7 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC7 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC7 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC7 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC7 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC7 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) |
| INT2_MLC6                                | INT2_MLC6                                | Routing MLC6 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC6 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC6 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC6 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC6 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC6 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC6 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) |
| INT2_MLC5                                | INT2_MLC5                                | Routing MLC5 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC5 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC5 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC5 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC5 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC5 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC5 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) |
| INT2_MLC4                                | INT2_MLC4                                | Routing MLC4 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC4 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC4 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC4 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC4 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC4 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC4 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) |
| INT2_MLC3                                | INT2_MLC3                                | Routing MLC3 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC3 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC3 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC3 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC3 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC3 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC3 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) |
| INT2_MLC2                                | INT2_MLC2                                | Routing MLC2 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC2 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC2 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC2 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC2 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC2 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC2 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) |
| INT2_MLC1                                | INT2_MLC1                                | Routing MLC1 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC1 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC1 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC1 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC1 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC1 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) | Routing MLC1 interrupt event to INT2. Default value: 0 (0: routing to INT2 disabled; 1: routing to INT2 enabled) |

page 115/182

DS12814 - Rev 4

<!-- image -->

## 13.14 EMB\_FUNC\_STATUS (12h)

Embedded function status register (R)

## Table 266. EMB\_FUNC\_STATUS register

| IS_FSM_LC   | 0   | IS_SIGMOT   | IS_TILT   | IS_STEP_DET   | 0   | 0   | 0   |
|-------------|-----|-------------|-----------|---------------|-----|-----|-----|

## Table 267. EMB\_FUNC\_STATUS register description

| IS_FSM_LC   | Interrupt status bit for FSM long counter timeout interrupt event. (1: interrupt detected; 0: no interrupt)   |
|-------------|---------------------------------------------------------------------------------------------------------------|
| IS_SIGMOT   | Interrupt status bit for significant motion detection (1: interrupt detected; 0: no interrupt)                |
| IS_TILT     | Interrupt status bit for tilt detection (1: interrupt detected; 0: no interrupt)                              |
| IS_STEP_DET | Interrupt status bit for step detection (1: interrupt detected; 0: no interrupt)                              |

## 13.15 FSM\_STATUS\_A (13h)

Finite state machine status register (R)

## Table 268. FSM\_STATUS\_A register

| IS_FSM8   | IS_FSM7   | IS_FSM6   | IS_FSM5   | IS_FSM4   | IS_FSM3   | IS_FSM2   | IS_FSM1   |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|

## Table 269. FSM\_STATUS\_A register description

| IS_FSM8   | Interrupt status bit for FSM8 interrupt event. (1: interrupt detected; 0: no interrupt)   |
|-----------|-------------------------------------------------------------------------------------------|
| IS_FSM7   | Interrupt status bit for FSM7 interrupt event. (1: interrupt detected; 0: no interrupt)   |
| IS_FSM6   | Interrupt status bit for FSM6 interrupt event. (1: interrupt detected; 0: no interrupt)   |
| IS_FSM5   | Interrupt status bit for FSM5 interrupt event. (1: interrupt detected; 0: no interrupt)   |
| IS_FSM4   | Interrupt status bit for FSM4 interrupt event. (1: interrupt detected; 0: no interrupt)   |
| IS_FSM3   | Interrupt status bit for FSM3 interrupt event. (1: interrupt detected; 0: no interrupt)   |
| IS_FSM2   | Interrupt status bit for FSM2 interrupt event. (1: interrupt detected; 0: no interrupt)   |
| IS_FSM1   | Interrupt status bit for FSM1 interrupt event. (1: interrupt detected; 0: no interrupt)   |

page 116/182

DS12814 - Rev 4

<!-- image -->

## 13.16 FSM\_STATUS\_B (14h)

Finite state machine status register (R)

## Table 270. FSM\_STATUS\_B register

| IS_FSM16   | IS_FSM15   | IS_FSM14   | IS_FSM13   | IS_FSM12   | IS_FSM11   | IS_FSM10   | IS_FSM9   |
|------------|------------|------------|------------|------------|------------|------------|-----------|

## Table 271. FSM\_STATUS\_B register description

| IS_FSM16   | Interrupt status bit for FSM16 interrupt event. (1: interrupt detected; 0: no interrupt)   |
|------------|--------------------------------------------------------------------------------------------|
| IS_FSM15   | Interrupt status bit for FSM15 interrupt event. (1: interrupt detected; 0: no interrupt)   |
| IS_FSM14   | Interrupt status bit for FSM14 interrupt event. (1: interrupt detected; 0: no interrupt)   |
| IS_FSM13   | Interrupt status bit for FSM13 interrupt event. (1: interrupt detected; 0: no interrupt)   |
| IS_FSM12   | Interrupt status bit for FSM12 interrupt event. (1: interrupt detected; 0: no interrupt)   |
| IS_FSM11   | Interrupt status bit for FSM11 interrupt event. (1: interrupt detected; 0: no interrupt)   |
| IS_FSM10   | Interrupt status bit for FSM10 interrupt event. (1: interrupt detected; 0: no interrupt)   |
| IS_FSM9    | Interrupt status bit for FSM9 interrupt event. (1: interrupt detected; 0: no interrupt)    |

## 13.17 MLC\_STATUS (15h)

Machine learning core status register (R)

## Table 272. MLC\_STATUS register

| IS_MLC8   | IS_MLC7   | IS_MLC6   | IS_MLC5   | IS_MLC4   | IS_MLC3   | IS_MLC   | IS_MLC1   |
|-----------|-----------|-----------|-----------|-----------|-----------|----------|-----------|

## Table 273. MLC\_STATUS register description

| IS_MLC8   | Interrupt status bit for MLC8 interrupt event. (1: interrupt detected; 0: no interrupt)   |
|-----------|-------------------------------------------------------------------------------------------|
| IS_MLC7   | Interrupt status bit for MLC7 interrupt event. (1: interrupt detected; 0: no interrupt)   |
| IS_MLC6   | Interrupt status bit for MLC6 interrupt event. (1: interrupt detected; 0: no interrupt)   |
| IS_MLC5   | Interrupt status bit for MLC5 interrupt event. (1: interrupt detected; 0: no interrupt)   |
| IS_MLC4   | Interrupt status bit for MLC4 interrupt event. (1: interrupt detected; 0: no interrupt)   |
| IS_MLC3   | Interrupt status bit for MLC3 interrupt event. (1: interrupt detected; 0: no interrupt)   |
| IS_MLC2   | Interrupt status bit for MLC2 interrupt event. (1: interrupt detected; 0: no interrupt)   |
| IS_MLC1   | Interrupt status bit for MLC1 interrupt event. (1: interrupt detected; 0: no interrupt)   |

DS12814 - Rev 4

<!-- image -->

## 13.18 PAGE\_RW (17h)

Enable read and write mode of advanced features dedicated page (R/W)

## Table 274. PAGE\_RW register

| EMB_ FUNC_LIR   | PAGE_ WRITE   | PAGE_ READ   | 0 (1)   | 0 (1)   | 0 (1)   | 0 (1)   | 0 (1)   |
|-----------------|---------------|--------------|---------|---------|---------|---------|---------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 275. PAGE\_RW register description

| EMB_FUNC_LIR   | Latched Interrupt mode for the embedded functions. Default value: 0 (0: embedded functions interrupt request not latched; 1: embedded functions interrupt request latched)   |
|----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| PAGE_WRITE     | Enables writes to the selected advanced features dedicated page. (1) Default value: 0 (1: enable; 0: disable)                                                                |
| PAGE_READ      | Enables reads from the selected advanced features dedicated page. (1) Default value: 0 (1: enable; 0: disable)                                                               |

1. Page selected by PAGE\_SEL[3:0] in PAGE\_SEL (02h) register.

## 13.19 EMB\_FUNC\_FIFO\_CFG (44h)

Embedded functions batching configuration register (R/W)

## Table 276. EMB\_FUNC\_FIFO\_CFG register

<!-- image -->

| 0 (1)   | PEDO_ FIFO_EN   | 0 (1)   | 0 (1)   | 0 (1)   | 0 (1)   | 0 (1)   | 0 (1)   |
|---------|-----------------|---------|---------|---------|---------|---------|---------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 277. EMB\_FUNC\_FIFO\_CFG register description

| PEDO_FIFO_EN   | Enables FIFO batching of step counter values. Default value: 0   |
|----------------|------------------------------------------------------------------|

page 118/182

DS12814 - Rev 4

<!-- image -->

## 13.20 FSM\_ENABLE\_A (46h)

Enable FSM register (R/W)

## Table 278. FSM\_ENABLE\_A register

<!-- image -->

| FSM8_EN                                      | FSM7_EN                                                            | FSM6_EN                                                            | FSM5_EN                                                            | FSM4_EN                                                            | FSM3_EN                                                            | FSM2_EN                                                            | FSM1_EN                                                            |
|----------------------------------------------|--------------------------------------------------------------------|--------------------------------------------------------------------|--------------------------------------------------------------------|--------------------------------------------------------------------|--------------------------------------------------------------------|--------------------------------------------------------------------|--------------------------------------------------------------------|
| Table 279. FSM_ENABLE_A register description | Table 279. FSM_ENABLE_A register description                       | Table 279. FSM_ENABLE_A register description                       | Table 279. FSM_ENABLE_A register description                       | Table 279. FSM_ENABLE_A register description                       | Table 279. FSM_ENABLE_A register description                       | Table 279. FSM_ENABLE_A register description                       | Table 279. FSM_ENABLE_A register description                       |
| FSM8_EN                                      | Enables FSM8. Default value: 0 (0: FSM8 disabled; 1: FSM8 enabled) | Enables FSM8. Default value: 0 (0: FSM8 disabled; 1: FSM8 enabled) | Enables FSM8. Default value: 0 (0: FSM8 disabled; 1: FSM8 enabled) | Enables FSM8. Default value: 0 (0: FSM8 disabled; 1: FSM8 enabled) | Enables FSM8. Default value: 0 (0: FSM8 disabled; 1: FSM8 enabled) | Enables FSM8. Default value: 0 (0: FSM8 disabled; 1: FSM8 enabled) | Enables FSM8. Default value: 0 (0: FSM8 disabled; 1: FSM8 enabled) |
| FSM7_EN                                      | Enables FSM7. Default value: 0 (0: FSM7 disabled; 1: FSM7 enabled) | Enables FSM7. Default value: 0 (0: FSM7 disabled; 1: FSM7 enabled) | Enables FSM7. Default value: 0 (0: FSM7 disabled; 1: FSM7 enabled) | Enables FSM7. Default value: 0 (0: FSM7 disabled; 1: FSM7 enabled) | Enables FSM7. Default value: 0 (0: FSM7 disabled; 1: FSM7 enabled) | Enables FSM7. Default value: 0 (0: FSM7 disabled; 1: FSM7 enabled) | Enables FSM7. Default value: 0 (0: FSM7 disabled; 1: FSM7 enabled) |
| FSM6_EN                                      | Enables FSM6. Default value: 0 (0: FSM6 disabled; 1: FSM6 enabled) | Enables FSM6. Default value: 0 (0: FSM6 disabled; 1: FSM6 enabled) | Enables FSM6. Default value: 0 (0: FSM6 disabled; 1: FSM6 enabled) | Enables FSM6. Default value: 0 (0: FSM6 disabled; 1: FSM6 enabled) | Enables FSM6. Default value: 0 (0: FSM6 disabled; 1: FSM6 enabled) | Enables FSM6. Default value: 0 (0: FSM6 disabled; 1: FSM6 enabled) | Enables FSM6. Default value: 0 (0: FSM6 disabled; 1: FSM6 enabled) |
| FSM5_EN                                      | Enables FSM5. Default value: 0 (0: FSM5 disabled; 1: FSM5 enabled) | Enables FSM5. Default value: 0 (0: FSM5 disabled; 1: FSM5 enabled) | Enables FSM5. Default value: 0 (0: FSM5 disabled; 1: FSM5 enabled) | Enables FSM5. Default value: 0 (0: FSM5 disabled; 1: FSM5 enabled) | Enables FSM5. Default value: 0 (0: FSM5 disabled; 1: FSM5 enabled) | Enables FSM5. Default value: 0 (0: FSM5 disabled; 1: FSM5 enabled) | Enables FSM5. Default value: 0 (0: FSM5 disabled; 1: FSM5 enabled) |
| FSM4_EN                                      | Enables FSM4. Default value: 0 (0: FSM4 disabled; 1: FSM4 enabled) | Enables FSM4. Default value: 0 (0: FSM4 disabled; 1: FSM4 enabled) | Enables FSM4. Default value: 0 (0: FSM4 disabled; 1: FSM4 enabled) | Enables FSM4. Default value: 0 (0: FSM4 disabled; 1: FSM4 enabled) | Enables FSM4. Default value: 0 (0: FSM4 disabled; 1: FSM4 enabled) | Enables FSM4. Default value: 0 (0: FSM4 disabled; 1: FSM4 enabled) | Enables FSM4. Default value: 0 (0: FSM4 disabled; 1: FSM4 enabled) |
| FSM3_EN                                      | Enables FSM3. Default value: 0 (0: FSM3 disabled; 1: FSM3 enabled) | Enables FSM3. Default value: 0 (0: FSM3 disabled; 1: FSM3 enabled) | Enables FSM3. Default value: 0 (0: FSM3 disabled; 1: FSM3 enabled) | Enables FSM3. Default value: 0 (0: FSM3 disabled; 1: FSM3 enabled) | Enables FSM3. Default value: 0 (0: FSM3 disabled; 1: FSM3 enabled) | Enables FSM3. Default value: 0 (0: FSM3 disabled; 1: FSM3 enabled) | Enables FSM3. Default value: 0 (0: FSM3 disabled; 1: FSM3 enabled) |
| FSM2_EN                                      | Enables FSM2. Default value: 0 (0: FSM2 disabled; 1: FSM2 enabled) | Enables FSM2. Default value: 0 (0: FSM2 disabled; 1: FSM2 enabled) | Enables FSM2. Default value: 0 (0: FSM2 disabled; 1: FSM2 enabled) | Enables FSM2. Default value: 0 (0: FSM2 disabled; 1: FSM2 enabled) | Enables FSM2. Default value: 0 (0: FSM2 disabled; 1: FSM2 enabled) | Enables FSM2. Default value: 0 (0: FSM2 disabled; 1: FSM2 enabled) | Enables FSM2. Default value: 0 (0: FSM2 disabled; 1: FSM2 enabled) |
| FSM1_EN                                      | Enables FSM1. Default value: 0 (0: FSM1 disabled; 1: FSM1 enabled) | Enables FSM1. Default value: 0 (0: FSM1 disabled; 1: FSM1 enabled) | Enables FSM1. Default value: 0 (0: FSM1 disabled; 1: FSM1 enabled) | Enables FSM1. Default value: 0 (0: FSM1 disabled; 1: FSM1 enabled) | Enables FSM1. Default value: 0 (0: FSM1 disabled; 1: FSM1 enabled) | Enables FSM1. Default value: 0 (0: FSM1 disabled; 1: FSM1 enabled) | Enables FSM1. Default value: 0 (0: FSM1 disabled; 1: FSM1 enabled) |

## 13.21 FSM\_ENABLE\_B (47h)

Enable FSM register (R/W)

Table 280. FSM\_ENABLE\_B register

<!-- image -->

| FSM16_EN                                     | FSM15_EN                                                              | FSM14_EN                                                              | FSM13_EN                                                              | FSM12_EN                                                              | FSM11_EN                                                              | FSM10_EN                                                              | FSM9_EN                                                               |
|----------------------------------------------|-----------------------------------------------------------------------|-----------------------------------------------------------------------|-----------------------------------------------------------------------|-----------------------------------------------------------------------|-----------------------------------------------------------------------|-----------------------------------------------------------------------|-----------------------------------------------------------------------|
| Table 281. FSM_ENABLE_B register description | Table 281. FSM_ENABLE_B register description                          | Table 281. FSM_ENABLE_B register description                          | Table 281. FSM_ENABLE_B register description                          | Table 281. FSM_ENABLE_B register description                          | Table 281. FSM_ENABLE_B register description                          | Table 281. FSM_ENABLE_B register description                          | Table 281. FSM_ENABLE_B register description                          |
| FSM16_EN                                     | Enables FSM16. Default value: 0 (0: FSM16 disabled; 1: FSM16 enabled) | Enables FSM16. Default value: 0 (0: FSM16 disabled; 1: FSM16 enabled) | Enables FSM16. Default value: 0 (0: FSM16 disabled; 1: FSM16 enabled) | Enables FSM16. Default value: 0 (0: FSM16 disabled; 1: FSM16 enabled) | Enables FSM16. Default value: 0 (0: FSM16 disabled; 1: FSM16 enabled) | Enables FSM16. Default value: 0 (0: FSM16 disabled; 1: FSM16 enabled) | Enables FSM16. Default value: 0 (0: FSM16 disabled; 1: FSM16 enabled) |
| FSM15_EN                                     | Enables FSM15. Default value: 0 (0: FSM15 disabled; 1: FSM15 enabled) | Enables FSM15. Default value: 0 (0: FSM15 disabled; 1: FSM15 enabled) | Enables FSM15. Default value: 0 (0: FSM15 disabled; 1: FSM15 enabled) | Enables FSM15. Default value: 0 (0: FSM15 disabled; 1: FSM15 enabled) | Enables FSM15. Default value: 0 (0: FSM15 disabled; 1: FSM15 enabled) | Enables FSM15. Default value: 0 (0: FSM15 disabled; 1: FSM15 enabled) | Enables FSM15. Default value: 0 (0: FSM15 disabled; 1: FSM15 enabled) |
| FSM14_EN                                     | Enables FSM14. Default value: 0 (0: FSM14 disabled; 1: FSM14 enabled) | Enables FSM14. Default value: 0 (0: FSM14 disabled; 1: FSM14 enabled) | Enables FSM14. Default value: 0 (0: FSM14 disabled; 1: FSM14 enabled) | Enables FSM14. Default value: 0 (0: FSM14 disabled; 1: FSM14 enabled) | Enables FSM14. Default value: 0 (0: FSM14 disabled; 1: FSM14 enabled) | Enables FSM14. Default value: 0 (0: FSM14 disabled; 1: FSM14 enabled) | Enables FSM14. Default value: 0 (0: FSM14 disabled; 1: FSM14 enabled) |
| FSM13_EN                                     | Enables FSM13. Default value: 0 (0: FSM13 disabled; 1: FSM13 enabled) | Enables FSM13. Default value: 0 (0: FSM13 disabled; 1: FSM13 enabled) | Enables FSM13. Default value: 0 (0: FSM13 disabled; 1: FSM13 enabled) | Enables FSM13. Default value: 0 (0: FSM13 disabled; 1: FSM13 enabled) | Enables FSM13. Default value: 0 (0: FSM13 disabled; 1: FSM13 enabled) | Enables FSM13. Default value: 0 (0: FSM13 disabled; 1: FSM13 enabled) | Enables FSM13. Default value: 0 (0: FSM13 disabled; 1: FSM13 enabled) |
| FSM12_EN                                     | Enables FSM12. Default value: 0 (0: FSM12 disabled; 1: FSM12 enabled) | Enables FSM12. Default value: 0 (0: FSM12 disabled; 1: FSM12 enabled) | Enables FSM12. Default value: 0 (0: FSM12 disabled; 1: FSM12 enabled) | Enables FSM12. Default value: 0 (0: FSM12 disabled; 1: FSM12 enabled) | Enables FSM12. Default value: 0 (0: FSM12 disabled; 1: FSM12 enabled) | Enables FSM12. Default value: 0 (0: FSM12 disabled; 1: FSM12 enabled) | Enables FSM12. Default value: 0 (0: FSM12 disabled; 1: FSM12 enabled) |
| FSM11_EN                                     | Enables FSM11. Default value: 0 (0: FSM11 disabled; 1: FSM11 enabled) | Enables FSM11. Default value: 0 (0: FSM11 disabled; 1: FSM11 enabled) | Enables FSM11. Default value: 0 (0: FSM11 disabled; 1: FSM11 enabled) | Enables FSM11. Default value: 0 (0: FSM11 disabled; 1: FSM11 enabled) | Enables FSM11. Default value: 0 (0: FSM11 disabled; 1: FSM11 enabled) | Enables FSM11. Default value: 0 (0: FSM11 disabled; 1: FSM11 enabled) | Enables FSM11. Default value: 0 (0: FSM11 disabled; 1: FSM11 enabled) |
| FSM10_EN                                     | Enables FSM10. Default value: 0 (0: FSM10 disabled; 1: FSM10 enabled) | Enables FSM10. Default value: 0 (0: FSM10 disabled; 1: FSM10 enabled) | Enables FSM10. Default value: 0 (0: FSM10 disabled; 1: FSM10 enabled) | Enables FSM10. Default value: 0 (0: FSM10 disabled; 1: FSM10 enabled) | Enables FSM10. Default value: 0 (0: FSM10 disabled; 1: FSM10 enabled) | Enables FSM10. Default value: 0 (0: FSM10 disabled; 1: FSM10 enabled) | Enables FSM10. Default value: 0 (0: FSM10 disabled; 1: FSM10 enabled) |
| FSM9_EN                                      | Enables FSM9. Default value: 0 (0: FSM9 disabled; 1: FSM9 enabled)    | Enables FSM9. Default value: 0 (0: FSM9 disabled; 1: FSM9 enabled)    | Enables FSM9. Default value: 0 (0: FSM9 disabled; 1: FSM9 enabled)    | Enables FSM9. Default value: 0 (0: FSM9 disabled; 1: FSM9 enabled)    | Enables FSM9. Default value: 0 (0: FSM9 disabled; 1: FSM9 enabled)    | Enables FSM9. Default value: 0 (0: FSM9 disabled; 1: FSM9 enabled)    | Enables FSM9. Default value: 0 (0: FSM9 disabled; 1: FSM9 enabled)    |

page 119/182

<!-- image -->

## 13.22 FSM\_LONG\_COUNTER\_L (48h) and FSM\_LONG\_COUNTER\_H (49h)

FSM long counter status register (R/W)

The long counter value is an unsigned integer value (16-bit format); this value can be reset using the LC\_CLEAR bit in the FSM\_LONG\_COUNTER\_CLEAR (4Ah) register.

## Table 282. FSM\_LONG\_COUNTER\_L register

FSM\_LC\_5

FSM\_LC\_6

FSM\_LC\_4

FSM\_LC\_3

FSM\_LC\_2

## Table 283. FSM\_LONG\_COUNTER\_L register description

Long counter current value (LSbyte). Default value: 00000000

## Table 284. FSM\_LONG\_COUNTER\_H register

FSM\_LC\_14

FSM\_LC\_13

FSM\_LC\_12

FSM\_LC\_11

FSM\_LC\_10

## Table 285. FSM\_LONG\_COUNTER\_H register description

Long counter current value (MSbyte). Default value: 00000000

FSM\_LC\_7

FSM\_LC\_[7:0]

FSM\_LC\_15

FSM\_LC\_[15:8]

## 13.23 FSM\_LONG\_COUNTER\_CLEAR (4Ah)

FSM long counter reset register (R/W)

## Table 286. FSM\_LONG\_COUNTER\_CLEAR register

<!-- image -->

| 0 (1)   | 0 (1)   | 0 (1)   | 0 (1)   | 0 (1)   | 0 (1)   | FSM_LC_ CLEARED   | FSM_LC_ CLEAR   |
|---------|---------|---------|---------|---------|---------|-------------------|-----------------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 287. FSM\_LONG\_COUNTER\_CLEAR register description

This read-only bit is automatically set to 1 when the long counter reset is done. Default value: 0

Clear FSM long counter value. Default value: 0

DS12814 - Rev 4

FSM\_LC\_CLEARED

FSM\_LC\_CLEAR

FSM\_LC\_1

FSM\_LC\_9

FSM\_LC\_0

FSM\_LC\_8

page 120/182

<!-- image -->

## 13.24 FSM\_OUTS1 (4Ch)

FSM1 output register (R)

DS12814 - Rev 4

## Table 288. FSM\_OUTS1 register

| P_X   | N_X   | P_Y   | N_Y   | P_Z   | N_Z   | P_V   | N_V   |
|-------|-------|-------|-------|-------|-------|-------|-------|

## Table 289. FSM\_OUTS1 register description

| P_X   | FSM1 output: positive event detected on the X-axis. (0: event not detected; 1: event detected)   |
|-------|--------------------------------------------------------------------------------------------------|
| N_X   | FSM1 output: negative event detected on the X-axis. (0: event not detected; 1: event detected)   |
| P_Y   | FSM1 output: positive event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| N_Y   | FSM1 output: negative event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| P_Z   | FSM1 output: positive event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| N_Z   | FSM1 output: negative event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| P_V   | FSM1 output: positive event detected on the vector. (0: event not detected; 1: event detected)   |
| N_V   | FSM1 output: negative event detected on the vector. (0: event not detected; 1: event detected)   |

## 13.25 FSM\_OUTS2 (4Dh)

FSM2 output register (R)

## Table 290. FSM\_OUTS2 register

| P_X   | N_X   | P_Y   | N_Y   | P_Z   | N_Z   | P_V   | N_V   |
|-------|-------|-------|-------|-------|-------|-------|-------|

## Table 291. FSM\_OUTS2 register description

| P_X   | FSM2 output: positive event detected on the X-axis. (0: event not detected; 1: event detected)   |
|-------|--------------------------------------------------------------------------------------------------|
| N_X   | FSM2 output: negative event detected on the X-axis. (0: event not detected; 1: event detected)   |
| P_Y   | FSM2 output: positive event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| N_Y   | FSM2 output: negative event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| P_Z   | FSM2 output: positive event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| N_Z   | FSM2 output: negative event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| P_V   | FSM2 output: positive event detected on the vector. (0: event not detected; 1: event detected)   |
| N_V   | FSM2 output: negative event detected on the vector. (0: event not detected; 1: event detected)   |

<!-- image -->

## 13.26 FSM\_OUTS3 (4Eh)

FSM3 output register (R)

DS12814 - Rev 4

## Table 292. FSM\_OUTS3 register

| P_X   | N_X   | P_Y   | N_Y   | P_Z   | N_Z   | P_V   | N_V   |
|-------|-------|-------|-------|-------|-------|-------|-------|

## Table 293. FSM\_OUTS3 register description

| P_X   | FSM3 output: positive event detected on the X-axis. (0: event not detected; 1: event detected)   |
|-------|--------------------------------------------------------------------------------------------------|
| N_X   | FSM3 output: negative event detected on the X-axis. (0: event not detected; 1: event detected)   |
| P_Y   | FSM3 output: positive event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| N_Y   | FSM3 output: negative event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| P_Z   | FSM3 output: positive event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| N_Z   | FSM3 output: negative event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| P_V   | FSM3 output: positive event detected on the vector. (0: event not detected; 1: event detected)   |
| N_V   | FSM3 output: negative event detected on the vector. (0: event not detected; 1: event detected)   |

## 13.27 FSM\_OUTS4 (4Fh)

FSM4 output register (R)

## Table 294. FSM\_OUTS4 register

| P_X   | N_X   | P_Y   | N_Y   | P_Z   | N_Z   | P_V   | N_V   |
|-------|-------|-------|-------|-------|-------|-------|-------|

## Table 295. FSM\_OUTS4 register description

| P_X   | FSM4 output: positive event detected on the X-axis. (0: event not detected; 1: event detected)   |
|-------|--------------------------------------------------------------------------------------------------|
| N_X   | FSM4 output: negative event detected on the X-axis. (0: event not detected; 1: event detected)   |
| P_Y   | FSM4 output: positive event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| N_Y   | FSM4 output: negative event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| P_Z   | FSM4 output: positive event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| N_Z   | FSM4 output: negative event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| P_V   | FSM4 output: positive event detected on the vector. (0: event not detected; 1: event detected)   |
| N_V   | FSM4 output: negative event detected on the vector. (0: event not detected; 1: event detected)   |

page 122/182

<!-- image -->

## 13.28 FSM\_OUTS5 (50h)

FSM5 output register (R)

DS12814 - Rev 4

## Table 296. FSM\_OUTS5 register

| P_X   | N_X   | P_Y   | N_Y   | P_Z   | N_Z   | P_V   | N_V   |
|-------|-------|-------|-------|-------|-------|-------|-------|

## Table 297. FSM\_OUTS5 register description

| P_X   | FSM5 output: positive event detected on the X-axis. (0: event not detected; 1: event detected)   |
|-------|--------------------------------------------------------------------------------------------------|
| N_X   | FSM5 output: negative event detected on the X-axis. (0: event not detected; 1: event detected)   |
| P_Y   | FSM5 output: positive event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| N_Y   | FSM5 output: negative event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| P_Z   | FSM5 output: positive event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| N_Z   | FSM5 output: negative event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| P_V   | FSM5 output: positive event detected on the vector. (0: event not detected; 1: event detected)   |
| N_V   | FSM5 output: negative event detected on the vector. (0: event not detected; 1: event detected)   |

## 13.29 FSM\_OUTS6 (51h)

FSM6 output register (R)

## Table 298. FSM\_OUTS6 register

| P_X   | N_X   | P_Y   | N_Y   | P_Z   | N_Z   | P_V   | N_V   |
|-------|-------|-------|-------|-------|-------|-------|-------|

## Table 299. FSM\_OUTS6 register description

| P_X   | FSM6 output: positive event detected on the X-axis. (0: event not detected; 1: event detected)   |
|-------|--------------------------------------------------------------------------------------------------|
| N_X   | FSM6 output: negative event detected on the X-axis. (0: event not detected; 1: event detected)   |
| P_Y   | FSM6 output: positive event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| N_Y   | FSM6 output: negative event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| P_Z   | FSM6 output: positive event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| N_Z   | FSM6 output: negative event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| P_V   | FSM6 output: positive event detected on the vector. (0: event not detected; 1: event detected)   |
| N_V   | FSM6 output: negative event detected on the vector. (0: event not detected; 1: event detected)   |

<!-- image -->

## 13.30 FSM\_OUTS7 (52h)

FSM7 output register (R)

DS12814 - Rev 4

## Table 300. FSM\_OUTS7 register

| P_X   | N_X   | P_Y   | N_Y   | P_Z   | N_Z   | P_V   | N_V   |
|-------|-------|-------|-------|-------|-------|-------|-------|

## Table 301. FSM\_OUTS7 register description

| P_X   | FSM7 output: positive event detected on the X-axis. (0: event not detected; 1: event detected)   |
|-------|--------------------------------------------------------------------------------------------------|
| N_X   | FSM7 output: negative event detected on the X-axis. (0: event not detected; 1: event detected)   |
| P_Y   | FSM7 output: positive event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| N_Y   | FSM7 output: negative event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| P_Z   | FSM7 output: positive event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| N_Z   | FSM7 output: negative event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| P_V   | FSM7 output: positive event detected on the vector. (0: event not detected; 1: event detected)   |
| N_V   | FSM7 output: negative event detected on the vector. (0: event not detected; 1: event detected)   |

## 13.31 FSM\_OUTS8 (53h)

FSM8 output register (R)

## Table 302. FSM\_OUTS8 register

| P_X   | N_X   | P_Y   | N_Y   | P_Z   | N_Z   | P_V   | N_V   |
|-------|-------|-------|-------|-------|-------|-------|-------|

## Table 303. FSM\_OUTS8 register description

| P_X   | FSM8 output: positive event detected on the X-axis. (0: event not detected; 1: event detected)   |
|-------|--------------------------------------------------------------------------------------------------|
| N_X   | FSM8 output: negative event detected on the X-axis. (0: event not detected; 1: event detected)   |
| P_Y   | FSM8 output: positive event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| N_Y   | FSM8 output: negative event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| P_Z   | FSM8 output: positive event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| N_Z   | FSM8 output: negative event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| P_V   | FSM8 output: positive event detected on the vector. (0: event not detected; 1: event detected)   |
| N_V   | FSM8 output: negative event detected on the vector. (0: event not detected; 1: event detected)   |

page 124/182

<!-- image -->

## 13.32 FSM\_OUTS9 (54h)

FSM9 output register (R)

DS12814 - Rev 4

## Table 304. FSM\_OUTS9 register

| P_X   | N_X   | P_Y   | N_Y   | P_Z   | N_Z   | P_V   | N_V   |
|-------|-------|-------|-------|-------|-------|-------|-------|

## Table 305. FSM\_OUTS9 register description

| P_X   | FSM9 output: positive event detected on the X-axis. (0: event not detected; 1: event detected)                                            |
|-------|-------------------------------------------------------------------------------------------------------------------------------------------|
| N_X   | FSM9 output: negative event detected on the X-axis. (0: event not detected; 1: event detected)                                            |
| P_Y   | FSM9 output: positive event detected on the Y-axis. (0: event not detected; 1: event detected)                                            |
| N_Y   | FSM9 output: negative event detected on the Y-axis. (0: event not detected; 1: event detected)                                            |
| P_Z   | FSM9 output: positive event detected on the Z-axis. (0: event not detected; 1: event detected) (0: event not detected; 1: event detected) |
| N_Z   | FSM9 output: negative event detected on the Z-axis. (0: event not detected; 1: event detected)                                            |
| P_V   | FSM9 output: positive event detected on the vector. (0: event not detected; 1: event detected)                                            |
| N_V   | FSM9 output: negative event detected on the vector. (0: event not detected; 1: event detected)                                            |

## 13.33 FSM\_OUTS10 (55h)

FSM10 output register (R)

## Table 306. FSM\_OUTS10 register

<!-- image -->

| P_X   | N_X   | P_Y   | N_Y   | P_Z   | N_Z   | P_V   | N_V   |
|-------|-------|-------|-------|-------|-------|-------|-------|

## Table 307. FSM\_OUTS10 register description

| P_X   | FSM10 output: positive event detected on the X-axis. (0: event not detected; 1: event detected)   |
|-------|---------------------------------------------------------------------------------------------------|
| N_X   | FSM10 output: negative event detected on the X-axis. (0: event not detected; 1: event detected)   |
| P_Y   | FSM10 output: positive event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| N_Y   | FSM10 output: negative event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| P_Z   | FSM10 output: positive event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| N_Z   | FSM10 output: negative event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| P_V   | FSM10 output: positive event detected on the vector. (0: event not detected; 1: event detected)   |
| N_V   | FSM10 output: negative event detected on the vector. (0: event not detected; 1: event detected)   |

page 125/182

<!-- image -->

## 13.34 FSM\_OUTS11 (56h)

FSM11 output register (R)

DS12814 - Rev 4

## Table 308. FSM\_OUTS11 register

| P_X   | N_X   | P_Y   | N_Y   | P_Z   | N_Z   | P_V   | N_V   |
|-------|-------|-------|-------|-------|-------|-------|-------|

## Table 309. FSM\_OUTS11 register description

| P_X   | FSM11 output: positive event detected on the X-axis. (0: event not detected; 1: event detected)   |
|-------|---------------------------------------------------------------------------------------------------|
| N_X   | FSM11 output: negative event detected on the X-axis. (0: event not detected; 1: event detected)   |
| P_Y   | FSM11 output: positive event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| N_Y   | FSM11 output: negative event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| P_Z   | FSM11 output: positive event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| N_Z   | FSM11 output: negative event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| P_V   | FSM11 output: positive event detected on the vector. (0: event not detected; 1: event detected)   |
| N_V   | FSM11 output: negative event detected on the vector. (0: event not detected; 1: event detected)   |

## 13.35 FSM\_OUTS12 (57h)

FSM12 output register (R)

## Table 310. FSM\_OUTS12 register

| P_X   | N_X   | P_Y   | N_Y   | P_Z   | N_Z   | P_V   | N_V   |
|-------|-------|-------|-------|-------|-------|-------|-------|

## Table 311. FSM\_OUTS12 register description

| P_X   | FSM12 output: positive event detected on the X-axis. (0: event not detected; 1: event detected)   |
|-------|---------------------------------------------------------------------------------------------------|
| N_X   | FSM12 output: negative event detected on the X-axis. (0: event not detected; 1: event detected)   |
| P_Y   | FSM12 output: positive event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| N_Y   | FSM12 output: negative event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| P_Z   | FSM12 output: positive event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| N_Z   | FSM12 output: negative event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| P_V   | FSM12 output: positive event detected on the vector. (0: event not detected; 1: event detected)   |
| N_V   | FSM12 output: negative event detected on the vector. (0: event not detected; 1: event detected)   |

page 126/182

<!-- image -->

## 13.36 FSM\_OUTS13 (58h)

FSM13 output register (R)

DS12814 - Rev 4

## Table 312. FSM\_OUTS13 register

| P_X   | N_X   | P_Y   | N_Y   | P_Z   | N_Z   | P_V   | N_V   |
|-------|-------|-------|-------|-------|-------|-------|-------|

## Table 313. FSM\_OUTS13 register description

| P_X   | FSM13 output: positive event detected on the X-axis. (0: event not detected; 1: event detected)   |
|-------|---------------------------------------------------------------------------------------------------|
| N_X   | FSM13 output: negative event detected on the X-axis. (0: event not detected; 1: event detected)   |
| P_Y   | FSM13 output: positive event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| N_Y   | FSM13 output: negative event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| P_Z   | FSM13 output: positive event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| N_Z   | FSM13 output: negative event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| P_V   | FSM13 output: positive event detected on the vector. (0: event not detected; 1: event detected)   |
| N_V   | FSM13 output: negative event detected on the vector. (0: event not detected; 1: event detected)   |

## 13.37 FSM\_OUTS14 (59h)

FSM14 output register (R)

## Table 314. FSM\_OUTS14 register

| P_X   | N_X   | P_Y   | N_Y   | P_Z   | N_Z   | P_V   | N_V   |
|-------|-------|-------|-------|-------|-------|-------|-------|

## Table 315. FSM\_OUTS14 register description

| P_X   | FSM14 output: positive event detected on the X-axis. (0: event not detected; 1: event detected)   |
|-------|---------------------------------------------------------------------------------------------------|
| N_X   | FSM14 output: negative event detected on the X-axis. (0: event not detected; 1: event detected)   |
| P_Y   | FSM14 output: positive event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| N_Y   | FSM14 output: negative event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| P_Z   | FSM14 output: positive event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| N_Z   | FSM14 output: negative event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| P_V   | FSM14 output: positive event detected on the vector. (0: event not detected; 1: event detected)   |
| N_V   | FSM14 output: negative event detected on the vector. (0: event not detected; 1: event detected)   |

page 127/182

<!-- image -->

## 13.38 FSM\_OUTS15 (5Ah)

FSM15 output register (R)

DS12814 - Rev 4

## Table 316. FSM\_OUTS15 register

| P_X   | N_X   | P_Y   | N_Y   | P_Z   | N_Z   | P_V   | N_V   |
|-------|-------|-------|-------|-------|-------|-------|-------|

Table 317. FSM\_OUTS15 register description

| P_X   | FSM15 output: positive event detected on the X-axis. (0: event not detected; 1: event detected)   |
|-------|---------------------------------------------------------------------------------------------------|
| N_X   | FSM15 output: negative event detected on the X-axis. (0: event not detected; 1: event detected)   |
| P_Y   | FSM15 output: positive event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| N_Y   | FSM15 output: negative event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| P_Z   | FSM15 output: positive event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| N_Z   | FSM15 output: negative event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| P_V   | FSM15 output: positive event detected on the vector. (0: event not detected; 1: event detected)   |
| N_V   | FSM15 output: negative event detected on the vector. (0: event not detected; 1: event detected)   |

## 13.39 FSM\_OUTS16 (5Bh)

FSM16 output register (R)

## Table 318. FSM\_OUTS16 register

| P_X   | N_X   | P_Y   | N_Y   | P_Z   | N_Z   | P_V   | N_V   |
|-------|-------|-------|-------|-------|-------|-------|-------|

## Table 319. FSM\_OUTS16 register description

| P_X   | FSM16 output: positive event detected on the X-axis. (0: event not detected; 1: event detected)   |
|-------|---------------------------------------------------------------------------------------------------|
| N_X   | FSM16 output: negative event detected on the X-axis. (0: event not detected; 1: event detected)   |
| P_Y   | FSM16 output: positive event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| N_Y   | FSM16 output: negative event detected on the Y-axis. (0: event not detected; 1: event detected)   |
| P_Z   | FSM16 output: positive event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| N_Z   | FSM16 output: negative event detected on the Z-axis. (0: event not detected; 1: event detected)   |
| P_V   | FSM16 output: positive event detected on the vector. (0: event not detected; 1: event detected)   |
| N_V   | FSM16 output: negative event detected on the vector. (0: event not detected; 1: event detected)   |

<!-- image -->

## 13.40 EMB\_FUNC\_ODR\_CFG\_B (5Fh)

Finite state machine output data rate configuration register (R/W)

## Table 320. EMB\_FUNC\_ODR\_CFG\_B register

<!-- image -->

1. This bit must be set to 0 for the correct operation of the device.
2. This bit must be set to 1 for the correct operation of the device.

## Table 321. EMB\_FUNC\_ODR\_CFG\_B register description

<!-- image -->

## 13.41 EMB\_FUNC\_ODR\_CFG\_C (60h)

Machine learning core output data rate configuration register (R/W)

## Table 322. EMB\_FUNC\_ODR\_CFG\_C register

<!-- image -->

1. This bit must be set to 0 for the correct operation of the device.
2. This bit must be set to 1 for the correct operation of the device.

## Table 323. EMB\_FUNC\_ODR\_CFG\_C register description

| MLC_ODR[1:0]   | Machine learning core ODR configuration: (00: 12.5 Hz; 01: 26 Hz (default);   |
|----------------|-------------------------------------------------------------------------------|

page 129/182

DS12814 - Rev 4

<!-- image -->

## 13.42 STEP\_COUNTER\_L (62h) and STEP\_COUNTER\_H (63h)

Step counter output register (R)

DS12814 - Rev 4

STEP\_15

STEP\_14

## Table 324. STEP\_COUNTER\_L register

| STEP_7   | STEP_6   | STEP_5   | STEP_4   | STEP_3   | STEP_2   | STEP_1   | STEP_0   |
|----------|----------|----------|----------|----------|----------|----------|----------|

## Table 325. STEP\_COUNTER\_L register description

<!-- image -->

## Table 326. STEP\_COUNTER\_H register

STEP\_13

STEP\_12

STEP\_11

STEP\_10

## Table 327. STEP\_COUNTER\_H register description

STEP\_[15:8]

Step counter output (MSbyte)

## 13.43 EMB\_FUNC\_SRC (64h)

Embedded function source register (R/W)

## Table 328. EMB\_FUNC\_SRC register

<!-- image -->

| PEDO_ RST_STEP   | 0 (1)   | STEP_ DETECTED   | STEP_COUNT _DELTA_IA   | STEP_ OVERFLOW   | STEPCOUNTER _BIT_SET   | 0 (1)   | 0 (1)   |
|------------------|---------|------------------|------------------------|------------------|------------------------|---------|---------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 329. EMB\_FUNC\_SRC register description

| PEDO_RST_STEP       | Resets pedometer step counter. Read/write bit. (0: disabled; 1: enabled)                                                                                                                                                           |
|---------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| STEP_DETECTED       | Step detector event detection status. Read-only bit. (0: step detection event not detected; 1: step detection event detected)                                                                                                      |
| STEP_COUNT_DELTA_IA | Pedometer step recognition on delta time status. Read-only bit. (0: no step recognized during delta time; 1: at least one step recognized during delta time)                                                                       |
| STEP_OVERFLOW       | Step counter overflow status. Read-only bit. (0: step counter value < 2 16 ; 1: step counter value reached 2 16 )                                                                                                                  |
| STEPCOUNTER_BIT_SET | This bit is equal to 1 when the step count is increased. If a timer period is programmed in PEDO_SC_DELTAT_L (D0h) and PEDO_SC_DELTAT_H (D1h) embedded advanced features (page 1) registers, this bit is kept to 0. Read-only bit. |

page 130/182

STEP\_9

STEP\_8

<!-- image -->

## 13.44 EMB\_FUNC\_INIT\_A (66h)

Embedded functions initialization register (R/W)

## Table 330. EMB\_FUNC\_INIT\_A register

<!-- image -->

| 0 (1)   | 0 (1)   | SIG_MOT _INIT   | TILT_INIT   | STEP_DET _INIT   | 0 (1)   | 0 (1)   | 0 (1)   |
|---------|---------|-----------------|-------------|------------------|---------|---------|---------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 331. EMB\_FUNC\_INIT\_A register description

| SIG_MOT_INIT   | Significant motion detection algorithm initialization request. Default value: 0    |
|----------------|------------------------------------------------------------------------------------|
| TILT_INIT      | Tilt algorithm initialization request. Default value: 0                            |
| STEP_DET_INIT  | Pedometer step counter/detector algorithm initialization request. Default value: 0 |

## 13.45 EMB\_FUNC\_INIT\_B (67h)

Embedded functions initialization register (R/W)

## Table 332. EMB\_FUNC\_INIT\_B register

<!-- image -->

1. This bit must be set to 0 for the correct operation of the device.

## Table 333. EMB\_FUNC\_INIT\_B register description

| MLC_INIT        | Machine learning core initialization request. Default value: 0    |
|-----------------|-------------------------------------------------------------------|
| FIFO_COMPR_INIT | FIFO compression feature initialization request. Default value: 0 |
| FSM_INIT        | FSM initialization request. Default value: 0                      |

## 13.46 MLC0\_SRC (70h)

Machine learning core source register (R)

## Table 334. MLC0\_SRC register

| MLC0_ SRC_7   | MLC0_ SRC_6   | MLC0_ SRC_5   | MLC0_ SRC_4   | MLC0_ SRC_3   | MLC0_ SRC_2   | MLC0_ SRC_1   | MLC0_ SRC_0   |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|

## Table 335. MLC0\_SRC register description

| MLC0_SRC_[7:0]   | Output value of MLC0 decision tree   |
|------------------|--------------------------------------|

page 131/182

<!-- image -->

## 13.47 MLC1\_SRC (71h)

Machine learning core source register (R)

## Table 336. MLC1\_SRC register

| MLC1_ SRC_7   | MLC1_ SRC_6   | MLC1_ SRC_5   | MLC1_ SRC_4   | MLC1_ SRC_3   | MLCS1_ SRC_2   | MLC1_ SRC_1   | MLC1_ SRC_0   |
|---------------|---------------|---------------|---------------|---------------|----------------|---------------|---------------|

## Table 337. MLC1\_SRC register description

| MLC1_SRC_[7:0]   | Output value of MLC1 decision tree   |
|------------------|--------------------------------------|

## 13.48 MLC2\_SRC (72h)

Machine learning core source register (R)

## Table 338. MLC2\_SRC register

| MLC2_ SRC_7   | MLC2_ SRC_6   | MLC2_ SRC_5   | MLC2_ SRC_4   | MLC2_ SRC_3   | MLC2_ SRC_2   | MLC2_ SRC_1   | MLC2_ SRC_0   |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|

## Table 339. MLC2\_SRC register description

| MLC2_SRC_[7:0]   | Output value of MLC2 decision tree   |
|------------------|--------------------------------------|

## 13.49 MLC3\_SRC (73h)

Machine learning core source register (R)

## Table 340. MLC3\_SRC register

| MLC3_ SRC_7   | MLC3_ SRC_6   | MLC3_ SRC_5   | MLC3_ SRC_4   | MLC3_ SRC_3   | MLC3_ SRC_2   | MLC3_ SRC_1   | MLC3_ SRC_0   |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|

## Table 341. MLC3\_SRC register description

| MLC3_SRC_[7:0]   | Output value of MLC3 decision tree   |
|------------------|--------------------------------------|

<!-- image -->

## 13.50 MLC4\_SRC (74h)

Machine learning core source register (R)

## Table 342. MLC4\_SRC register

| MLC4_ SRC_7   | MLC4_ SRC_6   | MLC4_ SRC_5   | MLC4_ SRC_4   | MLC4_ SRC_3   | MLC4_ SRC_2   | MLC4_ SRC_1   | MLC4_ SRC_0   |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|

## Table 343. MLC4\_SRC register description

Output value of MLC4 decision tree

MLC4\_SRC\_[7:0]

## 13.51 MLC5\_SRC (75h)

Machine learning core source register (R)

## Table 344. MLC5\_SRC register

| MLC5_ SRC_7   | MLC5_ SRC_6   | MLC5_ SRC_5   | MLC5_ SRC_4   | MLC5_ SRC_3   | MLC5_ SRC_2   | MLC5_ SRC_1   | MLC5_ SRC_0   |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|

## Table 345. MLC5\_SRC register description

| MLC5_SRC_[7:0]   | Output value of MLC5 decision tree   |
|------------------|--------------------------------------|

## 13.52 MLC6\_SRC (76h)

Machine learning core source register (R)

## Table 346. MLC6\_SRC register

| MLC6_ SRC_7   | MLC6_ SRC_6   | MLC6_ SRC_5   | MLC6_ SRC_4   | MLC6_ SRC_3   | MLC6_ SRC_2   | MLC6_ SRC_1   | MLC6_ SRC_0   |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|

## Table 347. MLC6\_SRC register description

| MLC6_SRC_[7:0]   | Output value of MLC6 decision tree   |
|------------------|--------------------------------------|

## 13.53 MLC7\_SRC (77h)

Machine learning core source register (R)

## Table 348. MLC7\_SRC register

| MLC7_ SRC_7   | MLC7_ SRC_6   | MLC7_ SRC_5   | MLC7_ SRC_4   | MLC7_ SRC_3   | MLC7_ SRC_2   | MLC7_ SRC_1   | MLC7_ SRC_0   |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|

## Table 349. MLC7\_SRC register description

| MLC7_SRC_[7:0]   | Output value of MLC7 decision tree   |
|------------------|--------------------------------------|

<!-- image -->

## 14 Embedded advanced features pages

The table given below provides a list of the registers for the embedded advanced features page 0. These registers are accessible when PAGE\_SEL[3:0] are set to 0000 in PAGE\_SEL (02h).

Table 350. Register address map - embedded advanced features page 0

| Name              | Type   | Register address   | Register address   | Default   | Comment   |
|-------------------|--------|--------------------|--------------------|-----------|-----------|
|                   |        | Hex                | Binary             |           |           |
| MAG_SENSITIVITY_L | R/W    | BA                 | 10111010           | 00100100  |           |
| MAG_SENSITIVITY_H | R/W    | BB                 | 10111011           | 00010110  |           |
| MAG_OFFX_L        | R/W    | C0                 | 11000000           | 00000000  |           |
| MAG_OFFX_H        | R/W    | C1                 | 11000001           | 00000000  |           |
| MAG_OFFY_L        | R/W    | C2                 | 11000010           | 00000000  |           |
| MAG_OFFY_H        | R/W    | C3                 | 11000011           | 00000000  |           |
| MAG_OFFZ_L        | R/W    | C4                 | 11000100           | 00000000  |           |
| MAG_OFFZ_H        | R/W    | C5                 | 11000101           | 00000000  |           |
| MAG_SI_XX_L       | R/W    | C6                 | 11000110           | 00000000  |           |
| MAG_SI_XX_H       | R/W    | C7                 | 11000111           | 00111100  |           |
| MAG_SI_XY_L       | R/W    | C8                 | 11001000           | 00000000  |           |
| MAG_SI_XY_H       | R/W    | C9                 | 11001001           | 00000000  |           |
| MAG_SI_XZ_L       | R/W    | CA                 | 11001010           | 00000000  |           |
| MAG_SI_XZ_H       | R/W    | CB                 | 11001011           | 00000000  |           |
| MAG_SI_YY_L       | R/W    | CC                 | 11001100           | 00000000  |           |
| MAG_SI_YY_H       | R/W    | CD                 | 11001101           | 00111100  |           |
| MAG_SI_YZ_L       | R/W    | CE                 | 11001110           | 00000000  |           |
| MAG_SI_YZ_H       | R/W    | CF                 | 11001111           | 00000000  |           |
| MAG_SI_ZZ_L       | R/W    | D0                 | 11010000           | 00000000  |           |
| MAG_SI_ZZ_H       | R/W    | D1                 | 11010001           | 00111100  |           |
| MAG_CFG_A         | R/W    | D4                 | 11010100           | 00000101  |           |
| MAG_CFG_B         | R/W    | D5                 | 11010101           | 00000010  |           |

page 134/182

DS12814 - Rev 4

<!-- image -->

## Note:

DS12814 - Rev 4

The following table provides a list of the registers for the embedded advanced features page 1. These registers are accessible when PAGE\_SEL[3:0] are set to 0001 in PAGE\_SEL (02h).

Table 351. Register address map - embedded advanced features page 1

| Name                  | Type   | Register address   | Register address   | Default   | Comment   |
|-----------------------|--------|--------------------|--------------------|-----------|-----------|
|                       |        | Hex                | Binary             |           |           |
| FSM_LC_TIMEOUT_L      | R/W    | 7A                 | 01111010           | 00000000  |           |
| FSM_LC_TIMEOUT_H      | R/W    | 7B                 | 01111011           | 00000000  |           |
| FSM_PROGRAMS          | R/W    | 7C                 | 01111100           | 00000000  |           |
| FSM_START_ADD_L       | R/W    | 7E                 | 01111110           | 00000000  |           |
| FSM_START_ADD_H       | R/W    | 7F                 | 01111111           | 00000000  |           |
| PEDO_CMD_REG          | R/W    | 83                 | 10000011           | 00000000  |           |
| PEDO_DEB_STEPS_CONF   | R/W    | 84                 | 10000100           | 00001010  |           |
| PEDO_SC_DELTAT_L      | R/W    | D0                 | 11010000           | 00000000  |           |
| PEDO_SC_DELTAT_H      | R/W    | D1                 | 11010001           | 00000000  |           |
| MLC_MAG_SENSITIVITY_L | R/W    | E8                 | 11101000           | 0000000   |           |
| MLC_MAG_SENSITIVITY_H | R/W    | E9                 | 11101001           | 00111100  |           |

Reserved registers must not be changed. Writing to those registers may cause permanent damage to the device. The content of the registers that are loaded at boot should not be changed. They contain the factory calibration values. Their content is automatically restored when the device is powered up.

Write procedure example: write value 06h register at address 84h (PEDO\_DEB\_STEPS\_CONF) in page 1

1. Write bit FUNC\_CFG\_EN = 1 in FUNC\_CFG\_ACCESS (01h)
2. Write bit PAGE\_WRITE = 1 in PAGE\_RW (17h) register
3. Write 0001 in PAGE\_SEL[3:0] field of register PAGE\_SEL (02h)
4. Write 84h in PAGE\_ADDR register (08h)
5. Write 06h in PAGE\_DATA register (09h)
6. Write bit PAGE\_WRITE = 0 in PAGE\_RW (17h) register
7. Write bit FUNC\_CFG\_EN = 0 in FUNC\_CFG\_ACCESS (01h)
8. // Enable access to embedded functions registers
9. // Select write operation mode
10. // Select page 1
11. // Set address
12. // Set value to be written
13. // Write operation disabled
14. // Disable access to embedded functions registers

## Read procedure example : read value of register at address 84h (PEDO\_DEB\_STEPS\_CONF) in page 1

1. Write bit FUNC\_CFG\_EN = 1 in FUNC\_CFG\_ACCESS (01h)
2. Write bit PAGE\_READ = 1 in PAGE\_RW (17h) register
3. Write 0001 in PAGE\_SEL[3:0] field of register PAGE\_SEL (02h)
4. Write 84h in PAGE\_ADDR register (08h)
5. Read value of PAGE\_DATA register (09h)
6. Write bit PAGE\_READ = 0 in PAGE\_RW (17h) register
7. Write bit FUNC\_CFG\_EN = 0 in FUNC\_CFG\_ACCESS (01h)
8. // Enable access to embedded functions registers
9. // Select read operation mode
10. // Select page 1
11. // Set address
12. // Get register value
13. // Read operation disabled
14. // Disable access to embedded functions registers

Steps 1 and 2 of both procedures are intended to be performed at the beginning of the procedure. Steps 6 and 7 of both procedures are intended to be performed at the end of the procedure. If the procedure involves multiple operations, only steps 3, 4 and 5 must be repeated for each operation. If, in particular, the multiple operations involve consecutive registers, only step 5 can be performed.

page 135/182

<!-- image -->

## 15 Embedded advanced features register description

## 15.1 Page 0 - embedded advanced features registers

## 15.1.1 MAG\_SENSITIVITY\_L (BAh) and MAG\_SENSITIVITY\_H (BBh)

External magnetometer sensitivity value register for the finite state machine (R/W)

This register corresponds to the LSB-to-gauss conversion value of the external magnetometer sensor. The register value is expressed in half-precision floating-point format: SEEEEEFFFFFFFFFF (S: 1 sign bit; E: 5 exponent bits; F: 10 fraction bits).

The default value of MAG\_SENS[15:0] is 0x1624, corresponding to 0.0015 gauss/LSB.

Table 352. MAG\_SENSITIVITY\_L register

| MAG_ SENS_7   | MAG_ SENS_6   | MAG_ SENS_5   | MAG_ SENS_4   | MAG_ SENS_3   | MAG_ SENS_2   | MAG_ SENS_1   | MAG_ SENS_0   |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|

## Table 353. MAG\_SENSITIVITY\_L register description

| MAG_SENS_[7:0]   | External magnetometer sensitivity (LSbyte). Default value: 00100100   |
|------------------|-----------------------------------------------------------------------|

## Table 354. MAG\_SENSITIVITY\_H register

| MAG_ SENS_15   | MAG_ SENS_14   | MAG_ SENS_13   | MAG_ SENS_12   | MAG_ SENS_11   | MAG_ SENS_10   | MAG_ SENS_9   | MAG_ SENS_8   |
|----------------|----------------|----------------|----------------|----------------|----------------|---------------|---------------|

## Table 355. MAG\_SENSITIVITY\_H register description

| MAG_SENS_[15:8]   | External magnetometer sensitivity (MSbyte). Default value: 00010110   |
|-------------------|-----------------------------------------------------------------------|

DS12814 - Rev 4

<!-- image -->

## 15.1.2 MAG\_OFFX\_L (C0h) and MAG\_OFFX\_H (C1h)

Offset for X-axis hard-iron compensation register (R/W)

The value is expressed in half-precision floating-point format: SEEEEEFFFFFFFFFF

(S: 1 sign bit; E: 5 exponent bits; F: 10 fraction bits).

## Table 356. MAG\_OFFX\_L register

| MAG_   | MAG_   | MAG_   | MAG_   | MAG_   | MAG_   | MAG_   | MAG_   |
|--------|--------|--------|--------|--------|--------|--------|--------|
| OFFX_7 | OFFX_6 | OFFX_5 | OFFX_4 | OFFX_3 | OFFX_2 | OFFX_1 | OFFX_0 |

## Table 357. MAG\_OFFX\_L register description

| MAG_OFFX_[7:0]   | Offset for X-axis hard-iron compensation (LSbyte). Default value: 00000000   |
|------------------|------------------------------------------------------------------------------|

## Table 358. MAG\_OFFX\_H register

| MAG_ OFFX_15   | MAG_ OFFX_14   | MAG_ OFFX_13   | MAG_ OFFX_12   | MAG_ OFFX_11   | MAG_ OFFX_10   | MAG_ OFFX_9   | MAG_ OFFX_8   |
|----------------|----------------|----------------|----------------|----------------|----------------|---------------|---------------|

## Table 359. MAG\_OFFX\_H register description

| MAG_OFFX_[15:8]   | Offset for X-axis hard-iron compensation (MSbyte). Default value: 00000000   |
|-------------------|------------------------------------------------------------------------------|

## 15.1.3 MAG\_OFFY\_L (C2h) and MAG\_OFFY\_H (C3h)

Offset for Y-axis hard-iron compensation register (R/W)

The value is expressed in half-precision floating-point format: SEEEEEFFFFFFFFFF (S: 1 sign bit; E: 5 exponent bits; F: 10 fraction bits).

## Table 360. MAG\_OFFY\_L register

| MAG_ OFFY_7   | MAG_ OFFY_6   | MAG_ OFFY_5   | MAG_ OFFY_4   | MAG_ OFFY_3   | MAG_ OFFY_2   | MAG_ OFFY_1   | MAG_ OFFY_0   |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|

## Table 361. MAG\_OFFY\_L register description

| MAG_OFFY_[7:0]   | Offset for Y-axis hard-iron compensation (LSbyte). Default value: 00000000   |
|------------------|------------------------------------------------------------------------------|

## Table 362. MAG\_OFFY\_H register

| MAG_    | MAG_    | MAG_    | MAG_    | MAG_    | MAG_    | MAG_   | MAG_ OFFY_8   |
|---------|---------|---------|---------|---------|---------|--------|---------------|
| OFFY_15 | OFFY_14 | OFFY_13 | OFFY_12 | OFFY_11 | OFFY_10 | OFFY_9 |               |

## Table 363. MAG\_OFFY\_H register description

| MAG_OFFY_[15:8]   | Offset for Y-axis hard-iron compensation (MSbyte). Default value: 00000000   |
|-------------------|------------------------------------------------------------------------------|

<!-- image -->

## 15.1.4 MAG\_OFFZ\_L (C4h) and MAG\_OFFZ\_H (C5h)

Offset for Z-axis hard-iron compensation register (R/W)

The value is expressed in half-precision floating-point format: SEEEEEFFFFFFFFFF (S: 1 sign bit; E: 5 exponent bits; F: 10 fraction bits).

## Table 364. MAG\_OFFZ\_L register

| MAG_   | MAG_   | MAG_   | MAG_   | MAG_   | MAG_   | MAG_   | MAG_   |
|--------|--------|--------|--------|--------|--------|--------|--------|
| OFFZ_7 | OFFZ_6 | OFFZ_5 | OFFZ_4 | OFFZ_3 | OFFZ_2 | OFFZ_1 | OFFZ_0 |

## Table 365. MAG\_OFFZ\_L register description

| MAG_OFFZ_[7:0]   | Offset for Z-axis hard-iron compensation (LSbyte). Default value: 00000000   |
|------------------|------------------------------------------------------------------------------|

## Table 366. MAG\_OFFZ\_H register

| MAG_ OFFZ_15   | MAG_ OFFZ_14   | MAG_ OFFZ_13   | MAG_ OFFZ_12   | MAG_ OFFZ_11   | MAG_ OFFZ_10   | MAG_ OFFZ_9   | MAG_ OFFZ_8   |
|----------------|----------------|----------------|----------------|----------------|----------------|---------------|---------------|

## Table 367. MAG\_OFFZ\_H register description

| MAG_OFFZ_[15:8]   | Offset for Z-axis hard-iron compensation (MSbyte). Default value: 00000000   |
|-------------------|------------------------------------------------------------------------------|

## 15.1.5 MAG\_SI\_XX\_L (C6h) and MAG\_SI\_XX\_H (C7h)

Soft-iron (3x3 symmetric) matrix correction register (R/W)

The value is expressed in half-precision floating-point format: SEEEEEFFFFFFFFFF (S: 1 sign bit; E: 5 exponent bits; F: 10 fraction bits).

## Table 368. MAG\_SI\_XX\_L register

| MAG_SI_ XX_7   | MAG_SI_ XX_6   | MAG_SI_ XX_5   | MAG_SI_ XX_4   | MAG_SI_ XX_3   | MAG_SI_ XX_2   | MAG_SI_ XX_1   | MAG_SI_ XX_0   |
|----------------|----------------|----------------|----------------|----------------|----------------|----------------|----------------|

## Table 369. MAG\_SI\_XX\_L register description

| MAG_SI_XX_[7:0]   | Soft-iron correction row1 col1 coefficient (LSbyte). Default value: 00000000   |
|-------------------|--------------------------------------------------------------------------------|

## Table 370. MAG\_SI\_XX\_H register

| MAG_SI_ XX_15   | MAG_SI_ XX_14   | MAG_SI_ XX_13   | MAG_SI_ XX_12   | MAG_SI_ XX_11   | MAG_SI_ XX_10   | MAG_SI_ XX_9   | MAG_SI_ XX_8   |
|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|----------------|----------------|

## Table 371. MAG\_SI\_XX\_H register description

| MAG_SI_XX_[15:8]   | Soft-iron correction row1 col1 coefficient (MSbyte). Default value: 00111100   |
|--------------------|--------------------------------------------------------------------------------|

<!-- image -->

## 15.1.6 MAG\_SI\_XY\_L (C8h) and MAG\_SI\_XY\_H (C9h)

Soft-iron (3x3 symmetric) matrix correction register (R/W)

The value is expressed in half-precision floating-point format: SEEEEEFFFFFFFFFF (S: 1 sign bit; E: 5 exponent bits; F: 10 fraction bits).

## Table 372. MAG\_SI\_XY\_L register

| MAG_SI_ XY_7   | MAG_SI_ XY_6   | MAG_SI_ XY_5   | MAG_SI_ XY_4   | MAG_SI_ XY_3   | MAG_SI_ XY_2   | MAG_SI_ XY_1   | MAG_SI_ XY_0   |
|----------------|----------------|----------------|----------------|----------------|----------------|----------------|----------------|

## Table 373. MAG\_SI\_XY\_L register description

| MAG_SI_XY_[7:0]   | Soft-iron correction row1 col2 (and row2 col1) coefficient (LSbyte). Default value: 00000000   |
|-------------------|------------------------------------------------------------------------------------------------|

## Table 374. MAG\_SI\_XY\_H register

| MAG_SI_ XY_15   | MAG_SI_ XY_14   | MAG_SI_ XY_13   | MAG_SI_ XY_12   | MAG_SI_ XY_11   | MAG_SI_ XY_10   | MAG_SI_ XY_9   | MAG_SI_ XY_8   |
|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|----------------|----------------|

## Table 375. MAG\_SI\_XY\_H register description

MAG\_SI\_XY\_[15:8]

Soft-iron correction row1 col2 (and row2 col1) coefficient (MSbyte). Default value: 00000000

## 15.1.7 MAG\_SI\_XZ\_L (CAh) and MAG\_SI\_XZ\_H (CBh)

Soft-iron (3x3 symmetric) matrix correction register (R/W)

The value is expressed in half-precision floating-point format: SEEEEEFFFFFFFFFF (S: 1 sign bit; E: 5 exponent bits; F: 10 fraction bits).

## Table 376. MAG\_SI\_XZ\_L register

| MAG_SI_ XZ_7   | MAG_SI_ XZ_6   | MAG_SI_ XZ_5   | MAG_SI_ XZ_4   | MAG_SI_ XZ_3   | MAG_SI_ XZ_2   | MAG_SI_ XZ_1   | MAG_SI_ XZ_0   |
|----------------|----------------|----------------|----------------|----------------|----------------|----------------|----------------|

## Table 377. MAG\_SI\_XZ\_L register description

| MAG_SI_XZ_[7:0]   | Soft-iron correction row1 col3 (and row3 col1) coefficient (LSbyte). Default value: 00000000   |
|-------------------|------------------------------------------------------------------------------------------------|

## Table 378. MAG\_SI\_XZ\_H register

| MAG_SI_ XZ_15   | MAG_SI_ XZ_14   | MAG_SI_ XZ_13   | MAG_SI_ XZ_12   | MAG_SI_ XZ_11   | MAG_SI_ XZ_10   | MAG_SI_ XZ_9   | MAG_SI_ XZ_8   |
|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|----------------|----------------|

## Table 379. MAG\_SI\_XZ\_H register description

| MAG_SI_XZ_[15:8]   | Soft-iron correction row1 col3 (and row3 col1) coefficient (MSbyte). Default value: 00000000   |
|--------------------|------------------------------------------------------------------------------------------------|

<!-- image -->

## 15.1.8 MAG\_SI\_YY\_L (CCh) and MAG\_SI\_YY\_H (CDh)

Soft-iron (3x3 symmetric) matrix correction register (R/W)

The value is expressed in half-precision floating-point format: SEEEEEFFFFFFFFFF (S: 1 sign bit; E: 5 exponent bits; F: 10 fraction bits).

## Table 380. MAG\_SI\_YY\_L register

| MAG_SI_ YY_7   | MAG_SI_ YY_6   | MAG_SI_ YY_5   | MAG_SI_ YY_4   | MAG_SI_ YY_3   | MAG_SI_ YY_2   | MAG_SI_ YY_1   | MAG_SI_ YY_0   |
|----------------|----------------|----------------|----------------|----------------|----------------|----------------|----------------|

## Table 381. MAG\_SI\_YY\_L register description

| MAG_SI_YY_[7:0]   | Soft-iron correction row2 col2 coefficient (LSbyte). Default value: 00000000   |
|-------------------|--------------------------------------------------------------------------------|

## Table 382. MAG\_SI\_YY\_H register

| MAG_SI_ YY_15   | MAG_SI_ YY_14   | MAG_SI_ YY_13   | MAG_SI_ YY_12   | MAG_SI_ YY_11   | MAG_SI_ YY_10   | MAG_SI_ YY_9   | MAG_SI_ YY_8   |
|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|----------------|----------------|

## Table 383. MAG\_SI\_YY\_H register description

Soft-iron correction row2 col2 coefficient (MSbyte). Default value: 00111100

MAG\_SI\_YY\_[15:8]

## 15.1.9 MAG\_SI\_YZ\_L (CEh) and MAG\_SI\_YZ\_H (CFh)

Soft-iron (3x3 symmetric) matrix correction register (R/W)

The value is expressed in half-precision floating-point format: SEEEEEFFFFFFFFFF (S: 1 sign bit; E: 5 exponent bits; F: 10 fraction bits).

## Table 384. MAG\_SI\_YZ\_L register

| MAG_SI_ YZ_7   | MAG_SI_ YZ_6   | MAG_SI_ YZ_5   | MAG_SI_ YZ_4   | MAG_SI_ YZ_3   | MAG_SI_ YZ_2   | MAG_SI_ YZ_1   | MAG_SI_ YZ_0   |
|----------------|----------------|----------------|----------------|----------------|----------------|----------------|----------------|

## Table 385. MAG\_SI\_YZ\_L register description

| MAG_SI_YZ_[7:0]   | Soft-iron correction row2 col3 (and row3 col2) coefficient (LSbyte). Default value: 00000000   |
|-------------------|------------------------------------------------------------------------------------------------|

## Table 386. MAG\_SI\_YZ\_H register

| MAG_SI_ YZ_15   | MAG_SI_ YZ_14   | MAG_SI_ YZ_13   | MAG_SI_ YZ_12   | MAG_SI_ YZ_11   | MAG_SI_ YZ_10   | MAG_SI_ YZ_9   | MAG_SI_ YZ_8   |
|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|----------------|----------------|

## Table 387. MAG\_SI\_YZ\_H register description

| MAG_SI_YZ_[15:8]   | Soft-iron correction row2 col3 (and row3 col2) coefficient (MSbyte). Default value: 00000000   |
|--------------------|------------------------------------------------------------------------------------------------|

<!-- image -->

## 15.1.10 MAG\_SI\_ZZ\_L (D0h) and MAG\_SI\_ZZ\_H (D1h)

Soft-iron (3x3 symmetric) matrix correction register (R/W)

The value is expressed in half-precision floating-point format: SEEEEEFFFFFFFFFF

(S: 1 sign bit; E: 5 exponent bits; F: 10 fraction bits).

## Table 388. MAG\_SI\_ZZ\_L register

| MAG_SI_ ZZ_7   | MAG_SI_ ZZ_6   | MAG_SI_ ZZ_5   | MAG_SI_ ZZ_4   | MAG_SI_ ZZ_3   | MAG_SI_ ZZ_2   | MAG_SI_ ZZ_1   | MAG_SI_ ZZ_0   |
|----------------|----------------|----------------|----------------|----------------|----------------|----------------|----------------|

## Table 389. MAG\_SI\_ZZ\_L register description

| MAG_SI_ZZ_[7:0]   | Soft-iron correction row3 col3 coefficient (LSbyte). Default value: 00000000   |
|-------------------|--------------------------------------------------------------------------------|

## Table 390. MAG\_SI\_ZZ\_H register

| MAG_SI_ ZZ_15   | MAG_SI_ ZZ_14   | MAG_SI_ ZZ_13   | MAG_SI_ ZZ_12   | MAG_SI_ ZZ_11   | MAG_SI_ ZZ_10   | MAG_SI_ ZZ_9   | MAG_SI_ ZZ_8   |
|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|----------------|----------------|

## Table 391. MAG\_SI\_ZZ\_H register description

| MAG_SI_ZZ_[15:8]   | Soft-iron correction row3 col3 coefficient (MSbyte). Default value: 00111100   |
|--------------------|--------------------------------------------------------------------------------|

DS12814 - Rev 4

<!-- image -->

## 15.1.11 MAG\_CFG\_A (D4h)

External magnetometer coordinates (Z and Y axes) rotation register (R/W)

## Table 392. MAG\_CFG\_A register

| 0 (1)   | MAG_Y_ AXIS2   | MAG_Y_ AXIS1   | MAG_Y_ AXIS0   | 0 (1)   | MAG_Z_ AXIS2   | MAG_Z_ AXIS1   | MAG_Z_ AXIS0   |
|---------|----------------|----------------|----------------|---------|----------------|----------------|----------------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 393. MAG\_CFG\_A description

<!-- image -->

## 15.1.12 MAG\_CFG\_B (D5h)

External magnetometer coordinates (X-axis) rotation register (R/W)

## Table 394. MAG\_CFG\_B register

<!-- image -->

| 0 (1)   | 0 (1)   | 0 (1)   | 0 (1)   | 0 (1)   | MAG_X_ AXIS2   | MAG_X_ AXIS1   | MAG_X_ AXIS0   |
|---------|---------|---------|---------|---------|----------------|----------------|----------------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 395. MAG\_CFG\_B description

<!-- image -->

<!-- image -->

## 15.2 Page 1 - embedded advanced features registers

## 15.2.1 FSM\_LC\_TIMEOUT\_L (7Ah) and FSM\_LC\_TIMEOUT\_H (7Bh)

FSM long counter timeout register (R/W)

The long counter timeout value is an unsigned integer value (16-bit format). When the long counter value reached this value, the FSM generates an interrupt.

## Table 396. FSM\_LC\_TIMEOUT\_L register

| FSM_LC_ TIMEOUT7   | FSM_LC_ TIMEOUT6   | FSM_LC_ TIMEOUT5   | FSM_LC_ TIMEOUT4   | FSM_LC_ TIMEOUT3   | FSM_LC_ TIMEOUT2   | FSM_LC_ TIMEOUT1   | FSM_LC_ TIMEOUT0   |
|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|

## Table 397. FSM\_LC\_TIMEOUT\_L register description

| FSM_LC_TIMEOUT[7:0]   | FSM long counter timeout value (LSbyte). Default value: 00000000   |
|-----------------------|--------------------------------------------------------------------|

## Table 398. FSM\_LC\_TIMEOUT\_H register

| FSM_LC_ TIMEOUT15   | FSM_LC_ TIMEOUT14   | FSM_LC_ TIMEOUT13   | FSM_LC_ TIMEOUT12   | FSM_LC_ TIMEOUT11   | FSM_LC_ TIMEOUT10   | FSM_LC_ TIMEOUT9   | FSM_LC_ TIMEOUT8   |
|---------------------|---------------------|---------------------|---------------------|---------------------|---------------------|--------------------|--------------------|

## Table 399. FSM\_LC\_TIMEOUT\_H register description

| FSM_LC_TIMEOUT[15:8]   | FSM long counter timeout value (MSbyte). Default value: 00000000   |
|------------------------|--------------------------------------------------------------------|

## 15.2.2 FSM\_PROGRAMS (7Ch)

FSM number of programs register (R/W)

## Table 400. FSM\_PROGRAMS register

| FSM_N_ PROG7   | FSM_N_ PROG6   | FSM_N_ PROG5   | FSM_N_ PROG4   | FSM_N_ PROG3   | FSM_N_ PROG2   | FSM_N_ PROG1   | FSM_N_ PROG0   |
|----------------|----------------|----------------|----------------|----------------|----------------|----------------|----------------|

## Table 401. FSM\_PROGRAMS register description

| FSM_N_PROG[7:0]   | Number of FSM programs; must be less than or equal to 16. Default value: 00000000   |
|-------------------|-------------------------------------------------------------------------------------|

DS12814 - Rev 4

<!-- image -->

## 15.2.3 FSM\_START\_ADD\_L (7Eh) and FSM\_START\_ADD\_H (7Fh)

FSM start address register (R/W). First available address is 0x033C.

## Table 402. FSM\_START\_ADD\_L register

| FSM_ START7   | FSM_ START6   | FSM_ START5   | FSM_ START4   | FSM_ START3   | FSM_ START2   | FSM_ START1   | FSM_ START0   |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|

## Table 403. FSM\_START\_ADD\_L register description

| FSM_START[7:0]   | FSM start address value (LSbyte). Default value: 00000000   |
|------------------|-------------------------------------------------------------|

## Table 404. FSM\_START\_ADD\_H register

| FSM_ START15   | FSM_ START14   | FSM_ START13   | FSM_ START12   | FSM_ START11   | FSM_ START10   | FSM_ START9   | FSM_ START8   |
|----------------|----------------|----------------|----------------|----------------|----------------|---------------|---------------|

## Table 405. FSM\_START\_ADD\_H register description

| FSM_START[15:8]   | FSM start address value (MSbyte). Default value: 00000000   |
|-------------------|-------------------------------------------------------------|

## 15.2.4 PEDO\_CMD\_REG (83h)

Pedometer configuration register (R/W)

## Table 406. PEDO\_CMD\_REG register

<!-- image -->

| 0 (1)   | 0 (1)   | 0 (1)   | 0 (1)   | CARRY_ COUNT_EN   | FP_ REJECTION_EN   | 0 (1)   | AD_ DET_EN   |
|---------|---------|---------|---------|-------------------|--------------------|---------|--------------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 407. PEDO\_CMD\_REG register description

| CARRY_COUNT_EN   | Set when user wants to generate interrupt only on count overflow event   |
|------------------|--------------------------------------------------------------------------|
| FP_REJECTION_EN  | Enables the false-positive rejection feature                             |
| AD_DET_EN        | Enables the advanced detection feature                                   |

## 15.2.5 PEDO\_DEB\_STEPS\_CONF (84h)

Pedometer debounce configuration register (R/W)

## Table 408. PEDO\_DEB\_STEPS\_CONF register

| DEB_ STEP7   | DEB_ STEP6   | DEB_ STEP5   | DEB_ STEP4   | DEB_ STEP3   | DEB_ STEP2   | DEB_ STEP1   | DEB_ STEP0   |
|--------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|

## Table 409. PEDO\_DEB\_STEPS\_CONF register description

| DEB_STEP[7:0]   | Debounce threshold. Minimum number of steps to increment the step counter (debounce). Default value: 00001010   |
|-----------------|-----------------------------------------------------------------------------------------------------------------|

DS12814 - Rev 4

<!-- image -->

## 15.2.6 PEDO\_SC\_DELTAT\_L (D0h) and PEDO\_SC\_DELTAT\_H (D1h)

Time period register for step detection on delta time (R/W)

## Table 410. PEDO\_SC\_DELTAT\_L register

| PD_SC_7   | PD_SC_6   | PD_SC_5   | PD_SC_4   | PD_SC_3   | PD_SC_2   | PD_SC_1   | PD_SC_0   |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|

## Table 411. PEDO\_SC\_DELTAT\_H register

| PD_SC_15   | PD_SC_14   | PD_SC_13   | PD_SC_12   | PD_SC_11   | PD_SC_10   | PD_SC_9   | PD_SC_8   |
|------------|------------|------------|------------|------------|------------|-----------|-----------|

## Table 412. PEDO\_SC\_DELTAT\_H/L register description

Time period value (1LSB = 6.4 ms)

PD\_SC\_[15:0]

## 15.2.7 MLC\_MAG\_SENSITIVITY\_L (E8h) and MLC\_MAG\_SENSITIVITY\_H (E9h)

External magnetometer sensitivity value register for the machine learning core (R/W)

This register corresponds to the LSB-to-gauss conversion value of the external magnetometer sensor. The register value is expressed as half-precision floating-point format: SEEEEEFFFFFFFFFF (S: One sign bit; E: 5 exponent bits; F: 10 fraction bits). The default value of MLC\_MAG\_S\_[15:0] is 0x3C00, corresponding to 1 gauss/ LSB.

Table 413. MLC\_MAG\_SENSITIVITY\_L register

| MLC_    | MLC_    | MLC_    | MLC_    | MLC_    | MLC_    | MLC_    | MLC_    |
|---------|---------|---------|---------|---------|---------|---------|---------|
| MAG_S_7 | MAG_S_6 | MAG_S_5 | MAG_S_4 | MAG_S_3 | MAG_S_2 | MAG_S_1 | MAG_S_0 |

## Table 414. MLC\_ MAG\_SENSITIVITY\_L register description

Table 415. MLC\_MAG\_SENSITIVITY\_H register

| MLC_MAG_S_[7:0]   | External magnetometer sensitivity (LSbyte). Default value: 00000000   |
|-------------------|-----------------------------------------------------------------------|

Table 416. MLC\_MAG\_SENSITIVITY\_H register description

| MLC_     | MLC_     | MLC_     | MLC_     | MLC_     | MLC_     | MLC_    | MLC_    |
|----------|----------|----------|----------|----------|----------|---------|---------|
| MAG_S_15 | MAG_S_14 | MAG_S_13 | MAG_S_12 | MAG_S_11 | MAG_S_10 | MAG_S_9 | MAG_S_8 |

External magnetometer sensitivity (MSbyte). Default value: 00111100

DS12814 - Rev 4

MLC\_MAG\_S\_[15:8]

page 145/182

<!-- image -->

## 16 Sensor hub register mapping

The table given below provides a list of the registers for the sensor hub functions available in the device and the corresponding addresses. The sensor hub registers are accessible when bit SHUB\_REG\_ACCESS is set to 1 in FUNC\_CFG\_ACCESS (01h).

Table 417. Register address map - sensor hub registers

| Name           | Type   | Register address   | Register address   | Default   | Comment   |
|----------------|--------|--------------------|--------------------|-----------|-----------|
|                |        | Hex                | Binary             |           |           |
| SENSOR_HUB_1   | R      | 02                 | 00000010           | output    |           |
| SENSOR_HUB_2   | R      | 03                 | 00000011           | output    |           |
| SENSOR_HUB_3   | R      | 04                 | 00000100           | output    |           |
| SENSOR_HUB_4   | R      | 05                 | 00000101           | output    |           |
| SENSOR_HUB_5   | R      | 06                 | 00000110           | output    |           |
| SENSOR_HUB_6   | R      | 07                 | 00000111           | output    |           |
| SENSOR_HUB_7   | R      | 08                 | 00001000           | output    |           |
| SENSOR_HUB_8   | R      | 09                 | 00001001           | output    |           |
| SENSOR_HUB_9   | R      | 0A                 | 00001010           | output    |           |
| SENSOR_HUB_10  | R      | 0B                 | 00001011           | output    |           |
| SENSOR_HUB_11  | R      | 0C                 | 00001100           | output    |           |
| SENSOR_HUB_12  | R      | 0D                 | 00001101           | output    |           |
| SENSOR_HUB_13  | R      | 0E                 | 00001110           | output    |           |
| SENSOR_HUB_14  | R      | 0F                 | 00001111           | output    |           |
| SENSOR_HUB_15  | R      | 10                 | 00010000           | output    |           |
| SENSOR_HUB_16  | R      | 11                 | 00010001           | output    |           |
| SENSOR_HUB_17  | R      | 12                 | 00010010           | output    |           |
| SENSOR_HUB_18  | R      | 13                 | 00010011           | output    |           |
| MASTER_CONFIG  | R/W    | 14                 | 00010100           | 00000000  |           |
| SLV0_ADD       | R/W    | 15                 | 00010101           | 00000000  |           |
| SLV0_SUBADD    | R/W    | 16                 | 00010110           | 00000000  |           |
| SLV0_CONFIG    | R/W    | 17                 | 0001 0111          | 00000000  |           |
| SLV1_ADD       | R/W    | 18                 | 00011000           | 00000000  |           |
| SLV1_SUBADD    | R/W    | 19                 | 00011001           | 00000000  |           |
| SLV1_CONFIG    | R/W    | 1A                 | 00011010           | 00000000  |           |
| SLV2_ADD       | R/W    | 1B                 | 00011011           | 00000000  |           |
| SLV2_SUBADD    | R/W    | 1C                 | 00011100           | 00000000  |           |
| SLV2_CONFIG    | R/W    | 1D                 | 00011101           | 00000000  |           |
| SLV3_ADD       | R/W    | 1E                 | 00011110           | 00000000  |           |
| SLV3_SUBADD    | R/W    | 1F                 | 00011111           | 00000000  |           |
| SLV3_CONFIG    | R/W    | 20                 | 00100000           | 00000000  |           |
| DATAWRITE_SLV0 | R/W    | 21                 | 00100001           | 00000000  |           |
| STATUS_MASTER  | R      | 22                 | 00100010           | output    |           |

Reserved registers must not be changed. Writing to those registers may cause permanent damage to the device.

The content of the registers that are loaded at boot should not be changed. They contain the factory calibration values. Their content is automatically restored when the device is powered up.

page 146/182

<!-- image -->

## 17 Sensor hub register description

## 17.1 SENSOR\_HUB\_1 (02h)

Sensor hub output register (R)

First byte associated to external sensors. The content of the register is consistent with the SLVx\_CONFIG number of read operation configurations (for external sensors from x = 0 to x = 3).

Table 418. SENSOR\_HUB\_1 register

| Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   |
|----------|----------|----------|----------|----------|----------|----------|----------|
| Hub1_7   | Hub1_6   | Hub1_5   | Hub1_4   | Hub1_3   | Hub1_2   | Hub1_1   | Hub1_0   |

## Table 419. SENSOR\_HUB\_1 register description

| SensorHub1_[7:0]   | First byte associated to external sensors   |
|--------------------|---------------------------------------------|

## 17.2 SENSOR\_HUB\_2 (03h)

Sensor hub output register (R)

Second byte associated to external sensors. The content of the register is consistent with the SLVx\_CONFIG number of read operation configurations (for external sensors from x = 0 to x = 3).

## Table 420. SENSOR\_HUB\_2 register

| Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   |
|----------|----------|----------|----------|----------|----------|----------|----------|
| Hub2_7   | Hub2_6   | Hub2_5   | Hub2_4   | Hub2_3   | Hub2_2   | Hub2_1   | Hub2_0   |

Table 421. SENSOR\_HUB\_2 register description

| SensorHub2_[7:0]   | Second byte associated to external sensors   |
|--------------------|----------------------------------------------|

## 17.3 SENSOR\_HUB\_3 (04h)

Sensor hub output register (R)

Third byte associated to external sensors. The content of the register is consistent with the SLVx\_CONFIG number of read operation configurations (for external sensors from x = 0 to x = 3).

Table 422. SENSOR\_HUB\_3 register

| Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   |
|----------|----------|----------|----------|----------|----------|----------|----------|
| Hub3_7   | Hub3_6   | Hub3_5   | Hub3_4   | Hub3_3   | Hub3_2   | Hub3_1   | Hub3_0   |

Table 423. SENSOR\_HUB\_3 register description

| SensorHub3_[7:0]   | Third byte associated to external sensors   |
|--------------------|---------------------------------------------|

<!-- image -->

## 17.4 SENSOR\_HUB\_4 (05h)

Sensor hub output register (R)

Fourth byte associated to external sensors. The content of the register is consistent with the SLVx\_CONFIG number of read operation configurations (for external sensors from x = 0 to x = 3).

## Table 424. SENSOR\_HUB\_4 register

| Sensor   | Sensor   | Sensor Hub4_5   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor Hub4_0   |
|----------|----------|-----------------|----------|----------|----------|----------|-----------------|
| Hub4_7   | Hub4_6   |                 | Hub4_4   | Hub4_3   | Hub4_2   | Hub4_1   |                 |

## Table 425. SENSOR\_HUB\_4 register description

| SensorHub4_[7:0]   | Fourth byte associated to external sensors   |
|--------------------|----------------------------------------------|

## 17.5 SENSOR\_HUB\_5 (06h)

Sensor hub output register (R)

Fifth byte associated to external sensors. The content of the register is consistent with the SLVx\_CONFIG number of read operation configurations (for external sensors from x = 0 to x = 3).

## Table 426. SENSOR\_HUB\_5 register

| Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   |
|----------|----------|----------|----------|----------|----------|----------|----------|
| Hub5_7   | Hub5_6   | Hub5_5   | Hub5_4   | Hub5_3   | Hub5_2   | Hub5_1   | Hub5_0   |

Table 427. SENSOR\_HUB\_5 register description

| SensorHub5_[7:0]   | Fifth byte associated to external sensors   |
|--------------------|---------------------------------------------|

## 17.6 SENSOR\_HUB\_6 (07h)

Sensor hub output register (R)

Sixth byte associated to external sensors. The content of the register is consistent with the SLVx\_CONFIG number of read operation configurations (for external sensors from x = 0 to x = 3).

## Table 428. SENSOR\_HUB\_6 register

| Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   |
|----------|----------|----------|----------|----------|----------|----------|----------|
| Hub6_7   | Hub6_6   | Hub6_5   | Hub6_4   | Hub6_3   | Hub6_2   | Hub6_1   | Hub6_0   |

## Table 429. SENSOR\_HUB\_6 register description

| SensorHub6_[7:0]   | Sixth byte associated to external sensors   |
|--------------------|---------------------------------------------|

<!-- image -->

## 17.7 SENSOR\_HUB\_7 (08h)

Sensor hub output register (R)

Seventh byte associated to external sensors. The content of the register is consistent with the SLVx\_CONFIG number of read operation configurations (for external sensors from x = 0 to x = 3).

## Table 430. SENSOR\_HUB\_7 register

| Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor Hub7_0   |
|----------|----------|----------|----------|----------|----------|----------|-----------------|
| Hub7_7   | Hub7_6   | Hub7_5   | Hub7_4   | Hub7_3   | Hub7_2   | Hub7_1   |                 |

## Table 431. SENSOR\_HUB\_7 register description

| SensorHub7_[7:0]   | Seventh byte associated to external sensors   |
|--------------------|-----------------------------------------------|

## 17.8 SENSOR\_HUB\_8 (09h)

Sensor hub output register (R)

Eighth byte associated to external sensors. The content of the register is consistent with the SLVx\_CONFIG number of read operation configurations (for external sensors from x = 0 to x = 3).

## Table 432. SENSOR\_HUB\_8 register

| Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   |
|----------|----------|----------|----------|----------|----------|----------|----------|
| Hub8_7   | Hub8_6   | Hub8_5   | Hub8_4   | Hub8_3   | Hub8_2   | Hub8_1   | Hub8_0   |

Table 433. SENSOR\_HUB\_8 register description

| SensorHub8_[7:0]   | Eighth byte associated to external sensors   |
|--------------------|----------------------------------------------|

## 17.9 SENSOR\_HUB\_9 (0Ah)

Sensor hub output register (R)

Ninth byte associated to external sensors. The content of the register is consistent with the SLVx\_CONFIG number of read operation configurations (for external sensors from x = 0 to x = 3).

## Table 434. SENSOR\_HUB\_9 register

| Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   |
|----------|----------|----------|----------|----------|----------|----------|----------|
| Hub9_7   | Hub9_6   | Hub9_5   | Hub9_4   | Hub9_3   | Hub9_2   | Hub9_1   | Hub9_0   |

Table 435. SENSOR\_HUB\_9 register description

| SensorHub9_[7:0]   | Ninth byte associated to external sensors   |
|--------------------|---------------------------------------------|

<!-- image -->

## 17.10 SENSOR\_HUB\_10 (0Bh)

Sensor hub output register (R)

Tenth byte associated to external sensors. The content of the register is consistent with the SLVx\_CONFIG number of read operation configurations (for external sensors from x = 0 to x = 3).

## Table 436. SENSOR\_HUB\_10 register

| Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   |
|----------|----------|----------|----------|----------|----------|----------|----------|
| Hub10_7  | Hub10_6  | Hub10_5  | Hub10_4  | Hub10_3  | Hub10_2  | Hub10_1  | Hub10_0  |

## Table 437. SENSOR\_HUB\_10 register description

| SensorHub10_[7:0]   | Tenth byte associated to external sensors   |
|---------------------|---------------------------------------------|

## 17.11 SENSOR\_HUB\_11 (0Ch)

Sensor hub output register (R)

Eleventh byte associated to external sensors. The content of the register is consistent with the SLVx\_CONFIG number of read operation configurations (for external sensors from x = 0 to x = 3).

## Table 438. SENSOR\_HUB\_11 register

| Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   |
|----------|----------|----------|----------|----------|----------|----------|----------|
| Hub11_7  | Hub11_6  | Hub11_5  | Hub11_4  | Hub11_3  | Hub11_2  | Hub11_1  | Hub11_0  |

## Table 439. SENSOR\_HUB\_11 register description

| SensorHub11_[7:0]   | Eleventh byte associated to external sensors   |
|---------------------|------------------------------------------------|

## 17.12 SENSOR\_HUB\_12 (0Dh)

Sensor hub output register (R)

Twelfth byte associated to external sensors. The content of the register is consistent with the SLVx\_CONFIG number of read operation configurations (for external sensors from x = 0 to x = 3).

## Table 440. SENSOR\_HUB\_12 register

| Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   |
|----------|----------|----------|----------|----------|----------|----------|----------|
| Hub12_7  | Hub12_6  | Hub12_5  | Hub12_4  | Hub12_3  | Hub12_2  | Hub12_1  | Hub12_0  |

Table 441. SENSOR\_HUB\_12 register description

| SensorHub12_[7:0]   | Twelfth byte associated to external sensors   |
|---------------------|-----------------------------------------------|

page 150/182

DS12814 - Rev 4

<!-- image -->

## 17.13 SENSOR\_HUB\_13 (0Eh)

Sensor hub output register (R)

Thirteenth byte associated to external sensors. The content of the register is consistent with the SLVx\_CONFIG number of read operation configurations (for external sensors from x = 0 to x = 3).

## Table 442. SENSOR\_HUB\_13 register

| Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   |
|----------|----------|----------|----------|----------|----------|----------|----------|
| Hub13_7  | Hub13_6  | Hub13_5  | Hub13_4  | Hub13_3  | Hub13_2  | Hub13_1  | Hub13_0  |

## Table 443. SENSOR\_HUB\_13 register description

| SensorHub13_[7:0]   | Thirteenth byte associated to external sensors   |
|---------------------|--------------------------------------------------|

## 17.14 SENSOR\_HUB\_14 (0Fh)

Sensor hub output register (R)

Fourteenth byte associated to external sensors. The content of the register is consistent with the SLVx\_CONFIG number of read operation configurations (for external sensors from x = 0 to x = 3).

## Table 444. SENSOR\_HUB\_14 register

| Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   |
|----------|----------|----------|----------|----------|----------|----------|----------|
| Hub14_7  | Hub14_6  | Hub14_5  | Hub14_4  | Hub14_3  | Hub14_2  | Hub14_1  | Hub14_0  |

## Table 445. SENSOR\_HUB\_14 register description

| SensorHub14_[7:0]   | Fourteenth byte associated to external sensors   |
|---------------------|--------------------------------------------------|

## 17.15 SENSOR\_HUB\_15 (10h)

Sensor hub output register (R)

Fifteenth byte associated to external sensors. The content of the register is consistent with the SLVx\_CONFIG number of read operation configurations (for external sensors from x = 0 to x = 3).

## Table 446. SENSOR\_HUB\_15 register

| Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   |
|----------|----------|----------|----------|----------|----------|----------|----------|
| Hub15_7  | Hub15_6  | Hub15_5  | Hub15_4  | Hub15_3  | Hub15_2  | Hub15_1  | Hub15_0  |

## Table 447. SENSOR\_HUB\_15 register description

| SensorHub15_[7:0]   | Fifteenth byte associated to external sensors   |
|---------------------|-------------------------------------------------|

page 151/182

DS12814 - Rev 4

<!-- image -->

## 17.16 SENSOR\_HUB\_16 (11h)

Sensor hub output register (R)

Sixteenth byte associated to external sensors. The content of the register is consistent with the SLVx\_CONFIG number of read operation configurations (for external sensors from x = 0 to x = 3).

## Table 448. SENSOR\_HUB\_16 register

| Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   |
|----------|----------|----------|----------|----------|----------|----------|----------|
| Hub16_7  | Hub16_6  | Hub16_5  | Hub16_4  | Hub16_3  | Hub16_2  | Hub16_1  | Hub16_0  |

## Table 449. SENSOR\_HUB\_16 register description

| SensorHub16_[7:0]   | Sixteenth byte associated to external sensors   |
|---------------------|-------------------------------------------------|

## 17.17 SENSOR\_HUB\_17 (12h)

Sensor hub output register (R)

Seventeenth byte associated to external sensors. The content of the register is consistent with the SLVx\_CONFIG number of read operation configurations (for external sensors from x = 0 to x = 3).

Table 450. SENSOR\_HUB\_17 register

| Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   |
|----------|----------|----------|----------|----------|----------|----------|----------|
| Hub17_7  | Hub17_6  | Hub17_5  | Hub17_4  | Hub17_3  | Hub17_2  | Hub17_1  | Hub17_0  |

## Table 451. SENSOR\_HUB\_17 register description

| SensorHub17_[7:0]   | Seventeenth byte associated to external sensors   |
|---------------------|---------------------------------------------------|

## 17.18 SENSOR\_HUB\_18 (13h)

Sensor hub output register (R)

Eighteenth byte associated to external sensors. The content of the register is consistent with the SLVx\_CONFIG number of read operation configurations (for external sensors from x = 0 to x = 3).

## Table 452. SENSOR\_HUB\_17 register

| Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   | Sensor   |
|----------|----------|----------|----------|----------|----------|----------|----------|
| Hub18_7  | Hub18_6  | Hub18_5  | Hub18_4  | Hub18_3  | Hub18_2  | Hub18_1  | Hub18_0  |

## Table 453. SENSOR\_HUB\_17 register description

| SensorHub18_[7:0]   | Eighteenth byte associated to external sensors   |
|---------------------|--------------------------------------------------|

page 152/182

DS12814 - Rev 4

<!-- image -->

## 17.19 MASTER\_CONFIG (14h)

Master configuration register (R/W)

DS12814 - Rev 4

## Table 454. MASTER\_CONFIG register

| RST_MASTER _REGS   | WRITE_ ONCE   | START_ CONFIG   | PASS_ THROUGH_ MODE   | SHUB_ PU_EN   | MASTER_ON   | AUX_ SENS_ON1   | AUX_ SENS_ON0   |
|--------------------|---------------|-----------------|-----------------------|---------------|-------------|-----------------|-----------------|

Table 455. MASTER\_CONFIG register description

| RST_MASTER_REGS   | Resets master logic and output registers. Must be set to 1 and then set it to 0. Default value: 0                                                                                                |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| WRITE_ONCE        | Slave 0 write operation is performed only at the first sensor hub cycle. Default value: 0 (0: write operation for each sensor hub cycle; 1: write operation only for the first sensor hub cycle) |
| START_CONFIG      | Sensor hub trigger signal selection. Default value: 0 (0: sensor hub trigger signal is the accelerometer/gyroscope data-ready; 1: sensor hub trigger signal external from INT2 pin)              |
| PASS_THROUGH_MODE | I²C interface pass-through. Default value: 0 (0: pass-through disabled; 1: pass-through enabled, main I²C line is short-circuited with the auxiliary line)                                       |
| SHUB_PU_EN        | Enables master I²C pull-up. Default value: 0 (0: internal pull-up on auxiliary I²C line disabled; 1: internal pull-up on auxiliary I²C line enabled)                                             |
| MASTER_ON         | Enables sensor hub master I²C. Default: 0 (0: master I²C of sensor hub disabled; 1: master I²C of sensor hub enabled)                                                                            |
| AUX_SENS_ON[1:0]  | Number of external sensors to be read by the sensor hub. (00: one sensor (default); 01: two sensors; 10: three sensors; 11: four sensors)                                                        |

page 153/182

<!-- image -->

## 17.20 SLV0\_ADD (15h)

I²C slave address of the first external sensor (sensor 1) register (R/W)

## Table 456. SLV0\_ADD register

| slave0_add6   | slave0_add5   | slave0_add4   | slave0_add3   | slave0_add2   | slave0_add1   | slave0_add0   | rw_0   |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|--------|

## Table 457. SLV\_ADD register description

| slave0_add[6:0]   | I²C slave address of sensor 1 that can be read by the sensor hub Default value: 0000000    |
|-------------------|--------------------------------------------------------------------------------------------|
| rw_0              | Read/write operation on sensor 1. Default value: 0 (0: write operation; 1: read operation) |

## 17.21 SLV0\_SUBADD (16h)

Address of register on the first external sensor (sensor 1) register (R/W)

## Table 458. SLV0\_SUBADD register

| slave0_reg7   | slave0_reg6   | slave0_reg5   | slave0_reg4   | slave0_reg3   | slave0_reg2   | slave0_reg1   | slave0_reg0   |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|

## Table 459. SLV0\_SUBADD register description

Address of register on sensor 1 that has to be read/written according to the rw\_0 bit value in SLV0\_ADD (15h). Default value: 00000000

slave0\_reg[7:0]

## 17.22 SLV0\_CONFIG (17h)

First external sensor (sensor 1) configuration and sensor hub settings register (R/W)

## Table 460. SLV0\_CONFIG register

| SHUB_ ODR_1   | SHUB_ ODR_0   | 0 (1)   | 0 (1)   | BATCH_EXT_ SENS_0_EN   | Slave0_ numop2   | Slave0_ numop1   | Slave0_ numop0   |
|---------------|---------------|---------|---------|------------------------|------------------|------------------|------------------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 461. SLV0\_CONFIG register description

| SHUB_ODR_[1:0]      | Rate at which the master communicates. Default value: 00 (00: 104 Hz (or at the maximum ODR between the accelerometer and gyroscope if it is less than 104 Hz); 01: 52 Hz (or at the maximum ODR between the accelerometer and gyroscope if it is less than 52 Hz); 10: 26 Hz (or at the maximum ODR between the accelerometer and gyroscope if it is less than 26 Hz); 11: 12.5 Hz (or at the maximum ODR between the accelerometer and gyroscope if it is less than 12.5 Hz)   |
|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| BATCH_EXT_SENS_0_EN | Enables FIFO data batching of first slave. Default value: 0                                                                                                                                                                                                                                                                                                                                                                                                                      |
| Slave0_numop[2:0]   | Number of read operations on sensor 1. Default value: 000                                                                                                                                                                                                                                                                                                                                                                                                                        |

page 154/182

<!-- image -->

## 17.23 SLV1\_ADD (18h)

I²C slave address of the second external sensor (sensor 2) register (R/W)

## Table 462. SLV1\_ADD register

<!-- image -->

| Slave1_add[6:0]   | I²C slave address of sensor 2 that can be read by the sensor hub. Default value: 0000000                     |
|-------------------|--------------------------------------------------------------------------------------------------------------|
| r_1               | Enables read operation on sensor 2. Default value: 0 (0: read operation disabled; 1: read operation enabled) |

## 17.24 SLV1\_SUBADD (19h)

Address of register on the second external sensor (sensor 2) register (R/W)

## Table 464. SLV1\_SUBADD register

| Slave1_reg7   | Slave1_reg6   | Slave1_reg5   | Slave1_reg4   | Slave1_reg3   | Slave1_reg2   | Slave1_reg1   | Slave1_reg0   |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|

## Table 465. SLV1\_SUBADD register description

Slave1\_reg[7:0] Address of register on sensor 2 that has to be read/written according to the r\_1 bit value in SLV1\_ADD (18h).

## 17.25 SLV1\_CONFIG (1Ah)

Second external sensor (sensor 2) configuration register (R/W)

## Table 466. SLV1\_CONFIG register

<!-- image -->

1. This bit must be set to 0 for the correct operation of the device.

## Table 467. SLV1\_CONFIG register description

| BATCH_EXT_SENS_1_EN   | Enables FIFO data batching of second slave. Default value: 0   |
|-----------------------|----------------------------------------------------------------|
| Slave1_numop[2:0]     | Number of read operations on sensor 2. Default value: 000      |

<!-- image -->

## 17.26 SLV2\_ADD (1Bh)

I²C slave address of the third external sensor (sensor 3) register (R/W)

## Table 468. SLV2\_ADD register

<!-- image -->

| Slave2_add[6:0]   | I²C slave address of sensor 3 that can be read by the sensor hub.                                            |
|-------------------|--------------------------------------------------------------------------------------------------------------|
| r_2               | Enables read operation on sensor 3. Default value: 0 (0: read operation disabled; 1: read operation enabled) |

## 17.27 SLV2\_SUBADD (1Ch)

Address of register on the third external sensor (sensor 3) register (R/W)

## Table 470. SLV2\_SUBADD register

Slave2\_reg5

Slave2\_reg4

Slave2\_reg3

Slave2\_reg2

## Table 471. SLV2\_SUBADD register description

Address of register on sensor 3 that has to be read/written according to the r\_2 bit value in SLV2\_ADD (1Bh).

Slave2\_reg7

Slave2\_reg6

Slave2\_reg[7:0]

## 17.28 SLV2\_CONFIG (1Dh)

Third external sensor (sensor 3) configuration register (R/W)

## Table 472. SLV2\_CONFIG register

<!-- image -->

1. This bit must be set to 0 for the correct operation of the device.

## Table 473. SLV2\_CONFIG register description

| BATCH_EXT_SENS_2_EN   | Enables FIFO data batching of third slave. Default value: 0   |
|-----------------------|---------------------------------------------------------------|
| Slave2_numop[2:0]     | Number of read operations on sensor 3. Default value: 000     |

DS12814 - Rev 4

Slave2\_reg1

Slave2\_reg0

<!-- image -->

## 17.29 SLV3\_ADD (1Eh)

I²C slave address of the fourth external sensor (sensor 4) register (R/W)

## Table 474. SLV3\_ADD register

Slave3\_add4

Slave3\_add3

Slave3\_add2

Slave3\_add1

## Table 475. SLV3\_ADD register description

| Slave3_add[6:0]   | I²C slave address of sensor 4 that can be read by the sensor hub.                                            |
|-------------------|--------------------------------------------------------------------------------------------------------------|
| r_3               | Enables read operation on sensor 4. Default value: 0 (0: read operation disabled; 1: read operation enabled) |

## 17.30 SLV3\_SUBADD (1Fh)

Address of register on the fourth external sensor (sensor 4) register (R/W)

## Table 476. SLV3\_SUBADD register

Slave3\_reg5

Slave3\_reg4

Slave3\_reg3

Slave3\_reg2

## Table 477. SLV3\_SUBADD register description

Address of register on sensor 4 that has to be read according to the r\_3 bit value in SLV3\_ADD (1Eh).

Slave3\_reg7

Slave3\_reg6

Slave3\_reg[7:0]

## 17.31 SLV3\_CONFIG (20h)

Fourth external sensor (sensor 4) configuration register (R/W)

## Table 478. SLV3\_CONFIG register

<!-- image -->

1. This bit must be set to 0 for the correct operation of the device.

## Table 479. SLV3\_CONFIG register description

| BATCH_EXT_SENS_3_EN   | Enables FIFO data batching of fourth slave. Default value: 0   |
|-----------------------|----------------------------------------------------------------|
| Slave3_numop[2:0]     | Number of read operations on sensor 4. Default value: 000      |

page 157/182

DS12814 - Rev 4

Slave3\_add6

Slave3\_add5

Slave3\_add0

Slave3\_reg1

r\_3

Slave3\_reg0

<!-- image -->

## 17.32 DATAWRITE\_SLV0 (21h)

Data to be written into the slave device register (R/W)

## Table 480. DATAWRITE\_SLV0 register

| Slave0_ dataw7   | Slave0_ dataw6   | Slave0_ dataw5   | Slave0_ dataw4   | Slave0_ dataw3   | Slave0_ dataw2   | Slave0_ dataw1   | Slave0_ dataw0   |
|------------------|------------------|------------------|------------------|------------------|------------------|------------------|------------------|

## Table 481. DATAWRITE\_SLV0 register description

| Slave0_dataw[7:0]   | Data to be written into the slave 0 device according to the rw_0 bit in register SLV0_ADD (15h). Default value: 00000000   |
|---------------------|----------------------------------------------------------------------------------------------------------------------------|

## 17.33 STATUS\_MASTER (22h)

Sensor hub source register (R)

DS12814 - Rev 4

## Table 482. STATUS\_MASTER register

| WR_ONCE _DONE   | SLAVE3_ NACK   | SLAVE2_ NACK   | SLAVE1_ NACK   | SLAVE0_ NACK   | 0   | 0   | SENS_HUB _ENDOP   |
|-----------------|----------------|----------------|----------------|----------------|-----|-----|-------------------|

## Table 483. STATUS\_MASTER register description

| WR_ONCE_DONE   | When the bit WRITE_ONCE in MASTER_CONFIG (14h) is configured as 1, this bit is set to 1 when the write operation on slave 0 has been performed and completed. Default value: 0   |
|----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SLAVE3_NACK    | This bit is set to 1 if not acknowledge occurs on slave 3 communication. Default value: 0                                                                                        |
| SLAVE2_NACK    | This bit is set to 1 if not acknowledge occurs on slave 2 communication. Default value: 0                                                                                        |
| SLAVE1_NACK    | This bit is set to 1 if not acknowledge occurs on slave 1 communication. Default value: 0                                                                                        |
| SLAVE0_NACK    | This bit is set to 1 if not acknowledge occurs on slave 0 communication. Default value: 0                                                                                        |
| SENS_HUB_ENDOP | Sensor hub communication status. Default value: 0 (0: sensor hub communication not concluded; 1: sensor hub communication concluded)                                             |

page 158/182

<!-- image -->

## 18 Soldering information

The LGA package is compliant with the ECOPACK and RoHS standard. It is qualified for soldering heat resistance according to JEDEC J-STD-020. For land pattern and soldering recommendations, consult technical note TN0018 available on www.st.com.

DS12814 - Rev 4

page 159/182

<!-- image -->

## 19 Package information

In order to meet environmental requirements, ST offers these devices in different grades of ECOPACK packages, depending on their level of environmental compliance. ECOPACK specifications, grade definitions and product status are available at: www.st.com. ECOPACK is an ST trademark.

## 19.1 LGA-14L package information

Figure 28. LGA-14L 2.5 x 3.0 x 0.86 mm package outline and mechanical data

<!-- image -->

<!-- image -->

Dimensions are in millimeter unless otherwise specified General tolerance is +/-0.1mm unless otherwise specified

## OUTER DIMENSIONS

| ITEM       |   DIMENSION [mm] | TOLERANCE [mm]   |
|------------|------------------|------------------|
| [L] Length |             2.5  | ±0.1             |
| [W] Width  |             3    | ±0.1             |
| [H] Height |             0.86 | MAX              |

DM00249496\_5

0.30+0.05.

<!-- image -->

BO

## 19.2 LGA-14 packing information

KO

SECTION Y-Y

Ao

BO

2.80

Ko

F

W

1.00

3.30

5.50

8.00

12.00

P1

AO

Figure 29. Carrier tape information for LGA-14 package

<!-- image -->

Figure 30. LGA-14 package orientation in carrier tape

<!-- image -->

+/- 0.05

+/- 0.10

+/- 0.05

+/- 0.05

+/- 0.10

+/- 0.30

Do

+0.10

@1.50 0.00

฿81.50 MIN.

P2

2.0010.05(L

Po

4.00=0.10(UL

- O

75+0.10

<!-- image -->

Figure 31. Reel information for carrier tape of LGA-14 package

<!-- image -->

Table 484. Reel dimensions for carrier tape of LGA-14 package

| Reel dimensions (mm)   | Reel dimensions (mm)   |
|------------------------|------------------------|
| A (max)                | 330                    |
| B (min)                | 1.5                    |
| C                      | 13 ±0.25               |
| D (min)                | 20.2                   |
| N (min)                | 60                     |
| G                      | 12.4 +2/-0             |
| T (max)                | 18.4                   |

<!-- image -->

## Revision history

DS12814 - Rev 4

Table 485. Document revision history

| Date        |   Revision | Changes                                                                                                                                                                                                                                                                                                                                                                                   |
|-------------|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 30-Oct-2018 |          1 | Initial release                                                                                                                                                                                                                                                                                                                                                                           |
| 12-Dec-2018 |          2 | First public release                                                                                                                                                                                                                                                                                                                                                                      |
| 25-Jan-2019 |          3 | Added product label indicating ST's commitment to sustainable technology Added Section 2.4 Machine Learning Core Updated footnotes in Table 4. Temperature sensor characteristics Added registers concerning Machine Learning Core Updated EMB_FUNC_ODR_CFG_B (5Fh) Updated EMB_FUNC_ODR_CFG_C (60h)                                                                                      |
| 03-Jun-2024 |          4 | Updated title of datasheet Added product resources on page 1 Updated Figure 3. Machine learning core in the LSM6DSOX Updated Table 6. I²C slave timing values Updated equation in S4S_TPH_L (04h) Updated description of D4D_EN bit in TAP_THS_6D (59h) Updated description of bits in INT_DUR2 (5Ah) Updated description of USR_OFF_ON_WU bit in WAKE_UP_THS (5Bh) Minor textual updates |

page 163/182

<!-- image -->

## Contents

| 1   | Overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | Overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | . . .3   |
|-----|--------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| 2   | Embedded low-power features. . . . . . . . . . . . . . . . . . . . . . . . .                                                                     | Embedded low-power features. . . . . . . . . . . . . . . . . . . . . . . . .                                                                     | . . .4   |
|     | 2.1                                                                                                                                              | Tilt detection. . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                              | . . 4    |
|     | 2.2                                                                                                                                              | Significant motion detection. . . . . . . . . . . . . .                                                                                          | . . 4    |
|     | 2.3                                                                                                                                              | Finite state machine . . . . . . . . . . . . . . . . . . . .                                                                                     | . . 5    |
|     | 2.4                                                                                                                                              | Machine learning core . . . . . . . . . . . . . . . . . .                                                                                        | . . 6    |
| 3   | Pin description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                | Pin description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                | . . .7   |
|     | 3.1                                                                                                                                              | Pin connections. . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . . 8    |
| 4   | Module specifications . . . . . . . . . . . . . . . . . . . . . . .                                                                              | Module specifications . . . . . . . . . . . . . . . . . . . . . . .                                                                              | . .10    |
|     | 4.1                                                                                                                                              | Mechanical characteristics. . . . . . . . . . . . . . .                                                                                          | .10      |
|     | 4.2                                                                                                                                              | Electrical characteristics. . . . . . . . . . . . . . . . .                                                                                      | .12      |
|     | 4.3                                                                                                                                              | Temperature sensor characteristics . . . . . . .                                                                                                 | .12      |
|     | 4.4                                                                                                                                              | Communication interface characteristics . . .                                                                                                    | .13      |
|     |                                                                                                                                                  | 4.4.1 SPI - serial peripheral interface . . . . . .                                                                                              | . 13     |
|     |                                                                                                                                                  | 4.4.2 I²C - inter-IC control interface . . . . . . .                                                                                             | . 14     |
|     | 4.5                                                                                                                                              | Absolute maximum ratings. . . . . . . . . . . . . . .                                                                                            | .15      |
|     | 4.6                                                                                                                                              | Terminology . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                | .16      |
|     | 4.6.1                                                                                                                                            | Sensitivity . . . . . . . . . . . . . . . . . . . . . .                                                                                          | . 16     |
|     | 4.6.2                                                                                                                                            | Zero- g and zero-rate level. . . . . . . . . .                                                                                                   | . 16     |
| 5   | Digital interfaces . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                           | Digital interfaces . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                           | . .17    |
|     | 5.1 I²C/SPI interface . . . . . . . . . . . . . . . . . .                                                                                        | . . . . .                                                                                                                                        | .17      |
|     | 5.1.1                                                                                                                                            | I²C serial interface. . . . . . . . . . . . . . . .                                                                                              | . 17     |
|     | 5.1.2                                                                                                                                            | I²C operation . . . . . . . . . . . . . . . . . . . .                                                                                            | . 17     |
|     | 5.1.3                                                                                                                                            | SPI bus interface. . . . . . . . . . . . . . . . .                                                                                               | . 19     |
|     | 5.2 MIPI                                                                                                                                         | I3C SM interface. . . . . . . . . . . . . . . . . . . .                                                                                          | .22      |
|     | 5.2.1                                                                                                                                            | MIPI I3C SM slave interface . . . . . . . . .                                                                                                    | . 22     |
|     | 5.2.2                                                                                                                                            | MIPI I3C SM CCC supported commands                                                                                                               | . 22     |
|     | 5.3                                                                                                                                              | I²C/I3C coexistence in LSM6DSOX . . . . . . .                                                                                                    | .24      |
|     | 5.4                                                                                                                                              | Master I²C interface . . . . . . . . . . . . . . . . . . . .                                                                                     | .25      |
|     | 5.5 Auxiliary SPI interface. .                                                                                                                   | . . . . . . . . . . . . . . . . .                                                                                                                | .25      |
| 6   | Functionality . . . . . . . . . . . . .                                                                                                          | . . . . . . . . . . . . . . . . .                                                                                                                | . .26    |
|     | 6.1 Operating modes. . .                                                                                                                         | . . . . . . . . . . . . . . . . . . . .                                                                                                          | .26      |
|     | 6.2                                                                                                                                              | Accelerometer power modes. . . . . . . . . . . . .                                                                                               | .26      |
|     |                                                                                                                                                  | 6.2.1 Accelerometer ultralow-power mode. .                                                                                                       | . 26     |

<!-- image -->

7

8

9

## LSM6DSOX

Contents

| 6.3                                                                                                             | Gyroscope power modes . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                        | Gyroscope power modes . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                        | . .26   |
|-----------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------|---------|
| 6.4                                                                                                             | Block diagram of filters . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                     | Block diagram of filters . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                     | . .27   |
|                                                                                                                 | 6.4.1                                                                                                                  | Block diagrams of the accelerometer filters. . . . . . .                                                               | . . 27  |
|                                                                                                                 | 6.4.2                                                                                                                  | Block diagrams of the gyroscope filters . . . . . . . . . .                                                            | . . 30  |
| 6.5                                                                                                             | OIS . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | OIS . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | . .32   |
|                                                                                                                 | 6.5.1                                                                                                                  | Enabling OIS functionality and connection schemes.                                                                     | . . 32  |
| 6.6                                                                                                             | FIFO . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | FIFO . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . .35   |
|                                                                                                                 | 6.6.1                                                                                                                  | Bypass mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                  | . . 35  |
|                                                                                                                 | 6.6.2                                                                                                                  | FIFO mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                | . . 36  |
|                                                                                                                 | 6.6.3                                                                                                                  | Continuous mode . . . . . . . . . . . . . . . . . . . . . . . . . .                                                    | . . 36  |
|                                                                                                                 | 6.6.4                                                                                                                  | Continuous-to-FIFO mode. . . . . . . . . . . . . . . . . . . .                                                         | . . 36  |
|                                                                                                                 | 6.6.5                                                                                                                  | Bypass-to-continuous mode . . . . . . . . . . . . . . . . . .                                                          | . . 36  |
|                                                                                                                 | 6.6.6                                                                                                                  | Bypass-to-FIFO mode. . . . . . . . . . . . . . . . . . . . . . .                                                       | . . 37  |
|                                                                                                                 | 6.6.7                                                                                                                  | FIFO reading procedure . . . . . . . . . . . . . . . . . . . . .                                                       | . . 37  |
| Application hints . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | Application hints . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | Application hints . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . .38   |
| 7.1                                                                                                             | LSM6DSOX electrical connections in Mode 1. . . . . . .                                                                 | . .                                                                                                                    | . .38   |
| 7.2                                                                                                             | LSM6DSOX electrical connections in Mode 2. .                                                                           | . . . . . . .                                                                                                          | . .39   |
| 7.3                                                                                                             | LSM6DSOX electrical connections in Mode 3 and Mode 4 . . . . . . . . . . . .                                           | LSM6DSOX electrical connections in Mode 3 and Mode 4 . . . . . . . . . . . .                                           | . .40   |
| Register mapping. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                     | Register mapping. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                            | Register mapping. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                            | . .43   |
| Register description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | Register description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                 | Register description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                 | . .46   |
| 9.1                                                                                                             | FUNC_CFG_ACCESS (01h) . . . . . .                                                                                      | . . . . . . . . . . . . . . . . .                                                                                      | . .46   |
| 9.2                                                                                                             | PIN_CTRL (02h) . . . . .                                                                                               | . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                | . .46   |
| 9.3                                                                                                             | S4S_TPH_L (04h). . . . . . . . . .                                                                                     | . . . . . . . . . . . . . . . . . . . . . .                                                                            | . .47   |
| 9.4                                                                                                             | S4S_TPH_H (05h) . . . . . . . . . . . . . . . . . . . . .                                                              | . . . . . . . . . .                                                                                                    | . .47   |
| 9.5                                                                                                             | S4S_RR (06h) . . . . . . . . . . . . . . . . . . . .                                                                   | . . . . . . . . . . . . . . .                                                                                          | . .47   |
| 9.6                                                                                                             | FIFO_CTRL1 (07h). . . . .                                                                                              | . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                    | . .48   |
| 9.7                                                                                                             | FIFO_CTRL2 (08h). . . . . . .                                                                                          | . . . . . . . . . . . . . . . . . . . . . . . .                                                                        | . .48   |
| 9.8                                                                                                             | FIFO_CTRL3 (09h). . . . . . . . . . .                                                                                  | . . . . . . . . . . . . . . . . . . . .                                                                                | . .49   |
| 9.9                                                                                                             | FIFO_CTRL4 (0Ah). . . . .                                                                                              | . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                    | . .50   |
| 9.10                                                                                                            | COUNTER_BDR_REG1 (0Bh) . . . . .                                                                                       | . . . . . . . . . . . . . . . .                                                                                        | . .51   |
| 9.11                                                                                                            | COUNTER_BDR_REG2 (0Ch) . . . . .                                                                                       | . . . . . . . . . . . . . . . .                                                                                        | . .51   |
| 9.12                                                                                                            | INT1_CTRL (0Dh). . . . . . .                                                                                           | . . . . . . . . . . . . . . . . . . . . . . . . .                                                                      | . .52   |
| 9.14                                                                                                            | WHO_AM_I (0Fh) . . .                                                                                                   | . . . . . . . . . . . . . . . . . . . .                                                                                | . .53   |
|                                                                                                                 | . . . . . . . . .                                                                                                      | . . . . . . . . .                                                                                                      |         |
| 9.15                                                                                                            | CTRL1_XL (10h)                                                                                                         | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                      | . .54   |
| 9.16                                                                                                            | CTRL2_G (11h) .                                                                                                        | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                      | . .55   |

<!-- image -->

## LSM6DSOX

Contents

|   9.17 | CTRL3_C (12h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | . .56    |
|--------|-----------------------------------------------------------------------------------------------------------------------------------|----------|
|   9.18 | CTRL4_C (13h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | . .57    |
|   9.19 | CTRL5_C (14h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | . .58    |
|   9.2  | CTRL6_C (15h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | . .59    |
|   9.21 | CTRL7_G (16h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . .60    |
|   9.22 | CTRL8_XL (17h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . .61    |
|   9.23 | CTRL9_XL (18h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . .63    |
|   9.24 | CTRL10_C (19h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | . .63    |
|   9.25 | ALL_INT_SRC (1Ah) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         | . .64    |
|   9.26 | WAKE_UP_SRC (1Bh). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .            | . .65    |
|   9.27 | TAP_SRC (1Ch) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | . .66    |
|   9.28 | D6D_SRC (1Dh) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | . .67    |
|   9.29 | STATUS_REG (1Eh). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         | . .67    |
|   9.3  | OUT_TEMP_L (20h), OUT_TEMP_H (21h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                             | . .68    |
|   9.31 | OUTX_L_G (22h) and OUTX_H_G (23h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                           | . .68    |
|   9.32 | OUTY_L_G (24h) and OUTY_H_G (25h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                           | . .69    |
|   9.33 | OUTZ_L_G (26h) and OUTZ_H_G (27h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                          | . .69    |
|   9.34 | OUTX_L_A (28h) and OUTX_H_A (29h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                         | . .70    |
|   9.35 | OUTY_L_A (2Ah) and OUTY_H_A (2Bh) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                           | . .70    |
|   9.36 | OUTZ_L_A (2Ch) and OUTZ_H_A (2Dh) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                           | . .71    |
|   9.37 | EMB_FUNC_STATUS_MAINPAGE (35h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                              | . .71    |
|   9.38 | FSM_STATUS_A_MAINPAGE (36h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                         | . .72    |
|   9.39 | FSM_STATUS_B_MAINPAGE (37h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                         | . .72    |
|   9.4  | MLC_STATUS_MAINPAGE (38h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                      | . .73    |
|   9.41 | STATUS_MASTER_MAINPAGE (39h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                           | . .73    |
|   9.42 | FIFO_STATUS1 (3Ah) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | . .73    |
|   9.43 | FIFO_STATUS2 (3Bh) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | . .74    |
|   9.44 | TIMESTAMP0 (40h), TIMESTAMP1 (41h), TIMESTAMP2 (42h), and TIMESTAMP3                                                              | (43h) 75 |
|   9.45 | UI_STATUS_REG_OIS (49h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                 | . .75    |
|   9.46 | UI_OUTX_L_G_OIS (4Ah) and UI_OUTX_H_G_OIS (4Bh) . . . . . . . . . . . . . . . . . . . .                                           | . .76    |
|   9.47 | UI_OUTY_L_G_OIS (4Ch) and UI_OUTY_H_G_OIS (4Dh) . . . . . . . . . . . . . . . . . . . .                                           | . .76    |
|   9.48 | UI_OUTZ_L_G_OIS (4Eh) and UI_OUTZ_H_G_OIS (4Fh) . . . . . . . . . . . . . . . . . . . .                                           | . .77    |
|   9.49 | UI_OUTX_L_A_OIS (50h) and UI_OUTX_H_A_OIS (51h) . . . . . . . . . . . . . . . . . . . . .                                         | . .77    |
|   9.5  | UI_OUTY_L_A_OIS (52h) and UI_OUTY_H_A_OIS (53h) . . . . . . . . . . . . . . . . . . . . .                                         | . .78    |
|   9.51 | UI_OUTZ_L_A_OIS (54h) and UI_OUTZ_H_A_OIS (55h) . . . . . . . . . . . . . . . . . . . . .                                         | . .78    |
|   9.52 | TAP_CFG0 (56h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | . .79    |

<!-- image -->

10

11

## LSM6DSOX

Contents

| 9.53   | TAP_CFG1 (57h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | .80   |
|--------|----------------------------------------------------------------------------------------------------|-------|
| 9.54   | TAP_CFG2 (58h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | .80   |
| 9.55   | TAP_THS_6D (59h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | .81   |
| 9.56   | INT_DUR2 (5Ah). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | .82   |
| 9.57   | WAKE_UP_THS (5Bh) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | .82   |
| 9.58   | WAKE_UP_DUR (5Ch) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .            | .83   |
| 9.59   | FREE_FALL (5Dh) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | .84   |
| 9.60   | MD1_CFG (5Eh) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | .85   |
| 9.61   | MD2_CFG (5Fh) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | .86   |
| 9.62   | S4S_ST_CMD_CODE (60h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                | .87   |
| 9.63   | S4S_DT_REG (61h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | .87   |
| 9.64   | I3C_BUS_AVB (62h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | .87   |
| 9.65   | INTERNAL_FREQ_FINE (63h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                 | .88   |
| 9.66   | UI_INT_OIS (6Fh). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | .88   |
| 9.67   | UI_CTRL1_OIS (70h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | .89   |
| 9.68   | UI_CTRL2_OIS (71h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | .90   |
| 9.69   | UI_CTRL3_OIS (72h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | .91   |
| 9.70   | X_OFS_USR (73h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | .92   |
| 9.71   | Y_OFS_USR (74h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | .92   |
| 9.72   | Z_OFS_USR (75h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | .92   |
| 9.73   | FIFO_DATA_OUT_TAG (78h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                | .93   |
| 9.74   | FIFO_DATA_OUT_X_L (79h) and FIFO_DATA_OUT_X_H (7Ah)                                                | .94   |
| 9.75   | FIFO_DATA_OUT_Y_L (7Bh) and FIFO_DATA_OUT_Y_H (7Ch)                                                | .94   |
| 9.76   | FIFO_DATA_OUT_Z_L (7Dh) and FIFO_DATA_OUT_Z_H (7Eh)                                                | .94   |
| SPI2   | register mapping . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | . .95 |
|        | SPI2 register description. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | .96   |
| 11.1   | SPI2_WHO_AM_I (0Fh). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           | .96   |
| 11.2   | SPI2_STATUS_REG_OIS (1Eh) . . . . . . . . . . . . . . . . . . . . . . . . . . . .                  | .96   |
| 11.3   | SPI2_OUT_TEMP_L (20h) and SPI2_OUT_TEMP_H (21h). . . . .                                           | .96   |
| 11.4   | SPI2_OUTX_L_G_OIS (22h) and SPI2_OUTX_H_G_OIS (23h) .                                              | .97   |
| 11.5   | SPI2_OUTY_L_G_OIS (24h) and SPI2_OUTY_H_G_OIS (25h) .                                              | .97   |
| 11.6   | SPI2_OUTZ_L_G_OIS (26h) and SPI2_OUTZ_H_G_OIS (27h) .                                              | .98   |
| 11.7   | SPI2_OUTX_L_A_OIS (28h) and SPI2_OUTX_H_A_OIS (29h) .                                              | .98   |
| 11.8   | SPI2_OUTY_L_A_OIS (2Ah) and SPI2_OUTY_H_A_OIS (2Bh) .                                              | .99   |
| 11.9   | SPI2_OUTZ_L_A_OIS (2Ch) and SPI2_OUTZ_H_A_OIS (2Dh) .                                              | .99   |
| 11.10  | SPI2_INT_OIS (6Fh) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | .100  |

<!-- image -->

| 11.11                                                                                  | SPI2_CTRL1_OIS (70h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | .101   |
|----------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|--------|
| 11.12                                                                                  | SPI2_CTRL2_OIS (71h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | .102   |
| 11.13                                                                                  | SPI2_CTRL3_OIS (72h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | .103   |
| 12 Embedded functions register mapping. .                                              | . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                        | 104    |
| 13 Embedded functions register description . . . . . . . . . . . . . . . . . . . . . . | . . . . .                                                                                                      | 106    |
| 13.1                                                                                   | PAGE_SEL (02h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | .106   |
| 13.2                                                                                   | EMB_FUNC_EN_A (04h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           | .106   |
| 13.3                                                                                   | EMB_FUNC_EN_B (05h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           | .107   |
| 13.4                                                                                   | PAGE_ADDRESS (08h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | .107   |
| 13.5                                                                                   | PAGE_VALUE (09h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | .108   |
| 13.6                                                                                   | EMB_FUNC_INT1 (0Ah) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | .108   |
| 13.7                                                                                   | FSM_INT1_A (0Bh) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | .109   |
| 13.8                                                                                   | FSM_INT1_B (0Ch) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | . 110  |
| 13.9                                                                                   | MLC_INT1 (0Dh). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | . 111  |
| 13.10                                                                                  | EMB_FUNC_INT2 (0Eh) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | . 112  |
| 13.11                                                                                  | FSM_INT2_A (0Fh). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . 113  |
| 13.12                                                                                  | FSM_INT2_B (10h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . 114  |
| 13.13                                                                                  | MLC_INT2 (11h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . 115  |
| 13.14                                                                                  | EMB_FUNC_STATUS (12h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .              | . 116  |
| 13.15                                                                                  | FSM_STATUS_A (13h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . 116  |
| 13.16                                                                                  | FSM_STATUS_B (14h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . 117  |
| 13.17                                                                                  | MLC_STATUS (15h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | . 117  |
| 13.18                                                                                  | PAGE_RW (17h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | . 118  |
| 13.19                                                                                  | EMB_FUNC_FIFO_CFG (44h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                | . 118  |
| 13.20                                                                                  | FSM_ENABLE_A (46h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         | . 119  |
| 13.21                                                                                  | FSM_ENABLE_B (47h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         | . 119  |
| 13.22                                                                                  | FSM_LONG_COUNTER_L (48h) and FSM_LONG_COUNTER_H (49h).                                                         | .120   |
| 13.23                                                                                  | FSM_LONG_COUNTER_CLEAR (4Ah) . . . . . . . . . . . . . . . . . . . . . . . . . . . .                           | .120   |
| 13.24                                                                                  | FSM_OUTS1 (4Ch) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | .121   |
| 13.25                                                                                  | FSM_OUTS2 (4Dh) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | .121   |
| 13.26                                                                                  | FSM_OUTS3 (4Eh). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | .122   |
| 13.27                                                                                  | FSM_OUTS4 (4Fh). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | .122   |
| 13.28                                                                                  | FSM_OUTS5 (50h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | .123   |
| 13.29                                                                                  | FSM_OUTS6 (51h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | .123   |
| 13.30                                                                                  | FSM_OUTS7 (52h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | .124   |
| 13.31                                                                                  | FSM_OUTS8 (53h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | .124   |

<!-- image -->

14

15

## LSM6DSOX

Contents

| 13.32   | FSM_OUTS9 (54h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                   | . . . . . .                                                                                              | .125   |
|---------|----------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|--------|
| 13.33   | FSM_OUTS10 (55h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                | . . . .                                                                                                  | .125   |
| 13.34   | FSM_OUTS11 (56h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | FSM_OUTS11 (56h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | .126   |
| 13.35   | FSM_OUTS12 (57h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | FSM_OUTS12 (57h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | .126   |
| 13.36   | FSM_OUTS13 (58h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                | . . . .                                                                                                  | .127   |
| 13.37   | FSM_OUTS14 (59h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | .                                                                                                        | .127   |
| 13.38   | FSM_OUTS15 (5Ah) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                         | . . . . . . . .                                                                                          | .128   |
| 13.39   | FSM_OUTS16 (5Bh) . . . . . . . . . . . . . . . . . . . .                                                 | . . . . . . . . . . . . . . . . . . . .                                                                  | .128   |
| 13.40   | EMB_FUNC_ODR_CFG_B (5Fh). . . . . . . . . . .                                                            | . . . . . . . . . . . . . . . . . . .                                                                    | .129   |
| 13.41   | EMB_FUNC_ODR_CFG_C (60h). . . . . . . . . . . . . .                                                      | . . . . . . . . . . . . . . . .                                                                          | .129   |
| 13.42   | STEP_COUNTER_L (62h) and STEP_COUNTER_H (63h) . . . . . . . . . .                                        | STEP_COUNTER_L (62h) and STEP_COUNTER_H (63h) . . . . . . . . . .                                        | .130   |
| 13.43   | EMB_FUNC_SRC (64h). . . . . . . . .                                                                      | . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                | .130   |
| 13.44   | EMB_FUNC_INIT_A (66h). . . . . . . . . . . . .                                                           | . . . . . . . . . . . . . . . . . . . . . . .                                                            | .131   |
| 13.45   | EMB_FUNC_INIT_B (67h). . . . . . . . . . . . .                                                           | . . . . . . . . . . . . . . . . . . . . . . .                                                            | .131   |
| 13.46   | MLC0_SRC (70h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                     | . . . . . . . .                                                                                          | .131   |
| 13.47   | MLC1_SRC (71h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                   | . . . . . . .                                                                                            | .132   |
| 13.48   | MLC2_SRC (72h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | MLC2_SRC (72h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | .132   |
| 13.49   | MLC3_SRC (73h) . . . . . . . . . . . . . . . . . . . . . . . .                                           | . . . . . . . . . . . . . . . . . . .                                                                    | .132   |
| 13.50   | MLC4_SRC (74h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .               | . . . . .                                                                                                | .133   |
| 13.51   | MLC5_SRC (75h) . . . . . .                                                                               | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                | .133   |
| 13.52   | MLC6_SRC (76h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .               | . . . . .                                                                                                | .133   |
| 13.53   | MLC7_SRC (77h) . . . . . . . . . . . . . . . . . . . . . . . .                                           | . . . . . . . . . . . . . . . . . . .                                                                    | .133   |
|         | Embedded advanced features pages. . . . . . . . . . . .                                                  | . . . . . . . . . . . . . . . .                                                                          | . 134  |
|         | Embedded advanced features register description . . . . . . . . . . . .                                  | . .                                                                                                      | . 136  |
| 15.1    | Page 0                                                                                                   | - embedded advanced features registers . . . . . . . . . . . . . . . . .                                 | .136   |
|         | 15.1.1                                                                                                   | MAG_SENSITIVITY_L (BAh) and MAG_SENSITIVITY_H (BBh) .                                                    | . 136  |
|         | 15.1.2                                                                                                   | MAG_OFFX_L (C0h) and MAG_OFFX_H (C1h). . . . . . . . . . . . . .                                         | . 137  |
|         | 15.1.3                                                                                                   | MAG_OFFY_L (C2h) and MAG_OFFY_H (C3h). . . . . . . . . . . . . .                                         | . 137  |
|         | 15.1.4                                                                                                   | MAG_OFFZ_L (C4h) and MAG_OFFZ_H (C5h) . . . . . . . . . . . . . .                                        | . 138  |
|         | 15.1.5                                                                                                   | MAG_SI_XX_L (C6h) and MAG_SI_XX_H (C7h) . . . . . . . . . . . . .                                        | . 138  |
|         | 15.1.6                                                                                                   | MAG_SI_XY_L (C8h) and MAG_SI_XY_H (C9h) . . . . . . . . . . . . .                                        | . 139  |
|         | 15.1.7                                                                                                   | MAG_SI_XZ_L (CAh) and MAG_SI_XZ_H (CBh) . . . . . . . . . . . . .                                        | . 139  |
|         | 15.1.8                                                                                                   | MAG_SI_YY_L (CCh) and MAG_SI_YY_H (CDh) . . . . . . . . . . . .                                          | . 140  |
|         | 15.1.9                                                                                                   | MAG_SI_YZ_L (CEh) and MAG_SI_YZ_H (CFh) . . . . . . . . . . . . .                                        | . 140  |
|         | 15.1.10                                                                                                  | MAG_SI_ZZ_L (D0h) and MAG_SI_ZZ_H (D1h) . . . . . . . . . . . . .                                        | . 141  |
|         | 15.1.11                                                                                                  | MAG_CFG_A (D4h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                    | . 142  |

<!-- image -->

## LSM6DSOX

Contents

|             | 15.1.12                                                              | MAG_CFG_B (D5h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | . . 142   |
|-------------|----------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|-----------|
| 15.2        | Page 1 - embedded advanced features registers                        | . . . . . . . . . . . . . . . . . . . . . . . . . .                                                              | . .143    |
|             | 15.2.1                                                               | FSM_LC_TIMEOUT_L (7Ah) and FSM_LC_TIMEOUT_H (7Bh). . . . . . . . . . .                                           | . . 143   |
|             | 15.2.2                                                               | FSM_PROGRAMS (7Ch) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .               | . . 143   |
|             | 15.2.3                                                               | FSM_START_ADD_L (7Eh) and FSM_START_ADD_H (7Fh) . . . . . . . . . . . .                                          | . . 144   |
|             | 15.2.4                                                               | PEDO_CMD_REG (83h). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .              | . . 144   |
|             | 15.2.5                                                               | PEDO_DEB_STEPS_CONF (84h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                      | . . 144   |
|             | 15.2.6                                                               | PEDO_SC_DELTAT_L (D0h) and PEDO_SC_DELTAT_H (D1h) . . . . . . . . . .                                            | . . 145   |
|             | 15.2.7                                                               | MLC_MAG_SENSITIVITY_L (E8h) and MLC_MAG_SENSITIVITY_H (E9h) .                                                    | . . 145   |
| 16          | Sensor hub register mapping . . . . . . . .                          | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                          | . 146     |
| 17          | Sensor hub register description. . . . . . . . .                     | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                | . 147     |
| 17.1        |                                                                      | SENSOR_HUB_1 (02h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . .147    |
|             | 17.2                                                                 | SENSOR_HUB_2 (03h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . .147    |
| 17.3        |                                                                      | SENSOR_HUB_3 (04h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . .147    |
| 17.4        |                                                                      | SENSOR_HUB_4 (05h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . .148    |
|             | 17.5                                                                 | SENSOR_HUB_5 (06h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . .148    |
| 17.6        |                                                                      | SENSOR_HUB_6 (07h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . .148    |
|             | 17.7                                                                 | SENSOR_HUB_7 (08h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . .149    |
| 17.8        |                                                                      | SENSOR_HUB_8 (09h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . .149    |
| 17.9        |                                                                      | SENSOR_HUB_9 (0Ah). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | . .149    |
| 17.10       | SENSOR_HUB_10                                                        | (0Bh). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                 | . .150    |
| 17.11       | SENSOR_HUB_11                                                        | (0Ch). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                 | . .150    |
| 17.12       | SENSOR_HUB_12 (0Dh). . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . . . . . .                                                                        | . .150    |
| 17.13       | SENSOR_HUB_13 (0Eh). . . .                                           | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                              | . .151    |
| 17.14       | SENSOR_HUB_14 (0Fh). . .                                             | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                            | . .151    |
| 17.15       | SENSOR_HUB_15 (10h) . . . . . .                                      | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                  | . .151    |
| 17.16       | SENSOR_HUB_16 (11h) . . . . . . . . . . . .                          | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                              | . .152    |
| 17.17       | SENSOR_HUB_17 (12h) . . . . . . . . . .                              | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                          | . .152    |
| 17.18       | SENSOR_HUB_18 (13h) . .                                              | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                          | . .152    |
| 17.19       | MASTER_CONFIG (14h). . . . .                                         | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                | . .153    |
| 17.20       | SLV0_ADD (15h). . . . . .                                            | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                    | . .154    |
| 17.21       | SLV0_SUBADD (16h). . . .                                             | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                        | . .154    |
| 17.22       | SLV0_CONFIG (17h) . . . . . . . . . . . . . . . . .                  | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                  | . .154    |
|             | . . SLV1_SUBADD .                                                    | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                    | . .155    |
| 17.23 17.24 | SLV1_ADD (18h). . . .                                                | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                    | . .155    |
| 17.25       | (19h). SLV1_CONFIG (1Ah) . .                                         | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                    | . .155    |

<!-- image -->

## LSM6DSOX

| 17.26                                                                                      | SLV2_ADD (1Bh) . . . . . . . . . . .                                                       | . .156   |
|--------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------|----------|
| 17.27                                                                                      | SLV2_SUBADD (1Ch) . . . . . . .                                                            | . .156   |
| 17.28                                                                                      | SLV2_CONFIG (1Dh) . . . . . . . .                                                          | . .156   |
| 17.29                                                                                      | SLV3_ADD (1Eh) . . . . . . . . . . .                                                       | . .157   |
| 17.30                                                                                      | SLV3_SUBADD (1Fh). . . . . . . .                                                           | . .157   |
| 17.31                                                                                      | SLV3_CONFIG (20h) . . . . . . . .                                                          | . .157   |
| 17.32                                                                                      | DATAWRITE_SLV0 (21h). . . . .                                                              | . .158   |
| 17.33                                                                                      | STATUS_MASTER (22h) . . . . .                                                              | . .158   |
| 18                                                                                         | Soldering information. . . . . . . . . . .                                                 | . 159    |
| 19                                                                                         | Package information. . . . . . . . . . . .                                                 | . 160    |
| 19.1                                                                                       | LGA-14L package information.                                                               | . .160   |
| 19.2                                                                                       | LGA-14 packing information . .                                                             | . .161   |
| Revision history . . . . . . . . . . . . . .                                               | . . . . . . .                                                                              | . 163    |
| List of tables . . . . . . . . . . . . . . . . .                                           | . . . . . . .                                                                              | . 172    |
| List of figures. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | List of figures. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . 181    |

<!-- image -->

## List of tables

| Table 1.            | Pin description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                             | . 9   |
|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------|
| Table 2.            | Mechanical characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                  | 10    |
| Table 3.            | Electrical characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                              | 12    |
| Table 4.            | Temperature sensor characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                      | 12    |
| Table 5.            | SPI slave timing values (in mode 3) . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                     | 13    |
| Table 6.            | I²C slave timing values . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                               | 14    |
| Table 7.            | Absolute maximum ratings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                    | 15    |
| Table 8.            | Serial interface pin description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                | 17    |
| Table 9.            | I²C terminology . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                             | 17    |
| Table 10.           | SAD+read/write patterns. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                  | 18    |
| Table 11.           | Transfer when master is writing one byte to slave. . . . . . . . . . . . . . . . . . . .                                                                                                          | 18    |
| Table 12.           | Transfer when master is writing multiple bytes to slave . . . . . . . . . . . . . . . .                                                                                                           | 18    |
| Table 13.           | Transfer when master is receiving (reading) one byte of data from slave . . . .                                                                                                                   | 18    |
| Table 14.           | Transfer when master is receiving (reading) multiple bytes of data from slave                                                                                                                     | 18    |
| Table 15.           | MIPI I3C SM CCC commands . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                      | 22    |
| Table 16.           | Master I²C pin details . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                              | 25    |
| Table 17.           | Auxiliary SPI pin details . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                               | 25    |
| Table 18.           | Gyroscope LPF2 bandwidth selection. . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                         | 30    |
| Table 19.           | OIS configurations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                              | 32    |
| Table 20.           | Internal pin status . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                             | 41    |
| Table 21.           | Registers address map. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                  | 43    |
| Table 22.           | FUNC_CFG_ACCESS register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                          | 46    |
| Table 23.           | FUNC_CFG_ACCESS register description . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                              | 46    |
| Table 24.           | PIN_CTRL register. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                | 46    |
| Table 25. Table 26. | PIN_CTRL register description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . S4S_TPH_L register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | 46 47 |
| Table 27.           | S4S_TPH_L register description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                      | 47    |
|                     |                                                                                                                                                                                                   | 47    |
| Table 28.           | S4S_TPH_H register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                  | 47    |
| Table 29.           | S4S_TPH_H register description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . S4S_RR register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | 47    |
| Table 30.           | . S4S_RR register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                             | 47    |
| Table 31. Table 32. | description FIFO_CTRL1 register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                     | 48    |
| Table 33.           | FIFO_CTRL1 register description. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                      | 48    |
| Table 34.           | FIFO_CTRL2 register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                 | 48    |
| Table 35.           | FIFO_CTRL2 register description. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                      | 48    |
| Table 36.           | FIFO_CTRL3 register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                 | 49    |
| Table 37.           | FIFO_CTRL3 register description. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                      | 49    |
| Table 38.           | FIFO_CTRL4 register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                 | 50    |
| Table 39.           | FIFO_CTRL4 register description. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                      | 50    |
| Table 40.           | COUNTER_BDR_REG1 register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                           | 51    |
| Table 41.           | COUNTER_BDR_REG1 register description . . . . . . . . . . . . . . . . . . . . . . .                                                                                                               | 51    |
| Table 42.           | COUNTER_BDR_REG2 register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                           | 51    |
| Table 43.           | COUNTER_BDR_REG2 register description . . . . . . . . . . . . . . . . . . . . . . .                                                                                                               | 51    |
| Table 44.           | INT1_CTRL register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                | 52    |
| Table 45.           | INT1_CTRL register description. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                     | 52    |
| Table 46.           | INT2_CTRL register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                | 53    |
| Table 47.           | INT2_CTRL register description. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                     | 53    |
| Table 48.           | WhoAmI register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                               | 53    |
| Table 49.           | CTRL1_XL register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                 | 54    |
| Table 50.           | CTRL1_XL register description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                     | 54    |
| Table 51.           | Accelerometer ODR register setting . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                                      | 54    |
| Table 52. Table 53. | Accelerometer full-scale selection . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . CTRL2_G register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | 54 55 |

<!-- image -->

## LSM6DSOX

| Table 54.             | CTRL2_G register description . . . . . . . . . . . . . .                                                              | 55    |
|-----------------------|-----------------------------------------------------------------------------------------------------------------------|-------|
| Table 55.             | Gyroscope ODR configuration setting. . . . . . . . .                                                                  | 55    |
| Table 56.             | CTRL3_C register . . . . . . . . . . . . . . . . . . . . . .                                                          | 56    |
| Table 57.             | CTRL3_C register description . . . . . . . . . . . . . .                                                              | 56    |
| Table 58.             | CTRL4_C register . . . . . . . . . . . . . . . . . . . . . .                                                          | 57    |
| Table 59.             | CTRL4_C register description . . . . . . . . . . . . . .                                                              | 57    |
| Table 60.             | CTRL5_C register . . . . . . . . . . . . . . . . . . . . . .                                                          | 58    |
| Table 61.             | CTRL5_C register description . . . . . . . . . . . . . .                                                              | 58    |
| Table 62.             | Angular rate sensor self-test mode selection . . . .                                                                  | 58    |
| Table 63.             | Linear acceleration sensor self-test mode selection                                                                   | 58    |
| Table 64.             | CTRL6_C register . . . . . . . . . . . . . . . . . . . . . .                                                          | 59    |
| Table 65.             | CTRL6_C register description . . . . . . . . . . . . . .                                                              | 59    |
| Table 66.             | Trigger mode selection . . . . . . . . . . . . . . . . . . .                                                          | 59    |
| Table 67.             | Gyroscope LPF1 bandwidth selection. . . . . . . . .                                                                   | 59    |
| Table 68.             | CTRL7_G register . . . . . . . . . . . . . . . . . . . . . .                                                          | 60    |
| Table 69.             | CTRL7_G register description . . . . . . . . . . . . . .                                                              | 60    |
| Table 70.             | CTRL8_XL register . . . . . . . . . . . . . . . . . . . . .                                                           | 61    |
| Table 71.             | CTRL8_XL register description . . . . . . . . . . . . .                                                               | 61    |
| Table 72.             | Accelerometer bandwidth configurations . . . . . . .                                                                  | 61    |
| Table 73.             | CTRL9_XL register . . . . . . . . . . . . . . . . . . . . .                                                           | 63    |
| Table 74.             | CTRL9_XL register description . . . . . . . . . . . . .                                                               | 63    |
| Table 75.             | CTRL10_C register . . . . . . . . . . . . . . . . . . . . .                                                           | 63    |
| Table 76.             | CTRL10_C register description . . . . . . . . . . . . .                                                               | 63    |
| Table 77.             | ALL_INT_SRC register . . . . . . . . . . . . . . . . . . .                                                            | 64    |
| Table 78.             | ALL_INT_SRC register description. . . . . . . . . . .                                                                 | 64    |
| Table 79.             | WAKE_UP_SRC register . . . . . . . . . . . . . . . . .                                                                | 65    |
| Table 80.             | WAKE_UP_SRC register description . . . . . . . . .                                                                    | 65    |
| Table 81. Table 82.   | TAP_SRC register . . . . . . . . . . . . . . . . . . . . . . TAP_SRC register description . . . . . . . . . . . . . . | 66    |
| Table 83.             | D6D_SRC register . . . . . . . . . . . . . . . . . . . . . .                                                          | 66 67 |
| Table 84.             | D6D_SRC register description . . . . . . . . . . . . . .                                                              | 67    |
|                       | STATUS_REG register . . . . . . . . . . . . . . . . . . .                                                             | 67    |
| Table 85. Table 86.   | STATUS_REG register description . . . . . . . . . . .                                                                 | 67    |
| Table 87.             | OUT_TEMP_L register . . . . . . . . . . . . . . . . . . .                                                             | 68    |
| Table 88.             | OUT_TEMP_H register. . . . . . . . . . . . . . . . . . .                                                              | 68    |
| Table 89.             | OUT_TEMP register description. . . . . . . . . . . . .                                                                | 68    |
| Table 90.             | OUTX_L_G register . . . . . . . . . . . . . . . . . . . . .                                                           | 68    |
| Table 91.             | OUTX_H_G register. . . . . . . . . . . . . . . . . . . . .                                                            | 68    |
| Table 92.             | OUTX_H_G register description. . . . . . . . . . . . .                                                                | 68    |
| Table 93.             | OUTY_L_G register . . . . . . . . . . . . . . . . . . . . .                                                           | 69    |
| Table 94.             | OUTY_H_G register. . . . . . . . . . . . . . . . . . . . .                                                            | 69    |
| Table 95.             | OUTY_H_G register description. . . . . . . . . . . . .                                                                | 69    |
| Table 96.             | OUTZ_L_G register . . . . . . . . . . . . . . . . . . . . .                                                           | 69    |
| Table 97.             | OUTZ_H_G register . . . . . . . . . . . . . . . . . . . . .                                                           | 69    |
| Table 98.             | OUTZ_H_G register description. . . . . . . . . . . . .                                                                | 69    |
| Table 99.             | OUTX_L_A register . . . . . . . . . . . . . . . . . . . . .                                                           | 70    |
| Table 100.            | OUTX_H_A register . . . . . . . . . . . . . . . . . . . . .                                                           | 70    |
| Table 101.            | OUTX_H_A register description . . . . . . . . . . . . .                                                               | 70    |
| Table 102.            | OUTY_L_A register . . . . . . . . . . . . . . . . . . . . .                                                           | 70    |
| Table 103.            | OUTY_H_A register . . . . . . . . . . . . . . . . . . . . .                                                           | 70    |
| Table 104.            | OUTY_H_A register description . . . . . . . . . . . . .                                                               | 70    |
| Table 105.            | OUTZ_L_A register . . . . . . . . . . . . . . . . . . . . .                                                           | 71    |
| Table 106.            | OUTZ_H_A register . . . . . . . . . . . . . . . . . . . . .                                                           | 71    |
| Table 107. Table 108. | OUTZ_H_A register description . . . . . . . . . . . . . EMB_FUNC_STATUS_MAINPAGE register . . . .                     | 71 71 |

DS12814 - Rev 4

<!-- image -->

## LSM6DSOX

| Table 109.            | EMB_FUNC_STATUS_MAINPAGE register description                                                                                | 71    |
|-----------------------|------------------------------------------------------------------------------------------------------------------------------|-------|
| Table 110.            | FSM_STATUS_A_MAINPAGE register . . . . . . . . .                                                                             | 72    |
| Table 111.            | FSM_STATUS_A_MAINPAGE register description .                                                                                 | 72    |
| Table 112.            | FSM_STATUS_B_MAINPAGE register . . . . . . . . .                                                                             | 72    |
| Table 113.            | FSM_STATUS_B_MAINPAGE register description .                                                                                 | 72    |
| Table 114.            | MLC_STATUS _MAINPAGE register . . . . . . . . . .                                                                            | 73    |
| Table 115.            | MLC_STATUS_MAINPAGE register description . . .                                                                               | 73    |
| Table 116.            | STATUS_MASTER_MAINPAGE register. . . . . . . .                                                                               | 73    |
| Table 117.            | STATUS_MASTER_MAINPAGE register description                                                                                  | 73    |
| Table 118.            | FIFO_STATUS1 register . . . . . . . . . . . . . . . . . . .                                                                  | 73    |
| Table 119.            | FIFO_STATUS1 register description . . . . . . . . . . .                                                                      | 73    |
| Table 120.            | FIFO_STATUS2 register . . . . . . . . . . . . . . . . . . .                                                                  | 74    |
| Table 121.            | FIFO_STATUS2 register description . . . . . . . . . . .                                                                      | 74    |
| Table 122.            | TIMESTAMP output registers . . . . . . . . . . . . . . .                                                                     | 75    |
| Table 123.            | TIMESTAMP output register description . . . . . . . .                                                                        | 75    |
| Table 124.            | UI_STATUS_REG_OIS register . . . . . . . . . . . . . .                                                                       | 75    |
| Table 125.            | UI_STATUS_REG_OIS register description. . . . . .                                                                            | 75    |
| Table 126.            | UI_OUTX_L_G_OIS register . . . . . . . . . . . . . . . .                                                                     | 76    |
| Table 127.            | UI_OUTX_H_G_OIS register. . . . . . . . . . . . . . . .                                                                      | 76    |
| Table 128.            | UI_OUTX_H_G_OIS register description. . . . . . . .                                                                          | 76    |
| Table 129.            | UI_OUTY_L_G_OIS register . . . . . . . . . . . . . . . .                                                                     | 76    |
| Table 130.            | UI_OUTY_H_G_OIS register. . . . . . . . . . . . . . . .                                                                      | 76    |
| Table 131.            | UI_OUTY_H_G_OIS description . . . . . . . . . . . . .                                                                        | 76    |
| Table 132.            | UI_OUTZ_L_G_OIS register . . . . . . . . . . . . . . . .                                                                     | 77    |
| Table 133.            | UI_OUTZ_H_G_OIS register. . . . . . . . . . . . . . . . UI_OUTZ_H_G_OIS register                                             | 77    |
| Table 134. Table 135. | description. . . . . . . . UI_OUTX_L_A_OIS register . . . . . . . . . . . . . . . .                                          | 77    |
| Table 136.            | UI_OUTX_H_A_OIS register . . . . . . . . . . . . . . . .                                                                     | 77 77 |
| Table 137.            | UI_OUTX_H_A_OIS register description. . . . . . . .                                                                          | 77    |
| Table 138.            | UI_OUTY_L_A_OIS register . . . . . . . . . . . . . . . .                                                                     | 78    |
| Table 139.            | UI_OUTY_H_A_OIS register . . . . . . . . . . . . . . . .                                                                     | 78    |
| Table 140.            | UI_OUTY_H_A_OIS register description. . . . . . . .                                                                          | 78    |
| Table 141.            | UI_OUTZ_L_A_OIS register . . . . . . . . . . . . . . . . UI_OUTZ_H_A_OIS register .                                          | 78 78 |
| Table 142. Table 143. | . . . . . . . . . . . . . . . UI_OUTZ_H_A_OIS register description . . . . . . . .                                           | 78    |
| Table 144.            | TAP_CFG0 register . . . . . . . . . . . . . . . . . . . . . .                                                                | 79    |
| Table 145.            | TAP_CFG0 register description . . . . . . . . . . . . . .                                                                    | 79    |
| Table 146.            | TAP_CFG1 register . . . . . . . . . . . . . . . .                                                                            | 80    |
| Table 147.            | . . . . . . TAP_CFG1 register description . . . . . . . . . . . . . .                                                        | 80    |
| Table 148.            | TAP priority decoding . . . . . . . . . . . . . . . . . . . . .                                                              | 80    |
| Table 149.            | TAP_CFG2 register . . . . . . . . . . . . . . . . . . . . . .                                                                | 80    |
| Table 150.            | TAP_CFG2 register description . . . . . . . . . . . . . .                                                                    | 80    |
| Table 151.            | TAP_THS_6D register . . . . . . . . . . . . . . . . . . . .                                                                  | 81    |
| Table 152.            | TAP_THS_6D register description . . . . . . . . . . . .                                                                      | 81    |
| Table 153.            | Threshold for D4D/D6D function . . . . . . . . . . . . .                                                                     | 81    |
| Table 154.            | INT_DUR2 register. . . . . . . . . . . . . . . . . . . . . . .                                                               | 82    |
| Table 155. Table 156. | WAKE_UP_THS register. . . . . . . . . . . . . . . . . . .                                                                    | 82    |
|                       | INT_DUR2 register description . . . . . . . . . . . . . .                                                                    | 82    |
| Table 157.            | WAKE_UP_THS register description . . . . . . . . . .                                                                         | 82    |
| Table 158.            | WAKE_UP_DUR register . . . . . . . . . . . . . . . . . .                                                                     | 83    |
| Table 159.            | WAKE_UP_DUR register description . . . . . . . . . .                                                                         | 83    |
| Table 160.            | FREE_FALL register . . . . . . . . . . . . . . . . . . . . .                                                                 | 84    |
| Table 161.            | FREE_FALL register description . . . . . . . . . . . . .                                                                     | 84    |
| Table 162. Table 163. | Threshold for free-fall function . . . . . . . . . . . . . . . MD1_CFG register. . . . . . . . . . . . . . . . . . . . . . . | 84 85 |

DS12814 - Rev 4

<!-- image -->

## LSM6DSOX

## List of tables

| Table 164.            | MD1_CFG register description. . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                     | . 85      |
|-----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|
| Table 165.            | MD2_CFG register. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                 | . 86      |
| Table 166.            | MD2_CFG register description. . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                     | . 86      |
| Table 167.            | S4S_ST_CMD_CODE register . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                          | . 87      |
| Table 168.            | S4S_ST_CMD_CODE register description . . . . . . . . . . . . . . . . . .                                                                                              | . 87      |
| Table 169.            | S4S_DT_REG register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . 87      |
| Table 170.            | S4S_DT_REG register description . . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | . 87      |
| Table 171.            | I3C_BUS_AVB register. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . 87      |
| Table 172.            | I3C_BUS_AVB register description. . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | . 87      |
| Table 173.            | INTERNAL_FREQ_FINE register. . . . . . . . . . . . . . . . . . . . . . . . .                                                                                          | . 88      |
| Table 174.            | INTERNAL_FREQ_FINE register description. . . . . . . . . . . . . . . . .                                                                                              | . 88      |
| Table 175.            | UI_INT_OIS register. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                | . 88      |
| Table 176.            | UI_INT_OIS register description. . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                    | . 88      |
| Table 177.            | UI_CTRL1_OIS register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . 89      |
| Table 178.            | UI_CTRL1_OIS register description . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | . 89      |
| Table 179.            | DEN mode selection. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                 | . 89      |
| Table 180.            | UI_CTRL2_OIS register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . 90      |
| Table 181.            | UI_CTRL2_OIS register description . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | . 90      |
| Table 182.            | Gyroscope OIS chain digital LPF1 filter bandwidth selection . . . . . .                                                                                               | . 90      |
| Table 183.            | UI_CTRL3_OIS register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . 91      |
| Table 184.            | UI_CTRL3_OIS register description . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | . 91      |
| Table 185.            | Accelerometer OIS channel full-scale selection . . . . . . . . . . . . . . .                                                                                          | . 91      |
| Table 186.            | Accelerometer OIS channel bandwidth and phase . . . . . . . . . . . . .                                                                                               | . 91      |
| Table 187.            | Self-test nominal output variation . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                  | . 91      |
| Table 188.            | X_OFS_USR register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                  | . 92      |
| Table 189.            | X_OFS_USR register description. . . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | . 92      |
| Table 190.            | Y_OFS_USR register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                  | . 92      |
| Table 191.            | Y_OFS_USR register description. . . . . . . . . . . . . . . . . . . . . . . . .                                                                                       | . 92      |
| Table 192. Table 193. | Z_OFS_USR register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . Z_OFS_USR register description . . . . . . . . . . . . . . . . . . . . . . . . . | . 92 . 92 |
| Table 194.            | FIFO_DATA_OUT_TAG register. . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                         | . 93      |
| Table 195.            | FIFO_DATA_OUT_TAG register description . . . . . . . . . . . . . . . . .                                                                                              | . 93      |
| Table 196.            | FIFO tag. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                           | . 93      |
| Table 197.            | FIFO_DATA_OUT_X_H and FIFO_DATA_OUT_X_L registers . . . .                                                                                                             | . 94      |
| Table 198.            | . FIFO_DATA_OUT_X_H and FIFO_DATA_OUT_X_L register description                                                                                                        | . 94      |
| Table 199.            | FIFO_DATA_OUT_Y_H and FIFO_DATA_OUT_Y_L registers . . . . .                                                                                                           | . 94      |
| Table 200.            | FIFO_DATA_OUT_Y_H and FIFO_DATA_OUT_Y_L register description FIFO_DATA_OUT_Z_L registers . . .                                                                        | . 94      |
| Table 201.            | FIFO_DATA_OUT_Z_H and . .                                                                                                                                             | . 94      |
| Table 202.            | FIFO_DATA_OUT_Z_H and FIFO_DATA_OUT_Z_L register description.                                                                                                         | . 94      |
| Table 203.            | SPI2 register address map . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                   | . 95      |
| Table 205.            | SPI_STATUS_REG_OIS register . . . . . . . . . . . . . . . . . . . . . . . .                                                                                           | .         |
| Table 206.            | . description                                                                                                                                                         | 96        |
| Table 207.            | SPI_STATUS_REG_OIS . . . . . . . . . . . . . . . . . . . . . .                                                                                                        | . 96      |
|                       | SPI2_OUT_TEMP_L register. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                     | . 96 . 96 |
| Table 208. Table 209. | SPI2_OUT_TEMP_H register . . SPI2_OUT_TEMP register description . . . . . . . . . . . . . . . . . . . . .                                                             | . 96      |
| Table 210.            | SPI2_OUTX_L_G_OIS register . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                        | . 97      |
| Table 211.            | SPI2_OUTX_H_G_OIS register . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                        | . 97      |
| Table 212.            | SPI2_OUTX_H_G_OIS register description. . . . . . . . . . . . . . . . . .                                                                                             | . 97      |
| Table 213. Table 214. | SPI2_OUTY_L_G_OIS register . . . . . . . . . . . . . . . . . . . . . . . . . . SPI2_OUTY_H_G_OIS register . . . . . . . . . . . . . . . . . . . . . . . . . .         | . 97 . 97 |
| Table 215.            | SPI2_OUTY_H_G_OIS register description. . . . . . . . . . . . . . . . . .                                                                                             | . 97      |
| Table 216.            | SPI2_OUTZ_L_G_OIS register . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                        | . 98      |
| Table 217.            | SPI2_OUTZ_H_G_OIS register . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                                        | 98        |
| Table 218.            | SPI2_OUTZ_H_G_OIS register description . . . . . . . . . . . . . . . . . .                                                                                            | . . 98    |

DS12814 - Rev 4

<!-- image -->

## LSM6DSOX

## List of tables

| Table 219.            | SPI2_OUTX_L_A_OIS register . . . . . . . . . . . . . . . .                                                                | . 98      |
|-----------------------|---------------------------------------------------------------------------------------------------------------------------|-----------|
| Table 220.            | SPI2_OUTX_H_A_OIS register . . . . . . . . . . . . . . . .                                                                | . 98      |
| Table 221.            | SPI2_OUTX_H_A_OIS register description . . . . . . . .                                                                    | . 98      |
| Table 222.            | SPI2_OUTY_L_A_OIS register . . . . . . . . . . . . . . . .                                                                | . 99      |
| Table 223.            | SPI2_OUTY_H_A_OIS register . . . . . . . . . . . . . . . .                                                                | . 99      |
| Table 224.            | SPI2_OUTY_H_A_OIS register description . . . . . . . .                                                                    | . 99      |
| Table 225.            | SPI2_OUTZ_L_A_OIS register . . . . . . . . . . . . . . . .                                                                | . 99      |
| Table 226.            | SPI2_OUTZ_H_A_OIS register . . . . . . . . . . . . . . . .                                                                | . 99      |
| Table 227.            | SPI2_OUTZ_H_A_OIS register description . . . . . . . .                                                                    | . 99      |
| Table 228.            | SPI_INT_OIS register. . . . . . . . . . . . . . . . . . . . . . .                                                         | 100       |
| Table 229.            | SPI_INT_OIS register description. . . . . . . . . . . . . . .                                                             | 100       |
| Table 230.            | SPI_CTRL1_OIS register . . . . . . . . . . . . . . . . . . . .                                                            | 101       |
| Table 231.            | SPI_CTRL1_OIS register description . . . . . . . . . . . .                                                                | 101       |
| Table 232.            | DEN mode selection. . . . . . . . . . . . . . . . . . . . . . . .                                                         | 101       |
| Table 233.            | SPI_CTRL2_OIS register . . . . . . . . . . . . . . . . . . . .                                                            | 102       |
| Table 234.            | SPI_CTRL2_OIS register description . . . . . . . . . . . .                                                                | 102       |
| Table 235.            | Gyroscope OIS chain digital LPF1 filter bandwidth selection                                                               | 102       |
| Table 236.            | SPI2_CTRL3_OIS register . . . . . . . . . . . . . . . . . . .                                                             | 103       |
| Table 237.            | SPI2_CTRL3_OIS register description . . . . . . . . . . .                                                                 | 103       |
| Table 238.            | Accelerometer OIS channel full-scale selection . . . . .                                                                  | 103       |
| Table 239.            | Register address map - embedded functions . . . . . . .                                                                   | 104       |
| Table 240.            | PAGE_SEL register . . . . . . . . . . . . . . . . . . . . . . . .                                                         | 106       |
| Table 241.            | PAGE_SEL register description . . . . . . . . . . . . . . . .                                                             | 106       |
| Table 242.            | EMB_FUNC_EN_A register. . . . . . . . . . . . . . . . . . .                                                               | 106       |
| Table 243.            | EMB_FUNC_EN_A register description . . . . . . . . . .                                                                    | 106       |
| Table 244.            | EMB_FUNC_EN_B register. . . . . . . . . . . . . . . . . . .                                                               | 107       |
| Table 245.            | EMB_FUNC_EN_B register description . . . . . . . . . .                                                                    | 107       |
| Table 246.            | PAGE_ADDRESS register . . . . . . . . . . . . . . . . . . .                                                               | 107       |
| Table 247.            | PAGE_ADDRESS register description . . . . . . . . . . .                                                                   | 107       |
| Table 248.            | PAGE_VALUE register . . . . . . . . . . . . . . . . . . . . . .                                                           | 108       |
| Table 249.            | PAGE_VALUE register description . . . . . . . . . . . . . . . . .                                                         | 108       |
| Table 250. Table 251. | EMB_FUNC_INT1 register . . . . . . . . . . . . . . . . EMB_FUNC_INT1 register description . . . . . . . . . . .           | 108 108   |
| Table 252.            | FSM_INT1_A register. . . . . . . . . . . . . . . . . . . . . . .                                                          | 109       |
| Table 253.            | FSM_INT1_A register description. . . . . . . . . . . . . . .                                                              | 109       |
| Table 254.            | FSM_INT1_B register. . . . . . . . . . . . . . . . . . . . . . .                                                          | .110      |
| Table 255.            | FSM_INT1_B register description. . . . . . . . . . . . . . .                                                              | .110      |
| Table 256.            | MLC_INT1 register. . . . . . . . . . . . . . . . . . . . . . . . .                                                        | .111      |
| Table 257.            | MLC_INT1 register description . . . . . . . . . . . . . . . .                                                             | .111      |
| Table 258.            | EMB_FUNC_INT2 register . . . . . . . . . . . . . . . . . . .                                                              | .112      |
| Table 259.            | EMB_FUNC_INT2 register description . . . . . . . . . . .                                                                  | .112      |
| Table 260.            | FSM_INT2_A register. . . . . . . . . . . . . . . . . . . . . . .                                                          | .113      |
| Table 261.            | FSM_INT2_A register description. . . . . . . . . . . . . . .                                                              | .113      |
| Table 262.            | FSM_INT2_B register. . . . . . . . . . . . . . . . . . . . . . .                                                          | .114      |
| Table 263.            | FSM_INT2_B register description. . . . . . . . . . . . . . .                                                              | .114      |
| Table 264.            | MLC_INT2 register. . . . . . . . . . . . . . . . . . . . . . . . .                                                        | .115      |
| Table 265.            | MLC_INT2 register description . . . . . . . . . . . . . . . .                                                             | .115      |
| Table 266.            | EMB_FUNC_STATUS register. . . . . . . . . . . . . . . . .                                                                 | .116      |
| Table 267.            | EMB_FUNC_STATUS register description. . . . . . . . .                                                                     | .116      |
| Table 268.            | FSM_STATUS_A register . . . . . . . . . . . . . . . . . . . .                                                             | .116      |
| Table 269. Table 270. | FSM_STATUS_A register description . . . . . . . . . . . . FSM_STATUS_B register . . . . . . . . . . . . . . . . . . . .   | .116 .117 |
| Table 271.            | FSM_STATUS_B register description . . . . . . . . . . . . MLC_STATUS register . . . . . . . . . . . . . . . . . . . . . . | .117 .117 |
| Table 272. Table 273. | MLC_STATUS register description . . . . . . . . . . . . . .                                                               | .117      |

DS12814 - Rev 4

<!-- image -->

## LSM6DSOX

## List of tables

| Table 274.            | PAGE_RW register . . . . . . . . . . . . . . . . . .                                      | .118    |
|-----------------------|-------------------------------------------------------------------------------------------|---------|
| Table 275.            | PAGE_RW register description . . . . . . . . . .                                          | .118    |
| Table 276.            | EMB_FUNC_FIFO_CFG register . . . . . . . . .                                              | .118    |
| Table 277.            | EMB_FUNC_FIFO_CFG register description.                                                   | .118    |
| Table 278.            | FSM_ENABLE_A register . . . . . . . . . . . . . .                                         | .119    |
| Table 279.            | FSM_ENABLE_A register description. . . . . .                                              | .119    |
| Table 280.            | FSM_ENABLE_B register . . . . . . . . . . . . . .                                         | .119    |
| Table 281.            | FSM_ENABLE_B register description. . . . . .                                              | .119    |
| Table 282.            | FSM_LONG_COUNTER_L register . . . . . . .                                                 | 120     |
| Table 283.            | FSM_LONG_COUNTER_L register description                                                   | 120     |
| Table 284.            | FSM_LONG_COUNTER_H register . . . . . . .                                                 | 120     |
| Table 285.            | FSM_LONG_COUNTER_H register description.                                                  | 120     |
| Table 286.            | FSM_LONG_COUNTER_CLEAR register. . .                                                      | 120     |
| Table 287.            | FSM_LONG_COUNTER_CLEAR register description.                                              | 120     |
| Table 288.            | FSM_OUTS1 register . . . . . . . . . . . . . . . . .                                      | 121     |
| Table 289.            | FSM_OUTS1 register description. . . . . . . . .                                           | 121     |
| Table 290.            | FSM_OUTS2 register . . . . . . . . . . . . . . . . .                                      | 121     |
| Table 291.            | FSM_OUTS2 register description. . . . . . . . .                                           | 121     |
| Table 292.            | FSM_OUTS3 register . . . . . . . . . . . . . . . . .                                      | 122     |
| Table 293.            | FSM_OUTS3 register description. . . . . . . . .                                           | 122     |
| Table 294.            | FSM_OUTS4 register . . . . . . . . . . . . . . . . .                                      | 122     |
| Table 295.            | FSM_OUTS4 register description. . . . . . . . .                                           | 122     |
| Table 296.            | FSM_OUTS5 register . . . . . . . . . . . . . . . . .                                      | 123     |
| Table 297.            | FSM_OUTS5 register description. . . . . . . . .                                           | 123     |
| Table 298.            | FSM_OUTS6 register . . . . . . . . . . . . . . . . .                                      | 123     |
| Table 299.            | FSM_OUTS6 register description. . . . . . . . .                                           | 123     |
| Table 300.            | FSM_OUTS7 register . . . . . . . . . . . . . . . . .                                      | 124     |
| Table 301.            | FSM_OUTS7 register description. . . . . . . . .                                           | 124 124 |
| Table 302.            | FSM_OUTS8 register . . . . . . . . . . . . . . . . . FSM_OUTS8 register description.      | 124     |
| Table 303.            | . . . . . . . . FSM_OUTS9 register . . . . . . . . . . . . . . . . .                      | 125     |
| Table 304.            | FSM_OUTS9 register description. . . . . . . . .                                           | 125     |
| Table 305. Table 306. | FSM_OUTS10 register . . . . . . . . . . . . . . . .                                       | 125     |
| Table 307.            | FSM_OUTS10 register description . . . . . . . .                                           | 125     |
| Table 308.            | FSM_OUTS11 register . . . . . . . . . . . . . . . .                                       | 126     |
| Table 309.            | FSM_OUTS11 register description . . . . . . . .                                           | 126     |
| Table 310.            | FSM_OUTS12 register . . . . . . . . . . . . . . . .                                       | 126     |
| Table 311.            | FSM_OUTS12 register description . . . . . . . . . .                                       | 126 127 |
| Table 312.            | FSM_OUTS13 register . . . . . . . . . . . . . .                                           |         |
| Table 313.            | FSM_OUTS13 register description . . . . . . . . . .                                       | 127     |
| Table 314.            | FSM_OUTS14 register . . . . . . . . . . . . . .                                           | 127     |
| Table 315.            | FSM_OUTS14 register description . . . . . . . .                                           | 127     |
| Table 316.            | FSM_OUTS15 register . . . . . . . . . . . . . . . .                                       | 128     |
| Table 317.            | FSM_OUTS15 register description . . . . . . . .                                           | 128     |
| Table 318.            | FSM_OUTS16 register . . . . . . . . . . . . . . . .                                       | 128     |
| Table 319.            | FSM_OUTS16 register description . . . . . . . .                                           | 128     |
| Table 320.            | EMB_FUNC_ODR_CFG_B register . . . . . . .                                                 | 129     |
| Table 321.            | EMB_FUNC_ODR_CFG_B register description                                                   | 129     |
| Table 322.            | EMB_FUNC_ODR_CFG_C register . . . . . . .                                                 | 129     |
| Table 323.            | EMB_FUNC_ODR_CFG_C register description                                                   | 129     |
| Table 324.            | STEP_COUNTER_L register. . . . . . . . . . . .                                            | 130     |
| Table 325.            | STEP_COUNTER_L register description. . . .                                                | 130     |
| Table 326.            | STEP_COUNTER_H register . . . . . . . . . . .                                             | 130 130 |
| Table 327. Table 328. | STEP_COUNTER_H register description . . . EMB_FUNC_SRC register . . . . . . . . . . . . . | 130     |

DS12814 - Rev 4

<!-- image -->

## LSM6DSOX

## List of tables

| Table 329.            | EMB_FUNC_SRC register description . . . . . . . . . . . . . . .                                                                           | 130     |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------|---------|
| Table 330.            | EMB_FUNC_INIT_A register. . . . . . . . . . . . . . . . . . . . . .                                                                       | 131     |
| Table 331.            | EMB_FUNC_INIT_A register description. . . . . . . . . . . . . .                                                                           | 131     |
| Table 332.            | EMB_FUNC_INIT_B register. . . . . . . . . . . . . . . . . . . . . .                                                                       | 131     |
| Table 333.            | EMB_FUNC_INIT_B register description. . . . . . . . . . . . . .                                                                           | 131     |
| Table 334.            | MLC0_SRC register . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                 | 131     |
| Table 335.            | MLC0_SRC register description. . . . . . . . . . . . . . . . . . . .                                                                      | 131     |
| Table 336.            | MLC1_SRC register . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                 | 132     |
| Table 337.            | MLC1_SRC register description. . . . . . . . . . . . . . . . . . . .                                                                      | 132     |
| Table 338.            | MLC2_SRC register . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                 | 132     |
| Table 339.            | MLC2_SRC register description. . . . . . . . . . . . . . . . . . . .                                                                      | 132     |
| Table 340.            | MLC3_SRC register . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                 | 132     |
| Table 341.            | MLC3_SRC register description. . . . . . . . . . . . . . . . . . . .                                                                      | 132     |
| Table 342.            | MLC4_SRC register . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                 | 133     |
| Table 343.            | MLC4_SRC register description. . . . . . . . . . . . . . . . . . . .                                                                      | 133     |
| Table 344.            | MLC5_SRC register . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                 | 133     |
| Table 345.            | MLC5_SRC register description. . . . . . . . . . . . . . . . . . . .                                                                      | 133     |
| Table 346.            | MLC6_SRC register . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                 | 133     |
| Table 347.            | MLC6_SRC register description. . . . . . . . . . . . . . . . . . . .                                                                      | 133     |
| Table 348.            | MLC7_SRC register . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                 | 133     |
| Table 349.            | MLC7_SRC register description. . . . . . . . . . . . . . . . . . . .                                                                      | 133     |
| Table 350.            | Register address map - embedded advanced features page                                                                                    | 134     |
| Table 351.            | Register address map - embedded advanced features page                                                                                    | 135     |
| Table 352.            | MAG_SENSITIVITY_L register . . . . . . . . . . . . . . . . . . . .                                                                        | 136     |
| Table 353.            | MAG_SENSITIVITY_L register description . . . . . . . . . . . . MAG_SENSITIVITY_H register . . . . . .                                     | 136 136 |
| Table 354. Table 355. | . . . . . . . . . . . . . . MAG_SENSITIVITY_H register description . . . . . . . . . . . .                                                | 136     |
| Table 356.            | MAG_OFFX_L register . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                   | 137     |
| Table 357.            | MAG_OFFX_L register description. . . . . . . . . . . . . . . . . .                                                                        | 137     |
| Table 358.            | MAG_OFFX_H register. . . . . . . . . . . . . . . . . . . . . . . . . .                                                                    | 137     |
| Table 359.            | MAG_OFFX_H register description . . . . . . . . . . . . . . . . .                                                                         | 137     |
| Table 360.            | MAG_OFFY_L register . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                   | 137     |
| Table 361.            | MAG_OFFY_L register description. . . . . . . . . . . . . . . . . . .                                                                      | 137     |
| Table 362.            | MAG_OFFY_H register. . . . . . . . . . . . . . . . . . . . . . . . .                                                                      | 137     |
| Table 363.            | MAG_OFFY_H register description . . . . . . . . . . . . . . . . .                                                                         | 137     |
| Table 364.            | MAG_OFFZ_L register . . . . . . . . . . . . . . . . . . . . . . . . . .                                                                   | 138 138 |
| Table 365.            | MAG_OFFZ_L register description . . . . . . . . . . . . . . . . . . . . .                                                                 |         |
| Table 366.            | MAG_OFFZ_H register. . . . . . . . . . . . . . . . . . . . . . .                                                                          | 138     |
| Table 367. Table 368. | MAG_OFFZ_H register description . . . . . . . . . . . . . . . . . MAG_SI_XX_L register. . . . . . . . . . . . . . . . . . . . . . . . . . | 138 138 |
| Table 369.            | MAG_SI_XX_L register description . . . . . . . . . . . . . . . . .                                                                        | 138     |
| Table 370.            | . . . . . . . . . . . . . . . . . . . . . . . .                                                                                           | 138     |
| Table 371.            | MAG_SI_XX_H register . . . . . . . . . . . . . . . . . .                                                                                  | 138     |
| Table 372.            | MAG_SI_XX_H register description . . . . . . . . . . . . . . . . . . . . . . . .                                                          |         |
| Table 373.            | MAG_SI_XY_L register. . . . . . . . . . . . . . . . . . .                                                                                 | 139     |
|                       | MAG_SI_XY_L register description . . . . . .                                                                                              | 139     |
| Table 374.            | MAG_SI_XY_H register . . . . . . . . . . . . . . . . . . .                                                                                | 139     |
| Table 375.            | MAG_SI_XY_H register description . . . . . . . . . . . . . . . . . . . . . .                                                              | 139     |
| Table 376.            | MAG_SI_XZ_L register. . . . . . . . . . . . . . . . . . . . .                                                                             | 139     |
| Table 378.            | MAG_SI_XZ_H register . . . . . . . . . . . . . . . . . . . . . . . . .                                                                    | 139     |
| Table 379.            | MAG_SI_XZ_H register description . . . . . . . . . . . . . . . . .                                                                        | 139     |
| Table 380.            | MAG_SI_YY_L register. . . . . . . . . . . . . . . . . . . . . . . . . .                                                                   | 140     |
|                       | MAG_SI_YY_L register description . . . . . . . . . . . . . . . . .                                                                        | 140     |
| Table 381. Table 382. | MAG_SI_YY_H register . . . . . . . . . . . . . . . . . . . . . . . . .                                                                    | 140     |
| Table 383.            | MAG_SI_YY_H register description . . . . . . . . . . . . . . . . .                                                                        | 140     |

DS12814 - Rev 4

<!-- image -->

## LSM6DSOX

| Table 384.            | MAG_SI_YZ_L register. . . . . . . . . . . . . . . . . .                                              | 140     |
|-----------------------|------------------------------------------------------------------------------------------------------|---------|
| Table 385.            | MAG_SI_YZ_L register description . . . . . . . . .                                                   | 140     |
| Table 386.            | MAG_SI_YZ_H register . . . . . . . . . . . . . . . . .                                               | 140     |
| Table 387.            | MAG_SI_YZ_H register description . . . . . . . . .                                                   | 140     |
| Table 388.            | MAG_SI_ZZ_L register. . . . . . . . . . . . . . . . . .                                              | 141     |
| Table 389.            | MAG_SI_ZZ_L register description. . . . . . . . . .                                                  | 141     |
| Table 390.            | MAG_SI_ZZ_H register . . . . . . . . . . . . . . . . .                                               | 141     |
| Table 391.            | MAG_SI_ZZ_H register description . . . . . . . . .                                                   | 141     |
| Table 392.            | MAG_CFG_A register . . . . . . . . . . . . . . . . . .                                               | 142     |
| Table 393.            | MAG_CFG_A description . . . . . . . . . . . . . . . .                                                | 142     |
| Table 394.            | MAG_CFG_B register . . . . . . . . . . . . . . . . . .                                               | 142     |
| Table 395.            | MAG_CFG_B description . . . . . . . . . . . . . . . .                                                | 142     |
| Table 396.            | FSM_LC_TIMEOUT_L register . . . . . . . . . . . .                                                    | 143     |
| Table 397.            | FSM_LC_TIMEOUT_L register description . . . .                                                        | 143     |
| Table 398.            | FSM_LC_TIMEOUT_H register . . . . . . . . . . . .                                                    | 143     |
| Table 399.            | FSM_LC_TIMEOUT_H register description . . . .                                                        | 143     |
| Table 400.            | FSM_PROGRAMS register . . . . . . . . . . . . . . .                                                  | 143     |
| Table 401.            | FSM_PROGRAMS register description. . . . . . .                                                       | 143     |
| Table 402.            | FSM_START_ADD_L register . . . . . . . . . . . . .                                                   | 144     |
| Table 403.            | FSM_START_ADD_L register description . . . . .                                                       | 144     |
| Table 404.            | FSM_START_ADD_H register. . . . . . . . . . . . .                                                    | 144     |
| Table 405.            | FSM_START_ADD_H register description. . . . .                                                        | 144     |
| Table 406.            | PEDO_CMD_REG register . . . . . . . . . . . . . . .                                                  | 144     |
| Table 407.            | PEDO_CMD_REG register description . . . . . . .                                                      | 144     |
| Table 408.            | PEDO_DEB_STEPS_CONF register . . . . . . . .                                                         | 144     |
| Table 409.            | PEDO_DEB_STEPS_CONF register description                                                             | 144     |
| Table 410.            | PEDO_SC_DELTAT_L register . . . . . . . . . . . .                                                    | 145     |
| Table 411.            | PEDO_SC_DELTAT_H register . . . . . . . . . . . .                                                    | 145     |
| Table 412.            | PEDO_SC_DELTAT_H/L register description. . .                                                         | 145     |
| Table 413.            | MLC_MAG_SENSITIVITY_L register . . . . . . . .                                                       | 145     |
| Table 414.            | MLC_ MAG_SENSITIVITY_L register description.                                                         | 145     |
| Table 415.            | MLC_MAG_SENSITIVITY_H register . . . . . . . .                                                       | 145     |
| Table 416.            | MLC_MAG_SENSITIVITY_H register description.                                                          | 145     |
| Table 417.            | Register address map - sensor hub registers. . .                                                     | 146     |
| Table 418.            | SENSOR_HUB_1 register. . . . . . . . . . . . . . . .                                                 | 147     |
| Table 419.            | SENSOR_HUB_1 register description . . . . . . .                                                      | 147     |
| Table 420.            | SENSOR_HUB_2 register. . . . . . . . . . . . . . . .                                                 | 147     |
| Table 421.            | SENSOR_HUB_2 register description . . . . . . .                                                      | 147     |
| Table 422. Table 423. | SENSOR_HUB_3 register. . . . . . . . . . . . . . . . SENSOR_HUB_3 register description . . . . . . . | 147 147 |
| Table 424.            | SENSOR_HUB_4 register. . . . . . . . . . . . . . . .                                                 | 148     |
| Table 425.            | SENSOR_HUB_4 register description . . . . . . .                                                      |         |
| Table 426.            | SENSOR_HUB_5 register. . . . . . . . . . . . . . . .                                                 | 148 148 |
| Table 427.            | SENSOR_HUB_5 register description . . . . . . .                                                      | 148     |
| Table 428.            | SENSOR_HUB_6 register. . . . . . . . . . . . . . .                                                   | 148     |
|                       | .                                                                                                    |         |
| Table 429.            | SENSOR_HUB_6 register description . . . . . . .                                                      | 148     |
| Table 430. Table 431. | SENSOR_HUB_7 register. . . . . . . . . . . . . . . . SENSOR_HUB_7 register description . . . . . . . | 149 149 |
| Table 432.            | SENSOR_HUB_8 register. . . . . . . . . . . . . . . .                                                 | 149     |
| Table 433.            | SENSOR_HUB_8 register description . . . . . . .                                                      | 149     |
| Table 434.            | SENSOR_HUB_9 register. . . . . . . . . . . . . . . .                                                 | 149     |
| Table 435.            | SENSOR_HUB_9 register description . . . . . . .                                                      | 149     |
| Table 436.            | SENSOR_HUB_10 register. . . . . . . . . . . . . . .                                                  | 150     |
| Table 437.            | SENSOR_HUB_10 register description. . . . . . .                                                      | 150     |
| Table 438.            | SENSOR_HUB_11 register . . . . . . . . . . . . . . .                                                 | 150     |

DS12814 - Rev 4

<!-- image -->

## LSM6DSOX

## List of tables

| Table 439.            | SENSOR_HUB_11 register description.                                            | 150     |
|-----------------------|--------------------------------------------------------------------------------|---------|
| Table 440.            | SENSOR_HUB_12 register. . . . . . . . .                                        | 150     |
| Table 441.            | SENSOR_HUB_12 register description.                                            | 150     |
| Table 442.            | SENSOR_HUB_13 register. . . . . . . . .                                        | 151     |
| Table 443.            | SENSOR_HUB_13 register description.                                            | 151     |
| Table 444.            | SENSOR_HUB_14 register. . . . . . . . .                                        | 151     |
| Table 445.            | SENSOR_HUB_14 register description.                                            | 151     |
| Table 446.            | SENSOR_HUB_15 register. . . . . . . . .                                        | 151     |
| Table 447.            | SENSOR_HUB_15 register description.                                            | 151     |
| Table 448.            | SENSOR_HUB_16 register. . . . . . . . .                                        | 152     |
| Table 449.            | SENSOR_HUB_16 register description.                                            | 152     |
| Table 450.            | SENSOR_HUB_17 register. . . . . . . . .                                        | 152     |
| Table 451.            | SENSOR_HUB_17 register description.                                            | 152     |
| Table 452.            | SENSOR_HUB_17 register. . . . . . . . .                                        | 152     |
| Table 453.            | SENSOR_HUB_17 register description.                                            | 152     |
| Table 454.            | MASTER_CONFIG register. . . . . . . . .                                        | 153     |
| Table 455.            | MASTER_CONFIG register description                                             | 153     |
| Table 456.            | SLV0_ADD register . . . . . . . . . . . . . .                                  | 154     |
| Table 457.            | SLV_ADD register description . . . . . . .                                     | 154     |
| Table 458.            | SLV0_SUBADD register . . . . . . . . . . .                                     | 154     |
| Table 459.            | SLV0_SUBADD register description . . .                                         | 154     |
| Table 460.            | SLV0_CONFIG register . . . . . . . . . . .                                     | 154     |
| Table 461.            | SLV0_CONFIG register description . . .                                         | 154     |
| Table 462.            | SLV1_ADD register . . . . . . . . . . . . . .                                  | 155 155 |
| Table 463.            | SLV1_ADD register description . . . . . . . .                                  | 155     |
| Table 464. Table 465. | SLV1_SUBADD register . . . . . . . . . SLV1_SUBADD register description . . .  | 155     |
| Table 466.            | SLV1_CONFIG register . . . . . . . . . . .                                     | 155     |
| Table 467.            | SLV1_CONFIG register description . . .                                         | 155     |
| Table 468.            | SLV2_ADD register . . . . . . . . . . . . . .                                  | 156     |
| Table 469.            | SLV2_ADD register description . . . . . .                                      | 156     |
| Table 470.            | SLV2_SUBADD register . . . . . . . . . . .                                     | 156     |
| Table 471.            | SLV2_SUBADD register description . . .                                         | 156     |
| Table 472.            | SLV2_CONFIG register . . . . . . . . . . .                                     | 156     |
| Table 473.            | SLV2_CONFIG register description . . .                                         | 156     |
| Table 474.            | SLV3_ADD register . . . . . . . . . . . . . .                                  | 157     |
| Table 475.            | SLV3_ADD register description . . . . . .                                      | 157     |
| Table 476.            | SLV3_SUBADD register . . . .                                                   | 157     |
| Table 477.            | . . . . . . . SLV3_SUBADD register description . . .                           | 157     |
| Table 478.            | SLV3_CONFIG register . . . .                                                   | 157     |
| Table 479.            | . . . . . . . SLV3_CONFIG register description . . .                           | 157     |
| Table 480.            | DATAWRITE_SLV0 register. . . . . . . . .                                       | 158     |
| Table 481.            | DATAWRITE_SLV0 register description                                            | 158     |
| Table 482.            | STATUS_MASTER register .                                                       | 158     |
|                       | . . . . . . . .                                                                | 158     |
| Table 483. Table 484. | STATUS_MASTER register description. Reel dimensions for carrier tape of LGA-14 | 162     |

DS12814 - Rev 4

<!-- image -->

## List of figures

| Figure 1.   | Generic state machine. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . . 5   |
|-------------|-----------------------------------------------------------------------------------------------------------|---------|
| Figure 2.   | State machine in the LSM6DSOX . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           | . . 5   |
| Figure 3.   | Machine learning core in the LSM6DSOX . . . . . . . . . . . . . . . . . . . . . . . . . . .               | . . 6   |
| Figure 4.   | Pin connections . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . 7   |
| Figure 5.   | LSM6DSOX connection modes. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .            | . . 8   |
| Figure 6.   | SPI slave timing diagram (in mode 3) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | . 13    |
| Figure 7.   | I²C slave timing diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . 14    |
| Figure 8.   | Read and write protocol (in mode 3) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         | . 19    |
| Figure 9.   | SPI read protocol (in mode 3) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | . 20    |
| Figure 10.  | Multiple byte SPI read protocol (2-byte example) (in mode 3) . . . . . . . . . . . . . .                  | . 20    |
| Figure 11.  | SPI write protocol (in mode 3). . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | . 21    |
| Figure 12.  | Multiple byte SPI write protocol (2-byte example) (in mode 3) . . . . . . . . . . . . . .                 | . 21    |
| Figure 13.  | SPI read protocol in 3-wire mode (in mode 3) . . . . . . . . . . . . . . . . . . . . . . . . .            | . 21    |
| Figure 14.  | I²C and I3C both active (INT1 pin not connected) . . . . . . . . . . . . . . . . . . . . . .              | . 24    |
| Figure 15.  | Only I3C active (INT1 pin connected to VDDIO) . . . . . . . . . . . . . . . . . . . . . . .               | . 24    |
| Figure 16.  | Block diagram of filters . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | . 27    |
| Figure 17.  | Accelerometer UI chain . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . 27    |
| Figure 18.  | Accelerometer composite filter . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | . 28    |
| Figure 19.  | Accelerometer chain with mode 4 enabled . . . . . . . . . . . . . . . . . . . . . . . . . . .             | . 28    |
| Figure 20.  | Gyroscope digital chain - mode 1 (UI/EIS) and mode 2 . . . . . . . . . . . . . . . . . .                  | . 30    |
| Figure 21.  | Gyroscope digital chain - mode 3 / mode 4 (OIS/EIS) . . . . . . . . . . . . . . . . . . .                 | . 31    |
| Figure 22.  | Auxiliary SPI full control (a) and enabling primary interface (b) . . . . . . . . . . . . .               | . 33    |
| Figure 23.  | OIS primary interface full control . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . 34    |
| Figure 24.  | LSM6DSOX electrical connections in mode 1 . . . . . . . . . . . . . . . . . . . . . . . . .               | . 38    |
| Figure 25.  | LSM6DSOX electrical connections in mode 2 . . . . . . . . . . . . . . . . . . . . . . . . .               | . 39    |
| Figure 26.  | LSM6DSOX electrical connections in mode 3 and mode 4 (auxiliary 3/4-wire SPI).                            | . 40    |
| Figure 27.  | Accelerometer block diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | . 62    |
| Figure 28.  | LGA-14L 2.5 x 3.0 x 0.86 mm package outline and mechanical data . . . . . . . . .                         | 160     |
| Figure 29.  | Carrier tape information for LGA-14 package . . . . . . . . . . . . . . . . . . . . . . . . .             | 161     |
| Figure 30.  | LGA-14 package orientation in carrier tape. . . . . . . . . . . . . . . . . . . . . . . . . . .           | 161     |
| Figure 31.  | Reel information for carrier tape of LGA-14 package . . . . . . . . . . . . . . . . . . . .               | 162     |

<!-- image -->

DS12814 -

Rev 4

## IMPORTANT NOTICE - READ CAREFULLY

STMicroelectronics NV and its subsidiaries ('ST') reserve the right to make changes, corrections, enhancements, modifications, and improvements to ST products and/or to this document at any time without notice. Purchasers should obtain the latest relevant information on ST products before placing orders. ST products are sold pursuant to ST's terms and conditions of sale in place at the time of order acknowledgment.

Purchasers are solely responsible for the choice, selection, and use of ST products and ST assumes no liability for application assistance or the design of purchasers' products.

No license, express or implied, to any intellectual property right is granted by ST herein.

Resale of ST products with provisions different from the information set forth herein shall void any warranty granted by ST for such product.

ST and the ST logo are trademarks of ST. For additional information about ST trademarks, refer to www.st.com/trademarks. All other product or service names are the property of their respective owners.

Information in this document supersedes and replaces information previously supplied in any prior versions of this document.

© 2024 STMicroelectronics - All rights reserved

page 182/182