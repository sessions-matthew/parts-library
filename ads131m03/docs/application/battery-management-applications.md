# Battery Management System Applications

## Overview

The ADS131M03-Q1 is specifically designed for automotive battery management systems (BMS), providing simultaneous measurement of current, voltage, and temperature with high accuracy and functional safety features. This document covers typical BMS applications and implementation approaches.

## BMS System Architecture

### Typical BMS Configuration
```
Battery Pack
┌─────────────────────────────────────────┐
│  Cell 1    Cell 2    Cell 3    Cell N  │
│  ┌────┐   ┌────┐   ┌────┐   ┌────┐     │
│  │3.7V│   │3.7V│   │3.7V│   │3.7V│     │
│  └─┬──┘   └─┬──┘   └─┬──┘   └─┬──┘     │
│    │       │       │       │         │
├────┼───────┼───────┼───────┼─────────┤
│    │       │       │       │         │
│  Current   Voltage   Temperature      │
│  Sensing   Sensing   Sensing          │
└─────┼───────┼───────┼─────────────────┘
      │       │       │
      │   ┌───▼───┐   │
      │   │ Volt  │   │
      │   │ Div   │   │
      │   └───┬───┘   │
      │       │       │
   ┌──▼───┐ ┌─▼─┐ ┌───▼───┐
   │Shunt │ │AIN│ │ Temp  │
   │      │ │1P │ │Sensor │
   └──┬───┘ │1N │ └───┬───┘
      │     └─┬─┘     │
      │       │       │
  ┌───▼───────▼───────▼───┐
  │    ADS131M03-Q1       │
  │  CH0    CH1    CH2    │
  └───────────┬───────────┘
              │
    ┌─────────▼─────────┐
    │   BMS Controller  │
    │   (Microcontroller)│
    └───────────────────┘
```

## Current Measurement

### Shunt Resistor Configuration

#### High-Side Current Sensing
```
Battery+ ──┬─── Rshunt ───┬─── Load
           │              │
           ├─ AIN0P       │
           │              │
           └─ AIN0N ──────┘
```

#### Low-Side Current Sensing  
```
Battery+ ─────────────────┬─── Load
                          │
Load ─────────────────────┘
           │
           ├─ Rshunt ─┬─── Battery-
           │          │
           ├─ AIN0P   │
           │          │
           └─ AIN0N ──┘
```

#### Bidirectional Current Measurement
```
Battery+ ──┬─── Rshunt ───┬─── Charge/Discharge
           │              │     Circuit
           ├─ AIN0P       │
           │              │
           └─ AIN0N ──────┘

Positive Current: Discharge (conventional)
Negative Current: Charge (into battery)
```

### Shunt Resistor Selection

#### Automotive Applications
| Parameter | Typical Value | Considerations |
|-----------|---------------|----------------|
| **Resistance** | 0.1mΩ to 1mΩ | Balance sensitivity vs. power loss |
| **Power Rating** | 1W to 10W | Handle peak current without damage |
| **TCR** | < 100 ppm/°C | Minimize temperature drift |
| **Inductance** | < 10 nH | Reduce high-frequency effects |
| **Material** | Manganin, Zeranin | Low TCR, stable characteristics |

#### Example Calculation
```c
// Current measurement calculation
float calculate_current(int32_t adc_code, float shunt_ohms, uint8_t gain) {
    const float vref = 1.2f;                    // Internal reference
    const float full_scale = 8388607.0f;        // 2^23 - 1
    
    // Convert ADC code to differential voltage
    float voltage = ((float)adc_code * vref) / (full_scale * gain);
    
    // Apply Ohm's law: I = V / R
    float current = voltage / shunt_ohms;
    
    return current;  // Amperes
}

// Example: 1mΩ shunt, gain=64, 1000A full scale
// Full scale voltage: 1000A × 0.001Ω = 1V
// Required gain: 1.2V / 1V = 1.2 (use gain=1)
// Resolution: 1000A / 8388607 = 119 µA/LSB
```

### Current Sensing Implementation

