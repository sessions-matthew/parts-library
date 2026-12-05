## 10 Direct memory access controller (DMA)

## 10.1 Introduction

The direct memory access (DMA) controller is a bus master and system peripheral.

The DMA is used to perform programmable data transfers between memory-mapped peripherals and/or memories, upon the control of an off-loaded CPU.

The DMA controller features a single AHB master architecture.

There is one instance of DMA with up to 7 channels, except for the category 1 devices that only feature 5 channels.

Each channel is dedicated to managing memory access requests from one or more peripherals. The DMA includes an arbiter for handling the priority between DMA requests.

## 10.2 DMA main features

- Single AHB master
- Peripheral-to-memory, memory-to-peripheral, memory-to-memory and peripheral-toperipheral data transfers
- Access, as source and destination, to on-chip memory-mapped devices such as Flash memory, SRAM, and AHB and APB peripherals
- All DMA channels independently configurable:
- -Each channel is associated either with a DMA request signal coming from a peripheral, or with a software trigger in memory-to-memory transfers. This configuration is done by software.
- -Priority between the requests is programmable by software (4 levels per channel: very high, high, medium, low) and by hardware in case of equality (such as request to channel 1 has priority over request to channel 2).
- -Transfer size of source and destination are independent (byte, half-word, word), emulating packing and unpacking. Source and destination addresses must be aligned on the data size.
- -Support of transfers from/to peripherals to/from memory with circular buffer management
- -Programmable number of data to be transferred: 0 to 2 16 - 1
- Generation of an interrupt request per channel. Each interrupt request is caused from any of the three DMA events: transfer complete, half transfer, or transfer error.

<!-- image -->

264

## 10.3 DMA implementation

## 10.3.1 DMA

DMA is implemented with the hardware configuration parameters shown in the table below.

Table 48. DMA implementation

| Feature            | DMA         |
|--------------------|-------------|
| Number of channels | up to 7 (1) |

## 10.3.2 DMA request mapping

## DMA controller

The hardware requests from the peripherals (TIM2/6, ADC, SPI1/2, I2C1/2, AES (available only on category 1, 2 and 5 devices, with AES), USART1/2 and LPUART1) are mapped to the DMA channels through the DMA\_CSELR channel selection registers (see Figure 25 ).

The peripheral DMA requests can be independently activated/de-activated by programming the DMA control bit in the registers of the corresponding peripheral.

A same peripheral request can be assigned to two different channels only if the application ensures that these channels are not requested to be served at the same time. In other words, if two different channels receive a same asserted peripheral request at the same time, an unpredictable DMA hardware behavior occurs.

Table 49 lists the DMA requests for each channel.

## Caution:

<!-- image -->

Figure 25. DMA request mapping

<!-- image -->

1. Only available on category 1 devices.

Table 49. DMA requests for each channel

|   CxS[3:0] | Peripheral   | Channel 1      | Channel 2      | Channel 3   | Channel 4   | Channel 5   | Channel 6 (1)   | Channel 7 (1)   |
|------------|--------------|----------------|----------------|-------------|-------------|-------------|-----------------|-----------------|
|       0000 | ADC          | ADC            | -              | ADC (2)     | -           | -           | -               | ADC             |
|       0001 | -            | SPI1_RX        | SPI1_TX        | SPI1_RX (2) | SPI1_TX (2) | -           | -               | SPI1            |
|       0010 | -            | -              | -              | SPI2_RX     | SPI2_TX     | SPI2_RX     | SPI2_TX         | SPI2            |
|       0011 | -            | USART1_ TX     | USART1_ RX     | USART1_ TX  | USART1_ RX  | -           | -               | USART1          |
|       0100 | -            | USART2_ TX (2) | USART2_ RX (2) | USART2_ TX  | USART2_ RX  | USART2_R X  | USART2_ TX      | USART2          |

<!-- image -->

264

Table 49. DMA requests for each channel (continued)

|   CxS[3:0] | Peripheral     | Channel 1   | Channel 2   | Channel 3        | Channel 4       | Channel 5   | Channel 6 (1)   | Channel 7 (1)     |
|------------|----------------|-------------|-------------|------------------|-----------------|-------------|-----------------|-------------------|
|       0101 | -              | LPUART1_ TX | LPUART1_ RX | LPUART1_ TX (2)  | LPUART1_ RX (2) | LPUART1_ RX | LPUART1_ TX     | LPUART1           |
|       0110 | I2C1 -         | I2C1_TX     | I2C1_RX     | I2C1_TX (2)      | I2C1_RX (2)     | I2C1_TX     | I2C1_RX         |                   |
|       0111 | I2C2 -         | -           | -           | I2C2_TX          | I2C2_RX         | -           |                 | -                 |
|       1000 | TIM2 TIM2_ CH3 | TIM2_UP     | TIM2_CH2    | TIM2_CH4         | TIM2_CH1        | -           |                 | TIM2_CH2 TIM2_CH4 |
|       1001 | TIM6_UP -      |             | TIM6_UP     | -                | -               | -           | -               | -                 |
|       1010 | TIM3           | -           | TIM3_CH3    | TIM3_CH4 TIM3_UP | -               | TIM3_CH1    | TIM3_ TRIG      | -                 |
|       1011 | AES (3)        | AES_IN      | AES_OUT     | AES_OUT          | -               | AES_IN      | -               | -                 |
|       1100 | USART4         | -           | USART4_ RX  | USART4_ TX       | -               | -           | USART4_ RX      | USART4_ TX        |
|       1101 | USART5         | -           | USART5_ RX  | USART5_ TX       | -               | -           | USART5_ RX      | USART5_ TX        |
|       1110 | I2C3           | -           | I2C3_TX     | I2C3_RX          | I2C3_TX         | I2C3_RX     | -               | -                 |
|       1111 | TIM7_UP        | -           | -           | -                | TIM7_UP         | -           | -               | -                 |

## 10.4 DMA functional description

## 10.4.1 DMA block diagram

<!-- image -->

<!-- image -->

The DMA block diagram is shown in the figure below.

Figure 26. DMA block diagram

<!-- image -->

The DMA controller performs direct memory transfer by sharing the AHB system bus with other system masters. The bus matrix implements round-robin scheduling. DMA requests may stop the CPU access to the system bus for a number of bus cycles, when CPU and DMA target the same destination (memory or peripheral).

According to its configuration through the AHB slave interface, the DMA controller arbitrates between the DMA channels and their associated received requests. The DMA controller also schedules the DMA data transfers over the single AHB port master.

The DMA controller generates an interrupt per channel to the interrupt controller.

## 10.4.2 DMA transfers

The software configures the DMA controller at channel level, in order to perform a block transfer, composed of a sequence of AHB bus transfers.

A DMA block transfer may be requested from a peripheral, or triggered by the software in case of memory-to-memory transfer.

264

After an event, the following steps of a single DMA transfer occur:

1. The peripheral sends a single DMA request signal to the DMA controller.
2. The DMA controller serves the request, depending on the priority of the channel associated to this peripheral request.
3. As soon as the DMA controller grants the peripheral, an acknowledge is sent to the peripheral by the DMA controller.
4. The peripheral releases its request as soon as it gets the acknowledge from the DMA controller.
5. Once the request is de-asserted by the peripheral, the DMA controller releases the acknowledge.

The peripheral may order a further single request and initiate another single DMA transfer.

