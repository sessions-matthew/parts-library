## 12.2 General Connectivity Peripherals

This section describes the general connectivity peripherals in the device.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.2.1 General-Purpose Interface (GPIO)

This chapter describes the General-Purpose Input/Output (GPIO) for the device.

## 12.2.1.1 GPIO Overview

The General-Purpose Input/Output (GPIO) peripheral provides dedicated general-purpose pins that can be configured as either inputs or outputs. When configured as an output, the user can write to an internal register to control the state driven on the output pin. When configured as an input, user can obtain the state of the input by reading the state of an internal register.

In addition, the GPIO peripheral can produce host CPU interrupts and DMA synchronization events in different interrupt/event generation modes.

The device has one or more instances of GPIO modules. The GPIO pins are grouped into banks (16 pins per bank and 9 banks per module), which means that each GPIO module provides up to 144 dedicated general-purpose pins with input and output capabilities; thus, the general-purpose interface supports up to 432 (3 instances × (9 banks × 16 pins)) pins. Not all GPIO pins are pinned out. See General Purpose Input/Output (GPIO) in the Module Integration section for more information.

Figure 12-35 presents the GPIO modules overview.

<!-- image -->

Figure 12-35. GPIO Modules Overview

- A. (1): x represents a valid instance of GPIO in a domain.
- B. (2): n represents the maximum number of GPIO signals -1.
- C. (3): CBASS0 represents the connectivity in the domain of the IP.
- D. (4): Some GPIO signals may be uni-directional. Consult the device datasheet for specifics.

## 12.2.1.1.1 GPIO Features

Each channel in the GPIO modules has the following features:

- Supports 9 banks of 16 GPIO signals
- Supports up to 9 banks of interrupt capable GPIOs
- Interrupts:
- -Can enable interrupts for each bank of 16 GPIO signals
- -Interrupts can be triggered by rising and/or falling edge, specified for each interrupt capable GPIO signal

- Set/clear functionality:
- -Firmware writes 1 to corresponding bit position(s) to set or to clear GPIO signal(s). This allows multiple firmware processes to toggle GPIO output signals without critical section protection (disable interrupts, program GPIO, re-enable interrupts, to prevent context switching to another process during GPIO programming).
- Separate Input/Output registers:
- -If preferred by firmware, some GPIO output signals can be toggled by direct write to the output register(s) in addition to set/clear.
- -Output register, when read in, reflects output drive status. This, in addition to the input register reflecting pin status, allows wired logic be implemented.

## 12.2.1.1.2 Unsupported Features

## OSPI Not Supported Features

See the Module Integration section for information about unsupported features

## Note

Some features may not be available. See Module Integration for more information.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.2.1.2 GPIO Environment

This section describes the GPIO external connections (environment).

The general-purpose interface combines three GPIO modules for a flexible, user-programmable, generalpurpose input/output (I/O) controller. The general-purpose interface implements functions that are not implemented with the dedicated controllers in the device and require simple input and/or output softwarecontrolled signals. The GPIO allows a variety of custom connections and expands the I/O capabilities of the system to the real world.

The general-purpose interface can physically connect the device to a keyboard matrix and peripheral integrated circuits (ICs).

Figure 12-36 shows a typical application using the general-purpose interface.

## 12.2.1.2.1 GPIO Interface Signals

Figure 12-36 shows all of the GPIO interface signals.

<!-- image -->

## Note

i represents a GPIO instance. See the device datasheet for available domains and GPIO instances.

## Note

See Module Integration section for signal specifics in GPIO.

## Figure 12-36. GPIO Interface Signals and Typical Application

## Note

For more information about device level signals (pull-up/down resistors, buffer type, multiplexing and others), see tables Pin Attributes and Pin Multiplexing in the device-specific Datasheet.

## 12.2.1.3 Integration

See the Module Integration section for information about clocks, resets and hardware requests.

## 12.2.1.4 GPIO Functional Description

## 12.2.1.4.1 GPIO Block Diagram

Figure 12-37 shows the general-purpose interface block diagram.

<!-- image -->

gpio\_005

- A. Some of the GPj pins are muxed with other device signals. For details, see the device-specific Datasheet.
- B. All GPINTj can be used as host CPU interrupts and synchronization events to the DMA.
- C. The RIS\_TRIG and FAL\_TRIG registers are internal to the GPIO module and are not visible to the host CPU.

Figure 12-37. GPIO Block Diagram

## 12.2.1.4.2 GPIO Function

Each GPIO pin (GPj) can be independently configured as either an input or an output using the GPIO direction registers. The GPIO direction register (DIR) specifies the direction of each GPIO signal. Logic 0 indicates the GPIO pin is configured as output, and logic 1 indicates input.

When configured as output, writing a 0x1 to a bit in the set data register drives the corresponding GPj to a logic-high state. Writing a 0x1 to a bit in the clear data register drives the corresponding GPj to a logic-low state. The output state of each GPj can also be directly controlled by writing to the output data register.

For example, to set GP8 to a logic-high state, the software can perform one of the following:

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

- Write 100h to the GPIO0\_SET\_DATA01 register.
- Write 0h to the GPIO\_DIR01 register to configure as output pin.
- Read in GPIO\_OUT\_DATA01 register, change bit 8 to 0x1, and write the new value back to GPIO\_OUT\_DATA01.

To set GP8 to a logic-low state, the software can perform one of the following:

- Write 100h to the GPIO\_CLR\_DATA01 register.
- Write 0h to the GPIO\_DIR01 register to configure as output pin.
- Read in GPIO\_OUT\_DATA01 register, change bit 8 to 0x0, and write the new value back to GPIO\_OUT\_DATA01.

Note that writing a 0x0 to bits in the set data and clear data registers does not affect the GPIO pin state.

Also, for GPIO pins configured as input, writing to the set data, clear data, or output data registers does not affect the pin state.

For a GPIO pin configured as input, reading the input data register (IN\_DATA) will return the pin state. Reading the SET\_DATA register or the CLR\_DATA data register will return the value in OUT\_DATA, not the actual pin state. The pin state is available by reading the input data register. Note that when the direction is configured as input, the output state is determined by software's programming set/clear/output registers, and may not agree with the pin state, which is driven by an external device.

## 12.2.1.4.3 Interrupt and Event Generation

Each GPIO pin (GPj) can be configured to generate a host CPU interrupt (GPINTj) or a synchronization event to the DMA (GPINTj). Configuration is on per-bank basis. Each bit of the BINT\_EN parameter dictates YES/NO option for each bank. Bit 0 controls bank 0, bit 1 controls bank 1, and so on.

The interrupt and DMA event can be generated on the rising-edge, falling-edge, or on both edges of the GPIO signal. The edge detection logic is synchronized to the GPIO peripheral clock.

The direction of the GPIO pin does not need to be input when using the pin to generate the interrupt or DMA event. When the GPIO pin is configured as input, transitions on the pin trigger interrupts or DMA events. When the GPIO pin is configured as output, software can toggle the GPIO output register to change the pin state and in turn trigger the interrupt or DMA event.

Note that the direction of the pin need not be input for interrupt generation to work. When the GPINT pin is configured as input, transitions on the pin trigger interrupts. When the GPINT pin is configured as output, firmware can toggle the GPIO output register to change the pin state, and in turn trigger interrupts.

Each interrupt output of GPINT signal are available at the module boundary. Each group of 16 GPINT signals also has their masked interrupt outputs ORed together to generate a per bank interrupt, available at the module boundary. The idea is to either connect individual interrupts or per bank interrupts to the system interrupt controller.

## 12.2.1.4.3.1 Interrupt Enable (per Bank)

The GPIO\_BINTEN register provides interrupt enable/disable feature for each bank of 16 GPINT signals.

## 12.2.1.4.3.2 Trigger Configuration (per Bit)

Two internal registers, RIS\_TRIG and FAL\_TRIG, specify which edge of the GPj signal generates an interrupt or DMA event. Each bit in these two registers corresponds to a GPj pin. Table 12-35 describes the host CPU interrupt and DMA event generation of GPj pin based on the bit settings of the RIS\_TRIG and FAL\_TRIG registers.

<!-- image -->

## Table 12-35. GPIO Interrupt and DMA Event Configuration Options

|   Clarifying configuration of GPIO interrupt generation RIS_TRIG Bit n |   FAL_TRIG Bit n | Host CPU Interrupt and DMA Event Generation                                               |
|------------------------------------------------------------------------|------------------|-------------------------------------------------------------------------------------------|
|                                                                      0 |                0 | GPINTj interrupt and DMA event is disabled                                                |
|                                                                      0 |                1 | GPINTj interrupt and DMA event is triggered on falling edge of GPj signal                 |
|                                                                      1 |                0 | GPINTj interrupt and DMA event is triggered on rising edge of GPj signal                  |
|                                                                      1 |                1 | GPINTj interrupt and DMA event is triggered on both rising and falling edge of GPj signal |

The RIS\_TRIG and FAL\_TRIG registers are not directly accessible or visible to the host CPU. These registers are accessed indirectly through four registers: SET\_RIS\_TRIG, CLR\_RIS\_TRIG, SET\_FAL\_TRIG, and CLR\_FAL\_TRIG. Writing 1 to a bit on the SET\_RIS\_TRIG register sets the corresponding bit on the RIS\_TRIG register. Writing 1 to a bit of the CLR\_RIS\_TRIG register clears the corresponding bit on the RIS\_TRIG register. Writing to the SET\_FAL\_TRIG and CLR\_FAL\_TRIG registers works the same way on the FAL\_TRIG register.

Reading the SET\_RIS\_TRIG or CLR\_RIS\_TRIG register returns the value of the RIS\_TRIG register. Reading from the SET\_FAL\_TRIG and CLR\_FAL\_TRIG register returns the value of the FAL\_TRIG register.

To use the GPIO pins as sources for host CPU interrupts and DMA events, the associated bank interrupt enable register bit in GPIO\_BINTEN must also be set to 1. For example, to enable GPIO0\_19 (which is in bank 1), GPIO\_BINTEN[1] = 1 should be set to enable interrupts for bank 1.

## 12.2.1.4.3.3 Interrupt Status and Clear (per Bit)

The INTSTAT registers provide interrupt status upon reading, and interrupt clear feature upon writing 1 to the corresponding bit position(s). Upon receiving an interrupt, the ISR can examine the interrupt status and clear the processed interrupts.

## Note

The GPIO module generates an interrupt pulse on the individual GPINT interrupt in response to each occurrence of the specified edge condition. Therefore, for GPINT signals having their interrupts routed directly to the interrupt controller, it is not necessary to clear the status bits in this module. The interrupt status and clear register is a facility for the per-bank interrupt connection.

## 12.2.1.4.4 GPIO Interrupt Connectivity

Because this device muxes GPIO signals with other functional signals, the availability of any particular GPIO and hence the usability of its associated interrupt will change based on the use case pin muxing. The large number of possible GPIO interrupt sources makes it impractical to route all interrupt events to each processing element. Since most applications do not typically require a large number of GPIO interrupts, the interrupt uncertainty is resolved by mapping all GPIO interrupts to a series of event muxes implemented using Interrupt Router (IntRouter) modules. These muxes allow any one of the available GPIO interrupts to be selected and passed on as an event to the various processor interrupt controllers and DMA controllers. Event selection is controlled through associated registers within each IntRouter.

The GPIO bank interrupts already represent a consolidation of the 16 GPIO interrupts associated with each bank and are routed directly to various interrupt controllers rather than through the GPIO IntRouters.

One of the GPIO pins has a potential use case as an Arm reset input and should therefore be routed as highest priority interrupt in the GIC and mapped to nFIQ in software.

Figure 12-38 shows the GPIO Interrupt Routers connectivity. Refer to Interrupt Routers , for more details on the GPIO Interrupt Routers connectivity.

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

- A. (1): x represents a valid instance of GPIO in a domain.

Figure 12-38. GPIO Interrupt Router Connectivity

## 12.2.1.4.5 Emulation Halt Operation

The GPIO peripheral is not affected by emulation halts.

## 12.2.1.5 GPIO Programming Guide

12.2.1.5.1 GPIO Low-Level Programming Models

12.2.1.5.1.1 Global Initialization

## 12.2.1.5.1.1.1 Surrounding Modules Global Initialization

This section identifies the requirements for initializing the surrounding modules when the general-purpose interface module is to be used for the first time after a device reset. This initialization of surrounding modules is based on the environment and integration of the general-purpose interface. For more information, see GPIO Environment and Module Integration .

## Table 12-36. Global Initialization of Surrounding Modules

| Surrounding Modules   | Comments                                                                                                                                                    |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| LPSC0                 | Module reset must be enabled. For more information about the module configuration, see Reset .                                                              |
| PLLCTRL0              | Interface and functional clocks must be enabled. For more information about the module configuration, see Clocking .                                        |
| MCU_PLLCTRL0          | Interface and functional clocks must be enabled. For more information about the module configuration, see Clocking .                                        |
| GPIOMUX_INTRTR0       | Device INTCs must be configured to enable the interrupt request generation. For information about enabling GPIOMUX_INTRTR0 interrupts, see Interrupts .     |
| MCU_GPIOMUX_INTRTR0   | Device INTCs must be configured to enable the interrupt request generation. For information about enabling MCU_GPIOMUX_INTRTR0 interrupts, see Interrupts . |
| Interconnects         | For information about the MCU_CBASS0, and CBASS0 interconnects configuration, see System Interconnect .                                                     |

## 12.2.1.5.1.1.2 GPIO Module Global Initialization

This procedure initializes the general-purpose Interface module after a power-on reset (POR) or software reset.

## Table 12-37. GPIO Global Initialization

| Step                                                                 | Register/Bit Field/Programming Model   | Value   |
|----------------------------------------------------------------------|----------------------------------------|---------|
| Configure GPIO channels as input or output of the corresponding bank | DIR                                    | -h      |
| Interrupt requests configuration                                     |                                        |         |
| Configure detection events                                           | SET_RIS_TRIG and/or SET_FAL_TRIG       | -h      |
| Clear interrupt status                                               | INTSTAT                                | FFFFh   |
| Enable interrupts for desired banks [0:8]                            | GPIO_BINTEN[8-0]                       | -h      |

## 12.2.1.5.1.2 GPIO Operational Modes Configuration

## 12.2.1.5.1.2.1 GPIO Read Input Register

## Table 12-38. GPIO Read Input Register

| Step                                            | Register/Bit Field/Programming Model   | Value      |
|-------------------------------------------------|----------------------------------------|------------|
| Read interrupt status of the corresponding bank | INTSTAT                                | -h         |
| Read input register value                       | IN_DATA                                | -h         |
| Clear interrupt status                          | INTSTAT                                | FFFF FFFFh |

## 12.2.1.5.1.2.2 GPIO Set Bit Function

| Step                                                 | Register/Bit Field/Programming Model   | Value   |
|------------------------------------------------------|----------------------------------------|---------|
| Write 1h to set desired bit(s) in SET_DATA register. | SET_DATA                               | -h      |

## Table 12-39. GPIO Set Bit Function

<!-- image -->

<!-- image -->

## 12.2.1.5.1.2.3 GPIO Clear Bit Function

## Table 12-40. GPIO Clear Bit Function

| Step                                                   | Register/Bit Field/Programming Model   | Value   |
|--------------------------------------------------------|----------------------------------------|---------|
| Write 1h to clear desired bit(s) in CLR_DATA register. | CLR_DATA                               | -h      |

## 12.2.2 Inter-Integrated Circuit (I2C) Interface

This section describes the Inter-Integrated Circuit (I2C) module in the device.

## 12.2.2.1 I2C Overview

The device contains multicontroller Inter-Integrated Circuit (I2C) controllers each of which provides an interface between a local host (LH), such as an Arm and any I 2 C-bus-compatible device that connects via the I 2 C serial bus. External components attached to the I 2 C bus can serially transmit and receive up to 8 bits of data to and from the LH device through the 2-wire I 2 C interface.

Each multicontroller I 2 C module can be configured to act like a target or controller I 2 C-compatible device.

I 2 C instances may be implemented with dedicated, I 2 C compliant, open-drain I/O buffers, or with standard LVCMOS I/O buffers. The I 2 C instances associated with open-drain I/O buffers can support Hs-mode (up to 3.4 Mbps when the I/O buffers are operating at 1.8 V but limited to 400 kbps when the I/O buffers are operating at 3.3 V).

The I 2 C instances associated with standard LVCMOS I/O buffers can support Fast-mode (up to 400 kbps). The LVCMOS I/O buffers being used on these ports are connected such they emulate open-drain outputs. This emulation is achieved by forcing a constant low output and disabling the output buffer to enter the Hi-Z state.

Refer to the device specific datasheet for details on which instances support which buffer type.

For the specific I/O timing characteristics of the different I 2 C instances, see the device-specific Datasheet.

I2C Modules Overview shows the I2C modules overview.

<!-- image -->

Figure 12-39. I2C Module Overview

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Note

(1): i = 0 to (number of instances - 1) in the Domain

## Note

(2): If MCU Domain is applicable, MCU\_I2C instances are connected to MCU\_CBASS

## 12.2.2.1.1 I2C Features

Each multicontroller I2C module has the following features:

- Compliant with Philips I 2 C-bus specification version 2.1
- Supports a standard mode (up to 100 Kbps) and fast mode (up to 400 Kbps)
- Supports HS mode (up to 3.4 Mbps) only for instances with true open drain buffer and in 1.8 V mode
- 7-bit and 10-bit device addressing modes
- General call
- Start/Restart/Stop
- Multicontroller transmitter/target receiver mode
- Multicontroller receiver/target transmitter mode
- Combined controller transmit/receive and receive/transmit mode
- Built-in FIFO for buffered read
- Module enable/disable capability
- Programmable multitarget channel (responds to four separate addresses)
- Programmable clock generation
- 8-bit-wide data access
- Low power consumption
- Support Auto Idle mechanism
- Support Idle Request/Idle Acknowledge handshake mechanism
- Support for asynchronous wakeup mechanism
- Wide interrupt capability

## 12.2.2.1.2 Integration

See the Module Integration section for information about clocks, resets and hardware requests.

12.2.2.1.3 Unsupported Features

## OSPI Not Supported Features

See the Module Integration section for information about unsupported features

## Note

Some features may not be available. See Module Integration for more information.

## 12.2.2.2 I2C Environment

This section describes the I2C external connections (environment).

## 12.2.2.2.1 I2C Typical Application

Figure 12-40 shows the multicontroller I2C and their related connections with I 2 C-compliant devices.

<!-- image -->

i2c-002

Figure 12-40. I2C and Typical Connections to I2C Devices

## 12.2.2.2.1.1 I2C Pins for Typical Connections in I2C Mode

Figure 12-41 shows the multicontroller I2C pins used for typical connections with I 2 C devices.

<!-- image -->

1. i = 0 to (number of devices - 1) in WKUP Domain, if applicable
2. i = 0 to (number of devices - 1) in MCU Domain, if applicable
3. i = 0 to (number of devices - 1) in MAIN Domain, if applicable

Figure 12-41. I2C Interface Signals

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

## 12.2.2.2.1.2 I2C Interface Typical Connections

Table 12-41 describes the I2C I/O signals.

## Table 12-41. I2C I/O Signals

| Module Pin   | Device Level Signal   | I/O (1)   | Description              |   Module Pin Reset Value |
|--------------|-----------------------|-----------|--------------------------|--------------------------|
|              |                       |           | WKUP_I2Ci (2)            |                          |
| SCL          | WKUP_I2Ci (2) _SCL    | I/O       | I 2 C serial clock line. |                        1 |
| SDA          | WKUP_I2Ci (2) _SDA    | I/O       | I 2 C serial data line.  |                        1 |
|              |                       |           | MCU_I2Ci (2)             |                          |
| SCL          | MCU_I2Ci (2) _SCL     | I/O       | I 2 C serial clock line. |                        1 |
| SDA          | MCU_I2Ci (2) _SDA     | I/O       | I 2 C serial data line.  |                        1 |
|              |                       |           | I2Ci (2)                 |                          |
| SCL          | I2Ci (2) _SCL         | I/O       | I 2 C serial clock line. |                        1 |
| SDA          | I2Ci (2) _SDA         | I/O       | I 2 C serial data line.  |                        1 |

## 12.2.2.2.1.3

## 12.2.2.2.2.2 I2C Data Validity

The data on the serial data line (SDA) must be stable during the high period of the serial clock line. The high and low states of the data line can change only when the clock signal on the serial clock line (SCL) is low.

Figure 12-43 is an example of data validity requirements.

## Note

For more information about device level signals (pull-up/down resistors, buffer type, multiplexing and others), see tables Pin Attributes and Pin Multiplexing in the device-specific Datasheet.

## 12.2.2.2.2 I2C Typical Connection Protocol and Data Format

## 12.2.2.2.2.1 I2C Serial Data Format

The I2C controller operates in 8-bit word data format (byte write access supported for the last access). Each byte transmitted or received on the serial data line is 8 bits long. The number of bytes that can be transmitted or received is not restricted. The data is transferred with the most-significant bit (MSB) first. In receiver mode, each byte is followed by an acknowledge bit from the I2C module.

Figure 12-42 shows a typical I 2 C communication format.

Figure 12-42. I2C Data Transfer

<!-- image -->

i2c\_004

<!-- image -->

Figure 12-43. I2C Bit Transfer on the I2C Bus

<!-- image -->

## 12.2.2.2.2.3 I2C Start and Stop Conditions

The I2C module generates start (S) and stop (P) conditions when it is configured as a controller.

- An S condition is a high-to-low transition on the serial data line while serial clock line is high.
- A P condition is a low-to-high transition on the serial data line while serial clock line is high.

The bus is considered busy after the S condition (the I2C\_IRQSTATUS\_RAW [12] BB bit is 1 to indicate that the bus is busy) and free after the P condition (the I2C\_IRQSTATUS\_RAW [12] BB bit is 0 to indicate that the bus is free).

Figure 12-44 shows the waveforms that occur during an S and a P condition.

Figure 12-44. I2C S and P Condition Events

<!-- image -->

## Note

I2C controller does not support messages non-compliant with I 2 C standard. Void messages are nonstandard I 2 C messages and will lockup the controller. A void message is a START condition followed by a STOP condition, in other words, while the bus is free the SDA line is pulled low (START) and then released (STOP). This would result in a timeout (software) of the next controller transfer which would never complete. A soft reset of the controller is recommended for recovery.

## 12.2.2.2.2.4 I2C Addressing

The I2C module supports two data formats in fast/standard (F/S) and HS modes:

- 7-bit/10-bit addressing format
- 7-bit/10-bit addressing format with repeated start (Sr) condition

## 12.2.2.2.2.4.1 Data Transfer Formats in F/S Mode

Figure 12-45 shows the I2C data transfer formats in F/S mode.

<!-- image -->

www.ti.com i2c-007

<!-- image -->

(c) Addressing format with repeated start condition

Figure 12-45. I2C Data Transfer Formats in F/S Mode

The first word after an S condition consists of 8 bits. In acknowledge mode, an extra dedicated acknowledgment bit is inserted after each byte.

In addressing formats with 7-bit addresses, the first byte is composed of 7 MSB target address bits and 1 least-significant bit (LSB) R/W\_ bit.

The LSB R/W\_ bit of the address byte indicates the transmission direction of the data bytes that follow it. If R/W\_ is 0, the controller writes data to the selected target; if it is 1, the controller reads data from the target.

In addressing formats with 10-bit addresses, the structure of the first byte is 11110XXY, where XX is the two MSBs of the 10-bit addresses, and Y is the R/W\_ bit. If the R/W\_ bit is 0, the next byte contains the last 8 bits of the target address. If the R/W\_ bit is 1, the next byte contains data transmitted from the target to the controller.

## 12.2.2.2.2.4.2 Data Transfer Format in HS Mode

Figure 12-46 shows the I2C data transfer format in HS mode.

Figure 12-46. HS I2C Data Transfer in HS Mode

<!-- image -->

Each multicontroller I2C can also operate in HS mode. In this case, after the S condition, the module, which is in F/S mode, writes the controller code address (0x00001XXX, where XXX is the variable portion of the controller code) on the bus. No device connected on the same bus acknowledges this address. The module switches the clock to the HS clock and after an Sr condition, and sends the target address and the data, as shown in Figure 12-46.

i2c-008

## 12.2.2.2.2.5 I2C Controller Transmitter

In controller transmitter mode, data assembled in one of the previously described data formats is shifted out on the serial data line SDA in sync with the self-generated clock pulses on the serial clock line SCL. The clock pulses are inhibited and SCL is held low when the intervention of the processor is required (XUDF) after a byte is transmitted.

## 12.2.2.2.2.6 I2C Controller Receiver

Controller receiver mode can be entered only from controller transmitter mode. With any of the address formats (a), (b), or (c) (see Figure 12-45), if R/W\_ is high, the module enters controller receiver mode after the target address byte and bit R/W\_ are transmitted. Serial data bits received on bus line SDA are shifted in synchronization with the self-generated clock pulses on SCL.

## 12.2.2.2.2.7 I2C Target Transmitter

Target transmitter mode can be entered only from target receiver mode. With any of the address formats (a), (b), or (c) (see Figure 12-45), the target transmitter is entered if the target address byte is the same as its own address and bit R/W\_ is transmitted, if R/W\_ is high. The target transmitter shifts the serial data out on the data line SDA in sync with the clock pulses that are generated by the controller device. It does not generate the clock but it can hold clock line SCL low while intervention of the LH is required (XUDF).

## 12.2.2.2.2.8 I2C Target Receiver

In this mode, serial data bits received on the bus line SDA are shifted-in in sync with the clock pulses on SCL that are generated by the controller device. It does not generate the clock but it can hold clock line SCL low while intervention of the LH is required (ROVR) after a byte is received.

## 12.2.2.2.2.9 I2C Bus Arbitration

If two or more controller transmitters start a transmission on the same bus almost simultaneously, an arbitration procedure is invoked. The arbitration procedure uses the data presented on the serial bus by the competing transmitters. When a transmitter senses that a high signal it has presented on the bus has been overruled by a low signal, it switches to the target receiver mode, sets the arbitration lost (I2C\_IRQSTATUS\_RAW[0] AL) flag, and generates the arbitration lost interrupt. I2C Arbitration Between Controller Transmitters shows the arbitration procedure between two devices. The arbitration procedure gives priority to the device that transmits the serial data stream with the lowest binary value. If two or more devices send identical first bytes, arbitration continues on the subsequent bytes.

Figure 12-47. I2C Arbitration Between Controller Transmitters

<!-- image -->

## 12.2.2.2.2.10 I2C Clock Generation and Synchronization

Under normal conditions, only one controller device generates the clock signal - SCL. However, there are two or more controller devices during the arbitration procedure, and the clock must be synchronized so that the data output can be compared. The wired-AND property of the clock line means that a device that first generates a low period of the clock line overrules the other devices. At this high/low transition, the clock generators of the other devices are forced to start generation of their own low period. The clock line is then held low by the device www.ti.com with the longest low period, while the other devices that finish their low periods must wait for the clock line to be released before starting their high periods. A synchronized signal on the clock line is thus obtained, where the slowest device determines the length of the low period and the fastest device determines the length of the high period. If a device pulls down the clock line for a longer time, the result is that all clock generators must enter the WAIT-state. In this way a target can slow down a fast controller and the slow device can create enough time to store a received byte or prepare a byte to be transmitted (clock stretching).

<!-- image -->

<!-- image -->

## Note

In case the SCL or SDA lines are stuck low, a bus clearing operation is supported:

- If the clock line (SCL) is stuck low, the preferential procedure is to reset the bus using the hardware reset signal if the I 2 C devices have hardware reset inputs. If the I 2 C devices do not have hardware reset inputs, cycle power to the devices to activate the mandatory internal power-on reset (POR) circuit.
- If the data line (SDA) is stuck low, the controller should send nine clock pulses. The device that held the bus low should release it sometime within those nine clocks. If not, then use the hardware reset or cycle power to clear the bus.

Figure 12-48 shows clock synchronization.

Figure 12-48. I2C Clock Generators Synchronization

<!-- image -->

## 12.2.2.3 I2C Functional Description

## 12.2.2.3.1 I2C Block Diagram

## Note

DMA mode and SCCB Protocol are not supported on this family of devices.

Figure 12-49 presents the multicontroller I2C block diagram.

<!-- image -->

- A. i = 0 to number of devices in MCU domain -1, if applicable.
- B. i = 0 to number of devices in MAIN domain -1, if applicable.

Figure 12-49. I2C Block Diagram

The ten multicontroller I2C can be configured in F/S I 2 C mode or HS I 2 C mode. The operation mode is selected by configuring the I2C\_CON[13-12] OPMODE bit field.

Table 12-42 lists the available operation modes.

Table 12-42. I 2 C Operation Mode Selection

| Operation Mode      | Value of I2C_CON[13-12] OPMODE   |
|---------------------|----------------------------------|
| F/S I 2 C           | 0x0                              |
| HS I 2 C            | 0x1                              |
| SCCB                | 0x2                              |
| Reserved (not used) | 0x3                              |

## 12.2.2.3.2 I2C Clocks 12.2.2.3.2.1 I2C Clocking

Each multicontroller I2C uses the SYS\_CLK functional clock in the Device Configuration section. The internal sampling clock INTERNAL\_CLK is generated by dividing the functional clock by the I2C\_PSC[7-0] PSC bit field value + 1 in F/S mode, or in the first phase of HS mode; or by directly using the functional clock in the second phase of HS mode (prescaler is bypassed).

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

The low time of the SCLL signal is determined by the I2C\_SCLL[7-0] SCLL bit field in F/S mode and in the first phase of HS mode; or by the I2C\_SCLL[15-8] HSSCLL bit field in the second phase of HS mode.

The high time of the SCLH signal is determined by the I2C\_SCLH[7-0] SCLH bit field in F/S mode and in the first phase of HS mode; or by the I2C\_SCLH[15-8] HSSCLH bit field in the second phase of HS mode.

Table 12-43 lists the t LOW and thigh  values in controller mode only (in target mode, the I2C controller does not generate the I 2 C clock).

## Table 12-43. I 2 C t LOW and thighValues of the I 2 C Clock

| Mode                  | Clock                                                     | t LOW                                                          | t high                                                              |
|-----------------------|-----------------------------------------------------------|----------------------------------------------------------------|---------------------------------------------------------------------|
| F/S or HS first phase | INTERNAL_CLK = SYS_CLK / (I2C_PSC[7-0] PSC bit field + 1) | (I2C_SCLL[7-0] SCLL bit field value + 7) × INTERNAL_CLK period | (I2C_SCLH[7-0] SCLH bit field value + 5) × I2Ci_INTERNAL_CLK period |
| HS second phase       | SYS_CLK                                                   | (I2C_SCLL[15-8] HSSCLL bit field value + 7) × SYS_CLK period   | (I2C_SCLL[15-8] HSSCLH bit field value + 5) × I2Ci_SYS_CLK period   |

## Note

i = 0 to number of devices in MCU domain -1, if applicable.

Note

i = 0 to number of devices in MAIN domain -1, if applicable.

## Note

For HS mode, the I2C\_SCLL[15-8] HSSCLL and I2C\_SCLL[7-0] SCLL bit fields must be programmed (the first phase of an HS transaction is performed at F/S speed).

For HS mode, the I2C\_SCLH[15-8] HSSCLH and I2C\_SCLH[7-0] SCLH bit fields must be programmed (the first phase of an HS transaction is performed at F/S speed).

## Note

The equations in Table 12-43 give the SCLL timing values for SCLL/SCLH/HSSCLL/HSSCLH at I2C controller outputs. Actual tlow and thigh periods may vary depending on the board (the load capacitance on the SCLL signal). If necessary, any adjustments to the SCLL/SCLH/HSSCLL/HSSCLH values must be determined by measurements of actual SCL signal on the board.

## CAUTION

During active mode (the I2C\_CON[15] I2C\_EN bit is set to 1), make no changes to the I2C\_SCLL and I2C\_SCLH registers. Changes may result in unpredictable behavior.

Table 12-44 lists the register values for obtaining the maximum I 2 C bit rates and the maximum period of the filtered spikes in F/S mode and HS mode.

Table 12-44. I2C Register Values for Maximum I2C Bit Rates in I2C F/S, I2C HS Modes (1)

|                         | I 2 C Mode for   | I 2 C Mode for   | I 2 C Mode for      | Description   |
|-------------------------|------------------|------------------|---------------------|---------------|
|                         | Standard Mode    | Fast Mode        | High-Speed Mode (2) |               |
| SYS_CLK frequency (MHz) |                  | 96               |                     |               |
| OCP_CLK frequency (MHz) |                  | 133              |                     |               |

## Note

This table presents informative values only for the configuration parameters and the I 2 C bus performance obtained according to these values. The delays added by the analog pads are not considered in these figures.

## Note

For MCU\_I2C[0-1]

For I2C[0-3]

I2Ci\_INTERNAL\_CLK freq = I2Ci\_SYS\_CLK / (PSC +1)

F/S filter period = 1 / I2Ci\_INTERNAL\_CLK

HS filter period = 1 / I2Ci\_SYS\_CLK freq

HS bit rate = I2Ci\_SYS\_CLK freq / (HSSCLL+ 7 + HSSCLH + 5)

FS bit rate = I2Ci\_INTERNAL\_CLK / (SCLL+ 7 + SCLH + 5)

## 12.2.2.3.2.2 I2C Automatic Blocking of the I2C Clock Feature

This feature offers the possibility for the LH to command the blocking of the I 2 C clock after the target addressing phase, when the I2C controller is addressed by an external controller device using a certain Own Address.

The release of the I 2 C clock can be performed independently for each Own Address (I2C\_OA, and I2C\_OAx registers, where x = 1, 2, 3) by deasserting the corresponding bit in the I2C\_SBLOCK register.

## 12.2.2.3.3 I2C Software Reset

Each multicontroller I2C supports the software reset by accessing the I2C\_SYSC[1] SRST bit (1: reset; 0: normal mode).

The software reset status can be checked by accessing the I2C\_SYSS[0] RDONE bit (1: reset is done; 0: reset is ongoing).

<!-- image -->

## Table 12-44. I2C Register Values for Maximum I2C Bit Rates in I2C F/S, I2C HS Modes (1) (continued)

|                                 |   I 2 C Mode for |   I 2 C Mode for |   I 2 C Mode for | Description                                          |
|---------------------------------|------------------|------------------|------------------|------------------------------------------------------|
| I2C_PSC[7-0] PSC                |               23 |                9 |                1 | Prescaler value for F/S and HS modes                 |
| INTERNAL_CLK frequency (MHz)    |                4 |              9.6 |               96 |                                                      |
| I2C_SCLL[7-0] SCLL              |               13 |                7 |              115 | Value for F/S mode and first phase of HS mode        |
| I2C_SCLH[7-0] SCLH              |               15 |                5 |              113 | Value for F/S mode and first phase of HS mode        |
| Maximum bit rate (Mbps)         |              0.1 |              0.4 |              0.4 | F/S mode and first phase in HS mode maximum bit rate |
| Maximum filter period (ns)      |              250 |            104.2 |               10 |                                                      |
| I2C_SCLL[15-8] HSSCLL           |                  |                  |               12 | Values for second phase of HS mode                   |
| I2C_SCLH[15-8] HSSCLH           |                  |                  |                5 | Values for second phase of HS mode                   |
| HS mode maximum bit rate (Mbps) |                  |                  |             3.31 | HS mode maximum bit rate                             |
| Maximum filter period (ns)      |                  |                  |               10 |                                                      |

<!-- image -->

[www.ti.com](https://www.ti.com/)

To do a software reset, the following steps must be done:

1. Ensure that the module is disabled (clear the I2C\_CON[15] I2C\_EN bit to 0).
2. Set the I2C\_SYSC[1] SRST bit to 1.
3. Enable the module by setting I2C\_CON[15] I2C\_EN bit to 1.
4. Check the I2C\_SYSS[0] RDONE bit until it is set to 1 to indicate the software reset is complete.

## Note

The I2C\_CON[15] I2C\_EN bit can hold the functional clock domain of the multicontroller I2C in reset after the device reset has been released. When the system bus reset is removed, this bit remains cleared. The functional part of the I2C controller is held in reset state while this bit is 0, and all configuration registers can be accessed.

The I2C\_CON[15] I2C\_EN bit must be set to 1 to enable the functional part of the I2C controller.

The I2C\_SYSS[0] RDONE bit is asserted only after the module is enabled by setting the I2C\_CON[15] I2C\_EN bit to 1.

## 12.2.2.3.4 I2C Power Management

Table 12-45 describes power-management features available for the multicontroller I2C.

## Note

For information about source clock gating, see Power in the Device Configuration .

## Note

Some of the I2C features described in this section may not be supported on this family of devices. See the Module Integration section for more information about unsupported features..

## Table 12-45. I2C Local Power-Management Features

| Feature               | Registers                   | Description                                                                         |
|-----------------------|-----------------------------|-------------------------------------------------------------------------------------|
| Clock auto gating     | I2C_SYSC[0] AUTOIDLE        | This bit allows a local power optimization inside the module.                       |
| Target idle modes     | I2C_SYSC[4-3] IDLEMODE      | Force-idle, no-idle, smart-idle, and smart-idle wakeup-capable modes are available. |
| Clock activity        | I2C_SYSC[9-8] CLOCKACTIVITY | For configuration details, see Table 12-46.                                         |
| Global wake-up enable | I2C_SYSC[2] ENAWAKEUP       | This bit enables the wake-up feature at module level.                               |

## Table 12-46. I2C Clock Activity Settings

| I2C_SYSC[9-8] CLOCKACTIVITY   | Clock State When Module is in IDLE State   | Clock State When Module is in IDLE State   | Features Available/Unavailable When Module is in IDLE State   |
|-------------------------------|--------------------------------------------|--------------------------------------------|---------------------------------------------------------------|
| I2C_SYSC[9-8] CLOCKACTIVITY   | OCP_CLK                                    | SYS_CLK                                    | Features Available/Unavailable When Module is in IDLE State   |
| 00                            | OFF                                        | OFF                                        | Both clocks are disabled.                                     |
| 10                            | OFF                                        | ON                                         | Interface clock is disabled; Functional clock is enabled      |
| 01                            | ON                                         | OFF                                        | Functional clock is disabled; Interface clock is enabled      |
| 11                            | ON                                         | ON                                         | Both clocks are enabled.                                      |

## 12.2.2.3.5 I2C Interrupt Requests

The I2C controller must allocate a minimum of five registers for interrupts.

- Interrupt Raw Status (I2C\_IRQSTATUS\_RAW)
- Interrupt Enabled Status (I2C\_IRQSTATUS)
- Interrupt Enable Set (I2C\_IRQENABLE\_SET)
- Interrupt enable Clear (I2C\_IRQENABLE\_CLR)

## · End of interrupt (I2C\_EOI)

End of Interrupt (I2C\_EOI) is used by software to trigger an interrupt service completion.

Table 12-47 lists the event flags, and their mask, that can cause module interrupts.

Table 12-47. I2C Events

| Event Flag             | Event Unmask                  | Event Mask                    | Description                                                                                                                                                                   |
|------------------------|-------------------------------|-------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| I2C_IRQSTATUS[0] AL    | I2C_IRQENABLE_SET[0] AL_IE    | I2C_IRQENABLE_CLR[0] AL_IE    | Arbitration lost. This bit is automatically set by the hardware when it loses the arbitration in controller transmit mode, an interrupt is signaled to the host.              |
| I2C_IRQSTATUS[1] NACK  | I2C_IRQENABLE_SET[1] NACK_IE  | I2C_IRQENABLE_CLR[1] NACK_IE  | No acknowledgement. Bit is set when No Acknowledge is received, an interrupt is signaled to the host.                                                                         |
| I2C_IRQSTATUS[2] ARDY  | I2C_IRQENABLE_SET[2] ARDY_IE  | I2C_IRQENABLE_CLR[2] ARDY_IE  | Register access ready. When set to 1 it indicates that previous access has been performed and registers are ready to be accessed again. An interrupt is signaled to the host. |
| I2C_IRQSTATUS[3] RRDY  | I2C_IRQENABLE_SET[3] RRDY_IE  | I2C_IRQENABLE_CLR[3] RRDY_IE  | Receive data ready. Set to 1 by core when in receiver mode, a new data can be read. An interrupt is signaled to the host.                                                     |
| I2C_IRQSTATUS[4] XRDY  | I2C_IRQENABLE_SET[4] XRDY_IE  | I2C_IRQENABLE_CLR[4] XRDY_IE  | Transmit data ready. Set to 1 by core when transmitter is ready for new data. An interrupt is signaled to the host.                                                           |
| I2C_IRQSTATUS[5] GC    | I2C_IRQENABLE_SET[5] GC_IE    | I2C_IRQENABLE_CLR[5] GC_IE    | General call. Set to 1 by core when General Call address was detected. An interrupt is signaled to the host.                                                                  |
| I2C_IRQSTATUS[6] STC   | I2C_IRQENABLE_SET[6] STC_IE   | I2C_IRQENABLE_CLR[6] STC_IE   | Start condition detected. An interrupt is signaled to the host.                                                                                                               |
| I2C_IRQSTATUS[7] AERR  | I2C_IRQENABLE_SET[7] AERR_IE  | I2C_IRQENABLE_CLR[7] AERR_IE  | Bus Access Error. An interrupt is signaled to the host.                                                                                                                       |
| I2C_IRQSTATUS[8] BF    | I2C_IRQENABLE_SET[8] BF_IE    | I2C_IRQENABLE_CLR[8] BF_IE    | Bus free. An interrupt is signaled to the host.                                                                                                                               |
| I2C_IRQSTATUS[9] AAS   | I2C_IRQENABLE_SET[9] AAS_IE   | I2C_IRQENABLE_CLR[9] AAS_IE   | Address recognized as target. An interrupt is signaled to the host.                                                                                                           |
| I2C_IRQSTATUS[10] XUDF | I2C_IRQENABLE_SET[10] XUDF_IE | I2C_IRQENABLE_CLR[10] XUDF_IE | Transmit underflow. An interrupt is signaled to the host.                                                                                                                     |
| I2C_IRQSTATUS[11] ROVR | I2C_IRQENABLE_SET[11] ROVR_IE | I2C_IRQENABLE_CLR[11] ROVR_IE | Receive overrun. An interrupt is signaled to the host.                                                                                                                        |
| I2C_IRQSTATUS[12] BB   | N/A                           | N/A                           | Bus busy indicator                                                                                                                                                            |
| I2C_IRQSTATUS[13] RDR  | I2C_IRQENABLE_SET[13] RDR_IE  | I2C_IRQENABLE_CLR[13] RDR_IE  | Receive draining. An interrupt is signaled to the host.                                                                                                                       |
| I2C_IRQSTATUS[14] XDR  | I2C_IRQENABLE_SET[14] XDR_IE  | I2C_IRQENABLE_CLR[14] XDR_IE  | Transmit draining. An interrupt is signaled to the host.                                                                                                                      |

## 12.2.2.3.6 I2C Programmable Multitarget Channel Feature

This feature allows each multicontroller I2C to be addressed using four separate Own Addresses configured in the I2C\_OA and I2C\_OAx registers (where x = 1, 2, 3). An additional register (I2C\_ACTOA) is used to indicate to the LH which address is used by the external controller to communicate with the I2C controller.

Each Own Address can be independently configured in 7-bit or 10-bit mode by setting the corresponding bit (I2C\_CON[7] XOA0, I2C\_CON[6] XOA1, I2C\_CON[5] XOA2, or I2C\_CON[4] XOA3).

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.2.2.3.7 I2C FIFO Management

The depth of the RX and TX FIFOs can be checked by reading the I2C\_BUFSTAT[15-14] FIFODEPTH bit field (0x0: 8 bytes, 0x1: 16 bytes, 0x2: 32 bytes, and 0x3: 64 bytes).

## 12.2.2.3.7.1 I2C FIFO Interrupt Mode

In FIFO interrupt mode (relevant interrupts enabled by the I2C\_IRQENABLE\_SET register), an interrupt signal informs the processor of the receiver and transmitter status. These interrupts are raised when the RX/TX FIFO thresholds (defined by the I2C\_BUF[13-8] RXTRSH bit field value + 1 for the RX FIFO or the I2C\_BUF[5-0] TXTRSH bit field value + 1 for the TX FIFO) are reached; the interrupt signals instruct the LH to transfer data to the destination (from the I2C controller in receive mode and/or from any source to the I2C controller FIFO in transmit mode).

Figure 12-50 and Figure 12-51 show receive and transmit operations, respectively, from a FIFO management point of view.

Figure 12-50. I2C Receive FIFO Interrupt Request Generation

<!-- image -->

In Figure 12-50 , the RRDY interrupt condition shows that the condition for generating an RRDY interrupt is achieved. The interrupt request is generated when this signal is active, and it can be cleared only by the LH by writing 1 in the corresponding bit. If the condition is still present after clearing the previous interrupt, another interrupt request is generated.

In receive mode, an RRDY interrupt is generated as soon as the FIFO reaches its receive threshold (I2C\_BUF[13-8] RXTRSH bit field value + 1). The interrupt can be deasserted only when the LH has handled enough bytes to make the number of bytes in the RX FIFO lower than the programmed threshold. For each interrupt, the LH can be configured to read a number of bytes equal to the value of the RX FIFO threshold.

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 12-51. I2C Transmit FIFO Interrupt Request Generation

<!-- image -->

In Figure 12-51 , the XRDY interrupt condition shows that the condition for generating an XRDY interrupt is achieved. The interrupt request is generated when TX FIFO is empty or when the TX FIFO threshold is not reached, and the LH can clear the XRDY status bit by setting the I2C\_IRQENABLE\_CLR[4] XRDY\_IE bit to 1 after transmitting the configured number of bytes. If the condition is still present after clearing the previous interrupt, another interrupt request is generated.

In interrupt mode, the module offers two options for the LH application to handle the interrupts:

- When detecting an interrupt request (XRDY or RRDY type), the LH can write/read 1 data byte to/from the TX/RX FIFO and then clear the interrupt. The module reasserts the interrupt until the interrupt condition is not met.
- When detecting an interrupt request (XRDY or RRDY type), the LH can be programmed to write/read the amount of data bytes specified by the corresponding FIFO threshold (I2C\_BUF[5-0] TXTRSH + 1 or I2C\_BUF[5-0] RXTRSH + 1). In this case, the interrupt condition is cleared and the next interrupt is asserted again when the XRDY or RRDY condition is met again.

If the second-interrupt-serving approach is used, an additional mechanism (draining feature) is implemented for cases where the transfer length is not a multiple of the FIFO threshold value (see Section 12.2.2.3.7.3, Draining Feature [I2C Mode Only] ).

## Note

In target transmit mode (the I2C\_CON[10] MST bit is cleared and the I2C\_CON[9] TRX bit is set to 1), the draining feature must not be used, because the transfer length is not known at configuration time, and the external controller can end the transfer at any point by not acknowledging 1 data byte. If the draining feature is used in target transmit mode, data can remain in the TX FIFO without being transmitted over the I 2 C bus. In this case, the TX FIFO must be cleared by setting the I2C\_BUF[6] TXFIFO\_CLR bit.

## 12.2.2.3.7.2 I2C FIFO Polling Mode

In FIFO polling mode (the I2C\_IRQENABLE\_SET[4] XRDY\_IE and I2C\_IRQENABLE\_SET[3] RRDY\_IE bits are disabled), the status of the module (receiver or transmitter) can be checked by polling the I2C\_IRQSTATUS\_RAW[4] XRDY and the I2C\_IRQSTATUS\_RAW[3] RRDY bits (the I2C\_IRQSTATUS\_RAW[13] RDR and I2C\_IRQSTATUS\_RAW[14] XDR bits can also be polled if the draining feature is enabled). The I2C\_IRQSTATUS\_RAW[4] XRDY and I2C\_IRQSTATUS\_RAW[3] RRDY bits accurately reflect the interrupt conditions described in the discussion of FIFO interrupt mode.

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.2.2.3.7.3 I2C Draining Feature

## Note

DMA mode and SCCB Protocol are not supported on this family of devices.

The draining feature is implemented to handle the end of a transfer whose length is not a multiple of the FIFO threshold values (the I2C\_BUF[13-8] RXTRSH bit field value + 1 for the RX threshold and the I2C\_BUF[5-0] TXTRSH field value + 1 for the TX threshold). It can also transfer the remaining number of bytes (because the threshold is not reached).

This feature prevents the LH or the DMA controller from trying more FIFO accesses than necessary (for example, to generate at the end of a transfer a DMA RX request having fewer bytes in the FIFO than the configured DMA transfer length). Otherwise, an AERR interrupt is generated by the I2C\_IRQSTATUS\_RAW[7] AERR bit.

The draining mechanism generates an interrupt using the I2C\_IRQSTATUS\_RAW[13] RDR or I2C\_IRQSTATUS\_RAW[14] XDR bit at the end of the transfer, informing the LH that it must check the amount of data left to be transferred (the I2C\_BUFSTAT[13-8] RXSTAT or I2C\_BUFSTAT[5-0] TXSTAT bit fields) and enable the draining feature of the DMA controller by reconfiguring the DMA transfer length according to this value (when the DMA mode is enabled) or perform only the required number of data accesses (when the DMA mode is disabled).

In receive mode (controller or target), if the RX FIFO threshold (the I2C\_BUF[13-8] RXTRSH bit field value + 1) is not reached, but the transfer ends on the I 2 C bus and data remains in the RX FIFO (less than the threshold), the receive draining interrupt (the I2C\_IRQSTATUS\_RAW[13] RDR bit) is asserted to inform the LH that it can read the amount of data in the RX FIFO (the I2C\_BUFSTAT[13-8] RXSTAT bit field). The LH performs a number of data read accesses equal to the I2C\_BUFSTAT[13-8] RXSTAT bit field (interrupt or polling mode), or reconfigures the DMA controller with the required value to drain the FIFO.

In controller transmit mode, if the TX FIFO threshold (the I2C\_BUF[5-0] TXTRSH bit field value + 1) is not reached, but the amount of data remaining to be written in the TX FIFO is less than the threshold, the transmit draining interrupt (the I2C\_IRQSTATUS\_RAW[14] XDR bit) is asserted to inform the LH that it can read the amount of data remaining to be written in the TX FIFO (the I2C\_BUFSTAT[5-0] TXSTAT bit field). The LH must write the required number of data bytes specified by the I2C\_BUFSTAT[5-0] TXSTAT bit field value or reconfigure the DMA controller with the value required to transfer the last bytes to the FIFO.

In controller mode, the LH can alternately not check the values of the I2C\_BUFSTAT[5-0] TXSTAT and I2C\_BUFSTAT[13-8] RXSTAT bit fields, because it can obtain this information internally (by computing the I2C\_CNT[15-0] DATACOUNT bit field value modulo I2C\_BUF[13-8] RXTRSH or I2C\_BUF[5-0] TXTRSH).

By default, the draining feature is disabled; it can be enabled using the I2C\_IRQENABLE\_SET[14] XDR\_IE or I2C\_IRQENABLE\_SET[13] RDR\_IE bits (default disabled) only for transfers with lengths not equal to the threshold values (I2C\_BUF[5-0] TXTRSH bit field value + 1 for the TX threshold or the I2C\_BUF[13-8] RXTRSH bit field value + 1 for the RX threshold).

## 12.2.2.3.8 I2C Noise Filter

The noise filter is used to suppress any noise that is 50 ns or less in case of F/S operation modes, and any noise that is 10 ns or less in case of HS mode operation. The noise filter is always one period of the INTERNAL\_CLK clock. This way, for HS mode operation (prescaler bypassed), the filter suppresses spikes of less than 10.4 ns.

For standard mode (for example, the I2C\_PSC[7-0] PSC bit field = 4), the maximum width of suppressed spikes is 46.1 ns.

To ensure correct filtering, the prescaler must be programmed accordingly by the I2C i .I2C\_PSC[7-0] PSC bit field.

## 12.2.2.3.9 I2C System Test Mode

A system test mode is available for multicontroller I2C module testing. This mode is enabled by setting the I2C\_SYSTEST[15] ST\_EN bit to 1. When this bit is cleared to 0, the I2C controller is configured in normal operation mode.

In system test mode, the I2C\_SYSTEST[13-12] TMODE bit field selects the type of test. Table 12-48 lists the tests available for the multicontroller HS I2C.

Table 12-48. I2C List of Tests

|   I2C_SYSTEST[13-12] TMODE | Test                          | Description                                                                                                                                                                                                                                                                                                                      |
|----------------------------|-------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                         00 | Functional mode               | Normal operation mode                                                                                                                                                                                                                                                                                                            |
|                         01 | Reserved (not used)           |                                                                                                                                                                                                                                                                                                                                  |
|                         10 | Test of SCL serial clock line | The SCL line is driven with a permanent clock as if controlled with the parameters set in the I2C_PSC, I2C_SCLL, and I2C_SCLH registers.                                                                                                                                                                                         |
|                         11 | Loop-back mode + SCL/SDA I/O  | In controll transmit mode only, data transmitted out of the I2C_DATA register (write action) is received in the same I2C_DATA register through an internal path through the FIFO buffers. The interrupt request is normally generated if it is enabled. Moreover, the SCL and SDA are controlled with the I2C_SYSTEST[3-0] bits. |

## Note

When the I2C\_SYSTEST[13-12] TMODE bit field is set to 11, the I2C controller must be configured in I 2 C F/S (I2C\_CON[13-12] OPMODE set to 00) or I 2 C HS mode (I2C\_CON[13-12] OPMODE set to 01).

## Note

In normal operation mode (the I2C\_SYSTEST[15] ST\_EN bit cleared to 0), the I2C\_SYSTEST[3-0] bits that control the SCL, SDA lines in system test mode are read-only bits.

In system test mode (the I2C\_SYSTEST[15] ST\_EN bit set to 1), the I2C\_IRQSTATUS\_RAW[4] XRDY, I2C\_IRQSTATUS\_RAW[3] RRDY, I2C\_IRQSTATUS\_RAW[10] XUDF, I2C\_IRQSTATUS\_RAW[11] ROVR, I2C\_IRQSTATUS\_RAW[2] ARDY and I2C\_IRQSTATUS\_RAW[1] NACK status bits can be set to 1 when the I2C\_SYSTEST[11] SSB bit is set to 1. Clearing the I2C\_SYSTEST[11] SSB bit to 0 does not clear the I2C\_IRQSTATUS\_RAW bits to 0. The I2C\_IRQSTATUS\_RAW bit field can be cleared to 0 only by writing 1 in the corresponding bits.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.2.2.4 I2C Programming Guide

12.2.2.4.1 I2C Low-Level Programming Models

12.2.2.4.1.1 I2C Programming Model

This section describes the programming model of the multicontroller I2C configured in I 2 C mode.

## 12.2.2.4.1.1.1 Main Program

12.2.2.4.1.1.1.1 Configure the Module Before Enabling the I2C Controller

Before enabling the I2C controller, perform the following steps:

1. Enable the functional and interface clocks (see Module Integration for details).
2. Program the prescaler to obtain an approximately 12-MHz internal sampling clock by programming the corresponding value in the I2C\_PSC[7-0] PSC bit field. This value depends on the frequency of the functional clock (SYS\_CLK).
3. Program the I2C\_SCLL[7-0] SCLL and I2C\_SCLH[7-0] SCLH bit fields to obtain a bit rate of 100 kbps or 400 kbps. These values depend on the internal sampling clock frequency (see Table 12-43).
4. (Optional) Program the I2C\_SCLL[15-8] HSSCLL and I2C\_SCLH[15-8] HSSCLH bit fields to obtain a bit rate of 400 kbps or 3.4 Mbps (for the second phase of HS mode). These values depend on the internal sampling clock frequency (see Table 12-43).
5. Configure the Own Address of the I2C controller by storing it in the I2C\_OA register. Up to four Own Addresses can be programmed in the I2C\_OA and I2C\_OAx registers (where x = 1, 2, 3) for each I2C controller.

## Note

For a 10-bit address, set the corresponding expand Own Address bit in the I2C\_CON register.

6. Set the TX threshold (in transmitter mode) and the RX threshold (in receiver mode) by setting the I2C\_BUF[5-0] TXTRSH bit field to (TX threshold - 1) and the I2C\_BUF[13-8] RXTRSH bit field to (RX threshold - 1), where the TX and RX thresholds are greater than or equal to 1.
7. Take the I2C controller out of reset by setting the I2C\_CON[15] I2C\_EN bit to 1.

## 12.2.2.4.1.1.1.2 Initialize the I2C Controller

To initialize the I2C controller, perform the following steps:

1. Configure the I2C\_CON register:
- For controller or target mode, set the I2C\_CON[10] MST bit (0: target; 1: controller).
- For transmitter or receiver mode, set the I2C\_CON[9] TRX bit (0: receiver; 1: transmitter).
4. I2C\_IRQENABLE\_SET register to 1 (the I2C\_IRQENABLE\_SET[4] XRDY\_IE bit for the transmit interrupt,
2. If using an interrupt to transmit and receive data, set the corresponding bit in the the I2C\_IRQENABLE\_SET[3] RRDY bit for the receive interrupt).

## 12.2.2.4.1.1.1.3 Configure Target Address and the Data Control Register

In controller mode, configure the target address register by programming the I2C\_SA[9-0] SA bit field and the number of data bytes (I 2 C data payload) associated with the transfer by programming the I2C\_CNT[15-0] DCOUNT bit field.

## Note

For a 10-bit address, set the I2C\_CON[8] XSA bit to 1.

## 12.2.2.4.1.1.1.4 Initiate a Transfer

Poll the I2C\_IRQSTATUS\_RAW[12] BB bit. If it is cleared to 0 (bus not busy), configure the I2C\_CON[0] STT and I2C\_CON[1] STP bits. To initiate a transfer, the I2C\_CON[0] STT bit must be set to 1, and it is not mandatory to set the I2C\_CON[1] STP bit to 1.

## 12.2.2.4.1.1.1.5 Receive Data

Poll the I2C\_IRQSTATUS\_RAW[3] RRDY bit, or use the RRDY interrupt (the I2C\_IRQENABLE\_SET[3] RRDY\_IE bit must be set to 1) to read the receive data in the I2C\_DATA register.

If the transfer length does not equal the RX FIFO threshold (the I2C\_BUF[13-8] RTRSH bit field + 1), use the draining feature (enable the RDR interrupt by setting the I2C\_IRQENABLE\_SET[13] RDR\_IE bit to 1).

## Note

In receive mode only, the I2C\_IRQSTATUS\_RAW[11] ROVR (receive overrun) bit indicates whether the receiver has experienced overrun. An overrun condition occurs when the shift register and the RX FIFO are full. An overrun condition does not result in data loss; the I2C controller simply holds SCL to low to prevent other bytes from being received.

The I2C\_IRQSTATUS\_RAW[7] AERR bit is set to 1 when a read access is performed in the I2C\_DATA register while the RX FIFO is empty. The corresponding interrupt can be enabled by setting the I2C\_IRQENABLE\_SET[7] AERR\_IE bit to 1.

## 12.2.2.4.1.1.1.6 Transmit Data

Poll the I2C\_IRQSTATUS\_RAW[4] XRDY bit, or use the XRDY interrupt (the I2C\_IRQENABLE\_SET[4] XRDY\_IE bit must be set to 1) to write data to the I2C\_DATA register.

If the transfer length does not equal the TX FIFO threshold (the I2C\_BUF[5-0] TXTRSH bit field + 1), use the draining feature (enable the XDR interrupt by setting the I2C\_IRQENABLE\_SET[14] XDR\_IE bit to 1).

## Note

In transmit mode only, the I2C\_IRQSTATUS\_RAW[10] XUDF bit indicates whether the transmitter has experienced underflow.

In controller transmit mode, underflow occurs when the shift register and the TX FIFO are empty and there are still some bytes to transmit (the value of the I2C\_CNT[15-0] DCOUNT bit field is not 0).

In target transmit mode, underflow occurs when the shift register and the TX FIFO are empty and the external I 2 C controller device still requests data bytes to be read.

The I2C\_IRQSTATUS\_RAW[7] AERR bit is set to 1 when a write access is performed in the I2C\_DATA register while the TX FIFO is full. The corresponding interrupt can be enabled by setting the I2C\_IRQENABLE\_SET[7] AERR\_IE bit to 1.

## 12.2.2.4.1.1.2 Interrupt Subroutine Sequence

1. Test for arbitration lost (the I2C\_IRQSTATUS\_RAW[0] AL bit) and resolve accordingly.
2. Test for no acknowledgment (the I2C\_IRQSTATUS\_RAW[1] NACK bit) and resolve accordingly.
3. Test for register access ready (the I2C\_IRQSTATUS\_RAW[2] ARDY bit) and resolve accordingly.
4. Test for receive data ready (the I2C\_IRQSTATUS\_RAW[3] RRDY bit) and resolve accordingly.
5. Test for transmit data ready (the I2C\_IRQSTATUS\_RAW[4] XRDY bit) and resolve accordingly.
6. Test for general call (the I2C\_IRQSTATUS\_RAW[5] GC bit) and resolve accordingly.
7. Test for start (S) condition (the I2C\_IRQSTATUS\_RAW[6] STC bit) and resolve accordingly. For this test, the functional clock must be inactive.
8. Test for access error (the I2C\_IRQSTATUS\_RAW[7] AERR bit) and resolve accordingly.
9. Test for bus free (the I2C\_IRQSTATUS\_RAW[8] BF bit) and resolve accordingly.

## 12.2.2.4.1.1.3 Programming Flow-Diagrams

Figure 12-52 through Figure 12-58 are procedure flow charts for programming the F/S and HS I 2 C modes.

<!-- image -->

<!-- image -->

www.ti.com i2c-018

<!-- image -->

Figure 12-52. I2C Setup Procedure

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

i2c-019

- A. The NACK, AL, ARDY, XDR, and XRDY bits are cleared by writing 1 to each corresponding bit in the I2C\_IRQSTATUS register.
- B. Reprogram the registers means: I2C\_CON[11] STB and/or I2C\_CON[10] MST bit and/or I2C\_SA[9-0] SA register and/or I2C\_CNT[15-0] DCOUNT register and/or I2C\_CON[0] STT bit and/or I2C\_CON[1] STP bit.

Figure 12-53. I2C Controller Transmitter Mode, Polling Method, in F/S and HS Modes

## Note

The FIFO clearing can be made when the module is configured as transmitter, the receiver send a NACK in the middle of the transfer, and there is still data in the FIFO.

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Note

In HS mode, the Sr condition and clock frequency switching are automatically generated by the multicontroller I2C.

<!-- image -->

i2c-020

- A. The NACK, AL, ARDY, RDR, and RRDY bits are cleared by writing 1 to each corresponding bit in the I2C\_IRQSTATUS register.
- B. Reprogram registers means: I2C\_CON[11] STB and/or I2C\_CON[10] MST bit and/or I2C\_SA[9-0] SA register and/or I2C\_CNT[15-0] DCOUNT register and/or I2C\_CON[0] STT bit and/or I2C\_CON[1] STP bit.

Figure 12-54. I2C Controller Receiver Mode, Polling Method, in F/S and HS Modes

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

i2c-021

- A. The NACK, AL, ARDY, XDR, and XRDY bits are cleared by writing 1 to each corresponding bit in the I2C\_IRQSTATUS register.
- B. Reprogram registers means: I2C\_CON[11] STB and/or I2C\_CON[10] MST bit and/or I2C\_SA[9-0] SA register and/or I2C\_CNT[15-0] DCOUNT register and/or I2C\_CON[0] STT bit and/or I2C\_CON[1] STP bit.

Figure 12-55. I2C Controller Transmitter Mode, Interrupt Method, in F/S and HS Modes

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Note

The FIFO clearing can be made when the module is configured as transmitter, the receiver send a NACK in the middle of the transfer, and there is still data in the FIFO.

## Note

In HS mode, the Sr condition and clock frequency switching are automatically generated by the multicontroller I2C.

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

i2c-022

- A. The NACK, AL, ARDY, RDR, and RRDY bits are cleared by writing 1 to each corresponding bit in the I2C\_IRQSTATUS register.
- B. Reprogram registers means: I2C\_CON[11] STB and/or I2C\_CON[10] MST bit and/or I2C\_SA[9-0] SA register and/or I2C\_CNT[15-0] DCOUNT register and/or I2C\_CON[0] STT bit and/or I2C\_CON[1] STP bit.

Figure 12-56. I2C Controller Receiver Mode, Interrupt Method, in F/S and HS Modes

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

- A. The XRDY, RDR, RRDY, and ARDY bits are cleared by writing 1 to each corresponding bit in the I2C\_IRQSTATUS register.
- B. In target transmitter mode, the amount of data requested by the external controller I 2 C device is unknown; thus, the I2C\_BUF[5-0] XTRSH bit field must be configured to 0x0 (TX threshold = 1).
- A. The XRDY, RDR, RRDY, and ARDY bits are cleared by writing 1 to each corresponding bit in the I2C\_IRQSTATUS register.

Figure 12-57. I2C Target Transmitter/Receiver Mode, Polling

<!-- image -->

<!-- image -->

- B. In target transmitter mode, the amount of data requested by the external controller I 2 C device is unknown; thus, the I2C\_BUF[5-0] XTRSH bit field must be configured to 0x0 (TX threshold = 1).

Figure 12-58. I2C Target Transmitter/Receiver Mode, Interrupt www.ti.com

<!-- image -->

## 12.2.3 Multichannel Serial Peripheral Interface (MCSPI)

This section describes the Multichannel Serial Peripheral Interface (MCSPI) modules for the device.

## 12.2.3.1 MCSPI Overview

The MCSPI module is a multichannel transmit/receive, controller/peripheral synchronous serial bus.

Figure 12-59 shows the MCSPI overview.

<!-- image -->

Figure 12-59. MCSPI Overview

n represents a valid instance of MCSPI in a domain.

## 12.2.3.1.1 MCSPI Features

The MCSPI modules include the following main features:

- Serial clock with programmable frequency, polarity, and phase for each channel
- Wide selection of MCSPI word lengths, ranging from 4 to 32 bits
- Up to four controller channels, or single channel in peripheral mode
- Controller multichannel mode:
- -Full duplex/half duplex
- -Transmit-only/receive-only/transmit-and-receive modes
- -Flexible input/output (I/O) port controls per channel
- -Programmable clock granularity
- -MCSPI configuration per channel. This means, clock definition, polarity enabling and word width
- Single interrupt line for multiple interrupt source events
- Enable the addition of a programmable start-bit for MCSPI transfer per channel (start-bit mode)
- Supports start-bit write command
- Supports start-bit pause and break sequence
- Programmable shift operations (1-32 bits)
- Programmable timing control between chip select and external clock generation
- Built-in FIFO available for a single channel.

## 12.2.3.1.2 Unsupported Features

## OSPI Not Supported Features

See the Module Integration section for information about unsupported features

## Note

Some features may not be available. See Module Integration for more information.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.2.3.2 MCSPI Environment

This section describes the MCSPI external connections (environment).

## 12.2.3.2.1 Basic MCSPI Pins for Controller Mode

Figure 12-60 shows all of the MCSPI interface signals in controller mode.

<!-- image -->

- A. Direction depends on MCSPI\_CH(i)CONF[16] DPE0, MCSPI\_CH(i)CONF[17] DPE1 and MCSPI\_CH(i)CONF[18] IS bits
- B. j = 0 to 3
- C. The source of the loopback clock is defined by MCU\_CTRL\_MMR\_CFG0\_MCU\_SPI0\_CLKSEL[16] MSTR\_LB\_CLKSEL bit (and the respective register for MCU\_MCSPI1) and MAIN\_CTRL\_MMR\_CFG0\_SPI0\_CLKSEL[16] MSTR\_LB\_CLKSEL bit (and the respective for MCSPIi) in Control Module (CTRL\_MMR) .

## Note

i represents a MCSPI instance. See the device datasheet for available domains and MCSPI instances.

## Figure 12-60. MCSPI Interface Signals in Controller Mode

Table 12-49 describes the MCSPI I/O signals in controller mode.

Table 12-49. MCSPI I/O Signals (Controller Mode)

| Module Pin     | Device Level Signal   | I/O (1)        | Description                                    | Module Pin Reset Value (2)   |
|----------------|-----------------------|----------------|------------------------------------------------|------------------------------|
| MCU_MCSPIi (5) | MCU_MCSPIi (5)        | MCU_MCSPIi (5) | MCU_MCSPIi (5)                                 | MCU_MCSPIi (5)               |
| SPICLK         | MCU_SPIi (5) _CLK     | O              | MCSPI Serial clock output for controller mode. | HiZ                          |
| SPIDAT[0]      | MCU_SPIi (5) _D0      | O (3)          | MCSPI Data I/O for controller mode.            | HiZ                          |
| SPIDAT[1]      | MCU_SPIi (5) _D1      | I (4)          | MCSPI Data I/O for controller mode.            | HiZ                          |
| SPIEN_[n]      | MCU_SPIi (5) _CSi     | O              | MCSPI Chip-select i output for controller mode | HiZ                          |
| MCSPIi (5)     | MCSPIi (5)            | MCSPIi (5)     | MCSPIi (5)                                     | MCSPIi (5)                   |
| SPICLK         | SPIi (5) _CLK         | O              | MCSPI Serial clock output for controller mode. | HiZ                          |
| SPIDAT[0]      | SPIi (5) _D0          | O (3)          | MCSPI Data I/O for controller mode.            | HiZ                          |
| SPIDAT[1]      | SPIi (5) _D1          | I (4)          | MCSPI Data I/O for controller mode.            | HiZ                          |

## Table 12-49. MCSPI I/O Signals (Controller Mode) (continued)

| Module Pin   | Device Level Signal   | I/O (1)   | Description                                    | Module Pin Reset Value (2)   |
|--------------|-----------------------|-----------|------------------------------------------------|------------------------------|
| SPIEN_[n]    | SPIi (5) _CSi         | O         | MCSPI Chip-select i output for controller mode | HiZ                          |

- (1) I = Input; O = Output
- (2) HiZ = High Impedance
- (3) Example configuration only. Can be configured either as input or as output depending on MCSPI\_CH(i)CONF[18] IS and MCSPI\_CH(i)CONF[16] DPE0.
- (4) Example configuration only. Can be configured either as input or as output depending on MCSPI\_CH(i)CONF[18] IS and MCSPI\_CH(i)CONF[17] DPE1.
- (5) i represents a MCSPI instance. See the device datasheet for available domains and MCSPI instances.

## Note

For SPIi (5) \_CLK and MCU\_SPIi (5) \_CLK signals to work properly, the RXACTIVE bit of the appropriate MCU\_PADCFG\_CTRL\_MMR\_CFG0\_PADCONFIGx/ MAIN\_CTRL\_MMR\_CFG0\_PADCONFIGy registers should be set to 0x1 because of retiming purposes.

## Note

For more information about device level signals (pull-up/down resistors, buffer type, multiplexing and others), see tables Pin Attributes and Pin Multiplexing in the device-specific Datasheet.

## 12.2.3.2.2 Basic MCSPI Pins for Peripheral Mode

Figure 12-61 shows all of the MCSPI interface signals in peripheral mode.

<!-- image -->

- A. Direction depends on MCSPI\_CH(i)CONF[16] DPE0, MCSPI\_CH(i)CONF[17] DPE1 and MCSPI\_CH(i)CONF[18] IS bits
- B. j = 0 to 3

## Note

i represents a MCSPI instance. See the device datasheet for available domains and MCSPI instances.

## Figure 12-61. MCSPI Interface Signals in Peripheral Mode

Table 12-50 describes the MCSPI I/O signals in peripheral mode.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Module Pin     | Device Level Signal   | I/O (1)        | Description                                    | Module Pin Reset Value (1)   |
|----------------|-----------------------|----------------|------------------------------------------------|------------------------------|
| MCU_MCSPI[1-0] | MCU_MCSPI[1-0]        | MCU_MCSPI[1-0] | MCU_MCSPI[1-0]                                 | MCU_MCSPI[1-0]               |
| SPICLK         | MCU_SPIi (5) _CLK     | I              | MCSPI serial clock input for peripheral mode.  | HiZ                          |
| SPIDAT[0]      | MCU_SPIi (5) _D0      | I (2)          | MCSPI Data I/O for peripheral mode.            | HiZ                          |
| SPIDAT[1]      | MCU_SPIi (5) _D1      | O (3)          | MCSPI Data I/O for peripheral mode.            | HiZ                          |
| SPIEN_[n]      | MCU_SPIi (5) _CSi     | I (4)          | MCSPI chip-select i input for peripheral mode. | HiZ                          |
| MCSPI[4-0]     | MCSPI[4-0]            | MCSPI[4-0]     | MCSPI[4-0]                                     | MCSPI[4-0]                   |
| SPICLK         | SPIi (5) _CLK         | I              | MCSPI serial clock input for peripheral mode.  | HiZ                          |
| SPIDAT[0]      | SPIi (5) _D0          | I (2)          | MCSPI Data I/O for peripheral mode.            | HiZ                          |
| SPIDAT[1]      | SPIi (5) _D1          | O (3)          | MCSPI Data I/O for peripheral mode.            | HiZ                          |
| SPIEN_[n]      | SPIi (5) _CSi         | I (4)          | MCSPI chip-select i input for peripheral mode. | HiZ                          |

- (4) The chip-select input in peripheral mode can be selected through the MCSPI\_CH(i)CONF[22-21] SPIENSLV bit field.
- (5) i represents a MCSPI instance. See the device datasheet for available domains and MCSPI instances.

## Note

For SPI[4-0]\_CLK and MCU\_SPI[1-0]\_CLK signals to work properly, the RXACTIVE bit of the appropriate CTRLMMR\_MCU\_PADCONFIGx/ CTRLMMR\_PADCONFIGy registers should be set to 0x1 because of retiming purposes.

## Note

For more information about device level signals (pull-up/down resistors, buffer type, multiplexing and others), see tables Pin Attributes and Pin Multiplexing in the device-specific Datasheet.

## Table 12-50. MCSPI I/O Signals (Peripheral Mode)

## 12.2.3.2.3 MCSPI Protocol and Data Format

The synchronous MCSPI protocol allows a controller device to initiate serial data transfers to a peripheral device. A peripheral select line (SPIEN\_[n]) allows selection of an individual peripheral MCSPI device. Peripheral devices that are not selected do not interfere with MCSPI bus activities.

MCSPI offers the flexibility to modify the following parameters to adapt to the device features:

- Word length

MCSPI supports any MCSPI word ranging from 4 bits to 32 bits long (the MCSPI\_CH(i)CONF[11-7] WL bit field).

MCSPI word length can be changed between transmissions to allow the controller device to communicate with peripheral devices that have different requirements.

- MCSPI enable (SPIEN\_[n], for channel i)

The polarity of the MCSPI enable signals is programmable (the MCSPI\_CH(i)CONF[6] EPOL bit). SPIEN\_[n] signals can be active high or low.

Assertion of the SPIEN\_[n] signals is programmable and can be done manually or automatically. The manual assertion mode is available in single controller mode only. SPIEN\_[n] can be kept active between words with the MCSPI\_CH(i)CONF[20] FORCE bit.

Two consecutive words for two different peripheral devices can go along with active SPIEN\_[n] signals with different polarity.

- Programmable start-bit

In start-bit mode a start-bit is added before the MCSPI word length to indicate how the next MCSPI word must be handled. The start-bit is enabled by setting the MCSPI\_CH(i)CONF[23] SBE bit to 1. The MCSPI\_CH(i)CONF[24] SBPOL bit defines the polarity of the start-bit.

- Programmable MCSPI clock
- -Bit rate

In controller mode, the baud rate of the MCSPI serial clock is programmable using the 50-MHz reference clock (from the device clock management module). Table 12-51 lists the SPICLK bit rates obtained for data transfer when programming the clock divider (the MCSPI\_CH(i)CONF[5-2] CLKD bit field).

Table 12-51. MCSPI Controller Clock Rates

|   Divider | Clock Rate   |
|-----------|--------------|
|         1 | 50 MHz (1)   |
|         2 | 25 MHz (1)   |
|         4 | 12.5 MHz     |
|         8 | 6.25 MHz     |
|        16 | 3.125 MHz    |
|        32 | 1.5625 MHz   |
|        64 | 781.25 kHz   |
|       128 | 390.625 kHz  |
|       256 | ~195 kHz     |
|       512 | ~97.7 kHz    |
|      1024 | ~48.8 kHz    |
|      2048 | ~24.4 kHz    |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## -Polarity and phase

The polarity (the MCSPI\_CH(i)CONF[1] POL bit) and the phase (the MCSPI\_CH(i)CONF[0] PHA bit) of the MCSPI serial clock (SPICLK) are configurable to offer four combinations. Software selects the right combination, depending on the device. See Table 12-52 and Figure 12-62.

Data transfer is not required to update polarity, but it is configuration specific.

- In multi-controller mode POL/PHA is only updated to a channel's settings when a transaction is necessary on that channel.
- In single-controller mode POL/PHA is only updated on CS assertion (assuming channel already enabled), which is now SW-controlled using the FORCE bitfield.

Table 12-52. Phase and Polarity Combinations

|   Polarity (POL) |   Phase (PHA) | MCSPI Mode   | Description                                                      |
|------------------|---------------|--------------|------------------------------------------------------------------|
|                0 |             0 | Mode 0       | SPICLK is inactive low and sampling occurs at the rising edge.   |
|                0 |             1 | Mode 1       | SPICLK is inactive low and sampling occurs at the falling edge.  |
|                1 |             0 | Mode 2       | SPICLK is inactive high and sampling occurs at the falling edge. |
|                1 |             1 | Mode 3       | SPICLK is inactive high and sampling occurs at the rising edge.  |

Figure 12-62. Phase and Polarity Combinations

<!-- image -->

## 12.2.3.2.3.1 Transfer Format

In controller and peripheral modes, the MCSPI drives the data lines when SPIEN\_[n] is asserted.

Each word is transmitted starting with the most-significant bit (MSB).

This section explains the two cases of data transmission determined by the clock phase (PHA) and the type of data transmission using a start-bit (SBE) called the start-bit mode:

- Transmission in mode 0 and mode 2 (PHA = 0)

## Table 12-51. MCSPI Controller Clock Rates (continued)

|   Divider | Clock Rate   |
|-----------|--------------|
|      4096 | ~12.2 kHz    |

<!-- image -->

[www.ti.com](https://www.ti.com/)

When PHA = 0, the first bit of the MCSPI word to transmit (on the controller or the peripheral data output pin) is valid one-half cycle of SPICLK after the assertion of SPIEN\_[n].

Therefore, the first edge of the SPICLK line is used by the controller to sample the first data bit sent by the peripheral. On the same edge, the first data bit sent by the controller is sampled by the peripheral.

On the next SPICLK edge, the received data bit is shifted into the receive shift register and a new data bit is transmitted on the serial data line.

This process continues for a number of pulses on the SPICLK line defined by the MCSPI word length programmed in the controller device, with data being latched on odd-numbered edges and shifted on evennumbered edges, see Figure 12-63.

Figure 12-63. Full-Duplex Transfer Format With PHA = 0

<!-- image -->

- Transmission in mode 1 and mode 3 (PHA = 1)

When PHA = 1, the first bit of the MCSPI word to transmit (on the controller or the peripheral data output pin) is valid on the following SPICLK edge (one-half cycle later). This is the sampling edge for the controller and peripheral. A synchronization delay is added between the activation of SPIEN\_[n] and the first SPICLK edge.

The received data bit is shifted into the shift register on the third SPICLK edge.

This process continues for a number of pulses on the SPICLK line defined by the MCSPI word length programmed in the controller device, with data being latched on even-numbered edges and shifted on odd-numbered edges.

## Note

The minimum synchronization delay is one cycle of SPICLK, if the frequency of SPICLK equals the frequency of MCSPI\_FCLK (MCSPI functional clock) in controller mode. The minimum synchronization delay is one-half cycle of SPICLK, if the frequency of SPICLK is lower than the frequency of MCSPI\_FCLK in the controller and peripheral modes.

- Transmission with a start-bit (SBE = 1)

When the MCSPI\_CH(i)CONF[23] SBE bit is set to 1, a start-bit is added before the MSB to indicate whether the next MCSPI word must be handled as a command or as data.

Figure 12-64 shows an example of a data transfer with an extra start-bit.

<!-- image -->

Figure 12-64. Extended MCSPI Transfer With a Start-Bit (SBE = 1)

<!-- image -->

## 12.2.3.2.4 MCSPI in Controller Mode

Figure 12-65 shows a case in controller mode (full-duplex) where the MCSPI module is connected with two peripheral devices.

<!-- image -->

- A. Direction depends on MCSPI\_CH(i)CONF[16] DPE0, MCSPI\_CH(i)CONF[17] DPE1 and MCSPI\_CH(i)CONF[18] IS bits

Figure 12-65. MCSPI Controller Mode (Full Duplex)

Figure 12-66 shows the controller single mode, which can also be configured in receive-only mode.

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

k = 0 or 1 depending on MCSPI\_CH(i)CONF[16] DPE0, MCSPI\_CH(i)CONF[17] DPE1 and MCSPI\_CH(i)CONF[18] IS bits

Figure 12-66. MCSPI Controller Single Mode (Receive Only)

## 12.2.3.2.5 MCSPI in Peripheral Mode

Figure 12-67 shows a case in peripheral mode (full-duplex).

## Note

Only channel 0 can be configured as peripheral, but the chip-enable signal can be connected to any SPIEN\_[n] pin and then rerouted internally to channel 0 (the MCSPI\_CH0CONF[22-21] SPIENSLV bit field). For more information, see Section 12.2.3.4.4, MCSPI Peripheral Mode .

<!-- image -->

- A. Direction depends on MCSPI\_CH(i)CONF[16] DPE0, MCSPI\_CH(i)CONF[17] DPE1 and MCSPI\_CH(i)CONF[18] IS bits

Figure 12-67. MCSPI Peripheral Mode (Full Duplex)

Figure 12-68 shows the peripheral single mode, which can also be configured in transmit-only mode.

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

k = 0 or 1 depending on MCSPI\_CH(i)CONF[16] DPE0, MCSPI\_CH(i)CONF[17] DPE1 and MCSPI\_CH(i)CONF[18] IS bits

Figure 12-68. MCSPI Peripheral Single Mode (Transmit Only)

## 12.2.3.3 Integration

See the Module Integration section for information about clocks, resets and hardware requests.

## 12.2.3.4 MCSPI Functional Description 12.2.3.4.1 MCSPI Block Diagram

Figure 12-69 shows the MCSPI module.

<!-- image -->

Figure 12-69. MCSPI Block Diagram

## 12.2.3.4.2 MCSPI Reset

The MCSPI module can be reset either by hardware or by software reset. All configuration registers and all state machines are reset by the hardware reset signal (MCSPI\_RST). MCSPI can be reset by software through the MCSPI\_SYSCONFIG[1] SOFTRESET bit. This bit has the same impact on the module as the hardware reset signal. The only exception is that the MCSPI\_SYSCONFIG register is not affected by that software reset.

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

## 12.2.3.4.3 MCSPI Controller Mode 12.2.3.4.3.1 Controller Mode Features

The MCSPI controller mode supports multichannel communication with up to four independent MCSPI communication channel contexts. The MCSPI initiates a data transfer on the data lines (SPIDAT[0] and SPIDAT[1]) and generates clock (SPICLK) and control (SPIEN\_[n]) signals.

Connected to multiple external devices, the MCSPI exchanges data with one MCSPI device at a time through two main modes (available in peripheral mode):

- Two-data-pins interface mode (transmit-and-receive mode for full-duplex transmission)
- Single-data-pin interface mode (recommended for half-duplex transmission)

## Note

There is a fixed chip select line allocation in multichannel controller mode. Channel i is mapped to SPIEN\_[n].

Two DMA request events (read and write) allow synchronized accesses of the DMA controller with the activity of MCSPI.

Three interrupt events can be used for data transmission and reception in controller mode (for more information about interrupts, see Section 12.2.3.4.7.1, Interrupt Events in Controller Mode ).

## 12.2.3.4.3.2 Controller Transmit-and-Receive Mode (Full Duplex)

In full-duplex transmission, data is transmitted (shifted out serially on SPIDAT[0]) and received (shifted in serially on SPIDAT[1]) simultaneously on separate data lines.

The controller transmit-and-receive mode is programmable per channel (the MCSPI\_CH(i)CONF[13-12] TRM bit field).

Channel access to the shift registers for transmission/reception is based on the MCSPI\_TXi transmitter register state, the MCSPI\_RXi receiver register state, and round-robin arbitration.

Channels that meet the following rules are included in the round-robin list of active channels scheduled for transmission and/or reception. The arbiter skips channels that do not meet the rules and searches in the rotation for the next enabled channel.

- Rule 1: Only enabled channels (the MCSPI\_CH(i)CTRL[0] EN bit) can be scheduled for transmission and/or reception.
- Rule 2: If its MCSPI\_TXi transmitter register is not empty (the MCSPI\_CH(i)STAT[1] TXS bit), an enabled channel can be scheduled when the shift register is assigned. If the MCSPI\_TXi register is empty when the shift register is assigned, the TXx\_UNDERFLOW event is activated, and the next enabled channel with new data to transmit is scheduled (see also transmit-only mode).
- Rule 3: An enabled channel can be scheduled if its receive register is not full (the MCSPI\_CH(i)STAT[0] RXS bit) when the shift register is assigned (see also receive-only mode). Therefore, the MCSPI\_RXi register cannot be overwritten. The MCSPI\_IRQSTATUS[3] RX0\_OVERFLOW bit is never set to this mode.

When MCSPI word transfer completes (the MCSPI\_CH(i)STAT[2] EOT bit is set), the updated MCSPI\_TXi register of the next scheduled channel is loaded into the shift register. The serialization (transmit-and-receive) starts depending on the channel communication configuration. When serialization completes, the received data transfers to the channel receive register.

The serial clock (SPICLK) synchronizes shifting and sampling of the information on the two serial data lines (SPIDAT[0] and SPIDAT[1]). Each time a bit transfers out from the controller, 1 bit transfers in from the peripheral.

Figure 12-70 shows an example of a full-duplex system with a controller device on the left and a peripheral device on the right. After eight cycles of the serial clock SPICLK, WordA transfers from the controller to the peripheral. At the same time, WordB transfers from the peripheral to the controller.

<!-- image -->

Figure 12-70. MCSPI Full-Duplex Transmission (Example)

<!-- image -->

## 12.2.3.4.3.3 Controller Transmit-Only Mode (Half Duplex)

The controller transmit-only mode prevents the processor from reading the MCSPI\_RXi register (minimizing data movement) when only transmission is meaningful.

The controller transmit-only mode is programmable per channel (the MCSPI\_CH(i)CONF[13-12] TRM bit field). Transmission starts only after data is loaded into the MCSPI\_TXi register.

Rule 1 and Rule 2, defined in Section 12.2.3.4.3.2, apply in this mode.

Rule 3, defined in Section 12.2.3.4.3.2, does not apply.

In controller transmit-only mode, the MCSPI\_RXi register state FULL does not prevent transmission and the MCSPI\_RXi register is always overwritten with the new MCSPI word. This event is not significant when only transmission is meaningful. Thus, the RX0\_OVERFLOW bit in the MCSPI\_IRQSTATUS register is never set in this mode.

The hardware automatically disables the RX\_FULL interrupt and the DMA read requests.

The transfer status is given by the MCSPI\_CH(i)STAT[2] EOT bit.

## 12.2.3.4.3.4 Controller Receive-Only Mode (Half Duplex)

The controller receive mode prevents the processor from refilling the MCSPI\_TXi register (minimizing data movement) when only reception is meaningful.

The controller receive mode is programmable per channel (the MCSPI\_CH(i)CONF[13-12] TRM bit field).

The controller receive-only mode enables channel scheduling only on the empty state of the MCSPI\_RXi register.

Rule 1 and Rule 3, defined in Section 12.2.3.4.3.2, apply in this mode.

Rule 2, defined in Section 12.2.3.4.3.2, does not apply.

In the controller receive-only mode, software must write dummy data to the MCSPI\_TXi register. Only one dummy write is enough to receive any number of words from the peripheral. Software must ensure that the MCSPI\_TXi register is always full (the TXi\_EMPTY bits of MCSPI\_IRQSTATUS) when receiving. The content of the MCSPI\_TXi register is always loaded into the shift register when the shift register is assigned.

<!-- image -->

[www.ti.com](https://www.ti.com/)

After writing the dummy data to the MCSPI\_TXi register, the TXi\_EMPTY and TXi\_UNDERFLOW bits in the MCSPI\_IRQSTATUS register are never set in receive-only mode.

The MCSPI\_CH(i)STAT[2] EOT bit gives the status of serialization. The RXi\_FULL bits of the MCSPI\_IRQSTATUS register are set when received data is loaded from the shift register to the corresponding MCSPI\_RXi register. The MCSPI\_IRQSTATUS[3] RX0\_OVERFLOW bit is never set in this mode.

## 12.2.3.4.3.5 Single-Channel Controller Mode

When the MCSPI is configured as a controller device with a single enabled channel (MCSPI\_MODULCTRL[2] MS = 0 and MCSPI\_MODULCTRL[0] SINGLE = 1), the assertion of the SPIEN\_[n] signal is optional depending on device connected to the controller. In 3-pin mode (MCSPI\_MODULCTRL[1] PIN34 = 1) the controller starts transmitting data when a write to the MCSPI\_TXi register or the FIFO is performed. In 4-pin mode (MCSPI\_MODULCTRL[1] PIN34 = 0) the assertion and de-assertion of SPIEN\_[n] is controlled by software using the MCSPI\_CH(i)CONF[20] FORCE bit.

## 12.2.3.4.3.5.1 Programming Tips When Switching to Another Channel

When a single channel is enabled and data transfer is ongoing:

- Wait for the MCSPI word transfer to complete (wait until the MCSPI\_CH(i)STAT[2] EOT bit is set to 1) before disabling the current channel and enabling a different channel.
- Disable the current channel, and then enable the other channel.

## 12.2.3.4.3.5.2 Force SPIEN\_[n] Mode

Continuous transfers are allowed manually by keeping the SPIEN\_[n] signal active for successive MCSPI words transfer. Several sequences (configuration/enable/disable of the channel) can be run without deactivating the SPIEN\_[n] line. This mode is supported by all channels and any controller sequence can be used (transmitreceive, transmit-only, receive-only).

Keeping the SPIEN\_[n] active mode is supported when:

- A single channel is used (with the MCSPI\_MODULCTRL[0] SINGLE bit set to 1).
- Transfer parameters are loaded in the configuration register of the appropriate channel (MCSPI\_CH(i)CONF).

The state of the SPIEN\_[n] signal is programmable:

- -Writing 1 to the MCSPI\_CH(i)CONF[20] FORCE bit drives the SPIEN\_[n] line high when the MCSPI\_CH(i)CONF[6] EPOL bit is set to 0. SPIEN\_[n] is driven low when the MCSPI\_CH(i)CONF[6] EPOL bit is set to 1.
- -Writing 0 to the MCSPI\_CH(i)CONF[20] FORCE bit drives the SPIEN\_[n] line low when the MCSPI\_CH(i)CONF[6] EPOL bit is set to 0. SPIEN\_[n] is driven high when the MCSPI\_CH(i)CONF[6] EPOL bit is set to 1.
- A single channel is enabled (the MCSPI\_CH(i)CTRL[0] EN bit is set to 1). The first enabled channel activates the SPIEN\_[n] line.

When the channel is enabled, the SPIEN\_[n] signal activates with the programmed polarity. As in the multichannel controller mode, the transfer start depends on the status of the MCSPI\_TXi register (the MCSPI\_CH(i)STAT[1] TXS bit), the status of the MCSPI\_RXi register (the MCSPI\_CH(i)STAT[1] RXS bit), and the defined mode (the MCSPI\_CH(i)CONF[13-12] TRM bit field) of the channel enabled.

The MCSPI\_CH(i)STAT[2] EOT bit gives the transfer status of each MCSPI word. The RXx\_FULL bit in the MCSPI\_IRQSTATUS register is set when received data is loaded from the shift register to the MCSPI\_RXi register.

A change in the configuration parameters is propagated directly on the MCSPI interface. If the SPIEN\_[n] signal is activated, ensure that the configuration is changed only between MCSPI words to avoid corrupting the current transfer.

## Note

To avoid data corruption, SPIEN\_[n] polarity and SPICLK phase and SPICLK polarity must not be modified when the SPIEN\_[n] signal is activated.

A delay between MCSPI words that requires the connected MCSPI peripheral device to switch from one configuration to another (for instance, from transmit-only to receive-only) must be handled by software.

At the end of the last MCSPI word, the channel must be deactivated (the MCSPI\_CH(i)CTRL[0] EN bit set to 0) and SPIEN\_[n] can be forced to its INACTIVE state using the MCSPI\_CH(i)CONF[20] FORCE bit.

Figure 12-71 and Figure 12-72 show successive transfers with SPIEN\_[n] maintained active low with a different configuration for each MCSPI word in single-data-pin and dual-data-pin interface modes, respectively.

SPIEN[i]

SPICLK

SPIDAT[0]

Word

Word

Word

<!-- image -->

spi-014

Figure 12-71. Continuous Transfers With SPIEN\_[n] Maintained Active (Single-Data-Pin Interface Mode)

<!-- image -->

spi-015

Figure 12-72. Continuous Transfers With SPIEN\_[n] Maintained Active (Dual-Data-Pin Interface Mode)

Note

The SPIEN\_[n] signal can be maintained active via software using the MCSPI\_CH(i)CONF[20] FORCE bit only when the MCSPI\_MODULCTRL[0] SINGLE bit is set to 0x1.

## 12.2.3.4.3.5.3 Turbo Mode

Turbo mode improves the throughput of the MCSPI interface when a single channel is enabled by allowing transfers until the shift register and the MCSPI\_RXi register are full. Turbo mode is time saving when a transfer exceeds two words. This mode is programmable per channel (through the MCSPI\_CH(i)CONF[9] TURBO bit).

When several channels are enabled, the TURBO bit has no effect and the channel access to the shift registers remains as previously described.

In turbo mode, Rule 1 and Rule 2 apply, but Rule 3 does not (see Section 12.2.3.4.3.2, Controller Transmitand-Receive Mode (Full Duplex) ). An enabled channel can be scheduled if its receive register is full (the MCSPI\_CH(i)STAT[0] RXS bit) when the shift-register is assigned until the shift register is full.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

The MCSPI\_RXi register cannot be overwritten in turbo mode. Consequently, the MCSPI\_IRQSTATUS[3] RX0\_OVERFLOW bit is never set in this mode.

## 12.2.3.4.3.6 Start-Bit Mode

In start-bit mode, an extended bit is added before the MCSPI word to indicate whether the next MCSPI word must be handled as a command or as data. This feature is available only in controller mode. Start-bit mode cannot be used at the same time as turbo mode and/or force SPIEN\_[n] mode. In this case, only one channel can be used; round-robin arbitration is not possible.

This mode is programmable per channel by setting the MCSPI\_CH(i)CONF[23] SBE bit to 1. The polarity of the extended bit is programmable per channel. When the MCSPI\_CH(i)CONF[24] SBPOL bit is set to 0, the MCSPI word must be handled as a command. When the MCSPI\_CH(i)CONF[24] SBPOL bit is set to 1, the MCSPI word must be handled as data. Moreover, start-bit polarity can be changed dynamically during start-bit transfer without disabling the channel for reconfiguration; in this case, users must configure the MCSPI\_CH(i)CONF[24] SBPOL bit before writing the MCSPI word to be transmitted to the TX register.

## 12.2.3.4.3.7 Chip-Select Timing Control

The chip-select (CS) timing control is available only in controller mode with automatic CS generation (the MCSPI\_MODULCTRL[0] SINGLE bit set to 0) to add a programmable delay between CS assertion and first clock edge, or CS removal and last clock edge. This option is available only in 4-pin mode when MCSPI\_MODULCTRL[1] PIN34 set to 0.

This mode is programmable per channel through the MCSPI\_CH(i)CONF[26-25] TCS0 bit field.

Figure 12-73 shows the CS SPIEN timing controls.

<!-- image -->

Figure 12-73. CS SPIEN Timing Controls

## Note

Because of the design implementation for transfers using a clock divider ratio set to 1 (clock bypassed), a half cycle must be added to the value between CS assertion and the first clock edge with PHA = 1 or between CS removal and the last clock edge with PHA = 0.

## 12.2.3.4.3.8 Programmable MCSPI Clock (SPICLK)

In controller mode, the baud rate of the MCSPI serial clock is programmable.

FRATIO = SPICLK frequency (FOUT) division ratio

THIGH = SPICLK high time period

TLOW = SPICLK low time period

T\_ref = MCSPI\_FCLK period

THIGH\_REF = MCSPI\_FCLK high time period

TLOW\_REF = MCSPI\_FCLK low time period

If the CLKG bit is set to 1; FRATIO = EXTCLK concatenated with CLKD + 1.

<!-- image -->

An internal reference clock, SPICLKREF, is used as input of a programmable divider (the MCSPI\_CH(i)CONF[5-2] CLKD bit field) to generate the bit rate of the serial output clock SPICLK. Table 12-53 summarizes the supported divisor values.

Table 12-53. MCSPI Controller Clock Rates

| Divider                                 | Clock Rate   |
|-----------------------------------------|--------------|
| 1                                       | 50 MHz (1)   |
| 2                                       | 25 MHz (1)   |
| 4                                       | 12.5 MHz     |
| 8                                       | 6.25 MHz     |
| 16                                      | 3.125 MHz    |
| 32                                      | 1.5625 MHz   |
| 64                                      | 781.25 kHz   |
| 128                                     | ~390 kHz     |
| 256                                     | ~195 kHz     |
| 512                                     | ~97.7 kHz    |
| 1024                                    | ~48.8 kHz    |
| 2048                                    | ~24.4 kHz    |
| 4096                                    | ~12.2 kHz    |
| 8192 and higher: Division not supported | -            |

## 12.2.3.4.3.8.1 Clock Ratio Granularity

By default, the clock division ratio is defined by the MCSPI\_CH(i)CONF[5-2] CLKD bit field with power-of-2 granularity leading to a clock division in the range 1 to 4096; in this case, the duty cycle is always 50 percent. With the MCSPI\_CH(i)CONF[29] CLKG bit, clock division granularity can be changed to one clock cycle; in that case the MCSPI\_CH(i)CTRL[15-8] EXTCLK bit field is concatenated with the MCSPI\_CH(i)CONF[5-2] CLKD bit field to give a 12-bit-wide division ratio in the range 1 to 4096.

When granularity is one clock cycle (the CLKG bit set to 1), for the odd value of the clock ratio, the clock high level lasts one clock cycle more than the low level, depending on the MCSPI\_CH(i)CONF[1] POL and MCSPI\_CH(i)CONF[0] PHA bits (see Table 12-54).

Table 12-54. CLKSPIO High/Low Time Computation

| Clock Ratio F RATIO   | CLKSPIO High Time       | CLKSPIO Low Time        |
|-----------------------|-------------------------|-------------------------|
| 1                     | T HIGH_REF              | T LOW_REF               |
| Even >= 2             | T_ref * (F RATIO /2)    | T_ref * (F RATIO /2)    |
| Odd >= (POL = PHA)    | T_ref * (F RATIO - 1)/2 | T_ref * (F RATIO + 1)/2 |
| Odd >= (POL =! PHA)   | T_ref * (F RATIO + 1)/2 | T_ref * (F RATIO - 1)/2 |

## Note

<!-- image -->

[www.ti.com](https://www.ti.com/)

For odd ratio values, the duty cycle is calculated as follows:

Duty\_cycle = (1 - 1/FRATIO)/2

Table 12-55 shows examples of clock granularity with a clock source frequency of 50 MHz.

## Table 12-55. Clock Granularity Examples

| EXTCLK   |   CLKD |   CLKG |   F RATIO | PHA   | POL   |   T HIGH (ns) |   T LOW (ns) |   T PERIOD (ns) | Duty Cycle   |   F OUT (MHz) |
|----------|--------|--------|-----------|-------|-------|---------------|--------------|-----------------|--------------|---------------|
| X        |      0 |      0 |         1 | X     | X     |          10.0 |         10.0 |            20.0 | 50-50        |            50 |
| X        |      1 |      0 |         2 | X     | X     |          20.0 |         20.0 |            40.0 | 50-50        |            25 |
| X        |      2 |      0 |         4 | X     | X     |          40.0 |         40.0 |            80.0 | 50-50        |          12.5 |
| X        |      3 |      0 |         8 | X     | X     |          80.0 |         80.0 |           160.0 | 50-50        |           6.2 |
| 0        |      0 |      1 |         1 | X     | X     |          10.0 |         10.0 |            20.0 | 50-50        |            50 |
| 0        |      1 |      1 |         2 | X     | X     |          20.0 |         20.0 |            40.0 | 50-50        |            25 |
| 0        |      2 |      1 |         3 | 1     | 0     |          40.0 |         20.0 |            60.0 | 66-33        |          16.6 |
| 0        |      2 |      1 |         3 | 1     | 1     |          20.0 |         40.0 |            60.0 | 33-66        |          16.6 |
| 0        |      3 |      1 |         4 | X     | X     |          40.0 |         40.0 |            80.0 | 50-50        |          12.5 |
| 5        |      0 |      1 |        81 | 1     | 0     |         820.0 |        800.0 |          1620.0 | 50.6-49.4    |         0.617 |
| 5        |      7 |      1 |        88 | X     | X     |         880.0 |        880.0 |          1760.0 | 50-50        |         0.568 |

## 12.2.3.4.4 MCSPI Peripheral Mode

To select the MCSPI peripheral mode, set the MCSPI\_MODULCTRL[2] MS bit.

A MCSPI peripheral device can be connected to up to four external MCSPI controller devices but handles transactions with one MCSPI controller device at a time.

In peripheral mode, the MCSPI initiates data transfer on the data lines (SPIDAT[0] and SPIDAT[1]) when it is selected by an active control signal (SPIEN\_[n]) and receives an MCSPI clock (SPICLK) from the external MCSPI controller device. Only channel 0 can be configured as a peripheral but through the MCSPI\_CH0CONF\_0[22-21] SPIENSLV bit field any of the SPIEN\_[n] signals can be used to select the MCSPI module. In peripheral mode and when the MCSPI\_MODULCTRL[1] PIN34 is set to 0x0 (default behaviour), the MCSPI uses the edge of SPIEN\_[n] to detect word length. For this reason, SPIEN\_[n] must become inactive between each word.

When the MCSPI\_MODULCTRL[1] PIN34 is set to 0x0, the MCSPI does not support SPIEN\_[n] active between MCSPI words. In this case, the MCSPI uses the edge to detect word length.

When the MCSPI\_MODULCTRL[1] PIN34 is set to 0x1, a multiword transfer can be performed without needing the external MCSPI controller to deactivate SPIEN\_[n] between each word as in this case the MCSPI module works in 3-pin peripheral mode and SPIEN\_[n] is not needed.

## 12.2.3.4.4.1 Dedicated Resources

Only channel 0 can be enabled in peripheral mode.

Figure 12-74 shows an example of four peripherals wired on a single controller device.

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

spi-017

- A. Direction depends on MCSPI\_CH(i)CONF[16] DPE0, MCSPI\_CH(i)CONF[17] DPE1 and MCSPI\_CH(i)CONF[18] IS bits

Figure 12-74. Example of MCSPI Peripheral With One Controller and Multiple Peripheral Devices on Channel 0

Channel 0 in peripheral mode has the following resources:

- Its own channel enable, programmable with the MCSPI\_CH0CTRL[0] EN bit. This channel must be enabled before transmission and reception.
- For this mode, the peripheral-select signal can be detected on any of the SPIEN\_[n] ports. This is programmable with the MCSPI\_CH0CONF[22-21] SPIENSLV bit field.
- Its own transmitter register, MCSPI\_TX0, on top of the common transmit shift register. If the MCSPI\_TX0 register is empty, the MCSPI\_CH0STAT[1] TXS bit is set. If MCSPI is selected by an external controller (the active signal on the SPIEN\_[n] port assigned to channel 0), the MCSPI\_TX0 register content of channel 0 is always loaded into the shift register, whether its content is updated or not. The MCSPI\_TX0 register must be loaded before MCSPI is selected by a controller.
- Its own receiver register, MCSPI\_RX0, on top of the common receive shift register. If the MCSPI\_RX0 register is full, the MCSPI\_CH0STAT[0] RXS bit is set.

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Note

The MCSPI\_TXi and MCSPI\_RXi registers are not used. Reading from or writing to a channel register other than channel 0 has no effect.

- Its own communication configuration with the following parameters through the MCSPI\_CH0CONF:
- -Transmit and receive modes, programmable with the TRM field
- -Interface mode (two data pins or single data pin) and data pins assignment, both programmable with the IS and DPE bits. (The MCSPI modules are in peripheral mode after reset and must be properly configured for the modules to act in controller mode.)
- -MCSPI word length, programmable with the WL bit
- -SPIEN\_[n] polarity, programmable with the EPOL bit
- -SPICLK polarity, programmable with the POL bit
- -SPICLK phase, programmable with the PHA bit

The SPICLK frequency of a transfer is controlled by the external MCSPI controller connected to the MCSPI peripheral device. The MCSPI\_CH0CONF[5-2] CLKD bit field is not used in peripheral mode.

## Note

The configuration of the channel can be loaded in the MCSPI\_CH0CONF only when the channel is disabled.

- Two DMA request events, read and write, synchronize read/write accesses of the DMA controller with the activity of MCSPI. DMA requests are asserted using the MCSPI\_CH0CONF[15] DMAR bit for reading and the MCSPI\_CH0CONF[14] DMAW bit for writing.
- Four interrupt events (see Section 12.2.3.4.7.2, Interrupt Events in Peripheral Mode ).

## 12.2.3.4.4.2 Peripheral Transmit-and-Receive Mode

The peripheral receive mode is programmable (set the MCSPI\_CH0CONF[13-12] TRM bit field to 0x0).

In peripheral transmit-and-receive mode, the MCSPI\_TX0 register must be loaded before MCSPI is selected by an external MCSPI controller device.

After a channel is enabled, transmission and reception proceed with interrupt and DMA request events.

The MCSPI\_TX0 register content is always loaded in the shift register whether it is updated or not. The event TX0\_UNDERFLOW is activated accordingly and does not prevent transmission.

When the MCSPI word transfer completes (the MCSPI\_CH0STAT[2] EOT bit is set to 1), the received data is transferred to the channel receive register.

To use MCSPI as a peripheral transmit-only device, the RX0\_FULL and RX0\_OVERFLOW interrupts and DMA read requests must be disabled due to the state of the MCSPI\_RX0 register (see Section 12.2.3.4.7.2, Interrupt Events in Peripheral Mode ).

## 12.2.3.4.4.3 Peripheral Transmit-Only Mode

The peripheral transmit-only mode is programmable (set the MCSPI\_CH0CONF[13-12] TRM bit field to 0x2) and avoids the requirement for the processor to read the MCSPI\_RX0 register (minimizing data movement) only when transmission is meaningful.

To use the MCSPI as a peripheral transmit-only device, the RX0\_FULL and RX0\_OVERFLOW interrupts and DMA read requests must be disabled due to the state of the MCSPI\_RX0 register.

When the MCSPI word transfer completes, the MCSPI\_CH0STAT[2] EOT bit is set.

Figure 12-75 shows a half-duplex system with a controller device on the left and a transmit-only peripheral device on the right. Each time a bit transfers out from the peripheral, 1 bit transfers in the controller. After eight cycles of the serial clock SPICLK, WordB transfers from the peripheral to the controller.

<!-- image -->

<!-- image -->

spi-018

k = 0 or 1 depending on MCSPI\_CH(i)CONF[16] DPE0, MCSPI\_CH(i)CONF[17] DPE1 and MCSPI\_CH(i)CONF[18] IS bits

Figure 12-75. MCSPI Half-Duplex Transmission (Transmit-Only Peripheral)

## 12.2.3.4.4.4 Peripheral Receive-Only Mode

The peripheral receive mode is programmable (set the MCSPI\_CH0CONF[13-12] TRM bit field to 0x1).

In receive-only mode, the MCSPI\_TX0 register must be loaded before the MCSPI is selected by an external MCSPI controller device. The MCSPI\_TX0 register content is always loaded into the shift register whether it is updated or not. The TX0\_UNDERFLOW event is activated accordingly and does not prevent transmission.

When the MCSPI word transfer completes (the MCSPI\_CH0STAT[2] EOT bit is set to 1), the received data is transferred to the channel receive register.

To use the MCSPI as a peripheral receive-only device, the TX0\_EMPTY and TX0\_UNDERFLOW interrupts and the DMA write requests must be disabled due to the state of the MCSPI\_TX0 register.

For a full-duplex transmission, the serial clock (SPICLK) synchronizes shifting and sampling of the information on the single serial data line. For full duplex, two data lines are required. If SPICLK synchronizes on a single serial data line, the data line should be half-duplex.

Figure 12-76 shows a half-duplex system with a controller device on the left and a receive-only peripheral device on the right. Each time a bit transfers out from the controller, 1 bit transfers in from the peripheral. After eight cycles of the serial clock SPICLK, WordA transfers from the controller to the peripheral.

<!-- image -->

www.ti.com spi-019

<!-- image -->

k = 0 or 1 depending on MCSPI\_CH(i)CONF[16] DPE0, MCSPI\_CH(i)CONF[17] DPE1 and MCSPI\_CH(i)CONF[18] IS bits

Figure 12-76. MCSPI Half-Duplex Transmission (Receive-Only Peripheral)

## 12.2.3.4.5 MCSPI 3-Pin or 4-Pin Mode

Depending on targeted application the MCSPI interface can be configured to use 3 or 4 pins through the MCSPI\_MODULCTRL[1] PIN34 bit. If this bit is set to 0, MCSPI is in 4-pin mode using the SPICLK, SPIDAT[0], SPIDAT[1] and SPIEN\_[n] signals. If PIN34 is set to 1 the controller is in 3-pin mode and SPIEN\_[n] is not used. In this mode all options related to chip select management are useless (EPOL, FORCE and TCS0 bits of MCSPI\_CH(i)CONF). 3-pin and 4-pin operation applies to both controller and peripheral modes.

## 12.2.3.4.6 MCSPI FIFO Buffer Management

The MCSPI controller has a built-in 64-byte buffer to unload the DMA or interrupt handler and improve data throughput.

This buffer can be used by only one channel at a time and is selected by setting the MCSPI\_CH(i)CONF[28] FFER or MCSPI\_CH(i)CONF[27] FFEW bit to 1. If several channels are selected and several FIFO enable bit fields are set to 1, the controller forces the buffer not to be used; the driver must set only one FIFO enable bit field.

The buffer can be used in the following modes:

- Controller or peripheral mode
- Transmit-only, receive-only, or transmit-and-receive mode
- Single channel or turbo mode, or normal round-robin mode. In round-robin mode the buffer is used by only one channel.

Every word length (MCSPI\_CH(i)CONF[11-7] WL) is supported.

In transmit-and-receive mode, the buffer can be used in transmit (see Figure 12-77) or receive (see Figure 12-78) directions, or in both directions. If only one direction is chosen in transmit-and-receive mode, the full buffer is used for this direction. In both directions, the buffer is split into two halves, one for each direction (see Figure 12-79).

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

spi-022

Figure 12-79. Buffer Used for Transmit and Receive Directions

Two levels (MCSPI\_XFERLEVEL[5-0] AEL and MCSPI\_XFERLEVEL[13-8] AFL) rule the buffer management. The granularity of these levels is 1 byte; it is not aligned with the MCSPI word length. The driver must set these values as a multiple of the MCSPI word length defined in WL. Table 12-56 lists the number of bytes written in the FIFO, depending on the word length.

Table 12-56. FIFO Writes, Word Length Relationship

|                                     | MCSPI Word Length (WL)   | MCSPI Word Length (WL)   | MCSPI Word Length (WL)   |
|-------------------------------------|--------------------------|--------------------------|--------------------------|
|                                     | 3 ≤ WL≤ 7                | 8 ≤ WL ≤ 15              | 16 ≤ WL ≤ 31             |
| Number of bytes written in the FIFO | 1 byte                   | 2 bytes                  | 4 bytes                  |

<!-- image -->

[www.ti.com](https://www.ti.com/)

The FIFO buffer pointers are reset when the corresponding channel is enabled or the FIFO configuration changes.

## 12.2.3.4.6.1 Buffer Almost Full

The MCSPI\_XFERLEVEL[15-8] AFL bit field is needed when the buffer is used to receive an MCSPI word from a peripheral (the MCSPI\_CH(i)CONF[28] FFER bit must be set to 1). It defines the almost-full buffer status. See Figure 12-80.

When the FIFO pointer reaches this level, an interrupt or a DMA request is sent to the processor to enable the system to read AFL + 1 bytes from the receive register.

## Note

AFL + 1 must correspond to a multiple value of the MCSPI\_CH(i)CONF[11-7] WL bit field.

When DMA is used, the request is de-asserted after the first receive register read.

No new request is asserted again as long as the system has not performed the correct number of read accesses.

Figure 12-80. Buffer Almost Full Level (AFL)

<!-- image -->

## Note

The MCSPI\_IRQSTATUS register bits are not available in DMA mode. In DMA mode, the request is asserted on the same conditions as the MCSPI\_IRQSTATUS RXi\_FULL flag.

## 12.2.3.4.6.2 Buffer Almost Empty

The MCSPI\_XFERLEVEL[7-0] AEL bit field is needed when the buffer is used to transmit an MCSPI word to a peripheral (the MCSPI\_CH(i)CONF[27] FFEW bit must be set to 1). It defines the almost-empty buffer status. See Figure 12-81.

When the FIFO pointer does not reach this level, an interrupt or a DMA request is sent to the processor to enable the system to write AEL + 1 bytes to the transmit register.

## Note

AEL + 1 must correspond to a multiple value of the MCSPI\_CH(i)CONF[11-7] WL bit field.

When DMA is used, the request is de-asserted after the first transmit register write.

No new request is asserted again as long as the system has not performed the correct number of write accesses.

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

## Note

The MCSPI\_IRQSTATUS register bits are not available in DMA mode. In DMA mode, the request is asserted on the same conditions as the MCSPI\_IRQSTATUS TXi\_EMPTY flag.

## 12.2.3.4.6.3 End of Transfer Management

When the FIFO buffer is enabled for a channel, the user must previously configure in the MCSPI\_XFERLEVEL register the AEL and AFL levels and especially the MCSPI\_XFERLEVEL[31-16] WCNT bit field to define the number of MCSPI words to be transferred using the FIFO before enabling the channel.

This counter lets the controller stop the transfer correctly after a defined number of MCSPI word transfers. If WNCT is set to 0x0000, the counter is not used and the user must stop the transfer manually by disabling the channel; in this case, the user does not know how many MCSPI transfers have been done. For received words, software must poll the MCSPI\_CH(i)STAT[5] RXFFE bit and read the MCSPI\_RXi receive register to empty the FIFO buffer.

When the end-of-word count interrupt is generated (the MCSPI\_IRQSTATUS[17] EOW bit is set), the user can disable the channel and poll the MCSPI\_CH(i)STAT[5] RXFFE bit to know the last MCSPI words in the FIFO buffer and read them.

No new request is asserted as long as the system has not performed the correct number of write accesses.

## 12.2.3.4.6.4 Multiple MCSPI Word Access

The processor has the ability to perform multiple MCSPI word access to the receive or transmit registers within a single 32-bit interface access by setting the MCSPI\_MODULCTRL[7] MOA to 1 under specific conditions:

- The channel selected has the FIFO enable.
- Only FIFO sense enabled support the kind of access.
- MCSPI\_MODULCTRL[7] MOA is set to 1.
- Only 32-bit interface access and data width can be performed to receive or transmit registers, for other kind of access the processor must de-assert MCSPI\_MODULCTRL[7] MOA bit.
- The level MCSPI\_XFERLEVEL[7-0] AEL and MCSPI\_XFERLEVEL[15-8] AFL must be 32-bit aligned, it means that AEL[0] = AEL[1] = 1 or AFL[0] = AFL[1] = 1.
- If MCSPI\_XFERLEVEL[31-16] WCNT is used it must be configured according to MCSPI word length.
- The word length of MCSPI words allows to perform multiple MCSPI access, that means that MCSPI\_CH(i)CONF[11-7] WL is &lt;16.

The number of MCSPI word access depends on MCSPI word length:

<!-- image -->

- 3 ≤ WL ≤ 7, MCSPI word length smaller or equal to byte length, 4 MCSPI words accessed per 32-bit interface read/write. If word count is used (MCSPI\_XFERLEVEL[31-16] WCNT), set the bit field to WCNT[0] = WCNT[1] = 0.
- 8 ≤ WL ≤ 15, MCSPI word length greater than byte or equal to 16-bit length, 2 MCSPI words accessed per 32-bit interface read/write. If word count is used (MCSPI\_XFERLEVEL[31-16] WCNT]), set the bit field to WCNT[0] = 0.
- 16 ≤ WL Multiple MCSPI word access is not applicable.

## 12.2.3.4.6.5 First MCSPI Word Delay

Figure 12-82 shows the MCSPI controller ability to delay the first MCSPI word transfer to give time for system to complete some parallel processes or fill the FIFO in order to improve transfer bandwidth. This delay is applied only on first MCSPI word after MCSPI channel enabled and first write in transmit register. It is based on output clock frequency.

This option is meaningful in controller mode and single channel mode asserted through MCSPI\_MODULCTRL[0] SINGLE.

Figure 12-82. Controller Single Channel Initial Delay

<!-- image -->

Few delay values are available: No delay, 4/8/16/32 MCSPI cycles.

Its accuracy is half cycle in clock bypass mode and depends on clock polarity and phase.

## 12.2.3.4.7 MCSPI Interrupts

Each channel can issue interrupt events.

Each interrupt event has status bits in the MCSPI\_IRQSTATUS register (RXi\_FULL, TXi\_UNDERFLOW, TXi\_EMPTY, etc.) (where x = 0, 3) that indicate whether service is required. Each status bit has an interrupt enable bit (a mask) in the MCSPI\_IRQENABLE register (RXi\_FULL\_ENABLE, TXi\_UNDERFLOW\_ENABLE, TXi\_EMPTY\_ENABLE, etc.).

When an interrupt occurs and a mask is later applied on it, the interrupt line is not asserted again, even if the interrupt source is not serviced.

The MCSPI supports interrupt-driven and polling operations.

## 12.2.3.4.7.1 Interrupt Events in Controller Mode

In controller mode, the interrupt events related to the state of the MCSPI\_TXi register are TXi\_EMPTY and TXi\_UNDERFLOW. The interrupt event related to the state of the MCSPI\_RXi register is RXi\_FULL.

## 12.2.3.4.7.1.1 TXx\_EMPTY

The TXx\_EMPTY event is activated when a channel is enabled and its MCSPI\_TXi register is empty (transient event). Enabling a channel automatically triggers this event, except in controller receive-only mode (see Section 12.2.3.4.3.4, Controller Receive-Only Mode ). When the FIFO buffer is enabled (the MCSPI\_CH(i)CONF[27] FFEW bit is set to 1), the MCSPI\_IRQSTATUS TXi\_EMPTY bit is set as soon as there is enough space in the buffer to write a number of bytes defined by the MCSPI\_XFERLEVEL[5-0] AEL bit field.

The MCSPI\_TXi register must be loaded with data to remove the source of the interrupt; the MCSPI\_IRQSTATUS TXi\_EMPTY interrupt status bit must be cleared for interrupt line deassertion (if the event is enabled as the interrupt source).

When FIFO is enabled, no new TXi\_EMPTY event is asserted as long as the processor has not performed the number of writes into the MCSPI\_TXi register defined by the MCSPI\_XFERLEVEL[5-0] AEL bit field. The processor must perform the correct number of writes.

## 12.2.3.4.7.1.2 TXx\_UNDERFLOW

The event TXx\_UNDERFLOW is activated when the channel is enabled and if the MCSPI\_TXi register or the FIFO is empty (not updated with new data) when an external controller device starts a data transfer with the MCSPI (transmit and receive).

The TXi\_UNDERFLOW is a harmless warning in controller mode.

To avoid having a TXi\_UNDERFLOW event at the beginning of a transmission, the TXi\_UNDERFLOW event is not activated when no data has been loaded into the MCSPI\_TXi register, because the channel is enabled. To avoid having a TXx\_UNDERFLOW event, the MCSPI\_TXi register must seldom be loaded.

The MCSPI\_IRQSTATUS TXi\_UNDERFLOW interrupt status bit must be cleared for interrupt line deassertion (if the event is enabled as the interrupt source).

## 12.2.3.4.7.1.3 RXx\_ FULL

The RXx\_FULL event is activated when a channel is enabled and the MCSPI\_RXi register becomes filled (transient event). When the FIFO buffer is enabled (the MCSPI\_CH(i)CONF[28] FFER bit is set to 1), RXi\_ FULL is asserted as soon as the number of bytes held in the FIFO to be read reaches the MCSPI\_XFERLEVEL[13-8] AFL threshold.

The MCSPI\_RXi register must be read to remove the source of the interrupt; the MCSPI\_IRQSTATUS RXi\_FULL interrupt status bit must be cleared for interrupt line deassertion (if the event is enabled as the interrupt source).

When FIFO is enabled, no new RXi\_FULL event is asserted as long as the processor has not performed AFL + 1 reads into MCSPI\_RXi. The processor must perform the correct number of reads.

## 12.2.3.4.7.1.4 End Of Word Count

The MCSPI\_IRQSTATUS[17] EOW event (end of word count) is activated when the channel is enabled and configured to use the built-in FIFO. This interrupt is raised when the controller performs the number of transfers defined in the MCSPI\_XFERLEVEL[31-16] WCNT bit field. If WCNT is set to 0x0000, the counter is not enabled and this interrupt is not generated.

The end of word count interrupt also indicates that the MCSPI transfer is halted on the channel using the FIFO buffer as soon as MCSPI\_XFERLEVEL[31-16] WCNT is not reloaded and the channel is not re-enabled.

The MCSPI\_IRQSTATUS[17] EOW interrupt status bit must be cleared for interrupt line deassertion (if the event is enabled as the interrupt source).

## 12.2.3.4.7.2 Interrupt Events in Peripheral Mode

In peripheral mode, the interrupt events related to the state of the MCSPI\_TXi register are TX0\_EMPTY and TX0\_UNDERFLOW. The interrupt events related to the state of the MCSPI\_RXi are RX0\_FULL

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

and RX0\_OVERFLOW (channels 1, 2, and 3 do not have a receiver overflow status bit). See the MCSPI\_IRQSTATUS register.

## 12.2.3.4.7.2.1 TXx\_EMPTY

The TXi\_EMPTY event is activated when a channel is enabled and its MCSPI\_TXi register is empty. Enabling the channel automatically raises this event. If the FIFO buffer is enabled (the MCSPI\_CH(i)CONF[27] FFEW bit is set to 1), the TXx\_EMPTY event is asserted as soon as there is enough space in buffer to write a number of bytes defined by the MCSPI\_XFERLEVEL[5-0] AEL bit field.

The MCSPI\_TXi register must be loaded with data to remove the source of the interrupt; the MCSPI\_IRQSTATUS TXi\_EMPTY interrupt status bit must be cleared for interrupt line deassertion (if the event is enabled as the interrupt source).

When FIFO is enabled, no new TXi\_EMPTY event is asserted as long as the processor has not performed the number of writes into the MCSPI\_TXi register defined by MCSPI\_XFERLEVEL[5-0] AEL bit field. The processor must perform the correct number of writes.

## 12.2.3.4.7.2.2 TXx\_UNDERFLOW

The TXx\_UNDERFLOW event is activated when a channel is enabled and if the MCSPI\_TXi register is empty (not updated with new data) when an external controller device starts a data transfer with the MCSPI (transmit and receive).

When FIFO is enabled, the data emitted while the underflow event is raised is not the last data written in the FIFO but the next data in the FIFO (an old transmitted value or a dummy data in the FIFO has been reset).

TXx\_UNDERFLOW indicates an error (data loss) in peripheral mode.

To avoid having a TXi\_UNDERFLOW event at the beginning of a transmission, the TXi\_UNDERFLOW event is not activated when no data has been loaded into the MCSPI\_TXi register because the channel is enabled.

The MCSPI\_IRQSTATUS TXx\_UNDERFLOW interrupt status bit must be cleared for interrupt line deassertion (if the event is enabled as the interrupt source).

## 12.2.3.4.7.2.3 RXx\_FULL

The RXx\_FULL event is activated when a channel is enabled and the MCSPI\_RXi register is being filled (transient event). When the FIFO buffer is enabled (the MCSPI\_CH(i)CONF[28] FFER bit is set to 1), RXi\_FULL is asserted as soon as the number of bytes held in the buffer to read defined by the MCSPI\_XFERLEVEL[13-8] AFL bit field.

The MCSPI\_RXi register must be read to remove the source of the interrupt; the MCSPI\_IRQSTATUS RXi\_FULL interrupt status bit must be cleared for interrupt line deassertion (if the event is enabled as the interrupt source).

When FIFO is enabled, no new RXi\_FULL event is asserted as long as the processor has not performed AFL + 1 reads into MCSPI\_RXi. The processor must perform the correct number of reads.

## 12.2.3.4.7.2.4 RX0\_OVERFLOW

The RX0\_OVERFLOW event is activated in peripheral mode in transmit-and-receive mode or receive-only mode when a channel is enabled and the MCSPI\_RXi register or FIFO is full when a h MCSPI word is received. The MCSPI\_RXi register is always overwritten with the new MCSPI word. If the FIFO is enabled, data within the FIFO are overwritten; it must be considered as corrupted. The RX0\_OVERFLOW event should not appear in peripheral mode using the FIFO.

The RX0\_OVERFLOW event indicates an error (data loss) in peripheral mode.

The MCSPI\_IRQSTATUS[3] RX0\_OVERFLOW interrupt status bit must be cleared for interrupt line deassertion (if the event is enabled as the interrupt source).

## 12.2.3.4.7.2.5 End Of Word Count

The MCSPI\_IRQSTATUS[17] EOW event (end of word count) is activated when the channel is enabled and configured to use the built-in FIFO. This interrupt is raised when the controller performs the number of transfers defined in the MCSPI\_XFERLEVEL[31-16] WCNT bit field. If WCNT is set to 0x0000, the counter is not enabled and this interrupt is not generated.

The end of word count interrupt also indicates that the MCSPI transfer is halted on the channel using the FIFO buffer as soon as WCNT is not reloaded and the channel is not re-enabled.

The MCSPI\_IRQSTATUS[17] EOW interrupt status bit must be cleared for interrupt line deassertion (if the event is enabled as the interrupt source).

## 12.2.3.4.7.3 Interrupt-Driven Operation

An interrupt enable bit in the MCSPI\_IRQENABLE register can be set to enable each event to generate interrupt requests when the corresponding event occurs. Status bits are automatically set by hardware logic conditions.

When an event occurs (the single interrupt line is asserted), the processor must:

1. Read the MCSPI\_IRQSTATUS register to identify which event occurred.
2. Read the MCSPI\_RXi register that corresponds to the event to remove the source of an RXi\_FULL event or write into the MCSPI\_TXi register that corresponds to the event to remove the source of a TXi\_EMPTY event. No action is required to remove the source of the TXi\_ UNDERFLOW and RX0\_OVERFLOW events.
3. Set the corresponding bit of the MCSPI\_IRQSTATUS register to 1 to clear an interrupt status and then release the interrupt line.

The interrupt status bit must always be reset after channel enabling and before events are enabled as interrupt sources.

## 12.2.3.4.7.4 Polling

When the interrupt capability of an event is disabled in the MCSPI\_IRQENABLE register, the interrupt line is not asserted, but the status bits in the MCSPI\_IRQSTATUS register can be polled by software to detect when the corresponding event occurs.

## Once the expected event occurs:

- RXx\_FULL: To remove the source of the event, the processor must read the corresponding MCSPI\_RXi register.
- TXx\_EMPTY: To remove the source of the event, the processor must write into the corresponding MCSPI\_TXi register.
- TXx\_UNDERFLOW and RX0\_OVERFLOW: No action is required to remove the source of the event.

To clear an interrupt, set the corresponding status bit of the MCSPI\_IRQSTATUS register to 1. This does not affect the interrupt line state.

## 12.2.3.4.8 MCSPI DMA Requests

Each MCSPI channel, if enabled, can issue DMA requests. There are two DMA request lines per MCSPI channel (one for read and one for write).

The DMA read request line is asserted when the MCSPI channel is enabled and new data is available in the receive register of the MCSPI channel. A DMA read request can be individually masked with the MCSPI\_CH(i)CONF[15] DMAR bit. The DMA read request line is de-asserted when reading of the MCSPI\_RXi register of the MCSPI channel completes.

The DMA write request line is asserted when the MCSPI channel is enabled and the MCSPI\_TXi register of the MCSPI channel is empty. A DMA write request can be individually masked with the MCSPI\_CH(i)CONF[14] DMAW bit. The DMA write request line is de-asserted when loading of the MCSPI\_TXi register of the channel completes.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.2.3.4.9 MCSPI Power Saving Management

Power consumption can be optimized by switching off internal clocks (interface and functional clock) when there is no activity.

## 12.2.3.4.9.1 Normal Mode

In normal mode, internal MCSPI module clocks are automatically switched off (autogated) when there is no activity in peripheral or controller mode.

Autogating of the module interface clock and functional clock occurs when the following conditions are met:

- The MCSPI\_SYSCONFIG[0] AUTOIDLE bit is set.
- In controller mode, there is no data to transmit or receive in all channels.
- In peripheral mode, the MCSPI is not selected by the external controller and there are no register accesses.

Autogating of the module interface clock and functional clock stops when the following conditions are met:

- In controller mode, an internal access occurs.
- In peripheral mode, an internal access occurs or the MCSPI is selected by the external controller.

## 12.2.3.4.9.2 Idle Mode

## Note

Some of the MCSPI features described in this section may not be supported on this family of devices. For more information, see MCSPI Not Supported Features .

At the power management level, when all conditions to shut off the MCSPI\_FCLK or MCSPI\_ICLK clocks are met, the corresponding LPSC asserts a clock stop request to the MCSPI. Although this procedure is completely hardware-oriented and out of software control, the method in which the MCSPI module acknowledges the clock stop request can be configured through the MCSPI\_SYSCONFIG[4-3] SIDLEMODE bit field.

The settings of the SIDLEMODE bit field and the related acknowledgement modes are:

- Force-idle mode (the MCSPI\_SYSCONFIG[4-3] SIDLEMODE bit field is set to 0x0): The MCSPI module acknowledges unconditionally the clock stop request, regardless of its internal operations. This mode must be used carefully in this case because it does not prevent the loss of data when the clock is switched off.
- No-idle mode (the SIDLEMODE bit field is set to 0x1): The MCSPI never acknowledges the clock stop request and is safe from a module point of view because it ensures that the clocks remain active. However, it is not efficient to save power because it does not allow shut off of MCSPI\_FCLK and MCSPI\_ICLK.
- Smart-idle mode (the SIDLEMODE bit field is set to 0x2): The MCSPI acknowledges the clock stop request, depending on its internal activity. MCSPI acknowledges the shut off of MCSPI\_FCLK and MCSPI\_ICLK only when all pending transactions, IRQs, or DMA requests are treated. This is the best approach for efficient system power management.

When configured in smart-idle mode, the MCSPI also offers an additional feature to control gating of MCSPI\_FCLK or MCSPI\_ICLK. The MCSPI\_SYSCONFIG[9-8] CLOCKACTIVITY bit field determines which clock shuts down (MCSPI\_FCLK, MCSPI\_ICLK, neither clock, or both clocks).

The setting of the CLOCKACTIVITY bit field is used internally to the MCSPI to determine on which part of the module the conditions to acknowledge the clock stop request are tested. For example, if MCSPI\_FCLK is not shut off on clock stop request, the MCSPI considers only MCSPI\_ICLK and the associated pending activities before acknowledging the request.

Some MCSPI features are associated with MCSPI\_ICLK and others with MCSPI\_FCLK. Using the CLOCKACTIVITY bit field with the smart-idle mode ensures that the features associated with the clock that remains active are always enabled, even if MCSPI acknowledges the clock stop request.

## 12.2.3.4.9.2.1 Force-Idle Mode

Force-idle mode is enabled and exited as follows:

<!-- image -->

- Force-idle mode is enabled when the MCSPI\_SYSCONFIG[4-3] SIDLEMODE bit field is set to 0x0.
- -In force-idle mode, the MCSPI responds unconditionally to the clock stop request by de-asserting unconditionally the interrupt and DMA request lines, if asserted.
- -The transition from normal mode to idle mode does not affect the interrupt event bits of the MCSPI\_IRQSTATUS register.
- -In force-idle mode, because the module must be disabled, the interrupt and DMA request lines are likely de-asserted. The interface clock and MCSPI clock provided to the MCSPI can be switched off.
- -A clock stop request during an MCSPI data transfer can lead to an unexpected and unpredictable result. Software must avoid such a request.

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.2.3.5 MCSPI Programming Guide

This section describes the low-level hardware programming sequences for the configuration and use of the MCSPI module.

## 12.2.3.5.1 MCSPI Global Initialization

## 12.2.3.5.1.1 Surrounding Modules Global Initialization

This section identifies the requirements for initializing the surrounding modules when the MCSPI module is to be used for the first time after a device reset. This initialization of surrounding modules is based on the integration and environment of the MCSPI. For further information, see MCSPI Integration and MCSPI Environment .

Table 12-57 lists the information on the global initialization of the surrounding modules.

## Table 12-57. Global Initialization of Surrounding Modules

| Surrounding Modules       | Comments                                                                                                                                                                           |
|---------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| COMPUTE_CLUSTER0          | Device INTCs must be configured to enable the interrupt request generation. For information about enabling COMPUTE_CLUSTER0 interrupts and if this applicable, see Interrupts .    |
| MCU_M4FSS0_CORE0          | Device INTCs must be configured to enable the interrupt request generation. For information about enabling MCU_M4FSS0_CORE0 interrupts and if this is applicable, see Interrupts . |
| R5FSS0/1_CORE0/1          | Device INTCs must be configured to enable the interrupt request generation. For information about enabling R5FSS0/1_CORE0/1 interrupts and if this is applicable, see Interrupts . |
| PRUSS                     | Device INTCs must be configured to enable the interrupt request generation. For information about enabling PRUSS interrupts and if this is applicable, see Interrupts .            |
| PDMA0 and PDMA1           | Device INTCs must be configured to enable the interrupt request generation.                                                                                                        |
| MCU_PLLCTRL0 and PLLCTRL0 | PLL controller's configuration must be done to enable the module clocks. For more information, see Clocking .                                                                      |

## 12.2.3.5.1.2 MCSPI Global Initialization

## 12.2.3.5.1.2.1 Main Sequence - MCSPI Global Initialization

The procedure in Table 12-58 can be used to initialize MCSPI when performing software reset.

## Table 12-58. MCSPI Global Initialization

| Step                                                                          | Register/Bit Field/Programming Model   | Value   |
|-------------------------------------------------------------------------------|----------------------------------------|---------|
| Perform a software reset.                                                     | MCSPI_SYSCONFIG[1] SOFTRESET           | 1       |
| Wait until reset is finished?                                                 | MCSPI_SYSSTATUS[0] RESETDONE           | =1      |
| Configure static settings (such as SPI controller or peripheral) as required. | MCSPI_MODULCTRL[8-0]                   | 0x-     |
| Write MCSPI_SYSCONFIG                                                         | MCSPI_SYSCONFIG                        | 0x-     |

## 12.2.3.5.2 MCSPI Operational Mode Configuration

## 12.2.3.5.2.1 MCSPI Operational Modes

The selection of the working mode is done with the MCSPI\_CH(i)CONF register.

## Table 12-59. MCSPI Receive Mode Initialization

| Step                                                                                        | Register/Bit Field/Programming Model   | Value   |
|---------------------------------------------------------------------------------------------|----------------------------------------|---------|
| Set receive mode for the channel.                                                           | MCSPI_CH(i)CONF[13-12] TRM             | 0x1     |
| Configure SPI clock polarity/phase, clock divider, word length, and others for the channel. | MCSPI_CH(i)CONF                        | 0x-     |
| Reset the status bits.                                                                      | MCSPI_IRQSTATUS                        | 0x0     |

## Table 12-60. MCSPI Transmit Mode Initialization

| Step                               | Register/Bit Field/Programming Model   | Value   |
|------------------------------------|----------------------------------------|---------|
| Set transmit mode for the channel. | MCSPI_CH(i)CONF[13-12] TRM             | 0x2     |

## Table 12-60. MCSPI Transmit Mode Initialization (continued)

<!-- image -->

| Step                                                                                        | Register/Bit Field/Programming Model   | Value   |
|---------------------------------------------------------------------------------------------|----------------------------------------|---------|
| Configure SPI clock polarity/phase, clock divider, word length, and others for the channel. | MCSPI_CH(i)CONF                        | 0x-     |
| Reset the status bits.                                                                      | MCSPI_IRQSTATUS                        | 0x0     |

## Table 12-61. MCSPI Transmit-and-Receive Mode Initialization

| Step                                                                                        | Register/Bit Field/Programming Model   | Value   |
|---------------------------------------------------------------------------------------------|----------------------------------------|---------|
| Set transmit and receive mode for the channel.                                              | MCSPI_CH(i)CONF[13-12] TRM             | 0x0     |
| Configure SPI clock polarity/phase, clock divider, word length, and others for the channel. | MCSPI_CH(i)CONF                        | 0x-     |
| Reset the status bits.                                                                      | MCSPI_IRQSTATUS                        | 0x0     |

## 12.2.3.5.2.1.1 Common Transfer Sequence

MCSPI module allows the transfer of one or several words, according to different modes:

- CONTROLLER Normal, CONTROLLER Turbo, PERIPHERAL
- TRANSMIT-RECEIVE, TRANSMIT-ONLY, RECEIVE-ONLY
- Write and Read requests: Interrupts, DMA
- SPIEN\_[n] lines assertion/deassertion: automatic, manual

For all these sequences, the host process contains the main process and the interrupt routines.

The interrupt routines are called on the interrupt signals or by an internal call if the module is used in polling mode.

Table 12-62 represents the main sequence which is common to all transfers.

In multi-channel controller mode, the sequences of different channels can be run simultaneously.

## Table 12-62. Common Transfer Sequence (Main Process)

| Step                                                     | Register/Bit Field/Programming Model                     | Value   |
|----------------------------------------------------------|----------------------------------------------------------|---------|
| Write MCSPI_IRQSTATUS to reset channel status bits       | MCSPI_IRQSTATUS[channel i bits]                          | 0b1111  |
| Write MCSPI_IRQENABLE to enable interrupts               | MCSPI_IRQENABLE                                          | 0x-     |
| Write MCSPI_CH(i)CONF to configure the channel           | MCSPI_CH(i)CONF                                          | 0x-     |
| Start the channel                                        | MCSPI_CH(i)CTRL[0] EN                                    | 1       |
| Wait for the first write request (TX empty or DMA write) | Wait for the first write request (TX empty or DMA write) |         |
| Write the transmitter register with data                 | MCSPI_TXi                                                | 0x-     |
| Wait for the host event for end of transfer              | Wait for the host event for end of transfer              |         |
| Stop the channel                                         | MCSPI_CH(i)CTRL[0] EN                                    | 0       |

## 12.2.3.5.2.1.2 End of Transfer Sequences

The end of transfer depends on the transfer mode. Table 12-63 summarizes the type of end of transfer per transfer mode and gives a reference to the appropriate section for details.

## Table 12-63. End of Transfer Sequences

|                    |                          | TRANSMIT-AND-RECEIVE       | TRANSMIT-AND-RECEIVE       | TRANSMIT-ONLY                | TRANSMIT-ONLY                | RECEIVE-ONLY                 | RECEIVE-ONLY                  |
|--------------------|--------------------------|----------------------------|----------------------------|------------------------------|------------------------------|------------------------------|-------------------------------|
|                    |                          | INTERRUPT                  | DMA                        | INTERRUPT                    | DMA                          | INTERRUPT                    | DMA                           |
| CONTROL LER Normal | End of transfer sequence | See Section 12.2.3.5.2.1.3 | See Section 12.2.3.5.2.1.3 | See Section 12.2.3.5.2.1.4.1 | See Section 12.2.3.5.2.1.4.2 | See Section 12.2.3.5.2.1.5.1 | See Section 12.2.3.5.2.1.5. 2 |
| CONTROL LER Normal | Minimum number of word   | 1                          | 1                          | 1                            | 1                            | 1                            | 2                             |
| CONTROL LER Normal | DMA transfer size        |                            | N                          |                              | N                            |                              | N-1                           |

<!-- image -->

[www.ti.com](https://www.ti.com/)

Table 12-63. End of Transfer Sequences (continued)

|                   |                          | TRANSMIT-AND-RECEIVE       | TRANSMIT-AND-RECEIVE       | TRANSMIT-ONLY                | TRANSMIT-ONLY                | RECEIVE-ONLY                 | RECEIVE-ONLY                  |
|-------------------|--------------------------|----------------------------|----------------------------|------------------------------|------------------------------|------------------------------|-------------------------------|
|                   |                          | INTERRUPT                  | DMA                        | INTERRUPT                    | DMA                          | INTERRUPT                    | DMA                           |
| CONTROL LER Turbo | End of transfer sequence | See Section 12.2.3.5.2.1.3 | See Section 12.2.3.5.2.1.3 | See Section 12.2.3.5.2.1.4.1 | See Section 12.2.3.5.2.1.4.2 | See Section 12.2.3.5.2.1.6.1 | See Section 12.2.3.5.2.1.6. 2 |
| CONTROL LER Turbo | Minimum number of word   | 1                          | 1                          | 1                            | 1                            | 2                            | 3                             |
| CONTROL LER Turbo | DMA transfer size        |                            | N                          |                              | N                            |                              | N-2                           |
| PERIPHER AL       | End of transfer sequence | See Section 12.2.3.5.2.1.3 | See Section 12.2.3.5.2.1.3 | See Section 12.2.3.5.2.1.4.1 | See Section 12.2.3.5.2.1.4.2 | See Section 12.2.3.5.2.1.7   | See Section 12.2.3.5.2.1.7    |
| PERIPHER AL       | Minimum number of word   | 1                          | 1                          | 1                            | 1                            | 1                            | 1                             |
| PERIPHER AL       | DMA transfer size        |                            | N                          |                              | N                            | N                            | N                             |

The transfer to execute has a size of N words.

The different sequences can be merged in one process to manage transfers of several types. The end of transfer sequences are described from the start of the channel.

In these sequences, some soft variables are used:

- write\_count = 0
- read\_count = 0
- channel\_enable = FALSE
- last\_transfer = FALSE
- last\_request = FALSE

They are initialized before starting the channel.

## 12.2.3.5.2.1.3 Transmit-and-Receive (Controller and Peripheral)

If the requests are configured in DMA, write\_count and read\_count are assigned with 'N' when the DMA handlers have completed their 'N' CBASS0 accesses.

Table 12-64. Transmit-and-Receive (Controller and Peripheral) (Main Process)

| Step                                        | Register/Bit Field/Programming Model   |   Value |
|---------------------------------------------|----------------------------------------|---------|
| Start the channel                           | MCSPI_CH(i)CTRL[0] EN                  |       1 |
| Wait for write_count = N AND read_count = N |                                        |         |
| Stop the channel                            | MCSPI_CH(i)CTRL[0] EN                  |       0 |

## Table 12-65. Transmit-and-Receive (Controller and Peripheral) (Interrupt Routine)

| Step                                               | Register/Bit Field/Programming Model   | Value   |
|----------------------------------------------------|----------------------------------------|---------|
| Read MCSPI_IRQSTATUS                               | MCSPI_IRQSTATUS                        | 0x-     |
| Write MCSPI_IRQSTATUS to reset channel status bits | MCSPI_IRQSTATUS[channel i bits]        | 0b1111  |
| IF: TXi_EMPTY                                      |                                        |         |
| Write the transmitter register with data           | MCSPI_TXi                              | 0x-     |
| Increment write_count +1                           |                                        |         |
| IF: RXi_FULL                                       |                                        |         |
| Read the receiver register                         | MCSPI_RXi                              |         |
| Increment read_count +1                            |                                        |         |
| ENDIF                                              |                                        |         |

## 12.2.3.5.2.1.4 Transmit-Only (Controller and Peripheral)

## 12.2.3.5.2.1.4.1 Based on Interrupt Requests

## Table 12-66. Transmit-Only With Interrupts (Controller and Peripheral) (Main Process)

| Step                            | Register/Bit Field/Programming Model   | Value   |
|---------------------------------|----------------------------------------|---------|
| Start the channel               | MCSPI_CH(i)CTRL[0] EN                  | 1       |
| Wait until last transfer = TRUE |                                        |         |
| Wait for end of transfer        | MCSPI_CH(i)STAT[2] EOT                 | =1      |
| Stop the channel                | MCSPI_CH(i)CTRL[0] EN                  | 0       |

## Table 12-67. Transmit-Only With Interrupts (Controller and Peripheral) (Interrupt Routine)

| Step                                               | Register/Bit Field/Programming Model   | Value   |
|----------------------------------------------------|----------------------------------------|---------|
| Read MCSPI_IRQSTATUS                               | MCSPI_IRQSTATUS                        | 0x-     |
| Write MCSPI_IRQSTATUS to reset channel status bits | MCSPI_IRQSTATUS[channel i bits]        | 0b1111  |
| IF: TXx_EMPTY AND write_count < N                  |                                        |         |
| Write the transmitter register with data           | MCSPI_TXi                              | 0x-     |
| Increment write_count +1                           |                                        |         |
| ELSEIF: write_count ≥ N                            |                                        |         |
| last_transfer = TRUE                               |                                        |         |
| ENDIF                                              |                                        |         |

## 12.2.3.5.2.1.4.2 Based on DMA Write Requests

When the DMA handler has completed its 'N' CBASS0 accesses, write\_count is assigned with 'N'.

## Table 12-68. Transmit-Only With DMA (Controller and Peripheral) (Main Process)

| Step                            | Register/Bit Field/Programming Model   | Value   |
|---------------------------------|----------------------------------------|---------|
| Start the channel               | MCSPI_CH(i)CTRL[0] EN                  | 1       |
| Wait until write_count = N      |                                        |         |
| Disable DMA write request       | MCSPI_CH(i)CONF[14] DMAW               | 0       |
| Wait until last_transfer = TRUE |                                        |         |
| Wait for end of transfer        | MCSPI_CH(i)STAT[2] EOT                 | =1      |
| Stop the channel                | MCSPI_CH(i)CTRL[0] EN                  | 0       |

## Table 12-69. Transmit-Only With DMA (Controller and Peripheral) (Interrupt Routine)

| Step                                               | Register/Bit Field/Programming Model   | Value   |
|----------------------------------------------------|----------------------------------------|---------|
| Read MCSPI_IRQSTATUS                               | MCSPI_IRQSTATUS                        | 0x-     |
| Write MCSPI_IRQSTATUS to reset channel status bits | MCSPI_IRQSTATUS[channel i bits]        | 0b1111  |

IF:

TXi\_EMPTY

AND

last\_transfer = TRUE

ENDIF

## 12.2.3.5.2.1.5 Controller Normal Receive-Only

12.2.3.5.2.1.5.1 Based on Interrupt Requests

## Table 12-70. Receive-Only With Interrupt (Controller Normal) (Main Process)

| Step                           | Register/Bit Field/Programming Model   | Value   |
|--------------------------------|----------------------------------------|---------|
| Start the channel              | MCSPI_CH(i)CTRL[0] EN                  | 1       |
| Wait until last_request = TRUE |                                        |         |
| Stop the channel               | MCSPI_CH(i)CTRL[0] EN                  | 0       |
| Read the receiver register     | MCSPI_RXi                              | 0x-     |

write\_count = N

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 12-70. Receive-Only With Interrupt (Controller Normal) (Main Process) (continued)

| Step                                                                             | Register/Bit Field/Programming Model                                             | Value                                                                            |
|----------------------------------------------------------------------------------|----------------------------------------------------------------------------------|----------------------------------------------------------------------------------|
| Increment read_count +1                                                          | Increment read_count +1                                                          | Increment read_count +1                                                          |
| Table 12-71. Receive-Only With Interrupt (Controller Normal) (Interrupt Routine) | Table 12-71. Receive-Only With Interrupt (Controller Normal) (Interrupt Routine) | Table 12-71. Receive-Only With Interrupt (Controller Normal) (Interrupt Routine) |
| Step                                                                             | Register/Bit Field/Programming Model                                             | Value                                                                            |
| Read MCSPI_IRQSTATUS                                                             | MCSPI_IRQSTATUS                                                                  | 0x-                                                                              |
| Write MCSPI_IRQSTATUS to reset channel status bits                               | MCSPI_IRQSTATUS[channel i bits]                                                  | 0b1111                                                                           |
| IF: RXi_FULL AND read_count = N - 1                                              | IF: RXi_FULL AND read_count = N - 1                                              | IF: RXi_FULL AND read_count = N - 1                                              |
| last_request = TRUE                                                              | last_request = TRUE                                                              | last_request = TRUE                                                              |
| ELSEIF: read_count ≠ N - 1                                                       | ELSEIF: read_count ≠ N - 1                                                       | ELSEIF: read_count ≠ N - 1                                                       |
| Read the receiver register                                                       | MCSPI_RXi                                                                        | 0x-                                                                              |
| Increment read_count +1                                                          | Increment read_count +1                                                          | Increment read_count +1                                                          |
| ENDIF                                                                            | ENDIF                                                                            | ENDIF                                                                            |

## 12.2.3.5.2.1.5.2 Based on DMA Read Requests

When the DMA handler has completed its 'N-1' CBASS0 accesses, read\_count is assigned with 'N-1'.

## Table 12-72. Receive-Only With DMA (Controller Normal) (Main Process)

| Step                            | Register/Bit Field/Programming Model   | Value   |
|---------------------------------|----------------------------------------|---------|
| Start the channel               | MCSPI_CH(i)CTRL[0] EN                  | 1       |
| Wait until read_count = N - 1   |                                        |         |
| Disable DMA read request        | MCSPI_CH(i)CONF[15] DMAR               | 0       |
| Wait until last_transfer = TRUE |                                        |         |
| Stop the channel                | MCSPI_CH(i)CTRL[0] EN                  | 0       |
| Read the receiver register      | MCSPI_RXi                              | 0x-     |
| Increment read_count +1         |                                        |         |

## Table 12-73. Receive-Only With DMA (Controller Normal) (Interrupt Routine)

| Step                                               | Register/Bit Field/Programming Model   | Value   |
|----------------------------------------------------|----------------------------------------|---------|
| Read MCSPI_IRQSTATUS                               | MCSPI_IRQSTATUS                        | 0x-     |
| Write MCSPI_IRQSTATUS to reset channel status bits | MCSPI_IRQSTATUS[channel i bits]        | 0b1111  |
| IF: RXi_FULL AND read_count = N                    |                                        |         |
| last_transfer = TRUE                               |                                        |         |
| ENDIF                                              |                                        |         |

12.2.3.5.2.1.6 Controller Turbo Receive-Only

12.2.3.5.2.1.6.1 Based on Interrupt Requests

## Table 12-74. Receive-Only With Interrupt (Controller Turbo) (Main Process)

| Step                              | Register/Bit Field/Programming Model   | Value   |
|-----------------------------------|----------------------------------------|---------|
| Start the channel                 | MCSPI_CH(i)CTRL[0] EN                  | 1       |
| Wait until channel_enable = TRUE  |                                        |         |
| Wait until last_transfer = TRUE   |                                        |         |
| Wait for end of transfer          | MCSPI_CH(i)STAT[2] EOT                 | =1      |
| Stop the channel                  | MCSPI_CH(i)CTRL[0] EN                  | 0       |
| Wait until channel_enable = FALSE |                                        |         |

<!-- image -->

## Table 12-75. Receive-Only With Interrupt (Controller Turbo) (Interrupt Routine)

| Step                                               | Register/Bit Field/Programming Model   | Value   |
|----------------------------------------------------|----------------------------------------|---------|
| Read MCSPI_IRQSTATUS                               | MCSPI_IRQSTATUS                        | 0x-     |
| Write MCSPI_IRQSTATUS to reset channel status bits | MCSPI_IRQSTATUS[channel i bits]        | 0b1111  |
| IF: RXi_FULL                                       |                                        |         |
| IF: read_count = N - 2                             |                                        |         |
| last_transfer = TRUE                               |                                        |         |
| Wait until channel_enable = FALSE                  |                                        |         |
| ENDIF                                              |                                        |         |
| IF: read_count < N                                 |                                        |         |
| Read the receiver register                         | MCSPI_RXi                              | 0x-     |
| Increment read_count +1                            |                                        |         |
| ENDIF                                              |                                        |         |
| ENDIF                                              |                                        |         |

## 12.2.3.5.2.1.6.2 Based on DMA Read Requests

When the DMA handler has completed its 'N-2' CBASS0 accesses read\_count is assigned with 'N-2'.

## Table 12-76. Receive-Only With DMA (Controller Turbo) (Main Process)

| Step                              | Register/Bit Field/Programming Model   | Value   |
|-----------------------------------|----------------------------------------|---------|
| Start the channel                 | MCSPI_CH(i)CTRL[0] EN                  | 1       |
| Wait until channel_enable = TRUE  |                                        |         |
| Wait until read_count = TRUE      |                                        |         |
| Disable DMA read request          | MCSPI_CH(i)CONF[15] DMAR               | 0       |
| Wait until last_transfer = TRUE   |                                        |         |
| Wait for end of transfer          | MCSPI_CH(i)STAT[2] EOT                 | =1      |
| Stop the channel                  | MCSPI_CH(i)CTRL[0] EN                  | 0       |
| Wait until channel_enable = FALSE |                                        |         |

## Table 12-77. Receive-Only With DMA (Controller Turbo) (Interrupt Routine)

| Step                                               | Register/Bit Field/Programming Model   | Value   |
|----------------------------------------------------|----------------------------------------|---------|
| Read MCSPI_IRQSTATUS                               | MCSPI_IRQSTATUS                        | 0x-     |
| Write MCSPI_IRQSTATUS to reset channel status bits | MCSPI_IRQSTATUS[channel i bits]        | 0b1111  |
| IF: RXi_FULL                                       |                                        |         |
| IF: read_count = N - 2                             |                                        |         |
| last_transfer = TRUE                               |                                        |         |
| Wait until channel_enable = FALSE                  |                                        |         |
| ENDIF                                              |                                        |         |
| IF: read_count < N                                 |                                        |         |
| Read the receiver register                         | MCSPI_RXi                              | 0x-     |
| Increment read_count +1                            |                                        |         |
| ENDIF                                              |                                        |         |
| ENDIF                                              |                                        |         |

## 12.2.3.5.2.1.7 Peripheral Receive-Only

If the requests are configured in DMA, read\_count is assigned with 'N' when the DMA handler has completed its 'N' CBASS0 accesses.

<!-- image -->

[www.ti.com](https://www.ti.com/)

Step

Start the channel

Wait until read\_count = N

Stop the channel

## Table 12-78. Receive-Only (Peripheral) (Main Process)

Register/Bit Field/Programming Model

MCSPI\_CH(i)CTRL[0] EN

MCSPI\_CH(i)CTRL[0] EN

## Table 12-79. Receive-Only (Peripheral) (Interrupt Routine)

Value

1

0

| Step                                               | Register/Bit Field/Programming Model   | Value   |
|----------------------------------------------------|----------------------------------------|---------|
| Read MCSPI_IRQSTATUS                               | MCSPI_IRQSTATUS                        | 0x-     |
| Write MCSPI_IRQSTATUS to reset channel status bits | MCSPI_IRQSTATUS[channel i bits]        | 0b1111  |
| IF: RXi_FULL                                       |                                        |         |
| Read the receiver register                         | MCSPI_RXi                              | 0x-     |
| Increment read_count +1                            |                                        |         |
| ENDIF                                              |                                        |         |

## 12.2.3.5.2.1.8 Transfer Procedures With FIFO

These flows describe the transfer with FIFO.

The MCSPI module allows the transfer of one or several words, according to different modes:

- CONTROLLER Normal, CONTROLLER Turbo, PERIPHERAL
- TRANSMIT-RECEIVE, TRANSMIT-ONLY, RECEIVE-ONLY
- Write and Read requests: IRQ, DMA

For all these flows, the host process contains the main process and the interrupt routine. This routine is called on the IRQ signals or by an internal call if the module is used in polling mode.

For more information, see Section 12.2.3.4.6, MCSPI FIFO Buffer Management .

## Table 12-80. FIFO Mode Common Sequence (Controller) (Main Process)

| Step                                               | Register/Bit Field/Programming Model   | Value   |
|----------------------------------------------------|----------------------------------------|---------|
| Write MCSPI_IRQSTATUS to reset channel status bits | MCSPI_IRQSTATUS                        | 1       |
| Write MCSPI_IRQENABLE to enable interrupts         | MCSPI_IRQENABLE                        | 1       |
| Write MCSPI_CH(i)CONF to configure the channel     | MCSPI_CH(i)CONF                        | 0x-     |
| Write MCSPI_XFERLEVEL                              | MCSPI_XFERLEVEL                        | 0x-     |
| Start the channel                                  | MCSPI_CH(i)CTRL[0] EN                  | 1       |
| IF: Receive only                                   |                                        |         |
| Wait for the write request (TX empty or DMA write) |                                        |         |
| Write for the transmitter register with data       | MCSPI_TXi                              | 0x-     |
| ENDIF                                              |                                        |         |
| Wait for the host event for end of transfer        |                                        |         |
| Stop the channel                                   | MCSPI_CH(i)CTRL[0] EN                  | 0       |

## 12.2.3.5.2.1.8.1 Common Transfer Sequence in FIFO Mode

This flow describes the host sequence for a transfer of any type defined in Section 12.2.3.5.2.1.8, Transfer Procedures With FIFO .

In multi-channel, only one channel can use the FIFO.

Before enabling the FIFO for a channel (MCSPI\_CH(i)CONF[28] FFER and MCSPI\_CH(i)CONF[27] FFEW bits), the host must check that the FIFO is not enabled for another channel, even if these channels are not used.

In transmit-and-receive mode, the FIFO can be enabled for write or read request only, without FIFO for the other request.

<!-- image -->

In Peripheral mode, the channel 0 only can be activated. The correct SPIEN line is chosen in MCSPI\_CH0CONF[22-21] SPIENSLV bits.

The MCSPI module can start the transfer only when the first write request has been released by writing the MCSPI\_TXi register, even in receive-only mode (only one write request occurs in this case).

## 12.2.3.5.2.1.8.2 End of Transfer Sequences in FIFO Mode

Table 12-81 summarizes the type of end of transfer per transfer mode and gives a reference to the appropriate section for details.

Table 12-81. End of Transfer Sequences in FIFO Mode

| Word count   | TRANSMIT AND RECEIVE   | TRANSMIT-ONLY    | RECEIVE-ONLY     |
|--------------|------------------------|------------------|------------------|
| Yes          | See Figure 12-83       | See Figure 12-85 | See Figure 12-86 |
| No           | See Figure 12-84       | See Figure 12-85 | See Figure 12-87 |

The end of transfer sequences are described from the start of the channel.

In these sequences, some soft variables are used:

- write\_count = N
- read\_count = N
- last\_request = FALSE

They are initialized before starting the channel.

## 12.2.3.5.2.1.8.3 Transmit-and-Receive With Word Count

Figure 12-83 shows the flow of a transfer in transmit-and-receive mode, with word count.

<!-- image -->

www.ti.com mcspi\_025

<!-- image -->

Figure 12-83. FIFO Mode Transmit-and-Receive With Word Count (Controller)

## 12.2.3.5.2.1.8.4 Transmit-and-Receive Without Word Count

Figure 12-84 shows the flow of a transfer in transmit-and-receive mode, without word count.

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

mcspi\_026

Figure 12-84. FIFO Mode Transmit-and-Receive Without Word Count (Controller)

## 12.2.3.5.2.1.8.5 Transmit-Only

Figure 12-85 shows the flow of a transfer in transmit-only mode, with or without word count. The difference between word count enabled or not is just on the condition after starting the channel:

- word count enable: wait for EOW interrupt

- word count disable: wait for write\_count = 0

<!-- image -->

www.ti.com mcspi\_027

<!-- image -->

Figure 12-85. FIFO Mode Transmit-Only (Controller)

## 12.2.3.5.2.1.8.6 Receive-Only With Word Count

Figure 12-86 shows the flow of a transfer in receive-only mode, with word count.

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

mcspi\_028

Figure 12-86. FIFO Mode Receive-Only With Word Count (Controller)

## 12.2.3.5.2.1.8.7 Receive-Only Without Word Count

Figure 12-87 shows the flow of a transfer in receive-only mode, with word count.

<!-- image -->

www.ti.com mcspi\_029

<!-- image -->

Figure 12-87. FIFO Mode Receive-Only Without Word Count (Controller)

12.2.3.5.2.1.9 Common Transfer Procedures Without FIFO - Polling Method

12.2.3.5.2.1.9.1 Receive-Only Procedure - Polling Method

Table 12-82 lists the receive-only procedure using the polling method.

Table 12-82. Receive-Only Procedure - Polling Method

| Step                                         | Register/Bit Field/Programming Model   | Value   |
|----------------------------------------------|----------------------------------------|---------|
| Configure the channel according to the mode. | See Table 12-59.                       |         |
| Start the channel.                           | MCSPI_CH(i)CTRL[0] EN                  | 1       |
| Wait for end-of-transfer.                    | MCSPI_CH(i)STAT[2] EOT                 | =1      |
| Read the receiver register.                  | MCSPI_RXi                              | 0x-     |

<!-- image -->

## Table 12-82. Receive-Only Procedure - Polling Method (continued)

| Step                                          | Register/Bit Field/Programming Model   |   Value |
|-----------------------------------------------|----------------------------------------|---------|
| Stop the channel if no more data is expected. | MCSPI_CH(i)CTRL[0] EN                  |       0 |

## 12.2.3.5.2.1.9.2 Receive-Only Procedure - Interrupt Method

Table 12-83 lists the receive-only procedure using the interrupt method.

## Table 12-83. Receive-Only Procedure - Interrupt Method

| Step                                               | Register/Bit Field/Programming Model   | Value   |
|----------------------------------------------------|----------------------------------------|---------|
| Configure the channel according to the mode.       | See Table 12-59.                       |         |
| Start the channel.                                 | MCSPI_CH(i)CTRL[0] EN                  | 1       |
| Enable the interrupt for the receiver register.    | MCSPI_IRQENABLE[2] RX_FULL_ENABLE      | 1       |
| Wait for interrupt.                                |                                        |         |
| Read the status register.                          | MCSPI_IRQSTATUS[2] RX_FULL             | 1       |
| Disable the interrupt if no more data is expected. | MCSPI_IRQENABLE[2] RX_FULL_ENABLE      | 0       |
| Stop the channel if no more data is expected.      | MCSPI_CH(i)CTRL[0] EN                  | 0       |
| Read the receiver register.                        | MCSPI_RXi                              | 0x-     |

## 12.2.3.5.2.1.9.3 Transmit-Only Procedure - Polling Method

Table 12-84 lists the transmit-only procedure using the polling method.

## Table 12-84. Transmit-Only Procedure - Polling Method

| Step                                         | Register/Bit Field/Programming Model   | Value   |
|----------------------------------------------|----------------------------------------|---------|
| Configure the channel according to the mode. | See Table 12-60.                       |         |
| Start the channel.                           | MCSPI_CH(i)CTRL[0] EN                  | 1       |
| Write the transmitter register with data.    | MCSPI_TXi                              | 0x-     |
| Wait until end of transfer?                  | MCSPI_CH(i)STAT[2] EOT                 | =1      |
| Stop the channel.                            | MCSPI_CH(i)CTRL[0] EN                  | 0       |

## 12.2.3.5.2.1.9.4 Transmit-and-Receive Procedure - Polling Method

Table 12-85 lists the transmit-and-receive procedure using the polling method.

## Table 12-85. Transmit-and-Receive Procedure - Polling Method

| Step                                         | Register/Bit Field/Programming Model   | Value   |
|----------------------------------------------|----------------------------------------|---------|
| Configure the channel according to the mode. | See Table 12-61.                       |         |
| Start the channel.                           | MCSPI_CH(i)CTRL[0] EN                  | 1       |
| Write the transmitter register with data.    | MCSPI_TXi                              | 0x-     |
| Wait until transmit/receive word?            | MCSPI_CH(i)STAT[2] EOT                 | =1      |
| Stop the channel.                            | MCSPI_CH(i)CTRL[0] EN                  | 0       |
| Read the receiver register.                  | MCSPI_RXi                              | 0x-     |

12.2.3.5.3 Common Transfer Procedures Without FIFO - Polling Method

12.2.3.5.3.1 Receive-Only Procedure - Polling Method

Table 12-86 lists the receive-only procedure using the polling method.

## Table 12-86. Receive-Only Procedure - Polling Method

| Step                                         | Register/Bit Field/Programming Model   | Value   |
|----------------------------------------------|----------------------------------------|---------|
| Configure the channel according to the mode. | See Table 12-59.                       |         |
| Start the channel.                           | MCSPI_CH(i)CTRL[0] EN                  | 1       |
| Wait for end-of-transfer.                    | MCSPI_CH(i)STAT[2] EOT                 | =1      |

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Step                                          | Register/Bit Field/Programming Model   | Value   |
|-----------------------------------------------|----------------------------------------|---------|
| Read the receiver register.                   | MCSPI_RXi                              | 0x-     |
| Stop the channel if no more data is expected. | MCSPI_CH(i)CTRL[0] EN                  | 0       |

## Table 12-86. Receive-Only Procedure - Polling Method (continued)

## 12.2.3.5.3.2 Receive-Only Procedure - Interrupt Method

Table 12-87 lists the receive-only procedure using the interrupt method.

## Table 12-87. Receive-Only Procedure - Interrupt Method

| Step                                               | Register/Bit Field/Programming Model   | Value   |
|----------------------------------------------------|----------------------------------------|---------|
| Configure the channel according to the mode.       | See Table 12-59.                       |         |
| Start the channel.                                 | MCSPI_CH(i)CTRL[0] EN                  | 1       |
| Enable the interrupt for the receiver register.    | MCSPI_IRQENABLE[2] RX_FULL_ENABLE      | 1       |
| Wait for interrupt.                                |                                        |         |
| Read the status register.                          | MCSPI_IRQSTATUS[2] RX_FULL             | 1       |
| Disable the interrupt if no more data is expected. | MCSPI_IRQENABLE[2] RX_FULL_ENABLE      | 0       |
| Stop the channel if no more data is expected.      | MCSPI_CH(i)CTRL[0] EN                  | 0       |
| Read the receiver register.                        | MCSPI_RXi                              | 0x-     |

## 12.2.3.5.3.3 Transmit-Only Procedure - Polling Method

Table 12-88 lists the transmit-only procedure using the polling method.

## Table 12-88. Transmit-Only Procedure - Polling Method

| Step                                         | Register/Bit Field/Programming Model   | Value   |
|----------------------------------------------|----------------------------------------|---------|
| Configure the channel according to the mode. | See Table 12-60.                       |         |
| Start the channel.                           | MCSPI_CH(i)CTRL[0] EN                  | 1       |
| Write the transmitter register with data.    | MCSPI_TXi                              | 0x-     |
| Wait until end of transfer?                  | MCSPI_CH(i)STAT[2] EOT                 | =1      |
| Stop the channel.                            | MCSPI_CH(i)CTRL[0] EN                  | 0       |

## 12.2.3.5.3.4 Transmit-and-Receive Procedure - Polling Method

Table 12-89 lists the transmit-and-receive procedure using the polling method.

## Table 12-89. Transmit-and-Receive Procedure - Polling Method

| Step                                         | Register/Bit Field/Programming Model   | Value   |
|----------------------------------------------|----------------------------------------|---------|
| Configure the channel according to the mode. | See Table 12-61.                       |         |
| Start the channel.                           | MCSPI_CH(i)CTRL[0] EN                  | 1       |
| Write the transmitter register with data.    | MCSPI_TXi                              | 0x-     |
| Wait until transmit/receive word?            | MCSPI_CH(i)STAT[2] EOT                 | =1      |
| Stop the channel.                            | MCSPI_CH(i)CTRL[0] EN                  | 0       |
| Read the receiver register.                  | MCSPI_RXi                              | 0x-     |

## 12.2.4 Universal Asynchronous Receiver/Transmitter (UART)

This chapter describes the function, operation, and configuration of the Universal Asynchronous Receiver/ Transmitter (UART)/RS-485/Infrared Data Association (IrDA)/Consumer Infrared (CIR) module in the device.

## Note

UART and USART acronyms are used interchangeably in this section.

## 12.2.4.1 UART Overview

The UART is a peripheral that utilizes the DMA for data transfer or interrupt polling via host CPU. All UART modules support IrDA and CIR modes when 48 MHz function clock is used. Each UART can be used for configuration and data exchange with a number of external peripheral devices or interprocessor communication between devices.

Figure 12-88 shows the UART modules overview.

<!-- image -->

- A. x represents a valid instance of UART in a domain. See the device datasheet for specifics.
- B. n represents the maximum number of available UART signals -1.

Figure 12-88. UART Modules Overview

## 12.2.4.1.1 UART Features

The UART includes the following features:

- 16C750-compatible
- RS-485 external transceiver auto flow control support
- 64-byte FIFO buffer for receiver and 64-byte FIFO buffer for transmitter
- Programmable interrupt trigger levels for FIFOs
- Programmable sleep mode
- The 48 MHz functional clock is default option and allows baud rates up to 3.6 Mbps
- Auto-baud between 1200 bits/s and 115.2 Kbits/s (only when 48 MHz function clock is used)

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

- Optional multi-drop transmission
- Configurable time-guard feature
- Configurable data format:
- -Parity bit: Even, odd, none
- -Stop-bit: 1, 1.5, 2 bit(s)
- Flow control: Hardware (RTS/CTS) or software (XON/XOFF)
- False start bit detection
- Line break generation and detection
- Fully prioritized interrupt system controls
- Internal test and loopback capabilities
- Modem control functions (CTS, RTS)
- UART0 module in MAIN domain has extended modem control signals (DCD, RI, DTR, DSR)

## 12.2.4.1.2 Unsupported Features

## OSPI Not Supported Features

See the Module Integration section for information about unsupported features

## Note

Some features may not be available. See Module Integration for more information.

## 12.2.4.1.3 IrDA Features

The IrDA includes the following features:

- Support of IrDA 1.4 slow infrared (SIR), medium infrared (MIR), and fast infrared (FIR) communications:
- -Slow infrared (SIR 115.2 KBAUD), medium infrared (MIR 0.576 MBAUD) and fast infrared (FIR 4.0 MBAUD) operations (very fast infrared (VFIR) is not supported)
- -Frame formatting: addition of variable beginning-of-frame (xBOF) characters and end-of-frame (EOF) characters
- -Uplink/downlink cyclic redundancy check (CRC) generation/detection
- -Asynchronous transparency (automatic insertion of break character)
- -Eight-entry status FIFO (with selectable trigger levels) to monitor frame length and frame errors
- -Framing error, CRC error, illegal symbol (FIR), and abort pattern (SIR, MIR) detection
- IrDA mode when 48 MHz function clock is used

## 12.2.4.1.4 CIR Features

The CIR mode uses a variable pulse-width modulation (PWM) technique (based on multiples of a programmable t period) to encompass the various formats of infrared encoding for remote-control applications. The CIR logic transmits data packets based on a user-definable frame structure and packet content.

The CIR includes the following features to provide CIR support for remote-control applications:

- Transmit and receive mode
- Free data format (supports any remote-control private standards)
- Selectable bit rate
- Configurable carrier frequency
- 1/2, 5/12, 1/3, or 1/4 carrier duty cycle
- CIR mode when 48 MHz function clock is used

## 12.2.4.2 UART Environment

The , modules are hereinafter referred to as UART module.

This section describes the UART/RS-485/IrDA/CIR external connections (environment).

- The UART interface is described in Section 12.2.4.2.1, UART Functional Interfaces .
- The RS-485 interface is described in Section 12.2.4.2.2, RS-485 Functional Interfaces .
- The IrDA interface is described in Section 12.2.4.2.3, IrDA Functional Interfaces .
- The CIR interface is described in Section 12.2.4.2.4, CIR Functional Interfaces .

## 12.2.4.2.1 UART Functional Interfaces

12.2.4.2.1.1 System Using UART Communication With Hardware Handshake

Each UART instance can be easily connected to the UART port of an external IC (see Figure 12-89 ).

<!-- image -->

uart

002

- A. i represents a valid instance of UART in a domain. See the device datasheet for valid domains and instances.

Figure 12-89. UART Mode Interface Signals

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

## 12.2.4.2.1.2 UART Interface Description

Table 12-90 lists the UART interface input/output (I/O) signals.

## Table 12-90. UART I/O Signals

| Module Pin Name          | Device Level Signal Name   | I/O (1)                  | Description              | Module Pin Reset Value (2)   |
|--------------------------|----------------------------|--------------------------|--------------------------|------------------------------|
| WKUP_UARTi (10)          | WKUP_UARTi (10)            | WKUP_UARTi (10)          | WKUP_UARTi (10)          | WKUP_UARTi (10)              |
| RX                       | WKUP_UARTi (10) _RXD       | I                        | Serial data input        | HiZ                          |
| TX                       | WKUP_UARTi (10) _TXD       | O                        | Serial data output (3)   | 1                            |
| CTS                      | WKUP_UARTi (10) _CTSn      | I                        | Clear to send (4)        | HiZ                          |
| RTS                      | WKUP_UARTi (10) _RTSn      | O                        | Request to send (5)      | 1                            |
| MCU_UARTi (10)           | MCU_UARTi (10)             | MCU_UARTi (10)           | MCU_UARTi (10)           | MCU_UARTi (10)               |
| RX                       | MCU_UARTi (10) _RXD        | I                        | Serial data input        | HiZ                          |
| TX                       | MCU_UARTi (10) _TXD        | O                        | Serial data output (3)   | 1                            |
| CTS                      | MCU_UARTi (10) _CTSn       | I                        | Clear to send (4)        | HiZ                          |
| RTS                      | MCU_UARTi (10) _RTSn       | O                        | Request to send (5)      | 1                            |
| UARTi (10) Modem Signals | UARTi (10) Modem Signals   | UARTi (10) Modem Signals | UARTi (10) Modem Signals | UARTi (10) Modem Signals     |
| RX                       | UARTi (10) _RX             | I                        | Serial data input        | HiZ                          |
| TX                       | UARTi (10) _TX             | O                        | Serial data output (3)   | 1                            |
| CTS                      | UARTi (10) _CTSn           | I                        | Clear to send (4)        | HiZ                          |
| RTS                      | UARTi (10) _RTSn           | O                        | Request to send (5)      | 1                            |
| DCD                      | UARTi (10) _DCDn           | I                        | Data Carrier Detect (6)  | HiZ                          |
| DSR                      | UARTi (10) _DSRn           | I                        | Data Set Ready (7)       | HiZ                          |
| DTR                      | UARTi (10) _DTRn           | O                        | Data Terminal Ready (8)  | 1                            |
| RIN                      | UARTi (10) _RIN            | I                        | Ring Indicator (9)       | HiZ                          |

- (4) Active-low modem status signal. Reading the UART\_MSR[4] NCTS\_STS bit checks the condition of CTS. Reading the UART\_MSR[0] CTS\_STS bit checks a change of state of CTS since the last read of the modem status register. The auto-CTS mode uses CTS to control the transmitter.
- (5) When active (low), the module is ready to receive data. Setting the UART\_MCR[1] RTS bit activates RTS signal, which becomes inactive as the result of a module reset, loopback mode, or clearing the UART\_MCR[1] RTS bit. In auto-RTS mode, RTS signal becomes inactive as a result of the receiver threshold logic.
- (6) Active-low modem status signal. The condition of DCD can be checked by reading the UART\_MSR[7] NCD\_STS bit. Any change in its state can be detected by reading the UART\_MSR[3] DCD\_STS bit.
- (7) Active-low modem status signal. Reading the UART\_MSR[5] NDSR\_STS bit checks the condition of DSR. Reading the UART\_MSR[1] DSR\_STS bit checks a change of state of DSR since the last read of the UART\_MSR register.
- (8) When active (low), this signal informs the modem that the module is ready to communicate. It is activated by setting the UART\_MCR[0] DTR bit.
- (9) Active-low modem status signal. The condition of RIN can be checked by reading the UART\_MSR[6] NRI\_STS bit. Any change in its state can be detected by reading the UART\_MSR[2] RI\_STS bit.
- (10) i represents a UART instance. See the device datasheet for available domains and UART instances.

## Note

For more information about device level signals (pull-up/down resistors, buffer type, multiplexing and others), see tables Pin Attributes and Pin Multiplexing in the device-specific Datasheet.

## 12.2.4.2.1.3 UART Protocol and Data Format

The UART device operates in three modes:

- UART 16× (&lt;= 230.4 kbps)

- UART 16× with autobauding (&gt;= 1200 bps and &lt;= 115.2 kbps)
- UART 13× (&gt;= 460.8 kbps)

## CAUTION

To be used as a UART, the operating mode must be programmed appropriately in the UART\_MDR1[2-0] MODE\_SELECT bit field to select UART, IrDA, or CIR mode, and the UART\_MDR3[4] DIR\_EN bit field to select RS-485 mode.

The UART uses a wired interface for serial communication with a remote device.

The UART is functionally compatible with the TL16C750 UART and earlier designs such as the TL16C550.

Figure 12-90 shows the UART frame data format.

Figure 12-90. UART Frame Data Format

<!-- image -->

12.2.4.2.2 RS-485 Functional Interfaces 12.2.4.2.2.1 System Using RS-485 Communication

The RS-485 network physical layer consists of two-wire differential bus, usually twisted pair. External RS-485 transceiver IC is needed to access a RS-485 bus by the RS-485 mode. Figure 12-91 shows an example connection of an UART instance in RS-485 mode.

<!-- image -->

- A. i represents a valid instance of UART in a domain. See the device data sheet for valid domains and instances.

Figure 12-91. RS-485 Mode Interface Signals

## 12.2.4.2.2.2 RS-485 Interface Description

Table 12-91 lists the RS-485 interface input/output (I/O) signals.

## Table 12-91. UART I/O Signals (RS-485 Mode)

| Module Pin   | Device Level Signal   | I/O (1)   | Description    | Module Pin Reset Value (2)   |
|--------------|-----------------------|-----------|----------------|------------------------------|
|              |                       |           | WKUP_UARTi (3) |                              |

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

<!-- image -->

## Table 12-91. UART I/O Signals (RS-485 Mode) (continued)

| Module Pin   | Device Level Signal   | I/O (1)   | Description        | Module Pin Reset Value (2)   |
|--------------|-----------------------|-----------|--------------------|------------------------------|
| RX           | WKUP_UARTi (3) _RXD   | I         | Serial data input  | HiZ                          |
| TX           | WKUP_UARTi (3) _TXD   | O         | Serial data output | 1                            |
| DIR          | WKUP_UARTi (3) _RTSn  | O         | RS-485 Direction   | 1                            |
|              |                       |           | MCU_UARTi (3)      |                              |
| RX           | MCU_UARTi (3) _RXD    | I         | Serial data input  | HiZ                          |
| TX           | MCU_UARTi (3) _TXD    | O         | Serial data output | 1                            |
| DIR          | MCU_UARTi (3) _RTSn   | O         | RS-485 Direction   | 1                            |
|              |                       |           | UARTi (3)          |                              |
| RX           | UARTi (3) _RXD        | I         | Serial data input  | HiZ                          |
| TX           | UARTi (3) _TXD        | O         | Serial data output | 1                            |
| DIR          | UARTi (3) _RTSn       | O         | RS-485 Direction   | 1                            |

## Note

For more information about device level signals (pull-up/down resistors, buffer type, multiplexing and others), see tables Pin Attributes and Pin Multiplexing in the device-specific Datasheet.

## 12.2.4.2.3 IrDA Functional Interfaces

## 12.2.4.2.3.1 System Using IrDA Communication Protocol

Figure 12-92 shows an example connection of an UART instance to an external infrared transceiver in the IrDA modes (FIR, SIR, and MIR).

<!-- image -->

Figure 12-92. IrDA Mode Interface Signals

## 12.2.4.2.3.2 IrDA Interface Description

Table 12-92 lists the IrDA interface I/O signals.

## Table 12-92. UART I/O Signals (IrDA Mode)

| Module Pin   | Device Level Signal   | I/O (1)   | Description                                               | Module Pin Reset Value (2)   |
|--------------|-----------------------|-----------|-----------------------------------------------------------|------------------------------|
| RX           |                       | I         | Serial data input                                         | HiZ                          |
| TX           |                       | O         | Serial data output in IrDA modes (SIR, MIR, and FIR). (3) | 0                            |
| SD           |                       | O         | SD mode is used to configure the transceivers. (4)        | 1                            |
| RX           |                       | I         | Serial data input                                         | HiZ                          |
| TX           |                       | O         | Serial data output in IrDA modes (SIR, MIR, and FIR). (3) | 0                            |
| SD           |                       | O         | SD mode is used to configure the transceivers. (4)        | 1                            |

## Note

For more information about device level signals (pull-up/down resistors, buffer type, multiplexing and others), see tables Pin Attributes and Pin Multiplexing in the device-specific Datasheet.

## 12.2.4.2.3.3 IrDA Protocol and Data Format 12.2.4.2.3.3.1 SIR Mode

In SIR mode, data is transferred between the Host CPU and peripheral devices at speeds of up to 115.2 baud. A SIR transmit frame begins with start flags (a single 0xC0, a multiple 0xC0, or a single 0xC0 preceded by a number of 0xFF flags), followed by frame data and a CRC-16, and ends with a stop flag (0xC1).

The bit format for a single word uses 1 start-bit, 8 data bits, and 1 stop-bit, and is unaffected by the use and settings of the UART\_LCR register.

The UART\_BLR[6] XBOF\_TYPE bit selects whether the 0xC0 or 0xFF start patterns are used when multiple start flags are required.

The SIR transmit state-machine attaches start flags, CRC-16, and stop flags, and checks the outgoing data to establish whether data transparency is required.

The SIR transparency is carried out if the outgoing data between the start and stop flags contains 0xC0, 0xC1, or 0x7D. If one of these start flags is about to be transmitted, the SIR state-machine sends an escape character (0x7D), inverts the fifth bit of the real data to be sent, and then sends this data immediately after the 0x7D character.

The SIR receive state-machine recovers the receive clock, removes the start flags and any transparency from the incoming data, and determines the frame boundary with reception of the stop flag. The SIR state-machine also checks for errors such as a frame abort (0x7D character followed immediately by a 0xC1 stop flag without transparency), a CRC error, or a frame-length error. At the end of a frame reception, the Host CPU reads the line status register (UART\_LSR\_IRDA) to find possible errors of the received frame.

## Note

The module can transmit and receive data, but when the device is transmitting, the IR RX circuitry is automatically disabled by hardware. See the description of the UART\_ACREG[5] DIS\_IR\_RX bit. This applies to all three modes: SIR, MIR, and FIR.

<!-- image -->

www.ti.com www.ti.com Infrared output in SIR mode can be 1.6-µs or 3/16 encoding, selected by the UART\_ACREG[7] PULSE\_TYPE bit. In 1.6-µs encoding, the infrared pulse width is 1.6 µs; and in 3/16th encoding, the infrared pulse width is 3/16th of a bit duration (1/baud rate).

<!-- image -->

For back-to-back frames, the transmitting device must send at least two start flags at the start of each frame.

## Note

Reception supports variable-length stop-bits.

## 12.2.4.2.3.3.1.1 Frame Format

Figure 12-93 shows the IrDA SIR frame format.

<!-- image -->

uart-006

Figure 12-93. IrDA SIR Frame Format

The CRC is applied on the address (A), control (C), and information (I) bytes.

## Note

The two words of CRC are written to the FIFO in reception.

## 12.2.4.2.3.3.1.2 Asynchronous Transparency

Before transmitting a byte, the UART IrDA controller examines each byte of the payload and the CRC field (between BOF and EOF). For each byte equal to 0xC0 (BOF), 0xC1 (EOF), or 0x7D (control escape), the controller performs certain tasks:

- In transmission:
- -Inserts a control escape (CE) byte preceding the byte
- -Complements bit 5 of the byte (that is, exclusive ORs the byte with 0x20)

The byte sent for the CRC computation is the initial byte written in the TX FIFO (before the XOR with 0x20).

- In reception:

For the A, C, I, and CRC fields:

- -Compares the byte with the CE byte; if they are not equal, sends the byte to the CRC detector and stores it in the RX FIFO.
- -If the byte is equal to the CE byte, discards the CE byte
- -Complements bit 5 of the byte following the CE
- -Sends the complemented byte to the CRC detector and stores it in the RX FIFO

## 12.2.4.2.3.3.1.3 Abort Sequence

The transmitter can prematurely close a frame (abort) by sending the sequence 0x7DC1. The abort pattern closes the frame without a CRC field or an ending flag.

× 8

## 12.2.4.2.3.3.1.6 Decoder

After reset, the RX FIFO input is high and the 4-bit counter is cleared. When a rising edge is detected on RX, the RX FIFO input falls on the next rising edge of 16XCLK with sufficient setup time. The RX FIFO input stays low for 16 cycles (16XCLK) and then returns to high as required by the IrDA specification. As long as no pulses (rising edges) are detected on the RX, the RX FIFO input remains high.

Figure 12-95 shows the IrDA SIR decoding mechanism.

<!-- image -->

When a 0x7D character that is followed immediately by a 0xC1 character is received without transparency, the receiver treats the frame as an aborted frame.

## 12.2.4.2.3.3.1.4 Pulse Shaping

The SIR mode supports the 3/16 and the 1.6-µs pulse duration methods. The UART\_ACREG[7] PULSE\_TYPE bit selects the pulse-width method in transmit mode.

## 12.2.4.2.3.3.1.5 Encoder

Serial data from the transmit state-machine are encoded to transmit data to the optoelectronics. While the TX FIFO output is high, the TX line is always low, and the counter used to form a pulse on TX is cleared continuously.

After the TX FIFO output resets to 0, TX rises on the falling edge of the seventh 16XCLK. On the falling edge of the tenth 16XCLK pulse, TX falls, creating a 3-clock-wide pulse. While the TX FIFO output stays low, a pulse is transmitted during the seventh clock to the tenth clock of each 16-clock bit cycle.

Figure 12-94 shows the IrDA SIR encoding mechanism.

Figure 12-94. IrDA SIR Encoding Mechanism

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 12-95. IrDA SIR Decoding Mechanism

<!-- image -->

The module can transmit and receive data, but when the device is transmitting, the IR RX circuitry is automatically disabled by hardware. The operation of the RX input can be disabled using the UART\_ACREG[5] DIS\_IR\_RX bit. The UART\_MDR2[6] IRRXINVERT bit can invert the signal from the transceiver (RX) pin to the IR RX logic in the UART. This inversion is performed by default.

## 12.2.4.2.3.3.1.7 IR Address Checking

In all IR modes, when address checking is enabled by setting the UART\_EFR[1-0] bit field (see Table 12-93), only frames intended for the device are written to the RX FIFO. This is to avoid receiving frames not meant for this device in a multipoint infrared environment. To program two frame addresses that the UARTi receives in IrDA mode, use the UART\_XON1\_ADDR1[7-0] and UART\_XON2\_ADDR2[7-0] bit fields.

Table 12-93. UART\_EFR[1-0] IR Address Checking Options

|   UART_EFR[1] |   UART_EFR[0] | IR Address Checking                      |
|---------------|---------------|------------------------------------------|
|             0 |             0 | All address-checking operations disabled |
|             0 |             1 | Only address 1 checking enabled          |
|             1 |             0 | Only address 2 checking enabled          |
|             1 |             1 | All address-checking operations enabled  |

## 12.2.4.2.3.3.2 SIR Free-Format Mode

To allow complete software flexibility when transmitting and receiving infrared data packets, the SIR free-format (FF) mode is a subfunction of the existing SIR mode. In FF mode, all frames going to and from the FIFO buffers are untouched with respect to appending and removing control characters and CRC values.

The FF mode corresponds to a UART mode with a pulse modulation of 3/16 of baud rate pulse width.

For example, a normal SIR packet has BOF control and CRC error-checking data appended (transmitting) or removed (receiving) from the data going to and from the FIFOs.

Figure 12-96 shows SIR FF mode.

Figure 12-96. SIR FF Mode

<!-- image -->

In SIR FF mode, the Host CPU software must construct (that is, encode and decode) the entire FIFO data packet.

## 12.2.4.2.3.3.3 MIR Mode

In MIR mode, data is transferred between the Host CPU and the peripheral devices at 0.576 Mbps or 1.152 Mbps. A MIR transmit frame starts with at least two start flags, followed by a frame data and a CRC-16, and ends with a stop flag (see Figure 12-97).

xn

Figure 12-97. MIR Transmit Frame Format

<!-- image -->

On transmit, the MIR state-machine attaches start flags, a CRC-16, and stop flags, as in SIR mode. All fields are transmitted least-significant bit (LSB) of each byte first.

## In MIR mode:

- The state-machine looks for consecutive 1s in the frame data and automatically inserts 0 after five consecutive 1s (this is called bit-stuffing).
- 0x7E is used for start and stop flags (unambiguously, not data, because of bit-stuffing).
- An abort sequence requires a minimum of seven consecutive 1s (unambiguously, not data, because of bit-stuffing).
- Back-to-back frames are allowed with three or more stop flags between them. If two consecutive frames are not back to back, the gap between the last stop flag of the first frame and the start flag of the second frame must be separated by at least seven bit durations.

On receive, the MIR receive state-machine recovers the receive clock, removes the start flags, destuffs the incoming data, and determines the frame boundary with reception of the stop flag. The state-machine also checks for errors such as frame abort, CRC error, and frame-length error. At the end of a frame reception, the Host CPU reads the line status register (UART\_LSR\_IRDA) to detect errors of the received frame.

The module can transmit and receive data, but when the device is transmitting, the IR RX circuitry is automatically disabled by hardware.

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

## 12.2.4.2.3.3.3.1 MIR Encoder/Decoder

To meet the MIR baud rate tolerance of 0.1 percent with a 48-MHz clock input, a 42-41-42 encoding/decoding adjustment is performed. The reference start point is the first start flag, and the 42-41-42 cyclic pattern is repeated until the stop flag is sent or detected.

The jitter created this way is within MIR tolerances. The pulse width is not exactly 1/4, but it is within the tolerances defined by IrDA specifications.

Figure 12-98 shows the MIR baud rate adjustment mechanism.

Figure 12-98. MIR Baud Rate Adjustment Mechanism

<!-- image -->

## 12.2.4.2.3.3.3.2 SIP Generation

In the MIR and FIR operation modes, the transmitter must send a serial infrared interaction pulse (SIP) at least once every 500 ms. The SIP informs slow devices (operating in SIR mode) that the medium is occupied.

Figure 12-99 shows the SIP.

## 12.2.4.2.3.3.4 FIR Mode

In FIR mode, data is transferred between the Host CPU and the peripheral devices at 4 Mbps. A FIR transmit frame starts with a preamble that is followed by a start flag, frame data, CRC-32, and ends with a stop flag.

Figure 12-100 shows the FIR transmit frame format.

## Figure 12-100. FIR Transmit Frame Format

| Preamble (16x)   | Start flag   | Frame data   | CRC-32   | Stop flag   |
|------------------|--------------|--------------|----------|-------------|

Figure 12-99. SIP

<!-- image -->

<!-- image -->

On transmit, the FIR transmit state-machine attaches the preamble, start flag, CRC-32, and stop flag. An abort sequence requires at least two transmissions of 0000. Back-to-back frames are allowed, but each frame must be complete.

The state-machine also encodes the transmit data into 4-PPM format (see Table 12-94) and generates the SIP (see Section 12.2.4.2.3.3.3.2, SIP Generation ).

Table 12-94. 4-PPM Format

|   Data Bit Pair (Bin) |   4-PPM Data Symbol (Bin) |
|-----------------------|---------------------------|
|                    00 |                      1000 |
|                    01 |                      0100 |
|                    10 |                      0010 |
|                    11 |                      0001 |

The four symbols described in Table 12-94 are the legal, encoded data symbols. All other combinations are illegal for encoding data. Some of these illegal symbols are used in the definition of the preamble, start flag, and stop flag because they are unambiguously not data (see Table 12-95).

Table 12-95. FIR Preamble, Start Flag, and Stop Flag

| Frame Part   | Transmitted Frame (Bin)                                  |
|--------------|----------------------------------------------------------|
|              | Preamble 1000 0000 1010 1000 (16 repeated transmissions) |
|              | Start flag 0000 1100 0000 1100 0110 0000 0110 0000       |
|              | Stop flag 0000 1100 0000 1100 0000 0110 0000 0110        |

All fields are transmitted LSBs of each byte first (see Table 12-96).

## Table 12-96. FIR Data Byte Transmission Order Example

| Data Byte (Hex)   |   Data Byte Pair (Bin) |   4-PPM Data Symbol (Bin) |   Transmission Order |
|-------------------|------------------------|---------------------------|----------------------|
| 0x0B              |                     00 |                      1000 |                    4 |
|                   |                     00 |                      1000 |                    3 |
|                   |                     10 |                      0010 |                    2 |
|                   |                     11 |                      0001 |                    1 |

On receive, the FIR receive state-machine recovers the receive clock, removes the preamble and the start flag, decodes the 4-PPM incoming data, and determines the frame boundary with reception of the stop flag. The state-machine also checks for errors such as illegal symbol, CRC error, and frame-length error. At the end of a frame reception, the Host CPU reads the line status register (UART\_LSR\_IRDA) to detect errors of the received frame.

The module can transmit and receive data, but when the device is transmitting, the IR RX circuitry is automatically disabled by hardware.

## 12.2.4.2.4 CIR Functional Interfaces

## 12.2.4.2.4.1 System Using CIR Communication Protocol With Remote Control

All UART modules can be connected to an external infrared transceiver in CIR mode. Figure 12-101 shows an example connection of a UART instance in CIR mode.

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

- A. i represents a valid instance of UART in a domain. See the device data sheet for valid domains.

Figure 12-101. CIR Mode Interface Signals

## 12.2.4.2.4.2 CIR Interface Description

Table 12-97 lists the CIR interface I/O signals.

## Table 12-97. UART I/O Signals (CIR Mode)

| Module Pin   | Device Level Signal   | I/O (1)   | Description                                        | Module Pin Reset Value (2)   |
|--------------|-----------------------|-----------|----------------------------------------------------|------------------------------|
| RX           |                       | I         | Serial data input                                  | HiZ                          |
| TX           |                       | O         | Serial data output in CIR mode. (3)                | 0                            |
| SD           |                       | O         | SD mode is used to configure the transceivers. (4) | 1                            |
| UART[0-9]    | UART[0-9]             | UART[0-9] | UART[0-9]                                          | UART[0-9]                    |
| RX           |                       | I         | Serial data input                                  | HiZ                          |
| TX           |                       | O         | Serial data output in CIR mode. (3)                | 0                            |
| SD           |                       | O         | SD mode is used to configure the transceivers. (4) | 1                            |

- (4) The SD pinout is an inverted value of the UART\_ACREG[6] SD\_MOD bit.

## Note

For more information about device level signals (pull-up/down resistors, buffer type, multiplexing and others), see tables Pin Attributes and Pin Multiplexing in the device-specific Datasheet.

## 12.2.4.2.4.3 CIR Protocol and Data Format

In CIR mode, the infrared operation functions as a programmable (universal) remote control.

The CIR mode uses a variable PWM technique (based on multiples of a programmable t period) to encompass the various formats of infrared encoding for remote-control applications. The CIR logic transmits data packets based on user-defined frame structure and packet content.

## 12.2.4.2.4.3.1 Carrier Modulation

Each modulated pulse that constitutes a digit is a train of on/off pulses (see Figure 12-102).

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 12-102. CIR Pulse Modulation

<!-- image -->

## 12.2.4.2.4.3.2 Pulse Duty Cycle

The programmer can choose one of four duty cycles for modulation pulses by setting the appropriate value in the UART\_MDR2[5-4] CIR\_PULSE\_MODE bit field (1/4, 1/3, 5/12, or 1/2).

Figure 12-103 shows the CIR modulation duty cycles.

Figure 12-103. CIR Modulation Duty Cycle

<!-- image -->

The transmission logic ensures that all pulses are transmitted completely (no cutoff during transmission). While transmitting continuous bytes back-to-back, no delay is inserted between 2 transmitted bytes. Thus, software must handle the delay between consecutively transmitted bytes if the receiving end requires it.

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.2.4.2.4.3.3 Consumer IR Encoding/Decoding

There are two methods of encoding for remote-control applications:

- Pulse duration encoding (time-extended bit forms): A variable pulse distance, or duration, in which the difference between logic 1 and logic 0 is the length of the pulse width
- Biphase encoding: The encoding of logic 0 and logic 1 is in the change of signal level from 1 to 0 or 0 to 1, respectively.

Japanese manufacturers favor pulse duration encoding; European manufacturers favor biphase encoding.

CIR mode uses a completely flexible free-format encoding in which 1 is transmitted from the TX FIFO as a modulated pulse with duration t .

Similarly, 0 is transmitted as a blank duration T. The Host CPU constructs and deciphers the protocol of the data. For example, the RC-5 protocol using Manchester encoding can be emulated as using a 01 pair for 1 and a 10 pair for 0 (see Figure 12-104).

Figure 12-104. UART RC-5 Bit Encoding

<!-- image -->

Because CIR mode logic does not impose a fixed format for infrared packets of data, the Host CPU software can define the format using simple data structures that are then modulated into an industry standard, such as RC-5 or SIRC. To send a sequence of 0101 in RC-5, the Host CPU software must write an 8-bit binary character of 10011001 to the data FIFO of the UART.

For SIRC, the modulation length (multiples of t ) is used to distinguish between 1 and 0. The subsequent SIRC digits show the difference in encoding between this and, for example, RC-5. The pulse width is extended for one digit.

Figure 12-105 shows SIRC bit encoding.

Figure 12-105. UART SIRC Bit Encoding

<!-- image -->

To construct comprehensive packets constituting remote-control commands, the Host CPU software must combine a number of 8-bit data characters in a sequence that follows one of the universally accepted formats.

Figure 12-106 shows a standard RC-5 frame as detected by UART in CIR mode (the SIRC format follows this). Each field in RC-5 can be considered as two t pulses (digital bits) from the TX FIFO.

<!-- image -->

uart-018

Figure 12-106. UART RC-5 Standard Packet Format

Where:

S1, S2:

Start-bits (always 1)

T:

Toggle bit

A4..A0:

Address (or system) bits

C5..C0:

Command bits

The toggle bit T changes when a new command is transmitted to detect when the same key is pressed twice (effectively receiving the same data from the host consecutively). A brief delay in the transmission of the same command is detected by the use of the toggle bit because a code is sent while the Host CPU transmits characters to the UART for transmission. The address bits define the machine or device for which the infrared transmission is intended, and the command defines the operation.

To accommodate an extended RC-5 format, the S2 bit is replaced by an additional command bit (C6) that lets the command range increase to 7 bits. This format is known as the extended RC-5 format.

The SIRC encoding uses the duration of modulation for mark and space; therefore, the duration of data bits in the standard frame length varies.

Figure 12-107 shows the packet format and bit encoding. As Figure 12-108 shows, 1 start-bit of 2.4 ms and control codes are followed by data that constitute the entire frame.

<!-- image -->

uart-019

Figure 12-107. UART SIRC Packet Format

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

## Note

The encoding must take a standard duration, but the contents of the data can vary. This implies that the control software for sending and receiving data packets must exercise a scheme of interpacket delay, where successive packets can be sent only after a real-time delay expires.

Figure 12-108. UART SIRC Bit Transmission Example

<!-- image -->

## Note

This document does not describe all encoding methods and techniques; the previous information discusses the considerations required to employ different encoding methods for different industrystandard protocols. See industry-standard documentation for specific methods of encoding and protocol use.

## 12.2.4.3 Integration

See the Module Integration section for information about clocks, resets and hardware requests.

## 12.2.4.4 UART Functional Description

## 12.2.4.4.1 UART Block Diagram

The UART module can be divided into three main blocks:

- FIFO management
- Mode selection
- Protocol formatting

FIFO management is common to all functions and enables the transmission and reception of data from the host processor point of view.

## There are two modes:

- Function mode: Routes the data to the chosen function (UART, RS-485, IrDA, or CIR) and enables the mechanism corresponding to the chosen function.
- Register mode: Enables conditional access to registers.

For more information about mode configuration, see Section 12.2.4.4.7, Mode Selection .

Protocol formatting has three subcategories:

- Clock generation: The 48-MHz input clock generates all necessary clocks.
- Data formatting: Each function uses its own state-machine that is responsible for the transition between FIFO data and frame data associated with it.
- Interrupt management: Different interrupt types are generated depending on the chosen function. In each mode, when an interrupt is generated, the UART\_IIR\_UART register indicates the interrupt type.
- -UART mode interrupts: Seven interrupts prioritized in six different levels
- -IrDA mode interrupts: Eight interrupts. The interrupt line is activated when any interrupt is generated (there is no priority).
- -CIR mode interrupts: A subset of existing IrDA mode interrupts is used.

In parallel with these functional blocks, a power-saving strategy exists for each function.

Figure 12-109 is the UART block diagram.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

- A. i represents a valid instance of UART in a domain. See the device datasheet for valid domains and instances.

Figure 12-109. UART Functional Block Diagram

## 12.2.4.4.2 UART Clock Configuration

Each UART uses a 48-MHz functional clock for its logic and to generate external interface signals. Each UART uses an interface clock for register accesses.

## 12.2.4.4.3 UART Software Reset

The UART\_SYSC[1] SOFTRESET bit controls the software reset; setting this bit to 1 triggers a software reset functionally equivalent to hardware reset.

## 12.2.4.4.3.1 Independent TX/RX

The receiver and transmitter are enabled by default after reset. Software can choose to disable, re-enable or to reset either the RX or the TX side independently of the other through the UART\_ECR register.

12.2.4.4.4 UART Power Management

12.2.4.4.4.1 UART Mode Power Management

12.2.4.4.4.1.1 Module Power Saving

In UART modes, sleep mode is enabled by setting the UART\_IER\_UART[4] SLEEP\_MODE bit to 1 (when the UART\_EFR[4] ENHANCED\_EN bit is set to 1).

Sleep mode is entered when all of the following conditions exist:

- The serial data input line, RX, is idle.
- The TX FIFO and TX shift register are empty.
- The RX FIFO is empty.
- The only pending interrupts are THR interrupts.

Sleep mode is a good way to lower UART power consumption, but this state can be achieved only when the UART is set to modem mode. Therefore, even if the UART has no key role functionally, it must be initialized in a functional mode to take advantage of sleep mode.

<!-- image -->

In sleep mode, the module clock and baud rate clock are stopped internally. Because most registers are clocked by these clocks, this greatly reduces power consumption. The module wakes up when a change is detected on the RX line, when data is written to the TX FIFO, and when there is a change in the state of the modem input pins.

An interrupt can be generated on a wake-up event by setting the UART\_SCR[4] RX\_CTS\_WU\_EN bit to 1. To understand how to manage the interrupt, see Section 12.2.4.4.5.1.2, Wake-Up Interrupt .

## Note

There must be no writing to the divisor latches, UART\_DLL and UART\_DLH, to set the baud clock (BCLK) while in sleep mode. It is advisable to disable sleep mode using the UART\_IER\_UART[4] SLEEP\_MODE bit before writing to the UART\_DLL or UART\_DLH register.

## 12.2.4.4.4.1.2 System Power Saving

Sleep and auto-idle modes are embedded power-saving features. Power-reduction techniques can be applied at the system level by shutting down certain internal clock and power domains of the device.

The UART supports an idle req/idle ack handshaking protocol used at the system level to shut down the UART clocks in a clean and controlled manner and to switch the UART from interrupt-generation mode to wake-up generation mode for unmasked events (see the UART\_SYSC[2] ENAWAKEUP bit and the UART\_WER register).

For more information, see Power in the Device Configuration .

## 12.2.4.4.4.2 IrDA Mode Power Management

## 12.2.4.4.4.2.1 Module Power Saving

In IrDA modes, sleep mode is enabled by setting the UART\_MDR1[3] IR\_SLEEP bit to 1.

Sleep mode is entered when all of the following conditions exist:

- The serial data input line, RXD, is idle.
- The TX FIFO and TX shift register are empty.
- The RX FIFO is empty.
- No interrupts are pending except THR interrupts.

The module wakes up when a change is detected on the RXD line or when data is written to the TX FIFO.

## 12.2.4.4.4.2.2 System Power Saving

System power saving for the IrDA mode has the same function as for the UART mode (see Section 12.2.4.4.4.1.2, System Power Saving ).

## 12.2.4.4.4.3 CIR Mode Power Management

## 12.2.4.4.4.3.1 Module Power Saving

Module power saving for the CIR mode has the same function as for the IrDA mode (see Section 12.2.4.4.4.2.1, Module Power Saving ).

## 12.2.4.4.4.3.2 System Power Saving

System power saving for the CIR mode has the same function as for the UART mode (see Section 12.2.4.4.4.1.2, System Power Saving ).

## 12.2.4.4.4.4 Local Power Management

Table 12-98 describes power-management features available for the UART.

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Note

For information about source clock gating and the sleep/wake-up transitions description, see Power in the Device Configuration .

Table 12-98. UART Local Power-Management Features

| Feature                  | Registers               | Description                                                                                                                                           |
|--------------------------|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| Clock autogating         | UART_SYSC[0] AUTOIDLE   | This bit allows local power optimization in the module by gating the clock on interface activity or gating the UARTi_FCLK clock on internal activity. |
| Peripheral idle modes    | UART_SYSC[4-3] IDLEMODE | Force-idle, no-idle, smart-idle, and smart-idle wakeup-capable modes are available.                                                                   |
| Clock activity           | N/A                     | Feature not available                                                                                                                                 |
| Controller standby modes | N/A                     | Feature not available                                                                                                                                 |
| Global wake-up enable    | UART_SYSC[2] ENAWAKEUP  | This bit enables the wake-up feature at module level.                                                                                                 |
| Wake-Up sources enable   | N/A                     | Feature not available                                                                                                                                 |

12.2.4.4.5 UART Interrupt Requests

12.2.4.4.5.1 UART Mode Interrupt Management

12.2.4.4.5.1.1 UART Interrupts

The UART mode includes seven possible interrupts prioritized to six levels.

When an interrupt is generated, the interrupt identification register (UART\_IIR\_UART) sets the UART\_IIR\_UART[0] IT\_PENDING bit to 0 to indicate that an interrupt is pending, and indicates the type of interrupt through the UART\_IIR\_UART[5-1] bit field. Table 12-99 summarizes the interrupt control functions.

Table 12-99. UART Mode Interrupts

|   IIR[5:0] | Priority Level   | Interrupt Type                              | Interrupt Source                                                             | Interrupt Reset Method                                                                                         |
|------------|------------------|---------------------------------------------|------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|
|     000001 | N/A              | No Interrupt                                | N/A                                                                          | N/A                                                                                                            |
|     000110 | 1                | Receiver line status                        | OE, FE, PE, or BI errors occur in characters in the RX FIFO.                 | FE, PE, BI: Read the UART_RHR register. OE: Read the UART_LSR_UART register.                                   |
|     001100 | 2                | RX time-out                                 | Stale data in RX FIFO                                                        | Read the UART_RHR register.                                                                                    |
|     000100 | 2                | RHR interrupt                               | DRDY (data ready) (FIFO disabled) RX FIFO above trigger level (FIFO enabled) | Read the UART_RHR register until the interrupt condition disappears                                            |
|     000010 | 3                | THR interrupt                               | TFE (THR empty) (FIFO disabled) TX FIFO below trigger level (FIFO enabled)   | Write to the UART_THR until the interrupt condition disappears                                                 |
|     000000 | 4                | Modem status                                | See the UART_MSR register.                                                   | Read the MSR register                                                                                          |
|     010000 | 5                | XOFF interrupt/ special character interrupt | Receive XOFF characters/special character                                    | Receive XON character(s), if XOFF interrupt/read of the UART_IIR_UART register, if special character interrupt |
|     100000 | 6                | CTS, RTS                                    | RTS pin or CTS pin change state from active (low) to inactive (high)         | Read the UART_IIR_UART register                                                                                |

For the receiver-line status interrupt, the UART\_LSR\_UART[7] RX\_FIFO\_STS bit generates the interrupt.

For the XOFF interrupt, if an XOFF flow character detection caused the interrupt, the interrupt is cleared by an XON flow character detection. If special character detection caused the interrupt, the interrupt is cleared by a read of the UART\_IIR\_UART register.

## 12.2.4.4.5.1.2 Wake-Up Interrupt

Wake-up interrupt is a special interrupt that works differently from other interrupts. This interrupt is enabled when the UART\_SCR[4] RX\_CTS\_WU\_EN bit is set to 1. The UART\_IIR\_UART register is not modified when this occurs; the UART\_SSR[1] RX\_CTS\_WU\_STS bit must be checked to detect a wake-up event.

When a wake-up interrupt occurs, it can be cleared only by resetting the UART\_SCR[4] RX\_CTS\_WU\_EN bit. This bit must be reenabled (set to 1) after the current wake-up interrupt event is processed to detect the next incoming wake-up event.

## 12.2.4.4.5.2 IrDA Mode Interrupt Management

## 12.2.4.4.5.2.1 IrDA Interrupts

The IrDA function generates interrupts. All interrupts can be enabled and disabled by writing to the appropriate bit in the interrupt enable register (UART\_IER\_IRDA). The interrupt status of the device can be checked by reading the interrupt identification register (UART\_IIR\_IRDA).

The UART, IrDA, and CIR modes have different interrupts in the UART module and, therefore, different UART\_IER\_IRDA and UART\_IIR\_IRDA mappings, depending on the selected mode.

The IrDA modes have eight possible interrupts (see Table 12-100). The interrupt line is activated when any interrupt is generated (there is no priority).

Table 12-100. IrDA Mode Interrupts

|   IIR_IRDA Bit | Interrupt Type                 | Interrupt Source                                                                                                                                                                          | Interrupt Reset Method                                                     |
|----------------|--------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
|              0 | RHR interrupt                  | DRDY (data ready) (FIFO disabled) RX FIFO above trigger level (FIFO enabled)                                                                                                              | Read the UART_RHR register until the interrupt condition disappears.       |
|              1 | THR interrupt                  | TFE (UART_THR empty) (FIFO disabled) TX FIFO below trigger level (FIFO enabled)                                                                                                           | Write to the UART_THR until the interrupt condition disappears.            |
|              2 | Last byte in RX FIFO           | Last byte of frame in RX FIFO is available to be read at the UART_RHR port.                                                                                                               | Read the UART_RHR register.                                                |
|              3 | RX overrun                     | Write to the UART_RHR register when the RX FIFO is full.                                                                                                                                  | Read UART_RESUME register.                                                 |
|              4 | Status FIFO interrupt          | Status FIFO triggers level reached.                                                                                                                                                       | Read STATUS FIFO.                                                          |
|              5 | TX status                      | UART_THR empty before EOF sent. Last bit of transmission of the IrDA frame occurred, but with an underrun error OR Transmission of the last bit of the IrDA frame completed successfully. | Read the UART_RESUME register OR Read the UART_IIR_IRDA register.          |
|              6 | Receiver line status interrupt | CRC, ABORT, or frame-length error is written into the STATUS FIFO.                                                                                                                        | Read the STATUS FIFO (read until empty - maximum of eight reads required). |
|              7 | Received EOF                   | Received end-of-frame                                                                                                                                                                     | Read the UART_IIR_IRDA register.                                           |

## 12.2.4.4.5.2.2 Wake-Up Interrupts

The wake-up interrupt for IrDA mode has the same function as that for UART mode (see Section 12.2.4.4.5.1.2, Wake-Up Interrupt ).

## 12.2.4.4.5.3 CIR Mode Interrupt Management

## 12.2.4.4.5.3.1 CIR Interrupts

The CIR function generates interrupts that can be enabled and disabled by writing to the appropriate bit in the interrupt enable register (UART\_IER\_CIR). The interrupt status of the device can be checked by reading the interrupt identification register (UART\_IIR\_CIR).

The UART, IrDA, and CIR modes have different interrupts in the UART module and, therefore, different UART\_IER\_CIR and UART\_IIR\_CIR mappings, depending on the selected mode.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

Table 12-101 lists the interrupt modes to be maintained. In CIR mode, the sole purpose of the UART\_IIR\_CIR[5] TX\_STATUS\_IT bit is to indicate that the last bit of infrared data was passed to the TX pin.

Table 12-101. CIR Mode Interrupts

|   IIR_CIR Bit Number | Interrupt Type   | Interrupt Source                                                           | Interrupt Reset Method                                                  |
|----------------------|------------------|----------------------------------------------------------------------------|-------------------------------------------------------------------------|
|                    0 | N/A for CIR mode | N/A for CIR mode                                                           | N/A for CIR mode                                                        |
|                    1 | THR interrupt    | TFE (THR empty) (FIFO disabled) TX FIFO below trigger level (FIFO enabled) | Write to the UART_THR register until the interrupt condition disappears |
|                    2 | N/A for CIR mode | N/A for CIR mode                                                           | N/A for CIR mode                                                        |
|                    3 | N/A for CIR mode | N/A for CIR mode                                                           | N/A for CIR mode                                                        |
|                    4 | N/A for CIR mode | N/A for CIR mode                                                           | N/A for CIR mode                                                        |
|                    5 | TX status        | Transmission of the last bit of the frame is complete successfully         | Read the UART_IIR_CIR register                                          |
|                    6 | N/A for CIR mode | N/A for CIR mode                                                           | N/A for CIR mode                                                        |
|                    7 | N/A for CIR mode | N/A for CIR mode                                                           | N/A for CIR mode                                                        |

## 12.2.4.4.5.3.2 Wake-Up Interrupts

The wake-up interrupt for CIR mode has the same function as that for UART mode (see Section 12.2.4.4.5.1.2, Wake-Up Interrupt ).

## 12.2.4.4.6 UART FIFO Management

The FIFO is accessed by reading and writing the UART\_RHR and UART\_THR registers. Parameters are controlled using the FIFO control register (UART\_FCR) and supplementary control register (UART\_SCR). Reading the UART\_SSR[0] TX\_FIFO\_FULL bit at 1 means the FIFO is full.

The UART\_TLR register controls the FIFO trigger level, which enables DMA and interrupt generation. After reset, transmit (TX) and receive (RX) FIFOs are disabled; thus, the trigger level is the default value of 1 byte. Figure 12-110 shows the FIFO management registers.

## Note

Data in the UART\_RHR register is not overwritten when an overflow occurs.

## Note

The UART\_SFLSR, UART\_SFREGL, and UART\_SFREGH status registers are used in IrDA mode only. For information about their use, see Section 12.2.4.4.8.3.3, IrDA Data Formatting .

## Note

Bits UART\_FCR[2] TX\_FIFO\_CLEAR and UART\_FCR[1] RX\_FIFO\_CLEAR are automatically cleared by hardware after 4 × + 5 × UARTi\_FCLK clock cycles. This delay is needed to finish the resetting of the corresponding FIFO and DMA control registers.

<!-- image -->

Figure 12-110. UART FIFO Management Registers

<!-- image -->

12.2.4.4.6.1 FIFO Trigger

12.2.4.4.6.1.1 Transmit FIFO Trigger

Table 12-102 lists the TX FIFO trigger level settings.

Table 12-102. UART TX FIFO Trigger Level Setting Summary

|   SCR[6] | TLR[3:0]   | TX FIFO Trigger Level                                                                                                                                                                                                                                                                                     |
|----------|------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|        0 | = 0x0      | Defined by the UART_FCR[5-4] TX_FIFO_TRIG bit field (8,16, 32, or 56 spaces)                                                                                                                                                                                                                              |
|        0 | != 0x0     | Defined by the UART_TLR[3-0] TX_FIFO_TRIG_DMA bit field (from 4 to 60 spaces with a granularity of 4 spaces)                                                                                                                                                                                              |
|        1 | Value      | Defined by the concatenated value of TX_FIFO_TRIG_DMA and TX_FIFO_TRIG (from 1 to 63 spaces with a granularity of 1 space) Note: The combination of TX_FIFO_TRIG_DMA = 0x0 and TX_FIFO_TRIG = 0x0 (all zeros) is not supported (minimum of 1 space required). All zeros result in unpredictable behavior. |

## 12.2.4.4.6.1.2 Receive FIFO Trigger

Table 12-103 lists the RX FIFO trigger-level settings.

<!-- image -->

[www.ti.com](https://www.ti.com/)

|   SCR[7] | TLR[7:4]   | RX FIFO Trigger Level                                                                                                                                                              |
|----------|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|        0 | = 0x0      | Defined by the UART_FCR[7-6] RX_FIFO_TRIG bit field (8,16, 56, or 60 characters)                                                                                                   |
|        0 | != 0x0     | Defined by the UART_TLR[7-4] RX_FIFO_TRIG_DMA bit field (from 4 to 60 characters with a granularity of 4 characters)                                                               |
|        1 | Value      | Defined by the concatenated value of RX_FIFO_TRIG_DMA and RX_FIFO_TRIG (from 1 to 63 characters with a granularity of 1 character)                                                 |
|          |            | Note: The combination of RX_FIFO_TRIG_DMA = 0x0 and RX_FIFO_TRIG = 0x0 (all zeros) is not supported (minimum of 1 character required). All zeros result in unpredictable behavior. |

## Table 12-103. UART RX FIFO Trigger-Level Setting Summary

The receive threshold is programmed using the UART\_TCR[7-4] RX\_FIFO\_TRIG\_START and UART\_TCR[3-0] RX\_FIFO\_TRIG\_HALT bit fields:

- Trigger levels from 0 to 60 bytes are available with a granularity of 4 (trigger level = 4 × [4-bit register value]).
- To ensure correct device operation, ensure that RX\_FIFO\_TRIG\_HALT &gt; RX\_FIFO\_TRIG when auto-RTS is enabled.

Delay = [4 + 16 × (1 + CHAR\_LENGTH + Parity + Stop - 0.5)] × Baud\_rate + 4 × FCLK

## Note

The RTS signal is deasserted after the UART module receives the data over RX\_FIFO\_TRIG\_HALT. Delay means how long the UART module takes to deassert the RTS signal after reaching RX\_FIFO\_TRIG\_HALT.

- In FIFO interrupt mode with flow control, ensure that the trigger level to HALT transmission is greater than or equal to the RX FIFO trigger level (the UART\_TCR[7-4] RX\_FIFO\_TRIG\_START bit field or the UART\_FCR[7-6] RX\_FIFO\_TRIG bit field); otherwise, FIFO operation stalls. In FIFO DMA mode with flow control, this concept does not exist, because a DMA request is sent when a byte is received.

## 12.2.4.4.6.2 FIFO Interrupt Mode

In FIFO interrupt mode (the FIFO control register UART\_FCR[0] FIFO\_EN bit is set to 1 and relevant interrupts are enabled by the UART\_IER\_UART register), an interrupt signal informs the processor of the status of the receiver and transmitter. These interrupts are raised when the RX/TX FIFO threshold (the UART\_TLR[7-4] RX\_FIFO\_TRIG\_DMA and UART\_TLR[3-0] TX\_FIFO\_TRIG\_DMA bit fields or the UART\_FCR[7-6] RX\_FIFO\_TRIG and UART\_FCR[5-4] TX\_FIFO\_TRIG bit fields, respectively) is reached.

The interrupt signals instruct the Host CPU to transfer data to the destination (from the UART in receive mode and/or from any source to the UART FIFO in transmit mode).

When UART flow control is enabled with interrupt capabilities, the UART flow control FIFO threshold (the UART\_TCR[3-0] RX\_FIFO\_TRIG\_HALT bit field) must be greater than or equal to the RX FIFO threshold.

Figure 12-111 shows the generation of the RX FIFO interrupt request.

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 12-111. UART RX FIFO Interrupt Request Generation

<!-- image -->

In receive mode, no interrupt is generated until the RX FIFO reaches its threshold. Once low, the interrupt can be deasserted only when the Host CPU has handled enough bytes to put the FIFO level below threshold. The flow control threshold is set at a higher value than the FIFO threshold.

Figure 12-112 shows the generation of the TX FIFO interrupt request.

<!-- image -->

Figure 12-112. UART TX FIFO Interrupt Request Generation

In transmit mode, an interrupt request is automatically asserted when the TX FIFO is empty. This request is deasserted when the TX FIFO crosses the threshold level. The interrupt line is deasserted until a sufficient number of elements is transmitted to go below the TX FIFO threshold.

## 12.2.4.4.6.3 FIFO Polled Mode Operation

In FIFO polled mode (the UART\_FCR[0] FIFO\_EN bit is set to 0 and the relevant interrupts are disabled by the UART\_IER\_UART register), the status of the receiver and transmitter can be checked by polling the line status register (UART\_LSR\_UART).

This mode is an alternative to the FIFO interrupt mode of operation in which the status of the receiver and transmitter is automatically determined by sending interrupts to the Host CPU.

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.2.4.4.6.4 FIFO DMA Mode Operation

Although the DMA operation includes four modes (DMA modes 0 through 3), the information in UART Hardware Requests , assumes that mode 1 is used. (Mode 2 and mode 3 are legacy modes that use only one DMA request for each module.)

In mode 2, the remaining DMA request is used for RX. In mode 3, the remaining DMA request is used for TX.

DMA requests in mode 2 and mode 3 use the signals (where i = 0 to ).

signals are not used by the module in mode 2 and mode 3:

The DMA mode and signals usage can be selected as follows:

- When the UART\_SCR[0] DMA\_MODE\_CTL bit is set to 0, setting the UART\_FCR[3] DMA\_MODE bit to 0 enables DMA mode 0. Setting the UART\_FCR[3] DMA\_MODE bit to 1 enables DMA mode 1.
- When the UART\_SCR[0] DMA\_MODE\_CTL bit is set to 1, the UART\_SCR[2-1] DMA\_MODE\_2 bit field determines DMA mode 0 to mode 3 based on the supplementary control register (UART\_SCR) description.

## For example:

- If no DMA operation is desired, set the UART\_SCR[0] DMA\_MODE\_CTL bit to 1 and the UART\_SCR[2-1] DMA\_MODE\_2 bit field to 0x0. (The DMA\_MODE bit is discarded.)
- If DMA mode 1 is desired, set the UART\_SCR[0] DMA\_MODE\_CTL bit to 0 and the UART\_FCR[3] DMA\_MODE bit to 1, or set the UART\_SCR[0] DMA\_MODE\_CTL bit to 1 and the UART\_SCR[2-1] DMA\_MODE\_2 bit field to 01. (The UART\_FCR[3] DMA\_MODE bit is discarded.)

If the FIFOs are disabled (the UART\_FCR[0] FIFO\_EN bit is set to 0), the DMA occurs in single-character transfers.

When DMA mode 0 is programmed, the signals associated with DMA operation are not active.

Depending on UART\_MDR3[2] SET\_DMA\_TX\_THRESHOLD, the threshold can be programmed different ways:

- SET\_TX\_DMA\_THRESHOLD = 1:

The threshold value will be the value of the UART\_TX\_DMA\_THRESHOLD register. If SET\_TX\_DMA\_THRESHOLD + TX trigger spaces 64, then the default method of threshold is used: threshold value = TX FIFO size.

- SET\_TX\_DMA\_THRESHOLD = 0:

The threshold value = TX FIFO size TX trigger space. The TX DMA line is asserted if the TX FIFO level is lower then the threshold. It remains asserted until TX trigger spaces number of bytes are written into the FIFO. The DMA line is then deasserted and the FIFO level is compared with the threshold value.

## 12.2.4.4.6.4.1 DMA sequence to disable TX DMA

In order to disable TX DMA if it is not needed anymore (e.g. all transfers are done and UART idle mode is desired), the following sequence must be use

1. DMA mode 1 is set (both TX/RX DMA) by registers UART\_SCR[0] DMA\_MODE\_CTL = 0 and UART\_FCR[3] DMA\_MODE = 1:
- a. Set the UART\_SCR[2-1] DMA\_MODE\_2 bit fields to 01 (DMA mode 1)
- b. Set the UART\_SCR[0] DMA\_MODE\_CTL bit to1 (this setting of UART\_SCR[0] DMA\_MODE-CTL will ignores UART\_FCR[3] DMA\_MODE\_CTL bit)

## Note

It is strongly suggested to do steps 'a' and 'b' in two separate write in order to avoid malfunction of the device.

- c. Set the UART\_FCR[3] DMA\_MODE bit to 0. It is not necessary but suggested to avoid restore of DMA mode 1 during accidental reset of UART\_SCR[0] DMA\_MODE\_CTL bit. Be sure that all data was read out from RX FIFO and if it possible disable the RX side. In UART mode the RTS/CTS or XOFF/XON

<!-- image -->

protocol can be used. In IrDA modes RX can be forcibly disabled by setting UART\_ACREG[5] DIS\_IR\_RX bit

## Note

There can be RX DATA loss during the next steps if all DATA was not read out or there was an ongoing reception!

- d. Set the UART\_FCR[2-1] DMA\_MODE bit field to 11 (clear TX and RX FIFO and resets its counter logic to 0. Returns to 0 after clearing FIFO).
- e. Set the UART\_SCR[2-1] DMA\_MODE\_2 bit field to 10 (DMA mode 2, RX only).
- f. Set the UART\_FCR[2-1] DMA\_MODE bit field to 11 (clear TX and RX FIFO and the DMA request again).
- g. Set the UART\_SCR[2-1] DMA\_MODE\_2 bit field to 00 (no DMA) or keep 10 if RX DMA is needed.
2. DMA mode 1 is set (both TX/RX DMA) by registers UART\_FCR[3] DMA\_MODE = 0 and UART\_SCR[0] DMA\_MODE\_CTL = 1, UART\_SCR[2-1] DMA\_MODE\_2 = 01. It is almost the same as above, but steps 'a', and 'b' can be skipped:
- a. Set the UART\_FCR[3] DMA\_MODE bit to 0. It is not necessary but suggested to avoid restore of DMA mode 1 during accidental reset of UART\_SCR[0] DMA\_MODE\_CTL bit. Be sure that all data was read out from RX FIFO and if it possible disable the RX side. In UART mode the RTS/CTS or XOFF/XON protocol can be used. In IrDA modes RX can be forcibly disabled by setting UART\_ACREG[5] DIS\_IR\_RX bit

## Note

There can be RX DATA loss during the next steps if all DATA was not read out or there was an ongoing reception!

- b. Set the UART\_FCR[2-1] DMA\_MODE bit field to 11 (clear TX and RX FIFO and resets its counter logic to 0. Returns to 0 after clearing FIFO).
- c. Set the UART\_SCR[2-1] DMA\_MODE\_2 bit field to 10 (DMA mode 2, RX only).
- d. Set the UART\_FCR[2-1] DMA\_MODE bit field to 11 (clear TX and RX FIFO and the DMA request again).
- e. Set the UART\_SCR[2-1] DMA\_MODE\_2 bit field to 00 (no DMA) or keep 10 if RX DMA is needed.
3. DMA mode 3 is set (TX DMA only) by registers UART\_FCR[3] DMA\_MODE = 0 and UART\_SCR[0] DMA\_MODE\_CTL = 1, UART\_SCR[2-1] DMA\_MODE\_2 = 11. It is the same as above:
- a. Set the UART\_FCR[3] DMA\_MODE bit to 0. It is not necessary but suggested to avoid restore of DMA mode 1 during accidental reset of UART\_SCR[0] DMA\_MODE\_CTL bit. Be sure that all data was read out from RX FIFO and if it possible disable the RX side. In UART mode the RTS/CTS or XOFF/XON protocol can be used. In IrDA modes RX can be forcibly disabled by setting UART\_ACREG[5] DIS\_IR\_RX bit

## Note

There can be RX DATA loss during the next steps if all DATA was not read out or there was an ongoing reception!

- b. Set the UART\_FCR[2-1] DMA\_MODE bit field to 11 (clear TX and RX FIFO and resets its counter logic to 0. Returns to 0 after clearing FIFO).
- c. Set the UART\_SCR[2-1] DMA\_MODE\_2 bit field to 10 (DMA mode 2, RX only).
- d. Set the UART\_FCR[2-1] DMA\_MODE bit field to 11 (clear TX and RX FIFO and the DMA request again).
- e. Set the UART\_SCR[2-1] DMA\_MODE\_2 bit field to 00 (no DMA) or keep 10 if RX DMA is needed.

## 12.2.4.4.6.4.2 DMA Transfers (DMA Mode 1, 2, or 3)

Figure 12-113 through Figure 12-116 show the supported DMA operations.

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 12-113. UART Receive FIFO DMA Request Generation (32 Characters)

<!-- image -->

In receive mode, a DMA request is generated when the RX FIFO reaches its threshold level defined in the trigger level register (UART\_TLR). This request is deasserted when the number of bytes defined by the threshold level is read by the device DMA controllers.

In transmit mode, a DMA request is automatically asserted when the TX FIFO is empty. This request is deasserted when the number of bytes defined by the number of spaces in the UART\_TLR register is written by the device DMA controllers. If an insufficient number of characters is written, the DMA request stays active.

Figure 12-114. UART Transmit FIFO DMA Request Generation (56 Spaces)

<!-- image -->

The DMA request is again asserted if the FIFO can receive the number of bytes defined by the UART\_TLR register.

The threshold can be programmed in a number of ways. Figure 12-114 shows a DMA transfer operating with a space setting of 56 that can arise from using the auto settings in the UART\_FCR[5-4] TX\_FIFO\_TRIG bit field or the UART\_TLR[3-0] TX\_FIFO\_TRIG\_DMA bit field concatenated with the TX\_FIFO\_TRIG bit field.

<!-- image -->

The setting of 56 spaces in the UART module must correlate with the settings of the device DMA controllers, so that the buffer does not overflow (program the DMA request size of the LH controller to equal the number of spaces in the UART module).

Figure 12-115 shows an example with eight spaces to show the buffer level crossing the space threshold. The LH DMA controller settings must correspond to those of the UART module.

<!-- image -->

uart-028

Figure 12-115. UART Transmit FIFO DMA Request Generation (8 Spaces)

The next example shows the setting of one space that uses the DMA for each transfer of one character to the transmit buffer (see Figure 12-116). The buffer is filled faster than the baud rate at which data is transmitted to the TX pin. Eventually, the buffer is completely full and the DMA operations stop transferring data to the transmit buffer.

On two occasions, the buffer holds the maximum amount of data words; shortly after this, the DMA is disabled to show the slower transmission of the data words to the TX pin. Eventually, the buffer is emptied at the rate specified by the baud rate settings of the UART\_DLL and UART\_DLH registers.

The DMA settings must correspond to the system LH DMA controller settings to ensure correct operation of this logic.

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 12-116. UART Transmit FIFO DMA Request Generation (1 Space)

<!-- image -->

The final example illustrates the setting of eight spaces but setting the TX DMA threshold directly by setting UART\_MDR3[1] NONDEFAULT\_FREQ bit and UART\_TX\_DMA\_THRESHOLD register (see Figure 12-117). In the example, the UART\_TX\_DMA\_THRESHOLD[5-0] TX\_DMA\_THRESHOLD = 3 and the trigger level is 8. The buffer is filled at a faster rate than the BAUD rate transmits data to the TX pin. The buffer is filled with 8 bytes and the DMA operations stop transferring data to the transmit buffer. When the buffer is emptied to the threshold level by transmission, the DMA operation activates again to fill the buffer with 8 bytes.

Eventually, the buffer will be emptied at the rate specified by the BAUD Rate settings of the UART\_DLL and UART\_DLH registers.

If the selected threshold level + trigger level exceeds max buffer size, then the original TX DMA threshold method is used to prevent TX overrun, regardless of the UART\_MDR3[1] NONDEFAULT\_FREQ value.

The DMA settings should correspond to the system Local Host DMA controller settings in order to ensure the correct operation of this logic.

<!-- image -->

<!-- image -->

uart-036

Figure 12-117. UART Transmit FIFO DMA Request Generation Using Direct TX DMA Threshold Programming. (Threshold = 3; Spaces = 8)

## 12.2.4.4.6.4.3 DMA Transmission

Figure 12-118 shows DMA transmission.

Figure 12-118. DMA Transmission

<!-- image -->

1. Data to be transmitted are put in the device memory reserved for UART transmission by the DMA:
- a. Until the TX FIFO trigger level is not reached, a DMA request is generated
- b. An element (1 byte) is transferred from the SDRAM to the TX FIFO at each DMA request (DMA element synchronization).
2. Data in the TX FIFO are automatically transmitted.
3. The end of the transmission is signaled by the UART\_THR empty (TX FIFO empty).

## Note

In IrDA mode, the transmission does not end immediately after the TX FIFO empties, at which point the last data byte, the CRC field, and the stop flag still must be transmitted; thus, the end of transmission occurs a few milliseconds after the UART\_THR register empties.

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.2.4.4.6.4.4 DMA Reception

Figure 12-119 shows DMA reception.

Figure 12-119. DMA Reception

<!-- image -->

1. Enable the reception.
2. Received data are put in the RX FIFO.
3. Data are transferred from the RX FIFO to the device memory by the DMA:
- a. At each received byte, the RX FIFO trigger level (one character) is reached and a DMA request is generated.
- b. An element (1 byte) is transferred from the RX FIFO to the SDRAM at each DMA request (DMA element synchronization).
4. The end of the reception is signaled by the EOF interrupt.

## 12.2.4.4.7 UART Mode Selection

12.2.4.4.7.1 Register Access Modes

## 12.2.4.4.7.1.1 Operational Mode and Configuration Modes

Register access depends on the register access mode, although register access modes are not correlated to functional mode selection. Three different modes are available:

- Operational mode
- Configuration mode A
- Configuration mode B

Operational mode is the selected mode when the function is active; serial data transfer can be performed in this mode.

Configuration mode A and configuration mode B are used during module initialization steps. These modes enable access to configuration registers, which are hidden in the operational mode. The modes are used when the module is inactive (no serial data transfer processed) and only for initialization or reconfiguration of the module.

The value of the UART\_LCR register determines the register access mode (see Table 12-104).

Table 12-104. UART Register Access Mode Programming (Using UART\_LCR)

| Mode                 | Condition                                   |
|----------------------|---------------------------------------------|
| Configuration mode A | UART_LCR[7] = 0x1 and UART_LCR[7-0] != 0xBF |
| Configuration mode B | UART_LCR[7] = 0x1 and UART_LCR[7-0] = 0xBF  |
| Operational mode     | UART_LCR[7] = 0x0                           |

## 12.2.4.4.7.1.2 Register Access Submode

In each access register mode (operational mode or configuration mode A/B), some register accesses are conditional on the programming of a submode (MSR\_SPR, TCR\_TLR, and XOFF). These registers are identified in Table 12-127, UART Load FIFO Triggers Defined by the Concatenated Value .

Table 12-105 through Table 12-107 summarize the register access submodes.

## Table 12-105. UART Subconfiguration Mode A Summary

| Mode    | Condition                                |
|---------|------------------------------------------|
| MSR_SPR | (UART_EFR[4] = 0x0 or UART_MCR[6] = 0x0) |
| TCR_TLR | UART_EFR[4] = 0x1 and UART_MCR[6] = 0x1  |

## Table 12-106. UART Subconfiguration Mode B Summary

| Mode    | Condition                                |
|---------|------------------------------------------|
| TCR_TLR | UART_EFR[4] = 0x1 and UART_MCR[6] = 0x1  |
| XOFF    | (UART_EFR[4] = 0x0 or UART_MCR[6] = 0x0) |

## Table 12-107. UART Suboperational Mode Summary

| Mode    | Condition                               |
|---------|-----------------------------------------|
| MSR_SPR | UART_EFR[4] = 0x0 or UART_MCR[6] = 0x0  |
| TCR_TLR | UART_EFR[4] = 0x1 and UART_MCR[6] = 0x1 |

## 12.2.4.4.7.1.3 Registers Available for the Register Access Modes

Table 12-108 lists the names of the register bits in each access register mode. Gray shading indicates that the register does not depend on the register access mode (available in all modes).

## Table 12-108. UART Register Access Mode Overview

| Address Offset   | Registers            | Registers            | Registers             | Registers             | Registers           | Registers           |
|------------------|----------------------|----------------------|-----------------------|-----------------------|---------------------|---------------------|
| Address Offset   | Configuration Mode A | Configuration Mode A | Configuration Mode B  | Configuration Mode B  | Operational Mode    | Operational Mode    |
| Address Offset   | Read                 | Write                | Read                  | Write                 | Read                | Write               |
| 0x000            | UART_DLL             | UART_DLL             | UART_DLL              | UART_DLL              | UART_RHR            | UART_THR            |
| 0x004            | UART_DLH             | UART_DLH             | UART_DLH              | UART_DLH              | UART_IER_UART       | UART_IER_UART       |
| 0x008            | UART_IIR_UART        | UART_FCR             | UART_EFR              | UART_EFR              | UART_IIR_UART       | UART_FCR            |
| 0x00C            | UART_LCR             | UART_LCR             | UART_LCR              | UART_LCR              | UART_LCR            | UART_LCR            |
| 0x010            | UART_MCR             | UART_MCR             | UART_XON1_AD DR1      | UART_XON1_AD DR1      | UART_MCR            | UART_MCR            |
| 0x014            | UART_LSR_UART        | -                    | UART_XON2_AD DR2      | UART_XON2_AD DR2      | UART_LSR_UART       | -                   |
| 0x018            | UART_MSR / UART_TCR  | UART_TCR             | UART_TCR / UART_XOFF1 | UART_TCR / UART_XOFF1 | UART_MSR / UART_TCR | UART_TCR            |
| 0x01C            | UART_SPR / UART_TLR  | UART_SPR / UART_TLR  | UART_TLR / UART_XOFF2 | UART_TLR / UART_XOFF2 | UART_SPR / UART_TLR | UART_SPR / UART_TLR |
| 0x020            | UART_MDR1            | UART_MDR1            | UART_MDR1             | UART_MDR1             | UART_MDR1           | UART_MDR1           |
| 0x024            | UART_MDR2            | UART_MDR2            | UART_MDR2             | UART_MDR2             | UART_MDR2           | UART_MDR2           |
| 0x028            | UART_SFLSR           | UART_TXFLL           | UART_SFLSR            | UART_TXFLL            | UART_SFLSR          | UART_TXFLL          |
| 0x02C            | UART_RESUME          | UART_TXFLH           | UART_RESUME           | UART_TXFLH            | UART_RESUME         | UART_TXFLH          |
| 0x030            | UART_SFREGL          | UART_RXFLL           | UART_SFREGL           | UART_RXFLL            | UART_SFREGL         | UART_RXFLL          |
| 0x034            | UART_SFREGH          | UART_RXFLH           | UART_SFREGH           | UART_RXFLH            | UART_SFREGH         | UART_RXFLH          |
| 0x038            | UART_UASR            | -                    | UART_UASR             | -                     | UART_BLR            | UART_BLR            |
| 0x03C            | -                    | -                    | -                     | -                     | UART_ACREG          | UART_ACREG          |
| 0x040            | UART_SCR             | UART_SCR             | UART_SCR              | UART_SCR              | UART_SCR            | UART_SCR            |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

Table 12-108. UART Register Access Mode Overview (continued)

| Address Offset   | Registers              | Registers              | Registers              | Registers              | Registers              | Registers              |
|------------------|------------------------|------------------------|------------------------|------------------------|------------------------|------------------------|
| Address Offset   | Configuration Mode A   | Configuration Mode A   | Configuration Mode B   | Configuration Mode B   | Operational Mode       | Operational Mode       |
| Address Offset   | Read                   | Write                  | Read                   | Write                  | Read                   | Write                  |
| 0x044            | UART_SSR               | -                      | UART_SSR               | -                      | UART_SSR               | -                      |
| 0x048            | -                      | -                      | -                      | -                      | UART_EBLR              | UART_EBLR              |
| 0x050            | UART_MVR               | -                      | UART_MVR               | -                      | UART_MVR               | -                      |
| 0x054            | UART_SYSC              | UART_SYSC              | UART_SYSC              | UART_SYSC              | UART_SYSC              | UART_SYSC              |
| 0x058            | UART_SYSS              | -                      | UART_SYSS              | -                      | UART_SYSS              | -                      |
| 0x05C            | UART_WER               | UART_WER               | UART_WER               | UART_WER               | UART_WER               | UART_WER               |
| 0x060            | UART_CFPS              | UART_CFPS              | UART_CFPS              | UART_CFPS              | UART_CFPS              | UART_CFPS              |
| 0x064            | UART_RXFIFO_L VL       | UART_RXFIFO_L VL       | UART_RXFIFO_L VL       | UART_RXFIFO_L VL       | UART_RXFIFO_L VL       | UART_RXFIFO_L VL       |
| 0x068            | UART_TXFIFO_LV L       | UART_TXFIFO_LV L       | UART_TXFIFO_LV L       | UART_TXFIFO_LV L       | UART_TXFIFO_LV L       | UART_TXFIFO_LV L       |
| 0x06C            | UART_IER2              | UART_IER2              | UART_IER2              | UART_IER2              | UART_IER2              | UART_IER2              |
| 0x070            | UART_ISR2              | UART_ISR2              | UART_ISR2              | UART_ISR2              | UART_ISR2              | UART_ISR2              |
| 0x074            | UART_FREQ_SEL          | UART_FREQ_SEL          | UART_FREQ_SEL          | UART_FREQ_SEL          | UART_FREQ_SEL          | UART_FREQ_SEL          |
| 0x080            | UART_MDR3              | UART_MDR3              | UART_MDR3              | UART_MDR3              | UART_MDR3              | UART_MDR3              |
| 0x084            | UART_TX_DMA_T HRESHOLD | UART_TX_DMA_T HRESHOLD | UART_TX_DMA_T HRESHOLD | UART_TX_DMA_T HRESHOLD | UART_TX_DMA_T HRESHOLD | UART_TX_DMA_T HRESHOLD |

## 12.2.4.4.7.2 UART/RS-485/IrDA (SIR, MIR, FIR)/CIR Mode Selection

To select a mode, set the UART\_MDR1[2:0] MODE\_SELECT bit field (see Table 12-109).

Table 12-109. UART Mode Selection

| Value   | Mode               |
|---------|--------------------|
| 0x0:    | UART 16× mode      |
| 0x1:    | SIR mode           |
| 0x2:    | UART 16× auto-baud |
| 0x3:    | UART 13× mode      |
| 0x4:    | MIR mode           |
| 0x5:    | FIR mode           |
| 0x6:    | CIR mode           |

MODE\_SELECT is effective when the module is in operational mode (see Section 12.2.4.4.7.1, Register Access Modes ).

To select a RS-485 mode, set the UART\_MDR3[4] DIR\_EN bit field to 0x1.

## 12.2.4.4.7.2.1 Registers Available for the UART Function

Only the registers listed in Table 12-110 are used for the UART function.

Table 12-110. UART Mode Register Overview

| Address Offset   | Registers (1) (2)    | Registers (1) (2)    | Registers (1) (2)    | Registers (1) (2)    | Registers (1) (2)    | Registers (1) (2)    |
|------------------|----------------------|----------------------|----------------------|----------------------|----------------------|----------------------|
| Address Offset   | Configuration Mode A | Configuration Mode A | Configuration Mode B | Configuration Mode B | Operational Mode     | Operational Mode     |
| Address Offset   | Read                 | Write                | Read                 | Write                | Read                 | Write                |
| 0x000            | UART_DLL             | UART_DLL             | UART_DLL             | UART_DLL             | UART_RHR             | UART_THR             |
| 0x004            | UART_DLH             | UART_DLH             | UART_DLH             | UART_DLH             | UART_IER_UART (UART) | UART_IER_UART (UART) |
| 0x008            | UART_IIR_UART        | UART_FCR             | UART_EFR [4]         | UART_EFR [4]         | UART_IIR_UART (UART) | UART_FCR (UART)      |

## Table 12-110. UART Mode Register Overview (continued)

<!-- image -->

| Address Offset   | Registers (1) (2)      | Registers (1) (2)      | Registers (1) (2)      | Registers (1) (2)      | Registers (1) (2)      | Registers (1) (2)      |
|------------------|------------------------|------------------------|------------------------|------------------------|------------------------|------------------------|
| Address Offset   | Configuration Mode A   | Configuration Mode A   | Configuration Mode B   | Configuration Mode B   | Operational Mode       | Operational Mode       |
| Address Offset   | Read                   | Write                  | Read                   | Write                  | Read                   | Write                  |
| 0x00C            | UART_LCR               | UART_LCR               | UART_LCR               | UART_LCR               | UART_LCR               | UART_LCR               |
| 0x010            | UART_MCR               | UART_MCR               | UART_XON1_AD DR1       | UART_XON1_AD DR1       | UART_MCR               | UART_MCR               |
| 0x014            | UART_LSR_UART (UART)   | -                      | UART_XON2_AD DR2       | UART_XON2_AD DR2       | UART_LSR_UART (UART)   | -                      |
| 0x018            | UART_MSR/ UART_TCR     | UART_TCR               | UART_XOFF1/ UART_TCR   | UART_XOFF1/ UART_TCR   | UART_MSR/ UART_TCR     | UART_TCR               |
| 0x01C            | UART_TLR/ UART_SPR     | UART_TLR/ UART_SPR     | UART_TLR/ UART_XOFF2   | UART_TLR/ UART_XOFF2   | UART_TLR/ UART_SPR     | UART_TLR/ UART_SPR     |
| 0x020            | UART_MDR1              | UART_MDR1 [2-0]        | UART_MDR1 [2-0]        | UART_MDR1 [2-0]        | UART_MDR1 [2-0]        | UART_MDR1 [2-0]        |
| 0x024            | UART_MDR2              | UART_MDR2              | UART_MDR2              | UART_MDR2              | UART_MDR2              | UART_MDR2              |
| 0x028            | -                      | -                      | -                      | -                      | -                      | -                      |
| 0x02C            | -                      | -                      | -                      | -                      | -                      | -                      |
| 0x030            | -                      | -                      | -                      | -                      | -                      | -                      |
| 0x034            | -                      | -                      | -                      | -                      | -                      | -                      |
| 0x038            | UART_UASR              | -                      | UART_UASR              | -                      | -                      | -                      |
| 0x03C            | -                      | -                      | -                      | -                      | -                      | -                      |
| 0x040            | UART_SCR               | UART_SCR               | UART_SCR               | UART_SCR               | UART_SCR               | UART_SCR               |
| 0x044            | UART_SSR               | -                      | UART_SSR               | -                      | UART_SSR               | -                      |
| 0x048            | -                      | -                      | -                      | -                      | -                      | -                      |
| 0x050            | UART_MVR               | -                      | UART_MVR               | -                      | UART_MVR               | -                      |
| 0x054            | UART_SYSC              | UART_SYSC              | UART_SYSC              | UART_SYSC              | UART_SYSC              | UART_SYSC              |
| 0x058            | UART_SYSS              | -                      | UART_SYSS              | -                      | UART_SYSS              | -                      |
| 0x05C            | UART_WER               | UART_WER               | UART_WER               | UART_WER               | UART_WER               | UART_WER               |
| 0x060            | -                      | -                      | -                      | -                      | -                      | -                      |
| 0x064            | UART_RXFIFO_L VL       | UART_RXFIFO_L VL       | UART_RXFIFO_L VL       | UART_RXFIFO_L VL       | UART_RXFIFO_L VL       | UART_RXFIFO_L VL       |
| 0x068            | UART_TXFIFO_LV L       | UART_TXFIFO_LV L       | UART_TXFIFO_LV L       | UART_TXFIFO_LV L       | UART_TXFIFO_LV L       | UART_TXFIFO_LV L       |
| 0x06C            | UART_IER2              | UART_IER2              | UART_IER2              | UART_IER2              | UART_IER2              | UART_IER2              |
| 0x070            | UART_ISR2              | UART_ISR2              | UART_ISR2              | UART_ISR2              | UART_ISR2              | UART_ISR2              |
| 0x074            | UART_FREQ_SEL          | UART_FREQ_SEL          | UART_FREQ_SEL          | UART_FREQ_SEL          | UART_FREQ_SEL          | UART_FREQ_SEL          |
| 0x080            | UART_MDR3              | UART_MDR3              | UART_MDR3              | UART_MDR3              | UART_MDR3              | UART_MDR3              |
| 0x084            | UART_TX_DMA_T HRESHOLD | UART_TX_DMA_T HRESHOLD | UART_TX_DMA_T HRESHOLD | UART_TX_DMA_T HRESHOLD | UART_TX_DMA_T HRESHOLD | UART_TX_DMA_T HRESHOLD |

## 12.2.4.4.7.2.2 Registers Available for the IrDA Function

Only the registers listed in Table 12-111 are used for the IrDA function.

Table 12-111. IrDA Mode Register Overview

| Address Offset   | Registers (1) (2)    | Registers (1) (2)    | Registers (1) (2)    | Registers (1) (2)    | Registers (1) (2)   | Registers (1) (2)   |
|------------------|----------------------|----------------------|----------------------|----------------------|---------------------|---------------------|
| Address Offset   | Configuration Mode A | Configuration Mode A | Configuration Mode B | Configuration Mode B | Operational Mode    | Operational Mode    |
| Address Offset   | Read                 | Write                | Read                 | Write                | Read                | Write               |
| 0x000            | UART_DLL             | UART_DLL             | UART_DLL             | UART_DLL             | UART_RHR            | UART_THR            |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 12-111. IrDA Mode Register Overview (continued)

| Address Offset   | Registers (1) (2)      | Registers (1) (2)      | Registers (1) (2)      | Registers (1) (2)      | Registers (1) (2)      | Registers (1) (2)      |
|------------------|------------------------|------------------------|------------------------|------------------------|------------------------|------------------------|
| Address Offset   | Configuration Mode A   | Configuration Mode A   | Configuration Mode B   | Configuration Mode B   | Operational Mode       | Operational Mode       |
| Address Offset   | Read                   | Write                  | Read                   | Write                  | Read                   | Write                  |
| 0x004            | UART_DLH               | UART_DLH               | UART_DLH               | UART_DLH               | UART_IER_UART (IrDA)   | UART_IER_UART (IrDA)   |
| 0x008            | UART_IIR_UART          | UART_FCR               | UART_EFR [4]           | UART_EFR [4]           | UART_IIR_UART (IrDA)   | UART_FCR (IrDA)        |
| 0x00C            | UART_LCR [7]           | UART_LCR [7]           | UART_LCR [7]           | UART_LCR [7]           | UART_LCR [7]           | UART_LCR [7]           |
| 0x010            | -                      | -                      | UART_XON1_AD DR1       | UART_XON1_AD DR1       | -                      | -                      |
| 0x014            | UART_LSR_UART (IrDA )  | -                      | UART_XON2_AD DR2       | UART_XON2_AD DR2       | UART_LSR_UART (IrDA)   | -                      |
| 0x018            | UART_MSR/ UART_TCR     | UART_TCR               | UART_TCR               | UART_TCR               | UART_MSR/ UART_TCR     | UART_TCR               |
| 0x01C            | UART_TLR/ UART_SPR     | UART_TLR/ UART_SPR     | UART_TLR               | UART_TLR               | UART_TLR/ UART_SPR     | UART_TLR/ UART_SPR     |
| 0x020            | UART_MDR1              | UART_MDR1              | UART_MDR1              | UART_MDR1              | UART_MDR1              | UART_MDR1              |
| 0x024            | UART_MDR2              | UART_MDR2              | UART_MDR2              | UART_MDR2              | UART_MDR2              | UART_MDR2              |
| 0x028            | UART_SFLSR             | UART_TXFLL             | UART_SFLSR             | UART_TXFLL             | UART_SFLSR             | UART_TXFLL             |
| 0x02C            | UART_RESUME            | UART_TXFLH             | UART_RESUME            | UART_TXFLH             | UART_RESUME            | UART_TXFLH             |
| 0x030            | UART_SFREGL            | UART_RXFLL             | UART_SFREGL            | UART_RXFLL             | UART_SFREGL            | UART_RXFLL             |
| 0x034            | UART_SFREGH            | UART_RXFLH             | UART_SFREGH            | UART_RXFLH             | UART_SFREGH            | UART_RXFLH             |
| 0x038            | -                      | -                      | -                      | -                      | UART_BLR               | UART_BLR               |
| 0x03C            | -                      | -                      | -                      | -                      | UART_ACREG             | UART_ACREG             |
| 0x040            | UART_SCR               | UART_SCR               | UART_SCR               | UART_SCR               | UART_SCR               | UART_SCR               |
| 0x044            | UART_SSR               | -                      | UART_SSR               | -                      | UART_SSR               | -                      |
| 0x048            | -                      | -                      | -                      | -                      | UART_EBLR              | UART_EBLR              |
| 0x050            | UART_MVR               | -                      | UART_MVR               | -                      | UART_MVR               | -                      |
| 0x054            | UART_SYSC              | UART_SYSC              | UART_SYSC              | UART_SYSC              | UART_SYSC              | UART_SYSC              |
| 0x058            | UART_SYSS              | -                      | UART_SYSS              | -                      | UART_SYSS              | -                      |
| 0x05C            | UART_WER [6-4]         | UART_WER [6-4]         | UART_WER [6-4]         | UART_WER [6-4]         | UART_WER [6-4]         | UART_WER [6-4]         |
| 0x060            | -                      | -                      | -                      | -                      | -                      | -                      |
| 0x064            | UART_RXFIFO_L VL       | UART_RXFIFO_L VL       | UART_RXFIFO_L VL       | UART_RXFIFO_L VL       | UART_RXFIFO_L VL       | UART_RXFIFO_L VL       |
| 0x068            | UART_TXFIFO_LV L       | UART_TXFIFO_LV L       | UART_TXFIFO_LV L       | UART_TXFIFO_LV L       | UART_TXFIFO_LV L       | UART_TXFIFO_LV L       |
| 0x06C            | UART_IER2              | UART_IER2              | UART_IER2              | UART_IER2              | UART_IER2              | UART_IER2              |
| 0x070            | UART_ISR2              | UART_ISR2              | UART_ISR2              | UART_ISR2              | UART_ISR2              | UART_ISR2              |
| 0x074            | UART_FREQ_SEL          | UART_FREQ_SEL          | UART_FREQ_SEL          | UART_FREQ_SEL          | UART_FREQ_SEL          | UART_FREQ_SEL          |
| 0x080            | UART_MDR3              | UART_MDR3              | UART_MDR3              | UART_MDR3              | UART_MDR3              | UART_MDR3              |
| 0x084            | UART_TX_DMA_T HRESHOLD | UART_TX_DMA_T HRESHOLD | UART_TX_DMA_T HRESHOLD | UART_TX_DMA_T HRESHOLD | UART_TX_DMA_T HRESHOLD | UART_TX_DMA_T HRESHOLD |

## 12.2.4.4.7.2.3 Registers Available for the CIR Function

Only the registers listed in Table 12-112 are used for the CIR function.

## Table 12-112. CIR Mode Register Overview

| Address Offset   | Registers (1) (2)      | Registers (1) (2)      | Registers (1) (2)      | Registers (1) (2)      | Registers (1) (2)      | Registers (1) (2)      |
|------------------|------------------------|------------------------|------------------------|------------------------|------------------------|------------------------|
| Address Offset   | Configuration Mode A   | Configuration Mode A   | Configuration Mode B   | Configuration Mode B   | Operational Mode       | Operational Mode       |
| Address Offset   | Read                   | Write                  | Read                   | Write                  | Read                   | Write                  |
| 0x000            | UART_DLL               | UART_DLL               | UART_DLL               | UART_DLL               | -                      | UART_THR               |
| 0x004            | UART_DLH               | UART_DLH               | UART_DLH               | UART_DLH               | UART_IER_UART (CIR)    | UART_IER_UART (CIR)    |
| 0x008            | UART_IIR_UART          | UART_FCR               | UART_EFR               | UART_EFR               | UART_IIR_UART (CIR)    | UART_FCR (CIR)         |
| 0x00C            | UART_LCR               | UART_LCR [7]           | UART_LCR [7]           | UART_LCR [7]           | UART_LCR [7]           | UART_LCR [7]           |
| 0x010            | -                      | -                      | -                      | -                      | -                      | -                      |
| 0x014            | UART_LSR_UART (CIR)    | -                      | -                      | -                      | UART_LSR_UART (CIR)    | -                      |
| 0x018            | UART_MSR/ UART_TCR     | UART_TCR               | UART_TCR               | UART_TCR               | UART_MSR/ UART_TCR     | UART_TCR               |
| 0x01C            | UART_TLR/ UART_SPR     | UART_TLR/ UART_SPR     | UART_TLR               | UART_TLR               | UART_TLR/ UART_SPR     | UART_TLR/ UART_SPR     |
| 0x020            | UART_MDR1 [3-0]        | UART_MDR1 [3-0]        | UART_MDR1 [3-0]        | UART_MDR1 [3-0]        | UART_MDR1 [3-0]        | UART_MDR1 [3-0]        |
| 0x024            | UART_MDR2              | UART_MDR2              | UART_MDR2              | UART_MDR2              | UART_MDR2              | UART_MDR2              |
| 0x028            | -                      | -                      | -                      | -                      | -                      | -                      |
| 0x02C            | UART_RESUME            | -                      | UART_RESUME            | -                      | UART_RESUME            | -                      |
| 0x030            | -                      | -                      | -                      | -                      | -                      | -                      |
| 0x034            | -                      | -                      | -                      | -                      | -                      | -                      |
| 0x038            | -                      | -                      | -                      | -                      | -                      | -                      |
| 0x03C            | -                      | -                      | -                      | -                      | UART_ACREG             | UART_ACREG             |
| 0x040            | UART_SCR               | UART_SCR               | UART_SCR               | UART_SCR               | UART_SCR               | UART_SCR               |
| 0x044            | UART_SSR               | -                      | UART_SSR               | -                      | UART_SSR               | -                      |
| 0x048            | -                      | -                      | -                      | -                      | UART_EBLR              | UART_EBLR              |
| 0x050            | UART_MVR               | -                      | UART_MVR               | -                      | UART_MVR               | -                      |
| 0x054            | UART_SYSC              | UART_SYSC              | UART_SYSC              | UART_SYSC              | UART_SYSC              | UART_SYSC              |
| 0x058            | UART_SYSS              | -                      | UART_SYSS              | -                      | UART_SYSS              | -                      |
| 0x05C            | UART_WER [6-4]         | UART_WER [6-4]         | UART_WER [6-4]         | UART_WER [6-4]         | UART_WER [6-4]         | UART_WER [6-4]         |
| 0x060            | UART_CFPS              | UART_CFPS              | UART_CFPS              | UART_CFPS              | UART_CFPS              | UART_CFPS              |
| 0x064            | UART_RXFIFO_L VL       | UART_RXFIFO_L VL       | UART_RXFIFO_L VL       | UART_RXFIFO_L VL       | UART_RXFIFO_L VL       | UART_RXFIFO_L VL       |
| 0x068            | UART_TXFIFO_LV L       | UART_TXFIFO_LV L       | UART_TXFIFO_LV L       | UART_TXFIFO_LV L       | UART_TXFIFO_LV L       | UART_TXFIFO_LV L       |
| 0x06C            | UART_IER2              | UART_IER2              | UART_IER2              | UART_IER2              | UART_IER2              | UART_IER2              |
| 0x070            | UART_ISR2              | UART_ISR2              | UART_ISR2              | UART_ISR2              | UART_ISR2              | UART_ISR2              |
| 0x074            | UART_FREQ_SEL          | UART_FREQ_SEL          | UART_FREQ_SEL          | UART_FREQ_SEL          | UART_FREQ_SEL          | UART_FREQ_SEL          |
| 0x080            | UART_MDR3              | UART_MDR3              | UART_MDR3              | UART_MDR3              | UART_MDR3              | UART_MDR3              |
| 0x084            | UART_TX_DMA_T HRESHOLD | UART_TX_DMA_T HRESHOLD | UART_TX_DMA_T HRESHOLD | UART_TX_DMA_T HRESHOLD | UART_TX_DMA_T HRESHOLD | UART_TX_DMA_T HRESHOLD |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

12.2.4.4.8 UART Protocol Formatting

12.2.4.4.8.1 UART Mode

## 12.2.4.4.8.1.1 UART Clock Generation: Baud Rate Generation

The UART function contains a programmable baud generator and a set of fixed dividers that divide the 48-MHz clock input down to the expected baud rate.

Figure 12-120 shows the baud rate generator and associated controls.

Figure 12-120. UART Baud Rate Generation

<!-- image -->

## CAUTION

Before initializing or modifying clock parameter controls (UART\_DLH, UART\_DLL), UART\_MDR1[2-0] MODE\_SELECT = DISABLE must be set to 0x7. Failure to observe this rule can result in unpredictable module behavior.

## 12.2.4.4.8.1.2 Choosing the Appropriate Divisor Value

Two divisor values are:

- UART 16× mode: Divisor value = Operating frequency / (16× baud rate)
- UART 13× mode: Divisor value = Operating frequency / (13× baud rate)

Table 12-113 describes the UART baud rate settings.

Table 12-113. UART Baud Rate Settings (48MHz, 160MHz, 192MHz Clock)

| Baud Rate   | Baud Multiple   |   Source Clock(MHz) |   DLH, DLL (Decimal) | DLH, DLL (Hex)   | Actual Baud Rate   |   Error (%) |
|-------------|-----------------|---------------------|----------------------|------------------|--------------------|-------------|
| 0.3kbps     | 16x             |                  48 |                10000 | 0x27, 0x10       | 0.3kbps            |           0 |
| 0.6kbps     | 16x             |                  48 |                 5000 | 0x13, 0x88       | 0.6kbps            |           0 |
| 1.2kbps     | 16x             |                  48 |                 2500 | 0x09, 0xC4       | 1.2kbps            |           0 |
| 2.4kbps     | 16x             |                  48 |                 1250 | 0x04, 0xE2       | 2.4kbps            |           0 |
| 4.8kbps     | 16x             |                  48 |                  625 | 0x02, 0x71       | 4.8kbps            |           0 |
| 9.6kbps     | 16x             |                  48 |                  312 | 0x01, 0x38       | 9.615385kbps       |       -0.16 |
| 9.6kbps     | 16x             |                 192 |                 1250 | 0x04, 0xE2       | 9.6kbps            |           0 |
| 14.4kbps    | 16x             |                  48 |                  208 | 0x00, 0xD0       | 14.42308kbps       |       -0.16 |
| 19.2kbps    | 16x             |                 192 |                  625 | 0x02, 0x71       | 19.2kbps           |           0 |
| 28.8kbps    | 16x             |                  48 |                  104 | 0x00, 0x68       | 28.84615kbps       |       -0.16 |
| 38.4kbps    | 16x             |                  48 |                   78 | 0x00, 0x4E       | 38.46154kbps       |       -0.16 |
| 57.6kbps    | 16x             |                  48 |                   52 | 0x00, 0x34       | 57.69231kbps       |       -0.16 |
| 115.2kbps   | 16x             |                  48 |                   26 | 0x00, 0x1A       | 115.3846kbps       |       -0.16 |
| 230.4kbps   | 16x             |                  48 |                   13 | 0x00, 0x0D       | 230.7692kbps       |       -0.16 |

<!-- image -->

## Table 12-113. UART Baud Rate Settings (48MHz, 160MHz, 192MHz Clock) (continued)

| Baud Rate   | Baud Multiple   |   Source Clock(MHz) |   DLH, DLL (Decimal) | DLH, DLL (Hex)   | Actual Baud Rate   |   Error (%) |
|-------------|-----------------|---------------------|----------------------|------------------|--------------------|-------------|
| 460.8kbps   | 13x             |                  48 |                    8 | 0x00, 0x08       | 461.5385kbps       |       -0.16 |
| 921.6kbps   | 13x             |                  48 |                    4 | 0x00, 0x04       | 923.0769kbps       |       -0.16 |
| 1.843Mbps   | 13x             |                  48 |                    2 | 0x00, 0x02       | 1.846154Mbps       |       -0.17 |
| 2.5Mbps     | 16x             |                 160 |                    4 | 0x00, 0x04       | 2.5Mbps            |           0 |
| 3.0Mbps     | 16x             |                  48 |                    1 | 0x00, 0x01       | 3.0Mbps            |           0 |
| 3.6884Mbps  | 13x             |                  48 |                    1 | 0x00, 0x01       | 3.692308Mbps       |       -0.11 |
| 4Mbps       | 16x             |                 192 |                    3 | 0x00, 0x03       | 4Mbps              |           0 |
| 5Mbps       | 16x             |                 160 |                    2 | 0x00, 0x02       | 5Mbps              |           0 |
| 10Mbps      | 16x             |                 160 |                    1 | 0x00, 0x01       | 10Mbps             |           0 |
| 12Mbps      | 16x             |                 192 |                    1 | 0x00, 0x01       | 12Mbps             |           0 |

## 12.2.4.4.8.1.3 UART Data Formatting

The UART can use hardware flow control to manage transmission and reception. Hardware flow control significantly reduces software overhead and increases system efficiency by automatically controlling serial data flow using the RTS output and CTS input signals.

The UART is enhanced with the autobauding function. In control mode, autobauding lets the speed, the number of bits per character, and the parity selected be set automatically.

## 12.2.4.4.8.1.3.1 Frame Formatting

When autobauding is not used, frame format attributes must be defined in the UART\_LCR register.

Character length is specified using the UART\_LCR[1-0] CHAR\_LENGTH bit field.

The number of stop-bits is specified using the UART\_LCR[2] NB\_STOP bit.

The parity bit is programmed using the UART\_LCR[5-3] PARITY\_EN, UART\_LCR[5-3] PARITY\_TYPE\_1, and UART\_LCR[5-3] PARITY\_TYPE\_2 bit fields (see Table 12-114).

## Table 12-114. UART Parity Bit Encoding

|   PARITY_EN | PARITY_TYPE_1   | PARITY_TYPE_2   | Parity      |
|-------------|-----------------|-----------------|-------------|
|           0 | N/A             | N/A             | No parity   |
|           1 | 0               | 0               | Odd parity  |
|           1 | 1               | 0               | Even parity |
|           1 | 0               | 1               | Forced 1    |
|           1 | 1               | 1               | Forced 0    |

## 12.2.4.4.8.1.3.2 Hardware Flow Control

Hardware flow control is composed of auto-CTS and auto-RTS. Auto-CTS and auto-RTS can be enabled and disabled independently by programming the UART\_EFR[7] AUTO\_CTS\_EN and UART\_EFR[6] AUTO\_RTS\_EN bit fields, respectively.

With auto-CTS, CTS signal must be active before the module can transmit data.

Auto-RTS activates the RTS output only when there is enough room in the RX FIFO to receive data. It deactivates the RTS output when the RX FIFO is sufficiently full. The HALT and RESTORE trigger levels in the UART\_TCR register determine the levels at which RTS is activated and deactivated.

If auto-CTS and auto-RTS are enabled, data transmission does not occur unless the RX FIFO has empty space. Thus, overrun errors are eliminated during hardware flow control. If auto-CTS and auto-RTS are not enabled, overrun errors occur if the transmit data rate exceeds the RX FIFO latency.

- Auto-RTS:

<!-- image -->

[www.ti.com](https://www.ti.com/)

Auto-RTS data flow control originates in the receiver block. The RX FIFO trigger levels used in auto-RTS are stored in the UART\_TCR register. RTS is active if the RX FIFO level is below the HALT trigger level in the UART\_TCR[3-0] RX\_FIFO\_TRIG\_HALT bit field. When the RX FIFO HALT trigger level is reached, RTS is deasserted. The sending device (for example, another UART) can send an additional byte after the trigger level is reached because it may not recognize the deassertion of RTS until it begins sending the additional byte.

RTS is automatically reasserted when the RX FIFO reaches the RESUME trigger level programmed by the UART\_TCR[7-4] RX\_FIFO\_TRIG\_START bit field. This reassertion requests the sending device to resume transmission.

In this case, RTS is an active-low signal.

- Auto-CTS:

The transmitter circuitry checks CTS before sending the next data byte. When CTS is active, the transmitter sends the next byte. To stop the transmitter from sending the next byte, CTS must be deasserted before the middle of the last stop-bit currently sent.

The auto-CTS function reduces interrupts to the host system. When auto-CTS flow control is enabled, the CTS state changes do not have to trigger host interrupts because the device automatically controls its own transmitter. Without auto-CTS, the transmitter sends any data present in the transmit FIFO, and a receiver overrun error can result.

In this case, CTS is an active-low signal.

## 12.2.4.4.8.1.3.3 Software Flow Control

Software flow control is enabled through the enhanced feature register (UART\_EFR) and the modem control register (UART\_MCR). Different combinations of software flow control can be enabled by setting different combinations of the UART\_EFR[3-0] bit field (see Table 12-115).

Two other enhanced features relate to software flow control:

- XON-any function (UART\_MCR[5] XON\_EN): Operation resumes after receiving any character after the XOFF character is recognized. If special character detect is enabled and special character is received after XOFF1, it does not resume transmission. The special character is stored in the RX FIFO.

## Note

The XON-any character is written into the RX FIFO even if it is a software flow character.

- Special character (UART\_EFR[5] SPECIAL\_CHAR\_DETEC T): Incoming data is compared to XOFF2. When the special character is detected, the XOFF interrupt (UART\_IIR\_UART) is set, but it does not halt transmission. The XOFF interrupt is cleared by a read of UART\_IIR\_UART. The special character is transferred to the RX FIFO. Special character does not work with XON2, XOFF2, or sequential XOFFs.

## Table 12-115. UART\_EFR[3:0] Software Flow Control Options

| Bit 3   | Bit 2   | Bit 1   | Bit 0   | TX, RX Software Flow Controls                  |
|---------|---------|---------|---------|------------------------------------------------|
| 0       | 0       | X       | X       | No transmit flow control                       |
| 1       | 0       | X       | X       | Transmit XON1, XOFF1                           |
| 0       | 1       | X       | X       | Transmit XON2, XOFF2                           |
| 1       | 1       | X       | X       | Transmit XON1, XON2: XOFF1, XOFF2 (1)          |
| X       | X       | 0       | 0       | No receive flow control                        |
| X       | X       | 1       | 0       | Receiver compares XON1, XOFF1                  |
| X       | X       | 0       | 1       | Receiver compares XON2, XOFF2                  |
| X       | X       | 1       | 1       | Receiver compares XON1, XON2: XOFF1, XOFF2 (1) |

<!-- image -->

XOFF1 is defined in the UART\_XOFF1[7-0] XOFF\_WORD1 bit field. XOFF2 is defined in the UART\_XOFF2[7-0] XOFF\_WORD2 bit field.

## 12.2.4.4.8.1.3.3.1 Receive (RX)

When software flow control operation is enabled, the UART compares incoming data with XOFF1/2 programmed characters (in certain cases, XOFF1 and XOFF2 must be received sequentially). When the correct XOFF characters are received, transmission stops after transmission of the current character completes. Detection of XOFF also sets the UART\_IIR\_UART[4] bit (if enabled by UART\_IER\_UART[5]) and causes the interrupt line to go low.

To resume transmission, an XON1/2 character must be received (in certain cases, XON1 and XON2 must be received sequentially). When the correct XON characters are received, the UART\_IIR\_UART[4] bit is cleared and the XOFF interrupt disappears.

## Note

When a parity, framing, or break error occurs while receiving a software flow control character, this character is treated as normal data and is written to the RX FIFO.

When XON-any and special character detect are disabled and software flow control is enabled, no valid XON or XOFF characters are written to the RX FIFO. For example, when UART\_EFR[1-0] = 0x2, if XON1 and XOFF1 characters are received, they are not written to the RX FIFO.

When pairs of software flow characters are programmed to be received sequentially (UART\_EFR[1-0] = 0x3), the software flow characters are not written to the RX FIFO if they are received sequentially. However, received XON1/XOFF1 characters must be written to the RX FIFO if the subsequent character is not XON2/XOFF2.

## 12.2.4.4.8.1.3.3.2 Transmit (TX)

Two XOFF1 characters are transmitted when the RX FIFO passes the trigger level programmed by UART\_TCR[3-0] RX\_FIFO\_TRIG\_HALT. As soon as the RX FIFO reaches the trigger level programmed by UART\_TCR[7-4] RX\_FIFO\_TRIG\_START, two XON1 characters are sent, so the data transfer recovers.

## Note

If software flow control is disabled after an XOFF character is sent, the module transmits XON characters automatically to enable normal transmission.

The transmission of XOFF(s)/XON(s) follows the same protocol as transmission of an ordinary byte from the TX FIFO. This means that even if the word length is 5, 6, or 7 characters, the 5, 6, or 7 LSBs of XOFF1/2 and XON1/2 are transmitted. The 5, 6, or 7 bits of a character are seldom transmitted, but this function is included to maintain compatibility with earlier designs.

It is assumed that software flow control and hardware flow control are never enabled simultaneously.

## 12.2.4.4.8.1.3.4 Autobauding Modes

In autobauding mode, the UART can extract transfer characteristics (speed, length, and parity) from an "at" (AT) command (ASCII code). These characteristics are used to receive data after an AT and to send data.

The following AT commands are valid:

AT

DATA

&lt;CR&gt;

at

DATA

&lt;CR&gt;

A/

a/

A line break during the acquisition of the sequence AT is not recognized, and an echo function is not implemented in hardware.

<!-- image -->

[www.ti.com](https://www.ti.com/)

A/ and a/ are not used to extract characteristics, but they must be recognized because of their special meaning. A/ or a/ is used to instruct the software to repeat the last received AT command; therefore, an a/ always follows an AT, and transfer characteristics are not expected to change between an AT and an a/.

When a valid AT is received, AT and all subsequent data, including the final &lt;CR&gt; (0x0D), are saved to the RX FIFO. The autobaud state-machine waits for the next valid AT command. If an a/ (A/) is received, the a/ (A/) is saved in the RX FIFO and the state-machine waits for the next valid AT command.

On the first successful detection of the baud rate, the UART activates an interrupt to signify that the AT (upper or lower case) sequence is detected. The UART\_UASR register reflects the correct settings for the baud rate detected. Interrupt activity can continue in this fashion when a subsequent character is received. Therefore, it is recommended that the software enable the RHR interrupt when using the autobaud mode.

The following settings are detected in autobaud mode with a module clock of 48 MHz:

- Speed:
- -115.2K baud
- -57.6K baud
- -38.4K baud
- -28.8K baud
- -19.2K baud
- -14.4K baud
- -9.6K baud
- -4.8K baud
- -2.4K baud
- -1.2K baud
- Length: 7 or 8 bits
- Parity: Odd, even, or space

## Note

The combination of 7-bit character plus space parity is not supported.

Autobauding mode is selected when the UART\_MDR1[2-0] MODE\_SELECT bit field is set to 0x2. In UART autobauding mode, UART\_DLL, UART\_DLH, and UART\_LCR[5-0] bit field settings are not used; instead, the UART\_UASR register is updated with the configuration detected by the autobauding logic.

## UASR Autobauding Status Register Use

This register is used to set up transmission according to the characteristics of the previous reception instead of the UART\_LCR, UART\_DLL, and UART\_DLH registers when the UART is in autobauding mode.

To reset the autobauding hardware (to start a new AT detection) or to set the UART in standard mode (no autobaud), the UART\_MDR1[2-0] MODE\_SELECT bit field must be set to reset state (0x7) and then to the UART in autobauding mode (0x2) or to the UART in standard mode (0x0).

## Use limitation:

- Only 7- and 8-bit characters (5- and 6-bit not supported)
- 7-bit character with space parity not supported
- Baud rate between 1200 and 115.2 bps (10 possibilities)

## 12.2.4.4.8.1.3.5 Error Detection

When the UART\_LSR\_UART register is read, the UART\_LSR\_UART[4:2] bit field reflects the error bits (BI: break condition, FE: framing error, PE: parity error) of the character at the top of the RX FIFO (the next character to be read). Therefore, reading the UART\_LSR\_UART register and then reading the UART\_RHR register identifies errors in a character.

<!-- image -->

Reading the UART\_RHR register updates the BI, FE, and PE bits (see Table 12-99 for the UART mode interrupts).

The UART\_LSR\_UART[7] RX\_FIFO\_STS bit is set when there is an error in the RX FIFO and is cleared only when no errors remain in the RX FIFO.

## Note

Reading the UART\_LSR\_UART register does not cause an increment of the RX FIFO read pointer. The RX FIFO read pointer is incremented by reading the UART\_RHR register.

Reading the UART\_LSR\_UART register clears the OE bit if it is set (see Table 12-99 for the UART mode interrupts).

## 12.2.4.4.8.1.3.6 Overrun During Receive

Overrun during receive occurs if the RX state-machine tries to write data into the RX FIFO when it is already full. When overrun occurs, the device interrupts the Host CPU with the UART\_IIR\_UART[5-1] IT\_TYPE bit field set to 0x3 (receiver line status error) and discards the remaining portion of the frame.

Overrun also causes an internal flag to be set, which disables further reception. Before the next frame can be received, the Host CPU must:

- Reset the RX FIFO.
- Read the UART\_RESUME register, which clears the internal flag.

## 12.2.4.4.8.1.3.7 Time-Out and Break Conditions 12.2.4.4.8.1.3.7.1 Time-Out Counter

An RX idle condition is detected when the receiver line (RX) is high for a time that equals 4x the programmed word length + 12 bits or manually configured amount of baud clocks, if a value other zero is set in the timeout register. RX is sampled midway through each bit.

For sleep mode, the counter is reset when there is activity on RX.

There are two modes of operation:

- In default operation on the UART\_EFR2[6] TIMEOUT\_BEHAVE is set to 0. For the time-out interrupt, the counter counts only when there is data in the RX FIFO, and the count is reset when there is activity on RX or when the UART\_RHR register is read.
- Optionally, for choose to enable the timeout counter even if no character has been received by setting UART\_EFR2[6] TIMEOUT\_BEHAVE bit. This will generate periodic interrupts if the RX line remains idle. In this mode the counter will auto-reset when a timeout has been reached. Reading the UART\_IIR\_UART will clear the interrupt, but not the counter.

## 12.2.4.4.8.1.3.7.2 Break Condition

When a break condition occurs, TX is pulled low. A break condition is activated by setting the UART\_LCR[6] BREAK\_EN bit. The break condition is not aligned on word stream (a break condition can occur in the middle of a character). The only way to send a break condition on a full character is:

1. Reset the TX FIFO (if enabled).
2. Wait for the transmit shift register to empty (the UART\_LSR\_UART[6] TX\_SR\_E bit is set to 1).
3. Take a guard time according to stop-bit definition.
4. Set the BREAK\_EN bit to 1.

The break condition is asserted while the BREAK\_EN bit is set to 1.

The time-out counter and break condition apply only to UART modem operation and not to IrDA/CIR mode operation.

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.2.4.4.8.2 RS-485 Mode

## 12.2.4.4.8.2.1 RS-485 External Transceiver Direction Control

The UART\_MDR3[4] DIR\_EN bit enables hardware control over an external transceiver to support RS-485. The direction signal comes across the DIR port. The direction polarity is controlled by the UART\_MDR3[3] DIR\_POL bit. The direction is determined by the hardware monitoring the TX FIFO and the TX shift register. When both are empty the transceiver is set to RX. There is a guard band delay counter of 3 bit clock cycles after the TX shift register is going empty to allow time for the stop bit to transition through the transceiver before a direction change to receive might be applied.

Figure 12-121 shows the direction control.

Figure 12-121. RS-485 External Transceiver Direction Control

<!-- image -->

## 12.2.4.4.8.3 IrDA Mode

## 12.2.4.4.8.3.1 IrDA Clock Generation: Baud Generator

The IrDA function contains a programmable baud generator and a set of fixed dividers that divide the 48-MHz clock input down to the expected baud rate.

Figure 12-122 shows the baud rate generator and associated controls.

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 12-122. IrDA Baud Rate Generator

<!-- image -->

## CAUTION

Before initializing or modifying clock parameter controls (UART\_DLH, UART\_DLL), MODE\_SELECT=DISABLE (UART\_MDR1[2-0] MODE\_SELECT) must be set to 0x7). Failure to observe this rule can result in unpredictable module behavior.

## 12.2.4.4.8.3.2 Choosing the Appropriate Divisor Value

Three divisor values are:

- SIR mode: Divisor value = Operating frequency/(16× baud rate)
- MIR mode: Divisor value = Operating frequency/(41×/42× baud rate)
- FIR mode: Divisor value = None

Table 12-116 lists the IrDA baud rate settings.

## Table 12-116. IrDA Baud Rate Settings

| Baud Rate   | IR Mode   | Baud Multiple   | Encoding   |   DLH, DLL (Decimal) | Actual Baud Rate   |   Error (%) |   Source Jitter (%) | Pulse Duration   |
|-------------|-----------|-----------------|------------|----------------------|--------------------|-------------|---------------------|------------------|
| 2.4 kbps    | SIR       | 16x             | 3/16       |                 1250 | 2.4 kbps           |           0 |                   0 | 78.1 µs          |
| 9.6 kbps    | SIR       | 16x             | 3/16       |                  312 | 9.6153 kbps        |       +0.16 |                   0 | 19.5 µs          |
| 19.2 kbps   | SIR       | 16x             | 3/16       |                  156 | 19.231 kbps        |       +0.16 |                   0 | 9.75 µs          |
| 38.4 kbps   | SIR       | 16x             | 3/16       |                   78 | 38.462 kbps        |       +0.16 |                   0 | 4.87 µs          |
| 57.6 kbps   | SIR       | 16x             | 3/16       |                   52 | 57.692 kbps        |       +0.16 |                   0 | 3.25 µs          |
| 115.2 kbps  | SIR       | 16x             | 3/16       |                   26 | 115.38 kbps        |       +0.16 |                   0 | 1.62 µs          |

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Baud Rate   | IR Mode   | Baud Multiple   | Encoding   | DLH, DLL (Decimal)   | Actual Baud Rate   |   Error (%) | Source Jitter (%)   | Pulse Duration   |
|-------------|-----------|-----------------|------------|----------------------|--------------------|-------------|---------------------|------------------|
| 0.576 Mbps  | MIR       | 41×/42×         | 1/4        | 2                    | 0.5756 Mbps (1)    |           0 | +1.63/-0.80         | 416 ns           |
| 1.152 Mbps  | MIR       | 41×/42×         | 1/4        | 1                    | 1.1511 Mbps (1)    |           0 | +1.63/-0.80         | 208 ns           |
| 4 Mbps      | FIR       | 6×              | 4 PPM      | -                    | 4 Mbps             |           0 | 0                   | 125 ns           |

## Table 12-116. IrDA Baud Rate Settings (continued)

## Note

Baud rate error and source jitter table values do not include 48-MHz reference clock error and jitter.

## 12.2.4.4.8.3.3 IrDA Data Formatting

The methods described in this section apply to all IrDA modes (SIR, MIR, and FIR).

## 12.2.4.4.8.3.3.1 IR RX Polarity Control

The UART\_MDR2[6] IRRXINVERT bit provides the flexibility to invert the RX pin in the UART to ensure that the protocol at the output of the transceiver has the same polarity at module level. By default, the RX pin is inverted because most transceivers invert the IR receive pin.

## 12.2.4.4.8.3.3.2 IrDA Reception Control

The module can transmit and receive data, but when the device is transmitting, the IR RX circuitry is automatically disabled by hardware.

Operation of the RX input can be disabled by the UART\_ACREG[5] DIS\_IR\_RX bit.

## 12.2.4.4.8.3.3.3 IR Address Checking

In all IR modes, when address checking is enabled, only frames intended for the device are written to the RX FIFO. This restriction avoids receiving frames not meant for this device in a multipoint infrared environment. It is possible to program two frame addresses that the UART IrDA receives, with the UART\_XON1\_ADDR1[7-0] XON\_WORD1 and UART\_XON2\_ADDR2[7-0] XON\_WORD2 bit fields.

Setting the UART\_EFR[0] bit to 1 selects address1 checking. Setting the UART\_EFR[1] bit to 1 selects address2 checking. Setting the UART\_EFR[1-0] bit field to 0 disables all address checking operations. If both bits are set, the incoming frame is checked for private and public addresses.

If address checking is disabled, all received frames write to the RX FIFO.

## 12.2.4.4.8.3.3.4 Frame Closing

A transmission frame can be terminated in two ways:

- Frame-length method: Set the UART\_MDR1[7] FRAME\_END\_MODE bit to 0. The Host CPU writes the value of the frame length to the UART\_TXFLH and UART\_TXFLL registers. The device automatically attaches end flags to the frame when the number of bytes transmitted equals the value of the frame length.
- Set-EOT bit method: Set the UART\_MDR1[7] FRAME\_END\_MODE bit to 1. The Host CPU writes 1 to the UART\_ACREG[0] EOT bit just before it writes the last byte to the TX FIFO. When the Host CPU writes the last byte to the TX FIFO, the device internally sets the tag bit for that character in the TX FIFO. As the TX state-machine reads data from the TX FIFO, it uses this tag-bit information to attach end flags and correctly terminate the frame.

## 12.2.4.4.8.3.3.5 Store and Controlled Transmission

In store and controlled transmission (SCT) mode, the Host CPU starts writing data to the TX FIFO. Then, after writing a part of a frame (for a bigger frame) or an entire frame (a small frame; that is, a supervisory frame), the Host CPU writes 1 to the UART\_ACREG[2] SCTX\_EN bit (deferred TX start) to start transmission.

<!-- image -->

SCT mode is enabled by setting the UART\_MDR1[5] SCT bit to 1. This transmission method differs from normal mode, in which data transmission starts immediately after data is written to the TX FIFO. SCT mode is useful for sending short frames without TX underrun.

## 12.2.4.4.8.3.3.6 Error Detection

When the UART\_LSR\_UART register is read, the UART\_LSR\_UART[4-2] bit field reflects the error bits [FL, CRC, ABORT] of the frame at the top of the STATUS FIFO (the next frame status to be read).

The error is triggered by an interrupt (for IrDA mode interrupts, see Table 12-100). The STATUS FIFO must be read until empty (a maximum of eight reads is required).

## 12.2.4.4.8.3.3.7 Underrun During Transmission

Underrun during transmission occurs when the TX FIFO is empty before the end of the frame is transmitted. When underrun occurs, the device closes the frame with end flags but attaches an incorrect CRC value. The receiving device detects a CRC error and discards the frame; it can then ask for a retransmission.

Underrun also causes an internal flag to be set, which disables additional transmissions. Before the next frame can be transmitted, the Host CPU must:

- Reset the TX FIFO.
- Read the UART\_RESUME register, which clears the internal flag.

This function can be disabled by the UART\_ACREG[4] DIS\_TX\_UNDERRUN bit, compensated by the extension of the stop-bit in transmission if the TX FIFO is empty.

## 12.2.4.4.8.3.3.8 Overrun During Receive

Overrun during receive for the IrDA mode has the same function as that for the UART mode (see Section 12.2.4.4.8.1.3.6, Overrun During Receive ).

## 12.2.4.4.8.3.3.9 Status FIFO

In IrDA modes, a status FIFO records the received frame status. When a complete frame is received, the length of the frame and the error bits associated with the frame are written to the status FIFO.

Reading the UART\_SFREGH[3-0] MSB and UART\_SFREGL[3-0] (LSB) bit fields obtains the frame length. The frame error status is read in the UART\_SFLSR register. Reading the UART\_SFLSR register increments the status FIFO read pointer. Because the status FIFO is eight entries deep, it can hold the status of eight frames.

The Host CPU uses the frame-length information to locate the frame boundary in the received frame data. The Host CPU can screen bad frames using the error status information and can later request the sender to resend only the bad frames.

This status FIFO can be used effectively in DMA mode because the Host CPU must be interrupted only when the programmed status FIFO trigger level is reached, not each time a frame is received.

## 12.2.4.4.8.3.3.10 Multi-drop Parity Mode with Address Match

Multi-drop mode is enabled in the UART\_EFR2 register.

Address matching mode is only available with 8 bit character length setting. UART\_LCR[1-0] CHAR\_LENGTH bit fields should always be set to 0x11 (8 bits) prior to enabling the feature.

This mode allows the transmitter to send data on a line where multiple receivers are connected, when supported. In this mode, a set parity bit is used to mark an address, and a parity of 0 denotes data.

This setting affects how the parity is generated. Writing a 0x1 into the UART\_ECR[0] A\_MULTIDROP bit will set the parity bit for the next byte to be sent, which will then be considered an address, for sending a data frame, the UART\_ECR[0] A\_MULTIDROP bit has to be cleared.

On reception if the feature is enabled by setting the UART\_EFR2[2] MULTIDROP bit to 0x1 incoming frames with parity set to 0x1 are treated as address frames and with parity set to 0x0 as data frames. The receiver will drop all data frames until a matching address frame was found.

<!-- image -->

[www.ti.com](https://www.ti.com/)

The matching address is determined by the values set in UART\_MAR, UART\_MMR and UART\_MBR registers and the value set in UART\_EFR2[7] BROADCAST bit.

Table 12-117 summarizes the operation of address matching based on the mentioned values.

Table 12-117. Details of address matching

| Received frame   |   Received parity | Frame type   | UART_MAR   | UART_MMR   | UART_MBR   | UART_EFR2[7] BROADCAST   | Operation of receiver                   | Address matching   |
|------------------|-------------------|--------------|------------|------------|------------|--------------------------|-----------------------------------------|--------------------|
| 0xXX (2)         |                 0 | DATA         | X (1)      | X (1)      | 0xXX (2)   | X (1)                    | Drops data until matching address found | N/A                |
| 0xXX (2)         |                 1 | ADDRESS      | 0xXX (2)   | 0x00       | 0xXX (2)   | 0                        | Matches any address                     | Yes                |
| 0xEF             |                 1 | ADDRESS      | 0xXX (2)   | 0xXX (2)   | 0xEF       | 1                        | Matches broadcast address               | Yes                |
| 0x1A             |                 1 | ADDRESS      | 0x1A       | 0xFF       | 0xXX (2)   | 0                        | Single address match                    | Yes                |
| 0xF5             |                 1 | ADDRESS      | 0xF3       | 0xF9       | 0xXX (2)   | 0                        | Group address match                     | Yes                |

The possible values for matching address can be calculated in the following way:

- Single and Group addresses can be formed by masking the UART\_MAR registers value with the value set in the UART\_MMR register, bits set to 0x0 in the UART\_MMR register result in do not care values.
- Broadcast addresses can be set in the UART\_MBR register if broadcast address is enabled in the UART\_EFR2[7] BROADCAST bit, the module will match on received address frames containing the broadcast address.
- For more details, see example below:
- -UART\_MAR: 0xF3, UART\_MMR: 0xF9, UART\_MBR: 0xFF
- -Single and Group addresses: 0xF1, 0xF3, 0xF5, 0xF7
- -Broadcast addresses: 0xFF

If an address match occurred the matching address value can be obtained from the UART\_RHR register in the following way:

- If the FIFO is disabled or the threshold is set to 0x1, the matching address can be directly read from UART\_RHR as the FIFO will not be overwritten.
- If the FIFO is enabled or the threshold is greater than 0x1, the matching address will be the latest frame in the FIFO with a parity error bit set.

For received data, the parity error bit in the UART\_LSR\_UART register is set when a bit with a parity of 0x1 is received indicating an address frame and the received address matches based on the values of UART\_MAR, UART\_MMR, UART\_MBR and UART\_EFR2[2] MULTIDROP bit.

In Multi-drop mode no parity is used, as the parity bit is used to differentiate address and data frames. The parity error bit is used for indicating an address match.

For enabling the interrupt generation for address matching UART\_IER\_UART[2] LINE\_STS\_IT bit has to be set to 0x1.

An interrupt for the matching address can be identified by reading the UART\_IIR\_UART[5-1] IT\_TYPE bit fields, a value of 0x00011 indicates a receiver line status error. After the UART\_LSR\_UART[2] RX\_PE bit has to be read, a value of 0x1 indicates that an address match occurred. The reception of a frame is indicated with a value of 0x1 in the UART\_LSR\_UART[0] RX\_FIFO\_E bit as the matching value is written into the FIFO regardless of the frame type (data or address). UART\_LSR\_UART[7] RX\_FIFO\_STS bit will also be set to 0x1 as the parity error bit is used to indicate a matching address.

<!-- image -->

Note that the operation of the UART\_LSR\_UART[2] RX\_PE bit depends on the value set in UART\_EFR2[2] MULTIDROP bit. If UART\_EFR2[2] MULTIDROP bit is set to 0x0, UART\_LSR\_UART[2] RX\_PE bit is used to indicate a received parity error. If UART\_EFR2[2] MULTIDROP bit is set to 0x1, the receiver is in Multi-drop Address Match mode, thus the value in UART\_LSR\_UART[2] RX\_PE bit is used to indicate an address match.

The interrupt is cleared the same way in both operation modes: reading the UART\_LSR\_UART register updates the values.

## 12.2.4.4.8.3.3.11 Time-guard

The time-guard feature enables the UART interface to operate with slow remote devices.

When set, it will insert a number of idle states between transmitting two characters, the length of which can be set in the UART\_TIMEGUARD register. The value in the register defines the number of baud clocks of idle period to insert.

This idle state essentially acts like a long stop bit.

## 12.2.4.4.8.3.4 SIR Mode Data Formatting

This section provides specific instructions for SIR mode programming.

## 12.2.4.4.8.3.4.1 Abort Sequence

The transmitter can prematurely close a frame (abort) by sending the sequence 0x7DC1. The abort pattern closes the frame without a CRC field or an ending flag.

A transmission frame can be aborted by setting the UART\_ACREG[1] ABORT\_EN bit to 1. When this bit is set to 1, 0x7D and 0xC1 are transmitted and the frame is not terminated with CRC or stop flags.

When a 0x7D character followed immediately by a 0xC1 character is received without transparency, the receiver treats a frame as an aborted frame.

## CAUTION

When the TX FIFO is not empty and the UART\_MDR1[5] SCT bit is set to 1, the UART IrDA starts a new transfer with data of a previous frame when the aborted frame is sent. Therefore, the TX FIFO must be reset before sending an aborted frame.

## 12.2.4.4.8.3.4.2 Pulse Shaping

SIR mode supports the 3/16 or the 1.6-µs pulse duration methods. The UART\_ACREG[7] PULSE\_TYPE bit selects the pulse width method in the transmit mode.

## 12.2.4.4.8.3.4.3 SIR Free Format Programming

The SIR FF mode is selected by setting the module in the UART mode (UART\_MDR1[2-0] MODE\_SELECT = 0x0) and the UART\_MDR2[3] PULSE bit to 1 to allow pulse shaping.

Because the bit format stays the same, some UART mode configuration registers must be set at specific values:

- UART\_LCR[1-0] CHAR\_LENGTH bit field = 0x3 (8 data bits)
- UART\_LCR[2] NB\_STOP bit = 0x0 (1 stop-bit)
- UART\_LCR[3] PARITY\_EN bit = 0x0 (no parity)

The UART mode interrupts are used for the SIR FF mode, but many are not relevant (XOFF, RTS, CTS, modem status register, etc.).

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.2.4.4.8.3.5 MIR and FIR Mode Data Formatting

This section describes common instructions for FIR and MIR mode programming.

At the end of a frame reception, the CPU reads the line status register (UART\_LSR\_UART) to detect errors in the received frame.

When the UART\_MDR1[6] SIP\_MODE bit is set to 1, the TX state-machine always sends one SIP at the end of a transmission frame. However, when the SIP\_MODE bit is set to 0, SIP transmission depends on the UART\_ACREG[3] SEND\_SIP bit.

The CPU can set the SEND\_SIP bit at least once every 500 ms. The advantage of this approach over the default approach is that the TX state-machine does not have to send the SIP at the end of each frame, thus reducing the overhead required.

## 12.2.4.4.8.4 CIR Mode

## 12.2.4.4.8.4.1 CIR Mode Clock Generation

Depending on the encoding method (variable pulse distance/biphase), the Host CPU must develop a data structure that combines 1 and 0 with a t period to encode the complete frame to transmit. This can then be transmitted to the infrared output with a modulation method, as shown in Figure 12-123.

Figure 12-123. CIR Mode Block Components

<!-- image -->

<!-- image -->

Based on the requested modulation frequency, the UART\_CFPS register must be set with the correct dividing value to provide an accurate pulse frequency:

Dividing value = (FCLK / 12) / MODfreq

Where:

FCLK = System clock frequency (48 MHz)

12 = Real value of baud multiple

MODfreq = Effective frequency of the modulation (MHz)

Example: For a targeted modulation frequency of 36 kHz, the value of CFPS must be set to 0x7 (decimal), which provides a modulation frequency of 36.04 kHz.

## Note

The UART\_CFPS register starts with a reset value of 105 (decimal), which translates to a frequency of 38.1 kHz.

The duty cycle of these pulses is user-defined by the pulse duty register bits in the UART\_MDR2 register. Table 12-118 shows the duty cycle.

Table 12-118. CIR Duty Cycle

|   UART_MDR2[5-4] CIR_PULSE_MODE | Duty Cycle (High-Level)   |
|---------------------------------|---------------------------|
|                              00 | 1/4                       |
|                              01 | 1/3                       |
|                              10 | 5/12                      |
|                              11 | 1/2                       |

## 12.2.4.4.8.4.2 CIR Data Formatting

The methods described in this section apply to all CIR modes.

## 12.2.4.4.8.4.2.1 IR RX Polarity Control

The IR RX polarity control for CIR mode has the same function as that for IrDA mode (see Section 12.2.4.4.8.3.3.1, IR RX Polarity Control ).

## 12.2.4.4.8.4.2.2 CIR Transmission

In transmission, the Host CPU software must exercise an element of real-time control to transmit data packets, each of which must be emitted at a constant delay from the start-bits of each individual packet. Thus, when sending a series of packets, the packet-to-packet delay must respect a specific delay. Two methods can be used to control this delay:

- Filling the TX FIFO with a number of zero bits that are transmitted with a t period
- Using an external system timer to control the delay between each start-of-frame or between the end of a frame and the start of the next one. This can be performed by:
- -Controlling the start of the frame using the UART\_MDR1[5] SCT bit and the UART\_ACREG[2] SCTX\_EN bit, depending on the timer status
- -Using the UART\_IIR\_UART[5] TX\_STATUS\_IT interrupt bit to preload the next frame in the TX FIFO and to control the start of the timer (in case of control delay between the end of a frame and the start of the next frame)

## 12.2.4.4.8.4.2.3 CIR Reception

In reception, there are 2 ways to stop it

<!-- image -->

## [www.ti.com](https://www.ti.com/)

- The Host CPU can disable the reception by setting the UART\_ACREG[5] DIS\_IR\_RX bit to 1. When it considers that the reception is finished because a large number of 0 has been received. To receive a new frame, the UART\_ACREG[5] DIS\_IR\_RX bit must be set to 0.
- Using a specific mechanism, depending on the value set in the BOF length register (UART\_EBLR), allows stopping automatically the reception. If the value set in the UART\_EBLR register is different than 0, this features is enabled and count a number of bit received at 0. When the counter achieved the value defined in the UART\_EBLR register, the reception is automatically stop and UART\_IIR\_CIR[2] RX\_STOP\_IT bit is set. When a 1 is detected on the RX pin, the reception is automatically enabled.

There is a limitation when receiving data in UART CIR mode. The IrDA transceivers on the market have a common characteristic that shrinks the hold time of the received modulation pulse. The UART filtering schema on receiving is based on the same encoding mechanism used in transmission.

## For the following scenario:

- shift register period: 0.9us
- modulation frequency: 36kHz
- duty cycle: 1/4 of a modulation frequency period

So the data sent in those conditions would look like 7us pulses within 28us period. The UART expects to receive similar incoming data on receive, but available transceiver timing characteristics typically send 2us modulated pulses. Those will be filtered out and RX FIFO will not receive any data.

This does not affect UART CIR mode in transmission.

## Note

The CIR RX demodulation can be bypassed by setting the UART\_MDR3[0] DISABLE\_CIR\_RX\_DEMOD bit.

## 12.2.4.5 UART Programming Guide

This section describes the procedure for operating the UART with FIFO and DMA or interrupts. This three-part procedure ensures the quick start of the UART. It does not cover every UART feature.

The first programming model covers software reset of the UART. The second programming model describes FIFO and DMA configuration. The last programming model describes protocol, baud rate, and interrupt configuration.

## Note

Each programming model can be used independently of the other two; for instance, reconfiguring the FIFOs and DMA settings only.

Each programming model can be executed starting from any UART register access mode (register modes, submodes, and other register dependencies). However, if the UART register access mode is known before executing the programming model, some steps that enable or restore register access are optional. For more information, see Section 12.2.4.4.7.1, Register Access Modes .

## 12.2.4.5.1 UART Global Initialization

## 12.2.4.5.1.1 Surrounding Modules Global Initialization

This section identifies the requirements for initializing the surrounding modules when the UART module is to be used for the first time after a device reset. This initialization of surrounding modules is based on the integration of the UART.

For more information, see , UART Integration .

## 12.2.4.5.1.2 UART Module Global Initialization

The procedure in Table 12-119 can be used to initialize UART when performing software reset.

Table 12-119. UART Global Initialization

| Step                          | Register/Bit Field/Programming Model   | Value   |
|-------------------------------|----------------------------------------|---------|
| Perform a software reset.     | UART_SYSC[1] SOFTRESET                 | 1       |
| Wait until reset is finished. | UART_SYSS[0] RESETDONE                 | =1      |

## 12.2.4.5.2 UART Mode selection

Table 12-120 describes how to set different register access mode.

Table 12-120. UART Configure Register Access Mode

| Step                           | Register/Bit Field/Programming Model   | Value   |
|--------------------------------|----------------------------------------|---------|
| Set the register access mode A | UART_LCR[7] DIV_EN                     | 1       |
|                                | UART_LCR[7-0]                          | ≠0xBF   |
| Set the register access mode B | UART_LCR[7-0]                          | 0xBF    |
| Set the operational mode       | UART_LCR[7] DIV_EN                     | 0       |

## 12.2.4.5.3 UART Submode selection

This section describes how to set different register access submode.

Table 12-121. UART Configure Register Access Submode TCR\_TLR

| Step                                          | Register/Bit Field/Programming Model   | Value   |
|-----------------------------------------------|----------------------------------------|---------|
| Configure the submode TCR_TLR                 |                                        |         |
| Configure mode B                              | see Table 12-120                       |         |
| Enable writing to register bits UART_MCR[7-5] | UART_EFR[4] ENHANCED_EN                | 1       |
| Configure mode A                              | see Table 12-120                       | 0x1     |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Step                    | Register/Bit Field/Programming Model   |   Value |
|-------------------------|----------------------------------------|---------|
| Set the submode TCR_TLR | UART_MCR[6] TCR_TLR                    |       1 |

## Table 12-121. UART Configure Register Access Submode TCR\_TLR (continued)

## Table 12-122. UART Configure Register Access Submode MSR\_SPR

| Step                                          | Register/Bit Field/Programming Model   |   Value |
|-----------------------------------------------|----------------------------------------|---------|
| First option: configure the submode MSR_SPR   |                                        |         |
| Configure mode B                              | see Table 12-120                       |         |
| Set the submode MSR_SPR                       | UART_EFR[4] ENHANCED_EN                |       0 |
| Second option: configure the submode MSR_SPR  |                                        |         |
| Configure mode B                              | see Table 12-120                       |         |
| Enable writing to register bits UART_MCR[7-5] | UART_EFR[4] ENHANCED_EN                |       1 |
| Set the submode MSR_SPR                       | UART_MCR[6] TCR_TLR                    |       0 |

## Table 12-123. UART Configure Register Access Submode XOFF

| Step                  | Register/Bit Field/Programming Model   |   Value |
|-----------------------|----------------------------------------|---------|
| Configure of the XOFF |                                        |         |
| Configure B           | see Table 12-120                       |         |
| Set the submode XOFF  | UART_EFR[4] ENHANCED_EN                |       0 |

12.2.4.5.4 UART Load FIFO trigger and DMA mode settings

12.2.4.5.4.1 DMA mode Settings

To enable and configure program the DMA mode, perform the following steps:

Table 12-124. DMA Mode Settings

| Step                                                               | Register/Bit Field/Programming Model   | Value   |
|--------------------------------------------------------------------|----------------------------------------|---------|
| Set the option of DMA mode configuration                           | UART_SCR[0] DMA_MODE_CTL               | -       |
| IF Configure DMA mode 0 and 1                                      | UART_SCR[0] DMA_MODE_CTL               | =0      |
| Select the DMA mode, for more information see Section 12.2.4.4.6.4 | UART_FCR[3] DMA_MODE                   | -       |
| IF Configure DMA mode from 0 to 3                                  | UART_SCR[0] DMA_MODE_CTL               | =1      |
| Select the DMA mode, for more information see Section 12.2.4.4.6.4 | UART_SCR[2-1] DMA_MODE_2               | -       |

## 12.2.4.5.4.2 FIFO Trigger Settings

In this section is described configuration and settings of FIFO trigger level, which enable DMA and interrupt generation.

## Table 12-125. Load FIFO Triggers Defined by the FCR

| Step                                 | Register/Bit Field/Programming Model   | Value   |
|--------------------------------------|----------------------------------------|---------|
| Configure register submode TCR_TLR   | see Table 12-121                       | 0x-     |
| Set the desire RX FIFO trigger level | UART_FCR[5-4] TX_FIFO_TRIG             | 0x-     |
| Set the desire TX FIFO trigger level | UART_FCR[7-6] RX_FIFO_TRIG             | 0x-     |

## Table 12-126. Load FIFO Triggers Defined by the TLR

| Step                                 | Register/Bit Field/Programming Model   | Value   |
|--------------------------------------|----------------------------------------|---------|
| Configure register submode TCR_TLR   | see Table 12-121                       | 0x-     |
| Set the desire RX FIFO trigger level | UART_TLR[7-4] RX_FIFO_TRIG_DMA         | 0x-     |
| Set the desire TX FIFO trigger level | UART_TLR[3-0] TX_FIFO_TRIG_DMA         | 0x-     |

Table 12-128. UART Baud Rate Settings

Table 12-129. UART Interrupt Settings

<!-- image -->

## Table 12-127. Load FIFO Triggers Defined by the Concatenated Value

| Step                                 | Register/Bit Field/Programming Model   | Value   |
|--------------------------------------|----------------------------------------|---------|
| Configure register submode TCR_TLR   | see Table 12-121                       | 0x-     |
| Set the register bit                 | UART_SCR[7] RX_TRIG_GRANU1             | 1       |
| Set the desire RX FIFO trigger level | UART_TLR[7-4] RX_FIFO_TRIG_DMA         | 0x-     |
|                                      | UART_FCR[7-6] RX_FIFO_TRIG             |         |
| Set the register bit                 | UART_SCR[6] TX_TRIG_GRANU1             | 1       |
| Set the desire TX FIFO trigger level | UART_TLR[3-0] TX_FIFO_TRIG_DMA         | 0x-     |
|                                      | UART_FCR[5-4] TX_FIFO_TRIG             |         |

## 12.2.4.5.5 UART Protocol, Baud rate and interrupt settings

## 12.2.4.5.5.1 Baud rate settings

| Step                                         | Register/Bit Field/Programming Model   | Value   |
|----------------------------------------------|----------------------------------------|---------|
| Disable UART mode                            | UART_MDR1[2-0] MODE_SELECT             | 0x7     |
| Switch to register configuration mode B      | see Table 12-120                       |         |
| Enable access to UART_IER_UART[7-4]          | UART_EFR[4] ENHANCED_EN                | 1       |
| Switch register operational mode             | see Table 12-120                       |         |
| Disable sleep mode                           | UART_IER_UART[4] SLEEP_MODE            | 0       |
| Switch to register configuration mode A or B | see Table 12-120                       |         |
| Set the appropriate divisor value            | UART_DLL[7-0] CLOCK_LSB                | 0x-     |
|                                              | UART_DLH[5-0] CLOCK_MSB                |         |

## 12.2.4.5.5.2 Interrupt settings

| Step                                                                                        | Register/Bit Field/Programming Model                                                                                                                                                                            | Value   |
|---------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------|
| Switch to register configuration mode B                                                     | see Table 12-120                                                                                                                                                                                                | 0x7     |
| Enable access to UART_IER_UART[7-4]                                                         | UART_EFR[4] ENHANCED_EN                                                                                                                                                                                         | 1       |
| Switch register operational mode                                                            | see Table 12-120                                                                                                                                                                                                |         |
| Set the desired interrupt configuration (0: Disable the interrupt; 1: Enable the interrupt) | UART_IER_UART[7] CTS_IT UART_IER_UART[6] RTS_IT UART_IER_UART[5] XOFF_IT UART_IER_UART[4] SLEEP_MODE UART_IER_UART[3] MODEM_STS_IT UART_IER_UART[2] LINE_STS_IT UART_IER_UART[1] THR_IT UART_IER_UART[0] RHR_IT | 0x-     |

## 12.2.4.5.5.3 Protocol settings

Load the desired protocol formatting (parity, stop-bit, character length) and switch to register operational mode.

Table 12-130. UART Protocol Settings

| Step                                                                              | Register/Bit Field/Programming Model                                                                                      | Value   |
|-----------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|---------|
| Load desired protocol formatting, see Section 12.2.4.4.8.1.3.1 , Frame Formatting | UART_LCR[5] PARITY_TYPE_2 UART_LCR[4] PARITY_TYPE_1 UART_LCR[3] PARITY_EN UART_LCR[2] NB_STOP UART_LCR[1-0] PARITY_LENGTH | 0x-     |

<!-- image -->

| Step                                | Register/Bit Field/Programming Model   |   Value |
|-------------------------------------|----------------------------------------|---------|
| Switch to register operational mode | UART_LCR[7] DIV_EN                     |       0 |
|                                     | UART_LCR[6] BREAK_EN                   |         |

## Table 12-130. UART Protocol Settings (continued)

## 12.2.4.5.5.4 UART/RS-485/IrDA(SIR/MIR/FIR)/CIR

## Table 12-131. UART Mode Selection

| Step                                                                                                                                | Register/Bit Field/Programming Model   | Value   |
|-------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------|---------|
| Load the desired UART/IrDA (SIR, MIR, FIR)/CIR modes, see Section 12.2.4.4.7.2, UART/RS-485/IrDA (SIR, MIR, FIR)/CIR Mode Selection | UART_MDR1[2-0] MODE_SELECT             | 0x-     |
| Load the desire RS-485 mode, see Section 12.2.4.4.7.2, UART/RS-485/IrDA (SIR, MIR, FIR)/CIR Mode Selection                          | UART_MDR3[4] DIR_EN                    | 0x1     |

## 12.2.4.5.5.5 UART Multi-drop Parity Address Match Mode Configuration

## Table 12-132. UART Multi-drop Parity Address Match Mode Configuration

| Step                                        | Register/Bit Field/Programming Model   | Value   |
|---------------------------------------------|----------------------------------------|---------|
| Disable receive mode                        | UART_ECR[3] RX_EN                      | 0       |
| Enable Multi-drop parity Address match mode | UART_EFR2[2] MULTIDROP                 | 1       |
| Set the matching device address             | UART_MAR[7-0] ADDRESS                  | 0x-     |
| Set the address match masking               | UART_MMR[7-0] MASK                     | 0x-     |
| Set the broadcast address match             | UART_MBR[7-0] BROADCAST_ADDRESS        | 0x-     |
| Enable broadcast address matching if needed | UART_EFR2[7] BROADCAST                 | 1       |
| Enable receive mode                         | UART_ECR[3] RX_EN                      | 1       |

## 12.2.4.5.6 UART Hardware and Software Flow Control Configuration

This section describes the programming steps to enable and configure hardware and software flow control. Hardware and software flow control cannot be used at the same time.

## 12.2.4.5.6.1 Hardware Flow Control Configuration

## Table 12-133. UART Hardware Flow Control Configuration

| Step                                                               | Register/Bit Field/Programming Model                     | Value   |
|--------------------------------------------------------------------|----------------------------------------------------------|---------|
| Configure register submode TCR_TLR                                 | see Table 12-121                                         | 0x7     |
| Load the start and halt trigger value.                             | UART_TCR[7-4] AUTO_RTS_START UART_TCR[3-0] AUTO_RTS_HALT | 0x-     |
| Enable or disable receive and transmit hardware flow control mode. | UART_EFR[7] AUTO_CTS_EN UART_EFR[6] AUTO_RTS_EN          | 0x-     |

## 12.2.4.5.6.2 Software Flow Control Configuration

## Table 12-134. UART Software Flow Control Configuration

| Step                                                        | Register/Bit Field/Programming Model                                                                                | Value   |
|-------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|---------|
| Set the register access submode XOFF                        | see Table 12-123                                                                                                    |         |
| Load the software control characters                        | UART_XON1_ADDR1[7-0] XON_WORD1 UART_XON2_ADDR2[7-0] XON_WORD2 UART_XOFF1[7-0] XOFF_WORD1 UART_XOFF2[7-0] XOFF_WORD2 | 0x-     |
| Set the register access submode TCR_TLR                     | see Table 12-121                                                                                                    |         |
| Enable or disable XON any function (0: Disable; 1: Enable). | UART_MCR[5] XON_EN                                                                                                  | --      |

<!-- image -->

## Table 12-134. UART Software Flow Control Configuration (continued)

| Step                                                                 | Register/Bit Field/Programming Model                     | Value   |
|----------------------------------------------------------------------|----------------------------------------------------------|---------|
| Load start and halt trigger value for software flow control          | UART_TCR[7-4] AUTO_RTS_START UART_TCR[3-0] AUTO_RTS_HALT | 0x-     |
| Enable or disable special character function (0: Disable; 1: Enable) | UART_EFR[5] SPEC_CHAR                                    | 0x-     |
| Set the software flow control mode                                   | UART_EFR[3-0] SW_FLOW_CONTROL                            | 0x-     |

## 12.2.4.5.7 IrDA Programming Model

12.2.4.5.7.1 SIR mode

12.2.4.5.7.1.1 Receive

The following programming model explains how to program the module to receive an IrDA frame with parity forced to 1, baud rate = 115.2 kbps, FIFOs disabled, 2 stop-bits, and 8-bit word length:

Table 12-135. SIR Mode Receive Settings

| Step                                                  | Register/Bit Field/Programming Model   | Value   |
|-------------------------------------------------------|----------------------------------------|---------|
| Disable UART mode                                     | UART_MDR1[2-0] MODE_SELECT             | 0x7     |
| Grant access to the UART_DLL and UART_DLH registers   | UART_LCR[7-0]                          | 0x80    |
| Load the baud rate(115.2 Kbps)                        | UART_DLL[7-0] CLOCK_LSB                | 0x1A    |
| Set SIR mode                                          | UART_MDR1[2-0] MODE_SELECT             | 0x1     |
| Disable access to the UART_DLL and UART_DLH registers | UART_LCR[7-0]                          | 0x00    |
| Enable the UART_RHR interrupt                         | UART_IER_IRDA[0] RHR_IT                | 1       |

## 12.2.4.5.7.1.2 Transmit

The following programming model explains how to program the module to transmit an IrDA 6-byte frame with no parity, baud rate = 115.2 kbps, FIFOs disabled, 3/16 encoding, 2 stop-bits, and 7-bit word length:

Table 12-136. SIR Mode Transmit Settings

| Step                                                  | Register/Bit Field/Programming Model   | Value   |
|-------------------------------------------------------|----------------------------------------|---------|
| Disable UART mode                                     | UART_MDR1[2-0] MODE_SELECT             | 0x7     |
| Grant access to the UART_DLL and UART_DLH registers   | UART_LCR[7-0]                          | 0x80    |
| Load the baud rate (115.2 Kbps)                       | UART_DLL[7-0] CLOCK_LSB                | 0x1A    |
|                                                       | UART_DLH[5-0] CLOCK_MSB                | 0x00    |
| Set SIR mode                                          | UART_MDR1[2-0] MODE_SELECT             | 0x1     |
| Disable access to the UART_DLL and UART_DLH registers | UART_LCR[7-0]                          | 0x00    |
| Force output DTR to active                            | UART_MCR[0] DTR                        | 1       |
| Enable the UART_THR interrupt                         | UART_IER_IRDA[1] THR_IT                | 0x1     |
| Set transmit frame length to 6 bytes                  | UART_TXFLL[7-0] TXFLL                  | 0x06    |
| Set the seven starts of frame transmission            | UART_EBLR[7-0] EBLR                    | 0x08    |
| Set SIR pulse width to be 1.6 μs                      | UART_ACREG[7] PULSE_TYPE               | 1       |

## 12.2.4.5.7.2 MIR mode

## 12.2.4.5.7.2.1 Receive

The following programming model explains how to program the module to receive an IrDA frame with no parity, baud rate = 1.152 Mpbs, and FIFOs disabled.

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Step                                                  | Register/Bit Field/Programming Model   | Value   |
|-------------------------------------------------------|----------------------------------------|---------|
| Disable UART mode                                     | UART_MDR1[2-0] MODE_SELECT             | 0x7     |
| Grant access to the UART_DLL and UART_DLH registers   | UART_LCR[7-0]                          | 0x80    |
| Load the baud rate (1.152 bps)                        | UART_DLL[7-0] CLOCK_LSB                | 0x01    |
|                                                       | UART_DLH[5-0] CLOCK_MSB                | 0x00    |
| Set MIR mode                                          | UART_MDR1[2-0] MODE_SELECT             | 0x4     |
| Disable access to the UART_DLL and UART_DLH registers | UART_LCR[7-0]                          | 0x00    |
| Force outputs DTR and RTS to active                   | UART_MCR[1-0]                          | 0x3     |
| Enable the UART_RHR interrupt                         | UART_IER_IRDA[0] RHR_IT                | 1       |

## 12.2.4.5.7.2.2 Transmit

The following programming model explains how to program the module to transmit an IrDA 60-byte frame with no parity, baud rate = 1.152 Mpbs, and FIFOs disabled.

Table 12-138. MIR Mode Transmit Settings

| Step                                                  | Register/Bit Field/Programming Model   | Value   |
|-------------------------------------------------------|----------------------------------------|---------|
| Disable UART mode                                     | UART_MDR1[2-0] MODE_SELECT             | 0x7     |
| Grant access to the UART_DLL and UART_DLH registers   | UART_LCR[7-0]                          | 0x80    |
| Load the baud rate (115.2 kbps)                       | UART_DLL[7-0] CLOCK_LSB                | 0x01    |
|                                                       | UART_DLH[5-0] CLOCK_MSB                | 0x00    |
| Set SIR mode                                          | UART_MDR1[2-0] MODE_SELECT             | 0x4     |
| Disable access to the UART_DLL and UART_DLH registers | UART_LCR[7-0]                          | 0x00    |
| Force output DTR to active                            | UART_MCR[0] DTR                        | 1       |
| Enable the UART_THR interrupt                         | UART_IER_IRDA[1] THR_IT                | 0x1     |
| Set transmit frame length to 60 bytes                 | UART_TXFLL[7-0] TXFLL                  | 0x3C    |
| Set the eight additional starts of frame transmission | UART_EBLR[7-0] EBLR                    | 0x08    |
| SIP is sent at the end of transmission                | UART_ACREG[3] SEND_SIP                 | 1       |

## 12.2.4.5.7.3 FIR mode 12.2.4.5.7.3.1 Receive

The following programming model explains how to program the module to receive the IrDA frame with no parity, baud rate = 4 Mbps, FIFOs enabled, 8-bit word length.

Table 12-139. FIR Mode Receive Settings

| Step                                                  | Register/Bit Field/Programming Model                            | Value   |
|-------------------------------------------------------|-----------------------------------------------------------------|---------|
| Disable UART mode                                     | UART_MDR1[2-0] MODE_SELECT                                      | 0x7     |
| Grant access to the UART_DLL and UART_DLH registers   | UART_LCR[7-0]                                                   | 0x80    |
| Enable access to change UART_FCR[0]                   | UART_DLL[7-0] CLOCK_LSB UART_DLH[7-0] CLOCK_MSB                 | 0x0     |
| FIFO clear and enable                                 | UART_FCR[2-0]                                                   | 0x7     |
| Set the FIFO trigger level                            | see Section 12.2.4.5.4, Load FIFO trigger and DMA mode settings |         |
| Set FIR mode                                          | UART_MDR1[2-0] MODE_SELECT                                      | 0x5     |
| Set frame length                                      | UART_RXFLL[7-0] RXFLL                                           | 0xA     |
| Disable access to the UART_DLL and UART_DLH registers | UART_LCR[7-0]                                                   | 0x00    |

Table 12-137. MIR Mode Receive Settings

## Table 12-139. FIR Mode Receive Settings (continued)

<!-- image -->

| Step                          | Register/Bit Field/Programming Model   |   Value |
|-------------------------------|----------------------------------------|---------|
| Enable the UART_RHR interrupt | UART_IER_IRDA[0] RHR_IT                |       1 |

## 12.2.4.5.7.3.2 Transmit

The following programming model explains how to program the module to transmit an IrDA 4-byte frame with no parity, baud rate = 4 Mbps, FIFOs enabled, and 8-bit word length.

## Table 12-140. FIR Mode Transmit Settings

| Step                                                  | Register/Bit Field/Programming Model                            | Value   |
|-------------------------------------------------------|-----------------------------------------------------------------|---------|
| Disable UART mode                                     | UART_MDR1[2-0] MODE_SELECT                                      | 0x7     |
| Grant access to the UART_DLL and UART_DLH registers   | UART_LCR[7-0]                                                   | 0x80    |
| Enable access to change UART_FCR[0]                   | UART_DLL[7-0] CLOCK_LSB UART_DLH[5-0] CLOCK_MSB                 | 0x0     |
| FIFO clear and enable                                 | UART_FCR[2-0]                                                   | 0x7     |
| Set the FIFO trigger level                            | see Section 12.2.4.5.4, Load FIFO trigger and DMA mode settings |         |
| Set FIR mode                                          | UART_MDR1[2-0] MODE_SELECT                                      | 0x1     |
| Disable access to the UART_DLL and UART_DLH registers | UART_LCR[7-0]                                                   | 0x00    |
| Set FIR mode and enable auto-SIP mode                 | UART_MDR1[7-0]                                                  | 0x45    |
| Set frame length                                      | UART_TXFLL[7-0] TXFLL UART_TXFLH[7-0] TXFLH                     | 0x4 0x0 |
| Force output DTR to active                            | UART_MCR[0] DTR                                                 | 1       |
| Enable the UART_THR interrupt                         | UART_IER_IRDA[1] THR_IT                                         | 1       |
| Set the eight additional starts of frame transmission | UART_EBLR[7-0] EBLR                                             | 0x08    |
| SIP is sent at the end of transmission                | UART_ACREG[3] SEND_SIP                                          | 1       |