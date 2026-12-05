# ADS131M03-Q1 SPI Interface

## Overview

The ADS131M03-Q1 communicates with host controllers through a synchronous serial peripheral interface (SPI). The interface provides register access for configuration and real-time data acquisition from the three ADC channels.

## SPI Configuration

### SPI Mode
- **SPI Mode**: Mode 1 (CPOL = 0, CPHA = 1)
- **Clock Polarity**: SCLK idle state is low (0)
- **Clock Phase**: Data sampled on rising edge, changed on falling edge
- **Bit Order**: MSB (Most Significant Bit) first
- **Word Length**: Configurable 16-bit, 24-bit, or 32-bit words (affects ALL transactions)

### Important Word Length Behavior
- **Register Data**: Always 16 bits of actual content
- **ADC Data**: Always 24 bits of actual content  
- **SPI Word Size**: Set by WLENGTH[1:0] in MODE register (16/24/32-bit)
- **Data Alignment**: All data is MSB-aligned with LSB zero-padding when needed
- **Default**: 24-bit SPI words (WLENGTH = 01b)

### Timing Specifications

| Parameter | Description | Min | Max | Unit |
|-----------|-------------|-----|-----|------|
| **Clock Timing** |
| f(SCLK) | SCLK frequency | - | CLKIN/4 | MHz |
| tc(SC) | SCLK period | 64 | - | ns |
| tw(SCL) | SCLK low pulse width | 32 | - | ns |
| tw(SCH) | SCLK high pulse width | 32 | - | ns |
| **Chip Select Timing** |
| tw(CSH) | CS high pulse width | 20 | - | ns |
| td(CSSC) | CS to first SCLK delay | 16 | - | ns |
| td(SCCS) | Last SCLK to CS delay | 10 | - | ns |
| **Data Timing** |
| tsu(DI) | DIN setup time | 5 | - | ns |
| th(DI) | DIN hold time | 8 | - | ns |
| td(DO) | DOUT delay time | - | 25 | ns |

## Signal Descriptions

### CS (Chip Select) - Pin 12
- **Function**: Frame synchronization (active low)
- **Timing**: Must be asserted before first SCLK edge
- **Multi-Device**: Can share SPI bus with proper CS management
- **Idle State**: High (inactive)

### SCLK (Serial Clock) - Pin 14
- **Function**: Data synchronization clock from host
- **Source**: Host controller SPI clock output
- **Maximum Rate**: CLKIN/4 (e.g., 2.048 MHz for 8.192 MHz CLKIN)
- **Idle State**: Low

### DIN (Data Input) - Pin 16
- **Function**: Command and data input (host to device)
- **Timing**: Data must be stable on SCLK falling edge
- **Format**: MSB first, 16-bit words
- **Idle State**: Don't care when CS is high

### DOUT (Data Output) - Pin 15
- **Function**: Response and data output (device to host)
- **Timing**: Data valid on SCLK rising edge
- **Format**: MSB first, 16-bit or 24-bit words
- **Tri-State**: High impedance when CS is high

### DRDY (Data Ready) - Pin 13
- **Function**: New conversion data available indicator
- **Polarity**: Active low (pulses low when data ready)
- **Configuration**: Can be configured as push-pull or open-drain
- **Multi-Device**: Can be wire-OR'd for multiple devices

## SPI Communication Protocol

### Basic Transaction Structure

```
CS   ────┐       ┌─────────────────┐       ┌──────
         └───────┘                 └───────┘
         
SCLK ──────┐   ┐   ┐   ┐   ┐   ┐   ┐   ┐   ┐ 
           └─┘ └─┘ └─┘ └─┘ └─┘ └─┘ └─┘ └─┘ └─┘
         
DIN  ──────┤ Command Word (16-bit) ┤ Data Word ├──
         
DOUT ──────┤   Previous Response   ┤ New Resp ├──
         
      Setup │◄─── Transaction 1 ────►│◄── Tx2 ──►│
```

### Word Format

#### Command Word (DIN)
```
Actual Command Data (16 bits):
Bit 15-7: Register Address (9 bits)
Bit 6:    Reserved (0)
Bit 5:    Write Enable (0=Read, 1=Write)  
Bit 4-0:  Reserved (00000)

Note: Command is MSB-aligned in SPI word size set by WLENGTH
```

