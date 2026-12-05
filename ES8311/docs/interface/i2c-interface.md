# ES8311 I2C Control Interface

## Overview

The ES8311 uses a standard I2C-compatible serial interface for register configuration. An external microcontroller configures the device by writing to internal configuration registers.

## Bus Characteristics

- **Clock Frequency**: Up to 400 kbps (standard/fast mode)
- **Voltage Levels**: PVDD-referenced
- **Pins**: CCLK (clock), CDATA (data), CE (address select)

## Device Addressing

The 7-bit I2C chip address is `0011 00x` where `x` = CE pin state:

```
CE = 0 → Address = 0x18 (0011 000)
CE = 1 → Address = 0x19 (0011 001)
```

The first byte transmitted is the 7-bit address followed by the R/W bit.

## Data Transfer Protocol

### I2C Write Sequence

| Start | Chip Addr (7) + R/W=0 | ACK | Register Address | ACK | Data Byte | ACK | Stop |
|-------|----------------------|-----|------------------|-----|-----------|-----|------|
| S | 0011 00 CE | 0 | A | RAM[7:0] | A | DATA[7:0] | A | P |

1. Master sends START condition (CDATA high-to-low while CCLK high)
2. Master sends chip address + write bit (R/W=0)
3. Slave sends ACK (pulls CDATA low)
4. Master sends register address byte
5. Slave sends ACK
6. Master sends data byte
7. Slave sends ACK
8. Master sends STOP condition (CDATA low-to-high while CCLK high)

### I2C Read Sequence

Reading requires a combined transaction:

**Phase 1 — Set register address:**

| Start | Chip Addr + R/W=0 | ACK | Register Address | ACK | |
|-------|-------------------|-----|------------------|-----|---|
| S | 0011 00 CE | 0 | A | RAM[7:0] | A | |

**Phase 2 — Read data:**

| Start | Chip Addr + R/W=1 | ACK | Data Byte | NACK | Stop |
|-------|-------------------|-----|-----------|------|------|
| S | 0011 00 CE | 1 | A | DATA[7:0] | N | P |

1. Phase 1: Write register address (R/W=0)
2. Phase 2: Repeated START, write chip address with R/W=1
3. Slave sends data byte
4. Master sends NACK
5. Master sends STOP

## Timing Diagram

Standard I2C timing with the following characteristics (see [Timing Specifications](../specifications/timing-specifications.md)):
- CCLK high time: min 0.4 µs
- CCLK low time: min 1.3 µs
- CDATA setup to CCLK rising: min 100 ns
- CDATA hold from CCLK falling: max 900 ns
