# ADS131M03-Q1 Register Map Overview

## Introduction

The ADS131M03-Q1 provides comprehensive register-based control over all device functions including ADC configuration, calibration settings, and communication parameters. All registers are 16-bit and accessed via the SPI interface.

**Important**: Register data is always 16 bits, but the SPI transaction word size is determined by the WLENGTH[1:0] setting in the MODE register. Register data is MSB-aligned with LSB zero-padding for 24-bit or 32-bit word sizes.

## Register Map Summary

The register map is organized into logical groups for easy navigation and programming:

### Register Categories

1. **Device Identification** (00h-01h): Read-only device information
2. **Global Configuration** (02h-08h): System-wide settings  
3. **Channel Configuration** (09h-17h): Per-channel settings and calibration
4. **Reserved Registers**: Reserved for future use (do not modify)

## Complete Register Map

| Address | Register Name | Size | Reset Value | Access | Description |
|---------|---------------|------|-------------|--------|-------------|
| **DEVICE SETTINGS AND INDICATORS (Read-Only)** |
| 00h | ID | 16-bit | 23xxh | R | Device identification register |
| 01h | STATUS | 16-bit | 0500h | R | Device status register |
| **GLOBAL SETTINGS ACROSS CHANNELS** |
| 02h | MODE | 16-bit | 0510h | RW | Operating mode configuration |
| 03h | CLOCK | 16-bit | 080Eh | RW | Clock configuration |
| 04h | GAIN1 | 16-bit | 0000h | RW | PGA gain settings for all channels |
| 05h | RESERVED | 16-bit | 0000h | R | Reserved register (do not modify) |
| 06h | CFG | 16-bit | 0600h | RW | Global configuration |
| 07h | THRSHLD_MSB | 16-bit | 0000h | RW | Channel detection threshold (MSB) |
| 08h | THRSHLD_LSB | 16-bit | 0000h | RW | Channel detection threshold (LSB) |
| **CHANNEL-SPECIFIC SETTINGS** |
| 09h | CH0_CFG | 16-bit | 0000h | RW | Channel 0 configuration |
| 0Ah | CH0_OCAL_MSB | 16-bit | 0000h | RW | Channel 0 offset calibration (MSB) |
| 0Bh | CH0_OCAL_LSB | 16-bit | 0000h | RW | Channel 0 offset calibration (LSB) |
| 0Ch | CH0_GCAL_MSB | 16-bit | 8000h | RW | Channel 0 gain calibration (MSB) |
| 0Dh | CH0_GCAL_LSB | 16-bit | 0000h | RW | Channel 0 gain calibration (LSB) |
| 0Eh | CH1_CFG | 16-bit | 0000h | RW | Channel 1 configuration |
| 0Fh | CH1_OCAL_MSB | 16-bit | 0000h | RW | Channel 1 offset calibration (MSB) |
| 10h | CH1_OCAL_LSB | 16-bit | 0000h | RW | Channel 1 offset calibration (LSB) |
| 11h | CH1_GCAL_MSB | 16-bit | 8000h | RW | Channel 1 gain calibration (MSB) |
| 12h | CH1_GCAL_LSB | 16-bit | 0000h | RW | Channel 1 gain calibration (LSB) |
| 13h | CH2_CFG | 16-bit | 0000h | RW | Channel 2 configuration |
| 14h | CH2_OCAL_MSB | 16-bit | 0000h | RW | Channel 2 offset calibration (MSB) |
| 15h | CH2_OCAL_LSB | 16-bit | 0000h | RW | Channel 2 offset calibration (LSB) |
| 16h | CH2_GCAL_MSB | 16-bit | 8000h | RW | Channel 2 gain calibration (MSB) |
| 17h | CH2_GCAL_LSB | 16-bit | 0000h | RW | Channel 2 gain calibration (LSB) |

## Key Register Descriptions

### Device Identification Registers

#### ID Register (Address 00h) - Read Only
- **Reset Value**: 23xxh (device-specific)
- **Purpose**: Device identification and silicon revision
- **Bit Fields**:
  - [15:12] CHANCNT: Number of channels (3 for ADS131M03-Q1)
  - [11:0] Reserved/Revision information

#### STATUS Register (Address 01h) - Read Only  
- **Reset Value**: 0500h
- **Purpose**: Device status and error indicators
- **Key Bit Fields**:
  - [15] LOCK: PLL lock indicator
  - [14] F_RESYNC: Resynchronization flag
  - [13] REG_MAP: Register map CRC error
  - [12] CRC_ERR: Communication CRC error
  - [11] CRC_TYPE: CRC type indicator
  - [8] RESET: Reset detection flag
  - [2:0] DRDYx: Data ready status per channel

### Global Configuration Registers