#### Data Word (DIN for writes)
```
Actual Register Data (16 bits):
Bit 15-0: Register data (16 bits)

Note: Data is MSB-aligned in SPI word size set by WLENGTH
```

#### Response Word (DOUT)
```
For Register Read: 16-bit register contents
For Register Write: Status/acknowledgment
For Data Read: ADC conversion data or status
```

## Command Types

### Register Read Command
```c
// RREG Command format: 101a aaaa a000 0000 (for single register)
uint16_t read_command = (register_address << 7) | 0xA000;

// Transaction sequence:
// 1. Send read command (MSB-aligned in SPI word)
// 2. Send NULL command to receive data (MSB-aligned in SPI word)
// Note: SPI word size determined by WLENGTH setting
uint16_t result;
spi_transaction(read_command, &dummy);     // Send command
spi_transaction(0x0000, &result);         // Receive 16-bit register data
```

### Register Write Command
```c
// WREG Command format: 011a aaaa a000 0000 (for single register)  
uint16_t write_command = (register_address << 7) | 0x6000;

// Transaction sequence:
// Send write command followed by 16-bit register data
// Note: Both command and data are MSB-aligned in SPI word size set by WLENGTH
spi_transaction(write_command, &dummy);    // Send command
spi_transaction(write_data, &status);      // Send data, get status
```

### Data Acquisition Command
```c
// NULL command for data readout
uint16_t null_command = 0x0000;

// Continuous data reading
while (data_ready) {
    spi_transaction(null_command, &status);     // Status word
    spi_transaction(null_command, &ch0_data);   // Channel 0  
    spi_transaction(null_command, &ch1_data);   // Channel 1
    spi_transaction(null_command, &ch2_data);   // Channel 2
}
```

## Data Formats

### 16-bit Mode Configuration (WLENGTH = 00b)
- **Word Length**: 16 bits per SPI transaction
- **Register Operations**: 16-bit register data fits exactly in SPI word
- **ADC Data**: Upper 16 bits of 24-bit ADC result (8 LSBs truncated)
- **Throughput**: Highest SPI throughput
- **Resolution**: Reduced to 16 bits for ADC data

### 24-bit Mode Configuration (WLENGTH = 01b)
- **Word Length**: 24 bits per SPI transaction
- **Register Operations**: 16-bit register data MSB-aligned, 8 LSBs zero-padded
- **ADC Data**: Full 24-bit ADC resolution
- **Throughput**: Medium SPI throughput
- **Resolution**: Full 24-bit precision for ADC data

### 32-bit Mode Configuration (WLENGTH = 10b/11b)
- **Word Length**: 32 bits per SPI transaction
- **Register Operations**: 16-bit register data MSB-aligned, 16 LSBs zero-padded
- **ADC Data**: 24-bit data with LSB zero-padding (10b) or MSB sign-extension (11b)
- **Throughput**: Lowest SPI throughput
- **Resolution**: Full 24-bit precision with padding/extension

### Status Word Format
```
Bit 15: LOCK     - PLL lock status
Bit 14: F_RESYNC - Resync flag  
Bit 13: REG_MAP  - Register map CRC error
Bit 12: CRC_ERR  - Communication CRC error
Bit 11: CRC_TYPE - CRC type selection
Bit 10-9: Reserved
Bit 8:  RESET    - Reset detection
Bit 7-3: Reserved  
Bit 2:  DRDY2    - Channel 2 data ready
Bit 1:  DRDY1    - Channel 1 data ready
Bit 0:  DRDY0    - Channel 0 data ready
```

## Advanced Features

### CRC Error Detection

#### Communication CRC
- **Purpose**: Detects transmission errors on SPI bus
- **Algorithm**: CRC-16 (polynomial: x^16 + x^15 + x^2 + 1)
- **Coverage**: Commands and data words
- **Response**: Error flag in status register

#### Register Map CRC
- **Purpose**: Detects corruption in register contents
- **Algorithm**: CRC-16 over entire register map
- **Trigger**: Automatic or commanded verification
- **Response**: Error flag in status register

### Multi-Device Operation

#### Shared SPI Bus
```
Host MCU
├── SCLK ─────┬── Device 1 SCLK
├── MOSI ─────┼── Device 1 DIN
├── MISO ─────┼── Device 1 DOUT
├── CS1 ──────┘
├── CS2 ──────┬── Device 2 CS  
├── CS3 ──────┼── Device 3 CS
└── DRDY ─────┼── Device 1 DRDY (wire-OR)
              ├── Device 2 DRDY (wire-OR)  
              └── Device 3 DRDY (wire-OR)
```

