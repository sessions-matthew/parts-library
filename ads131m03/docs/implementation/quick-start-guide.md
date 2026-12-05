# ADS131M03-Q1 Quick Start Guide

## Overview

This guide provides essential steps to get the ADS131M03-Q1 operational quickly. It covers hardware connections, basic configuration, and simple data acquisition.

## Prerequisites

### Hardware Requirements
- ADS131M03-Q1 device (20-pin TSSOP)
- Host microcontroller with SPI interface
- 3.0V power supply (can use 2.7V to 3.6V)
- Clock source (8.192 MHz recommended)
- Required capacitors and resistors

### Software Requirements
- SPI communication library
- Basic register read/write functions
- Data conversion functions (16-bit to 24-bit)

## Hardware Setup

### Minimum Connections

```
Host MCU               ADS131M03-Q1
────────               ─────────────
VCC (3.0V) ────────── AVDD (Pin 1)
VCC (3.0V) ────────── DVDD (Pin 20)
GND ───────────────── AGND (Pin 2)
GND ───────────────── DGND (Pin 19)

SPI_CS ─────────────── CS (Pin 12)
SPI_SCLK ───────────── SCLK (Pin 14)
SPI_MOSI ───────────── DIN (Pin 16)
SPI_MISO ───────────── DOUT (Pin 15)

GPIO ────────────────── DRDY (Pin 13)
OSC_8MHZ ────────────── CLKIN (Pin 17)

Leave unconnected: SYNC/RESET (Pin 11) - has internal pull-up
Leave unconnected: NC (Pins 9, 10)
```

### Required External Components

#### Power Supply Decoupling
```
AVDD ──┬── 10μF ──┬── 100nF ── AGND
       │          │
       └─ Device ─┘

DVDD ──┬── 10μF ──┬── 100nF ── DGND  
       │          │
       └─ Device ─┘

CAP ───┴── 220nF ── DGND
```

#### Example Input Connection (Current Sensing)
```
Battery+ ──┬─ Rshunt (1mΩ) ─┬── Load
           │                 │
           ├── AIN0P (Pin 3) │
           │                 │
           └── AIN0N (Pin 4) ┘
```

## Basic Software Configuration

### Step 1: SPI Interface Setup

```c
// SPI Configuration
// Mode: SPI Mode 1 (CPOL=0, CPHA=1)
// Speed: 1 MHz (start slow, can increase to CLKIN/4)
// Bit Order: MSB first
// Word Length: 16-bit

void spi_init(void) {
    // Configure SPI peripheral for Mode 1
    // Set clock speed to 1 MHz initially
    // Configure CS as GPIO output
    // Configure DRDY as GPIO input with interrupt
}
```

### Step 2: Device Communication Functions

**Important Note**: The following examples use `spi_transmit_16bit()` function names for clarity, but remember that actual SPI word size depends on the WLENGTH setting. The function should transmit data in the configured word size (16/24/32-bit) with proper MSB alignment.

```c
#define ADS131M03_REG_ID        0x00
#define ADS131M03_REG_STATUS    0x01
#define ADS131M03_REG_MODE      0x02
#define ADS131M03_REG_CLOCK     0x03
#define ADS131M03_REG_GAIN1     0x04
#define ADS131M03_REG_CFG       0x06

// Basic register read function
// Note: spi_transmit_16bit() name is misleading - actual SPI word size 
// depends on WLENGTH setting, but register data is always 16-bit
uint16_t ads131m03_read_reg(uint8_t address) {
    uint16_t command = (address << 7) | 0xA000;  // RREG command (101a aaaa a000 0000)
    uint16_t result = 0;
    
    // Assert CS low
    gpio_set_low(CS_PIN);
    
    // Send command
    spi_transmit_16bit(command);
    
    // Send NULL command to receive data
    result = spi_transmit_16bit(0x0000);
    
    // Deassert CS
    gpio_set_high(CS_PIN);
    
    return result;
}

// Basic register write function  
void ads131m03_write_reg(uint8_t address, uint16_t data) {
    uint16_t command = (address << 7) | 0x6000;  // WREG command (011a aaaa a000 0000)
    
    // Assert CS low
    gpio_set_low(CS_PIN);
    
    // Send command
    spi_transmit_16bit(command);
    
    // Send data
    spi_transmit_16bit(data);
    
    // Deassert CS
    gpio_set_high(CS_PIN);
}
```

### Step 3: Device Initialization

```c
bool ads131m03_init(void) {
    uint16_t device_id;
    
    // Wait for device startup (minimum 0.5ms)
    delay_ms(10);
    
    // Read device ID to verify communication
    device_id = ads131m03_read_reg(ADS131M03_REG_ID);
    
    // Check if device responds correctly (should be 23xxh)
    if ((device_id & 0xFF00) != 0x2300) {
        return false;  // Communication error
    }
    
    // Configure operating mode
    // WLENGTH = 01 (24-bit SPI words) - bits [9:8] 
    // This affects ALL SPI transactions, not just data acquisition
    // Use reset value 0510h with 24-bit word length already set
    ads131m03_write_reg(ADS131M03_REG_MODE, 0x0510);
    
    // Configure clock settings
    // OSR = 100 (4096 oversampling) - bits [4:2], PWR = 10 (high-res) - bits [1:0]
    // All channels enabled by default - bits [10:8] = 111b
    ads131m03_write_reg(ADS131M03_REG_CLOCK, 0x0712);  // 0000 0111 0001 0010
    
    // Configure channel gains (all channels gain = 1)
    ads131m03_write_reg(ADS131M03_REG_GAIN1, 0x0000);  // CH0=1, CH1=1, CH2=1
    
    // Channels are enabled by default in CLOCK register (reset = 080Eh)
    // No additional configuration needed for basic operation
    
    return true;
}
```

