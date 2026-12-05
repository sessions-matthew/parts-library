# ADS131M03-Q1 Pin Configuration and Functions

## Overview

The ADS131M03-Q1 is available in a 20-pin TSSOP (PW) package with a compact footprint optimized for automotive applications. This document provides detailed pin descriptions, electrical characteristics, and connection guidelines.

## Package Information

### Physical Characteristics
- **Package Type**: TSSOP (Thin Shrink Small Outline Package)
- **Pin Count**: 20 pins
- **Package Code**: PW
- **Body Size**: 6.50 mm × 4.40 mm (nominal)
- **Pin Pitch**: 0.65 mm
- **Package Height**: 1.2 mm maximum
- **Lead Frame**: Copper alloy with NiPdAu plating

### Package Drawing

```
              ADS131M03-Q1 (PW Package)
                   20-Pin TSSOP
                    (Top View)

    AVDD  1 ┌─────────────┐ 20  DVDD
    AGND  2 │             │ 19  DGND
   AIN0P  3 │             │ 18  CAP
   AIN0N  4 │             │ 17  CLKIN
   AIN1N  5 │ ADS131M03Q1 │ 16  DIN
   AIN1P  6 │             │ 15  DOUT
   AIN2P  7 │             │ 14  SCLK
   AIN2N  8 │             │ 13  DRDY
      NC  9 │             │ 12  CS
      NC 10 └─────────────┘ 11  SYNC/RESET
```

## Pin Descriptions

### Power Supply Pins

#### AVDD (Pin 1)
- **Type**: Analog Power Supply Input
- **Voltage Range**: 2.7V to 3.6V
- **Function**: Analog power supply for ADC cores and analog front-end
- **Decoupling**: Requires 10μF + 100nF capacitors to AGND
- **Current**: See electrical specifications for consumption details

#### AGND (Pin 2) 
- **Type**: Analog Ground
- **Function**: Analog ground reference for ADC and PGA circuits
- **Connection**: Connect to analog ground plane
- **Isolation**: Maintain separation from digital ground where possible

#### DVDD (Pin 20)
- **Type**: Digital Power Supply Input  
- **Voltage Range**: 2.7V to 3.6V
- **Function**: Digital power supply for SPI interface and digital logic
- **Decoupling**: Requires 10μF + 100nF capacitors to DGND
- **Note**: Can be connected to same supply as AVDD with proper filtering

#### DGND (Pin 19)
- **Type**: Digital Ground
- **Function**: Digital ground reference for SPI and control logic
- **Connection**: Connect to digital ground plane
- **Note**: Connect to AGND at single point near device

#### CAP (Pin 18)
- **Type**: Analog Output (LDO Regulator)
- **Function**: Internal LDO regulator output
- **External Component**: Connect 220nF capacitor to DGND
- **Voltage**: Internally regulated voltage (typically ~2.5V)
- **Load**: Do not connect external loads to this pin

### Analog Input Pins

#### Channel 0 Inputs
- **AIN0P (Pin 3)**: Channel 0 Positive Analog Input
- **AIN0N (Pin 4)**: Channel 0 Negative Analog Input

#### Channel 1 Inputs  
- **AIN1P (Pin 6)**: Channel 1 Positive Analog Input
- **AIN1N (Pin 5)**: Channel 1 Negative Analog Input

#### Channel 2 Inputs
- **AIN2P (Pin 7)**: Channel 2 Positive Analog Input
- **AIN2N (Pin 8)**: Channel 2 Negative Analog Input

#### Analog Input Characteristics
- **Type**: Fully differential inputs
- **Input Voltage Range**: Enhanced by negative charge pump
- **Input Impedance**: 
  - 330kΩ typical (gains 1, 2, 4)
  - ≥1MΩ typical (gains 8, 16, 32, 64, 128)
- **Input Bias Current**: See electrical specifications
- **ESD Protection**: Built-in ESD protection structures
- **Common-Mode Range**: Extends below ground level

### Digital Interface Pins

#### CLKIN (Pin 17)
- **Type**: Digital Input
- **Function**: Master clock input
- **Frequency Range**: DC to 8.192 MHz
- **Input Type**: CMOS compatible
- **Requirements**: Stable, low-jitter clock source
- **Connection**: Connect to crystal oscillator or clock generator
- **Unused**: Must be driven when device is powered

#### CS (Pin 12) - Chip Select
- **Type**: Digital Input
- **Function**: SPI chip select (active low)
- **Input Type**: CMOS compatible with internal pull-up
- **Timing**: Must be driven low to enable SPI communication
- **Idle State**: Keep high when not communicating
- **Multiple Devices**: Can share SPI bus with proper CS control

#### SCLK (Pin 14) - Serial Clock
- **Type**: Digital Input
- **Function**: SPI serial clock from host controller
- **Input Type**: CMOS compatible
- **Maximum Frequency**: CLKIN/4
- **Edge**: Data changes on falling edge, sampled on rising edge
- **Idle State**: Should be low when CS is high

#### DIN (Pin 16) - Data Input
- **Type**: Digital Input  
- **Function**: SPI data input (host to device)
- **Input Type**: CMOS compatible
- **Timing**: Setup and hold times relative to SCLK
- **Data Format**: MSB first, configurable word length
- **Unused**: Can be left unconnected when not used

#### DOUT (Pin 15) - Data Output
- **Type**: Digital Output
- **Function**: SPI data output (device to host)
- **Output Type**: CMOS compatible
- **Drive Strength**: 4mA typical
- **Tri-State**: High-impedance when CS is high
- **Timing**: Valid on SCLK rising edge
- **Load**: Can drive standard CMOS inputs

