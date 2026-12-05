<!-- image -->

## GD25LE32E DATASHEET

<!-- image -->

## Contents

| 1         | FEATURES .........................................................................................................................................................4                                                                                                                                                           |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2         | GENERAL DESCRIPTIONS ..............................................................................................................................5                                                                                                                                                                          |
| 3         | MEMORY ORGANIZATION ...............................................................................................................................9                                                                                                                                                                          |
| 4         | DEVICE OPERATIONS ....................................................................................................................................10                                                                                                                                                                      |
| 4.1       | SPIMODE ............................................................................................................................................................10                                                                                                                                                        |
| 4.2       | QPI MODE............................................................................................................................................................10                                                                                                                                                        |
| 4.3       | HOLDFUNCTION ...................................................................................................................................................10                                                                                                                                                            |
| 5         | DATA PROTECTION ........................................................................................................................................12                                                                                                                                                                    |
|           | STATUS REGISTER ........................................................................................................................................14                                                                                                                                                                    |
| 6         | ..........................................................................................................................17 WRITE ENABLE (WREN) (06H)................................................................................................................................21                                      |
| 7 COMMAND | DESCRIPTIONS                                                                                                                                                                                                                                                                                                                  |
| 7.1 7.2   | WRITE DISABLE (WRDI) (04H)................................................................................................................................21                                                                                                                                                                  |
| 7.3       | READ STATUS REGISTER (RDSR) (05H/35H)..............................................................................................................22                                                                                                                                                                         |
| 7.4       | WRITE STATUS REGISTER (WRSR) (01H)...................................................................................................................22                                                                                                                                                                       |
| 7.5       | WRITE ENABLE FOR VOLATILE STATUS REGISTER (50H).................................................................................................23                                                                                                                                                                            |
| 7.6       | READ DATA BYTES (READ) (03H).............................................................................................................................24                                                                                                                                                                   |
| 7.7       | READ DATA BYTES AT HIGHER SPEED (F AST READ) (0BH)..............................................................................................24                                                                                                                                                                            |
| 7.8       | DUAL OUTPUT FAST READ (3BH)..............................................................................................................................25                                                                                                                                                                   |
| 7.9       | QUAD OUTPUT FAST READ (6BH).............................................................................................................................26                                                                                                                                                                    |
| 7.10 7.11 | DUAL I/O FAST READ (BBH)....................................................................................................................................27 QUAD I/O FAST READ (EBH) ...................................................................................................................................28 |
|           | SET BURST WITH WRAP (77H) .................................................................................................................................30                                                                                                                                                                 |
| 7.12      |                                                                                                                                                                                                                                                                                                                               |
| 7.13 7.14 | PAGE PROGRAM (PP) (02H)....................................................................................................................................30 QUAD PAGE PROGRAM (32H)..................................................................................................................................31     |
| 7.15      | SECTOR ERASE (SE) (20H).......................................................................................................................................32                                                                                                                                                              |
| 7.16      | 32KB BLOCK ERASE (BE32) (52H)...........................................................................................................................33                                                                                                                                                                    |
| 7.17      | 64KB                                                                                                                                                                                                                                                                                                                          |
|           | BLOCK ERASE (BE64) (D8H)...........................................................................................................................33                                                                                                                                                                         |
| 7.18      | CHIP ERASE (CE) (60H/C7H) ..................................................................................................................................34                                                                                                                                                                |
| 7.19      | SET READ PARAMETERS (C0H) .................................................................................................................................35                                                                                                                                                                 |
| 7.20      | READ MANUFACTURE ID/ DEVICE ID (REMS) (90H) ...................................................................................................35                                                                                                                                                                             |
| 7.21      | READ I DENTIFICATION (RDID) (9FH).........................................................................................................................36                                                                                                                                                                  |
| 7.22      | READ UNIQUE ID (4BH)..........................................................................................................................................37                                                                                                                                                              |
| 7.23      | ERASE SECURITY REGISTERS (44H) ............................................................................................................................38                                                                                                                                                                 |
| 7.24      | PROGRAM SECURITY REGISTERS (42H).......................................................................................................................39                                                                                                                                                                     |
| 7.25      | READ SECURITY REGISTERS (48H) .............................................................................................................................39                                                                                                                                                                 |
| 7.26      | ENABLE RESET (66H) AND RESET (99H).....................................................................................................................40                                                                                                                                                                     |

<!-- image -->

7.27

7.28

7.29

7.30

7.31

7.32

7.33

7.34

Uniform Sector

BURST READ WITH WRAP (0CH)  ...............................................................................................................................  41

PROGRAM/ERASE SUSPEND (PES) (75H) ................................................................................................................... 41

PROGRAM/ERASE RESUME (PER) (7AH) ................................................................................................................... 42

DEEP POWER-DOWN (DP) (B9H)  .............................................................................................................................  43

RELEASE FROM DEEP POWER-DOWN AND READ DEVICE ID (RDI) (ABH) ......................................................................... 43

ENABLE QPI (38H) ................................................................................................................................................  45

DISABLE QPI (FFH) ................................................................................................................................................  45

READ SERIAL FLASH DISCOVERABLE PARAMETER (5AH)  ................................................................................................. 45

ELECTRICAL CHARACTERISTICS

8.1

..............................................................................................................  47

POWER-ON TIMING  ................................................................................................................................................  47

8.2

8.3

8.4

8.5

8.6

INITIAL DELIVERY STATE ...........................................................................................................................................  47

ABSOLUTE MAXIMUM RATINGS ................................................................................................................................  47

CAPACITANCE MEASUREMENT CONDITIONS................................................................................................................. 48

DC CHARACTERISTICS ..............................................................................................................................................  49

AC CHARACTERISTICS ..............................................................................................................................................  52

ORDERING INFORMATION

9.1

............................................................................................................................  59

VALID PART NUMBERS ............................................................................................................................................  60

10

10.1

10.2

10.3

10.4

10.5

PACKAGE INFORMATION

.........................................................................................................................  62

PACKAGE USON8 (3X2MM, 0.45MM THICKNESS)  ....................................................................................................... 62

PACKAGE USON8 (3X4MM)  ....................................................................................................................................  63

PACKAGE USON8 (4X4MM)  ....................................................................................................................................  64

PACKAGE WLCSP (4-4 FUNCTIONAL BALL ARRAY) ........................................................................................................ 65

PACKAGE WLCSP (3-2-3 FUNCTIONAL BALL ARRAY)  ..................................................................................................... 66

REVISION HISTORY

....................................................................................................................................  67

8

9

11

<!-- image -->

## 1 FEATURES

- ◆ 32M-bit Serial Flash
- 4096K-Byte
- 256 Bytes per programmable page
- ◆ Standard, Dual, Quad SPI, QPI
- Standard SPI: SCLK, CS#, SI, SO, WP#, HOLD#
- Dual SPI: SCLK, CS#, IO0, IO1, WP#, HOLD#
- Quad SPI: SCLK, CS#, IO0, IO1, IO2, IO3
- QPI: SCLK, CS#, IO0, IO1, IO2, IO3
- ◆ High Speed Clock Frequency
- 133MHz for fast read with 30PF load
- Dual I/O Data transfer up to 266Mbits/s
- Quad I/O Data transfer up to 532Mbits/s
- QPI Mode Data transfer up to 532Mbits/s
- ◆ Software/Hardware Write Protection
- Write protect all/portion of memory via software
- Enable/Disable protection with WP# Pin
- T op/Bottom Block protection
- ◆ Endurance and Data Retention
- Minimum 100,000 Program/Erase Cycles
- 20-year data retention typical
- ◆ Allows XiP (eXecute in Place) Operation
- High speed Read reduce overall XiP instruction fetch time
- Continuous Read with Wrap further reduce data latency to fill up SoC cache
- ◆ Fast Program/Erase Speed
- Page Program time: 0.4ms typical
- Sector Erase time: 40ms typical
- Block Erase time: 0.15s/0.2s typical
- Chip Erase time: 8s typical
- ◆ Flexible Architecture
- Uniform Sector of 4K-Byte
- Uniform Block of 32/64K-Byte
- ◆ Low Power Consumption
- 10μA typical standby current
- 0.2μA typical deep power down current
- ◆ Advanced Security Features
- 128-bit Unique ID for each device
- Serial Flash Discoverable parameters (SFDP) register
- 3x1024-Byte Security Registers With OTP Locks
- ◆ Single Power Supply Voltage
- Full voltage range: 1.65-2.0V
- ◆ Package Information
- USON8 (3x2mm, 0.45mm thickness)
- USON8 (3x4mm)
- USON8 (4x4mm, 0.45mm thickness)
- WLCSP

<!-- image -->

## 2 GENERAL DESCRIPTIONS