The request/acknowledge protocol is used when a peripheral is either the source or the destination of the transfer. For example, in case of memory-to-peripheral transfer, the peripheral initiates the transfer by driving its single request signal to the DMA controller. The DMA controller reads then a single data in the memory and writes this data to the peripheral.

For a given channel x, a DMA block transfer consists of a repeated sequence of:

- a single DMA transfer, encapsulating two AHB transfers of a single data, over the DMA AHB bus master:
- -a single data read (byte, half-word or word) from the peripheral data register or a location in the memory, addressed through an internal current peripheral/memory address register.

The start address used for the first single transfer is the base address of the peripheral or memory, and is programmed in the DMA\_CPARx or DMA\_CMARx register.

- -a single data write (byte, half-word or word) to the peripheral data register or a location in the memory, addressed through an internal current peripheral/memory address register.

The start address used for the first transfer is the base address of the peripheral or memory, and is programmed in the DMA\_CPARx or DMA\_CMARx register.

- post-decrementing of the programmed DMA\_CNDTRx register This register contains the remaining number of data items to transfer (number of AHB

'read followed by write' transfers).

This sequence is repeated until DMA\_CNDTRx is null.

Note: The AHB master bus source/destination address must be aligned with the programmed size of the transferred single data to the source/destination.

## 10.4.3 DMA arbitration

The DMA arbiter manages the priority between the different channels.

When an active channel x is granted by the arbiter (hardware requested or software triggered), a single DMA transfer is issued (such as a AHB 'read followed by write' transfer of a single data). Then, the arbiter considers again the set of active channels and selects the one with the highest priority.

<!-- image -->

The priorities are managed in two stages:

- software: priority of each channel is configured in the DMA\_CCRx register, to one of the four different levels:
- -very high
- -high
- -medium
- -low
- hardware: if two requests have the same software priority level, the channel with the lowest index gets priority. For example, channel 2 gets priority over channel 4.

When a channel x is programmed for a block transfer in memory-to-memory mode, re arbitration is considered between each single DMA transfer of this channel x. Whenever there is another concurrent active requested channel, the DMA arbiter automatically alternates and grants the other highest-priority requested channel, which may be of lower priority than the memory-to-memory channel.

## 10.4.4 DMA channels

Each channel may handle a DMA transfer between a peripheral register located at a fixed address, and a memory address. The amount of data items to transfer is programmable. The register that contains the amount of data items to transfer is decremented after each transfer.

A DMA channel is programmed at block transfer level.

## Programmable data sizes

The transfer sizes of a single data (byte, half-word, or word) to the peripheral and memory are programmable through, respectively, the PSIZE[1:0] and MSIZE[1:0] fields of the DMA\_CCRx register.

## Pointer incrementation

The peripheral and memory pointers may be automatically incremented after each transfer, depending on the PINC and MINC bits of the DMA\_CCRx register.

If the incremented mode is enabled (PINC or MINC set to 1), the address of the next transfer is the address of the previous one incremented by 1, 2 or 4, depending on the data size defined in PSIZE[1:0] or MSIZE[1:0]. The first transfer address is the one programmed in the DMA\_CPARx or DMA\_CMARx register. During transfers, these registers keep the initially programmed value. The current transfer addresses (in the current internal peripheral/memory address register) are not accessible by software.

If the channel x is configured in non-circular mode , no DMA request is served after the last data transfer (once the number of single data to transfer reaches zero). The DMA channel must be disabled in order to reload a new number of data items into the DMA\_CNDTRx register.

Note: If the channel x is disabled, the DMA registers are not reset. The DMA channel registers (DMA\_CCRx, DMA\_CPARx and DMA\_CMARx) retain the initial values programmed during the channel configuration phase.

In circular mode , after the last data transfer, the DMA\_CNDTRx register is automatically reloaded with the initially programmed value. The current internal address registers are reloaded with the base address values from the DMA\_CPARx and DMA\_CMARx registers.

<!-- image -->

264

Note:

## Channel configuration procedure

The following sequence is needed to configure a DMA channel x:

1. Set the peripheral register address in the DMA\_CPARx register.
2. The data is moved from/to this address to/from the memory after the peripheral event, or after the channel is enabled in memory-to-memory mode.
2. Set the memory address in the DMA\_CMARx register.
4. The data is written to/read from the memory after the peripheral event or after the

channel is enabled in memory-to-memory mode.

3. Configure the total number of data to transfer in the DMA\_CNDTRx register. After each data transfer, this value is decremented.
4. Configure the parameters listed below in the DMA\_CCRx register:
3. -the channel priority
4. -the data transfer direction
5. -the circular mode
6. -the peripheral and memory incremented mode
7. -the peripheral and memory data size
8. -the interrupt enable at half and/or full transfer and/or transfer error
5. Activate the channel by setting the EN bit in the DMA\_CCRx register.

A channel, as soon as enabled, may serve any DMA request from the peripheral connected to this channel, or may start a memory-to-memory block transfer.

The two last steps of the channel configuration procedure may be merged into a single access to the DMA\_CCRx register, to configure and enable the channel.

## Channel state and disabling a channel

A channel x in active state is an enabled channel (read DMA\_CCRx.EN = 1). An active channel x is a channel that must have been enabled by the software (DMA\_CCRx.EN set to 1) and afterwards with no occurred transfer error (DMA\_ISR.TEIFx = 0). In case there is a transfer error, the channel is automatically disabled by hardware (DMA\_CCRx.EN = 0).

The three following use cases may happen:

- Suspend and resume a channel

This corresponds to the two following actions:

- -An active channel is disabled by software (writing DMA\_CCRx.EN = 0 whereas DMA\_CCRx.EN = 1).
- -The software enables the channel again (DMA\_CCRx.EN set to 1) without reconfiguring the other channel registers (such as DMA\_CNDTRx, DMA\_CPARx and DMA\_CMARx).

This case is not supported by the DMA hardware, that does not guarantee that the remaining data transfers are performed correctly.

- Stop and abort a channel

If the application does not need any more the channel, this active channel can be disabled by software. The channel is stopped and aborted but the DMA\_CNDTRx

<!-- image -->

register content may not correctly reflect the remaining data transfers versus the aborted source and destination buffer/register.

- Abort and restart a channel

This corresponds to the software sequence: disable an active channel, then reconfigure the channel and enable it again.

This is supported by the hardware if the following conditions are met:

- -The application guarantees that, when the software is disabling the channel, a DMA data transfer is not occurring at the same time over its master port. For example, the application can first disable the peripheral in DMA mode, in order to ensure that there is no pending hardware DMA request from this peripheral.
- -The software must operate separated write accesses to the same DMA\_CCRx register: First disable the channel. Second reconfigure the channel for a next block transfer including the DMA\_CCRx if a configuration change is needed. There are read-only DMA\_CCRx register fields when DMA\_CCRx.EN=1. Finally enable again the channel.

When a channel transfer error occurs, the EN bit of the DMA\_CCRx register is cleared by hardware. This EN bit can not be set again by software to re-activate the channel x, until the TEIFx bit of the DMA\_ISR register is set.

## Circular mode (in memory-to-peripheral/peripheral-to-memory transfers)

The circular mode is available to handle circular buffers and continuous data flows (such as ADC scan mode). This feature is enabled using the CIRC bit in the DMA\_CCRx register.

