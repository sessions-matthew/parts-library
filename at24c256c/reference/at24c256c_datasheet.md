<!-- image -->

Atmel

## Features

-  Low-voltage and standard-voltage operation
-  VCC  = 1.7V to 5.5V
-  Internally organized as 32,768 x 8
-  2-wire serial interface
-  Schmitt Trigger, filtered inputs for noise suppression
-  Bidirectional data transfer protocol
-  400kHz (1.7V) and 1MHz (2.5V, 2.7V, 5.0V) compatibility
-  Write Protect pin for hardware protection
-  64-byte page write mode
-  Partial page writes allowed
-  Self-timed write cycle (5ms max)
-  High reliability
-  Endurance: 1,000,000 write cycles
-  Data retention: 40 years
-  Lead-free/Halogen-free devices available
-  Green package options (Pb/Halide-free/RoHS compliant)
-  8-lead JEDEC SOIC, 8-lead TSSOP, 8-pad UDFN, and 8-ball VFBGA packages
-  Die sale options: wafer form, waffle pack, and bumped wafers

## Description

The Atmel ®  AT24C256C provides 262,144-bits of Serial Electrically Erasable and Programmable Read-Only Memory (EEPROM) organized as 32,768 words of eight bits each. The device's cascading feature allows up to eight devices to share a common 2-wire bus. The device is optimized for use in many industrial and commercial applications where low-power and low-voltage operation are essential. The devices are available in space-saving 8-lead JEDEC SOIC, 8-lead TSSOP, 8-pad UDFN, and 8-ball VFBGA packages. In addition, this device operates from 1.7V to 5.5V.

## Atmel AT24C256C

## I 2 C-Compatible (2-Wire) Serial EEPROM 256-Kbit (32,768 x 8)

DATASHEET

## 1. Pin Configurations and Pinouts

Table 1-1. Pin Configuration

| Pin   | Function            |
|-------|---------------------|
| A 0   | Address Input       |
| A 1   | Address Input       |
| A 2   | Address Input       |
| GND   | Ground              |
| SDA   | Serial Data         |
| SCL   | Serial Clock Input  |
| WP    | Write Protect       |
| V CC  | Device Power Supply |

<!-- image -->

## 2. Absolute Maximum Ratings*

| Operating Temperature . . . . . . . . . . .               | - 55°C to +125°C              |
|-----------------------------------------------------------|-------------------------------|
| Storage Temperature . . . . . . . .                       | . . . - 65°C to + 150°C       |
| Voltage on any pin with respect to ground . . . . . . . . | . . . . . . - 1.0 V +7.0V     |
| Maximum Operating Voltage. . .                            | . . . . . . . . . . . . 6.25V |
| DC Output Current. . . . . . . . . . .                    | . . . . . . . . . . . . 5.0mA |

<!-- image -->

Atmel

*Notice:

<!-- image -->

<!-- image -->

Bottom View

Stresses beyond those listed under 'Absolute Maximum Ratings' may cause permanent damage to the device. This is a stress rating only and functional operation of the device at these or any other conditions beyond those indicated in the operational sections of this specification are not implied. Exposure to absolute maximum rating conditions for extended periods may affect device reliability.

## 3. Block Diagram

<!-- image -->

## 4. Pin Descriptions

Serial Clock (SCL): The SCL input is used to positive-edge clock data into each EEPROM device and negative-edge clock data out of each device.

Serial Data (SDA): The SDA pin is bidirectional for serial data transfer. This pin is open drain driven and may be wire-ORed with any number of other open-drain or open-collector devices.

Device Addresses (A 2 , A 1 , A 0 ): The A 2 , A 1 , and A 0 pins are device address inputs that are hard wired (directly to GND or to V CC ) for compatibility with other Atmel AT24C devices. When the pins are hard wired, as many as eight 256K devices may be addressed on a single bus system. (Device addressing is discussed in detail in Section 7. 'Device Addressing' on page 9). A device is selected when a corresponding hardware and software match is true. If these pins are left floating, the A 2 , A 1 , and A 0 pins will be internally pulled down to GND. However, due to capacitive coupling that may appear during customer applications, Atmel recommends always connecting the address pins to a known state. When using a pull-up resistor, Atmel recommends using 10k  or less.