#### Synchronization
- **SYNC Signal**: Can synchronize multiple devices
- **DRDY Sharing**: Wire-OR configuration for interrupt efficiency
- **Data Timing**: Coordinated sampling across devices

## Performance Optimization

### SPI Clock Speed Selection
```c
// Calculate optimal SCLK frequency
float clkin_freq = 8.192e6;           // 8.192 MHz
float max_sclk = clkin_freq / 4.0;    // 2.048 MHz maximum
float optimal_sclk = max_sclk * 0.8;  // 80% for margin
```

### Burst Data Reading
```c
// Efficient multi-channel data acquisition
void read_all_channels(uint16_t *data) {
    // Single CS assertion for all channels
    gpio_clear(CS_PIN);
    
    data[0] = spi_exchange_16(0x0000);  // Status
    data[1] = spi_exchange_16(0x0000);  // Channel 0
    data[2] = spi_exchange_16(0x0000);  // Channel 1  
    data[3] = spi_exchange_16(0x0000);  // Channel 2
    
    gpio_set(CS_PIN);
}
```

### DMA Integration
```c
// DMA-based SPI for high-speed operation
void setup_spi_dma(void) {
    // Configure DMA for automatic SPI transfers
    // Trigger DMA on DRDY interrupt
    // Transfer complete interrupt processes data
}
```

## Error Handling

### Communication Error Detection
```c
bool check_communication_errors(uint16_t status) {
    if (status & 0x1000) {  // CRC_ERR bit
        // Handle CRC error
        return false;
    }
    
    if (status & 0x2000) {  // REG_MAP error
        // Handle register map corruption
        return false;
    }
    
    return true;
}
```

### Recovery Procedures
```c
void recover_from_errors(void) {
    // Reset device if severe errors
    gpio_clear(SYNCreset_pin);
    delay_us(100);
    gpio_set(SYNCreset_pin);
    
    // Reinitialize device
    device_init();
}
```

## Timing Diagrams

### Register Read Timing
```
CS      ────┐           ┌─────────────────┐           ┌──
            └───────────┘                 └───────────┘

SCLK    ──────┐ ┐ ┐ ┐ ┐ ┐ ┐ ┐ ┐───────┐ ┐ ┐ ┐ ┐ ┐ ┐ ┐ ┐──
              └┘└┘└┘└┘└┘└┘└┘└┘└┘       └┘└┘└┘└┘└┘└┘└┘└┘└┘

DIN     ──────┤  Read Command   ├───────┤   NULL CMD    ├──
              MSB           LSB         MSB           LSB

DOUT    ──────┤  Previous Data  ├───────┤ Register Data ├──
              MSB           LSB         MSB           LSB
```

### Data Ready and Acquisition
```
CLKIN   ┐┌┐┌┐┌┐┌┐┌┐┌┐┌┐┌┐┌┐┌┐┌┐┌┐┌┐┌┐┌┐┌┐┌┐┌┐┌┐┌┐┌┐┌┐┌
        └┘└┘└┘└┘└┘└┘└┘└┘└┘└┘└┘└┘└┘└┘└┘└┘└┘└┘└┘└┘└┘└┘└┘└┘

DRDY    ──────────────┐  ┌────────────────────────────────
                      └──┘

CS      ────────────────────┐               ┌──────────────
                            └───────────────┘

SCLK    ──────────────────────┐ ┐ ┐ ┐ ┐ ┐ ┐ ┐ ┐───────────
                              └┘└┘└┘└┘└┘└┘└┘└┘└┘
```

## Implementation Examples

For complete SPI implementation examples, see:
- [Quick Start Guide](../implementation/quick-start-guide.md) - Basic SPI setup
- [Register Programming](../implementation/register-programming.md) - Advanced register access
- [Multi-Device Operation](../implementation/multi-device-setup.md) - Bus sharing examples

## Related Documentation

- [Pin Configuration](../overview/pin-configuration.md) - Hardware connections
- [Timing Specifications](../specifications/timing-specifications.md) - Detailed timing requirements
- [Register Map](../registers/register-map-overview.md) - Available registers and commands