#### MODE Register (Address 02h)
- **Reset Value**: 0510h
- **Purpose**: Operating mode and SPI communication control
- **Key Bit Fields**:
  - [15:14] Reserved
  - [13] REG_CRC_EN: Register map CRC enable
  - [12] RX_CRC_EN: SPI input CRC enable
  - [11] CRC_TYPE: CRC type selection
  - [10] RESET: Reset detection flag
  - [9:8] WLENGTH[1:0]: SPI word length
  - [7:5] Reserved
  - [4] TIMEOUT: SPI timeout enable
  - [3:2] DRDY_SEL[1:0]: Data ready signal selection
  - [1] DRDY_HiZ: Data ready high impedance
  - [0] DRDY_FMT: Data ready format

#### CLOCK Register (Address 03h)
- **Reset Value**: 080Eh
- **Purpose**: Clock configuration and channel enables  
- **Key Bit Fields**:
  - [15:11] Reserved
  - [10] CH2_EN: Channel 2 enable
  - [9] CH1_EN: Channel 1 enable
  - [8] CH0_EN: Channel 0 enable
  - [7:6] Reserved
  - [5] TBM: Turbo mode enable
  - [4:2] OSR[2:0]: Oversampling ratio
  - [1:0] PWR[1:0]: Power mode selection

#### GAIN1 Register (Address 04h)
- **Size**: 16-bit
- **Reset Value**: 0000h
- **Purpose**: PGA gain settings for all channels
- **Key Bit Fields**:
  - [15:11] Reserved (always write 00000b)
  - [10:8] PGAGAIN2[2:0]: Channel 2 PGA gain
  - [7] Reserved (always write 0b)
  - [6:4] PGAGAIN1[2:0]: Channel 1 PGA gain  
  - [3] Reserved (always write 0b)
  - [2:0] PGAGAIN0[2:0]: Channel 0 PGA gain

#### RESERVED Register (Address 05h)
- **Size**: 16-bit
- **Reset Value**: 0000h
- **Purpose**: Reserved for future use
- **Access**: Read-only
- **Note**: Do not modify this register

#### CFG Register (Address 06h)
- **Reset Value**: 0600h  
- **Purpose**: Global configuration and current detection settings
- **Key Bit Fields**:
  - [15:13] Reserved
  - [12:9] GC_DLY[3:0]: Global-chop delay selection
  - [8] GC_EN: Global-chop enable
  - [7] CD_ALLCH: Current-detect channel selection
  - [6:4] CD_NUM[2:0]: Number of current-detect thresholds
  - [3:1] CD_LEN[2:0]: Current-detect measurement length
  - [0] CD_EN: Current-detect enable

### Channel Detection Threshold Registers

#### THRSHLD_MSB Register (Address 07h)
- **Size**: 16-bit
- **Reset Value**: 0000h
- **Purpose**: Current-detect mode threshold upper 16 bits
- **Bit Fields**: [15:0] CD_TH_MSB[15:0]

#### THRSHLD_LSB Register (Address 08h)
- **Size**: 16-bit  
- **Reset Value**: 0000h
- **Purpose**: Current-detect threshold lower 8 bits and DC block configuration
- **Bit Fields**:
  - [15:8] CD_TH_LSB[7:0]: Current-detect threshold lower 8 bits
  - [7:4] Reserved
  - [3:0] DCBLOCK[3:0]: DC blocking filter configuration

### Channel-Specific Registers

Each channel (0, 1, 2) has identical register structures with different base addresses:

#### CHx_CFG Registers (Addresses 09h, 0Eh, 13h)
- **Reset Value**: 0000h
- **Purpose**: Individual channel configuration
- **Key Bit Fields**:
  - [15:8] Reserved
  - [7:4] Phase calibration settings
  - [3] Channel enable
  - [2:0] Channel-specific options

#### CHx_OCAL_MSB/LSB Registers
- **Addresses**: 0Ah/0Bh (CH0), 0Fh/10h (CH1), 14h/15h (CH2)
- **Size**: 16-bit each (24-bit total per channel)
- **Reset Value**: 0000h each
- **Purpose**: 24-bit offset calibration per channel
- **Format**: Two's complement signed value
- **Range**: ±2^23 codes
- **Application**: Digital offset correction

#### CHx_GCAL_MSB/LSB Registers
- **Addresses**: 0Ch/0Dh (CH0), 11h/12h (CH1), 16h/17h (CH2)
- **Size**: 16-bit each (24-bit total per channel)
- **Reset Value**: 8000h (MSB), 0000h (LSB)
- **Purpose**: 24-bit gain calibration per channel
- **Format**: Unsigned fractional value
- **Default**: 1.0 (no gain correction)
- **Range**: 0 to ~2.0 gain correction

## Register Access Modes