Note: The circular mode must not be used in memory-to-memory mode. Before enabling a channel in circular mode (CIRC = 1), the software must clear the MEM2MEM bit of the DMA\_CCRx register. When the circular mode is activated, the amount of data to transfer is automatically reloaded with the initial value programmed during the channel configuration phase, and the DMA requests continue to be served.

In order to stop a circular transfer, the software needs to stop the peripheral from generating DMA requests (such as quit the ADC scan mode), before disabling the DMA channel. The software must explicitly program the DMA\_CNDTRx value before starting/enabling a transfer, and after having stopped a circular transfer.

## Memory-to-memory mode

The DMA channels may operate without being triggered by a request from a peripheral. This mode is called memory-to-memory mode, and is initiated by software.

If the MEM2MEM bit in the DMA\_CCRx register is set, the channel, if enabled, initiates transfers. The transfer stops once the DMA\_CNDTRx register reaches zero.

Note: The memory-to-memory mode must not be used in circular mode. Before enabling a channel in memory-to-memory mode (MEM2MEM = 1), the software must clear the CIRC bit of the DMA\_CCRx register.

<!-- image -->

264

## Peripheral-to-peripheral mode

Any DMA channel can operate in peripheral-to-peripheral mode:

- when the hardware request from a peripheral is selected to trigger the DMA channel This peripheral is the DMA initiator and paces the data transfer from/to this peripheral to/from a register belonging to another memory-mapped peripheral (this one being not configured in DMA mode).
- when no peripheral request is selected and connected to the DMA channel

The software configures a register-to-register transfer by setting the MEM2MEM bit of the DMA\_CCRx register.

## Programming transfer direction, assigning source/destination

The value of the DIR bit of the DMA\_CCRx register sets the direction of the transfer, and consequently, it identifies the source and the destination, regardless the source/destination type (peripheral or memory):

- DIR = 1 defines typically a memory-to-peripheral transfer. More generally, if DIR = 1:
- -The source
- attributes are defined by the DMA\_MARx register, the MSIZE[1:0] field and MINC bit of the DMA\_CCRx register. Regardless of their usual naming, these 'memory' register, field and bit are used to define the source peripheral in peripheral-to-peripheral mode.
- -The destination attributes are defined by the DMA\_PARx register, the PSIZE[1:0] field and PINC bit of the DMA\_CCRx register. Regardless of their usual naming, these 'peripheral' register, field and bit are used to define the destination memory in memory-to-memory mode.
- DIR = 0 defines typically a peripheral-to-memory transfer. More generally, if DIR = 0:
- -The source attributes are defined by the DMA\_PARx register, the PSIZE[1:0] field
- and PINC bit of the DMA\_CCRx register. Regardless of their usual naming, these 'peripheral' register, field and bit are used to define the source memory in memory-to-memory mode
- -The destination attributes are defined by the DMA\_MARx register, the MSIZE[1:0] field and MINC bit of the DMA\_CCRx register. Regardless of their usual naming, these 'memory' register, field and bit are used to define the destination peripheral in peripheral-to-peripheral mode.

## 10.4.5 DMA data width, alignment and endianness

When PSIZE[1:0] and MSIZE[1:0] are not equal, the DMA controller performs some data alignments as described in the table below.

<!-- image -->

<!-- image -->

Table 50. Programmable data width and endian behavior (when PINC = MINC = 1)

|   Source port width (MSIZE if DIR = 1, else PSIZE) |   Destinat ion port width (PSIZE if DIR = 1, else MSIZE) |   Number of data items to transfer (NDT) | Source content: address / data (DMA_CMARx if DIR = 1, else DMA_CPARx)   | DMAtransfers                                                                                                                                                                                                                                | Destination content: address / data (DMA_CPARx if DIR = 1, else DMA_CMARx)   |
|----------------------------------------------------|----------------------------------------------------------|------------------------------------------|-------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|
|                                                  8 |                                                        8 |                                        4 | @0x0 / B0 @0x1 / B1 @0x2 / B2 @0x3 / B3                                 | 1: read B0[7:0] @0x0 then write B0[7:0] @0x0 2: read B1[7:0] @0x1 then write B1[7:0] @0x1 3: read B2[7:0] @0x2 then write B2[7:0] @0x2 4: read B3[7:0] @0x3 then write B3[7:0] @0x3                                                         | @0x0 / B0 @0x1 / B1 @0x2 / B2 @0x3 / B3                                      |
|                                                  8 |                                                       16 |                                        4 | @0x0 / B0 @0x1 / B1 @0x2 / B2 @0x3 / B3                                 | 1: read B0[7:0] @0x0 then write 00B0[15:0] @0x0 2: read B1[7:0] @0x1 then write 00B1[15:0] @0x2 3: read B2[7:0] @0x2 then write 00B2[15:0] @0x4 4: read B3[7:0] @0x3 then write 00B3[15:0] @0x6                                             | @0x0 / 00B0 @0x2 / 00B1 @0x4 / 00B2 @0x6 / 00B3                              |
|                                                  8 |                                                       32 |                                        4 | @0x0 / B0 @0x1 / B1 @0x2 / B2 @0x3 / B3                                 | 1: read B0[7:0] @0x0 then write 000000B0[31:0] @0x0 2: read B1[7:0] @0x1 then write 000000B1[31:0] @0x4 3: read B2[7:0] @0x2 then write 000000B2[31:0] @0x8 4: read B3[7:0] @0x3 then write 000000B3[31:0] @0xC                             | @0x0 / 000000B0 @0x4 / 000000B1 @0x8 / 000000B2 @0xC / 000000B3              |
|                                                 16 |                                                        8 |                                        4 | @0x0 / B1B0 @0x2 / B3B2 @0x4 / B5B4 @0x6 / B7B6                         | 1: read B1B0[15:0] @0x0 then write B0[7:0] @0x0 2: read B3B2[15:0] @0x2 then write B2[7:0] @0x1 3: read B5B4[15:0] @0x4 then write B4[7:0] @0x2 4: read B7B6[15:0] @0x6 then write B6[7:0] @0x3                                             | @0x0 / B0 @0x1 / B2 @0x2 / B4 @0x3 / B6                                      |
|                                                 16 |                                                       16 |                                        4 | @0x0 / B1B0 @0x2 / B3B2 @0x4 / B5B4 @0x6 / B7B6                         | 1: read B1B0[15:0] @0x0 then write B1B0[15:0] @0x0 2: read B3B2[15:0] @0x2 then write B3B2[15:0] @0x2 3: read B5B4[15:0] @0x4 then write B5B4[15:0] @0x4 4: read B7B6[15:0] @0x6 then write B7B6[15:0] @0x6                                 | @0x0 / B1B0 @0x2 / B3B2 @0x4 / B5B4 @0x6 / B7B6                              |
|                                                 16 |                                                       32 |                                        4 | @0x0 / B1B0 @0x2 / B3B2 @0x4 / B5B4 @0x6 / B7B6                         | 1: read B1B0[15:0] @0x0 then write 0000B1B0[31:0] @0x0 2: read B3B2[15:0] @0x2 then write 0000B3B2[31:0] @0x4 3: read B5B4[15:0] @0x4 then write 0000B5B4[31:0] @0x8 4: read B7B6[15:0] @0x6 then write 0000B7B6[31:0] @0xC                 | @0x0 / 0000B1B0 @0x4 / 0000B3B2 @0x8 / 0000B5B4 @0xC / 0000B7B6              |
|                                                 32 |                                                        8 |                                        4 | @0x0 / B3B2B1B0 @0x4 / B7B6B5B4 @0x8 / BBBAB9B8 @0xC / BFBEBDBC         | 1: read B3B2B1B0[31:0] @0x0 then write B0[7:0] @0x0 2: read B7B6B5B4[31:0] @0x4 then write B4[7:0] @0x1 3: read BBBAB9B8[31:0] @0x8 then write B8[7:0] @0x2 4: read BFBEBDBC[31:0] @0xC then write BC[7:0] @0x3                             | @0x0 / B0 @0x1 / B4 @0x2 / B8 @0x3 / BC                                      |
|                                                 32 |                                                       16 |                                        4 | @0x0 / B3B2B1B0 @0x4 / B7B6B5B4 @0x8 / BBBAB9B8 @0xC / BFBEBDBC         | 1: read B3B2B1B0[31:0] @0x0 then write B1B0[15:0] @0x0 2: read B7B6B5B4[31:0] @0x4 then write B5B4[15:0] @0x2 3: read BBBAB9B8[31:0] @0x8 then write B9B8[15:0] @0x4 4: read BFBEBDBC[31:0] @0xC then write BDBC[15:0] @0x6                 | @0x0 / B1B0 @0x2 / B5B4 @0x4 / B9B8 @0x6 / BDBC                              |
|                                                 32 |                                                       32 |                                        4 | @0x0 / B3B2B1B0 @0x4 / B7B6B5B4 @0x8 / BBBAB9B8 @0xC / BFBEBDBC         | 1: read B3B2B1B0[31:0] @0x0 then write B3B2B1B0[31:0] @0x0 2: read B7B6B5B4[31:0] @0x4 then write B7B6B5B4[31:0] @0x4 3: read BBBAB9B8[31:0] @0x8 then write BBBAB9B8[31:0] @0x8 4: read BFBEBDBC[31:0] @0xC then write BFBEBDBC[31:0] @0xC | @0x0 / B3B2B1B0 @0x4 / B7B6B5B4 @0x8 / BBBAB9B8 @0xC / BFBEBDBC              |