### Step 4: Data Acquisition

```c
// Structure to hold conversion results
typedef struct {
    int32_t channel0;
    int32_t channel1; 
    int32_t channel2;
    uint16_t status;
} ads131m03_data_t;

// Read conversion data
bool ads131m03_read_data(ads131m03_data_t *data) {
    uint16_t words[4];
    
    // Wait for DRDY to go low (new data available)
    if (!gpio_read(DRDY_PIN)) {
        return false;  // No new data
    }
    
    // Assert CS low
    gpio_set_low(CS_PIN);
    
    // Send NULL command to start data readout
    spi_transmit_16bit(0x0000);
    
    // Read status + 3 channels (4 words total)
    words[0] = spi_transmit_16bit(0x0000);  // Status
    words[1] = spi_transmit_16bit(0x0000);  // Channel 0
    words[2] = spi_transmit_16bit(0x0000);  // Channel 1  
    words[3] = spi_transmit_16bit(0x0000);  // Channel 2
    
    // Deassert CS
    gpio_set_high(CS_PIN);
    
    // Parse results
    data->status = words[0];
    
    // Convert 16-bit words to 24-bit signed values
    // Upper 8 bits contain channel data, lower 8 bits are extended sign
    data->channel0 = (int32_t)(words[1]) << 8;  // Sign extend
    data->channel0 = data->channel0 >> 8;       // Arithmetic shift
    
    data->channel1 = (int32_t)(words[2]) << 8;
    data->channel1 = data->channel1 >> 8;
    
    data->channel2 = (int32_t)(words[3]) << 8;
    data->channel2 = data->channel2 >> 8;
    
    return true;
}
```

## Basic Usage Example

```c
int main(void) {
    ads131m03_data_t adc_data;
    
    // Initialize hardware
    spi_init();
    gpio_init();
    clock_init();
    
    // Initialize ADS131M03-Q1
    if (!ads131m03_init()) {
        // Handle initialization error
        return -1;
    }
    
    // Main acquisition loop
    while (1) {
        // Check for new data
        if (ads131m03_read_data(&adc_data)) {
            // Process conversion results
            printf("CH0: %ld, CH1: %ld, CH2: %ld\n", 
                   adc_data.channel0,
                   adc_data.channel1, 
                   adc_data.channel2);
            
            // Check status for errors
            if (adc_data.status & 0x1000) {
                printf("CRC Error detected\n");
            }
        }
        
        // Other application tasks
        delay_ms(1);
    }
}
```

## Data Conversion and Scaling

### Converting ADC Codes to Voltage

```c
// Convert ADC code to voltage
float ads131m03_code_to_voltage(int32_t adc_code, uint8_t gain) {
    const float vref = 1.2f;        // Internal reference voltage
    const float full_scale = 8388607.0f;  // 2^23 - 1 for signed 24-bit
    
    float voltage = (float)adc_code * vref / full_scale;
    
    // Apply gain correction
    voltage = voltage / gain;
    
    return voltage;
}

// Convert differential voltage to current (for shunt measurement)
float voltage_to_current(float voltage, float shunt_resistance) {
    return voltage / shunt_resistance;
}
```

### Gain Settings

| Gain Code | Actual Gain | Input Range (±V) |
|-----------|-------------|------------------|
| 0 | 1 | 1.2 |
| 1 | 2 | 0.6 |
| 2 | 4 | 0.3 |
| 3 | 8 | 0.15 |
| 4 | 16 | 0.075 |
| 5 | 32 | 0.0375 |
| 6 | 64 | 0.01875 |
| 7 | 128 | 0.009375 |

## Common Issues and Troubleshooting

### Communication Issues
- **No response from device**: Check power supply, SPI connections, and clock
- **Wrong data**: Verify SPI mode (Mode 1) and bit order (MSB first)
- **Intermittent errors**: Check CS timing and signal integrity

### Data Quality Issues
- **Noisy readings**: Check power supply decoupling and PCB layout
- **Offset errors**: Use offset calibration registers
- **Gain errors**: Use gain calibration registers

### Timing Issues
- **Data rate problems**: Verify CLKIN frequency and OSR settings
- **DRDY not pulsing**: Check channel enable bits and MODE register

## Next Steps

### Advanced Configuration
- [Register Programming Guide](./register-programming.md) - Detailed register control
- [Calibration Procedures](./calibration-procedures.md) - Offset and gain calibration
- [SPI Interface Details](../interface/spi-interface.md) - Advanced communication features

### Application Examples
- [Current Measurement](../application/current-measurement.md) - BMS current sensing
- [Voltage Measurement](../application/voltage-measurement.md) - High-voltage monitoring  
- [Temperature Measurement](../application/temperature-measurement.md) - Thermistor interfacing

### Optimization
- [Performance Optimization](./performance-optimization.md) - Speed and accuracy improvements
- [Power Management](./power-management.md) - Low-power operation modes
- [PCB Layout Guidelines](../application/pcb-layout-guidelines.md) - Hardware optimization

## Related Documentation

- [Device Overview](../overview/device-overview.md) - Complete device description
- [Pin Configuration](../overview/pin-configuration.md) - Hardware connections
- [Electrical Specifications](../specifications/electrical-specifications.md) - Performance characteristics