### Read Operations
- **Data Size**: 16-bit register data (MSB-aligned in SPI word)
- **Word Size**: Determined by WLENGTH setting (16/24/32-bit SPI transactions)
- **Command Format**: Register address + read bit
- **Transaction**: Two SPI words (command + null)
- **Response**: 16-bit register contents (MSB-aligned with LSB zero-padding)
- **Timing**: Data valid on next SPI transaction

### Write Operations
- **Data Size**: 16-bit register data (MSB-aligned in SPI word)
- **Word Size**: Determined by WLENGTH setting (16/24/32-bit SPI transactions)
- **Command Format**: Register address + write bit + data
- **Transaction**: Two SPI words (command + data)
- **Data Format**: 16-bit data MSB-aligned with LSB zero-padding if needed
- **Confirmation**: Status returned indicating write success
- **Timing**: Register updated immediately

### Special Commands
- **NULL Command**: No operation (maintains synchronization)
- **Reset Command**: Software reset trigger
- **Lock Command**: Write protection enable

## Data Integrity Features

### CRC Protection
- **Register CRC**: Optional CRC checking on register map
- **Communication CRC**: Optional CRC on SPI communications
- **Error Detection**: Automatic error flagging in STATUS register

### Write Protection
- **Lock Mechanism**: Prevents accidental register modification
- **Unlock Sequence**: Specific command sequence to enable writes
- **Status Indication**: Lock status available in STATUS register

## Configuration Sequences

### Basic Device Setup
1. **Read ID Register**: Verify device presence and type
2. **Configure MODE**: Set SPI word length and communication parameters  
3. **Configure CLOCK**: Set oversampling, power mode, and channel enables
4. **Configure GAIN1**: Set PGA gains for all channels
5. **Configure CFG**: Enable current-detect and global-chop features
6. **Configure Channels**: Set individual channel parameters and calibration

### Calibration Sequence
1. **Offset Calibration**: Measure and store offset values
2. **Gain Calibration**: Measure and store gain correction
3. **Verification**: Read back and verify calibration values
4. **Enable Correction**: Enable calibration in CFG register

### Runtime Operations
1. **Status Monitoring**: Regularly check STATUS register
2. **Dynamic Reconfiguration**: Update settings as needed
3. **Error Handling**: Respond to CRC and other errors
4. **Data Acquisition**: Read conversion results

## Programming Examples

### WREG Transaction Example: Setting Channel Gains

This example shows a byte-level WREG transaction that sets the PGA gain for all three channels using the GAIN1 register:

**Configuration**:
- Channel 0: Gain = 4 (PGAGAIN0 = 010b)
- Channel 1: Gain = 8 (PGAGAIN1 = 011b) 
- Channel 2: Gain = 16 (PGAGAIN2 = 100b)

**WREG Command Construction**:
- Command format: `011a aaaa annn nnnn`
- Address: 04h (GAIN1 register) = `000100`
- Count: 0 (writing 1 register) = `0000000`
- Command word: `01100010 00000000` = `0x6200`

**Data Word Construction**:
- Bits [15:11]: Reserved (00000b)
- Bits [10:8]: PGAGAIN2 = 100b (gain 16)
- Bit [7]: Reserved (0b)
- Bits [6:4]: PGAGAIN1 = 011b (gain 8)
- Bit [3]: Reserved (0b)
- Bits [2:0]: PGAGAIN0 = 010b (gain 4)
- Data word: `00000100 00110010` = `0x0432`

**SPI Transaction Byte Sequences**:

*16-bit SPI Words (WLENGTH = 00b)*:
```
CS Low
MOSI: 0x62 0x00 0x04 0x32
MISO: 0xXX 0xXX 0xYY 0xYY  // Response data
CS High
```

*24-bit SPI Words (WLENGTH = 01b)*:
```
CS Low
MOSI: 0x62 0x00 0x00 0x04 0x32 0x00
MISO: 0xXX 0xXX 0xXX 0xYY 0xYY 0xYY  // Response data
CS High
```

*32-bit SPI Words (WLENGTH = 10b)*:
```
CS Low
MOSI: 0x62 0x00 0x00 0x00 0x04 0x32 0x00 0x00
MISO: 0xXX 0xXX 0xXX 0xXX 0xYY 0xYY 0xYY 0xYY  // Response data
CS High
```

After this transaction, the GAIN1 register will contain `0x0432`, setting the specified PGA gains for all channels.

For complete register programming examples and configuration sequences, see:
- [Register Programming Guide](../implementation/register-programming.md) - Detailed programming examples
- [Configuration Examples](../implementation/configuration-examples.md) - Common setup sequences
- [Calibration Procedures](../implementation/calibration-procedures.md) - Calibration programming

## Related Documentation

- [SPI Interface](../interface/spi-interface.md) - Communication protocol details
- [Individual Register Details](./individual-registers.md) - Complete bit-field descriptions
- [Device Overview](../overview/device-overview.md) - System architecture