Write Protect (WP): The Write Protect input, when connected to GND, allows normal write operations. When WP is connected directly to V CC , all write operations to the memory are inhibited. If the pin is left floating, the WP pin will be internally pulled down to GND. However, due to capacitive coupling that may appear during customer applications, Atmel recommends always connecting the WP pins to a known state. When using a pull-up resistor, Atmel recommends using 10k  or less.

Table 4-1. Write Protect

| WP Pin Status   | Part of the Array Protected Atmel AT24C256C   |
|-----------------|-----------------------------------------------|
| At V CC         |                                               |
|                 | Full Array                                    |
| At GND          | Normal Read/Write Operations                  |

<!-- image -->

Atmel

## 5. Memory Organization

Atmel AT24C256C, 256K Serial EEPROM : The 256K is internally organized as 512 pages of 64-bytes each. Random word addressing requires a 15-bit data word address.

## Table 5-1. Pin Capacitance (1)

Applicable over recommended operating range from: T A = 25°C, f = 1.0MHz, V CC  = 1.7V to 5.5V.

| Symbol   | Test Condition                                |   Max | Units   | Conditions   |
|----------|-----------------------------------------------|-------|---------|--------------|
| C I/O    | Input/Output Capacitance (SDA)                |     8 | pF      | V I/O = 0V   |
| C IN     | Input Capacitance (A 0 , A 1 , A 2 , and SCL) |     6 | pF      | V IN = 0V    |

Note: 1. This parameter is characterized and is not 100% tested.

## Table 5-2. DC Characteristics

Applicable over recommended operating range from: T AI = - 40°C to +85°C, V CC  = 1.7V to 5.5V (unless otherwise noted).