#### DRDY (Pin 13) - Data Ready
- **Type**: Digital Output  
- **Function**: Data ready indicator (active low)
- **Output Type**: CMOS compatible, open-drain option available
- **Timing**: Pulses low when new conversion data is available
- **Pulse Width**: Programmable pulse width
- **Multiple Devices**: Can be wire-OR'd in multi-device systems
- **Interrupt**: Can be used as interrupt source to host

#### SYNC/RESET (Pin 11)
- **Type**: Digital Input
- **Function**: Synchronization and reset control
- **Input Type**: CMOS compatible with internal pull-up
- **Reset Function**: Assert low to reset device
- **Sync Function**: Pulse low to synchronize conversions
- **Timing**: Minimum pulse width requirements apply
- **Unused**: Can be left unconnected (pulled high internally)

### No Connect Pins

#### NC (Pins 9, 10)
- **Type**: No Connection
- **Function**: Internal connections, not bonded to lead frame
- **Connection**: Leave unconnected
- **PCB Layout**: Can be used for routing if needed

## Electrical Characteristics

### Input/Output Levels
| Parameter | Min | Typ | Max | Unit | Conditions |
|-----------|-----|-----|-----|------|-----------|
| VIL (Input Low) | - | - | 0.3×DVDD | V | Digital inputs |
| VIH (Input High) | 0.7×DVDD | - | DVDD+0.3 | V | Digital inputs |
| VOL (Output Low) | - | - | 0.4 | V | IOL = 4mA |
| VOH (Output High) | DVDD-0.4 | - | - | V | IOH = -4mA |

### Power Supply Requirements
| Parameter | Min | Typ | Max | Unit |
|-----------|-----|-----|-----|------|
| AVDD | 2.7 | 3.0 | 3.6 | V |
| DVDD | 2.7 | 3.0 | 3.6 | V |
| IAVDD | - | 1.1 | 1.5 | mA |
| IDVDD | - | 0.1 | 0.2 | mA |

## Pin Connection Guidelines

### Power Supply Connections
```
AVDD ──┬── 10μF ──┬── 100nF ──┬── AGND
       │          │           │
       └── Device ─┤           │
                   │           │
DVDD ──┬── 10μF ──┤           │
       │          │           │
       └── Device ─┼── 100nF ──┼── DGND
                   │           │
CAP ───┴── 220nF ──┘           │
                               │
AGND ──────────────────────────┤
                               │
DGND ──────────────────────────┘
```

### Analog Input Connections

#### Current Measurement (Shunt Resistor)
```
Battery+ ──┬─ Rshunt ─┬── Battery-
           │          │
           ├── AINxP  │
           │          │
           └── AINxN ─┘
```

#### Voltage Measurement (Resistive Divider)
```
HV+ ──┬─ R1 ─┬─ R2 ─┬── HV-
      │      │     │
      │      ├─ AINxP
      │      │     │
      └──────┼─ AINxN
             │     │
             └─ R3 ─┘
```

#### Temperature Measurement (Thermistor)
```
Vref ──┬─ Rref ─┬── GND
       │        │
       ├── AINxP│
       │        │
       └─ Rth ──┤
               │
        ┌─ AINxN
        │      │
       GND ────┘
```

### Digital Interface Connections

#### SPI Interface
```
Host MCU                    ADS131M03-Q1
────────                   ──────────────
SPI_CS   ───────────────── CS
SPI_SCLK ───────────────── SCLK  
SPI_MOSI ───────────────── DIN
SPI_MISO ───────────────── DOUT
GPIO_INT ───────────────── DRDY
GPIO_SYNC ──────────────── SYNC/RESET
OSC_OUT ────────────────── CLKIN
```

#### Clock Generation
```
Crystal Oscillator:
        ┌─ CLKIN
XTAL ───┤
        └─ GND (via load capacitors)

Clock Generator IC:
CLK_OUT ─── CLKIN
```

## PCB Layout Recommendations

### Ground Plane Strategy
- **Separate Planes**: Use separate analog and digital ground planes
- **Connection Point**: Connect AGND and DGND at single point near device
- **Guard Rings**: Use guard rings around sensitive analog traces
- **Via Stitching**: Minimize ground plane splits with via stitching

### Power Supply Layout
- **Decoupling**: Place decoupling capacitors as close as possible to supply pins
- **Ferrite Beads**: Consider ferrite beads between AVDD and DVDD supplies
- **Power Planes**: Use dedicated power planes when possible
- **Filtering**: Add RC or LC filters for noisy supply environments

### Signal Routing
- **Differential Pairs**: Route analog input pairs as differential traces
- **Trace Lengths**: Match trace lengths for differential pairs
- **Isolation**: Maintain isolation between analog and digital signals
- **Clock Routing**: Route clock signals with proper impedance control

### Thermal Considerations
- **Thermal Vias**: Use thermal vias under package for heat dissipation
- **Component Placement**: Keep heat-generating components away from device
- **Airflow**: Consider airflow direction in thermal analysis
- **Temperature Gradients**: Minimize temperature gradients across inputs

## Implementation Examples

For complete connection examples and PCB layouts, see:
- [Typical Applications](../application/typical-applications.md) - Reference designs
- [PCB Layout Guidelines](../application/pcb-layout-guidelines.md) - Detailed layout recommendations
- [Configuration Examples](../implementation/configuration-examples.md) - Software setup

## Related Documentation

- [Electrical Specifications](../specifications/electrical-specifications.md) - Complete electrical characteristics
- [Timing Specifications](../specifications/timing-specifications.md) - SPI timing requirements  
- [Device Overview](./device-overview.md) - Architecture and functional description