The GD25LE32E (32M-bit) Serial flash supports the standard Serial Peripheral Interface (SPI), and the Dual/Quad SPI: Serial Clock, Chip Select, Serial Data I/O0 (SI), I/O1 (SO), I/O2 (WP#), I/O3 (HOLD#). The Dual I/O data is transferred with speed of 266Mbit/s, and the Quad I/O data is transferred with speed of 532Mbit/s.

## CONNECTION DIAGRAM

<!-- image -->

## PIN DESCRIPTION

Table 1. Pin Description for USON8 Package

|   Pin No. | Pin Name    | I/O   | Description                               |
|-----------|-------------|-------|-------------------------------------------|
|         1 | CS#         | I     | Chip Select Input                         |
|         2 | SO (IO1)    | I/O   | Data Output (Data Input Output 1)         |
|         3 | WP# (IO2)   | I/O   | Write Protect Input (Data Input Output 2) |
|         4 | VSS         |       | Ground                                    |
|         5 | SI (IO0)    | I/O   | Data Input (Data Input Output 0)          |
|         6 | SCLK        | I     | Serial Clock Input                        |
|         7 | HOLD# (IO3) | I/O   | Hold Input (Data Input Output 3)          |
|         8 | VCC         |       | Power Supply                              |

Note: CS# must be driven high if chip is not selected. Please don't leave CS# floating any time after power is on.

<!-- image -->

<!-- image -->

WLCSP(2x4 functional ball array, GD25LE32ELxxR)

Table 2. Pin Description for WLCSP (2x4 function ball array) Package

| Pin No.   | Pin Name    | I/O   | Description                               |
|-----------|-------------|-------|-------------------------------------------|
| A2        | CS#         | I     | Chip Select Input                         |
| B2        | SO(IO1)     | I/O   | Data Output (Data Input Output 1)         |
| C2        | WP#(IO2)    | I/O   | Write Protect Input (Data Input Output 2) |
| D2        | VSS         |       | Ground                                    |
| D1        | SI(IO0)     | I/O   | Data Input (Data Input Output 0)          |
| C1        | SCLK        | I     | Serial Clock Input                        |
| B1        | HOLD#/(IO3) | I/O   | Hold Input (Data Input Output 3)          |
| A1        | VCC         |       | Power Supply                              |

Note: CS# must be driven high if chip is not selected. Please don't leave CS# floating any time after power is on.

<!-- image -->

Dual and Quad Serial Flash

<!-- image -->

WLCSP(3-2-3 functional ball array, GD25LE32E3xxR)

Table 3. Pin Description for WLCSP (3-2-3 function ball array) Package

| Pin No.   | Pin Name    | I/O   | Description                               |
|-----------|-------------|-------|-------------------------------------------|
| B3        | CS#         | I     | Chip Select Input                         |
| D3        | SO (IO1)    | I/O   | Data Output (Data Input Output 1)         |
| F3        | WP# (IO2)   | I/O   | Write Protect Input (Data Input Output 2) |
| C2        | VSS         |       | Ground                                    |
| E2        | SI (IO0)    | I/O   | Data Input (Data Input Output 0)          |
| F1        | SCLK        | I     | Serial Clock Input                        |
| D1        | HOLD# (IO3) | I/O   | Hold Input (Data Input Output 3)          |
| B1        | VCC         |       | Power Supply                              |
| Multiple  | NC          |       | No Connection                             |

Note: CS# must be driven high if chip is not selected. Please don't leave CS# floating any time after power is on.

<!-- image -->

## BLOCK DIAGRAM

<!-- image -->

<!-- image -->

Uniform Sector

Dual and Quad Serial Flash

## 3 MEMORY ORGANIZATION

## GD25LE32E

| Each device has   | Each block has   | Each sector has   | Each page has   |         |
|-------------------|------------------|-------------------|-----------------|---------|
| 4M                | 64/32K           | 4K                | 256             | Bytes   |
| 16K               | 256/128          | 16                | -               | pages   |
| 1K                | 16/8             | -                 | -               | sectors |
| 64/128            | -                | -                 | -               | blocks  |

## UNIFORM BLOCK SECTOR ARCHITECTURE

GD25LE32E 64K Bytes Block Sector Architecture

| Block   | Sector   | Address range   | Address range   |
|---------|----------|-----------------|-----------------|
| 63      | 1023     | 3FF000H         | 3FFFFFH         |
| 63      | ……       | ……              | ……              |
| 63      | 1008     | 3F0000H         | 3F0FFFH         |
| 62      | 1007     | 3EF000H         | 3EFFFFH         |
| 62      | ……       | ……              | ……              |
| 62      | 992      | 3E0000H         | 3E0FFFH         |
| ……      | ……       | ……              | ……              |
| ……      | ……       | ……              | ……              |
| ……      | ……       | ……              | ……              |
| ……      | ……       | ……              | ……              |
| ……      | ……       | ……              | ……              |
| ……      | ……       | ……              | ……              |
| 2       | 47       | 02F000H         | 02FFFFH         |
| 2       | ……       | ……              | ……              |
| 2       | 32       | 020000H         | 020FFFH         |
| 1       | 31       | 01F000H         | 01FFFFH         |
| 1       | ……       | ……              | ……              |
| 1       | 16       | 010000H         | 010FFFH         |
| 0       | 15       | 00F000H         | 00FFFFH         |
| 0       | ……       | ……              | ……              |
| 0       | 0        | 000000H         | 000FFFH         |

<!-- image -->

## 4 DEVICE OPERATIONS

## 4.1 SPI Mode

## Standard SPI

The GD25LE32E features a serial peripheral interface on 4 signals bus: Serial Clock (SCLK), Chip Select (CS#), Serial Data Input (SI) and Serial Data Output (SO). Both SPI bus mode 0 and 3 are supported. Input data is latched on the rising edge of SCLK and data shifts out on the falling edge of SCLK.

## Dual SPI

The GD25LE32E supports Dual SPI operation when using the 'Dual Output Fast Read' and 'Dual I/O Fast Read' (3BH and BBH) commands. These commands allow data to be transferred to or from the device at twice the rate of the standard SPI. When using the Dual SPI commands, the SI and SO pins become bidirectional I/O pins: IO0 and IO1.

## Quad SPI

The GD25LE32E supports Quad SPI operation when using the 'Quad Output Fast Read', 'Quad I/O Fast Read' (6BH, EBH) commands. These commands allow data to be transferred to or from the device at four times the rate of the standard SPI. When using the Quad SPI commands, the SI and SO pins become bidirectional I/O pins: IO0 and IO1, and the WP# and HOLD# pins become bidirectional I/O pins: IO2 and IO3. The Quad SPI commands require the non-volatile Quad Enable bit (QE) in Status Register set to 1.

## 4.2 QPI Mode

The  GD25LE32E  supports  Quad  Peripheral  Interface  (QPI)  operations  only  when  the  device  is  switched  from Standard/Dual/Quad SPI mode to QPI mode using the 'Enable the QPI (38H)' command. The QPI mode utilizes all four IO pins to input the command code. Standard/Dual/Quad SPI mode and QPI mode are exclusive. Only one mode can be active at any given times. 'Enable the QPI (38H)' and 'Disable the QPI (FFH)' commands are used to switch between these two modes.  Upon  power-up  and  after  software  reset  using  'Reset  (99H)'  command,  the  default  state  of  the  device  is Standard/Dual/Quad SPI mode. The QPI commands require the non-volatile Quad Enable bit (QE) in Status Register set to 1.

## 4.3 HOLD Function

The HOLD function is available when QE=0. If QE=1, The HOLD function is disabled, and the HOLD# pin acts as dedicated data I/O pin.

The HOLD# signal goes low to stop any serial communications with the device, except the operation of write status register, programming, or erasing in progress.

The operation of HOLD needs CS# keep low, and starts on falling edge of the HOLD# signal, with SCLK signal being low. If SCLK is not low, HOLD operation will not start until SCLK is low. The HOLD condition ends on rising edge of HOLD# signal with SCLK being low. If SCLK is not low, HOLD operation will not end until SCLK is low.

The SO is high impedance, both SI and SCLK don't care during the HOLD operation. If CS# is driven high during HOLD operation, it will reset the internal logic of the device. To re-start communication with the chip, the HOLD# must be at high and then CS# must be at low.

<!-- image -->

Uniform Sector

Dual and Quad Serial Flash

## Figure 1 HOLD Condition

<!-- image -->

<!-- image -->

## 5 DATA PROTECTION

The GD25LE32E provide the following data protection methods:

- ◆ Write Enable (WREN) command: The WREN command is set the Write Enable Latch bit (WEL). The WEL bit will return to reset by the following situation:
- -Power-Up / Software Reset (66H+99H)
- -Write Disable (WRDI)
- -Write Status Register (WRSR)
- -Page Program (PP)
- -Sector Erase (SE) / Block Erase (BE) / Chip Erase (CE)
- ◆ Software Protection Mode: The Block Protect bits (BP4-BP0) define the section of the memory array that can be read but not changed.
- ◆ Hardware Protection Mode: WP# goes low to protect the Block Protect bits (BP4-BP0) and the SRP bits (SRP1 and SRP0).
- ◆ Deep Power-Down Mode: In Deep Power-Down Mode, all commands are ignored except the Release from Deep Power-Down Mode command and Software Reset (66H+99H).
- ◆ Write Inhibit Voltage (VWI): Device would reset automatically when VCC is below a certain threshold VWI.

Table 4. GD25LE32E Protected area size (CMP=0)

| Status Register Content   | Status Register Content   | Status Register Content   | Status Register Content   | Status Register Content   | Memory Content   | Memory Content   | Memory Content   | Memory Content   |
|---------------------------|---------------------------|---------------------------|---------------------------|---------------------------|------------------|------------------|------------------|------------------|
| BP4                       | BP3                       | BP2                       | BP1                       | BP0                       | Blocks           | Addresses        | Density          | Portion          |
| X                         | X                         | 0                         | 0                         | 0                         | NONE             | NONE             | NONE             | NONE             |
| 0                         | 0                         | 0                         | 0                         | 1                         | 63               | 3F0000H-3FFFFFH  | 64KB             | Upper 1/64       |
| 0                         | 0                         | 0                         | 1                         | 0                         | 62 to 63         | 3E0000H-3FFFFFH  | 128KB            | Upper 1/32       |
| 0                         | 0                         | 0                         | 1                         | 1                         | 60 to 63         | 3C0000H-3FFFFFH  | 256KB            | Upper 1/16       |
| 0                         | 0                         | 1                         | 0                         | 0                         | 56 to 63         | 380000H-3FFFFFH  | 512KB            | Upper 1/8        |
| 0                         | 0                         | 1                         | 0                         | 1                         | 48 to 63         | 300000H-3FFFFFH  | 1MB              | Upper 1/4        |
| 0                         | 0                         | 1                         | 1                         | 0                         | 32 to 63         | 200000H-3FFFFFH  | 2MB              | Upper 1/2        |
| 0                         | 1                         | 0                         | 0                         | 1                         | 0                | 000000H-00FFFFH  | 64KB             | Lower 1/64       |
| 0                         | 1                         | 0                         | 1                         | 0                         | 0 to 1           | 000000H-01FFFFH  | 128KB            | Lower 1/32       |
| 0                         | 1                         | 0                         | 1                         | 1                         | 0 to 3           | 000000H-03FFFFH  | 256KB            | Lower 1/16       |
| 0                         | 1                         | 1                         | 0                         | 0                         | 0 to 7           | 000000H-07FFFFH  | 512KB            | Lower 1/8        |
| 0                         | 1                         | 1                         | 0                         | 1                         | 0 to 15          | 000000H-0FFFFFH  | 1MB              | Lower 1/4        |
| 0                         | 1                         | 1                         | 1                         | 0                         | 0 to 31          | 000000H-1FFFFFH  | 2MB              | Lower 1/2        |
| X                         | X                         | 1                         | 1                         | 1                         | 0 to 63          | 000000H-3FFFFFH  | 4MB              | ALL              |
| 1                         | 0                         | 0                         | 0                         | 1                         | 63               | 3FF000H-3FFFFFH  | 4KB              | Top Block        |
| 1                         | 0                         | 0                         | 1                         | 0                         | 63               | 3FE000H-3FFFFFH  | 8KB              | Top Block        |
| 1                         | 0                         | 0                         | 1                         | 1                         | 63               | 3FC000H-3FFFFFH  | 16KB             | Top Block        |
| 1                         | 0                         | 1                         | 0                         | X                         | 63               | 3F8000H-3FFFFFH  | 32KB             | Top Block        |
| 1                         | 0                         | 1                         | 1                         | 0                         | 63               | 3F8000H-3FFFFFH  | 32KB             | Top Block        |
| 1                         | 1                         | 0                         | 0                         | 1                         | 0                | 000000H-000FFFH  | 4KB              | Bottom Block     |
| 1                         | 1                         | 0                         | 1                         | 0                         | 0                | 000000H-001FFFH  | 8KB              | Bottom Block     |

<!-- image -->

|   1 |   1 |   0 |   1 | 1   |   0 | 000000H-003FFFH   | 16KB   | Bottom Block   |
|-----|-----|-----|-----|-----|-----|-------------------|--------|----------------|
|   1 |   1 |   1 |   0 | X   |   0 | 000000H-007FFFH   | 32KB   | Bottom Block   |
|   1 |   1 |   1 |   1 | 0   |   0 | 000000H-007FFFH   | 32KB   | Bottom Block   |

Table 5. GD25LE32E Protected area size (CMP=1)

| Status Register Content   | Status Register Content   | Status Register Content   | Status Register Content   | Status Register Content   | Memory Content   | Memory Content   | Memory Content   | Memory Content   |
|---------------------------|---------------------------|---------------------------|---------------------------|---------------------------|------------------|------------------|------------------|------------------|
| BP4                       | BP3                       | BP2                       | BP1                       | BP0                       | Blocks           | Addresses        | Density          | Portion          |
| X                         | X                         | 0                         | 0                         | 0                         | ALL              | 000000H-3FFFFFH  | 4MB              | ALL              |
| 0                         | 0                         | 0                         | 0                         | 1                         | 0 to 62          | 000000H-3EFFFFH  | 4032KB           | Lower 63/64      |
| 0                         | 0                         | 0                         | 1                         | 0                         | 0 to 61          | 000000H-3DFFFFH  | 3968KB           | Lower 31/32      |
| 0                         | 0                         | 0                         | 1                         | 1                         | 0 to 59          | 000000H-3BFFFFH  | 3840KB           | Lower 15/16      |
| 0                         | 0                         | 1                         | 0                         | 0                         | 0 to 55          | 000000H-37FFFFH  | 3584KB           | Lower 7/8        |
| 0                         | 0                         | 1                         | 0                         | 1                         | 0 to 47          | 000000H-2FFFFFH  | 3MB              | Lower 3/4        |
| 0                         | 0                         | 1                         | 1                         | 0                         | 0 to 31          | 000000H-1FFFFFH  | 2MB              | Lower 1/2        |
| 0                         | 1                         | 0                         | 0                         | 1                         | 1 to 63          | 010000H-3FFFFFH  | 4032KB           | Upper 63/64      |
| 0                         | 1                         | 0                         | 1                         | 0                         | 2 to 63          | 020000H-3FFFFFH  | 3968KB           | Upper 31/32      |
| 0                         | 1                         | 0                         | 1                         | 1                         | 4 to 63          | 040000H-3FFFFFH  | 3840KB           | Upper 15/16      |
| 0                         | 1                         | 1                         | 0                         | 0                         | 8 to 63          | 080000H-3FFFFFH  | 3584KB           | Upper 7/8        |
| 0                         | 1                         | 1                         | 0                         | 1                         | 16 to 63         | 100000H-3FFFFFH  | 3MB              | Upper 3/4        |
| 0                         | 1                         | 1                         | 1                         | 0                         | 32 to 63         | 200000H-3FFFFFH  | 2MB              | Upper 1/2        |
| X                         | X                         | 1                         | 1                         | 1                         | NONE             | NONE             | NONE             | NONE             |
| 1                         | 0                         | 0                         | 0                         | 1                         | 0 to 63          | 000000H-3FEFFFH  | 4092KB           | L-1023/1024      |
| 1                         | 0                         | 0                         | 1                         | 0                         | 0 to 63          | 000000H-3FDFFFH  | 4088KB           | L-511/512        |
| 1                         | 0                         | 0                         | 1                         | 1                         | 0 to 63          | 000000H-3FBFFFH  | 4080KB           | L-255/256        |
| 1                         | 0                         | 1                         | 0                         | X                         | 0 to 63          | 000000H-3F7FFFH  | 4064KB           | L-127/128        |
| 1                         | 0                         | 1                         | 1                         | 0                         | 0 to 63          | 000000H-3F7FFFH  | 4064KB           | L-127/128        |
| 1                         | 1                         | 0                         | 0                         | 1                         | 0 to 63          | 001000H-3FFFFFH  | 4092KB           | U-1023/1024      |
| 1                         | 1                         | 0                         | 1                         | 0                         | 0 to 63          | 002000H-3FFFFFH  | 4088KB           | U-511/512        |
| 1                         | 1                         | 0                         | 1                         | 1                         | 0 to 63          | 004000H-3FFFFFH  | 4080KB           | U-255/256        |
| 1                         | 1                         | 1                         | 0                         | X                         | 0 to 63          | 008000H-3FFFFFH  | 4064KB           | U-127/128        |
| 1                         | 1                         | 1                         | 1                         | 0                         | 0 to 63          | 008000H-3FFFFFH  | 4064KB           | U-127/128        |

<!-- image -->

## 6 STATUS REGISTER

Table 6. Status Register-SR No.1

| No.   | Name   | Description                    | Note                  |
|-------|--------|--------------------------------|-----------------------|
| S7    | SRP0   | Status Register Protection Bit | Non-volatile writable |
| S6    | BP4    | Block Protect Bit              | Non-volatile writable |
| S5    | BP3    | Block Protect Bit              | Non-volatile writable |
| S4    | BP2    | Block Protect Bit              | Non-volatile writable |
| S3    | BP1    | Block Protect Bit              | Non-volatile writable |
| S2    | BP0    | Block Protect Bit              | Non-volatile writable |
| S1    | WEL    | Write Enable Latch             | Volatile, read only   |
| S0    | WIP    | Erase/Write In Progress        | Volatile, read only   |

Table 7. Status Register-SR No.2

| No.   | Name   | Description                    | Note                        |
|-------|--------|--------------------------------|-----------------------------|
| S15   | SUS1   | Erase Suspend Bit              | Volatile, read only         |
| S14   | CMP    | Complement Protect Bit         | Non-volatile writable       |
| S13   | LB3    | Security Register Lock Bit     | Non-volatile writable (OTP) |
| S12   | LB2    | Security Register Lock Bit     | Non-volatile writable (OTP) |
| S11   | LB1    | Security Register Lock Bit     | Non-volatile writable (OTP) |
| S10   | SUS2   | Program Suspend Bit            | Volatile, read only         |
| S9    | QE     | Quad Enable Bit                | Non-volatile writable       |
| S8    | SRP1   | Status Register Protection Bit | Non-volatile writable       |

The status and control bits of the Status Register are as follows:

## WIP bit

The Write in Progress (WIP) bit indicates whether the memory is busy in program/erase/write status register progress. When WIP bit sets to 1, means the device is busy in program/erase/write status register progress, when WIP bit sets 0, means the device is not in program/erase/write status register progress.

## WEL bit

The Write Enable Latch (WEL) bit indicates the status of the internal Write Enable Latch. When set to 1 the internal Write Enable Latch is set, when set to 0 the internal Write Enable Latch is reset and no Write Status Register, Program or Erase command is accepted.

## BP4, BP3, BP2, BP1, BP0 bits

The Block Protect (BP4, BP3, BP2, BP1, and BP0) bits are non-volatile. They define the size of the area to be software protected against Program and Erase commands. These bits are written with the Write Status Register (WRSR) command. When the Block Protect (BP4, BP3, BP2, BP1, BP0) bits are set to 1, the relevant memory area (as defined in Table 3&amp;4) becomes protected against Page Program (PP), Sector Erase (SE) and Block Erase (BE) commands. The Block Protect (BP4, BP3, BP2, BP1, and BP0) bits can be written provided that the Hardware Protected mode has not been set. The Chip

<!-- image -->

Erase (CE) command is executed, if the Block Protect (BP2, BP1, and BP0) bits are 0 and CMP=0 or the Block Protect (BP2, BP1, and BP0) bits are 1 and CMP=1.

## SRP1, SRP0 bits

The Status Register Protect (SRP1 and SRP0) bits are non-volatile Read/Write bits in the status register. The SRP bits control  the  method  of  write  protection:  software  protection,  hardware  protection,  power  supply  lock-down  or  one  time programmable protection.

|   SRP1 |   SRP0 | #WP   | Status Register                | Description                                                                                            |
|--------|--------|-------|--------------------------------|--------------------------------------------------------------------------------------------------------|
|      0 |      0 | X     | Software Protected             | The Status Register can be written to after a Write Enable command, WEL=1.(Default)                    |
|      0 |      1 | 0     | Hardware Protected             | WP#=0, the Status Register locked and cannot be written to.                                            |
|      0 |      1 | 1     | Hardware Unprotected           | WP#=1, the Status Register is unlocked and can be written to after a Write Enable command, WEL=1.      |
|      1 |      0 | X     | Power Supply Lock- Down (1)(2) | Status Register is protected and cannot be written to again until the next Power-Down, Power-Up cycle. |
|      1 |      1 | X     | One Time Program (2)           | Status Register is permanently protected and cannot be written to.                                     |

## NOTE:

1. When SRP1, SRP0= (1, 0), a Power-Down, Power-Up cycle will change SRP1, SRP0 to (0, 0) state.
2. This feature is available on special order. Please contact GigaDevice for details.

## QE bit

The Quad Enable (QE) bit is a non-volatile Read/Write bit in the Status Register that allows Quad operation. When the QE bit is set to 0 (Default) the WP# pin and HOLD# pin are enable. When the QE pin is set to 1, the Quad IO2 and IO3 pins are enabled. (It is best to set the QE bit to 0 to avoid short issues if the WP# or HOLD# pin is tied directly to the power supply or ground.)

## LB3, LB2, LB1 bits

The LB3, LB2 and LB1 bits are non-volatile One Time Program (OTP) bits in Status Register (S13, S12 and S11) that provide the write protect control and status to the Security Registers. The default state of LB3, LB2 and LB1 bits are 0, the security registers are unlocked. The LB3, LB2 and LB1 bits can be set to 1 individually using the Write Register instruction. The LB3, LB2 and LB1 bits are One Time Programmable, once they are set to 1, the Security Registers will become readonly permanently.

## CMP bit

The CMP bit is a non-volatile Read/Write bit in the Status Register (S14). It is used in conjunction with the BP4-BP0 bits to provide more flexibility for the array protection. Please see the Status registers Memory Protection table for details. The default setting is CMP=0.

## SUS1, SUS2 bits

The SUS1 and SUS2 bits are read only bits in the status register (S15 and S10) that are set to 1 after executing an Erase/ Program Suspend (75H) command (The Erase Suspend will set the SUS1 bit to 1, and the Program Suspend will set the

<!-- image -->

GD25LE32E

Dual and Quad Serial Flash

SUS2 bit to 1). The SUS1 and SUS2 bits are cleared to 0 by Erase/Program Resume (7AH) command, software reset (66H+99H) command, as well as a power-down, power-up cycle.

<!-- image -->

## 7 COMMAND DESCRIPTIONS

All commands, addresses and data are shifted in and out of the device, beginning with the most significant bit on the first rising edge of SCLK after CS# is driven low. Then, the one-byte command code must be shifted in to the device, with most significant bit first on SI, and each bit is latched on the rising edges of SCLK.

Every command sequence starts with a one-byte command code. Depending on the command, this might be followed by address bytes, or by data bytes, or by both or none. CS# must be driven high after the last bit of the command sequence has been completed. For the command of Read, Fast Read, Read Status Register or Release from Deep Power-Down, and Read Device ID, the shifted-in command sequence is followed by a data-out sequence. All read instruction can be completed after any bit  of  the  data-out  sequence  is being shifted  out,  and  then  CS# must  be  driven high  to  return  to deselected status.

For the command of Page Program, Sector Erase, Block Erase, Chip Erase, Write Status Register, Write Enable, Write Disable or Deep Power-Down command, CS# must be driven high exactly at a byte boundary, otherwise the command is rejected, and is not executed. That is CS# must be driven high when the number of clock pulses after CS# being driven low is an exact multiple of eight. For Page Program, if at any time the input byte is not a full byte, nothing will happen and WEL will not be reset.

Table 8. Commands (Standard/Dual/Quad SPI)

| Command Name               | Byte 1   | Byte 2      | Byte 3     | Byte 4    | Byte 5    | Byte 6      | Byte 7   | Byte 8      | Byte 9   |
|----------------------------|----------|-------------|------------|-----------|-----------|-------------|----------|-------------|----------|
| Write Enable               | 06H      |             |            |           |           |             |          |             |          |
| Write Disable              | 04H      |             |            |           |           |             |          |             |          |
| Read Status Register- 1    | 05H      | (S7-S0)     | (cont.)    |           |           |             |          |             |          |
| Read Status Register- 2    | 35H      | (S15-S8)    | (cont.)    |           |           |             |          |             |          |
| Write Status Register- 1&2 | 01H      | S7-S0       | S15-S8     |           |           |             |          |             |          |
| Volatile SR write Enable   | 50H      |             |            |           |           |             |          |             |          |
| Read Data                  | 03H      | A23-A16     | A15-A8     | A7-A0     | (D7-D0)   | (cont.)     |          |             |          |
| Fast Read                  | 0BH      | A23-A16     | A15-A8     | A7-A0     | dummy     | (D7-D0)     | (cont.)  |             |          |
| Dual Output Fast Read      | 3BH      | A23-A16     | A15-A8     | A7-A0     | dummy     | (D7-D0) (1) | (cont.)  |             |          |
| Quad Output Fast Read      | 6BH      | A23-A16     | A15-A8     | A7-A0     | dummy     | (D7-D0) (2) | (cont.)  |             |          |
| Dual I/O Fast Read         | BBH      | A23-A16 (3) | A15-A8 (3) | A7-A0 (3) | M7-M0 (4) | (D7-D0) (1) | (cont.)  |             |          |
| Quad I/O Fast Read         | EBH      | A23-A16 (5) | A15-A8 (5) | A7-A0 (5) | M7-M0 (6) | dummy       | dummy    | (D7-D0) (2) | (cont.)  |
| Set Burst with Wrap        | 77H      | dummy (7)   | dummy (7)  | dummy (7) | W7-W0 (7) |             |          |             |          |
| Page Program               | 02H      | A23-A16     | A15-A8     | A7-A0     | D7-D0     | Next Byte   |          |             |          |
| Quad Page Program          | 32H      | A23-A16     | A15-A8     | A7-A0     | D7-D0 (8) | Next Byte   |          |             |          |
| Sector Erase               | 20H      | A23-A16     | A15-A8     | A7-A0     |           |             |          |             |          |
| Block Erase (32K)          | 52H      | A23-A16     | A15-A8     | A7-A0     |           |             |          |             |          |

<!-- image -->

## Uniform Sector Dual and Quad Serial Flash

| Block Erase (64K)                               | D8H     | A23-A16      | A15-A8     | A7-A0     |              |              |         |
|-------------------------------------------------|---------|--------------|------------|-----------|--------------|--------------|---------|
| Chip Erase                                      | 60H/C7H |              |            |           |              |              |         |
| Read Manufacturer/ Device ID                    | 90H     | 00H          | 00H        | 00H       | (MID7- MID0) | (ID7-ID0)    | (cont.) |
| Read Identification                             | 9FH     | (MID7- MID0) | (ID15-ID8) | (ID7-ID0) | (cont.)      |              |         |
| Read Unique ID                                  | 4BH     | 00H          | 00H        | 00H       | dummy        | (UID7- UID0) | (cont.) |
| Erase Security Registers (9)                    | 44H     | A23-A16      | A15-A8     | A7-A0     |              |              |         |
| Program Security Registers (9)                  | 42H     | A23-A16      | A15-A8     | A7-A0     | D7-D0        | Next Byte    |         |
| Read Security Registers (9)                     | 48H     | A23-A16      | A15-A8     | A7-A0     | dummy        | (D7-D0)      | (cont.) |
| Enable Reset                                    | 66H     |              |            |           |              |              |         |
| Reset                                           | 99H     |              |            |           |              |              |         |
| Program/Erase Suspend                           | 75H     |              |            |           |              |              |         |
| Program/Erase Resume                            | 7AH     |              |            |           |              |              |         |
| Deep Power-Down                                 | B9H     |              |            |           |              |              |         |
| Release From Deep Power-Down                    | ABH     |              |            |           |              |              |         |
| Release From Deep Power-Down and Read Device ID | ABH     | dummy        | dummy      | dummy     | (ID7-ID0)    | (cont.)      |         |
| Enable QPI                                      | 38H     |              |            |           |              |              |         |
| Read Serial Flash Discoverable Parameter        | 5AH     | A23-A16      | A15-A8     | A7-A0     | dummy        | (D7-D0)      | (cont.) |

## Table 9. Commands (QPI)

| Command Name              | Byte 1   | Byte 2   | Byte 3   | Byte 4   | Byte 5   | Byte 6   | Byte 7   | Byte 8   |
|---------------------------|----------|----------|----------|----------|----------|----------|----------|----------|
| Clock Number              | (0,1)    | (2,3)    | (4,5)    | (6,7)    | (8,9)    | (10,11)  | (12,13)  | (14,15)  |
| Write Enable              | 06H      |          |          |          |          |          |          |          |
| Write Disable             | 04H      |          |          |          |          |          |          |          |
| Read Status Register-1    | 05H      | (S7-S0)  |          |          |          |          |          |          |
| Read Status Register-2    | 35H      | (S15-S8) |          |          |          |          |          |          |
| Write Status Register-1&2 | 01H      | S7-S0    | S15-S8   |          |          |          |          |          |
| Volatile SR Write Enable  | 50H      |          |          |          |          |          |          |          |
| Fast Read                 | 0BH      | A23-A16  | A15-A8   | A7-A0    | dummy    | dummy    | (D7-D0)  | (cont.)  |
| Quad I/O Fast Read        | EBH      | A23-A16  | A15-A8   | A7-A0    | M7-M0    | dummy    | (D7-D0)  | (cont.)  |

<!-- image -->

Uniform Sector

Dual and Quad Serial Flash

| Page Program                                     | 02H     | A23-A16      | A15-A8     | A7-A0     | D7-D0        | Next Byte   |         |         |
|--------------------------------------------------|---------|--------------|------------|-----------|--------------|-------------|---------|---------|
| Sector Erase                                     | 20H     | A23-A16      | A15-A8     | A7-A0     |              |             |         |         |
| Block Erase (32K)                                | 52H     | A23-A16      | A15-A8     | A7-A0     |              |             |         |         |
| Block Erase (64K)                                | D8H     | A23-A16      | A15-A8     | A7-A0     |              |             |         |         |
| Chip Erase                                       | 60H/C7H |              |            |           |              |             |         |         |
| Set Read Parameters                              | C0H     | P7-P0        |            |           |              |             |         |         |
| Manufacturer/Device ID                           | 90H     | dummy        | dummy      | 00H       | (MID7- MID0) | (ID7-ID0)   | (cont.) |         |
| Read Identification                              | 9FH     | (MID7- MID0) | (ID15-ID8) | (ID7-ID0) | (cont.)      |             |         |         |
| Enable Reset                                     | 66H     |              |            |           |              |             |         |         |
| Reset                                            | 99H     |              |            |           |              |             |         |         |
| Burst Read with Wrap                             | 0CH     | A23-A16      | A15-A8     | A7-A0     | dummy        | dummy       | (D7-D0) | (cont.) |
| Program/Erase Suspend                            | 75H     |              |            |           |              |             |         |         |
| Program/Erase Resume                             | 7AH     |              |            |           |              |             |         |         |
| Deep Power-Down                                  | B9H     |              |            |           |              |             |         |         |
| Release From Deep Power-Down                     | ABH     |              |            |           |              |             |         |         |
| Release From Deep Power-Down, And Read Device ID | ABH     | dummy        | dummy      | dummy     | (ID7-ID0)    | (cont.)     |         |         |
| Disable QPI                                      | FFH     |              |            |           |              |             |         |         |
| Read Serial Flash Discoverable Parameter         | 5AH     | A23-A16      | A15-A8     | A7-A0     | dummy        | dummy       | (D7-D0) | (cont.) |

## Note:

```
1. Dual Output data IO0 = (D6, D4, D2, D0) IO1 = (D7, D5, D3, D1) 2. Quad Output Data IO0 = (D4, D0, …) IO1 = (D5, D1, …) IO2 = (D6, D2, …) IO3 = (D7, D3, …) 3. Dual Input Address IO0 = A22, A20, A18, A16, A14, A12, A10, A8        A6, A4, A2, A0 IO1 = A23, A21, A19, A17, A15, A13, A11, A9        A7, A5, A3, A1 4. Dual Input Mode bit IO0 = M6, M4, M2, M0 IO1 = M7, M5, M3, M1 5. Quad Input Address IO0 = A20, A16, A12, A8,    A4, A0 IO1 = A21, A17, A13, A9,    A5, A1
```

<!-- image -->

## Dual and Quad Serial Flash

<!-- formula-not-decoded -->

IO3= C7, C3,    A23, A19,    A15, A11,    A7, A3,    D7, D3,    D7, D3

## TABLE OF ID DEFINITIONS

## GD25LE32E

| Operation Code   | MID7-MID0   | ID15-ID8   |   ID7-ID0 |
|------------------|-------------|------------|-----------|
| 9FH              | C8          | 60         |        16 |
| 90H              | C8          |            |        15 |
| ABH              |             |            |        15 |

<!-- image -->

## 7.1 Write Enable (WREN) (06H)

The Write Enable (WREN) command is for setting the Write Enable Latch (WEL) bit. The Write Enable Latch (WEL) bit must be set prior to every Page Program (PP), Quad Page Program (QPP), Sector Erase (SE), Block Erase (BE), Chip Erase (CE), Write Status Register (WRSR) and Erase/Program Security Registers command.

The Write Enable (WREN) command sequence: CS# goes low  sending the Write Enable command  CS# goes high.

Figure 2. Write Enable Sequence Diagram (SPI)

<!-- image -->

Figure 3. Write Enable Sequence Diagram (QPI)

<!-- image -->

## 7.2 Write Disable (WRDI) (04H)

The Write Disable command is for resetting the Write Enable Latch (WEL) bit. The Write Enable Latch (WEL) bit may be set to 0 by issuing the Write Disable (WRDI) command to disable Page Program (PP), Quad Page Program (QPP), Sector Erase (SE), Block Erase (BE), Chip Erase (CE), Write Status Register (WRSR), that require WEL be set to 1 for execution. The WRDI command can be used by the user to protect memory areas against inadvertent writes that can possibly corrupt the contents of the memory. The WRDI command is ignored during an embedded operation while WIP bit =1.

The WEL bit is reset by following condition: Write Disable command (WRDI), Power-up, and upon completion of the Write Status Register, Page Program, Sector Erase, Block Erase and Chip Erase commands.

The Write Disable command sequence: CS# goes low  Sending the Write Disable command  CS# goes high.

Figure 4. Write Disable Sequence Diagram (SPI)

<!-- image -->

<!-- image -->

Figure 5. Write Disable Sequence Diagram (QPI)

<!-- image -->

## 7.3 Read Status Register (RDSR) (05H/35H)

The Read Status Register (RDSR) command is for reading the Status Register. The Status Register may be read at any time, even while a Program, Erase or Write Status Register cycle is in progress. When one of these cycles is in progress, it is recommended to check the Write in Progress (WIP) bit before sending a new command to the device. It is also possible to read the Status Register continuously. For command code '05H' / '35H', the SO will output Status Register bits S7~S0 / S15~S8.

Figure 6. Read Status Register Sequence Diagram (SPI)

<!-- image -->

Figure 7. Read Status Register Sequence Diagram (QPI)

<!-- image -->

## 7.4 Write Status Register (WRSR) (01H)

The Write Status Register (WRSR) command allows new values to be written to the Status Register. Before it can be accepted,  a  Write  Enable  (WREN)  command  must  previously  have  been  executed.  After  the  Write  Enable  (WREN) command has been decoded and executed, the device sets the Write Enable Latch (WEL).

The Write Status Register (WRSR) command has no effect on S15, S10, S1 and S0 of the Status Register. CS# must be driven high after the eighth or sixteen bit of the data byte has been latched in. Otherwise, the Write Status Register (WRSR) command is not executed. If CS# is driven high after eighth bit of the data byte, the QE and CMP bits will be cleared to 0 in SPI mode, while only the CMP bit will be cleared to 0 in QPI mode. As soon as CS# is driven high, the self-timed Write Status Register cycle (whose duration is tW) is initiated. While the Write Status Register cycle is in progress, the Status Register may still be read to check the value of the Write In Progress (WIP) bit. The Write In Progress (WIP) bit is 1 during the self-timed Write Status Register cycle, and is 0 when it is completed. When the cycle is completed, the Write Enable

<!-- image -->

Latch (WEL) is reset.

The Write Status Register (WRSR) command allows the user to change the values of the Block Protect (BP4, BP3, BP2, BP1, and BP0) bits, to define the size of the area that is to be treated as read-only. The Write Status Register (WRSR) command also allows the user to set or reset the Status Register Protect (SRP1 and SRP0) bits in accordance with the Write Protect (WP#) signal. The Status Register Protect (SRP1 and SRP0) bits and Write Protect (WP#) signal allow the device to be put in the Hardware Protected Mode. The Write Status Register (WRSR) command is not executed once the Hardware Protected Mode is entered.

Figure 8. Write Status Register Sequence Diagram (SPI)

<!-- image -->

Figure 9. Write Status Register Sequence Diagram (QPI)

<!-- image -->

## 7.5 Write Enable for Volatile Status Register (50H)

The non-volatile Status Register bits can also be written to as volatile bits. This gives more flexibility to change the system configuration and memory protection schemes quickly without waiting for the typical non-volatile bit write cycles or affecting the endurance of the Status Register non-volatile bits. The Write Enable for Volatile Status Register command must be issued prior to a Write Status Register command and any other commands can't be inserted between them. Otherwise, Write Enable for Volatile Status Register will be cleared. The Write Enable for Volatile Status Register command will not set the Write Enable Latch bit, it is only valid for the Write Status Register command to change the volatile Status Register bit values.

Figure 10. Write Enable for Volatile Status Register Sequence Diagram (SPI)

<!-- image -->

<!-- image -->

Figure 11. Write Enable for Volatile Status Register Sequence Diagram (QPI)

<!-- image -->

## 7.6 Read Data Bytes (READ) (03H)

The Read Data Bytes (READ) command is followed by a 3-byte address (A23-A0), and each bit is latched-in on the rising edge of SCLK. Then the memory content, at that address, is shifted out on SO, and each bit is shifted out, at a Max frequency fR, on the falling edge of SCLK. The first byte addressed can be at any location. The address is automatically incremented to the next higher address after each byte of data is shifted out. The whole memory can, therefore, be read with a single Read Data Bytes (READ) command. Any Read Data Bytes (READ) command, while an Erase, Program or Write cycle is in progress, is rejected without having any effects on the cycle that is in progress.

Figure 12. Read Data Bytes Sequence Diagram

<!-- image -->

## 7.7 Read Data Bytes at Higher Speed (Fast Read) (0BH)

The Read Data Bytes at Higher Speed (Fast Read) command is for quickly reading data out. It is  followed by a 3-byte address (A23-A0) and a dummy byte, and each bit is latched-in on the rising edge of SCLK. Then the memory content, at that address, is shifted out on SO, and each bit is shifted out, at a Max frequency fC, on the falling edge of SCLK. The first byte addressed can be at any location. The address is automatically incremented to the next higher address after each byte of data is shifted out.

The Fast Read command is also supported in QPI mode. In QPI mode, the number of dummy clocks is configured by the 'Set Read Parameters (C0H)' command to accommodate a wide range application with different needs for either maximum Fast Read frequency or minimum data access latency. Depending on the Read Parameter Bits P5,P4 setting, the number of dummy clocks can be configured.

<!-- image -->

Figure 13. Read Data Bytes at Higher Speed Sequence Diagram (SPI)

<!-- image -->

Figure 14. Read Data Bytes at Higher Speed Sequence Diagram (QPI)

<!-- image -->

## 7.8 Dual Output Fast Read (3BH)

The Dual Output Fast Read command is followed by 3-byte address (A23-A0) and a dummy byte, and each bit is latched in on the rising edge of SCLK, then the memory contents are shifted out 2-bit per clock cycle from SI and SO.

The first byte addressed can be at any location. The address is automatically incremented to the next higher address after each byte of data is shifted out.

<!-- image -->

## Dual and Quad Serial Flash

Figure 15. Dual Output Fast Read Sequence Diagram

<!-- image -->

## 7.9  Quad Output Fast Read (6BH)

The Quad Output Fast Read command is followed by 3-byte address (A23-A0) and a dummy byte, and each bit is latched in on the rising edge of SCLK, then the memory contents are shifted out 4-bit per clock cycle from IO3, IO2, IO1 and IO0. The first byte addressed can be at any location. The address is automatically incremented to the next higher address after each byte of data is shifted out. The Quad Enable bit (QE) of Status Register (S9) must be set to enable for the Quad Output Fast Read command.

Figure 16. Quad Output Fast Read Sequence Diagram

<!-- image -->

<!-- image -->

## 7.10 Dual I/O Fast Read (BBH)

The Dual I/O Fast Read command is similar to the Dual Output Fast Read command but with the capability to input the 3byte address (A23-0) and a 'Continuous Read Mode' byte 2-bit per clock by SI and SO, and each bit is latched in on the rising edge of SCLK, then the memory contents are shifted out 2-bit per clock cycle from SI and SO. The first byte addressed can be at any location. The address is automatically incremented to the next higher address after each byte of data is shifted out.

## Dual I/O Fast Read with 'Continuous Read Mode'

The Dual I/O Fast Read command can further reduce command overhead through setting the 'Continuous Read Mode' bits (M7-0) after the input 3-byte address (A23-A0). If the 'Continuous Read Mode' bits (M5-4) = (1, 0), then the next Dual I/O Fast Read command (after CS# is raised and then lowered) does not require the BBH command code. If the 'Continuous Read Mode' bits (M5-4) do not equal (1, 0), the next command requires the command code, thus returning to normal operation. A 'Continuous Read Mode' Reset command can be used to reset (M7-0) before issuing normal command.

Figure 17. Dual I/O Fast Read Sequence Diagram (M5-4 ≠ (1, 0))

<!-- image -->

<!-- image -->

Figure 18. Dual I/O Fast Read Sequence Diagram (M5-4 = (1, 0))

<!-- image -->

## 7.11 Quad I/O Fast Read (EBH)

The Quad I/O Fast Read command is similar to the Dual I/O Fast Read command but with the capability to input the 3-byte address (A23-A0) and a 'Continuous Read Mode' byte and 4-dummy clock 4-bit per clock by IO0, IO1, IO2, IO3, and each bit is latched in on the rising edge of SCLK, then the memory contents are shifted out 4-bit per clock cycle from IO0, IO1, IO2, IO3. The first byte addressed can be at any location. The address is automatically incremented to the next higher address after each byte of data is shifted out. The Quad Enable bit (QE) of Status Register (S9) must be set to enable for the Quad I/O Fast read command.

The Quad I/O Fast Read command is also supported in QPI mode. In QPI mode, the number of dummy clocks is configured by the 'Set Read Parameters (C0H)' command to accommodate a wide range application with different needs for either maximum Fast Read frequency or minimum data access latency. Depending on the Read Parameter Bits P5~P4 setting, the number of dummy clocks can be configured. To reach the maximum frequency, the device must be set in QPI mode with most dummy clocks. In QPI mode, the 'Continuous Read Mode' bits M7-M0 are also considered as dummy clocks. 'Continuous Read Mode' feature is also available in QPI mode for Quad I/O Fast Read command. 'Wrap Around' feature is not available in QPI mode for Quad I/O Fast Read command. To perform a read operation with fixed data length wrap around in QPI mode, a dedicated 'Burst Read with Wrap' (0CH) command must be used. 

## Quad I/O Fast Read with 'Continuous Read Mode'

The Quad I/O Fast Read command can further reduce command overhead through setting the 'Continuous Read Mode' bits (M7-0) after the input 3-byte address (A23-A0). If the 'Continuous Read Mode' bits (M5-4) = (1, 0), then the next Quad I/O Fast Read command (after CS# is raised and then lowered) does not require the EBH command code. If the 'Continuous Read Mode' bits (M5-4) do not equal to (1, 0), the next command requires the command code, thus returning to normal operation. A 'Continuous Read Mode' Reset command can be used to reset (M7-0) before issuing normal command.

<!-- image -->

Figure 19. Quad I/O Fast Read Sequence Diagram (SPI, M5-4 ≠ (1, 0))

<!-- image -->

Figure 20. Quad I/O Fast Read Sequence Diagram (QPI, M5-4 ≠ (1, 0))

<!-- image -->

Figure 21 Quad I/O Fast Read Sequence Diagram (M5-4 = (1, 0))

<!-- image -->

## Quad I/O Fast Read with '8/16/32/64-Byte Wrap Around' in Standard SPI mode

The Quad I/O Fast Read command can be used to access a specific portion within a page by issuing 'Set Burst with Wrap' (77H) commands prior to EBH. The 'Set Burst with Wrap' (77H) command can either enable or disable the 'Wrap Around' feature for the following EBH commands. When 'Wrap Around' is enabled, the data being accessed can be limited to either an 8/16/32/64-byte section of a 256-byte page. The output data starts at the initial address specified in the command, once it  reaches  the  ending  boundary  of  the  8/16/32/64-byte  section,  the  output  will  wrap  around  the  beginning  boundary automatically until CS# is pulled high to terminate the command.

The Burst with Wrap feature allows applications that use cache to quickly fetch a critical address and then fill the cache afterwards within a fixed length (8/16/32/64-byte) of data without issuing multiple read commands. The 'Set Burst with Wrap' command allows three 'Wrap Bits' W6-W4 to be set. The W4 bit is used to enable or disable the 'Wrap Around' operation while W6-W5 is used to specify the length of the wrap around section within a page.

<!-- image -->

## 7.12 Set Burst with Wrap (77H)

The Set Burst with Wrap command is used in conjunction with 'Quad I/O Fast Read' command to access a fixed length of 8/16/32/64-byte section within a 256-byte page, in standard SPI mode.

The Set Burst with Wrap command sequence: CS# goes low  Send Set Burst with Wrap command  Send 24 dummy bits  Send 8 bits 'Wrap bits'  CS# goes high.

| W6,W5   | W4=0        | W4=0        | W4=1 (default)   | W4=1 (default)   |
|---------|-------------|-------------|------------------|------------------|
| W6,W5   | Wrap Around | Wrap Length | Wrap Around      | Wrap Length      |
| 0, 0    | Yes         | 8-byte      | No               | N/A              |
| 0, 1    | Yes         | 16-byte     | No               | N/A              |
| 1, 0    | Yes         | 32-byte     | No               | N/A              |
| 1, 1    | Yes         | 64-byte     | No               | N/A              |

If the W6-W4 bits are set by the Set Burst with Wrap command, all the following 'Quad I/O Fast Read' command will use the W6-W4 setting to access the 8/16/32/64-byte section within any page. To exit the 'Wrap Around' function and return to normal read operation, another Set Burst with Wrap command should be issued to set W4=1.

Figure 22. Set Burst with Wrap Sequence Diagram

<!-- image -->

## 7.13  Page Program (PP) (02H)

The Page Program (PP) command is for programming the memory. A Write Enable (WREN) command must previously have been executed to set the Write Enable Latch (WEL) bit before sending the Page Program command.

The Page Program (PP) command is entered by driving CS# Low, followed by the command code, three address bytes and at least one data byte on SI. If the 8 least significant address bits (A7-A0) are not all zero, all transmitted data that goes beyond the end of the current page are programmed from the start address of the same page (from the address whose 8 least significant bits (A7-A0) are all zero). CS# must be driven low for the entire duration of the sequence. The Page Program command sequence: CS# goes low  sending Page Program command  3-byte address on SI  at least 1 byte data on SI  CS# goes high. If more than 256 bytes are sent to the device, previously latched data are discarded and the last 256 data bytes are guaranteed to be programmed correctly within the same page. If less than 256 data bytes are sent to device, they are correctly programmed at the requested addresses without having any effects on the other bytes of the same page. CS# must be driven high after the eighth bit of the last data byte has been latched in; otherwise the Page Program (PP) command is not executed.

As soon as CS# is driven high, the self-timed Page Program cycle (whose duration is tPP) is initiated. While the Page

<!-- image -->

Program cycle is in progress, the Status Register may be read to check the value of the Write in Progress (WIP) bit. The Write in Progress (WIP) bit is 1 during the self-timed Page Program cycle, and is 0 when it is completed. At some unspecified time before the cycle is completed, the Write Enable Latch (WEL) bit is reset.

A Page Program (PP) command applied to a page which is protected by the Block Protect (BP4, BP3, BP2, BP1, and BP0) is not executed.

Figure 23. Page Program Sequence Diagram (SPI)

<!-- image -->

## 7.14  Quad Page Program (32H)

The Quad Page Program command is for programming the memory using four pins: IO0, IO1, IO2, and IO3. To use Quad Page Program the Quad enable in status register  Bit9  must  be set  (QE=1).  A Write  Enable  (WREN)  command  must previously have been executed to set the Write Enable Latch (WEL) bit before sending the Page Program command. The quad Page Program command is entered by driving CS# Low, followed by the command code (32H), three address bytes and at least one data byte on IO pins.

If  more  than  256  bytes  are  sent  to  the  device,  previously  latched  data  are  discarded  and  the  last  256  data  bytes  are guaranteed to be programmed correctly within the same page. If less than 256 data bytes are sent to device, they are correctly programmed at the requested addresses without having any effects on the other bytes of the same page. CS# must be driven high after the eighth bit of the last data byte has been latched in; otherwise the Quad Page Program (PP) command is not executed.

As soon as CS# is driven high, the self-timed Quad Page Program cycle (whose duration is tPP) is initiated. While the Quad Page Program cycle is in progress, the Status Register may be read to check the value of the Write In Progress (WIP) bit.

The Write in Progress (WIP) bit is 1 during the self-timed Quad Page Program cycle, and is 0 when it is completed. At some unspecified time before the cycle is completed, the Write Enable Latch (WEL) bit is reset.

A Quad Page Program command applied to a page which is protected by the Block Protect (BP4, BP3, BP2, BP1, and BP0)

<!-- image -->

is not executed.

Figure 25. Quad Page Program Sequence Diagram

<!-- image -->

## 7.15 Sector Erase (SE) (20H)

The Sector Erase (SE) command is for erasing the all data of the chosen sector. A Write Enable (WREN) command must previously have been executed to set the Write Enable Latch (WEL) bit. The Sector Erase (SE) command is entered by driving CS# low, followed by the command code, and 3-address byte on SI. Any address inside the sector is a valid address for the Sector Erase (SE) command. CS# must be driven low for the entire duration of the sequence.

The Sector Erase command sequence: CS# goes low  sending Sector Erase command  3-byte address on SI  CS# goes high. CS# must be driven high after the eighth bit of the last address byte has been latched in; otherwise the Sector Erase (SE) command is not executed. As soon as CS# is driven high, the self-timed Sector Erase cycle (whose duration is tSE) is initiated. While the Sector Erase cycle is in progress, the Status Register may be read to check the value of the Write in Progress (WIP) bit. The Write in Progress (WIP) bit is 1 during the self-timed Sector Erase cycle, and is 0 when it is completed. At some unspecified time before the cycle is completed, the Write Enable Latch (WEL) bit is reset. A Sector Erase (SE) command applied to a sector which is protected by the Block Protect (BP4, BP3, BP2, BP1, and BP0) bit is not executed.

Figure 26. Sector Erase Sequence Diagram (SPI)

<!-- image -->

Figure 27. Sector Erase Sequence Diagram (QPI)

<!-- image -->

GD25LE32E-Rev1.5

<!-- image -->

## 7.16  32KB Block Erase (BE32) (52H)

The 32KB Block Erase command is for erasing the all data of the chosen block. A Write Enable (WREN) command must previously have been executed to set the Write Enable Latch (WEL) bit. The 32KB Block Erase command is entered by driving CS# low, followed by the command code, and three address bytes on SI. Any address inside the block is a valid address for the 32KB Block Erase command. CS# must be driven low for the entire duration of the sequence.

The 32KB Block Erase command sequence: CS# goes low  sending 32KB Block Erase command  3-byte address on SI  CS# goes high. CS# must be driven high after the eighth bit of the last address byte has been latched in; otherwise the 32KB Block Erase command is not executed. As soon as CS# is driven high, the self-timed Block Erase cycle (whose duration is tBE1) is initiated. While the Block Erase cycle is in progress, the Status Register may be read to check the value of the Write in Progress (WIP) bit. The Write in Progress (WIP) bit is 1 during the self-timed Block Erase cycle, and is 0 when it is completed. At some unspecified time before the cycle is completed, the Write Enable Latch (WEL) bit is reset. A 32KB Block Erase command applied to a block which is protected by the Block Protect (BP4, BP3, BP2, BP1, and BP0) bits is not executed.

Figure 28. 32KB Block Erase Sequence Diagram (SPI)

<!-- image -->

Figure 29. 32KB Block Erase Sequence Diagram (QPI)

<!-- image -->

## 7.17  64KB Block Erase (BE64) (D8H)

The 64KB Block Erase command is for erasing the all data of the chosen block. A Write Enable (WREN) command must previously have been executed to set the Write Enable Latch (WEL) bit. The 64KB Block Erase command is entered by driving CS# low, followed by the command code, and three address bytes on SI. Any address inside the block is a valid address for the 64KB Block Erase command. CS# must be driven low for the entire duration of the sequence.

The 64KB Block Erase command sequence: CS# goes low  sending 64KB Block Erase command  3-byte address on SI  CS# goes high. CS# must be driven high after the eighth bit of the last address byte has been latched in; otherwise the 64KB Block Erase command is not executed. As soon as CS# is driven high, the self-timed Block Erase cycle (whose duration is tBE2) is initiated. While the Block Erase cycle is in progress, the Status Register may be read to check the value of the Write in Progress (WIP) bit. The Write in Progress (WIP) bit is 1 during the self-timed Block Erase cycle, and is 0 when it is completed. At some unspecified time before the cycle is completed, the Write Enable Latch (WEL) bit is reset. A 64KB Block Erase command applied to a block which is protected by the Block Protect (BP4, BP3, BP2, BP1, and BP0) bits is not executed.

<!-- image -->

## Dual and Quad Serial Flash

Figure 30. 64KB Block Erase Sequence Diagram (SPI)

<!-- image -->

Figure 31. 64KB Block Erase Sequence Diagram (QPI)

<!-- image -->

## 7.18  Chip Erase (CE) (60H/C7H)

The Chip Erase (CE) command is for erasing the all data of the chip. A Write Enable (WREN) command must previously have been executed to set the Write Enable Latch (WEL) bit. The Chip Erase (CE) command is entered by driving CS# Low, followed by the command code on Serial Data Input (SI). CS# must be driven Low for the entire duration of the sequence.

The Chip Erase command sequence: CS# goes low  sending Chip Erase command  CS# goes high. CS# must be driven high after the eighth bit of the command code has been latched in; otherwise the Chip Erase command is not executed. As soon as CS# is driven high, the self-timed Chip Erase cycle (whose duration is tCE) is initiated. While the Chip Erase cycle is in progress, the Status Register may be read to check the value of the Write in Progress (WIP) bit. The Write in Progress (WIP) bit is 1 during the self-timed Chip Erase cycle, and is 0 when it is completed. At some unspecified time before the cycle is completed, the Write Enable Latch (WEL) bit is reset. The Chip Erase (CE) command is executed, if the Block Protect (BP2, BP1, and BP0) bits are 0 and CMP=0 or the Block Protect (BP2, BP1, and BP0) bits are 1 and CMP=1. The Chip Erase (CE) command is ignored if one or more sectors are protected.

Figure 32. Chip Erase Sequence Diagram (SPI)

<!-- image -->

<!-- image -->

## 7.19 Set Read Parameters (C0H)

In QPI mode the 'Set Read Parameters (C0H)' command can be used to configure the number of dummy clocks for 'Fast Read (0BH)', 'Quad I/O Fast Read (EBH)' and 'Burst Read with Wrap (0CH)' command, and to configure the number of bytes of 'Wrap Length' for the 'Burst Read with Wrap (0CH)' command. The 'Wrap Length' is set by W5-6 bit in the 'Set Burst with Wrap (77H)' command. This wrap setting will remain unchanged when the device is switched from Standard SPI mode to QPI mode.

| P5-P4   |   DummyClocks | Maximum Read Freq.   | P1-P0   | Wrap Length   |
|---------|---------------|----------------------|---------|---------------|
| 0 0     |             4 | 80MHz                | 0 0     | 8-byte        |
| 0 1     |             4 | 80MHz                | 0 1     | 16-byte       |
| 1 0     |             6 | 108MHz               | 1 0     | 32-byte       |
| 1 1     |             8 | 133MHz               | 1 1     | 64-byte       |

Figure 34. Set Read Parameters command Sequence Diagram

<!-- image -->

## 7.20 Read Manufacture ID/ Device ID (REMS) (90H)

The Read Manufacturer/Device ID command is an alternative to the Release from Power-Down / Device ID command that provides both the JEDEC assigned Manufacturer ID and the specific Device ID.

The command is initiated by driving the CS# pin low and shifting the command code '90H' followed by a 24-bit address (A23-A0) of 000000H. After which, the Manufacturer ID and the Device ID are shifted out on the falling edge of SCLK with most significant bit (MSB) first.

<!-- image -->

Figure 35. Read Manufacture ID/ Device ID Sequence Diagram (SPI)

<!-- image -->

Figure 36. Read Manufacture ID/ Device ID Sequence Diagram (QPI)

<!-- image -->

## 7.21 Read Identification (RDID) (9FH)

The Read Identification (RDID) command allows the 8-bit manufacturer identification to be read, followed by two bytes of device identification. The device identification indicates the memory type in the first byte, and the memory capacity of the device in the second byte. The Read Identification (RDID) command while an Erase or Program cycle is in progress, is not decoded, and has no effect on the cycle that is in progress. The Read Identification (RDID) command should not be issued while the device is in Deep Power-Down Mode.

The device is first selected by driving CS# low. Then, the 8-bit command code for the command is shifted in. This is followed by the 24-bit device identification, stored in the memory. Each bit is shifted out on the falling edge of Serial Clock. The Read Identification (RDID) command is terminated by driving CS# high at any time during data output. When CS# is driven high, the device is in the Standby Mode. Once in the Standby Mode, the device waits to be selected, so that it can receive, decode and execute commands.

<!-- image -->

Figure 37. Read Identification ID Sequence Diagram (SPI)

<!-- image -->

Figure 38. Read Identification ID Sequence Diagram (QPI)

<!-- image -->

## 7.22  Read Unique ID (4BH)

The Read Unique ID command accesses a factory-set read-only 128bit number that is unique to each device. The Unique ID can be used in conjunction with user software methods to help prevent copying or cloning of a system.

The  Read  Unique  ID  command  sequence:  CS#  goes  low  sending  Read  Unique  ID  command  3-Byte  Address (000000H)  Dummy Byte  128bit Unique ID Out  CS# goes high.

<!-- image -->

## Dual and Quad Serial Flash

Figure 39. Read Unique ID Sequence Diagram

<!-- image -->

## 7.23 Erase Security Registers (44H)

The  GD25LE32E provides  3x1024-Byte  Security  Registers  which  can  be  erased  and  programmed  individually.  These registers may be used by the system manufacturers to store security and other important information separately from the main memory array.

The Erase Security Registers command is similar to Sector/Block Erase command. A Write Enable (WREN) command must previously have been executed to set the Write Enable Latch (WEL) bit.

The Erase Security Registers command sequence: CS# goes low  sending Erase Security Registers command  3-byte address on SI  CS# goes high. The command sequence is shown below. CS# must be driven high after the eighth bit of the last address byte has been latched in; otherwise the Erase Security Registers command is not executed. As soon as CS# is driven high, the self-timed Erase Security Registers cycle (whose duration is tSE) is initiated. While the Erase Security Registers cycle is in progress, the Status Register may be read to check the value of the Write in Progress (WIP) bit. The Write in Progress (WIP) bit is 1 during the self-timed Erase Security Registers cycle, and is 0 when it is completed. At some unspecified time before the cycle is completed, the Write Enable Latch (WEL) bit is reset. The Security Registers Lock Bit (LB1, LB2, LB3) in the Status Register can be used to OTP protect the security registers. Once the LB bit is set to 1, the Security Registers will be permanently locked; the Erase Security Registers command will be ignored.

| Address              | A23-16   | A15-12   | A11-10   | A9-0       |
|----------------------|----------|----------|----------|------------|
| Security Register #1 | 00H      | 0001b    | 00b      | Don't care |
| Security Register #2 | 00H      | 0010b    | 00b      | Don't care |
| Security Register #3 | 00H      | 0011b    | 00b      | Don't care |

<!-- image -->

Figure 40. Erase Security Registers command Sequence Diagram

<!-- image -->

## 7.24  Program Security Registers (42H)

The Program Security Registers command is similar to the Page Program command. Each security register contains four pages content. A Write Enable (WREN) command must previously have been executed to set the Write Enable Latch (WEL) bit before sending the Program Security Registers command. The Program Security Registers command is entered by driving CS# Low, followed by the command code (42H), three address bytes and at least one data byte on SI. As soon as CS# is driven high, the self-timed Program Security Registers cycle (whose duration is tPP) is initiated. While the Program Security Registers cycle is in progress, the Status Register may be read to check the value of the Write in Progress (WIP) bit. The Write in Progress (WIP) bit is 1 during the self-timed Program Security Registers cycle, and is 0 when it is completed. At some unspecified time before the cycle is completed, the Write Enable Latch (WEL) bit is reset.

If the Security Registers Lock Bit (LB1, LB2, LB3) is set to 1, the Security Registers will be permanently locked. Program Security Registers command will be ignored.

| Address              | A23-16   | A15-12   | A11-10   | A9-0         |
|----------------------|----------|----------|----------|--------------|
| Security Register #1 | 00H      | 0001b    | 00b      | Byte Address |
| Security Register #2 | 00H      | 0010b    | 00b      | Byte Address |
| Security Register #3 | 00H      | 0011b    | 00b      | Byte Address |

Figure 41. Program Security Registers command Sequence Diagram

<!-- image -->

## 7.25 Read Security Registers (48H)

The Read Security Registers command is similar to Fast Read command. The command is followed by a 3-byte address (A23-A0) and a dummy byte, and each bit is latched-in on the rising edge of SCLK. Then the memory content, at that address, is shifted out on SO, and each bit is shifted out, at a Max frequency fC, on the falling edge of SCLK. The first byte

<!-- image -->

addressed can be at any location. The address is automatically incremented to the next higher address after each byte of data is shifted out. Once the A9-0 address reaches the last byte of the register (Byte 3FFH), it will reset to 000H, the command is completed by driving CS# high.

| Address              | A23-16   | A15-12   | A11-10   | A9-0         |
|----------------------|----------|----------|----------|--------------|
| Security Register #1 | 00H      | 0001b    | 00b      | Byte Address |
| Security Register #2 | 00H      | 0010b    | 00b      | Byte Address |
| Security Register #3 | 00H      | 0011b    | 00b      | Byte Address |

Figure 42. Read Security Registers command Sequence Diagram

<!-- image -->

## 7.26 Enable Reset (66H) and Reset (99H)

If the Reset command is accepted, any on-going internal operation will be terminated and the device will return to its default power-on state and lose all the current volatile settings, such as Volatile Status Register bits, Write Enable Latch status (WEL), Program/Erase Suspend status, Read Parameter setting (P7-P0), Deep Power Down Mode, Continuous Read Mode bit setting (M7-M0) and Wrap Bit Setting (W6-W4).

The 'Enable Reset (66H)' and the 'Reset (99H)' commands can be issued in either SPI or QPI mode. The 'Enable Reset (66H)' and 'Reset (99H)' command sequence as follow: CS# goes low  Sending Enable Reset command  CS# goes high  CS# goes low  Sending Reset command  CS# goes high. Once the Reset command is accepted by the device, the device will take approximately tRST/tRST\_E to reset. During this period, no command will be accepted. Data corruption may happen if there is an on-going or suspended internal Erase or Program operation when Reset command sequence is accepted by the device. It is recommended to check the WIP bit and the SUS1/SUS2 bit in Status Register before issuing the Reset command sequence.

<!-- image -->

## Dual and Quad Serial Flash

Figure 43. Enable Reset and Reset command Sequence Diagram (SPI)

<!-- image -->

Figure 44. Enable Reset and Reset command Sequence Diagram (QPI)

<!-- image -->

## 7.27 Burst Read with Wrap (0CH)

The 'Burst Read with Wrap (0CH)' command provides an alternative way to perform the read operation with 'Wrap Around' in QPI mode. This command is similar to the 'Fast Read (0BH)' command in QPI mode, except the addressing of the read operation will 'Wrap Around' to the beginning boundary of the 'Wrap Around' once the ending boundary is reached. The 'Wrap Length' and the number of dummy clocks can be configured by the 'Set Read Parameters (C0H)' command.

Figure 45. Burst Read with Wrap command Sequence Diagram

<!-- image -->

## 7.28 Program/Erase Suspend (PES) (75H)

The  Program/Erase  Suspend  command  '75H',  allows  the  system  to  interrupt  a  page  program  or  sector/block  erase operation and then read data from any other sector or block. The Write Status Register command (01H) and Erase/Program Security Registers command (44H, 42H) and Erase commands (20H, 52H, D8H, C7H, 60H) and Page Program command (02H,  32H)  are  not  allowed  during  Program  suspend.  The  Write  Status  Register  command  (01H)  and  Erase  Security Registers command (44H) and Erase commands (20H, 52H, D8H, C7H, 60H) are not allowed during Erase suspend. Program/Erase Suspend is valid only during the page program or sector/block erase operation. A maximum of time of 'tsus' (See AC Characteristics) is required to suspend the program/erase operation.

The Program/Erase Suspend command will be accepted by the device only if the SUS1/SUS2 bit in the Status Register equal to 0 and WIP bit equal to 1 while a Page Program or a Sector or Block Erase operation is on-going. If the SUS1/SUS2 bit equal to 1 or WIP bit equal to 0, the Suspend command will be ignored by the device. The WIP bit will be cleared from 1

to 0 within 'tsus' and the SUS1/SUS2 bit will be set from 0 to 1 immediately after Program/Erase Suspend. A power-off

<!-- image -->

during the suspend period will reset the device and release the suspend state.

Figure 46. Program/Erase Suspend Sequence Diagram (SPI)

<!-- image -->

Figure 47. Program/Erase Suspend Sequence Diagram (QPI)

<!-- image -->

## 7.29  Program/Erase Resume (PER) (7AH)

The Program/Erase Resume command must be written to resume the program or sector/block erase  operation after a Program/Erase Suspend command. The Program/Erase command will be accepted by the device only if the SUS1/SUS2 bit equal to 1 and the WIP bit equal to 0. After issued the SUS1/SUS2 bit in the status register will be cleared from 1 to 0 immediately, the WIP bit will be set from 0 to 1 within 200ns and the Sector or Block will complete the erase operation or the  page  will  complete  the  program  operation.  The  Program/Erase  Resume  command  will  be  ignored  unless  a Program/Erase Suspend is active.

Figure 48. Program/Erase Resume Sequence Diagram (SPI)

<!-- image -->

Figure 49. Program/Erase Resume Sequence Diagram (QPI)

<!-- image -->

<!-- image -->

## 7.30 Deep Power-Down (DP) (B9H)

Executing the Deep Power-Down (DP) command is the only way to put the device in the lowest consumption mode (the Deep Power-Down Mode). It can also be used as an extra software protection mechanism, while the device is not in active use, since in this mode, the device ignores all Write, Program and Erase commands. Driving CS# high deselects the device, and puts the device in the Standby Mode (if there is no internal cycle currently in progress). But this mode is not the Deep Power-Down Mode. The Deep Power-Down Mode can only be entered by executing the Deep Power-Down (DP) command. Once the device has entered the Deep Power-Down Mode, all commands are ignored except the Release from Deep Power-Down and Read Device ID (RDI) command or software reset command. The Release from Deep Power-Down and Read Device ID (RDI) command releases the device from Deep Power-Down mode, also allows the Device ID of the device to be output on SO.

The Deep Power-Down Mode automatically stops at Power-Down, and the device always in the Standby Mode after PowerUp.

The Deep Power-Down command sequence: CS# goes low  sending Deep Power-Down command  CS# goes high. CS# must be driven high after the eighth bit of the command code has been latched in; otherwise the Deep Power-Down (DP) command is not executed. As soon as CS# is driven high, it requires a delay of tDP before the supply current is reduced to ICC2 and the Deep Power-Down Mode is entered. Any Deep Power-Down (DP) command, while an Erase, Program or Write cycle is in progress, is rejected without having any effects on the cycle that is in progress.

Figure 50. Deep Power-Down Sequence Diagram (SPI)

<!-- image -->

Figure 51. Deep Power-Down Sequence Diagram (QPI)

<!-- image -->

## 7.31  Release from Deep Power-Down and Read Device ID (RDI) (ABH)

The Release from Power-Down and Read Device ID command is a multi-purpose command.  It  can  be  used  to  release  the device from the Power-Down state or obtain the devices electronic identification (ID) number.

To  release  the  device  from  the  Power-Down  state,  the  command  is  issued  by  driving  the  CS#  pin  low,  shifting  the instruction  code  'ABH'  and  driving  CS#  high. Release from Power-Down will take the time duration of tRES1  (See AC Characteristics) before the device will resume normal operation and other command are accepted. The CS# pin must remain high during the tRES1 time duration.

When used only to obtain the Device ID while not in the Power-Down state, the command is initiated by driving the CS# pin low and shifting the instruction code 'ABH' followed by 3-dummy byte. The Device ID bits are then shifted out on the falling  edge  of  SCLK with most significant bit (MSB) first.  The  Device  ID  value  is  listed  in  Manufacturer  and  Device

<!-- image -->

Identification table. The Device ID can be read continuously. The command is completed by driving CS# high.

When used to release the device from the Power-Down state and obtain the Device ID, the command is the same as previously  described,  except  that  after  CS#  is  driven  high  it  must remain  high  for  a  time  duration  of  tRES2 (See  AC Characteristics). After this time duration the device will resume normal operation and other command will be accepted. If the Release from Power-Down / Device ID command is issued while an Erase, Program or Write cycle is in process (when WIP equals 1) the command is ignored and will not have any effects on the current cycle.

Figure 52. Release Power-Down Sequence Diagram (SPI)

<!-- image -->

Figure 53. Release Power-Down Sequence Diagram (QPI)

<!-- image -->

Figure 54. Release Power-Down/Read Device ID Sequence Diagram (SPI)

<!-- image -->

Figure 55. Release Power-Down/Read Device ID Sequence Diagram (QPI)

<!-- image -->

<!-- image -->

## 7.32 Enable QPI (38H)

The GD25LE32E supports both Standard/Dual/Quad SPI and QPI mode. The 'Enable QPI (38H)' command can switch the device from SPI mode to QPI mode. In order to switch the device to QPI mode, the Quad Enable (QE) bit in Status Register must be set to 1 first, and 'Enable QPI (38H)' command must be issued. If the QE bit is 0, the 'Enable QPI (38H)' command will be ignored and the device will remain in SPI mode. When the device is switched from SPI mode to QPI mode, the existing Write Enable Latch and Program/Erase Suspend status, and the Wrap Length setting will remain unchanged.

Figure 56. Enable QPI mode command Sequence Diagram

<!-- image -->

## 7.33 Disable QPI (FFH)

To exit the QPI mode and return to Standard/Dual/Quad SPI mode, the 'Disable QPI (FFH)' command must be issued. When the device is switched from QPI mode to SPI mode, the existing Write Enable Latch and Program/Erase Suspend status, and the Wrap Length setting will remain unchanged.

Figure 57. Disable QPI mode command Sequence Diagram

<!-- image -->

## 7.34 Read Serial Flash Discoverable Parameter (5AH)

The Serial Flash Discoverable Parameter (SFDP) standard provides a consistent method of describing the functional and feature capabilities of serial flash devices in a standard set of internal parameter tables. These parameter tables can be interrogated  by host  system  software  to enable adjustments  needed  to  accommodate  divergent  features  from  multiple vendors. The concept is similar to the one found in the Introduction of JEDEC Standard, JESD68 on CFI. SFDP is a standard of JEDEC Standard No.216B.

<!-- image -->

Figure 58. Read Serial Flash Discoverable Parameter command Sequence Diagram

Figure 59. Read Serial Flash Discoverable Parameter command Sequence Diagram (QPI)

<!-- image -->

Table 10. Signature and Parameter Identification Data Values (Please contact GigaDevice for Details)

<!-- image -->

<!-- image -->

## 8 ELECTRICAL CHARACTERISTICS

## 8.1  Power-On Timing

Figure 60. Power-On Timing Sequence Diagram

<!-- image -->

Table 11. Power-Up Timing and Write Inhibit Threshold

| Symbol   | Parameter                                                               | Min.   | Max.   | Unit   |
|----------|-------------------------------------------------------------------------|--------|--------|--------|
| tVSL     | VCC (min.) to device operation                                          | 700    |        | μs     |
| VWI      | Write Inhibit Voltage                                                   | 1      | 1.4    | V      |
| VPWD     | VCC voltage needed to below VPWD for ensuring initialization will occur |        | 0.5    | V      |
| tPWD     | The minimum duration for ensuring initialization will occur             | 300    |        | μs     |

## 8.2 Initial Delivery State

The device is delivered with the memory array erased: all bits are set to 1 (each Byte contains FFH). The Status Register contains 00H (all Status Register bits are 0).

## 8.3 Absolute Maximum Ratings

| Parameter                                        | Value                            | Unit   |
|--------------------------------------------------|----------------------------------|--------|
| Ambient Operating Temperature (T A )             | -40 to 85                        | ℃      |
| Storage Temperature                              | -40 to 105 -40 to 125 -65 to 150 | ℃      |
| Transient Input/Output Voltage (note: overshoot) | -2.0 to VCC+2.0                  | V      |
| Applied Input/Output Voltage                     | -0.6 to VCC+0.5                  | V      |
| VCC                                              | -0.6 to 2.5                      | V      |

Figure 61. Input Test Waveform and Measurement Level

<!-- image -->

## Maximum Negative Overshoot Waveform

<!-- image -->

<!-- image -->

## 8.4  Capacitance Measurement Conditions

| Symbol   | Parameter                       | Min.             | Typ.             | Max.             | Unit   | Conditions   |
|----------|---------------------------------|------------------|------------------|------------------|--------|--------------|
| CIN      | Input Capacitance               |                  |                  | 6                | pF     | VIN=0V       |
| COUT     | Output Capacitance              |                  |                  | 8                | pF     | VOUT=0V      |
| C L      | Load Capacitance                | 30               | 30               | 30               | pF     |              |
|          | Input Rise And Fall time        |                  |                  | 5                | ns     |              |
|          | Input Pause Voltage             | 0.1VCC to 0.8VCC | 0.1VCC to 0.8VCC | 0.1VCC to 0.8VCC | V      |              |
|          | Input Timing Reference Voltage  | 0.2VCC to 0.7VCC | 0.2VCC to 0.7VCC | 0.2VCC to 0.7VCC | V      |              |
|          | Output Timing Reference Voltage | 0.5VCC           | 0.5VCC           | 0.5VCC           | V      |              |

Figure 62. Absolute Maximum Ratings Diagram

<!-- image -->

## Maximum Positive Overshoot Waveform

<!-- image -->

## 8.5 DC Characteristics

(TA = -40 ℃ ~85 ℃ , VCC=1.65~2.0V)

| Symbol   | Parameter                | Test Condition                                | Min.    | Typ.   | Max.   | Unit.   |
|----------|--------------------------|-----------------------------------------------|---------|--------|--------|---------|
| I LI     | Input Leakage Current    |                                               |         |        | ±2     | μA      |
| I LO     | Output Leakage Current   |                                               |         |        | ±2     | μA      |
| I CC1    | Standby Current          | CS#=VCC, VIN=VCC or VSS                       |         | 10     | 35     | μA      |
| I CC2    | Deep Power-Down Current  | CS#=VCC, VIN=VCC or VSS                       |         | 0.2    | 8      | μA      |
| I CC3    | Operating Current (Read) | CLK=0.1VCC / 0.9VCC at 133MHz, Q=Open(x4 I/O) |         | 5      | 8      | mA      |
| I CC3    | Operating Current (Read) | CLK=0.1VCC / 0.9VCC at 104MHz, Q=Open(x4 I/O) |         | 4      | 6      | mA      |
|          |                          | CLK=0.1VCC / 0.9VCC at 80MHz, Q=Open(x4 I/O)  |         | 3      | 5      | mA      |
|          |                          | CLK=0.1VCC / 0.9VCC at 80MHz, Q=Open(x1 I/O)  |         | 1.5    | 2.5    | mA      |
|          |                          | CLK=0.1VCC / 0.9VCC at 50MHz, Q=Open(x1 I/O)  |         | 1      | 2      | mA      |
| I CC4    | Operating Current (PP)   | CS#=VCC                                       |         | 8      | 15     | mA      |
| I CC5    | Operating Current (WRSR) | CS#=VCC                                       |         | 8      | 15     | mA      |
| I CC6    | Operating Current (SE)   | CS#=VCC                                       |         | 8      | 15     | mA      |
| I CC7    | Operating Current (BE)   | CS#=VCC                                       |         | 8      | 15     | mA      |
| I CC8    | Operating Current (CE)   | CS#=VCC                                       |         | 8      | 15     | mA      |
| V IL     | Input Low Voltage        |                                               |         |        | 0.2VCC | V       |
| V IH     | Input High Voltage       |                                               | 0.7VCC  |        |        | V       |
| V OL     | Output Low Voltage       | I OL = 100μA                                  |         |        | 0.2    | V       |
| V OH     | Output High Voltage      | I OH = -100μA                                 | VCC-0.2 |        |        | V       |

## Note:

1. Typical value at TA = 25 ℃ , VCC = 1.8V.

2. Value guaranteed by design and/or characterization, not 100% tested in production.

<!-- image -->

(TA = -40 ℃ ~105 ℃ , VCC=1.65~2.0V)

| Symbol   | Parameter                | Test Condition                                | Min.    | Typ.   | Max.   | Unit.   |
|----------|--------------------------|-----------------------------------------------|---------|--------|--------|---------|
| I LI     | Input Leakage Current    |                                               |         |        | ±2     | μA      |
| I LO     | Output Leakage Current   |                                               |         |        | ±2     | μA      |
| I CC1    | Standby Current          | CS#=VCC, VIN=VCC or VSS                       |         | 10     | 100    | μA      |
| I CC2    | Deep Power-Down Current  | CS#=VCC, VIN=VCC or VSS                       |         | 0.2    | 35     | μA      |
| I CC3    | Operating Current (Read) | CLK=0.1VCC / 0.9VCC at 133MHz, Q=Open(x4 I/O) |         | 5      | 11     | mA      |
| I CC3    | Operating Current (Read) | CLK=0.1VCC / 0.9VCC at 104MHz, Q=Open(x4 I/O) |         | 4      | 9      | mA      |
| I CC3    | Operating Current (Read) | CLK=0.1VCC / 0.9VCC at 80MHz, Q=Open(x4 I/O)  |         | 3      | 6      | mA      |
| I CC3    | Operating Current (Read) | CLK=0.1VCC / 0.9VCC at 80MHz, Q=Open(x1 I/O)  |         | 1.5    | 3.5    | mA      |
| I CC3    | Operating Current (Read) | CLK=0.1VCC / 0.9VCC at 50MHz, Q=Open(x1 I/O)  |         | 1      | 3      | mA      |
| I CC4    | Operating Current (PP)   | CS#=VCC                                       |         | 8      | 18     | mA      |
| I CC5    | Operating Current (WRSR) | CS#=VCC                                       |         | 8      | 18     | mA      |
| I CC6    | Operating Current (SE)   | CS#=VCC                                       |         | 8      | 18     | mA      |
| I CC7    | Operating Current (BE)   | CS#=VCC                                       |         | 8      | 18     | mA      |
| I CC8    | Operating Current (CE)   | CS#=VCC                                       |         | 8      | 18     | mA      |
| V IL     | Input Low Voltage        |                                               |         |        | 0.2VCC | V       |
| V IH     | Input High Voltage       |                                               | 0.7VCC  |        |        | V       |
| V OL     | Output Low Voltage       | I OL = 100μA                                  |         |        | 0.2    | V       |
| V OH     | Output High Voltage      | I OH = -100μA                                 | VCC-0.2 |        |        | V       |

## Note:

1. Typical value at TA = 25 ℃ , VCC = 1.8V.

2. Value guaranteed by design and/or characterization, not 100% tested in production.

<!-- image -->

(TA = -40 ℃ ~125 ℃ , VCC=1.65~2.0V)

| Symbol   | Parameter                | Test Condition                                | Min.    | Typ.   | Max.   | Unit.   |
|----------|--------------------------|-----------------------------------------------|---------|--------|--------|---------|
| I LI     | Input Leakage Current    |                                               |         |        | ±2     | μA      |
| I LO     | Output Leakage Current   |                                               |         |        | ±2     | μA      |
| I CC1    | Standby Current          | CS#=VCC, VIN=VCC or VSS                       |         | 10     | 120    | μA      |
| I CC2    | Deep Power-Down Current  | CS#=VCC, VIN=VCC or VSS                       |         | 0.2    | 40     | μA      |
| I CC3    | Operating Current (Read) | CLK=0.1VCC / 0.9VCC at 133MHz, Q=Open(x4 I/O) |         | 5      | 11     | mA      |
| I CC3    | Operating Current (Read) | CLK=0.1VCC / 0.9VCC at 104MHz, Q=Open(x4 I/O) |         | 4      | 9      | mA      |
| I CC3    | Operating Current (Read) | CLK=0.1VCC / 0.9VCC at 80MHz, Q=Open(x4 I/O)  |         | 3      | 6      | mA      |
| I CC3    | Operating Current (Read) | CLK=0.1VCC / 0.9VCC at 80MHz, Q=Open(x1 I/O)  |         | 1.5    | 3.5    | mA      |
| I CC3    | Operating Current (Read) | CLK=0.1VCC / 0.9VCC at 50MHz, Q=Open(x1 I/O)  |         | 1      | 3      | mA      |
| I CC4    | Operating Current (PP)   | CS#=VCC                                       |         | 8      | 18     | mA      |
| I CC5    | Operating Current (WRSR) | CS#=VCC                                       |         | 8      | 18     | mA      |
| I CC6    | Operating Current (SE)   | CS#=VCC                                       |         | 8      | 18     | mA      |
| I CC7    | Operating Current (BE)   | CS#=VCC                                       |         | 8      | 18     | mA      |
| I CC8    | Operating Current (CE)   | CS#=VCC                                       |         | 8      | 18     | mA      |
| V IL     | Input Low Voltage        |                                               |         |        | 0.2VCC | V       |
| V IH     | Input High Voltage       |                                               | 0.7VCC  |        |        | V       |
| V OL     | Output Low Voltage       | I OL = 100μA                                  |         |        | 0.2    | V       |
| V OH     | Output High Voltage      | I OH = -100μA                                 | VCC-0.2 |        |        | V       |

## Note:

1. Typical value at TA = 25 ℃ , VCC = 1.8V.
2. Value guaranteed by design and/or characterization, not 100% tested in production.

<!-- image -->

## 8.6 AC Characteristics

(TA = -40 ℃ ~85 ℃ , VCC=1.65~2.0V, CL=30pf)

| Symbol   | Parameter                                                         | Min.            | Typ.   | Max.   | Unit.   |
|----------|-------------------------------------------------------------------|-----------------|--------|--------|---------|
| f C1     | Serial Clock Frequency For: all commands in STR except Read (03H) |                 |        | 133    | MHz     |
| f R      | Serial Clock Frequency For: Read (03H)                            |                 |        | 80     | MHz     |
| t CLH    | Serial Clock High Time                                            | 45% (1/fc MAX ) |        |        | ns      |
| t CLL    | Serial Clock Low Time                                             | 45% (1/fc MAX ) |        |        | ns      |
| t CLCH   | Serial Clock Rise Time (Slew Rate)                                | 0.2             |        |        | V/ns    |
| t CHCL   | Serial Clock Fall Time (Slew Rate)                                | 0.2             |        |        | V/ns    |
| t SLCH   | CS# Active Setup Time                                             | 5               |        |        | ns      |
| t CHSH   | CS# Active Hold Time                                              | 5               |        |        | ns      |
| t SHCH   | CS# Not Active Setup Time                                         | 5               |        |        | ns      |
| t CHSL   | CS# Not Active Hold Time                                          | 5               |        |        | ns      |
| t SHSL   | CS# High Time (Read/Write)                                        | 20              |        |        | ns      |
| t SHQZ   | Output Disable Time                                               |                 |        | 6      | ns      |
| t CLQX   | Output Hold Time                                                  | 1.2             |        |        | ns      |
| t DVCH   | Data In Setup Time                                                | 2               |        |        | ns      |
| t CHDX   | Data In Hold Time                                                 | 2               |        |        | ns      |
| t HLCH   | HOLD# Low Setup Time (Relative To Clock)                          | 5               |        |        | ns      |
| t HHCH   | HOLD# High Setup Time (Relative To Clock)                         | 5               |        |        | ns      |
| t CHHH   | HOLD# Low Hold Time (Relative To Clock)                           | 5               |        |        | ns      |
| t CHHL   | HOLD# High Hold Time (Relative To Clock)                          | 5               |        |        | ns      |
| t HLQZ   | HOLD# Low To High-Z Output                                        |                 |        | 6      | ns      |
| t HHQX   | HOLD# High To Low-Z Output                                        |                 |        | 6      | ns      |
|          | Clock Low To Output Valid (CL = 30pF)                             |                 |        | 7      | ns      |
| t CLQV   | Clock Low To Output Valid (CL = 15pF)                             |                 |        | 6      | ns      |
| t WHSL   | Write Protect Setup Time Before CS# Low                           | 20              |        |        | ns      |
| t SHWL   | Write Protect Hold Time After CS# High                            | 100             |        |        | ns      |
| t DP     | CS# High To Deep Power-Down Mode                                  |                 |        | 3      | μs      |
| t RES1   | CS# High To Standby Mode Without Electronic Signature Read        |                 |        | 20     | μs      |
| t RES2   | CS# High To Standby Mode With Electronic Signature Read           |                 |        | 20     | μs      |
| t SUS    | CS# High To Next CommandAfter Suspend                             |                 |        | 20     | μs      |
| t RS     | Latency Between Resume And Next Suspend                           | 100             |        |        | μs      |
| t RST    | CS# High To Next CommandAfter Reset (Except From Erase)           |                 |        | 30     | μs      |
| t RST_E  | CS# High To Next CommandAfter Reset (From Erase)                  |                 |        | 12     | ms      |

<!-- image -->

| t W   | Write Status Register Cycle Time                |     2 |    25 | ms   |
|-------|-------------------------------------------------|-------|-------|------|
| t BP1 | Byte Program Time (First Byte)                  | 30    |  60   | μs   |
| t BP2 | Additional Byte Program Time (After First Byte) |  2.5  |   5   | μs   |
| t PP  | Page Programming Time                           |  0.4  |   2.4 | ms   |
| t SE  | Sector Erase Time                               | 40    | 300   | ms   |
| t BE1 | Block Erase Time (32K Bytes)                    |  0.15 |   0.8 | s    |
| t BE2 | Block Erase Time (64K Bytes)                    |  0.2  |   1.2 | s    |
| t CE  | Chip Erase Time (GD25LE32E)                     |  8    |  20   | s    |

## Note:

1. Typical value at TA = 25 ℃ .
2. Value guaranteed by design and/or characterization, not 100% tested in production.

<!-- image -->

## Uniform Sector Dual and Quad Serial Flash

(TA = -40 ℃ ~105 ℃ , VCC=1.65~2.0V, CL=30pf)

| Symbol   | Parameter                                                         | Min.            | Typ.   | Max.   | Unit.   |
|----------|-------------------------------------------------------------------|-----------------|--------|--------|---------|
| f C1     | Serial Clock Frequency For: all commands in STR except Read (03H) |                 |        | 133    | MHz     |
| f R      | Serial Clock Frequency For: Read (03H)                            |                 |        | 80     | MHz     |
| t CLH    | Serial Clock High Time                                            | 45% (1/fc MAX ) |        |        | ns      |
| t CLL    | Serial Clock Low Time                                             | 45% (1/fc MAX ) |        |        | ns      |
| t CLCH   | Serial Clock Rise Time (Slew Rate)                                | 0.2             |        |        | V/ns    |
| t CHCL   | Serial Clock Fall Time (Slew Rate)                                | 0.2             |        |        | V/ns    |
| t SLCH   | CS# Active Setup Time                                             | 5               |        |        | ns      |
| t CHSH   | CS# Active Hold Time                                              | 5               |        |        | ns      |
| t SHCH   | CS# Not Active Setup Time                                         | 5               |        |        | ns      |
| t CHSL   | CS# Not Active Hold Time                                          | 5               |        |        | ns      |
| t SHSL   | CS# High Time (Read/Write)                                        | 20              |        |        | ns      |
| t SHQZ   | Output Disable Time                                               |                 |        | 6      | ns      |
| t CLQX   | Output Hold Time                                                  | 1.2             |        |        | ns      |
| t DVCH   | Data In Setup Time                                                | 2               |        |        | ns      |
| t CHDX   | Data In Hold Time                                                 | 2               |        |        | ns      |
| t HLCH   | HOLD# Low Setup Time (Relative To Clock)                          | 5               |        |        | ns      |
| t HHCH   | HOLD# High Setup Time (Relative To Clock)                         | 5               |        |        | ns      |
| t CHHH   | HOLD# Low Hold Time (Relative To Clock)                           | 5               |        |        | ns      |
| t CHHL   | HOLD# High Hold Time (Relative To Clock)                          | 5               |        |        | ns      |
| t HLQZ   | HOLD# Low To High-Z Output                                        |                 |        | 6      | ns      |
| t HHQX   | HOLD# High To Low-Z Output                                        |                 |        | 6      | ns      |
|          | Clock Low To Output Valid (CL = 30pF)                             |                 |        | 7      | ns      |
| t CLQV   | Clock Low To Output Valid (CL = 15pF)                             |                 |        | 6      | ns      |
| t WHSL   | Write Protect Setup Time Before CS# Low                           | 20              |        |        | ns      |
| t SHWL   | Write Protect Hold Time After CS# High                            | 100             |        |        | ns      |
| t DP     | CS# High To Deep Power-Down Mode                                  |                 |        | 3      | μs      |
| t RES1   | CS# High To Standby Mode Without Electronic Signature Read        |                 |        | 20     | μs      |
| t RES2   | CS# High To Standby Mode With Electronic Signature Read           |                 |        | 20     | μs      |
| t SUS    | CS# High To Next CommandAfter Suspend                             |                 |        | 20     | μs      |
| t RS     | Latency Between Resume And Next Suspend                           | 100             |        |        | μs      |
| t RST    | CS# High To Next CommandAfter Reset (Except From Erase)           |                 |        | 30     | μs      |
| t RST_E  | CS# High To Next CommandAfter Reset (From Erase)                  |                 |        | 12     | ms      |
| t W      | Write Status Register Cycle Time                                  |                 | 2      | 30     | ms      |

<!-- image -->

| t BP1   | Byte Program Time (First Byte)                  |    30 |    60 | μs   |
|---------|-------------------------------------------------|-------|-------|------|
| t BP2   | Additional Byte Program Time (After First Byte) |  2.5  |   5   | μs   |
| t PP    | Page Programming Time                           |  0.4  |   2.4 | ms   |
| t SE    | Sector Erase Time                               | 40    | 400   | ms   |
| t BE1   | Block Erase Time (32K Bytes)                    |  0.15 |   1.2 | s    |
| t BE2   | Block Erase Time (64K Bytes)                    |  0.2  |   2.4 | s    |
| t CE    | Chip Erase Time (GD25LE32E)                     |  8    |  35   | s    |

## Note:

1. Typical value at TA = 25 ℃ .
2. Value guaranteed by design and/or characterization, not 100% tested in production.

<!-- image -->

## Uniform Sector Dual and Quad Serial Flash

(TA = -40 ℃ ~125 ℃ , VCC=1.65~2.0V, CL=30pf)

| Symbol   | Parameter                                                         | Min.            | Typ.   | Max.   | Unit.   |
|----------|-------------------------------------------------------------------|-----------------|--------|--------|---------|
| f C1     | Serial Clock Frequency For: all commands in STR except Read (03H) |                 |        | 133    | MHz     |
| f R      | Serial Clock Frequency For: Read (03H)                            |                 |        | 80     | MHz     |
| t CLH    | Serial Clock High Time                                            | 45% (1/fc MAX ) |        |        | ns      |
| t CLL    | Serial Clock Low Time                                             | 45% (1/fc MAX ) |        |        | ns      |
| t CLCH   | Serial Clock Rise Time (Slew Rate)                                | 0.2             |        |        | V/ns    |
| t CHCL   | Serial Clock Fall Time (Slew Rate)                                | 0.2             |        |        | V/ns    |
| t SLCH   | CS# Active Setup Time                                             | 5               |        |        | ns      |
| t CHSH   | CS# Active Hold Time                                              | 5               |        |        | ns      |
| t SHCH   | CS# Not Active Setup Time                                         | 5               |        |        | ns      |
| t CHSL   | CS# Not Active Hold Time                                          | 5               |        |        | ns      |
| t SHSL   | CS# High Time (Read/Write)                                        | 20              |        |        | ns      |
| t SHQZ   | Output Disable Time                                               |                 |        | 6      | ns      |
| t CLQX   | Output Hold Time                                                  | 1.2             |        |        | ns      |
| t DVCH   | Data In Setup Time                                                | 2               |        |        | ns      |
| t CHDX   | Data In Hold Time                                                 | 2               |        |        | ns      |
| t HLCH   | HOLD# Low Setup Time (Relative To Clock)                          | 5               |        |        | ns      |
| t HHCH   | HOLD# High Setup Time (Relative To Clock)                         | 5               |        |        | ns      |
| t CHHH   | HOLD# Low Hold Time (Relative To Clock)                           | 5               |        |        | ns      |
| t CHHL   | HOLD# High Hold Time (Relative To Clock)                          | 5               |        |        | ns      |
| t HLQZ   | HOLD# Low To High-Z Output                                        |                 |        | 6      | ns      |
| t HHQX   | HOLD# High To Low-Z Output                                        |                 |        | 6      | ns      |
|          | Clock Low To Output Valid (CL = 30pF)                             |                 |        | 7      | ns      |
| t CLQV   | Clock Low To Output Valid (CL = 15pF)                             |                 |        | 6      | ns      |
| t WHSL   | Write Protect Setup Time Before CS# Low                           | 20              |        |        | ns      |
| t SHWL   | Write Protect Hold Time After CS# High                            | 100             |        |        | ns      |
| t DP     | CS# High To Deep Power-Down Mode                                  |                 |        | 3      | μs      |
| t RES1   | CS# High To Standby Mode Without Electronic Signature Read        |                 |        | 20     | μs      |
| t RES2   | CS# High To Standby Mode With Electronic Signature Read           |                 |        | 20     | μs      |
| t SUS    | CS# High To Next CommandAfter Suspend                             |                 |        | 20     | μs      |
| t RS     | Latency Between Resume And Next Suspend                           | 100             |        |        | μs      |
| t RST    | CS# High To Next CommandAfter Reset (Except From Erase)           |                 |        | 30     | μs      |
| t RST_E  | CS# High To Next CommandAfter Reset (From Erase)                  |                 |        | 12     | ms      |
| t W      | Write Status Register Cycle Time                                  |                 | 2      | 50     | ms      |

<!-- image -->

## Dual and Quad Serial Flash

| t BP1   | Byte Program Time (First Byte)                  |    30 |   100 | μs   |
|---------|-------------------------------------------------|-------|-------|------|
| t BP2   | Additional Byte Program Time (After First Byte) |  2.5  |  10   | μs   |
| t PP    | Page Programming Time                           |  0.4  |   4   | ms   |
| t SE    | Sector Erase Time                               | 40    | 500   | ms   |
| t BE1   | Block Erase Time (32K Bytes)                    |  0.15 |   1.5 | s    |
| t BE2   | Block Erase Time (64K Bytes)                    |  0.2  |   3   | s    |
| t CE    | Chip Erase Time (GD25LE32E)                     |  8    |  40   | s    |

## Note:

1. Typical value at TA = 25 ℃ .
2. Value guaranteed by design and/or characterization, not 100% tested in production.

Figure 63. Input Timing

<!-- image -->

Figure 64. Output Timing

<!-- image -->

Figure 65. Resume to Suspend Timing Diagram

<!-- image -->

GD25LE32E-Rev1.5

<!-- image -->

Figure 66. Hold Timing

<!-- image -->

<!-- image -->

## 9 ORDERING INFORMATION

<!-- image -->

<!-- image -->

## 9.1 Valid Part Numbers

Please contact GigaDevice regional sales for the latest product selection and available form factors.

## Temperature Range I: Industrial (-40 ℃ to +85 ℃ )

| Product Number   | Density   | Package Type           | Packing Options   |
|------------------|-----------|------------------------|-------------------|
| GD25LE32EEIG     | 32Mbit    | USON8 (3x2mm)          | R                 |
| GD25LE32EEIS     | 32Mbit    | USON8 (3x2mm)          | R                 |
| GD25LE32ENIG     | 32Mbit    | USON8 (3x4mm)          | R                 |
| GD25LE32ENIS     | 32Mbit    | USON8 (3x4mm)          | R                 |
| GD25LE32EQIG     | 32Mbit    | USON8 (4x4mm)          | Y/R               |
| GD25LE32EQIS     | 32Mbit    | USON8 (4x4mm)          | Y/R               |
| GD25LE32ELIG     | 32Mbit    | WLCSP 4-4 ball array   | R                 |
| GD25LE32ELIS     | 32Mbit    | WLCSP 4-4 ball array   | R                 |
| GD25LE32E3IG     | 32Mbit    | WLCSP 3-2-3 ball array | R                 |
| GD25LE32E3IS     | 32Mbit    | WLCSP 3-2-3 ball array | R                 |

## Temperature Range J: Industrial (-40 ℃ to +105 ℃ )

| Product Number   | Density   | Package Type           | Packing Options   |
|------------------|-----------|------------------------|-------------------|
| GD25LE32EEJG     | 32Mbit    | USON8 (3x2mm)          | R                 |
| GD25LE32EEJS     | 32Mbit    | USON8 (3x2mm)          | R                 |
| GD25LE32ENJG     | 32Mbit    | USON8 (3x4mm)          | R                 |
| GD25LE32ENJS     | 32Mbit    | USON8 (3x4mm)          | R                 |
| GD25LE32EQJG     | 32Mbit    | USON8 (4x4mm)          | Y/R               |
| GD25LE32EQJS     | 32Mbit    | USON8 (4x4mm)          | Y/R               |
| GD25LE32ELJG     | 32Mbit    | WLCSP 4-4 ball array   | R                 |
| GD25LE32ELJS     | 32Mbit    | WLCSP 4-4 ball array   | R                 |
| GD25LE32E3JG     | 32Mbit    | WLCSP 3-2-3 ball array | R                 |
| GD25LE32E3JS     | 32Mbit    | WLCSP 3-2-3 ball array | R                 |

## Temperature Range E: Industrial (-40 ℃ to +125 ℃

)

| Product Number            | Density   | Package Type   | Packing Options   |
|---------------------------|-----------|----------------|-------------------|
| GD25LE32EEEG GD25LE32EEES | 32Mbit    | USON8 (3x2mm)  | R                 |
| GD25LE32ENEG GD25LE32ENES | 32Mbit    | USON8 (3x4mm)  | R                 |

<!-- image -->

| GD25LE32EQEG   | 32Mbit   | USON8 (4x4mm)          | Y/R   |
|----------------|----------|------------------------|-------|
| GD25LE32EQES   | 32Mbit   | USON8 (4x4mm)          | Y/R   |
| GD25LE32ELEG   | 32Mbit   | WLCSP 4-4 ball array   | R     |
| GD25LE32ELES   | 32Mbit   | WLCSP 4-4 ball array   | R     |
| GD25LE32E3EG   | 32Mbit   | WLCSP 3-2-3 ball array | R     |
| GD25LE32E3ES   | 32Mbit   | WLCSP 3-2-3 ball array | R     |

<!-- image -->

## 10 PACKAGE INFORMATION

## 10.1  Package USON8 (3x2mm, 0.45mm thickness)

<!-- image -->

Top View

<!-- image -->

## Dimensions

| Symbol   | Symbol   | A    | A1   | c    | b    | D    | D1   | E    | E1   | e    | L    | L1   |
|----------|----------|------|------|------|------|------|------|------|------|------|------|------|
| Unit     | Unit     |      |      |      |      |      |      |      |      |      |      |      |
|          | Min      | 0.40 | 0.00 | 0.10 | 0.20 | 2.90 | 0.15 | 1.90 | 1.55 | 0.50 | 0.30 | 0.10 |
|          | Nom      | 0.45 | 0.02 | 0.15 | 0.25 | 3.00 | 0.20 | 2.00 | 1.60 | 0.50 | 0.35 | 0.10 |
|          | Max      | 0.50 | 0.05 | 0.20 | 0.30 | 3.10 | 0.25 | 2.10 | 1.65 | 0.50 | 0.40 | 0.10 |

## Note:

1. Both the package length and width do not include the mold flash.
2. The exposed metal pad area on the bottom of the package is floating.
3. Coplanarity ≤ 0.08mm. Package edge tolerance ≤ 0.10mm.
4. The lead shape may be of little difference according to different package factories. These lead shapes are compatible with each other.

<!-- image -->

<!-- image -->

## 10.2  Package USON8 (3x4mm)

<!-- image -->

<!-- image -->

## Dimensions

| Symbol   | Unit   |    A | A1        |    c | b    |   D |   D1 |   E | E1        | e             |   L |
|----------|--------|------|-----------|------|------|-----|------|-----|-----------|---------------|-----|
|          | Min    | 0.5  | 0.00 0.10 | 0.25 |      | 2.9 |  0.1 | 3.9 | 0.70 0.80 | 0.80 0.80 BSC | 0.5 |
|          | Nom    | 0.55 | 0.02      | 0.15 | 0.30 | 3   |  0.2 | 4   |           | BSC           | 0.6 |
|          | Max    | 0.6  | 0.05      | 0.2  | 0.35 | 3.1 |  0.3 | 4.1 | 0.90      | 0.80 0.80 BSC | 0.7 |

## Note:

1. Both the package length and width do not include the mold flash.
2. The exposed metal pad area on the bottom of the package is floating.
3. Coplanarity ≤ 0.08mm. Package edge tolerance ≤ 0.10mm.
4. The lead shape may be of little difference according to different package factories. These lead shapes are compatible with each other.

<!-- image -->

## 10.3  Package USON8 (4x4mm)

Top View

<!-- image -->

Bottom View

<!-- image -->

## Dimensions

| Symbol   | Symbol   |    A |   A1 |    c |    b |   D |   D1 |   E |   E1 | e    |    L |
|----------|----------|------|------|------|------|-----|------|-----|------|------|------|
|          | Min      | 0.4  | 0    | 0.1  | 0.25 | 3.9 |  2.2 | 3.9 |  2.9 | 0.80 | 0.35 |
| mm       | Nom      | 0.45 | 0.02 | 0.15 | 0.3  | 4   |  2.3 | 4   |  3   |      | 0.4  |
| mm       | Max      | 0.5  | 0.05 | 0.2  | 0.35 | 4.1 |  2.4 | 4.1 |  3.1 |      | 0.45 |

## Note:

1. Both the package length and width do not include the mold flash.
2. The exposed metal pad area on the bottom of the package is floating.
3. Coplanarity ≤ 0.08mm. Package edge tolerance ≤ 0.10mm.
4. The lead shape may be of little difference according to different package factories. These lead shapes are compatible with each other

<!-- image -->

<!-- image -->

## 10.4 Package WLCSP (4-4 functional ball array)

<!-- image -->

## Dimensions

| Symbol   | Unit   |    A |   A1 |   A2 | A3        |    b | e         | e1        | e2        | D1        | E1        |
|----------|--------|------|------|------|-----------|------|-----------|-----------|-----------|-----------|-----------|
| mm       | Min    | 0.27 | 0.05 | 0.19 | 0.025 BSC | 0.22 | 0.400 BSC | 0.200 BSC | 0.200 BSC | 0.400 BSC | 1.200 BSC |
| mm       | Nom    | 0.3  | 0.07 | 0.21 | 0.025 BSC | 0.25 | 0.400 BSC |           | 0.200 BSC | 0.400 BSC | 1.200 BSC |
| mm       | Max    | 0.33 | 0.09 | 0.23 | 0.025 BSC | 0.28 | 0.400 BSC |           | 0.200 BSC | 0.400 BSC | 1.200 BSC |

## Note:

1. Please contact GigaDevice for full dimension information

<!-- image -->

## 10.5 Package WLCSP (3-2-3 functional ball array)

<!-- image -->

## Dimensions

| Symbol   | Symbol   | A     | A1    | A2    | A3        | eE        | eD        | b     | D1        | E1    |
|----------|----------|-------|-------|-------|-----------|-----------|-----------|-------|-----------|-------|
| Unit     | Unit     |       |       |       |           |           |           |       |           |       |
|          | Min      | 0.270 | 0.050 | 0.190 | 0.025 BSC | 0.350 BSC |           | 0.190 | 0.800 BSC | 0.700 |
|          | Nom      | 0.300 | 0.070 | 0.210 | 0.025 BSC | 0.350 BSC | 0.400 BSC | 0.210 | 0.800 BSC | BSC   |
|          | Max      | 0.330 | 0.090 | 0.230 | 0.025 BSC | 0.350 BSC | 0.230     | 0.190 | 0.800 BSC | 0.700 |

## Note:

1. Please contact GigaDevice for full dimension information

<!-- image -->

## 11 REVISION HISTORY

|   Version No | Description                                                                                                        | Page                    | Date       |
|--------------|--------------------------------------------------------------------------------------------------------------------|-------------------------|------------|
|          1   | Initial Release                                                                                                    | All                     | 2019-8-22  |
|          1.1 | Remove EDh command                                                                                                 | ---                     | 2019-10-15 |
|          1.2 | Modify tVSL Modify ICC3~8 Add fC2 Modify tW/tBP1/tSE/tBE2/tCE Add 5AH commands Add POD of WLCSP                    | P46 P48 P49 P50 P44 P57 | 2019-12-5  |
|          1.3 | Modify Package WLCSP (2x4 functional ball array):'A' Add Package WLCSP (3-2-3 functional ball array):GD25LE32E3xxR | P58 P59                 | 2020-2-18  |
|          1.4 | Add -40~105 ℃ & -40~125 ℃ DC&AC parameter Modify -40~85 ℃ I CC1 Standby Current                                    | P50-P57 P49             | 2020-07-06 |
|          1.5 | Modify dummy clock number of Figure 21 Modify '1/Fc' to '1/fc MAX '                                                | P29 P52,P54,P56         | 2021-09-26 |

## Important Notice

This document is the property of GigaDevice Semiconductor (Beijing) Inc. and its subsidiaries (the "Company"). This document, including any product of the Company described in this document (the 'Product'), is owned by the Company under the intellectual property laws and treaties of the People's Republic of China and other jurisdictions worldwide. The Company reserves all rights under such laws and treaties and does not grant any license under its patents, copyrights, trademarks, or other intellectual property rights. The names and brands of third party referred thereto (if any) are the property of their respective owner and referred to for identification purposes only.

The Company makes no warranty of any kind, express or implied, with regard to this document or any Product, including, but not limited to, the implied warranties of merchantability and fitness for a particular purpose. The Company does not assume any liability arising out of the application or use of any Product described in this document. Any information provided in this document is provided only for reference purposes. It is the responsibility of the user of this document to properly design, program, and test the functionality and safety of any application made of this information and any resulting product. Except for customized products which has been expressly identified in the applicable agreement, the Products are designed, developed, and/or manufactured for ordinary business, industrial, personal, and/or household applications only. The Products are not designed, intended, or authorized for use as components in systems designed or intended for the operation  of  weapons,  weapons  systems,  nuclear  installations,  atomic  energy  control  instruments,  combustion  control instruments, airplane or spaceship instruments, traffic signal instruments, life-support devices or systems, other medical devices or systems (including resuscitation equipment and surgical implants), pollution control or hazardous substances management, or other uses where the failure of the device or Product could cause personal injury, death, property or environmental damage ("Unintended Uses"). Customers shall take any and all actions to ensure using and selling the Products in accordance with the applicable laws and regulations. The Company is not liable, in whole or in part, and customers shall and hereby do release the Company as well as it's suppliers and/or distributors from any claim, damage, or other liability arising from or related to all Unintended Uses of the Products.  Customers shall indemnify and hold the Company as well as it's suppliers and/or distributors harmless from and against all claims, costs, damages, and other liabilities, including claims for personal injury or death, arising from or related to any Unintended Uses of the Products. Customers shall discard the device according to the local environmental law.

Information in this document is provided solely in connection with the Products. The Company reserves the right  to  make  changes,  corrections,  modifications  or  improvements  to  this  document  and  the  Products  and services described herein at any time, without notice.