## Addressing AHB peripherals not supporting byte/half-word write transfers

When the DMA controller initiates an AHB byte or half-word write transfer, the data are duplicated on the unused lanes of the AHB master 32-bit data bus (HWDATA[31:0]).

When the AHB slave peripheral does not support byte or half-word write transfers and does not generate any error, the DMA controller writes the 32 HWDATA bits as shown in the two examples below:

- To write the half-word 0xABCD, the DMA controller sets the HWDATA bus to 0xABCDABCD with a half-word data size (HSIZE = HalfWord in AHB master bus).
- To write the byte 0xAB, the DMA controller sets the HWDATA bus to 0xABABABAB with a byte data size (HSIZE = Byte in the AHB master bus).

264

Assuming the AHB/APB bridge is an AHB 32-bit slave peripheral that does not take into account the HSIZE data, any AHB byte or half-word transfer is changed into a 32-bit APB transfer as described below:

- An AHB byte write transfer of 0xB0 to one of the 0x0, 0x1, 0x2 or 0x3 addresses, is converted to an APB word write transfer of 0xB0B0B0B0 to the 0x0 address.
- An AHB half-word write transfer of 0xB1B0 to the 0x0 or 0x2 addresses, is converted to an APB word write transfer of 0xB1B0B1B0 to the 0x0 address.

## 10.4.6 DMA error management

A DMA transfer error is generated when reading from or writing to a reserved address space. When a DMA transfer error occurs during a DMA read or write access, the faulty channel x is automatically disabled through a hardware clear of its EN bit in the corresponding DMA\_CCRx register.

The TEIFx bit of the DMA\_ISR register is set. An interrupt is then generated if the TEIE bit of the DMA\_CCRx register is set.

The EN bit of the DMA\_CCRx register can not be set again by software (channel x reactivated) until the TEIFx bit of the DMA\_ISR register is cleared (by setting the CTEIFx bit of the DMA\_IFCR register).

When the software is notified with a transfer error over a channel which involves a peripheral, the software has first to stop this peripheral in DMA mode, in order to disable any pending or future DMA request. Then software may normally reconfigure both DMA and the peripheral in DMA mode for a new transfer.

## 10.5 DMA interrupts

An interrupt can be generated on a half transfer, transfer complete or transfer error for each DMA channel x. Separate interrupt enable bits are available for flexibility.

Table 51. DMA interrupt requests

| Interrupt request   | Interrupt event                                                   | Event flag   | Interrupt enable bit   |
|---------------------|-------------------------------------------------------------------|--------------|------------------------|
| Channel x interrupt | Half transfer on channel x                                        | HTIFx        | HTIEx                  |
| Channel x interrupt | Transfer complete on channel x                                    | TCIFx        | TCIEx                  |
| Channel x interrupt | Transfer error on channel x                                       | TEIFx        | TEIEx                  |
| Channel x interrupt | Half transfer or transfer complete or transfer error on channel x | GIFx         | -                      |

## 10.6 DMA registers

Refer to Section 1.2 for a list of abbreviations used in register descriptions.

The DMA registers have to be accessed by words (32-bit).

<!-- image -->

## 10.6.1 DMA interrupt status register (DMA\_ISR)

Address offset: 0x00

Reset value: 0x0000 0000

The content of this register is linked to the DMA channels availability. See Section 10.3: DMA implementation for more details.

Every status bit is cleared by hardware when the software sets the corresponding clear bit or the corresponding global clear bit CGIFx, in the DMA\_IFCR register.

| 31    | 30    | 29    | 28   | 27    | 26    | 25    | 24   | 23    | 22    | 21    | 20   | 19    | 18    | 17    | 16   |
|-------|-------|-------|------|-------|-------|-------|------|-------|-------|-------|------|-------|-------|-------|------|
| Res.  | Res.  | Res.  | Res. | TEIF7 | HTIF7 | TCIF7 | GIF7 | TEIF6 | HTIF6 | TCIF6 | GIF6 | TEIF5 | HTIF5 | TCIF5 | GIF5 |
|       |       |       |      | r     | r     | r     | r    | r     | r     | r     | r    | r     | r     | r     | r    |
| 15    | 14    | 13    | 12   | 11    | 10    | 9     | 8    | 7     | 6     | 5     | 4    | 3     | 2     | 1     | 0    |
| TEIF4 | HTIF4 | TCIF4 | GIF4 | TEIF3 | HTIF3 | TCIF3 | GIF3 | TEIF2 | HTIF2 | TCIF2 | GIF2 | TEIF1 | HTIF1 | TCIF1 | GIF1 |
| r     | r     | r     | r    | r     | r     | r     | r    | r     | r     | r     | r    | r     | r     | r     | r    |

Bits 31:28 Reserved, must be kept at reset value.

Bit 27 TEIF7 : transfer error (TE) flag for channel 7

0: no TE event

1: a TE event occurred

Bit 26 HTIF7 : half transfer (HT) flag for channel 7

0: no HT event

1: a HT event occurred

Bit 25 TCIF7 : transfer complete (TC) flag for channel 7

0: no TC event

1: a TC event occurred

Bit 24 GIF7 : global interrupt flag for channel 7

0: no TE, HT or TC event

1: a TE, HT or TC event occurred

Bit 23 TEIF6 : transfer error (TE) flag for channel 6