```c
// Current channel configuration
void configure_current_channel(void) {
    // Configure channel 0 for current measurement
    // Gain = 64 for high sensitivity (±18.75mV full scale)
    uint16_t gain1 = ads131m03_read_reg(ADS131M03_REG_GAIN1);
    gain1 &= 0xFFF8;  // Clear CH0 gain bits [2:0]
    gain1 |= 0x0006;  // CH0 gain = 64 (110b)
    ads131m03_write_reg(ADS131M03_REG_GAIN1, gain1);
    
    // Enable channel 0 (if not already enabled)
    uint16_t clock_reg = ads131m03_read_reg(ADS131M03_REG_CLOCK);
    clock_reg |= 0x0100;  // CH0_EN (bit 8)
    ads131m03_write_reg(ADS131M03_REG_CLOCK, clock_reg);
    
    // Configure for 24-bit SPI word length (affects all transactions)
    ads131m03_write_reg(ADS131M03_REG_MODE, 0x0510);
}

// Current measurement with calibration
float measure_current_calibrated(void) {
    ads131m03_data_t data;
    
    if (ads131m03_read_data(&data)) {
        // Apply offset calibration (stored in EEPROM/Flash)
        int32_t calibrated_code = data.channel0 - current_offset_cal;
        
        // Convert to current
        float current = calculate_current(calibrated_code, SHUNT_RESISTANCE, 64);
        
        // Apply gain calibration
        current = current * current_gain_cal;
        
        return current;
    }
    
    return 0.0f;  // Error case
}
```

## Voltage Measurement

### High-Voltage Battery Pack Monitoring

#### Resistive Divider Configuration
```
HV+ (400V) ──┬─── R1 (1MΩ) ───┬─── AIN1P
             │                 │
             │                 ├─── R2 (3.9kΩ) ───┬─── AIN1N  
             │                 │                   │
             └─────────────────┴─── R3 (1kΩ) ─────┴─── HV-
```

#### Voltage Divider Design
```c
// Voltage divider calculation
float calculate_hv_voltage(int32_t adc_code, uint8_t gain) {
    const float vref = 1.2f;
    const float full_scale = 8388607.0f;
    
    // Voltage divider ratio: (R2 + R3) / (R1 + R2 + R3)
    const float divider_ratio = (3900.0f + 1000.0f) / (1000000.0f + 3900.0f + 1000.0f);
    
    // Convert ADC code to differential voltage
    float measured_voltage = ((float)adc_code * vref) / (full_scale * gain);
    
    // Scale back to actual high voltage
    float actual_voltage = measured_voltage / divider_ratio;
    
    return actual_voltage;
}

// Example for 400V battery pack:
// Divider output: 400V × (4.9kΩ / 1.0049MΩ) = 1.95V
// With gain=2: ADC input = 0.975V (within ±1.2V range)
```

### Individual Cell Voltage Monitoring

#### Differential Cell Measurement
```c
// Configure for individual cell monitoring
void configure_cell_voltage_channel(void) {
    // Configure channel 1 for voltage measurement
    // Gain = 1 for maximum input range (±1.2V)
    uint16_t gain1 = ads131m03_read_reg(ADS131M03_REG_GAIN1);
    gain1 &= 0xFF8F;  // Clear CH1 gain bits [6:4]
    gain1 |= 0x0000;  // CH1 gain = 1 (000b)
    ads131m03_write_reg(ADS131M03_REG_GAIN1, gain1);
    
    // Enable channel 1 (if not already enabled)
    uint16_t clock_reg = ads131m03_read_reg(ADS131M03_REG_CLOCK);
    clock_reg |= 0x0200;  // CH1_EN (bit 9)
    ads131m03_write_reg(ADS131M03_REG_CLOCK, clock_reg);
}

// Multi-cell voltage measurement with multiplexing
float measure_cell_voltage(uint8_t cell_number) {
    // Switch analog multiplexer to select cell
    select_cell_mux(cell_number);
    
    // Wait for settling time
    delay_ms(1);
    
    // Read ADC data
    ads131m03_data_t data;
    if (ads131m03_read_data(&data)) {
        return calculate_cell_voltage(data.channel1, 1);
    }
    
    return 0.0f;
}
```

## Temperature Measurement

### Thermistor Interface

#### NTC Thermistor Configuration
```
Vref (1.2V) ──┬─── R_ref (10kΩ) ───┬─── AIN2P
              │                     │
              │                     ├─── NTC ───┬─── AIN2N
              │                     │           │
              └─────────────────────┴───────────┴─── GND
```