| Symbol   | Parameter                          | Test Condition       | Test Condition       | Min        |   Typ | Max        | Units   |
|----------|------------------------------------|----------------------|----------------------|------------|-------|------------|---------|
| V CC1    | Supply Voltage                     |                      |                      | 1.7        |       | 5.5        | V       |
| I CC1    | Supply Current                     | V CC = 5.0V          | Read at 400kHz       |            |   1.0 | 2.0        | mA      |
| I CC2    | Supply Current                     | V CC = 5.0V          | Write at 400kHz      |            |   2.0 | 3.0        | mA      |
| I SB1    | Standby Current                    | V CC = 1.7V          | V IN = V CC or V SS  |            |       | 1.0        |  A     |
| I SB1    | Standby Current                    | V CC = 5.0V          | V IN = V CC or V SS  |            |       | 6.0        |  A     |
| I LI     | Input Leakage Current V CC = 5.0V  | V IN = V CC or V SS  | V IN = V CC or V SS  |            |  0.10 | 3.0        |  A     |
| I LO     | Output Leakage Current V CC = 5.0V | V OUT = V CC or V SS | V OUT = V CC or V SS |            |  0.05 | 3.0        |  A     |
| V IL     | Input Low Level (1)                |                      |                      | -0.6       |       | V CC x 0.3 | V       |
| V IH     | Input High Level ((1)              |                      |                      | V CC x 0.7 |       | V CC + 0.5 | V       |
| V OL1    | Output Low Level                   | V CC = 1.7V          | I OL = 0.15mA        |            |       | 0.2        | V       |
| V OL2    | Output Low Level                   | V CC = 3.0V          | I OL = 2.1mA         |            |       | 0.4        | V       |

Note: 1. VIL min and V IH max are reference only and are not tested.

<!-- image -->

Atmel

## Table 5-3. AC Characteristics (Industrial Temperature)

Applicable over recommended operating range from: T AI = -40°C to +85°C, V CC = 1.7V to 5.5V, CL = 100 pF (unless otherwise noted). Test conditions are listed in Note 2.

|               |                                                                   | 1.7V      | 1.7V      | 2.5V, 5.0V   | 2.5V, 5.0V   |              |
|---------------|-------------------------------------------------------------------|-----------|-----------|--------------|--------------|--------------|
| Symbol        | Parameter                                                         | Min       | Max       | Min          | Max          | Units        |
| f SCL         | Clock Frequency, SCL                                              |           | 400       |              | 1000         | kHz          |
| t LOW         | Clock Pulse Width Low                                             | 1300      |           | 400          |              | ns           |
| t HIGH        | Clock Pulse Width High                                            | 600       |           | 400          |              | ns           |
| t I           | Noise Suppression Time (1)                                        |           | 100       |              | 50           | ns           |
| t AA          | Clock Low to Data Out Valid                                       | 50        | 900       | 50           | 550          | ns           |
| t BUF         | Time the bus must be free before a new transmission can start (1) | 1300      |           | 500          |              | ns           |
| t HD.STA      | Start Hold Time                                                   | 600       |           | 250          |              | ns           |
| t SU.STA      | Start Set-up Time                                                 | 600       |           | 250          |              | ns           |
| t HD.DAT      | Data In Hold Time                                                 | 0         |           | 0            |              | ns           |
| t SU.DAT      | Data In Set-up Time                                               | 100       |           | 100          |              | ns           |
| t R           | Inputs Rise Time (1)                                              |           | 300       |              | 300          | ns           |
| t F           | Inputs Fall Time (1)                                              |           | 300       |              | 100          | ns           |
| t SU.STO      | Stop Set-up Time                                                  | 600       |           | 250          |              | ns           |
| t DH          | Data Out Hold Time                                                | 50        |           | 50           |              | ns           |
| t WR          | Write Cycle Time                                                  |           | 5         |              | 5            | ms           |
| Endurance (1) | 25°C, Page Mode, 3.3V                                             | 1,000,000 | 1,000,000 | 1,000,000    | 1,000,000    | Write Cycles |

## Notes:

<!-- image -->

Atmel

1. This parameter is ensured by characterization and is not 100% tested.
2. AC measurement conditions:
3.  RL  (connects to V CC ): 1.3k Ω (2.5V, 5.5V), 10k Ω (1.7V)
4.  Input pulse voltages: 0.3V CC  to 0.7V CC
5.  Input rise and fall times: ≤ 50ns
6.  Input and output timing reference voltages: 0.5 x V CC

## 6. Device Operation

Clock and Data Transitions: The SDA pin is normally pulled high with an external device. Data on the SDA pin may change only during SCL low time periods (See Figure 6-1). Data changes during SCL high periods will indicate a start or stop condition as defined below.

Figure 6-1. Data Validity

<!-- image -->

Start Condition : A high-to-low transition of SDA with SCL high is a start condition that must precede any other command (See Figure 6-2).

Figure 6-2. Start and Stop Definition

<!-- image -->

Stop Condition: A low-to-high transition of SDA with SCL high is a stop condition. After a read sequence, the stop command will place the EEPROM in a standby power mode (See Figure 6-2).

Acknowledge: All addresses and data words are serially transmitted to and from the EEPROM in 8-bit words. The EEPROM sends a zero during the ninth clock cycle to acknowledge that it has received each word.

Standby Mode: AT24C256C features a low-power standby mode that is enabled upon power-up and after the receipt of the stop bit and the completion of any internal operations.

<!-- image -->

Atmel Software Reset : After an interruption in protocol, power loss or system reset, any 2-wire part can be protocol reset by following these steps:

1. Create a Start bit condition
2. Clock nine cycles
3. Create another Start bit followed by stop bit condition as shown below.

The device is ready for next communication after above steps has been completed.

Figure 6-3. Software Reset

<!-- image -->

Figure 6-4. Bus Timing

<!-- image -->

<!-- image -->

Atmel Atmel

Figure 6-5. Write Cycle Timing

Note: 1. The write cycle time t WR  is the time from a valid stop condition of a write sequence to the end of the internal clear/write cycle.

<!-- image -->

Figure 6-6. Output Acknowledge

<!-- image -->

<!-- image -->

## 7. Device Addressing

The 256K EEPROM requires an 8-bit device address word following a start condition to enable the chip for a read or write operation (Figure 7-1). The device address word consists of a mandatory one, zero sequence for the first four most significant bits as shown. This is common to all 2-wire EEPROM devices.

Figure 7-1. Device Addressing

| 1   | 0   | 1   | 0   | A2   | A1   | A0   | R/W   |
|-----|-----|-----|-----|------|------|------|-------|

MSB

LSB

The next three bits are the A2, A1, and A0 device address bits to allow as many as eight devices on the same bus. These bits must compare to their corresponding hard wired input pins. The A 2 , A 1 , and A 0 pins use an internal proprietary circuit that biases them to a logic low condition if the pins are allowed to float.

The eighth bit of the device address is the read/write operation select bit. A read operation is initiated if this bit is high, and a write operation is initiated if this bit is low.

Upon a compare of the device address, the EEPROM will output a zero. If a compare is not made, the device will return to a standby state.

Data Security: AT24C256C has a hardware data protection scheme that allows the user to write protect the whole memory when the WP pin is at V CC .

<!-- image -->

Atmel

## 8. Write Operations

Byte Write : A write operation requires two 8-bit data word addresses following the device address word and acknowledgment. Upon receipt of this address, the EEPROM will again respond with a zero, and then clock in the first 8-bit data word. Following receipt of the 8-bit data word, the EEPROM will output a zero. The addressing device, such as a microcontroller, must then terminate the write sequence with a stop condition. At this time, the EEPROM enters an internally-timed write cycle, t WR , to the nonvolatile memory. All inputs are disabled during this write cycle and the EEPROM will not respond until the write is complete (See Figure 7-1).

Figure 8-1. Byte Write

<!-- image -->

Note:

* = Don't care bit

Page Write: The 256K EEPROM is capable of 64-byte page writes.

A page write is initiated the same way as a byte write, but the microcontroller does not send a stop condition after the first data word is clocked in. Instead, after the EEPROM acknowledges receipt of the first data word, the microcontroller can transmit up to 63 more data words. The EEPROM will respond with a zero after each data word received. The microcontroller must terminate the page write sequence with a stop condition (See Figure 8-2).

Figure 8-2. Page Write

<!-- image -->

Note:

* = Don't care bit

The data word address lower six bits are internally incremented following the receipt of each data word. The higher data word address bits are not incremented, retaining the memory page row location. When the word address, internally generated, reaches the page boundary, the following byte is placed at the beginning of the same page. If more than 64 data words are transmitted to the EEPROM, the data word address will roll-over and the previous data will be overwritten. The address roll-over during write is from the last byte of the current page to the first byte of the same page.

Acknowledge Polling : Once the internally-timed write cycle has started and the EEPROM inputs are disabled, acknowledge polling can be initiated. This involves sending a start condition followed by the device address word. The read/write bit is representative of the operation desired. Only if the internal write cycle has completed will the EEPROM respond with a zero, allowing the read or write sequence to continue.

<!-- image -->

Atmel

## 9. Read Operations

Read operations are initiated the same way as write operations with the exception that the read/write select bit in the device address word is set to one. There are three read operations:

-  Current Address Read
-  Random Address Read
-  Sequential Read

Current Address Read : The internal data word address counter maintains the last address accessed during the last read or write operation, incremented by one. This address stays valid between operations as long as the chip power is maintained. The address roll-over during read is from the last byte of the last memory page, to the first byte of the first page.

Once the device address with the read/write select bit set to one is clocked in and acknowledged by the EEPROM, the current address data word is serially clocked out. The microcontroller does not respond with an input zero but does generate a following stop condition (See Figure 9-1).

Figure 9-1. Current Address Read

<!-- image -->

Random Read: A Random Read requires a dummy byte write sequence to load in the data word address. Once the device address word and data word address are clocked in and acknowledged by the EEPROM, the microcontroller must generate another start condition. The microcontroller now initiates a Current Address Read by sending a device address with the read/write select bit high. The EEPROM acknowledges the device address and serially clocks out the data word. The microcontroller does not respond with a zero but does generate a following stop condition. (See Figure 9-2)

Figure 9-2. Random Read

<!-- image -->

Note: * = Don't care bit

<!-- image -->

Atmel Sequential Read: Sequential Reads are initiated by either a Current Address Read or a Random Address Read. After the microcontroller receives a data word, it responds with an acknowledge. As long as the EEPROM receives an acknowledge, it will continue to increment the data word address and serially clock out sequential data words. When the memory address limit is reached, the data word address will roll-over, and the sequential read will continue. The Sequential Read operation is terminated when the microcontroller does not respond with a zero but does generate a following stop condition (See Figure 9-3).

Figure 9-3. Sequential Read

<!-- image -->

Note: * = Don't care bit

<!-- image -->

Atmel

## 10. Ordering Code Detail

<!-- image -->

<!-- image -->

Atmel

## 11. Part Markings

<!-- image -->

Note 2:  Package drawings are not to scale

| Catalog Number Truncation                                                         | Catalog Number Truncation                                                         | Catalog Number Truncation                                                         | Catalog Number Truncation                                                         | Catalog Number Truncation                    |
|-----------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|----------------------------------------------|
| AT24C256C Truncation                                                              | AT24C256C Truncation                                                              | AT24C256C Truncation                                                              | Code ###: 2EC                                                                     | Code ###: 2EC                                |
| Date Codes                                                                        | Date Codes                                                                        | Date Codes                                                                        | Date Codes                                                                        | Voltages                                     |
| Y = Year                                                                          | Y = Year                                                                          | M = Month                                                                         | WW = Work Week of Assembly                                                        | L: 1.7V min                                  |
| 2: 2012 3: 2013 4: 2014 5: 2015                                                   | 6: 2016 7: 2017 8: 2018 9: 2019                                                   | A: January B: February ... L: December                                            | 02: Week 2 04: Week 4 ... 52: Week 52                                             |                                              |
| Country of Assembly                                                               | Country of Assembly                                                               | Country of Assembly                                                               | Lot Number                                                                        | Grade/Lead Finish Material                   |
| @ = Country of Assembly                                                           | @ = Country of Assembly                                                           | @ = Country of Assembly                                                           | AAA...A = Atmel Wafer Lot Number                                                  | U: Industrial/Matte Tin H: Industrial/NiPdAu |
| Trace Code                                                                        | Trace Code                                                                        | Trace Code                                                                        | Trace Code                                                                        | Atmel Truncation                             |
| XX = Trace Code (Atmel Lot Numbers Correspond to Code) Example: AA, AB.... YZ, ZZ | XX = Trace Code (Atmel Lot Numbers Correspond to Code) Example: AA, AB.... YZ, ZZ | XX = Trace Code (Atmel Lot Numbers Correspond to Code) Example: AA, AB.... YZ, ZZ | XX = Trace Code (Atmel Lot Numbers Correspond to Code) Example: AA, AB.... YZ, ZZ | AT: Atmel ATM: Atmel ATML: Atmel             |

| Package Mark Contact: DL-CSO-Assy_eng@atmel.com   | TITLE                                            | DRAWING NO.   | REV.   |
|---------------------------------------------------|--------------------------------------------------|---------------|--------|
|                                                   | 24C256CSM, AT24C256C Package Marking Information | 24C256CSM     | C      |

<!-- image -->

Atmel

## 12. Ordering Codes

## 12.1 Atmel AT24C256C Ordering Information

| Ordering Code        | Package    | Voltage      | Operating Range                                                 |
|----------------------|------------|--------------|-----------------------------------------------------------------|
| AT24C256C-SSHL-B (1) | 8S1        | 1.7V to 5.5V | Lead-free/Halogen-free Industrial Temperature ( - 40°C to 85°C) |
| AT24C256C-SSHL-T (2) | 8S1        | 1.7V to 5.5V | Lead-free/Halogen-free Industrial Temperature ( - 40°C to 85°C) |
| AT24C256C-XHL-B (1)  | 8X         | 1.7V to 5.5V | Lead-free/Halogen-free Industrial Temperature ( - 40°C to 85°C) |
| AT24C256C-XHL-T (2)  | 8X         | 1.7V to 5.5V | Lead-free/Halogen-free Industrial Temperature ( - 40°C to 85°C) |
| AT24C256C-MAHL-T (2) | 8MA2       | 1.7V to 5.5V | Lead-free/Halogen-free Industrial Temperature ( - 40°C to 85°C) |
| AT24C256C-CUL-T (2)  | 8U2-1      | 1.7V to 5.5V | Lead-free/Halogen-free Industrial Temperature ( - 40°C to 85°C) |
| AT24C256C-WWU11L (3) | Wafer Sale | 1.7V to 5.5V | Industrial Temperature ( - 40°C to 85°C)                        |

Notes:

1. Bulk delivery in tubes:

-  SOIC and TSSOP = 100 per tube
2. Tape and reel delivery:
-  SOIC = 4k per reel
-  TSSOP, UDFN, and VFBGA = 5k per reel
3. Contact Atmel Sales for Wafer sales.

| Package Type   | Package Type                                                              |
|----------------|---------------------------------------------------------------------------|
| 8S1            | 8-lead, 0.150' wide, Plastic Gull Wing Small Outline Package (JEDEC SOIC) |
| 8X             | 8-lead, 4.40mm body, Plastic Thin Shrink Small Outline Package (TSSOP)    |
| 8MA2           | 8-pad, 2.00mm x 3.00mm body, 0.50mm pitch, Dual No Lead Package (UDFN)    |
| 8U2-1          | 8-ball, Die Ball Grid Array Package (VFBGA)                               |

<!-- image -->

Atmel

## 13. Packaging Information

## 13.1 8S1 - 8-lead JEDEC SOIC

<!-- image -->

<!-- image -->

Atmel

| SYMBOL   | MIN      | NOM      | MAX      | NOTE   |
|----------|----------|----------|----------|--------|
| A        | 1.35     | -        | 1.75     |        |
| A1       | 0.10     | -        | 0.25     |        |
| b        | 0.31     | -        | 0.51     |        |
| C        | 0.17     | -        | 0.25     |        |
| D        | 4.80     | -        | 5.05     |        |
| E1       | 3.81     | -        | 3.99     |        |
| E        | 5.79     | -        | 6.20     |        |
| e        | 1.27 BSC | 1.27 BSC | 1.27 BSC |        |
| L        | 0.40     | -        | 1.27     |        |
| Ø        | 0°       | -        | 8°       |        |

## 13.2 8X - 8-lead TSSOP

<!-- image -->

<!-- image -->

Atmel

| SYMBOL   | MIN      | NOM      | MAX      | NOTE     |
|----------|----------|----------|----------|----------|
| A        | -        | -        | 1.20     |          |
| A1       | 0.05     | -        | 0.15     |          |
| A2       | 0.80     | 1.00     | 1.05     |          |
| D        | 2.90     | 3.00     | 3.10     | 2, 5     |
| E        | 6.40 BSC | 6.40 BSC | 6.40 BSC | 6.40 BSC |
| E1       | 4.30     | 4.40     | 4.50     | 3, 5     |
| b        | 0.19     | -        | 0.30     | 4        |
| e        | 0.65 BSC | 0.65 BSC | 0.65 BSC | 0.65 BSC |
| L        | 0.45     | 0.60     | 0.75     |          |
| L1       | 1.00 REF | 1.00 REF | 1.00 REF | 1.00 REF |
| C        | 0.09     |          | -        | 0.20     |

| TITLE                                                                    | GPC   | DRAWING NO.   | REV.   |
|--------------------------------------------------------------------------|-------|---------------|--------|
| 8X, 8-lead 4.4mm Body, Plastic Thin Shrink Small Outline Package (TSSOP) | TNR   | 8X            | D      |

## 13.3 8MA2 - 8-pad UDFN

<!-- image -->

<!-- image -->

Atmel

| SYMBOL   | MIN       | NOM       | MAX       |   NOTE |
|----------|-----------|-----------|-----------|--------|
| D        | 2.00 BSC  | 2.00 BSC  | 2.00 BSC  |        |
| E        | 3.00 BSC  | 3.00 BSC  | 3.00 BSC  |        |
| D2       | 1.40      | 1.50      | 1.60      |        |
| E2       | 1.20      | 1.30      | 1.40      |        |
| A        | 0.50      | 0.55      | 0.60      |        |
| A1       | 0.0       | 0.02      | 0.05      |        |
| A2       | -         | -         | 0.55      |        |
| C        | 0.152 REF | 0.152 REF | 0.152 REF |        |
| L        | 0.30      | 0.35      | 0.40      |        |
| e        | 0.50 BSC  | 0.50 BSC  | 0.50 BSC  |        |
| b        | 0.18      | 0.25      | 0.30      |      3 |
| K        | 0.20      | -         | -         |        |

## 13.4 8U2-1 - 8-ball VFBGA

<!-- image -->

<!-- image -->

Atmel

| SYMBOL   | MIN      | NOM      | MAX      | NOTE   |
|----------|----------|----------|----------|--------|
| A        | 0.81     | 0.91     | 1.00     |        |
| A1       | 0.15     | 0.20     | 0.25     |        |
| A2       | 0.40     | 0.45     | 0.50     |        |
| b        | 0.25     | 0.30     | 0.35     |        |
| D        | 2.35 BSC | 2.35 BSC | 2.35 BSC |        |
| E        | 3.73 BSC | 3.73 BSC | 3.73 BSC |        |
| e        | 0.75 BSC | 0.75 BSC | 0.75 BSC |        |
| e1       | 0.74 REF | 0.74 REF | 0.74 REF |        |
| d        | 0.75 BSC | 0.75 BSC | 0.75 BSC |        |
| d1       | 0.80 REF | 0.80 REF | 0.80 REF |        |

| TITLE 8U2-1, 8-ball, 2.35 x 3.73 mm Body, 0.75 mm pitch, VFBGA Package   | GPC GWW   | DRAWING NO. 8U2-1   | REV. F   |
|--------------------------------------------------------------------------|-----------|---------------------|----------|

## 14. Revision History

| Doc. Rev.   | Date    | Comments                                                                                                                                                                        |
|-------------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 8568E       | 08/2012 | Update template and Atmel logo. Correct 8-lead UDFN to 8-pad UDFN. Update AC characteristics from μ s to ns units and their respective values. Update part marking description. |
| 8568D       | 09/2011 | Atmel global device marking alignment. Update 8S1, 8A2 to 8X, 8MA2, and 8U2-1 package drawings.                                                                                 |
| 8568C       | 05/2010 | Update 8S1 and 8A2 package drawings.                                                                                                                                            |
| 8568B       | 03/2010 | Part Markings and ordering detail/codes updated.                                                                                                                                |
| 8568A       | 09/2009 | Initial document release.                                                                                                                                                       |

<!-- image -->

Atmel Atmel Atmel Corporation 1600 Technology Drive San Jose, CA 95110 USA

<!-- image -->

Tel:

(+1) (408) 441-0311

Fax:

(+1) (408) 487-2600

www.atmel.com

## Enabling Unlimited Possibilities

Atmel Asia Limited Unit 01-5 &amp; 16, 19F BEA Tower, Millennium City 5 418 Kwun Tong Roa Kwun Tong, Kowloon HONG KONG

Tel:

(+852) 2245-6100

Fax:

(+852) 2722-1369

© 2012 Atmel Corporation. All rights reserved.  /  Rev.: 8568E-SEEPR-8/2012

Atmel ® , Atmel logo and combinations thereof, Enabling Unlimited Possibilities ® , and others are registered trademarks or trademarks of Atmel Corporation or its subsidiaries. Other terms and product names may be trademarks of others.

Disclaimer: The information in this document is provided in connection with Atmel products. No license, express or implied, by estoppel or otherwise, to any intellectual property right is granted by this document or in connection with the sale of Atmel products. EXCEPT AS SET FORTH IN THE ATMEL TERMS AND CONDITIONS OF SALES LOCATED ON THE ATMEL WEBSITE, ATMEL ASSUMES NO LIABILITY WHATSOEVER AND DISCLAIMS ANY EXPRESS, IMPLIED OR STATUTORY WARRANTY RELATING TO ITS PRODUCTS INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTY OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE, OR NON-INFRINGEMENT. IN NO EVENT SHALL ATMEL BE LIABLE FOR ANY DIRECT, INDIRECT, CONSEQUENTIAL, PUNITIVE, SPECIAL OR INCIDENTAL DAMAGES (INCLUDING, WITHOUT LIMITATION, DAMAGES FOR LOSS AND PROFITS, BUSINESS INTERRUPTION, OR LOSS OF INFORMATION) ARISING OUT OF THE USE OR INABILITY TO USE THIS DOCUMENT, EVEN IF ATMEL HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES. Atmel makes no representations or warranties with respect to the accuracy or completeness of the contents of this document and reserves the right to make changes to specifications and products descriptions at any time without notice. Atmel does not make any commitment to update the information contained herein. Unless specifically provided otherwise, Atmel products are not suitable for, and shall not be used in, automotive applications. Atmel products are not intended, authorized, or warranted for use as components in applications intended to support or sustain life.

Atmel Munich GmbH Business Campus Parkring 4 D-85748 Garching b. Munich GERMANY

Tel:

(+49) 89-31970-0

Fax:

(+49) 89-3194621

Atmel Japan G.K. 16F Shin-Osaki Kangyo Bldg 1-6-4 Osaki, Shinagawa-ku Tokyo 141-0032 JAPAN

Tel:

(+81) (3) 6417-0300

Fax:

(+81) (3) 6417-0370