0: no TE event

1: a TE event occurred

Bit 22 HTIF6 : half transfer (HT) flag for channel 6

0: no HT event

1: a HT event occurred

Bit 21 TCIF6 : transfer complete (TC) flag for channel 6

0: no TC event

1: a TC event occurred

Bit 20 GIF6 : global interrupt flag for channel 6

0: no TE, HT or TC event

1: a TE, HT or TC event occurred

Bit 19 TEIF5 : transfer error (TE) flag for channel 5

0: no TE event

1: a TE event occurred

<!-- image -->

264

Bit 18 HTIF5 : half transfer (HT) flag for channel 5

0: no HT event

1: a HT event occurred

Bit 17 TCIF5 : transfer complete (TC) flag for channel 5

0: no TC event

1: a TC event occurred

Bit 16 GIF5 : global interrupt flag for channel 5

0: no TE, HT or TC event

1: a TE, HT or TC event occurred

Bit 15 TEIF4 : transfer error (TE) flag for channel 4

0: no TE event

1: a TE event occurred

Bit 14 HTIF4 : half transfer (HT) flag for channel 4

0: no HT event

1: a HT event occurred

Bit 13 TCIF4 : transfer complete (TC) flag for channel 4

0: no TC event

1: a TC event occurred

Bit 12 GIF4 : global interrupt flag for channel 4

0: no TE, HT or TC event

1: a TE, HT or TC event occurred

Bit 11 TEIF3 : transfer error (TE) flag for channel 3

0: no TE event

1: a TE event occurred

Bit 10 HTIF3 : half transfer (HT) flag for channel 3

0: no HT event

1: a HT event occurred

Bit 9 TCIF3 : transfer complete (TC) flag for channel 3

0: no TC event

1: a TC event occurred

Bit 8 GIF3 : global interrupt flag for channel 3

0: no TE, HT or TC event

1: a TE, HT or TC event occurred

Bit 7 TEIF2 : transfer error (TE) flag for channel 2

0: no TE event

1: a TE event occurred

Bit 6 HTIF2 : half transfer (HT) flag for channel 2

0: no HT event

1: a HT event occurred

Bit 5 TCIF2 : transfer complete (TC) flag for channel 2

0: no TC event

1: a TC event occurred

Bit 4 GIF2 : global interrupt flag for channel 2

0: no TE, HT or TC event

1: a TE, HT or TC event occurred

<!-- image -->

<!-- image -->

Bit 3 TEIF1 : transfer error (TE) flag for channel 1

0: no TE event

1: a TE event occurred

Bit 2 HTIF1 : half transfer (HT) flag for channel 1

0: no HT event

1: a HT event occurred

Bit 1 TCIF1 : transfer complete (TC) flag for channel 1

0: no TC event

1: a TC event occurred

Bit 0 GIF1 : global interrupt flag for channel 1

0: no TE, HT or TC event

1: a TE, HT or TC event occurred

## 10.6.2 DMA interrupt flag clear register (DMA\_IFCR)

Address offset: 0x04

Reset value: 0x0000 0000

The content of this register is linked to the DMA channels availability. See Section 10.3: DMA implementation for more details.

Setting the global clear bit CGIFx of the channel x in this DMA\_IFCR register, causes the DMA hardware to clear the corresponding GIFx bit and any individual flag among TEIFx, HTIFx, TCIFx, in the DMA\_ISR register.

Setting any individual clear bit among CTEIFx, CHTIFx, CTCIFx in this DMA\_IFCR register, causes the DMA hardware to clear the corresponding individual flag and the global flag GIFx in the DMA\_ISR register, provided that none of the two other individual flags is set.

Writing 0 into any flag clear bit has no effect.

| 31     | 30     | 29     | 28    | 27     | 26     | 25     | 24    | 23     | 22     | 21     | 20    | 19     | 18     | 17     | 16    |
|--------|--------|--------|-------|--------|--------|--------|-------|--------|--------|--------|-------|--------|--------|--------|-------|
| Res.   | Res.   | Res.   | Res.  | CTEIF7 | CHTIF7 | CTCIF7 | CGIF7 | CTEIF6 | CHTIF6 | CTCIF6 | CGIF6 | CTEIF5 | CHTIF5 | CTCIF5 | CGIF5 |
|        |        |        |       | w      | w      | w      | w     | w      | w      | w      | w     | w      | w      | w      | w     |
| 15     | 14     | 13     | 12    | 11     | 10     | 9      | 8     | 7      | 6      | 5      | 4     | 3      | 2      | 1      | 0     |
| CTEIF4 | CHTIF4 | CTCIF4 | CGIF4 | CTEIF3 | CHTIF3 | CTCIF3 | CGIF3 | CTEIF2 | CHTIF2 | CTCIF2 | CGIF2 | CTEIF1 | CHTIF1 | CTCIF1 | CGIF1 |
| w      | w      | w      | w     | w      | w      | w      | w     | w      | w      | w      | w     | w      | w      | w      | w     |

Bits 31:28 Reserved, must be kept at reset value.

Bit 27 CTEIF7 : transfer error flag clear for channel 7

Bit 26 CHTIF7 : half transfer flag clear for channel 7

Bit 25 CTCIF7 : transfer complete flag clear for channel 7

Bit 24 CGIF7 : global interrupt flag clear for channel 7

Bit 23 CTEIF6 : transfer error flag clear for channel 6

Bit 22 CHTIF6 : half transfer flag clear for channel 6

264

- Bit 21 CTCIF6 : transfer complete flag clear for channel 6
- Bit 20 CGIF6 : global interrupt flag clear for channel 6
- Bit 19 CTEIF5 : transfer error flag clear for channel 5
- Bit 18 CHTIF5 : half transfer flag clear for channel 5
- Bit 17 CTCIF5 : transfer complete flag clear for channel 5
- Bit 16 CGIF5 : global interrupt flag clear for channel 5
- Bit 15 CTEIF4 : transfer error flag clear for channel 4
- Bit 14 CHTIF4 : half transfer flag clear for channel 4
- Bit 13 CTCIF4 : transfer complete flag clear for channel 4
- Bit 12 CGIF4 : global interrupt flag clear for channel 4
- Bit 11 CTEIF3 : transfer error flag clear for channel 3
- Bit 10 CHTIF3 : half transfer flag clear for channel 3
- Bit 9 CTCIF3 : transfer complete flag clear for channel 3
- Bit 8 CGIF3 : global interrupt flag clear for channel 3
- Bit 7 CTEIF2 : transfer error flag clear for channel 2
- Bit 6 CHTIF2 : half transfer flag clear for channel 2
- Bit 5 CTCIF2 : transfer complete flag clear for channel 2
- Bit 4 CGIF2 : global interrupt flag clear for channel 2
- Bit 3 CTEIF1 : transfer error flag clear for channel 1
- Bit 2 CHTIF1 : half transfer flag clear for channel 1
- Bit 1 CTCIF1 : transfer complete flag clear for channel 1
- Bit 0 CGIF1 : global interrupt flag clear for channel 1

## 10.6.3 DMA channel x configuration register (DMA\_CCRx)

Address offset: 0x08 + 0x14 * (x - 1), (x = 1 to 7)

Reset value: 0x0000 0000

The address offsets of these registers are linked to the DMA channels availability. See Section 10.3: DMA implementation for more details.