#### Temperature Calculation
```c
// NTC thermistor temperature calculation  
float calculate_temperature_ntc(int32_t adc_code, uint8_t gain) {
    const float vref = 1.2f;
    const float full_scale = 8388607.0f;
    const float r_ref = 10000.0f;  // Reference resistor
    
    // Convert ADC code to voltage
    float v_measured = ((float)adc_code * vref) / (full_scale * gain);
    
    // Calculate thermistor resistance
    float r_ntc = r_ref * v_measured / (vref - v_measured);
    
    // Steinhart-Hart equation coefficients for specific thermistor
    const float A = 1.129148e-3f;
    const float B = 2.34125e-4f;
    const float C = 8.76741e-8f;
    
    // Calculate temperature in Kelvin
    float ln_r = logf(r_ntc);
    float temp_k = 1.0f / (A + B * ln_r + C * ln_r * ln_r * ln_r);
    
    // Convert to Celsius
    float temp_c = temp_k - 273.15f;
    
    return temp_c;
}

// Temperature monitoring configuration
void configure_temperature_channel(void) {
    // Configure channel 2 for temperature measurement
    // Gain = 4 for better resolution with thermistor
    uint16_t gain1 = ads131m03_read_reg(ADS131M03_REG_GAIN1);
    gain1 &= 0xF8FF;  // Clear CH2 gain bits [10:8]
    gain1 |= 0x0200;  // CH2 gain = 4 (010b shifted to position [10:8])
    ads131m03_write_reg(ADS131M03_REG_GAIN1, gain1);
    
    // Enable channel 2 (if not already enabled)
    uint16_t clock_reg = ads131m03_read_reg(ADS131M03_REG_CLOCK);
    clock_reg |= 0x0400;  // CH2_EN (bit 10)
    ads131m03_write_reg(ADS131M03_REG_CLOCK, clock_reg);
}
```

## Integrated BMS Application

### Complete BMS Data Acquisition

```c
// BMS data structure
typedef struct {
    float pack_current;      // Amperes
    float pack_voltage;      // Volts
    float temperature;       // Celsius  
    uint32_t timestamp;      // ms
    bool data_valid;
} bms_measurement_t;

// Simultaneous measurement function
bool bms_acquire_data(bms_measurement_t *measurement) {
    ads131m03_data_t raw_data;
    
    // Wait for new data from all channels
    if (!ads131m03_read_data(&raw_data)) {
        measurement->data_valid = false;
        return false;
    }
    
    // Check for errors
    if (raw_data.status & 0x1000) {  // CRC error
        measurement->data_valid = false;
        return false;
    }
    
    // Convert raw ADC codes to physical units
    measurement->pack_current = calculate_current(raw_data.channel0, 
                                                SHUNT_RESISTANCE, 64);
    measurement->pack_voltage = calculate_hv_voltage(raw_data.channel1, 1);
    measurement->temperature = calculate_temperature_ntc(raw_data.channel2, 4);
    
    measurement->timestamp = get_system_time_ms();
    measurement->data_valid = true;
    
    return true;
}

// BMS monitoring loop
void bms_monitoring_task(void) {
    bms_measurement_t measurement;
    static uint32_t last_measurement = 0;
    
    // Acquire data at 1kHz rate
    if ((get_system_time_ms() - last_measurement) >= 1) {
        if (bms_acquire_data(&measurement)) {
            // Process measurements
            update_state_of_charge(measurement.pack_current);
            check_voltage_limits(measurement.pack_voltage);
            check_temperature_limits(measurement.temperature);
            
            // Log data for diagnostics
            log_bms_data(&measurement);
            
            // Update display/communication
            update_bms_status(&measurement);
            
            last_measurement = measurement.timestamp;
        }
    }
}
```

### Safety Monitoring

```c
// BMS safety limits
typedef struct {
    float max_charge_current;     // A
    float max_discharge_current;  // A  
    float min_voltage;           // V
    float max_voltage;           // V
    float min_temperature;       // °C
    float max_temperature;       // °C
} bms_limits_t;

// Safety monitoring function
typedef enum {
    BMS_STATUS_NORMAL,
    BMS_STATUS_WARNING, 
    BMS_STATUS_FAULT,
    BMS_STATUS_EMERGENCY
} bms_status_t;

bms_status_t check_bms_safety(bms_measurement_t *measurement, 
                             bms_limits_t *limits) {
    bms_status_t status = BMS_STATUS_NORMAL;
    
    // Current limits
    if (measurement->pack_current > limits->max_discharge_current) {
        log_error("Discharge overcurrent: %.2fA", measurement->pack_current);
        status = BMS_STATUS_FAULT;
    }
    
    if (measurement->pack_current < -limits->max_charge_current) {
        log_error("Charge overcurrent: %.2fA", -measurement->pack_current);
        status = BMS_STATUS_FAULT;
    }
    
    // Voltage limits  
    if (measurement->pack_voltage > limits->max_voltage) {
        log_error("Overvoltage: %.2fV", measurement->pack_voltage);
        status = BMS_STATUS_FAULT;
    }
    
    if (measurement->pack_voltage < limits->min_voltage) {
        log_error("Undervoltage: %.2fV", measurement->pack_voltage);
        status = BMS_STATUS_FAULT;
    }
    
    // Temperature limits
    if (measurement->temperature > limits->max_temperature) {
        log_error("Overtemperature: %.1f°C", measurement->temperature);
        status = BMS_STATUS_FAULT;
    }
    
    if (measurement->temperature < limits->min_temperature) {
        log_error("Undertemperature: %.1f°C", measurement->temperature);
        status = BMS_STATUS_WARNING;
    }
    
    return status;
}
```