The register fields/bits MEM2MEM, PL[1:0], MSIZE[1:0], PSIZE[1:0], MINC, PINC, and DIR are read-only when EN = 1.

The states of MEM2MEM and CIRC bits must not be both high at the same time.

| 31   | 30       | 29      | 28      | 27         | 26         | 25         | 24         | 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
|------|----------|---------|---------|------------|------------|------------|------------|------|------|------|------|------|------|------|------|
| Res. | Res.     | Res.    | Res.    | Res.       | Res.       | Res.       | Res.       | Res. | Res. | Res. | Res. | Res. | Res. | Res. | Res. |
| 15   | 14       | 13      | 12      | 11         | 10         | 9          | 8          | 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| Res. | MEM2 MEM | PL[1:0] | PL[1:0] | MSIZE[1:0] | MSIZE[1:0] | PSIZE[1:0] | PSIZE[1:0] | MINC | PINC | CIRC | DIR  | TEIE | HTIE | TCIE | EN   |
|      | rw       | rw      | rw      | rw         | rw         | rw         | rw         | rw   | rw   | rw   | rw   | rw   | rw   | rw   | rw   |

<!-- image -->

<!-- image -->

Bits 31:15 Reserved, must be kept at reset value.

## Bit 14 MEM2MEM : memory-to-memory mode

0: disabled

1: enabled

Note:

this bit is set and cleared by software.

It must not be written when the channel is enabled (EN = 1). It is read-only when the channel is enabled (EN = 1).

## Bits 13:12 PL[1:0] : priority level

00: low

01: medium

10: high

11: very high

Note:

this field is set and cleared by software.

It must not be written when the channel is enabled (EN = 1). It is read-only when the channel is enabled (EN = 1).

## Bits 11:10 MSIZE[1:0] : memory size

Defines the data size of each DMA transfer to the identified memory.

In memory-to-memory mode, this field identifies the memory source if DIR = 1 and the memory destination if DIR = 0.

In peripheral-to-peripheral mode, this field identifies the peripheral source if DIR = 1 and the peripheral destination if DIR = 0.

00: 8 bits

01: 16 bits

10: 32 bits

11: reserved

Note:

this field is set and cleared by software.

It must not be written when the channel is enabled (EN = 1). It is read-only when the channel is enabled (EN = 1).

## Bits 9:8 PSIZE[1:0] : peripheral size

Defines the data size of each DMA transfer to the identified peripheral.

In memory-to-memory mode, this field identifies the memory destination if DIR = 1 and the memory source if DIR = 0.

In peripheral-to-peripheral mode, this field identifies the peripheral destination if DIR = 1 and the peripheral source if DIR = 0.

00: 8 bits

01: 16 bits

10: 32 bits

11: reserved

Note:

this field is set and cleared by software.

It must not be written when the channel is enabled (EN = 1). It is read-only when the channel is enabled (EN = 1).

264

## Bit 7 MINC : memory increment mode

Defines the increment mode for each DMA transfer to the identified memory.

In memory-to-memory mode, this field identifies the memory source if DIR = 1 and the memory destination if DIR = 0.

In peripheral-to-peripheral mode, this field identifies the peripheral source if DIR = 1 and the peripheral destination if DIR = 0.

0: disabled

1: enabled

Note:

this bit is set and cleared by software.

It must not be written when the channel is enabled (EN = 1). It is read-only when the channel is enabled (EN = 1).

## Bit 6 PINC : peripheral increment mode

Defines the increment mode for each DMA transfer to the identified peripheral. n memory-to-memory mode, this field identifies the memory destination if DIR = 1 and the memory source if DIR = 0.

In peripheral-to-peripheral mode, this field identifies the peripheral destination if DIR = 1 and the peripheral source if DIR = 0.

0: disabled

1: enabled

Note:

this bit is set and cleared by software.

It must not be written when the channel is enabled (EN = 1). It is read-only when the channel is enabled (EN = 1).

## Bit 5 CIRC : circular mode

0: disabled

1: enabled

Note:

this bit is set and cleared by software.

It must not be written when the channel is enabled (EN = 1). It is not read-only when the channel is enabled (EN = 1).

## Bit 4 DIR : data transfer direction

This bit must be set only in memory-to-peripheral and peripheral-to-memory modes.

0: read from peripheral

- -Source attributes are defined by PSIZE and PINC, plus the DMA\_CPARx register. This is still valid in a memory-to-memory mode.
- -Destination attributes are defined by MSIZE and MINC, plus the DMA\_CMARx register. This is still valid in a peripheral-to-peripheral mode.

## 1: read from memory

- -Destination attributes are defined by PSIZE and PINC, plus the DMA\_CPARx register. This is still valid in a memory-to-memory mode.
- -Source attributes are defined by MSIZE and MINC, plus the DMA\_CMARx register. This is still valid in a peripheral-to-peripheral mode.

Note:

this bit is set and cleared by software.

It must not be written when the channel is enabled (EN = 1). It is read-only when the channel is enabled (EN = 1).

## Bit 3 TEIE : transfer error interrupt enable

0: disabled

1: enabled

Note:

this bit is set and cleared by software.

It must not be written when the channel is enabled (EN = 1). It is not read-only when the channel is enabled (EN = 1).

<!-- image -->

<!-- image -->

## Bit 2 HTIE : half transfer interrupt enable

0: disabled

1: enabled

Note:

this bit is set and cleared by software.

It must not be written when the channel is enabled (EN = 1). It is not read-only when the channel is enabled (EN = 1).

## Bit 1 TCIE : transfer complete interrupt enable

- 0: disabled

- 1: enabled

Note:

this bit is set and cleared by software.

It must not be written when the channel is enabled (EN = 1).

It is not read-only when the channel is enabled (EN = 1).

## Bit 0 EN : channel enable

When a channel transfer error occurs, this bit is cleared by hardware. It can not be set again by software (channel x re-activated) until the TEIFx bit of the DMA\_ISR register is cleared (by setting the CTEIFx bit of the DMA\_IFCR register).

- 0: disabled

- 1: enabled

Note:

this bit is set and cleared by software.

## 10.6.4 DMA channel x number of data to transfer register (DMA\_CNDTRx)

Address offset: 0x0C + 0x14 * (x - 1), (x = 1 to 7)

Reset value: 0x0000 0000

The address offsets of these registers are linked to the DMA channels availability. See Section 10.3: DMA implementation for more details.

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        | 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| Res.      | Res.      | Res.      | Res.      | Res.      | Res.      | Res.      | Res.      | Res.      | Res.      | Res.      | Res.      | Res.      | Res.      | Res.      | Res.      |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         | 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| NDT[15:0] | NDT[15:0] | NDT[15:0] | NDT[15:0] | NDT[15:0] | NDT[15:0] | NDT[15:0] | NDT[15:0] | NDT[15:0] | NDT[15:0] | NDT[15:0] | NDT[15:0] | NDT[15:0] | NDT[15:0] | NDT[15:0] | NDT[15:0] |
| rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        |

Bits 31:16 Reserved, must be kept at reset value.

Bits 15:0 NDT[15:0] : number of data to transfer (0 to 2 16

- 1)

This field is updated by hardware when the channel is enabled:

- -It is decremented after each single DMA 'read followed by write' transfer, indicating the remaining amount of data items to transfer.
- -It is kept at zero when the programmed amount of data to transfer is reached, if the channel is not in circular mode (CIRC = 0 in the DMA\_CCRx register).
- -It is reloaded automatically by the previously programmed value, when the transfer is complete, if the channel is in circular mode (CIRC = 1).

If this field is zero, no transfer can be served whatever the channel status (enabled or not).

Note:

this field is set and cleared by software.

It must not be written when the channel is enabled (EN = 1).

It is read-only when the channel is enabled (EN = 1).

264

## 10.6.5 DMA channel x peripheral address register (DMA\_CPARx)

Address offset: 0x10 + 0x14 * (x - 1), (x = 1 to 7)

Reset value: 0x0000 0000

The address offsets of these registers are linked to the DMA channels availability. See Section 10.3: DMA implementation for more details.

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        | 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| PA[31:16] | PA[31:16] | PA[31:16] | PA[31:16] | PA[31:16] | PA[31:16] | PA[31:16] | PA[31:16] | PA[31:16] | PA[31:16] | PA[31:16] | PA[31:16] | PA[31:16] | PA[31:16] | PA[31:16] | PA[31:16] |
| rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         | 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| PA[15:0]  | PA[15:0]  | PA[15:0]  | PA[15:0]  | PA[15:0]  | PA[15:0]  | PA[15:0]  | PA[15:0]  | PA[15:0]  | PA[15:0]  | PA[15:0]  | PA[15:0]  | PA[15:0]  | PA[15:0]  | PA[15:0]  | PA[15:0]  |
| rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        |

## Bits 31:0 PA[31:0] : peripheral address

It contains the base address of the peripheral data register from/to which the data will be read/written.

When PSIZE[1:0] = 01 (16 bits), bit 0 of PA[31:0] is ignored. Access is automatically aligned to a half-word address.

When PSIZE = 10 (32 bits), bits 1 and 0 of PA[31:0] are ignored. Access is automatically aligned to a word address.

In memory-to-memory mode, this register identifies the memory destination address if DIR = 1 and the memory source address if DIR = 0.

In peripheral-to-peripheral mode, this register identifies the peripheral destination address DIR = 1 and the peripheral source address if DIR = 0.

Note:

this register is set and cleared by software.

It must not be written when the channel is enabled (EN = 1). It is not read-only when the channel is enabled (EN = 1).

## 10.6.6 DMA channel x memory address register (DMA\_CMARx)

Address offset: 0x14 + 0x14 * (x - 1), (x = 1 to 7)

Reset value: 0x0000 0000

The address offsets of these registers are linked to the DMA channels availability. See Section 10.3: DMA implementation for more details.

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        | 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| MA[31:16] | MA[31:16] | MA[31:16] | MA[31:16] | MA[31:16] | MA[31:16] | MA[31:16] | MA[31:16] | MA[31:16] | MA[31:16] | MA[31:16] | MA[31:16] | MA[31:16] | MA[31:16] | MA[31:16] | MA[31:16] |
| rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         | 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| MA[15:0]  | MA[15:0]  | MA[15:0]  | MA[15:0]  | MA[15:0]  | MA[15:0]  | MA[15:0]  | MA[15:0]  | MA[15:0]  | MA[15:0]  | MA[15:0]  | MA[15:0]  | MA[15:0]  | MA[15:0]  | MA[15:0]  | MA[15:0]  |
| rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        | rw        |

<!-- image -->

<!-- image -->

## Bits 31:0 MA[31:0] : peripheral address

It contains the base address of the memory from/to which the data will be read/written. When MSIZE[1:0] = 01 (16 bits), bit 0 of MA[31:0] is ignored. Access is automatically aligned to a half-word address.

When MSIZE = 10 (32 bits), bits 1 and 0 of MA[31:0] are ignored. Access is automatically aligned to a word address.

In memory-to-memory mode, this register identifies the memory source address if DIR = 1 and the memory destination address if DIR = 0.

In peripheral-to-peripheral mode, this register identifies the peripheral source address DIR = 1 and the peripheral destination address if DIR = 0.

Note:

this register is set and cleared by software.

It must not be written when the channel is enabled (EN = 1). It is not read-only when the channel is enabled (EN = 1).

264

## 10.6.7 DMA channel selection register (DMA\_CSELR)

Address offset: 0xA8

Reset value: 0x0000 0000

This register is used to manage the mapping of DMA channels as detailed in Section 10.3.2: DMA request mapping .

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       | 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
|----------|----------|----------|----------|----------|----------|----------|----------|----------|----------|----------|----------|----------|----------|----------|----------|
| Res.     | Res.     | Res.     | Res.     | C7S[3:0] | C7S[3:0] | C7S[3:0] | C7S[3:0] | C6S[3:0] | C6S[3:0] | C6S[3:0] | C6S[3:0] | C5S[3:0] | C5S[3:0] | C5S[3:0] | C5S[3:0] |
|          |          |          |          | rw       | rw       | rw       | rw       | rw       | rw       | rw       | rw       | rw       | rw       | rw       | rw       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        | 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| C4S[3:0] | C4S[3:0] | C4S[3:0] | C4S[3:0] | C3S[3:0] | C3S[3:0] | C3S[3:0] | C3S[3:0] | C2S[3:0] | C2S[3:0] | C2S[3:0] | C2S[3:0] | C1S[3:0] | C1S[3:0] | C1S[3:0] | C1S[3:0] |
| rw       | rw       | rw       | rw       | rw       | rw       | rw       | rw       | rw       | rw       | rw       | rw       | rw       | rw       | rw       | rw       |

Bits 31:28 Reserved, must be kept at reset value.

Bits 27:24 C7S[3:0] : DMA channel 7 selection

Details available in Section 10.3.2: DMA request mapping

Bits 23:20 C6S[3:0] : DMA channel 6 selection

- Details available in Section 10.3.2: DMA request mapping

Bits 19:16 C5S[3:0] : DMA channel 5 selection

Details available in Section 10.3.2: DMA request mapping

- Bits 15:12 C4S[3:0] : DMA channel 4 selection Details available in Section 10.3.2: DMA request mapping

Bits 11:8 C3S[3:0] : DMA channel 3 selection

Details available in Section 10.3.2: DMA request mapping

Bits 7:4 C2S[3:0] : DMA channel 2 selection

Details available in Section 10.3.2: DMA request mapping

Bits 3:0 C1S[3:0] : DMA channel 1 selection

Details available in Section 10.3.2: DMA request mapping

## 10.6.8 DMA register map

The table below gives the DMA register map and reset values.

Table 52. DMA register map and reset values