## Calibration and Accuracy

### System Calibration Procedure

```c
// BMS calibration data structure
typedef struct {
    // Current channel calibration
    int32_t current_offset;      // ADC codes
    float current_gain_error;    // Ratio (1.0 = no error)
    
    // Voltage channel calibration  
    int32_t voltage_offset;      // ADC codes
    float voltage_gain_error;    // Ratio
    
    // Temperature channel calibration
    float temp_offset;           // °C
    float temp_gain_error;       // Ratio
    
    bool calibration_valid;
} bms_calibration_t;

// Factory calibration procedure
bool bms_factory_calibration(bms_calibration_t *cal_data) {
    ads131m03_data_t data;
    
    // Step 1: Zero current calibration (no current flowing)
    printf("Connect zero current condition...\n");
    delay_ms(5000);  // Wait for user setup
    
    // Measure offset
    int32_t current_sum = 0;
    for (int i = 0; i < 100; i++) {
        ads131m03_read_data(&data);
        current_sum += data.channel0;
        delay_ms(10);
    }
    cal_data->current_offset = current_sum / 100;
    
    // Step 2: Known current calibration
    printf("Apply 100A reference current...\n");
    delay_ms(5000);
    
    current_sum = 0;
    for (int i = 0; i < 100; i++) {
        ads131m03_read_data(&data);
        current_sum += (data.channel0 - cal_data->current_offset);
        delay_ms(10);
    }
    
    // Calculate gain error
    float measured_current = calculate_current(current_sum / 100, 
                                             SHUNT_RESISTANCE, 64);
    cal_data->current_gain_error = 100.0f / measured_current;
    
    // Step 3: Voltage calibration (similar process)
    // Step 4: Temperature calibration (similar process)
    
    cal_data->calibration_valid = true;
    
    // Store calibration in non-volatile memory
    store_calibration_data(cal_data);
    
    return true;
}
```

## Functional Safety Features

### Diagnostic Monitoring

```c
// BMS diagnostic monitoring
typedef struct {
    uint32_t crc_error_count;
    uint32_t communication_errors;
    uint32_t range_check_failures;
    uint32_t plausibility_failures;
    bool adc_health_ok;
} bms_diagnostics_t;

// Diagnostic check function
void bms_run_diagnostics(bms_diagnostics_t *diag) {
    ads131m03_data_t data;
    
    // Check ADC communication
    uint16_t device_id = ads131m03_read_reg(ADS131M03_REG_ID);
    if ((device_id & 0xFF00) != 0x2300) {
        diag->communication_errors++;
        diag->adc_health_ok = false;
    }
    
    // Monitor CRC errors
    if (ads131m03_read_data(&data)) {
        if (data.status & 0x1000) {
            diag->crc_error_count++;
        }
    }
    
    // Range check - verify measurements are within possible limits
    if (fabsf(last_current) > 2000.0f) {  // Impossible current
        diag->range_check_failures++;
    }
    
    // Plausibility check - verify rate of change is reasonable
    float current_rate = fabsf(current - last_current) / sample_time;
    if (current_rate > 10000.0f) {  // Impossible rate of change
        diag->plausibility_failures++;
    }
}
```

## Performance Optimization

### High-Speed Data Acquisition

```c
// DMA-based data acquisition for high throughput
void setup_high_speed_bms_acquisition(void) {
    // Configure ADS131M03 for continuous conversion
    ads131m03_write_reg(ADS131M03_REG_MODE, 0x0510);  // 24-bit SPI words
    
    // Configure DMA for SPI
    setup_spi_dma_circular_buffer();
    
    // Enable DRDY interrupt for triggering DMA
    setup_drdy_interrupt();
    
    // Start continuous acquisition
    start_continuous_conversion();
}

// Real-time processing with minimal latency
void drdy_interrupt_handler(void) {
    // Trigger DMA transfer immediately
    trigger_spi_dma_transfer();
    
    // Set flag for main loop processing
    new_data_available = true;
}
```

## Related Documentation

- [Quick Start Guide](../implementation/quick-start-guide.md) - Basic device setup
- [Calibration Procedures](../implementation/calibration-procedures.md) - Detailed calibration methods
- [Electrical Specifications](../specifications/electrical-specifications.md) - Performance characteristics
- [PCB Layout Guidelines](./pcb-layout-guidelines.md) - Hardware design recommendations