| Offset   | Register    | 31   | 29 28     | 27     | 26     | 25 24        | 23     | 22 21   | 20           | 19          | 18 17         | 16 15        | 14 13       | 12 11              | 10 9          | 8 7 6        | 5 4 3 2       | 1          |              | 0             | 0       | 0       | 0       | 0       | 0       | 0       | 0       | 0       |
|----------|-------------|------|-----------|--------|--------|--------------|--------|---------|--------------|-------------|---------------|--------------|-------------|--------------------|---------------|--------------|---------------|------------|--------------|---------------|---------|---------|---------|---------|---------|---------|---------|---------|
| 0x000    | DMA_ISR     | Res. | Res. Res. | TEIF7  | HTIF7  | TCIF7 GIF7   | TEIF6  | HTIF6   | TCIF6 GIF6   | TEIF5 HTIF5 | TCIF5         | GIF5 TEIF4   | HTIF4 TCIF4 | GIF4 TEIF3         | HTIF3 TCIF3   | GIF3 TEIF2   | HTIF2 TCIF2   | GIF2 TEIF1 | HTIF1        |               | TCIF1   | GIF1    | GIF1    | GIF1    | GIF1    | GIF1    | GIF1    | GIF1    |
|          | Reset value |      |           | 0      | 0      | 0 0          | 0      | 0       | 0            | 0 0         | 0 0           | 0 0          | 0           | 0 0                | 0             | 0 0          | 0 0 0         | 0          | 0 0          | 0 0           | 0       | 0       | 0       | 0       | 0       | 0       | 0       | 0       |
| 0x004    | DMA_IFCR    | Res. | Res. Res. | CTEIF7 | CHTIF7 | CTCIF7 CGIF7 | CTEIF6 | CHTIF6  | CTCIF6 CGIF6 | CTEIF5      | CHTIF5 CTCIF5 | CGIF5 CTEIF4 | CHTIF4      | CTCIF4 CGIF4       | CTEIF3 CHTIF3 | CTCIF3 CGIF3 | CTEIF2 CHTIF2 | CTCIF2     | CGIF2 CTEIF1 | CHTIF1 CTCIF1 | CGIF1   | CGIF1   | CGIF1   | CGIF1   | CGIF1   | CGIF1   | CGIF1   | CGIF1   |
|          | Reset value |      |           | 0      | 0      | 0 0          | 0      | 0       | 0            | 0 0         | 0 0           | 0            | 0 0         | 0 0                | 0 0 0         |              | 0 0           | 0 0        | 0 0          | 0 0           | 0       | 0       | 0       | 0       | 0       | 0       | 0       | 0       |
| 0x008    | DMA_CCR1    | Res. | Res. Res. | Res.   | Res.   | Res. Res.    | Res.   | Res.    | Res. Res.    | Res.        | Res. Res.     | Res. Res.    | MEM2MEM     | PL[1:0] MSIZE[1:0] |               | PSIZE[1:0]   | MINC PINC     | CIRC       | DIR TEIE     | HTIE          | TCIE EN | TCIE EN | TCIE EN | TCIE EN | TCIE EN | TCIE EN | TCIE EN | TCIE EN |
|          | Reset value |      |           |        |        |              |        |         |              |             |               | 0            | 0 0         | 0 0                | 0             | 0 0          |               | 0          | 0 0          | 0             |         | 0       | 0       | 0       |         |         |         |         |

<!-- image -->

Table 52. DMA register map and reset values (continued)

<!-- image -->

| Offset                  | Register                                                         | 31 30 29                                                        | 28 27        | 26 25    | 24 23             | 22           | 21 20     | 19 18     | 15 14 13     | 12 11           | 10 9 8 7   | 5 4   | 3 2            | 1     | 6        | 0    |      |      |     |      |     |    |    |    |    |     |    |     |    |     |    |    |       |         | 16      |     |       |    |    |      |           |    |    | 17   |       |    |     |          |
|-------------------------|------------------------------------------------------------------|-----------------------------------------------------------------|--------------|----------|-------------------|--------------|-----------|-----------|--------------|-----------------|------------|-------|----------------|-------|----------|------|------|------|-----|------|-----|----|----|----|----|-----|----|-----|----|-----|----|----|-------|---------|---------|-----|-------|----|----|------|-----------|----|----|------|-------|----|-----|----------|
| 0x00C                   | DMA_CNDTR1                                                       | Res. Res. Res.                                                  | Res. Res.    | Res.     | Res. Res.         | Res.         | Res. Res. | Res. Res. |              |                 |            |       | NDTR[15:0]     | 0 0 0 | 0        |      |      |      |     |      |     |    |    |    |    |     |    |     |    |     |    |    |       |         | Res.    |     | Res.  |    |    |      |           |    |    | Res. |       |    |     |          |
|                         | Reset value DMA_CPAR1                                            |                                                                 |              |          |                   |              |           |           | 0 0 PA[31:0] | 0 0             |            | 0 0   |                |       | 0        | 0    |      | 0 0  | 0   |      |     |    |    |    |  0 |     |    |     |    |     |    |    |       |         |         |     |       |    |    |      |           |    |    |      |       |    |     |          |
| 0x010                   | Reset value                                                      | 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 |              |          |                   |              |           |           |              |                 |            |       |                |       |          |      |      |      |     |      |     |    |    |    |    |     |    |     |    |     |    |    |       |         |         |     |       |    |    |      |           |    |    |      |       |    |     |          |
| 0x014                   | DMA_CMAR1 Reset value                                            | MA[31:0] 0 0 0 0                                                | 0 0          | 0        | 0 0               | 0 0          | 0         |           |              |                 | 0          |       |                | 0     | 0        |      |      |      |     |      |     |    |    |    |    |     |    |     |    |     |    |    |       |         | 0       | 0   | 0     |    |    | 0    |           |    |    |      | 0 0   |  0 | 0   |          |
| 0x018                   | Reserved                                                         | Res.                                                            | Res.         |          | Res.              |              | Res.      | Res.      | Reserved.    | 0 0 0           |            |       |                |       | 0        | 0    |      | 0    | 0 0 |      |     |    |  0 |    |    |     |    |     |    |     |    |    |       |         |         |     |       |    |    |      |           |    |    |      |       |    |     |          |
| 0x01C                   | DMA_CCR2                                                         | Res. Res. Res.                                                  |              | Res.     | Res.              | Res.         | Res.      | Res.      | Res. Res.    | MEM2MEM PL[1:0] | MSIZE[1:0] |       | PSIZE[1:0]     | MINC  | PINC DIR | CIRC | TEIE | HTIE |     | TCIE |     |    |    | EN |    |     |    |     |    |     |    |    |       |         |         |     | Res.  |    |    |      |           |    |    | Res. |       |    |     |          |
|                         | Reset value DMA_CNDTR2                                           | Res.                                                            |              |          |                   |              |           |           | 0 0          | 0               | 0 0        |       | 0 0 NDTR[15:0] | 0     | 0 0 0    | 0    |      |      | 0   |      |     |  0 |    |    |  0 |     |    |     |    |     |    |    |       |         | Res.    |     | Res.  |    |    | Res. |           |    |    | Res. |       |    |     |          |
| 0x020 0x024 0x028 0x02C | Reset value DMA_CPAR2 Reset value DMA_CMAR2 Reset value Reserved | Res. Res. Res. PA[31:0] 0 0 0 0 0 0 0                           | Res. 0 0 0 0 | Res. 0 0 | Res. Res. 0 0 0 0 | Res. 0 0 0 0 | Res. 0    | Res. Res. | 0 0          | 0 0 0           | 0          | 0     |                | 0     | 0 0      | 0 0  | 0 0  |      | 0   | 0 0  | 0 0 |  0 |    | 0  |    | 0 0 |  0 | 0 0 |  0 | 0 0 |  0 |  0 | 0 0 0 | 0 0 0 0 | 0 0 0 0 | 0 0 | 0 0 0 |  0 |  0 | 0    | Reserved. |  0 |  0 |      | 0 0 0 |  0 | 0 0 | MA[31:0] |

<!-- image -->

RM0377 Rev 10

264

Table 52. DMA register map and reset values (continued)

<!-- image -->

Refer to Section 2.2 for the register boundary addresses.

<!-- image -->