## 12.5 Industrial and Control Interfaces

This section describes the industrial and control interfaces in the device.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.5.1 Modular Controller Area Network (MCAN)

This section describes the Modular Controller Area Network (MCAN) modules in the device.

## 12.5.1.1 MCAN Overview

The Controller Area Network (CAN) is a serial communications protocol which efficiently supports distributed real-time control. CAN has high immunity to electrical interference. In a CAN network, many short messages are broadcast to the entire network, which provides for data consistency in every node of the system.

The MCAN module supports both classic CAN and CAN FD (CAN with Flexible Data-Rate) specifications. CAN FD feature allows high throughput and increased payload per data frame. The classic CAN and CAN FD devices can coexist on the same network without any conflict.

They connect to the physical layer of the CAN network through external (for the device) transceivers. Each MCAN module supports flexible bit rates greater than 1 Mbps and is compliant to ISO 11898-1:2015.

Figure 12-278 shows the MCAN modules overview.

<!-- image -->

- A. x = 0 to number of MCAN in a domain -1

Figure 12-278. MCAN Modules Overview

## 12.5.1.1.1 MCAN Features

Each MCAN module implements the following features:

- Conforms with CAN Protocol 2.0 A, B and ISO 11898-1:2015
- Full CAN FD support (up to 64 data bytes)
- SAE J1939 support
- AUTOSAR support
- Up to 32 dedicated Transmit Buffers
- Configurable Transmit FIFO, up to 32 elements

mcan-001

- Configurable Transmit Queue, up to 32 elements
- Configurable Transmit Event FIFO, up to 32 elements
- Up to 64 dedicated Receive Buffers
- Two configurable Receive FIFOs, up to 64 elements each
- Up to 128 filter elements
- Internal Loopback mode for self-test
- Maskable interrupts, two interrupt lines
- Two clock domains (CAN clock/Host clock)
- Parity/ECC support - Message RAM single error correction and double error detection (SECDED) mechanism
- Local power-down and wakeup support
- Timestamp Counter

## 12.5.1.1.2 Unsupported Features

## OSPI Not Supported Features

See the Module Integration section for information about unsupported features

## Note

Some features may not be available. See Module Integration for more information.

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

## 12.5.1.2 MCAN Environment

This section describes the MCAN external connections (environment).

CAN network physical layer consists of two-wire differential bus, usually twisted pair, and provides high level of interference immunity. External CAN transceiver IC is needed to access a CAN bus by the MCAN.

Figure 12-279 shows the MCAN typical application.

Figure 12-279. MCAN Typical Application

<!-- image -->

Table 12-255 describes the MCAN I/O signals.

## Table 12-255. MCAN I/O Signals

| Module Pin   | Device Level Signal   | I/O (1)   | Description                                     | Module Pin Reset Value (1)   |
|--------------|-----------------------|-----------|-------------------------------------------------|------------------------------|
| MCANi (2)    | MCANi (2)             | MCANi (2) | MCANi (2)                                       | MCANi (2)                    |
| RX           | MCANi (2) _RX         | I         | Serial data input from external CAN transceiver | HiZ                          |
| TX           | MCANi (2) _TX         | O         | Serial data output to external CAN transceiver  | 1                            |

## Note

For more information about device level signals (pull-up/down resistors, buffer type, multiplexing and others), see tables Pin Attributes and Pin Multiplexing in the device-specific Datasheet.

## 12.5.1.2.1 CAN Network Basics

- CAN bus is a 2-wire differential bus using Non-Return-to-Zero (NRZ) encoding and has two states:
- -Recessive state (logical 1)
- -Dominant state (logical 0)
- The network is multicontroller. When two or more nodes (ECUs) attempt to transmit at the same time, a non-destructive arbitration technique guarantees messages are sent in order of priority and no messages are lost.
- The message transmission is multicast. Data messages transmitted are identifier based, not address based.
- Content of message is labeled by the identifier that is unique throughout the network (for example: rpm, temperature, position, pressure, and so forth).
- All nodes on network receive the message and each performs an acceptance test on the identifier. If message is relevant, it is processed, otherwise it is ignored.
- The unique identifier also determines the priority of the message (the lower the numerical value of the identifier, the higher the priority is).
- Data is transmitted and received using message frames, consisting of the following basic fields:
- -Arbitration field
- -Control field
- -Data field (up to 8 bytes for Classical CAN and up to 64 bytes for CAN FD)
- -CRC field
- -ACK field

For more information, see ISO 11898-1:2015: CAN data link layer and physical signaling .

## 12.5.1.3 Integration

See the Module Integration section for information about clocks, resets and hardware requests.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.5.1.4 MCAN Functional Description

The MCAN module performs CAN protocol communication according to ISO 11898-1:2015. The bit rate can be programmed to values greater than 1 Mbps. Additional transceiver hardware is required for the connection to the physical layer (CAN bus).

For communication on a CAN network, individual message frames can be configured. The message frames and identifier masks are stored in the Message RAM.

All functions concerning the handling of messages are implemented in the Message Handler.

The register set of the MCAN module can be accessed directly via the module interface. These registers are used to control and configure the CAN core and the Message Handler, and to access the Message RAM.

Figure 12-280 shows the MCAN module block diagram.

Figure 12-280. MCAN Block Diagram

<!-- image -->

The MCAN module blocks description:

- CAN Core : the CAN core consists of the CAN protocol controller and the Rx/Tx shift register. It handles all ISO 11898-1:2015 protocol functions and supports 11-bit and 29-bit identifiers.
- Message Handler : the Message Handler (Rx Handler and Tx Handler) is a state machine that controls the data transfer between the single-ported Message RAM and the CAN core's Rx/Tx shift register. It also handles the acceptance filtering and the Interrupt/DMA request generation as programmed in the control registers.
- Message RAM : the main purpose of the Message RAM is to store Rx/Tx messages, Tx Event elements, and Message ID Filter elements (for more information, see Section 12.5.1.4.10, Message RAM ).
- Message RAM Interface : enables connection between the Message RAM and the other blocks in the MCAN module.
- Registers and Message Object Access : data consistency is ensured by indirect accesses to the message objects. The interface registers have the same word-length as the Message RAM.

mcan-004

<!-- image -->

- Module Interface : provides connection to the Registers and Message Object Access block and Message RAM Interface block
- Clocking : two clocks are provided to the MCAN module: the peripheral synchronous clock (interface clock ICLK) and the peripheral asynchronous clock (functional clock - FCLK). For more information, see Module Integration .
- Extension Interface : this interface is used for DMA requests signaling (see Section 12.5.1.4.2.2).

## 12.5.1.4.1 Module Clocking Requirements

Two clocks are provided to the MCAN module:

- the peripheral synchronous clock (ICLK) as the general module clock source
- and the peripheral asynchronous clock (FCLK) provided to the CAN core for generating the CAN bit timing.

Within the MCAN module there is a synchronization mechanism implemented to ensure safe data transfer between the two clock domains. There is synchronization between the signals from the Host clock domain to the CAN clock domain and vice versa and between the reset signal to the Host clock domain and to the CAN clock domain.

## Note

ICLK must always be higher or equal to FCLK, in order to achieve a stable functionality of the MCAN module. Here, also the frequency shift of the modulated ICLK has to be considered:

<!-- image -->

For more information on how to configure the relevant clock source registers, see Clocking and the devicespecific Datasheet.

## 12.5.1.4.2 Interrupt and DMA Requests

The MCAN module provides interrupt and DMA requests. They are configured via the Host CPU. The Suspend Mode is requesting or forcing (based on MCANSS\_CTRL[3] DBGSUSP\_FREE bit) the MCAN module to go into initialization mode (see MCAN\_CCCR[0] INIT bit) in which new interrupts and DMA requests will not be issued, that is to prevents the interrupt and DMA requests from propagating to the Host CPU (for more information, see Section 12.5.1.4.3.8.2, Suspend Mode ).

## 12.5.1.4.2.1 Interrupt Requests

The MCAN module has two interrupt lines. There are 30 internal interrupt sources. Each source can be configured to drive one of the two interrupt lines. The interrupts are 'level high' interrupts.

The MCAN core provides two interrupt requests (for Line 0 and Line 1).

For more information, see the following registers:

- Interrupt Register (MCAN\_IR)
- Interrupt Enable (MCAN\_IE)
- Interrupt Line Select (MCAN\_ILS)
- Interrupt Line Enable (MCAN\_ILE)

The MCAN module is capable of issuing ECC interrupts. After clearing the ECC interrupt source, the application software must also write 1 to EOI register (MCANSS\_ECC\_SEC\_EOI\_REG/MCANSS\_ECC\_DED\_EOI\_REG). For more information, see ECC Aggregator .

The MCAN module supports External Timestamp Counter. When the External Timestamp Counter rolls over it produces an interrupt (see Section 12.5.1.4.4.1, External Timestamp Counter ).

For more information, see the following registers:

- Interrupt Clear Shadow Register (MCANSS\_ICS)
- Interrupt Raw Status Register (MCANSS\_IRS)
- Interrupt Enable Clear Shadow Register (MCANSS\_IECS)

<!-- image -->

## [www.ti.com](https://www.ti.com/)

- Interrupt Enable Register (MCANSS\_IE)
- Interrupt Enable Status Register (MCANSS\_IES)
- End Of Interrupt Register (MCANSS\_EOI)
- External Timestamp Prescaler Register (MCANSS\_EXT\_TS\_PRESCALER)
- External Timestamp Unserviced Interrupts Counter Register (MCANSS\_EXT\_TS\_UNSERVICED\_INTR\_CNTR)

For more information about available Interrupt Requests, see MCAN Hardware Requests .

## 12.5.1.4.2.2 DMA Requests

Functional transmit and Filter DMA requests are generated by the MCAN module based on the signaling in the Extension Interface. The DMA signaling uses a simple DMA request active high pulse.

The active high pulse indicates a pending message is transmitted (see MCAN\_TXBRP). This pulse can be used to transfer another message to the Tx Buffer, which would need to be followed by writing 1 to the corresponding MCAN\_TXBAR[0] AR bit to mark a new Tx message pending transmission.

The Parity on Tx DMA Events is available using an EDC Controller which can be accessed through the ECC Aggregator.

Standard and Extended message filters can be set to issue a pulse when a filter match occurs. These 'Filter Events' can be used to DMA messages from the Rx FIFO. The events are high level single clock cycle pulses (ICLK).

## 12.5.1.4.3 Operating Modes

## 12.5.1.4.3.1 Software Initialization

Setting the MCAN\_CCCR[0] INIT bit to 1 starts a software initialization. This is done either by software or by a hardware reset, when an uncorrected bit error was detected in the Message RAM, or by going Bus\_Off state. While the MCAN\_CCCR[0] INIT bit is set, the message transfer is stopped and the status of the output TX pin is recessive (high). The counters of the Error Management Logic (EML) are unchanged. Setting the MCAN\_CCCR[0] INIT bit does not change any configuration register. Resetting the MCAN\_CCCR[0] INIT bit finishes the software initialization. After waiting for the occurrence of a sequence of 11 consecutive recessive bits (indication for Bus\_Idle state) the message transfer starts.

Access to the MCAN configuration registers is only enabled when both MCAN\_CCCR[0] INIT and MCAN\_CCCR[1] CCE bits are set (write protection).

The MCAN\_CCCR[1] CCE bit can only be set/reset while the MCAN\_CCCR[0] INIT = 1. The MCAN\_CCCR[1] CCE bit is automatically reset when the MCAN\_CCCR[0] INIT bit is reset.

The following registers are reset when the MCAN\_CCCR[1] CCE bit is set:

- MCAN\_HPMS - High Priority Message Status
- MCAN\_RXF0S - Rx FIFO 0 Status
- MCAN\_RXF1S - Rx FIFO 1 Status
- MCAN\_TXFQS - Tx FIFO/Queue Status
- MCAN\_TXBRP - Tx Buffer Request Pending
- MCAN\_TXBTO - Tx Buffer Transmission Occurred
- MCAN\_TXBCF - Tx Buffer Cancellation Finished
- MCAN\_TXEFS - Tx Event FIFO Status

The Timeout Counter value MCAN\_TOCV[15-0] TOC field is preset to the value configured by the MCAN\_TOCC[31-16] TOP field when the MCAN\_CCCR[1] CCE bit is set.

In addition the Tx Handler and Rx Handler are held in idle state while MCAN\_CCCR[1] CCE = 1.

The following registers are only writeable while MCAN\_CCCR[1] CCE = 0

- MCAN\_TXBAR - Tx Buffer Add Request
- MCAN\_TXBCR - Tx Buffer Cancellation Request

<!-- image -->

MCAN\_CCCR[7] TEST and MCAN\_CCCR[5] MON bits can only be set by the Host CPU while MCAN\_CCCR[0] INIT = 1 and MCAN\_CCCR[1] CCE = 1. Both bits may be reset at any time. The MCAN\_CCCR[6] DAR bit can only be set/reset while MCAN\_CCCR[0] INIT = 1

and MCAN\_CCCR[1] CCE = 1.

Table 12-256 shows the steps to configure the MCAN module.

Table 12-256. Steps to Configure MCAN Module

|   Step | Operation                              | Description                                               | Pseudo Code                                                          |
|--------|----------------------------------------|-----------------------------------------------------------|----------------------------------------------------------------------|
|      1 | Initialize MCAN_CCCR                   | Set MCAN_CCCR[0] INIT bit and check that it has been set  | INIT = 1; If INIT ≠ 1, wait until it is                              |
|      2 | Unlock protected registers             | Set MCAN_CCCR[1] CCE bit                                  | CCE = 1;                                                             |
|      3 | Configure CAN mode                     | Set MCAN_CCCR[8] FDOE bit to CAN FD                       | FDOE = 1 for CAN FD FDOE = 0 for CAN                                 |
|      4 | Configure Bit Rate Switching           | Set MCAN_CCCR[9] BRSE bit                                 | BRSE = 1 with bit rate switching BRSE = 0 without bit rate switching |
|      5 | Set bit timing                         | Set MCAN_NBTP register                                    |                                                                      |
|      6 | Lock protected registers               | Clear MCAN_CCCR[1] CCE bit                                | CCE = 0;                                                             |
|      7 | Return MCAN module to normal operation | Clear MCAN_CCCR[0] INIT bit and check it has been cleared | INIT = 0; If INIT ≠ 0, wait until it is                              |

## 12.5.1.4.3.2 Normal Operation

Once the MCAN module is initialized and the MCAN\_CCCR[0] INIT bit is reset to zero, the MCAN module synchronizes itself to the CAN bus and is ready for communication. After passing the acceptance filtering, received messages including Message Identifier (ID) and Data Length Code (DLC) are stored into a dedicated Rx Buffer or into Rx FIFO 0/Rx FIFO 1.

For messages to be transmitted dedicated Tx Buffers and/or a Tx FIFO or a Tx Queue can be initialized or updated.

## Note

Automated transmission on reception of remote frames is not supported.

## 12.5.1.4.3.3 CAN FD Operation

The CAN FD standard allows extended frames to be sent, up to 64 data bytes in a single frame at a higher bit rate for the data phase of a frame, up to 8 Mbps. The CAN FD standard introduces the ability to switch from one bit rate to another. Extended Data Length (EDL), as shown in Figure 12-281, sets a data length of up to 8 or up to 64 data bytes. Bit Rate Switching (BRS) indicates whether two bit rates (the data phase is transmitted at a different bit rate to the arbitration phase) are enabled.

<!-- image -->

<!-- image -->

* 17 bit CRC for data fields with up to 16 bytes

mcan-004a

Figure 12-281. CAN FD Frame

## Note

Figure 12-281 presents CAN FD frame according to the Non-ISO CAN FD (legacy) protocol. In the new ISO CAN FD protocol the CRC Field includes additional 5 bits (three stuff bit counter (SBC) bits and two parity bits). With these additional bits, a weakness identified in the error detection scheme chosen by the original protocol is removed. By setting MCAN\_CCCR[15] NISO bit, the ISO or Non-ISO CAN FD format can be chosen. In CAN network ISO CAN FD and non-ISO CAN FD devices should never mix.

## There are two variants of CAN FD frame transmission:

- CAN FD frame transmission without bit rate switching
- CAN FD frame transmission where control field, data field, and CRC field are transmitted with a higher bit rate than the beginning and the end of the frame

In the CAN frames FDF = recessive (logical 1) signifies a CAN FD frame, FDF = dominant (logical 0) signifies a Classic CAN frame. In a CAN FD frame, the two bits following FDF - res and BRS, decide whether the bit rate inside of this CAN FD frame is switched. A CAN FD bit rate switch is signified by res = dominant and BRS = recessive. Note that the coding of res = recessive is reserved for future expansion of the protocol. In case the MCAN module receives a frame with FDF = recessive and res = recessive, it will signal a Protocol Exception Event by setting the MCAN\_PSR[14] EXE bit. When Protocol Exception Handling is enabled (MCAN\_CCCR[12] PXHD = 0), this causes the operation state to change from Receiver (MCAN\_PSR[4-3] ACT = 10) to Integrating (MCAN\_PSR[4-3] ACT = 00) at the next sample point. In case Protocol Exception Handling is disabled (MCAN\_CCCR[12] PXHD = 1), the MCAN will treat a recessive res bit as an form error and will respond with an error frame.

CAN FD operation is enabled by programming the MCAN\_CCCR[8] FDOE bit. In case MCAN\_CCCR[8] FDOE = 1, transmission and reception of CAN FD frames is enabled. Transmission and reception of Classic CAN frames is always possible. Whether a CAN FD frame or a Classic CAN frame is transmitted can be configured via the FDF bit in the respective Tx Buffer element.

With MCAN\_CCCR[8] FDOE = 0, received frames are interpreted as Classic CAN frames, which leads to the transmission of an error frame when receiving a CAN FD frame. When CAN FD operation is disabled, no CAN FD frames are transmitted even if the FDF bit of a Tx Buffer element is set. The MCAN\_CCCR[8] FDOE and MCAN\_CCCR[9] BRSE bits can only be changed while the MCAN\_CCCR[0] INIT and MCAN\_CCCR[1] CCE bits are both set. With MCAN\_CCCR[8] FDOE = 0, the setting of bits FDF and BRS is ignored and frames are transmitted in Classic CAN format.

With MCAN\_CCCR[8] FDOE = 1 and MCAN\_CCCR[9] BRSE = 0, only FDF bit of a Tx Buffer element is evaluated. With MCAN\_CCCR[8] FDOE = 1 and MCAN\_CCCR[9] BRSE = 1, transmission of CAN FD frames with bit rate switching is enabled. All Tx Buffer elements with bits FDF and BRS set are transmitted in CAN FD format with bit rate switching.

<!-- image -->

[www.ti.com](https://www.ti.com/)

A mode change during CAN operation is only recommended under the following conditions:

- The failure rate in the CAN FD data phase is significant higher than in the CAN FD arbitration phase. In this case disable the CAN FD bit rate switching option for transmissions.
- During system startup all nodes are transmitting Classic CAN messages until it is verified that they are able to communicate in CAN FD format. If this is true, all nodes switch to CAN FD operation.
- Wakeup messages in CAN Partial Networking have to be transmitted in Classic CAN format.
- End-of-line programming in case not all nodes are CAN FD capable. Non CAN FD nodes are held in Silent mode until programming has completed. Then all nodes switch back to Classic CAN communication.

In the CAN FD format, the DLC coding differs from the standard CAN format (see Table 12-257).

## Table 12-257. DLC Coding

| DLC                                  |   0 |   1 |   2 |   3 |   4 |   5 |   6 |   7 |   8 |   9 |   10 |   11 |   12 |   13 |   14 |   15 |
|--------------------------------------|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|------|------|------|------|------|------|
| Number of Data Bytes in Standard CAN |   0 |   1 |   2 |   3 |   4 |   5 |   6 |   7 |   8 |   8 |    8 |    8 |    8 |    8 |    8 |    8 |
| Number of Data Bytes in CAN FD       |   0 |   1 |   2 |   3 |   4 |   5 |   6 |   7 |   8 |  12 |   16 |   20 |   24 |   32 |   48 |   64 |

For CAN FD frames, the bit timing will be switched inside the frame after the BRS (Bit Rate Switch) bit in case this bit is recessive. In the CAN FD arbitration phase, before the BRS bit, the nominal CAN bit timing (see Figure 12-282) is used as configured by the Nominal Bit Timing and Prescaler Register MCAN\_NBTP. In the following CAN FD data phase, the data phase bit timing is used as configured by the Data Bit Timing and Prescaler Register MCAN\_DBTP. The bit timing is switched back from the data phase timing at the CRC delimiter or when an error is detected, whichever occurs first.

Figure 12-282. CAN Bit Timing

<!-- image -->

The maximum configurable data phase bit timing depends on the CAN clock frequency (FCLK). Example: with FCLK = 20 MHz and the shortest configurable bit time of 4 t q  (time quanta), the bit rate in the data phase is 5 Mbps.

In both data frame formats, CAN FD and CAN FD with bit rate switching, the value of the ESI (Error Status Indicator) bit depends on transmitter's error state (see MCAN\_PSR[11] RESI bit) monitored at the start of the transmission. If the transmitter has error passive flag the ESI bit is transmitted recessive, else it is transmitted dominant.

## 12.5.1.4.3.4 Transmitter Delay Compensation

## 12.5.1.4.3.4.1 Description

When only one CAN FD node is transmitting and all others are receivers the length of the bus line has no impact. When transmitting via the TX pin the MCAN module receives the transmitted data from its local CAN transceiver via the RX pin. The received data is delayed. If the transmitter delay is greater than TSEG1 (time segment before sample point), a bit error is detected.

The MCAN module provides a delay compensation mechanism to compensate the transmitter delay. The compensation mechanism enables transmission with higher bit rates during the CAN FD data phase www.ti.com independent of the delay of a specific CAN transceiver. Without transmitter delay compensation the bit rate in the data phase is limited by the transmitter delay.

<!-- image -->

The mechanism enables configurations where the data bit time is shorter than the transmitter delay (it is described in detail in ISO 11898-1:2015). The transmitter delay compensation is enabled by setting the MCAN\_DBTP[23] TDC bit to 1.

The delayed transmit data is compared against the received data at the Secondary Sample Point (SSP) in order to check for bit errors during the data phase of transmitting nodes. If a bit error is detected, the transmitter will react on this bit error at the next following regular sample point. During arbitration phase the delay compensation is always disabled.

The received bit is compared against the transmitted bit at the SSP. The SSP position is defined as the sum of the measured delay from the MCAN's transmit output TX pin through the transceiver to the receive input RX pin plus the transmitter delay compensation offset configured by the MCAN\_TDCR[14-8] TDCO field (see Figure 12-283). The transmitter delay compensation offset is used to adjust the position of the SSP inside the received bit (example: half of the bit time in the data phase). The position of the SSP is rounded down to the next integer number of mtq.

The actual transmitter delay compensation value can be checked by reading the MCAN\_PSR[22-16] TDCV field. This field is cleared when the MCAN\_CCCR[0] INIT bit is set and is updated at each transmission of CAN FD frame while the MCAN\_DBTP[23] TDC bit is set.

<!-- image -->

mcan-005

Figure 12-283. Transmitter Delay Measurement

## 12.5.1.4.3.4.2 Transmitter Delay Compensation Measurement

When transmitter delay compensation is enabled (by programming MCAN\_DBTP[23] TDC = 1), the measurement is started within each transmitted CAN FD frame at the falling edge of FDF bit to bit res. The measurement is stopped when this edge is seen at the receive input RX pin of the transmitter. The resolution of this measurement is one mtq (see Figure 12-283). The mtq (minimum time quantum) dimension is equal to the CAN clock period (FCLK).

The use of a transmitter delay compensation filter window can be enabled by programming MCAN\_TDCR[6-0] TDCF field. This filter feature defines a minimum value for the SSP position to avoid the case in which a dominant glitch inside the received FDF bit ends the delay compensation measurement before the falling edge of the received res bit, resulting in an early taken SSP position. Dominant edges on the RX pin, that would result in an earlier SSP position are ignored for transmitter delay measurement. The measurement is stopped when the SSP position is at least MCAN\_TDCR[6-0] TDCF field and the RX pin is low.

## The following boundary conditions have to be considered:

- The sum of the measured delay from the TX pin to the RX pin and the configured transmitter delay compensation offset (MCAN\_TDCR[14-8] TDCO field) has to be less than 6 bit times in the data phase.
- The sum of the measured delay from the TX pin to the RX pin and the configured transmitter delay compensation offset (MCAN\_TDCR[14-8] TDCO) field has to be less or equal 127 mtq. In case this sum exceeds 127 mtq, the maximum value of 127 mtq is used for transmitter delay compensation.
- The data phase ends at the sample point of the CRC delimiter, that stops checking of receive bits at the SSPs.

## 12.5.1.4.3.5 Restricted Operation Mode

In Restricted Operation Mode the CAN node is able to receive data and remote frames and to give acknowledge to valid frames, but it does not send data frames, remote frames, active error frames, or overload frames. In case of an error condition or overload condition, it does not send dominant bits, instead it waits for the occurrence of bus idle condition to resynchronize itself to the CAN communication. The recieve and transmit error counters (MCAN\_ECR[14-8] REC and MCAN\_ECR[7-0] TEC) are frozen while CAN error logging (MCAN\_ECR[23-16] CEL) is active. The Host CPU can set the MCAN module into Restricted Operation Mode by setting MCAN\_CCCR[2] ASM bit. The bit can only be set by the Host CPU at any time when both MCAN\_CCCR[2] CCE and MCAN\_CCCR[0] INIT bits are set to 1.

The Restricted Operation Mode is automatically entered when the Tx Handler was not able to read data from the Message RAM in time. To leave Restricted Operation Mode, the Host CPU has to reset MCAN\_CCCR[2] ASM bit. This mode can be used in applications that adapt themselves to different CAN bit rates. In this case the application tests different bit rates and leaves the Restricted Operation Mode after it has received a valid frame.

## Note

The Restricted Operation Mode must not be combined with the Internal Loopback Mode .

## 12.5.1.4.3.6 Bus Monitoring Mode

Entering Bus Monitoring Mode is done by setting the MCAN\_CCCR[5] MON bit to 1. In this mode (see ISO 11898-1:2015, Bus Monitoring section), the MCAN module is able to receive valid data and remote frames, but cannot start a transmission. The MCAN module sends only recessive bits on the CAN bus. If the MCAN module is required to send a dominant bit (ACK bit, overload flag, active error flag), the bit is rerouted internally so that the MCAN module monitors this dominant bit, although the CAN bus may remain in recessive state. In Bus Monitoring Mode the MCAN\_TXBRP register is held in reset state. The Bus Monitoring Mode can be used to analyze the traffic on a CAN bus without affecting it by the transmission of dominant bits. Figure 12-284 shows the connection of the TX and RX signals to the MCAN module in Bus Monitoring Mode.

<!-- image -->

mcan-006

Figure 12-284. Connection of Signals in Bus Monitoring Mode

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

## 12.5.1.4.3.7 Disabled Automatic Retransmission (DAR) Mode

According to the CAN Specification (see ISO11898-1:2015, Recovery Management section), the MCAN module provides means for automatic retransmission of frames that have lost arbitration or that have been disturbed by errors during transmission. By default automatic retransmission is enabled (see the MCAN\_CCCR[6] DAR bit).

## 12.5.1.4.3.7.1 Frame Transmission in DAR Mode

In DAR mode all transmissions are automatically cancelled after they started on the CAN bus. A Tx Buffer's Tx Request Pending MCAN\_TXBRP[xx] TRPx bit is reset after successful transmission, when a transmission has not yet been started at the point of cancellation, has been aborted due to lost arbitration, or when an error occurred during frame transmission.

## Successful transmission:

- Corresponding Tx Buffer Transmission Occurred MCAN\_TXBTO[xx] TOx bit is set
- Corresponding Tx Buffer Cancellation Finished MCAN\_TXBCF[xx] CFx bit is not set

Successful transmission in spite of cancellation:

- Corresponding Tx Buffer Transmission Occurred MCAN\_TXBTO[xx] TOx bit is set
- Corresponding Tx Buffer Cancellation Finished MCAN\_TXBCF[xx] CFx bit is set

Arbitration lost or frame transmission disturbed:

- Corresponding Tx Buffer Transmission Occurred MCAN\_TXBTO[xx] TOx bit is not set
- Corresponding Tx Buffer Cancellation Finished MCAN\_TXBCF[xx] CFx bit is set

In case of a successful frame transmission, and if storage of Tx events is enabled, a Tx Event FIFO element is written with Event Type ET = 10 (transmission in spite of cancellation).

## 12.5.1.4.3.8 Power Down (Sleep Mode)

The entering in Power Down mode is controlled via two sources:

- PSC (via clock stop request signal)
- Software (by writing to the MCAN\_CCCR[4] CSR bit)

As long as the clock stop request signal is active, the MCAN\_CCCR[4] CSR bit is read as 1.

When all pending transmission requests have completed, the MCAN module waits until bus idle state is detected. Then the MCAN module sets the MCAN\_CCCR[0] INIT bit to 1 to prevent any further CAN transfers.

The MCAN module acknowledges that it is ready for power down:

- By asserting clock stop acknowledge signal to the PSC (in case of PSC source).
- By setting the MCAN\_CCCR[3] CSA flag bit to 1 (in case of Software source).

In this state, before the clocks are switched off, further register accesses can be made. Now the module clock inputs ICLK and FCLK may be switched off.

To leave power down mode, the application has to turn on the module clocks before resetting the input clock stop request signal respectively the MCAN\_CCCR[4] CSR flag bit. The MCAN will acknowledge this by resetting the output clock stop acknowledge signal respectively the MCAN\_CCCR[3] CSA flag bit. Afterwards, the application can restart CAN communication by resetting the MCAN\_CCCR[0] INIT bit.

Restoring the clocks from clock stop mode, needs to be done according to how the clock stop was initiated:

- If Software asserts the MCAN\_CCCR[3] CSA flag bit, once the MCAN module goes idle, the MCAN\_CCCR[0] INIT bit is set. To get it started again, Software needs to write 0 to the MCAN\_CCCR[0] INIT bit.
- If PSC is issuing a clock stop request, than there are two options for waking up:
- -After removing clock stop request signal, Software would need to write 0 to the MCAN\_CCCR[0] INIT bit, or
- -If the MCANSS\_CTRL[5] AUTOWAKEUP bit is set, than after removing clock stop request signal, an FSM inside the MCAN module will reset the MCAN\_CCCR[0] INIT bit (without Software).

## 12.5.1.4.3.8.1 External Clock Stop Mode

The MCAN module supports two external clock stop modes:

- Immediate
- Graceful

In a graceful clock stop mode, when the clock stop request is asserted, the MCAN core will respond with clock stop acknowledge when all pending Tx messages have been processed and an Idle line had been detected. The MCAN\_CCCR[0] INIT bit will be set, the MCAN core will go and stay Idle.

The automatic wakeup feature is enabled by setting the MCANSS\_CTRL[5] AUTOWAKEUP and MCANSS\_CTRL[4] WAKEUPREQEN bits to 1 (for more information, see Section 12.5.1.4.3.8.3, Wakeup request ). When external clock stop request is removed and no suspend request is active, a read-modify-write to the MCAN\_CCCR[0] INIT bit is performed to clear it.

## 12.5.1.4.3.8.2 Suspend Mode

The MCAN module supports two suspend modes:

- Immediate
- Graceful

In a graceful suspend mode (see the MCANSS\_CTRL[3] DBGSUSP\_FREE bit), when the suspend request is asserted, a clock stop request to the MCAN core is performed. The MCAN core will respond with clock stop acknowledge when all pending Tx messages have been processed and an Idle line had been detected. At that point the MCAN\_CCCR[0] INIT bit will be set, the MCAN core will go and stay Idle. The suspend state can be verified by reading MCAN\_CCCR[0] INIT bit.

The automatic wakeup feature is enabled by setting the MCANSS\_CTRL[5] AUTOWAKEUP and MCANSS\_CTRL[4] WAKEUPREQEN bits to 1 (for more information, see Section 12.5.1.4.3.8.3, Wakeup request ). When suspend request is removed, if no external clock stop request is active, a read-modify-write to the MCAN\_CCCR[0] INIT bit is performed to clear it.

During suspend mode the auto-clear feature is disabled. The following register fields have an auto-clear feature:

- MCAN\_ECR[23-16] CEL
- MCAN\_PSR[2-0] LEC
- MCAN\_PSR[10-8] DLEC
- MCAN\_PSR[11] RESI
- MCAN\_PSR[12] RBRS
- MCAN\_PSR[13] RFDF
- MCAN\_PSR[14] PXE

## 12.5.1.4.3.8.3 Wakeup request

Issuing a clock stop request puts the MCAN module into Power Down mode (Sleep Mode). During transition from IDLE to ACTIVE, if the MCANSS\_CTRL[5] AUTOWAKEUP and MCANSS\_CTRL[4] WAKEUPREQEN bits are enabled, after the MCAN Core respond to the removal of the clock stop request with removing the clock stop acknowledge, a read-modify-write will be issued to clear the MCAN\_CCCR[0] INIT bit and the MCAN core will resume operation.

If the MCANSS\_CTRL[4] WAKEUPREQEN bit is set, the MCAN module provides a wakeup request on the following wakeup event:

- The receive RX pin is dominant (logical 0)

The wakeup request is de-asserted when any of the following conditions occur:

- Clock stop request is removed and clock stop acknowledge is de-asserted
- A reset is applied to the MCAN module

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.5.1.4.3.9 Test Modes

The MCAN\_TEST register write access is enabled by setting the test mode enable MCAN\_CCCR[7] TEST bit to 1. The MCAN\_TEST register allows the configuration of the test modes and test functions.

The CAN transmit TX pin has four output functions. One of those functions can be selected by programming the MCAN\_TEST[6-5] TX field. Additionally to its default function (the serial data output) it can drive the CAN Sample Point signal to monitor the MCAN's bit timing and it can drive constant dominant or recessive values.

The actual value of the CAN receive RX pin can be monitored from MCAN\_TEST[7] RX bit. Both functions can be used to check the CAN bus physical layer. Due to the synchronization mechanism between CAN clock (FCLK) and Host clock (ICLK) domain, there may be a delay of several Host clock periods between writing to the MCAN\_TEST[6-5] TX field until the new configuration is visible at the output TX pin. This applies also when reading input RX pin via the MCAN\_TEST[7] RX bit.

## Note

Test modes should be used for self test only. The software control for TX pin interferes with all CAN protocol functions. It is not recommended to use test modes for application.

## 12.5.1.4.3.9.1 Internal Loopback Mode

The MCAN module can be set into Internal Loopback Mode by programming MCAN\_TEST[4] LBCK and MCAN\_CCCR[5] MON bits to 1. The Internal Loopback Mode is used for a 'Hot Selftest'. The 'Hot Selftest' allows the MCAN module to be tested without affecting a running CAN system connected to the TX and RX pins. In this mode RX pin is disconnected from the MCAN module and TX pin is held recessive. Figure 12-285 shows the connection of the TX and RX pins to the MCAN module in case of Internal Loopback Mode.

Figure 12-285. Internal Loopback Mode

<!-- image -->

## 12.5.1.4.4 Timestamp Generation

The MCAN module has integrated a 16-bit wrap-around counter for timestamp generation. The timestamp counter prescaler MCAN\_TSCC[19-16] TCP field can be configured to clock the counter in multiples of CAN bit times (1-16). The counter is readable via the MCAN\_TSCV[15-0] TSC field. A write access to the MCAN\_TSCV register resets the counter to zero. When the timestamp counter wraps around the interrupt MCAN\_IR[16] TSW flag is set. On start of a frame reception/transmission the counter value is captured and stored into the timestamp section of an Rx Buffer/Rx FIFO (RXTS[15-0]) or Tx Event FIFO (TXTS[15-0]) element. For more information, see Section 12.5.1.4.10, Message RAM .

## 12.5.1.4.4.1 External Timestamp Counter

For CAN FD operation mode the MCAN core requires an External Timestamp Counter. An externally generated 16-bit vector may substitute the integrated 16-bit CAN bit time counter (internal timestamp counter) for receive and transmit timestamp generation. An external 16-bit timestamp counter can be used by programming the MCAN\_TSCC[1-0] TSS field.

<!-- image -->

The External Timestamp Counter uses the interface clock (ICLK) as a reference clock. The MCAN Core accepts a 16-bit timestamp. A 24-bit prescaler provides a programmable resolution for the timestamp (see MCANSS\_EXT\_TS\_PRESCALER[23-0] PRESCALER bit field). The External Timestamp Counter counter can be enabled or disabled through the MCANSS\_CTRL[6] EXT\_TS\_CNTR\_EN bit. When disabled the counter is reset back to zero. While enabled the counter keeps incrementing. When the timestamp rolls over the MCAN timestamp interrupt is generated.

When the timestamp rolls over the MCANSS\_IRS register is set (see Figure 12-286). The MCANSS\_IE register can be affected by writing to the MCANSS\_IESS register to set or to the MCANSS\_IECS register to clear. The MCANSS\_IESS register is a shadow register mapped to the same address as the MCANSS\_IE register. The level interrupt is a reflection of both MCANSS\_IRS and MCANSS\_IE being set. The MCANSS\_IES register reflects the level interrupt. When an rollover event occurs the interrupt counter is incremented. Writing to the MCANSS\_ICS register to clear the MCANSS\_IRS register will also decrement the interrupt counter. Writing to the MCANSS\_EOI register will issue another pulse if the interrupt counter is not zero.

The rollover event can be artificially simulated by software through writing to the Interrupt Set Shadow register ( MCANSS\_ISS ). The MCANSS\_ISS register is a shadow register mapped to the same address as the MCANSS\_IRS register.

Figure 12-286. External Timestamp Counter Interrupt

<!-- image -->

## 12.5.1.4.5 Timeout Counter

The MCAN module has integrated a 16-bit Timeout Counter. It is used to signal timeout conditions for the Rx FIFO 0, Rx FIFO 1, and Tx Event FIFO Message RAM elements. The Timeout Counter is configured via the MCAN\_TOCC register. It is enabled via the MCAN\_TOCC[0] ETOC bit. The Timeout Counter operates www.ti.com as down-counter and uses the same prescaler programmed by the MCAN\_TSCC[19-16] TCP field as the Timestamp Counter. The actual counter value can be monitored from the MCAN\_TOCV[15-0] TOC field. The Timeout Counter can be started only when MCAN\_CCCR[0] INIT = 0 and stopped when MCAN\_CCCR[0] INIT = 1 (example: when the MCAN enters Bus\_Off state). The operation mode is selected by the MCAN\_TOCC[2-1] TOS field. When Continuous Mode is selected, the counter starts when MCAN\_CCCR[0] INIT = 0, a write to the MCAN\_TOCV register presets the counter to the value configured by the MCAN\_TOCC[31-16] TOP field and continues down-counting.

<!-- image -->

In case the Timeout Counter is controlled by one of the FIFOs, an empty FIFO presets the counter to the value configured by the MCAN\_TOCC[31-16] TOP field. Down-counting is started when the first FIFO element is stored. Writing to the MCAN\_TOCV register has no effect. When the counter reaches zero, the interrupt MCAN\_IR[18] TOO flag is set.

In Continuous Mode, the counter is immediately restarted at the value configured by the MCAN\_TOCC[31-16] TOP field.

## 12.5.1.4.6 ECC Support

The Message Memory is wrapped in an ECC wrapper providing SECDED parity functionality. The ECC wrapper is controlled by an ECC Aggregator.

## 12.5.1.4.6.1 ECC Wrapper

The ECC wrapper provides Single Error Correction (SEC) and Double Error Detection (DED) parity to the Message Memory content. It has side band signals for error notification. The ECC Wrapper implements an error injection test mode.

The error correction is done using a lazy write back. When an error is detected, it is noted in a FIFO Queue which waits for an access gap to write the data back and refresh the memory. If a transaction writes new data to the compromised entry before the lazy write back completes, the write back is discarded.

## 12.5.1.4.6.2 ECC Aggregator

Note

For more information about ECC Aggregator, refer to ECC Aggregator .

## 12.5.1.4.7 Rx Handling

The Rx Handler controls the following operations:

- Acceptance filtering
- The transfer of received messages to the Rx Buffers or to one of the two Rx FIFOs (Rx FIFO 0 or Rx FIFO 1)
- Rx FIFO Put and Get Index operations

## 12.5.1.4.7.1 Acceptance Filtering

The MCAN module is capable to configure two sets of acceptance filters - one set for standard and one set for extended identifiers. These filters can be assigned to an Rx Buffer or to one of the two Rx FIFOs.

The main features of the filter elements are:

- Each filter element can be configured as:
- -Range Filter (from - to)
- -Filter for specific IDs (for one or two dedicated IDs)
- -Classic Bit Mask Filter
- Each filter element can be enabled/disabled individually
- Each filter element can be configured for acceptance or rejection filtering
- Filters are checked sequentially and execution (acceptance filtering procedure) stops at the first matching filter element or when the end of the filter list is reached

## Related configuration registers are:

- Global Filter Configuration (MCAN\_GFC) register
- Standard ID Filter Configuration (MCAN\_SIDFC) register
- Extended ID Filter Configuration (MCAN\_XIDFC) register
- Extended ID AND Mask (MCAN\_XIDAM) register

Depending on the configuration of the filter element (see SFEC/EFEC in Section 12.5.1.4.10, Message RAM ) if filter matches, one of the following actions is performed:

- Received frame is stored in FIFO 0 or FIFO 1
- Received frame is stored in Rx Buffer
- Received frame is stored in Rx Buffer and generation of pulse at filter event pin is performed. This is high level single ICLK pulse. For more information, see Section 12.5.1.4.2.1, DMA Requests .
- Received frame is rejected
- Set High Priority Message interrupt flag MCAN\_IR[8] HPM
- Set High Priority Message interrupt flag MCAN\_IR[8] HPM and store received frame in FIFO 0 or FIFO 1

Acceptance filtering starts when complete Message ID is received. Acceptance filtering stops at the first matching enabled filter element or when the end of the filter list is reached. If a filter element matches - the Rx Handler starts writing the received message data in portions of 32 bit to the matching Rx Buffer or Rx FIFO. If an error condition occurs (for example: CRC error), this message is rejected with the following impact on the affected Rx Buffer or Rx FIFO:

- Rx Buffer: New Data flag (MCAN\_NDAT1/MCAN\_NDAT2) of matching Rx Buffer is not set, but Rx Buffer (partly)

overwritten with received data (for error type see MCAN\_PSR[2-0] LEC respectively MCAN\_PSR[10-8] DLEC fields).

- Rx FIFO:

Put index of matching Rx FIFO is not updated, but related Rx FIFO element (partly) overwritten with received data (for error type see MCAN\_PSR[2-0] LEC respectively MCAN\_PSR[10-8] DLEC fields). If matching Rx FIFO is configured to operate in overwrite mode, the boundary conditions described in Section 12.5.1.4.7.2.2 have to be considered.

## 12.5.1.4.7.1.1 Range Filter

Each filter element can be configured to operate as Range Filter (Standard Filter Type SFT = 00/Extended Filter Type EFT = 00). The filter matches for all received message frames with IDs in the range from SFID1 to SFID2 (SFID2 ≥ SFID1) respectively in the range from EFID1 to EFID2 (EFID2 ≥ EFID1). For more information see Section 12.5.1.4.10.5, Standard Message ID Filter Element and Section 12.5.1.4.10.6, Extended Message ID Filter Element .

There are two options for range filtering of extended frames:

- Extended Filter Type EFT = 00: The Extended ID AND Mask (MCAN\_XIDAM) is used for Range Filtering. The Message ID of received frames is ANDed with the Extended ID AND Mask (MCAN\_XIDAM) before the range filter is applied.
- Extended Filter Type EFT = 11: The Extended ID AND Mask (MCAN\_XIDAM) is not used for Range Filtering.

## 12.5.1.4.7.1.2 Filter for specific IDs

Each filter element can be configured to filter one or two dedicated Message IDs (Standard Filter Type SFT =01/ Extended Filter Type EFT =01). To filter only one specific Message ID, the filter element has to be configured with SFID1 = SFID2 respectively EFID1 = EFID2. For more information see Section 12.5.1.4.10.5, Standard Message ID Filter Element and Section 12.5.1.4.10.6, Extended Message ID Filter Element .

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.5.1.4.7.1.3 Classic Bit Mask Filter

Classic bit mask filtering can filter groups of Message IDs (Standard Filter Type SFT =10/Extended Filter Type EFT =10). This is done by masking single bits of a received Message ID. In this case SFID1/EFID1 element is used as Message ID filter, while SFID2/EFID2 element is used as filter mask.

A 0 bit at the filter mask (SFID2/EFID2) will mask out the corresponding bit position of the configured Message ID filter (SFID1/EFID1) and the value of the received Message ID at that bit position is not relevant for acceptance filtering. Only those bits of the received Message ID where the corresponding mask bits are 1 are relevant for acceptance filtering.

There are two interesting cases:

- All mask bits are 1: a match occurs only when the received Message ID and the configured Message ID filter are identical.
- All mask bits are 0: all Message IDs match.

## 12.5.1.4.7.1.4 Standard Message ID Filtering

The standard Message ID (11-bit ID) filtering flow is shown in Figure 12-287. Section 12.5.1.4.10.5, Standard Message ID Filter Element describes the standard Message ID filter element.

The Remote Transmission Request (RTR) and Extended Identifier (XTD) bits of the received frames are compared against the list of configured filter elements. This is controlled by the following registers:

- Global Filter Configuration (MCAN\_GFC) register
- Standard ID Filter Configuration (MCAN\_SIDFC) register

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 12-287. Standard Message ID Filter Path

<!-- image -->

## 12.5.1.4.7.1.5 Extended Message ID Filtering

The extended Message ID (29-bit ID) filtering flow is shown in Figure 12-288. Section 12.5.1.4.10.6, Extended Message ID Filter Element describes the extended Message ID filter element.

The Remote Transmission Request (RTR) and Extended Identifier (XTD) bits of the received frames are compared against the list of configured filter elements. This is controlled by the following registers:

- Global Filter Configuration (MCAN\_GFC) register
- Extended ID Filter Configuration (MCAN\_XIDFC) register

Note that before the filter list is executed the received identifier is ANDed with the Extended ID AND Mask (MCAN\_XIDAM).

mcan-009

<!-- image -->

www.ti.com mcan-010

<!-- image -->

## 12.5.1.4.7.2 Rx FIFOs

The configuration of the Rx FIFOs (Rx FIFO 0 and Rx FIFO 1) can be done via the MCAN\_RXF0C and MCAN\_RXF1C registers. Each Rx FIFO can be configured to store up to 64 received messages.

After acceptance filtering the received messages that passed are transferred to the Rx FIFO. The filter mechanisms available for the Rx FIFO 0 and Rx FIFO 1 is described in Section 12.5.1.4.7.1, Acceptance Filtering . Section 12.5.1.4.10.2, Rx Buffer and FIFO Element describes the Rx FIFO element.

The Rx FIFO watermark can be used to prevent an Rx FIFO overflow. If the Rx FIFO fill level reaches the Rx FIFO watermark configured by the MCAN\_RXFnC[30-24] FnWM field (where: n = 0 or 1) an interrupt flag MCAN\_IR[1] RF0W/MCAN\_IR[5] RF1W is set.

When the Rx FIFO Put Index reaches the Rx FIFO Get Index (MCAN\_RXFnS[21-16] FnPI = MCAN\_RXFnS[13-8] FnGI) an Rx FIFO Full condition is signalled by the MCAN\_RXFnS[24] FnF status bit and interrupt flag MCAN\_IR[2] RF0F/MCAN\_IR[6] RF1F is set. Figure 12-289 shows Rx FIFO Status. The FIFOs fill level is presented in the MCAN\_RXFnS[6-0] FnFL field (the number of elements stored in Rx FIFO).

Figure 12-288. Extended Message ID Filter Path

Figure 12-289. Rx FIFO Status

Rx FIFOs start address in the Message RAM (MCAN\_RXFnC[15-2] FnSA field) have to be configured when reading from an Rx FIFO (Rx FIFO Get Index - MCAN\_RXFnS[13-8] FnGI). Table 12-258 presents Rx Buffer/Rx FIFO Element Size for different Rx Buffer/Rx FIFO Data Field Size which is configured via the MCAN\_RXESC register.

Table 12-258. Rx Buffer/Rx FIFO Element Size

|   MCAN_RXESC[10-8] RBDS MCAN_RXESC[2-0] F0DS/ MCAN_RXESC[6-4] F1DS |   Data Field [bytes] |   FIFO Element Size [RAM words] |
|--------------------------------------------------------------------|----------------------|---------------------------------|
|                                                                000 |                    8 |                               4 |
|                                                                001 |                   12 |                               5 |
|                                                                010 |                   16 |                               6 |
|                                                                011 |                   20 |                               7 |
|                                                                100 |                   24 |                               8 |
|                                                                101 |                   32 |                              10 |
|                                                                110 |                   48 |                              14 |
|                                                                111 |                   64 |                              18 |

## 12.5.1.4.7.2.1 Rx FIFO Blocking Mode

The Rx FIFO blocking mode is the default operation mode for the Rx FIFOs. It is configured by the MCAN\_RXFnC[31] FnOM = 0.

If an Rx FIFO full condition is reached (MCAN\_RXFnS[21-16] FnPI = MCAN\_RXFnS[13-8] FnGI), no further messages are written to the corresponding Rx FIFO until at least one message has been read out and the Rx FIFO Get Index has been incremented. An Rx FIFO full condition is signalled by the MCAN\_RXFnS[24] FnF = 1 and interrupt flag MCAN\_IR[2] RF0F/MCAN\_IR[6] RF1F is set.

In case a message is received while the corresponding Rx FIFO is full, this message is rejected and the message lost condition is signalled by MCAN\_RXFnS[25] RFnL = 1 and interrupt flag MCAN\_IR[3] RFnL/ MCAN\_IR[25] RFnL is set.

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

mcan-011

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.5.1.4.7.2.2 Rx FIFO Overwrite Mode

The Rx FIFO overwrite mode is configured by the MCAN\_RXFnC[31] FnOM = 1. When an Rx FIFO full condition is reached (MCAN\_RXFnS[21-16] FnPI = MCAN\_RXFnS[13-8] FnGI) signalled by MCAN\_RXFnS[24] FnF = 1, the next accepted message for the FIFO will overwrite the oldest FIFO message. Put index/Get index are both incremented by one.

In overwrite mode if an Rx FIFO full condition is signalled, reading of the Rx FIFO elements should start at least at get index + 1. The reason for that is, that it might happen, that a received message is written to the Message RAM (Put index) while the Host CPU is reading from the Message RAM (Get index). In this case inconsistent data may be read from the respective Rx FIFO element. The problem is solved by adding an offset to the Get index when reading from the Rx FIFO. The offset depends on how fast the Host CPU accesses the Rx FIFO. Figure 12-290 shows an offset of two with respect to the Get index when reading the Rx FIFO. In this case the two messages stored in element 1 and 2 are lost.

Figure 12-290. Rx FIFO Overflow Handling

<!-- image -->

After reading from the Rx FIFO, the number of the last element read has to be written to the Rx FIFO Acknowledge Index MCAN\_RXFnA[5-0] FnAI. This increments the get index to that element number. In case the Put index has not been incremented to this Rx FIFO element, the Rx FIFO full condition is reset (MCAN\_RXFnS[24] FnF = 0).

## 12.5.1.4.7.3 Dedicated Rx Buffers

The MCAN supports up to 64 dedicated Rx Buffers. The start address of the Rx Buffers section in the Message RAM is configured via MCAN\_RXBC[15-2] RBSA field. To store in an Rx Buffer a Standard or Extended Message ID Filter Element with SFEC/EFEC = 111 and SFID2/EFID2[10-9] = 00 has to be configured (see Section 12.5.1.4.10.5, Standard Message ID Filter Element and Section 12.5.1.4.10.6, Extended Message ID Filter Element ).

After a received message has been accepted by a filter element, the message is stored into the Rx Buffer in the Message RAM referenced by the filter element (the format is the same as for an Rx FIFO element). In addition the flag MCAN\_IR[19] DRX (Message stored in Dedicated Rx Buffer) is set.

Table 12-259 shows Example Filter Configuration for Rx Buffers.

Table 12-259. Example Filter Configuration for Rx Buffers

|   Filter Element | SFID1[10-0] EFID1[28-0]   |   SFID2[10-9] EFID2[10-9] | SFID2[5-0] EFID2[5-0]   |
|------------------|---------------------------|---------------------------|-------------------------|
|                0 | ID message 1              |                        00 | 00 0000                 |

<!-- image -->

## Table 12-259. Example Filter Configuration for Rx Buffers (continued)

|   Filter Element | SFID1[10-0] EFID1[28-0]   |   SFID2[10-9] EFID2[10-9] | SFID2[5-0] EFID2[5-0]   |
|------------------|---------------------------|---------------------------|-------------------------|
|                1 | ID message 2              |                        00 | 00 0001                 |
|                2 | ID message 3              |                        00 | 00 0010                 |

After the last word of a matching received message has been written to the Message RAM, the respective New Data flag in register MCAN\_NDAT1/MCAN\_NDAT2 is set. As long as the New Data flag is set, the respective Rx Buffer is locked against updates from received matching frames. The New Data flags have to be reset by the Host CPU by writing a 1 to the respective bit position.

While an Rx Buffer's New Data flag is set, a Message ID Filter Element referencing this specific Rx Buffer will not match, causing the acceptance filtering to continue. Following Message ID Filter Elements may cause the received message to be stored into another Rx Buffer, or into an Rx FIFO, or the message may be rejected, depending on filter configuration.

## 12.5.1.4.7.3.1 Rx Buffer Handling

Rx Buffer Handling include the following steps:

- Reset interrupt flag MCAN\_IR[19] DRX
- Read New Data registers
- Read messages from Message RAM
- Reset New Data flags of processed messages

## 12.5.1.4.7.4 Debug on CAN Support

Debug DMA is not supported feature. Debug messages can be traced through the RX FIFO (see Section 12.5.1.4.7.2).

## 12.5.1.4.8 Tx Handling

The Tx Handler is used to handle the Tx requests. It controls the transfer of transmit messages from the dedicated Tx Buffers, the Tx FIFO, and the Tx Queue to the CAN Core, the Tx Event FIFO, and the Put and Get Index operations. The MCAN module supports up to 32 Tx Buffers. These Tx Buffers can be configured as dedicated Tx Buffers, Tx FIFO, or Tx Queue and as combination of dedicated Tx Buffers/Tx FIFO or dedicated Tx Buffers/Tx Queue. For each Tx Buffer element Classical CAN or CAN FD transmission mode can be configured. Section 12.5.1.4.10.3 describes the Tx Buffer Element. Table 12-260 shows the possible configurations for message transmission.

Table 12-260. Possible Configurations for Message Transmission

| MCAN_CCCR         | MCAN_CCCR         | Tx Buffer Element   | Tx Buffer Element   | Frame Transmission                |
|-------------------|-------------------|---------------------|---------------------|-----------------------------------|
| MCAN_CCCR[9] BRSE | MCAN_CCCR[8] FDOE | FDF                 | BRS                 |                                   |
| ignored           | 0                 | ignored             | ignored             | Classic CAN                       |
| 0                 | 1                 | 0                   | ignored             | Classic CAN                       |
| 0                 | 1                 | 1                   | ignored             | CAN FD without bit rate switching |
| 1                 | 1                 | 0                   | ignored             | Classic CAN                       |
| 1                 | 1                 | 1                   | 0                   | CAN FD without bit rate switching |
| 1                 | 1                 | 1                   | 1                   | CAN FD with bit rate switching    |

When the Tx Buffer Request Pending MCAN\_TXBRP register is updated, or when a transmission has been started the Tx Handler starts scanning to check for the highest priority pending Tx request. The Tx Buffer with lowest Message ID has highest priority.

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Note

AUTOSAR requires at least three Tx Queue Buffers and support of transmit cancellation.

## 12.5.1.4.8.1 Transmit Pause

The transmit pause feature is intended for use in CAN networks where the CAN Message IDs are specific and cannot easily be changed. These Message IDs may have a higher priority than other defined Message IDs, while in a specific application their relative priority should be inverse. This allows for a case where one ECU sends a burst of CAN messages that cause another ECU's CAN messages to be delayed (paused).

The transmit pause feature is enabled by the MCAN\_CCCR[14] TXP bit. By default this bit is disabled (MCAN\_CCCR[14] TXP = 0). Each time after successfully transmitted message, a pause for two CAN bit times occurs before the start of the next transmission. This allows the other CAN nodes in the network to transmit messages even if their Message IDs have lower priority.

## 12.5.1.4.8.2 Dedicated Tx Buffers

Dedicated Tx Buffers are intended for message transmission under complete control of the Host CPU.

There are two options:

- Each dedicated Tx Buffer is configured with a specific Message ID.
- Two or more dedicated Tx Buffers are configured with the same Message ID. In this case the Tx Buffer with the lowest buffer number is transmitted first.

After the data section has been updated, a transmission is requested by an Add Request. This is done via the MCAN\_TXBAR[x]ARn bit (where x = 0 - 31). The requested messages arbitrate internally with messages from an optional Tx FIFO or Tx Queue and externally with messages on the CAN bus, and are sent out according to their Message ID.

Table 12-261 shows Tx Buffer/Tx FIFO/Tx Queue Element Size. A Dedicated Tx Buffer allocates Element Size 32-bit words in the Message RAM. The start address of a dedicated Tx Buffer in the Message RAM is calculated by adding transmit buffer index from 0 to 31 (MCAN\_TXFQS[20-16] TFQPI) × Element Size to the Tx Buffer Start Address MCAN\_TXBC[15-2] TBSA field.

Table 12-261. Tx Buffer/Tx FIFO/Tx Queue Element Size

|   MCAN_TXESC[2-0] TBDS |   Data Field [bytes] |   Element Size [RAM words] |
|------------------------|----------------------|----------------------------|
|                    000 |                    8 |                          4 |
|                    001 |                   12 |                          5 |
|                    010 |                   16 |                          6 |
|                    011 |                   20 |                          7 |
|                    100 |                   24 |                          8 |
|                    101 |                   32 |                         10 |
|                    110 |                   48 |                         14 |
|                    111 |                   64 |                         18 |

## 12.5.1.4.8.3 Tx FIFO

Tx FIFO mode is configured by setting bit MCAN\_TXBC[30] TFQM = 0. The stored in the Tx FIFO messages are transmitted starting with the message referenced by the Get Index MCAN\_TXFQS[12-8] TFGI field. After each transmission the Get Index is incremented until the Tx FIFO is empty. The Tx FIFO Free Level MCAN\_TXFQS[5-0] TFFL field indicates the number of the available free Tx FIFO elements. The Tx FIFO allows transmission of messages with the same Message ID from different Tx Buffers in the order these messages have been written to the Tx FIFO.

New transmit messages have to be written to the Tx FIFO starting with the Tx Buffer referenced by the Put Index MCAN\_TXFQS[20-16] TFQPI field. After each Add Request (MCAN\_TXBAR[x] ARn = 1) the Put Index is incemented to the next free Tx FIFO element. When the Put Index reaches the Get Index (MCAN\_TXFQS[20-16] TFQPI = MCAN\_TXFQS[12-8] TFGI), Tx FIFO Full condition is signalled by bit MCAN\_TXFQS[21] TFQF = 1. In this case no further messages should be written to the Tx FIFO until the next message has been transmitted and the Get Index has been incremented.

<!-- image -->

The number of requested Tx buffers should not exceed the number of free Tx Buffers as indicated by the Tx FIFO Free Level MCAN\_TXFQS[5-0] TFFL field.

In case a transmission request for the Tx Buffer referenced by the Get Index is cancelled, the Get Index is incremented to the next Tx Buffer with pending transmission request and the Tx FIFO Free Level MCAN\_TXFQS[5-0] TFFL field is recalculated. In case transmission cancellation is applied to any other Tx Buffer - the Get Index and the FIFO Free Level remain unchanged.

A Tx FIFO element allocates Element Size 32-bit words in the Message RAM (see Table 12-261). The start address of the next available (free) Tx FIFO Buffer is calculated by adding Tx FIFO/Queue Put Index MCAN\_TXFQS[20-16] TFQPI (from 0 to 31) × Element Size to the Tx Buffer Start Address MCAN\_TXBC[15-2] TBSA field.

## 12.5.1.4.8.4 Tx Queue

Tx Queue mode is configured by setting bit MCAN\_TXBC[30] TFQM = 1. The stored in the Tx Queue messages are transmitted starting with the highest priority message (lowest Message ID). In case two or more Queue Buffers are configured with the same Message ID, the Queue Buffer with the lowest buffer number is transmitted first.

New transmit messages have to be written to the Tx FIFO starting with the Tx Buffer referenced by the Put Index MCAN\_TXFQS[20-16] TFQPI field. Each Add Request cyclically increments the Put Index to the next free Tx Buffer. In case of Tx Queue Full condition (MCAN\_TXFQS[21] TFQF = 1), the Put Index is not valid and no further message should be written to the Tx Queue until at least one of the requested messages has been sent out or a pending transmission request has been cancelled.

The application may use the MCAN\_TXBRP register instead of the Put Index and may place messages to any Tx Buffer without pending transmission request.

A Tx Queue Buffer allocates Element Size 32-bit words in the Message RAM (see Table 12-261). The start address of the next available (free) Tx Queue Buffer is calculated by adding Tx FIFO/Queue Put Index MCAN\_TXFQS[20-16] TFQPI (from 0 to 31) × Element Size to the Tx Buffer Start Address MCAN\_TXBC[15-2] TBSA field.

## 12.5.1.4.8.5 Mixed Dedicated Tx Buffers/Tx FIFO

For this combination the Tx Buffers section in the Message RAM is separated in two parts:

- Dedicated Tx Buffers: the number of Dedicated Tx Buffers is configured by the MCAN\_TXBC[21-16] NDTB field
- Tx FIFO: the number of Tx Buffers assigned to the Tx FIFO is configured by the MCAN\_TXBC[29-24] TFQS field

If the MCAN\_TXBC[29-24] TFQS field is empty (zero) - only Dedicated Tx Buffers are used.

Tx prioritization:

- Scan Dedicated Tx Buffers and oldest pending Tx FIFO Buffer (referenced by the MCAN\_TXFQS[12-8] TFGI field)
- Buffer with lowest Message ID gets highest priority and is transmitted next

Figure 12-291 shows Mixed Dedicated Tx Buffers/Tx FIFO example.

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 12-291. Mixed Dedicated Tx Buffers/Tx FIFO (example)

<!-- image -->

## 12.5.1.4.8.6 Mixed Dedicated Tx Buffers/Tx Queue

For this combination the Tx Buffers section in the Message RAM is separated in two parts:

- Dedicated Tx Buffers: the number of Dedicated Tx Buffers is configured by the MCAN\_TXBC[21-16] NDTB field
- Tx Queue: the number of Tx Buffers assigned to the Tx Queue is configured by the MCAN\_TXBC[29-24] TFQS field

If MCAN\_TXBC[29-24] TFQS field is empty (zero) - only Dedicated Tx Buffers are used.

## Tx prioritization:

- Scan all Tx Buffers with activated transmission request
- Tx Buffer with lowest Message ID gets highest priority and is transmitted next

Figure 12-292 shows Mixed Dedicated Tx Buffers/Tx Queue example.

<!-- image -->

mcan-014

Figure 12-292. Mixed Dedicated Tx Buffers/Tx Queue (example)

## 12.5.1.4.8.7 Transmit Cancellation

This feature is especially intended for gateway and AUTOSAR based applications. The Host CPU can cancel a requested transmission from a dedicated Tx Buffer or a Tx Queue Buffer by setting bit MCAN\_TXBCR[n] CRn = 1 (where n = 0 - 31). The corresponding bit position n is equivalent to the number of the Tx Buffer.

Transmit cancellation is not intended for Tx FIFO operation.

Successful cancellation is signalled by setting the corresponding bit of the MCAN\_TXBCF register (MCAN\_TXBCF[n] CFn = 1).

If transmission from a Tx Buffer is already ongoing and a transmit cancellation is requested, the corresponding MCAN\_TXBRP[n] TRPn bit remains set as long as the transmission is in progress. If the transmission was successful, the corresponding MCAN\_TXBTO[n] TOn and MCAN\_TXBCF[n] CFn bits are set. If the transmission was not successful, only the corresponding bit MCAN\_TXBCF[n] CFn = 1.

## Note

If pending transmission is cancelled immediately before this transmission could have been started, a short time window occurs where no transmission is started even if another message is also pending in this node. This may enable another node to transmit a message which may have a lower priority than the second message in this node.

## 12.5.1.4.8.8 Tx Event Handling

To support Tx Event Handling the Message RAM has implemented a Tx Event FIFO section. Up to 32 Tx Event FIFO elements can be configured. Section 12.5.1.4.10.4 describes the Tx Event FIFO element. After message transmission on the CAN bus, Message ID and Timestamp are stored in a Tx Event FIFO element. To link a Tx Event to a Tx Event FIFO element, the Message Marker from the transmitted Tx Buffer is copied into the Tx Event FIFO element.

A Tx Event FIFO full condition is signalled by the MCAN\_IR[14] TEFF bit. In this case no further elements are written to the Tx Event FIFO until at least one element has been read out and the Tx Event FIFO Get Index has been incremented (MCAN\_TXEFS[12-8] EFGI). In case a Tx Event occurs while the Tx Event FIFO is full, this event is rejected and interrupt flag MCAN\_IR[15] TEFL bit is set.

The Tx Event FIFO watermark can be configured to avoid a Tx Event FIFO overflow. When the Tx Event FIFO fill level reaches the Tx Event FIFO watermark configured by the MCAN\_TXEFC[29-24] EFWM field, interrupt flag MCAN\_IR[13] TEFW is set. When reading from the Tx Event FIFO, two times the Tx Event FIFO Get Index MCAN\_TXEFS[12-8] EFGI field has to be added to the Tx Event FIFO start address MCAN\_TXEFC[15-2] EFSA field.

## 12.5.1.4.9 FIFO Acknowledge Handling

The Get Indices of the two Rx FIFOs (Rx FIFO 0 or Rx FIFO 1) and the Tx Event FIFO are controlled by writing to the corresponding FIFO Acknowledge Index (see MCAN\_RXF0A, MCAN\_RXF1A, and MCAN\_TXEFA). Writing to the FIFO Acknowledge Index will set the FIFO Get Index to the FIFO Acknowledge Index plus one and thereby updates the FIFO Fill Level.

## There are two use cases:

- A single element has been read from the FIFO: the Get Index value is written to the FIFO Acknowledge Index.
- A sequence of elements has been read from the FIFO: the Get Index value (Index of the last element read) is written to the FIFO Acknowledge Index at the end of that read sequence.

The Host CPU has free access to the Message RAM. The special care has to be taken when reading FIFO elements in an arbitrary order (Get Index not considered). This can be useful when reading a High Priority Message from one of the two Rx FIFOs. In this case the FIFO's Acknowledge Index should not be written because this would set the Get Index to a wrong position and also changes the FIFO's Fill Level. In this case some of the older FIFO elements would be lost.

## Note

The application has to ensure that a valid value is written to the FIFO Acknowledge Index. The MCAN module does not check for erroneous values.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.5.1.4.10 Message RAM

The MCAN module has implemented Message RAM. The main purpose of the Message RAM is to store:

- Receive Messages
- Transmit Messages
- Tx Event Elements
- Message ID Filter Elements

## 12.5.1.4.10.1 Message RAM Configuration

The MCAN module is configured to allocate 4352 words in the Message RAM. The Message RAM has a width of 32 bits.

The Message RAM is capable to include each of the sections listed in Figure 12-293. It is not necessary to configure each of the sections (a section in the Message RAM may be 0) and there is not restriction with respect to the sequence of the sections. For parity checking or ECC a respective number of bits has to be added to each word.

When the MCAN module addresses the Message RAM it addresses 32-bit words. The start addresses are configurable and they are 32-bit word addresses.

## The element size can be configured for:

- Rx FIFO 0 via the MCAN\_RXESC[2-0] F0DS field
- Rx FIFO 1 via the MCAN\_RXESC[6-4] F1DS field
- Rx Buffers via the MCAN\_RXESC[10-8] RBDS field
- Tx Buffers via the MCAN\_TXESC[2-0] TBDS field

## Start Address

Figure 12-293. Message RAM Configuration

<!-- image -->

The Host CPU configures the following information in the Message RAM:

- Start addresses of the memory sections
- Number of elements in each section
- The size of the elements in some sections

mcan-015

## Note

The MCAN module does not check for errors in the Message RAM configuration. The configuration of the start addresses of the different sections and the number of elements of each section has to be done carefully. This will prevent falsification or loss of data.

## 12.5.1.4.10.2 Rx Buffer and FIFO Element

Up to 64 Rx Buffers and two Rx FIFOs can be configured in the Message RAM. Each Rx FIFO section can be configured to store up to 64 received messages. The element size can be configured for storage of CAN FD messages with up to 64 bytes data field via the MCAN\_RXESC register.

Figure 12-294 shows Rx Buffer/Rx FIFO element structure.

| 31      | 24                  | 23 16            |              |              |
|---------|---------------------|------------------|--------------|--------------|
| R0 ESI  | RTR ID[28-0]        | RTR ID[28-0]     | RTR ID[28-0] | RTR ID[28-0] |
| R1 ANMF | RES FIDX[6-0]       | BRS FDF DLC[3-0] | RXTS[15-0]   | RXTS[15-0]   |
| R2      | DB3[7-0]            | DB2[7-0]         | DB1[7-0]     | DB0[7-0]     |
| R3      | DB7[7-0]            | DB6[7-0]         | DB5[7-0]     | DB4[7-0]     |
| ...     | ... ...             |                  | ...          | ...          |
| Rn      | DBm-1[7-0] DBm[7-0] |                  | DBm-2[7-0]   | DBm-3[7-0]   |

mcan-016

Figure 12-294. Rx Buffer/Rx FIFO Element Structure

Table 12-262 shows Rx Buffer/Rx FIFO element field descriptions.

Table 12-262. Rx Buffer/Rx FIFO Element Field Descriptions

| Word   | Bits   | Field Name   | Description                                                                                                                                                                                                                                                                                                                                                    |
|--------|--------|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|        | 31     | ESI          | Error State Indicator • 0h = Transmitting node is error active • 1h = Transmitting node is error passive                                                                                                                                                                                                                                                       |
|        | 30     | XTD          | Extended Identifier Signals to the Host CPU whether the received frame has a standard or extended identifier. • 0h = 11-bit standard identifier • 1h = 29-bit extended identifier                                                                                                                                                                              |
| R0     | 29     | RTR          | Remote Transmission Request Signals to the Host CPU whether the received frame is a data frame or a remote frame. • 0h = Received frame is a data frame • 1h = Received frame is a remote frame Note: There are no remote frames in CAN FD format. In case a CAN FD frame was received (FDF = 1), RTR bit reflects the state of the reserved r1 bit (RES[23]). |
|        | 28-0   | ID[28-0]     | Identifier Standard or extended identifier depending on XTD bit. A standard identifier is stored into ID[28-18].                                                                                                                                                                                                                                               |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

Table 12-262. Rx Buffer/Rx FIFO Element Field Descriptions (continued)

| Word   | Bits   | Field Name   | Description                                                                                                                                                                                                                                             |
|--------|--------|--------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|        | 31     | ANMF         | Accepted Non-matching Frame Acceptance of non-matching frames may be enabled via the MCAN_GFC[5-4] ANFS and MCAN_GFC[3-2] ANFE fields. • 0h = Received frame matching filter index FIDX field • 1h = Received frame did not match any Rx filter element |
|        | 30-24  | FIDX[6-0]    | Filter Index 0h-7Fh (0-127): Index of matching Rx acceptance filter element (invalid if ANMF = 1). Range is 0 to MCAN_SIDFC[23-16] LSS - 1 respectively MCAN_XIDFC[22-16] LSE - 1.                                                                      |
|        | 23-22  | RES          | Reserved                                                                                                                                                                                                                                                |
| R1     | 21     | FDF          | FD Format • 0h = Standard frame format • 1h = CAN FD frame format (new DLC-coding and CRC)                                                                                                                                                              |
|        | 20     | BRS          | Bit Rate Switch • 0h = Frame received without bit rate switching • 1h = Frame received with bit rate switching                                                                                                                                          |
|        | 19-16  | DLC[3-0]     | Data Length Code • 0h-8h (0-8) = CAN + CAN FD: received frame has 0-8 data bytes • 9h-Fh (9-15) = CAN: received frame has 8 data bytes • 9h-Fh (9-15) = CAN FD: received frame has 12/16/20/24/32/48/64 data bytes                                      |
|        | 15-0   | RXTS[15-0]   | Rx Timestamp Timestamp Counter value captured on start of frame reception. Resolution depending on configuration of the Timestamp Counter Prescaler MCAN_TSCC[19-16] TCP.                                                                               |
| R2     | 31-24  | DB3[7-0]     | Data Byte 3                                                                                                                                                                                                                                             |
| R2     | 23-16  | DB2[7-0]     | Data Byte 2                                                                                                                                                                                                                                             |
| R2     | 15-8   | DB1[7-0]     | Data Byte 1                                                                                                                                                                                                                                             |
| R2     | 7-0    | DB0[7-0]     | Data Byte 0                                                                                                                                                                                                                                             |
| R3     | 31-24  | DB7[7-0]     | Data Byte 7                                                                                                                                                                                                                                             |
| R3     | 23-16  | DB6[7-0]     | Data Byte 6                                                                                                                                                                                                                                             |
| R3     | 15-8   | DB5[7-0]     | Data Byte 5                                                                                                                                                                                                                                             |
| R3     | 7-0    | DB4[7-0]     | Data Byte 4                                                                                                                                                                                                                                             |
| ...    | ...    | ...          | ...                                                                                                                                                                                                                                                     |
| ...    | 31-24  | DBm[7-0]     | Data Byte m                                                                                                                                                                                                                                             |
| Rn     | 23-16  | DBm-1[7-0]   | Data Byte m-1                                                                                                                                                                                                                                           |
| Rn     | 15-8   | DBm-2[7-0]   | Data Byte m-2                                                                                                                                                                                                                                           |
| Rn     | 7-0    | DBm-3[7-0]   | Data Byte m-3                                                                                                                                                                                                                                           |

Note: Depending on the configuration of the element size (MCAN\_RXESC), between two and sixteen 32-bit words (Rn = 3-17) are used for storage of a CAN message's data field.

## 12.5.1.4.10.3 Tx Buffer Element

The Tx Buffers section can be configured to hold dedicated Tx Buffers as well as a Tx FIFO/Tx Queue. In case that the Tx Buffers section is shared by dedicated Tx buffers and a Tx FIFO/Tx Queue, the dedicated Tx Buffers start at the beginning of the Tx Buffers section followed by the buffers assigned to the Tx FIFO or Tx Queue. The Tx Handler makes difference between dedicated Tx Buffers and Tx FIFO/Tx Queue via the MCAN\_TXBC[29-24] TFQS and MCAN\_TXBC[21-16] NDTB fields. The element size can be configured for storage of CAN FD messages with up to 64 bytes data field via the MCAN\_TXESC register.

Figure 12-295 shows Tx Buffer element structure.

<!-- image -->

mcan-018

Figure 12-295. Tx Buffer Element Structure

Table 12-263 shows Tx Buffer element field descriptions.

## Table 12-263. Tx Buffer Element Field Descriptions

| Word   | Bits   | Field Name   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|--------|--------|--------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|        | 31     | ESI          | Error State Indicator • 0h = ESI bit in CAN FD format depends only on error passive flag • 1h = ESI bit in CAN FD format transmitted recessive Note: The ESI bit of the transmit buffer is or'ed with the error passive flag to decide the value of the ESI bit in the transmitted CAN FD frame. As required by the CAN FD protocol specification, an error active node may optionally transmit the ESI bit recessive, but an error passive node will always transmit the ESI bit recessive. |
| T0     | 30     | XTD          | Extended Identifier • 0h = 11-bit standard identifier • 1h = 29-bit extended identifier                                                                                                                                                                                                                                                                                                                                                                                                      |
|        | 29     | RTR          | Remote Transmission Request • 0h = Transmit data frame • 1h = Transmit remote frame Note: When RTR = 1, the MCAN module transmits a remote frame according to ISO11898-1:2015, even if the MCAN_CCCR[8] FDOE bit enables the transmission in CAN FD format.                                                                                                                                                                                                                                  |
|        | 28-0   | ID[28-0]     | Identifier Standard or extended identifier depending on XTD bit. A standard identifier has to be written to ID[28-18].                                                                                                                                                                                                                                                                                                                                                                       |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

Table 12-263. Tx Buffer Element Field Descriptions (continued)

| Word   | Bits   | Field Name   | Description                                                                                                                                                                                                                                                                                                      |
|--------|--------|--------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|        | 31-24  | MM[7-0]      | Message Marker Written by Host CPU during Tx Buffer configuration. Copied into Tx Event FIFO element for identification of Tx message status (see also MM[7-0] field in Table 12-264).                                                                                                                           |
|        | 23     | EFC          | Event FIFO Control • 0h = Don't store Tx events • 1h = Store Tx events                                                                                                                                                                                                                                           |
|        | 22     | RES          | Reserved                                                                                                                                                                                                                                                                                                         |
|        | 21     | FDF          | FD Format • 0h = Frame transmitted in Classic CAN format • 1h = Frame transmitted in CAN FD format                                                                                                                                                                                                               |
| T1     | 20     | BRS          | Bit Rate Switch • 0h = CAN FD frames transmitted without bit rate switching • 1h = CAN FD frames transmitted with bit rate switching Note: ESI, FDF, and BRS bits are only evaluated when CAN FD operation is enabled vie the MCAN_CCCR[8] FDOE bit. BRS bit is only evaluated when in addition the MCAN_CCCR[9] |
|        | 19-16  | DLC[3-0]     | Data Length Code • 0h-8h (0-8) = CAN + CAN FD: transmit frame has 0-8 data bytes • 9h-Fh (9-15) = CAN: transmit frame has 8 data bytes • 9h-Fh (9-15) = CAN FD: transmit frame has 12/16/20/24/32/48/64 data bytes                                                                                               |
|        | 15-0   | RES          | Reserved                                                                                                                                                                                                                                                                                                         |
| T2     | 31-24  | DB3[7-0]     | Data Byte 3                                                                                                                                                                                                                                                                                                      |
| T2     | 23-16  | DB2[7-0]     | Data Byte 2                                                                                                                                                                                                                                                                                                      |
| T2     | 15-8   | DB1[7-0]     | Data Byte 1                                                                                                                                                                                                                                                                                                      |
| T2     | 7-0    | DB0[7-0]     | Data Byte 0                                                                                                                                                                                                                                                                                                      |
| T3     | 31-24  | DB7[7-0]     | Data Byte 7                                                                                                                                                                                                                                                                                                      |
| T3     | 23-16  | DB6[7-0]     | Data Byte 6                                                                                                                                                                                                                                                                                                      |
| T3     | 15-8   | DB5[7-0]     | Data Byte 5                                                                                                                                                                                                                                                                                                      |
| T3     | 7-0    | DB4[7-0]     | Data Byte 4                                                                                                                                                                                                                                                                                                      |
| ...    | ...    | ...          | ...                                                                                                                                                                                                                                                                                                              |
| Tn     | 31-24  | DBm[7-0]     | Data Byte m                                                                                                                                                                                                                                                                                                      |
| Tn     | 23-16  | DBm-1[7-0]   | Data Byte m-1                                                                                                                                                                                                                                                                                                    |
| Tn     | 15-8   | DBm-2[7-0]   | Data Byte m-2                                                                                                                                                                                                                                                                                                    |
| Tn     | 7-0    | DBm-3[7-0]   | Data Byte m-3                                                                                                                                                                                                                                                                                                    |

Note: Depending on the configuration of the element size (MCAN\_TXESC), between two and sixteen 32-bit words (Tn = 3-17) are used for storage of a CAN message's data field.

## 12.5.1.4.10.4 Tx Event FIFO Element

Each element stores information about transmitted messages. By reading the Tx Event FIFO the Host CPU gets this information in the order the messages were transmitted. Status information about the Tx Event FIFO can be obtained from the MCAN\_TXEFS register.

Figure 12-296 shows Tx Event FIFO element structure.

<!-- image -->

mcan-018

Figure 12-296. Tx Event FIFO Element Structure

Table 12-264 shows Tx Event FIFO element field descriptions.

## Table 12-264. Tx Event FIFO Element Field Descriptions

| Word   | Bits   | Field Name   | Description                                                                                                            |
|--------|--------|--------------|------------------------------------------------------------------------------------------------------------------------|
|        | 31     | ESI          | Error State Indicator • 0h = Transmitting node is error active • 1h = Transmitting node is error passive               |
|        | 30     | XTD          | Extended Identifier • 0h = 11-bit standard identifier • 1h = 29-bit extended identifier                                |
| E0     | 29     | RTR          | Remote Transmission Request • 0h = Data frame transmitted • 1h = Remote frame transmitted                              |
|        | 28-0   | ID[28-0]     | Identifier Standard or extended identifier depending on XTD bit. A standard identifier has to be written to ID[28-18]. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

Table 12-264. Tx Event FIFO Element Field Descriptions (continued)

| Word   | Bits   | Field Name   | Description                                                                                                                                                                                                                    |
|--------|--------|--------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| E1     | 31-24  | MM[7-0]      | Message Marker Copied from Tx Buffer into Tx Event FIFO element for identification of Tx message status (see also MM[7-0] field in Table 12-263).                                                                              |
| E1     | 23-22  | ET[1-0]      | Event Type • 0h = Reserved • 1h = Tx event • 2h = Transmission in spite of cancellation (always set for transmissions in DAR mode) • 3h = Reserved                                                                             |
| E1     | 21     | FDF          | FD Format • 0h = Standard frame format • 1h = CAN FD frame format (new DLC-coding and CRC)                                                                                                                                     |
| E1     | 20     | BRS          | Bit Rate Switch • 0h = Frame transmitted without bit rate switching • 1h = Frame transmitted with bit rate switching                                                                                                           |
| E1     | 19-16  | DLC[3-0]     | Data Length Code • 0h-8h (0-8) = CAN + CAN FD: frame with 0-8 data bytes transmitted • 9h-Fh (9-15) = CAN: frame with 8 data bytes transmitted • 9h-Fh (9-15) = CAN FD: frame with 12/16/20/24/32/48/64 data bytes transmitted |
| E1     | 15-0   | TXTS[15-0]   | Tx Timestamp Timestamp Counter value captured on start of frame transmission. Resolution depending on configuration of the Timestamp Counter Prescaler MCAN_TSCC[19-16] TCP field.                                             |

## 12.5.1.4.10.5 Standard Message ID Filter Element

Up to 128 filter elements can be configured for 11-bit standard IDs. When accessing a Standard Message ID Filter element, its address is the Filter List Standard Start Address MCAN\_SIDFC[15-2] FLSSA field plus the index of the filter element (0-127).

Figure 12-297 shows Standard Message ID Filter element structure.

Figure 12-297. Standard Message ID Filter Element Structure

<!-- image -->

Table 12-265 shows Standard Message ID Filter element field descriptions.

<!-- image -->

## Table 12-265. Standard Message ID Filter Element Field Descriptions

| Word   | Bits                                                               | Field Name                                                         | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|--------|--------------------------------------------------------------------|--------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|        | 31-30                                                              | SFT[1-0]                                                           | Standard Filter Type • 0h = Range filter from SFID1 to SFID2 (SFID2 ≥ SFID1) • 1h = Dual ID filter for SFID1 or SFID2 • 2h = Classic filter: SFID1 = filter; SFID2 = mask • 3h = Filter element disabled Note: With SFT = 11 the filter element is disabled and the acceptance filtering continues (same behaviour as with SFEC = 000)                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|        | 29-27                                                              | SFEC[2-0]                                                          | Standard Filter Element Configuration All enabled filter elements are used for acceptance filtering of standard frames. Acceptance filtering stops at the first matching enabled filter element or when the end of the filter list is reached. If SFEC = 100, 101, or 110 a match sets interrupt flag MCAN_IR[8]HPM and, if enabled, an interrupt is generated. In this case the MCAN_HPMS register is updated with the status of the priority match. • 0h = Disable filter element • 1h = Store in Rx FIFO 0 if filter matches • 2h = Store in Rx FIFO 1 if filter matches • 3h = Reject ID if filter matches • 4h = Set priority if filter matches • 5h = Set priority and store in FIFO 0 if filter matches • 6h = Set priority and store in FIFO 1 if filter matches |
| S0     | 26-16                                                              | SFID1[10-0]                                                        | Standard Filter ID 1 When filtering for Rx Buffers this field defines the ID of a standard message to be stored. The received identifiers must match exactly, no masking mechanism is used.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|        | 15-11                                                              | RES                                                                | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|        |                                                                    | SFID2[10-0]                                                        | Standard Filter ID 2 This bit field has a different meaning depending on the configuration of SFEC: • 1) SFEC = 001 - 110 Second ID of standard ID filter element • 2) SFEC = 111 Filter for Rx Buffers                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|        | 10-0                                                               | SFID2[10-9]                                                        | This field is decides whether the received message is stored into an Rx Buffer or treated as message A, B, or C of the debug message sequence. • 0h = Store message into an Rx Buffer • 1h = Debug Message A • 2h = Debug Message B • 3h = Debug Message C Note: Debug feature is not supported.                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|        |                                                                    | SFID2[8-6]                                                         | This field is used to control the filter event pins at the Extension Interface. A one at the respective bit position enables generation of a pulse at the related filter event pin with the duration of one MCAN_ICKL period in case the filter matches. Note: Only three filter event pins are supported.                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| 1628   | SFID2[5-0] AM62x Processors Texas Instruments Families of Products | SFID2[5-0] AM62x Processors Texas Instruments Families of Products | This field defines the offset to the Rx Buffer Start Address MCAN_RXBC[15-2] RBSA field for storage of a matching message. SPRUIV7C - MAY 2022 - REVISED NOVEMBER 2025 Submit Document Feedback                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.5.1.4.10.6 Extended Message ID Filter Element

Up to 64 filter elements can be configured for 29-bit extended IDs. When accessing an Extended Message ID Filter element, its address is the Filter List Extended Start Address MCAN\_XIDFC[15-2] FLESA field plus two times the index of the filter element (0-63).

Figure 12-298 shows Extended Message ID Filter element structure.

|    | 31           | 24 23   | 16 15 8 7   | 0   |
|----|--------------|---------|-------------|-----|
| F0 | EFEC[2-0]    |         | EFID1[28-0] |     |
| F1 | EFT[1-0] RES |         | EFID2[28-0] |     |

mcan-020

Figure 12-298. Extended Message ID Filter Element Structure

Table 12-266 shows Extended Message ID Filter element field descriptions.

## Table 12-266. Extended Message ID Filter Element Field Descriptions

| Word   | Bits   | Field Name   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|--------|--------|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| F0     | 31-29  | EFEC[2-0]    | Extended Filter Element Configuration All enabled filter elements are used for acceptance filtering of extended frames. Acceptance filtering stops at the first matching enabled filter element or when the end of the filter list is reached. If EFEC = 100, 101, or 110 a match sets interrupt flag MCAN_IR[8]HPM and, if enabled, an interrupt is generated. In this case the MCAN_HPMS register is updated with the status of the priority match. • 0h = Disable filter element • 1h = Store in Rx FIFO 0 if filter matches • 2h = Store in Rx FIFO 1 if filter matches • 3h = Reject ID if filter matches • 4h = Set priority if filter matches • 5h = Set priority and store in FIFO 0 if filter matches • 6h = Set priority and store in FIFO 1 if filter matches • 7h = Store into Rx Buffer or as debug message, configuration of EFT[1-0] ignored |
| F0     | 28-0   | EFID1[28-0]  | Extended Filter ID 1 First ID of extended ID filter element. When filtering for Rx Buffers this field defines the ID of an extended message to be stored. The received identifiers must match exactly, only XIDAM masking mechanism (see Section 12.5.1.4.7.1.5, Extended Message ID Filtering ) is used.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |

<!-- image -->

## Table 12-266. Extended Message ID Filter Element Field Descriptions (continued)

| Word   | Bits   | Field Name   | Description                                                                                                                                                                                                                                                                                                |
|--------|--------|--------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|        | 31-30  | EFT[1-0]     | Extended Filter Type • 0h = Range filter from EFID1 to EFID2 (EFID2 ≥ EFID1) • 1h = Dual ID filter for EFID1 or EFID2 • 2h = Classic filter: EFID1 = filter, EFID2 = mask • 3h = Range filter from EFID1 to EFID2 (EFID2 ≥ EFID1), XIDAM mask not applied                                                  |
|        | 29     | RES          | Reserved                                                                                                                                                                                                                                                                                                   |
|        |        | EFID2[28-0]  | Extended Filter ID 2 This bit field has a different meaning depending on the configuration of EFEC: • 1) EFEC = 001 - 110 Second ID of extended ID filter element • 2) EFEC = 111 Filter for Rx Buffers                                                                                                    |
| F1     | 28-0   | EFID2[10-9]  | This field decides whether the received message is stored into an Rx Buffer or treated as message A, B, or C of the debug message sequence. • 0h = Store message into an Rx Buffer • 1h = Debug Message A • 2h = Debug Message B • 3h = Debug Message C Note: Debug feature is not supported.              |
|        |        | EFID2[8-6]   | This field is used to control the filter event pins at the Extension Interface. A one at the respective bit position enables generation of a pulse at the related filter event pin with the duration of one MCAN_ICKL period in case the filter matches. Note: Only three filter event pins are supported. |
|        |        | EFID2[5-0]   | This field defines the offset to the Rx Buffer Start Address MCAN_RXBC[15-2] RBSA field for storage of a matching message.                                                                                                                                                                                 |

## 12.5.2 Enhanced Capture (ECAP) Module

This section describes the Enhanced Capture (ECAP) module in the device.

## 12.5.2.1 ECAP Overview

The Enhanced Capture (ECAP) module can be used for:

- Sample rate measurements of audio inputs
- Speed measurements of rotating machinery (for example, toothed sprockets sensed via Hall sensors)
- Elapsed time measurements between position sensor pulses
- Period and duty cycle measurements of pulse train signals
- Decoding current or voltage amplitude derived from duty cycle encoded current/voltage sensors

Figure 12-299 shows the ECAP modules overview.

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

## A. i = 0 to number of instances - 1.

Figure 12-299. ECAP Overview

## 12.5.2.1.1 ECAP Features

The ECAP module includes the following features:

- 32-bit time base counter
- 4 × 32 bits event time-stamp capture registers (ECAP0\_CAP1 through ECAP0\_CAP4)
- 4-stage sequencer (Mod4 counter), synchronized to external events (ECAPx pin edges)
- Independent edge polarity (rising / falling edge) selection for all 4 sequenced time-stamp capture events
- Input capture signal pre-scaling (from 1 to 16)
- One-shot compare register (2 bits) to freeze captures after 1 to 4 time-stamp events
- Continuous mode capture of time-stamps in a four-deep circular buffer
- Interrupt capabilities on any of the 4 capture events
- Absolute time-stamp capture
- Difference (Delta) mode time-stamp capture
- All above resources dedicated to a single input pin
- When not used in capture mode, the ECAP module can be configured as a single channel PWM output

## 12.5.2.1.2 Unsupported Features

## OSPI Not Supported Features

See the Module Integration section for information about unsupported features

## Note

Some features may not be available. See Module Integration for more information.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.5.2.2 ECAP Environment 12.5.2.2.1 ECAP I/O Interface

This section describes the ECAP external connections (environment).

Figure 12-300 shows the ECAP interface signals.

<!-- image -->

## Note

i represents an ECAP instance. See the device datasheet for available domains and ECAP instances

## Figure 12-300. ECAP External Interface I/Os

Table 12-267 describes the ECAP I/O signals.

Table 12-267. ECAP I/O Signals

| Module Pin               | Device Level Signal    | I/O (1)   | Description                          | Module Pin Reset Value (2)   |
|--------------------------|------------------------|-----------|--------------------------------------|------------------------------|
|                          | ECAPi                  | (3)       |                                      |                              |
| ECAPi (3) _CAPIN_APWMOUT | ECAPi (3) _IN_APWM_OUT | I/O       | ECAPi (3) Capture input / PWM output | HiZ                          |

- (3) i represents an ECAP instance. See the device datasheet for available domains and ECAP instances

## Note

For more information about device level signals (pull-up/down resistors, buffer type, multiplexing and others), see tables Pin Attributes and Pin Multiplexing in the device-specific Datasheet.

## 12.5.2.3 Integration

See the Module Integration section for information about clocks, resets and hardware requests.

## 12.5.2.4 ECAP Functional Description

The ECAP module represents one complete capture channel, which has the following independent key resources:

- Dedicated input capture pin
- 32 events selection mapping capability to the input capture pin
- 32-bit time base counter
- 4 × 32-bit time-stamp capture registers (ECAP0\_CAP1 through ECAP0\_CAP4)
- 4-stage sequencer (Mod4 counter) that is synchronized to external events, ECAP pin rising/falling edges.
- Independent edge polarity (rising/falling edge) selection for all 4 events
- Input capture signal prescaling (from 2-62)
- One-shot compare register (2 bits) to freeze captures after 1 to 4 time-stamp events
- Control for continuous time-stamp captures using a 4-deep circular buffer (ECAP0\_CAP1 through ECAP0\_CAP4) scheme
- Interrupt capabilities on any of the 4 capture events

Multiple identical ECAP modules can be contained in a system as shown in Figure 12-301. For actual number of the ECAP modules integrated in the device, refer to ECAP Integration . The letter x within a signal or module name is used to indicate a generic ECAP instance on a device. For example, output interrupt request, ECAP1INT belongs to ECAP1, ECAP2INT belongs to ECAP2, and so forth.

Figure 12-301. Multiple ECAP Modules

<!-- image -->

## 12.5.2.4.1 Capture and APWM Operating Modes

The ECAP module resources can be used to implement a single-channel PWM generator (with 32-bit capabilities) when it is not being used for input captures. The counter operates in count-up mode, providing a time-base for asymmetrical pulse width modulation (PWM) waveforms. The ECAP0\_CAP1 and ECAP0\_CAP2 registers become the active period and compare registers, respectively, while the ECAP0\_CAP3 and ECAP0\_CAP4 registers become the period and capture shadow registers, respectively. Figure 12-302 is a high-level view of both the capture and auxiliary pulse-width modulator (APWM) modes of operation.

<!-- image -->

<!-- image -->

www.ti.com ecap-004

<!-- image -->

- A. A single pin is shared between CAP and APWM functions. In capture mode, it is an input. In APWM mode, it is an output.
- B. In APWM mode, writing any value to the ECAP0\_CAP1/ECAP0\_CAP2 active registers also writes the same value to the corresponding shadow registers (ECAP0\_CAP3/ECAP0\_CAP4). This emulates immediate mode. Writing to the shadow registers (ECAP0\_CAP3/ ECAP0\_CAP4) invokes the shadow mode.

Figure 12-302. Capture and APWM Modes of Operation

## 12.5.2.4.1.1 ECAP Capture Mode Description

Figure 12-303 shows the various components that implement the capture function.

Figure 12-303. Capture Function Diagram

<!-- image -->

## 12.5.2.4.1.1.1 ECAP Event Prescaler

An input capture signal (pulse train) can be prescaled by N = 2-62 (in multiples of 2) or can bypass the prescaler. This is useful when very high frequency signals are used as inputs. Figure 12-304 shows a functional diagram and Figure 12-305 shows the operation of the prescale function.

<!-- image -->

[www.ti.com](https://www.ti.com/)

ecap-005

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

- A. When a prescale value of 1 is chosen (ECAP0\_ECCTL[13-9] EVTFLTPS = 0b0000) the input capture signal by-passes the prescale logic completely.

## Figure 12-304. Event Prescale Control

Figure 12-305. Prescale Function Waveforms

<!-- image -->

## 12.5.2.4.1.1.2 ECAP Edge Polarity Select and Qualifier

- Four independent edge polarity (rising edge/falling edge) selection multiplexers are used, one for each capture event.
- Each edge (up to 4) is event qualified by the Mod4 sequencer.
- The edge event is gated to its respective CAP n register by the Mod4 counter. The CAP n register is loaded on the falling edge.

## 12.5.2.4.1.1.3 ECAP Continuous/One-Shot Control

- The Mod4 (2-bit) counter is incremented via edge qualified events CEVT1 through CEVT4 (see the ECAP0\_ECINT\_EN\_FLG register).
- The Mod4 counter continues counting (0-&gt;1-&gt;2-&gt;3-&gt;0) and wraps around unless stopped.
- A 2-bit stop register is used to compare the Mod4 counter output; when equal the Mod4 counter stops and inhibits further loads of the ECAP0\_CAP1 through ECAP0\_CAP4 registers. This occurs during one-shot operation.

The continuous/one-shot block (Figure 12-306) controls the start/stop and reset (zero) functions of the Mod4 counter via a mono-shot type of action that can be triggered by the stop-value comparator and re-armed via software control.

Once armed, the ECAP module waits for 1-4 (defined by stop-value) capture events before freezing both the Mod4 counter and contents of the ECAP0\_CAP1 through ECAP0\_CAP4 registers (time-stamps).

Re-arming prepares the ECAP module for another capture sequence. Also re-arming clears (to zero) the Mod4 counter and permits loading of the ECAP0\_CAP1 through ECAP0\_CAP4 registers again, providing the ECAP0\_ECCTL[8] CAPLDEN bit is set.

In continuous mode, the Mod4 counter continues to run (0-&gt;1-&gt;2-&gt;3-&gt;0), the one-shot action is ignored, and capture values continue to be written to the ECAP0\_CAP1 through ECAP0\_CAP4 registers in a circular buffer sequence.

<!-- image -->

Figure 12-306. ECAP Continuous/One-shot Block Diagram

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.5.2.4.1.1.4 ECAP 32-Bit Counter and Phase Control

This counter (Figure 12-307) provides the time-base for event captures, and is clocked via the system clock.

A phase register is provided to achieve synchronization with other counters, via a hardware and software forced sync. This is useful in APWM mode when a phase offset between modules is needed.

On any of the four event loads, an option to reset the 32-bit counter is given. This is useful for time difference capture. The 32-bit counter value is captured first, then it is reset to 0 by any of the LD1 through LD4 signals.

Figure 12-307. ECAP Counter and Synchronization Block Diagram

<!-- image -->

## 12.5.2.4.1.1.5 CAP1-CAP4 Registers

These 32-bit registers are fed by the 32-bit counter timer bus, CTR[0-31] and are loaded (capture a time-stamp) when their respective LD inputs are strobed.

Loading of the capture registers can be inhibited via the control ECAP0\_ECCTL[8] CAPLDEN bit. During oneshot operation, this bit is cleared (loading is inhibited) automatically when a stop condition occurs, StopValue = Mod4.

The ECAP0\_CAP1 and ECAP0\_CAP2 registers become the active period and compare registers, respectively, in APWM mode.

The ECAP0\_CAP3 and ECAP0\_CAP4 registers become the respective shadow registers (APRD and ACMP) for the ECAP0\_CAP1 and ECAP0\_CAP2 registers during APWM operation.

## 12.5.2.4.1.1.6 ECAP Interrupt Control

An interrupt can be generated on capture events CEVT1 through CEVT4, CNTOVF (see the ECAP0\_ECINT\_EN\_FLG[21] CNTOVF\_FLG bit) or APWM events (TSCNT = PRD, TSCNT = CMP). See Figure 12-308.

A counter overflow event (FFFF FFFFh-&gt;0000 0000h) is also provided as an interrupt source (CNTOVF).

The capture events are edge and sequencer qualified (that is, ordered in time) by the polarity select and Mod4 gating, respectively.

One of these events can be selected as the interrupt source (from the ECAP n module) going to the interrupt controller.

Seven interrupt events (CEVT1, CEVT2, CEVT3, CEVT4, CNTOVF, TSCNT = PRD, TSCNT = CMP) can be generated. The interrupt enable register (ECAP0\_ECINT\_EN\_FLG) is used to enable/disable individual interrupt event sources. The interrupt flag register (ECAP0\_ECINT\_EN\_FLG) indicates if any interrupt event has been latched and contains the global interrupt flag ECAP0\_ECINT\_EN\_FLG[16] INT\_FLG bit. An interrupt pulse is generated to the interrupt controller only if any of the interrupt events are enabled, the flag bit is 1h, and the INT\_FLG flag bit is 0h. The interrupt service routine must clear the global interrupt flag bit and the serviced event via the interrupt clear register (ECAP0\_ECINT\_CLR\_FRC) before any other interrupt pulses are generated. The interrupt force register (ECAP0\_ECINT\_CLR\_FRC) can force an interrupt event. This is useful for test purposes.

## 12.5.2.4.1.1.7 ECAP Shadow Load and Lockout Control

In capture mode, this logic inhibits (locks out) any shadow loading of the ECAP0\_CAP1 or ECAP0\_CAP2 registers from APRD and ACMP registers, respectively.

In APWM mode, shadow loading is active and two choices are permitted:

- Immediate - APRD or ACMP are transferred to the ECAP0\_CAP1 or ECAP0\_CAP2 register immediately upon writing a new value.
- On period equal, CTR[31-0] = PRD[31-0]

## Note

The CEVT1\_FLG, CEVT2\_FLG, CEVT3\_FLG, CEVT4\_FLG flags are only active in capture mode (ECAP0\_ECCTL[25] CAP\_APWM == 0h). The TSCNT = PRD, TSCNT = CMP flags are only valid in APWM mode (ECAP0\_ECCTL[25] CAP\_APWM == 1h). CNTOVF\_FLG flag is valid in both modes.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 12-308. Interrupts in ECAP Module

<!-- image -->

## 12.5.2.4.1.2 ECAP APWM Mode Operation

Main operating highlights of the APWM section:

- The time-stamp counter bus is made available for comparison via 2 digital (32-bit) comparators.
- When the ECAP0\_CAP1/ECAP0\_CAP2 registers are not used in capture mode, their contents can be used as Period and Compare values in APWM mode.
- Double buffering is achieved via the shadow registers - APRD and ACMP (ECAP0\_CAP3/ECAP0\_CAP4). The shadow register contents are transferred over to ECAP0\_CAP1/ECAP0\_CAP2 registers either immediately upon a write, or on a TSCNT = PRD trigger.
- In APWM mode, writing to the ECAP0\_CAP1/ECAP0\_CAP2 active registers will also write the same value to the corresponding shadow registers (ECAP0\_CAP3/ECAP0\_CAP4). This emulates immediate mode. Writing to the shadow registers (ECAP0\_CAP3/ECAP0\_CAP4) will invoke the shadow mode.
- During initialization, software must write the PRD and CMP values to the active registers. This automatically copies the initial values into the shadow values. For subsequent compare updates, during run-time, software should use only shadow registers.

Figure 12-309. PWM Waveform Details of ECAP APWM Mode Operation

<!-- image -->

The behavior of APWM active-high mode (APWMPOL == 0) is:

| CMP = 0x00000000, output low for duration of period (0% duty)   |
|-----------------------------------------------------------------|
| CMP = 0x00000001, output high 1 cycle                           |
| CMP = 0x00000002, output high 2 cycles                          |
| CMP = PERIOD, output high except for 1 cycle (<100% duty)       |
| CMP = PERIOD+1, output high for complete period (100% duty)     |
| CMP > PERIOD+1, output high for complete period                 |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## The behavior of APWM active-low mode (APWMPOL == 1) is:

| CMP = 0x00000000, output high for duration of period (0% duty)   |
|------------------------------------------------------------------|
| CMP = 0x00000001, output low 1 cycle                             |
| CMP = 0x00000002, output low 2 cycles                            |
| CMP = PERIOD, output low except for 1 cycle (<100% duty)         |
| CMP = PERIOD+1, output low for complete period (100% duty)       |
| CMP > PERIOD+1, output low for complete period                   |

## 12.5.2.4.2 Summary of ECAP Functional Registers

Table 12-268 shows the ECAP module control and status register set. All 32-bit registers are aligned on even address boundaries and are organized in little-endian mode.

## Note

In APWM mode, writing to the ECAP0\_CAP1/ECAP0\_CAP2 active registers also writes the same value to the corresponding shadow registers (ECAP0\_CAP3/ECAP0\_CAP4). This emulates immediate mode. Writing to the shadow registers (ECAP0\_CAP3/ECAP0\_CAP4) invokes the shadow mode.

## Table 12-268. ECAP Control and Status Functional Registers

| Offset   | Register Name       | Description                                  |   Size (×16) |
|----------|---------------------|----------------------------------------------|--------------|
| 0h       | ECAP0_TSCNT         | Time-Stamp Counter Register                  |            2 |
| 4h       | ECAP0_CNTPHS        | Counter Phase Offset Value Register          |            2 |
| 8h       | ECAP0_CAP1          | Capture 1 Register                           |            2 |
| Ch       | ECAP0_CAP2          | Capture 2 Register                           |            2 |
| 10h      | ECAP0_CAP3          | Capture 3 Register                           |            2 |
| 14h      | ECAP0_CAP4          | Capture 4 Register                           |            2 |
| 28h      | ECAP0_ECCTL         | Capture Control Register                     |            2 |
| 2Ch      | ECAP0_ECINT_EN_FLG  | Capture Interrupt Enable and Flag Register   |            2 |
| 30h      | ECAP0_ECINT_CLR_FRC | Capture Interrupt Clear and Forcing Register |            2 |
| 5Ch      | ECAP0_PID           | Revision ID Register                         |            2 |

## Note

For more information on the ECAP registers, see ECAP Registers.

## 12.5.2.5 ECAP Use Cases

The following sections will provide applications examples and code snippets to show how to configure and operate the ECAP module. For clarity and ease of use, below are useful #defines which will help in the understanding of the examples.

```
// ECCTL1 ( ECAP Control Reg 1) //========================== // CAPxPOL bits #defineEC_RISING      0x0 #defineEC_FALLING     0x1 // CTRRSTx bits #defineEC_ABS_MODE    0x0 #defineEC_DELTA_MODE      0x1 // PRESCALE bits #defineEC_BYPASS      0x0 #defineEC_DIV1        0x0 #defineEC_DIV2        0x1 #defineEC_DIV4        0x2 #defineEC_DIV6        0x3 #defineEC_DIV8        0x4 #defineEC_DIV10       0x5 // ECCTL2 ( ECAP Control Reg 2) //========================== // CONT/ONESHOT bit #defineEC_CONTINUOUS      0x0 #defineEC_ONESHOT     0x1 // STOPVALUE bit #defineEC_EVENT1      0x0 #defineEC_EVENT2      0x1 #defineEC_EVENT3      0x2 #defineEC_EVENT4      0x3 // RE-ARM bit #defineEC_ARM         0x1 // TSCTRSTOP bit #defineEC_FREEZE      0x0 #defineEC_RUN         0x1 // SYNCO_SEL bit #defineEC_SYNCIN      0x0 #defineEC_CTR_PRD     0x1 #defineEC_SYNCO_DIS       0x2 // CAP/APWM mode bit #defineEC_CAP_MODE    0x0 #defineEC_APWM_MODE       0x1 // APWMPOL bit #defineEC_ACTV_HI     0x0 #defineEC_ACTV_LO     0x1 // Generic #defineEC_DISABLE     0x0 #defineEC_ENABLE      0x1 #defineEC_FORCE       0x1
```

<!-- image -->

<!-- image -->

## 12.5.2.5.1 Absolute Time-Stamp Operation Rising Edge Trigger Example

Figure 12-310 shows an example of continuous capture operation (Mod4 counter wraps around). In this figure, TSCTR counts-up without resetting and capture events are qualified on the rising edge only, this gives period (and frequency) information.

On an event, the TSCTR contents (time-stamp) is first captured, then Mod4 counter is incremented to the next state. When the TSCTR reaches FFFF FFFFh (maximum value), it wraps around to 0000 0000h (not shown in Figure 12-310), if this occurs, the CNTOVF\_FLG (counter overflow) flag is set, and an interrupt (if enabled) occurs. Captured time-stamps are valid at the point indicated by the diagram, after the 4-th event, hence event CEVT4 can conveniently be used to trigger an interrupt and the CPU can read data from the CAP n registers.

Figure 12-310. Capture Sequence for Absolute Time-Stamp, Rising Edge Detect

<!-- image -->

<!-- image -->

Table 12-269. ECAP Initialization for CAP Mode Absolute Time, Rising Edge Trigger

| Register   | Bit         | Value         |
|------------|-------------|---------------|
| ECCTL1     | CAP1POL     | EC_RISING     |
| ECCTL1     | CAP2POL     | EC_RISING     |
| ECCTL1     | CAP3POL     | EC_RISING     |
| ECCTL1     | CAP4POL     | EC_RISING     |
| ECCTL1     | CTRRST1     | EC_ABS_MODE   |
| ECCTL1     | CTRRST2     | EC_ABS_MODE   |
| ECCTL1     | CTRRST3     | EC_ABS_MODE   |
| ECCTL1     | CTRRST4     | EC_ABS_MODE   |
| ECCTL1     | CAPLDEN     | EC_ENABLE     |
| ECCTL1     | PRESCALE    | EC_DIV1       |
| ECCTL2     | CAP_APWM    | EC_CAP_MODE   |
| ECCTL2     | CONT_ONESHT | EC_CONTINUOUS |
| ECCTL2     | SYNCO_SEL   | EC_SYNCO_DIS  |
| ECCTL2     | SYNCI_EN    | EC_DISABLE    |
| ECCTL2     | TSCTRSTOP   | EC_RUN        |

Example 12-1. Code Snippet for CAP Mode Absolute Time, Rising Edge Trigger

```
// Code snippet for CAP mode Absolute Time, Rising edge trigger // Run Time ( e.g. CEVT4 triggered ISR call) //========================================== TSt1 = ECAPxRegs.CAP1;// Fetch Time-Stamp captured at t1 TSt2 = ECAPxRegs.CAP2;// Fetch Time-Stamp captured at t2 TSt3 = ECAPxRegs.CAP3;// Fetch Time-Stamp captured at t3 TSt4 = ECAPxRegs.CAP4;// Fetch Time-Stamp captured at t4 Period1 = TSt2-TSt1;// Calculate 1st period Period2 = TSt3-TSt2;// Calculate 2nd period Period3 = TSt4-TSt3;// Calculate 3rd period
```

<!-- image -->

## 12.5.2.5.2 Absolute Time-Stamp Operation Rising and Falling Edge Trigger Example

In Figure 12-311 the ECAP operating mode is almost the same as in the previous section except capture events are qualified as either rising or falling edge, this now gives both period and duty cycle information: Period1 = t 3 -t 1 , Period2 = t 5 - t 3 , …etc. Duty Cycle1 (on-time %) = (t 2  - t 1 ) / Period1 x 100%, etc. Duty Cycle1 (off-time %) = (t 3 - t 2 ) / Period1 x 100%, etc.

<!-- image -->

ecap\_015

Figure 12-311. Capture Sequence for Absolute Time-Stamp, Rising and Falling Edge Detect

<!-- image -->

## Table 12-270. ECAP Initialization for CAP Mode Absolute Time, Rising and Falling Edge Trigger

| Register   | Bit         | Value         |
|------------|-------------|---------------|
| ECCTL1     | CAP1POL     | EC_RISING     |
| ECCTL1     | CAP2POL     | EC_FALLING    |
| ECCTL1     | CAP3POL     | EC_RISING     |
| ECCTL1     | CAP4POL     | EC_FALLING    |
| ECCTL1     | CTRRST1     | EC_ABS_MODE   |
| ECCTL1     | CTRRST2     | EC_ABS_MODE   |
| ECCTL1     | CTRRST3     | EC_ABS_MODE   |
| ECCTL1     | CTRRST4     | EC_ABS_MODE   |
| ECCTL1     | CAPLDEN     | EC_ENABLE     |
| ECCTL1     | PRESCALE    | EC_DIV1       |
| ECCTL2     | CAP_APWM    | EC_CAP_MODE   |
| ECCTL2     | CONT_ONESHT | EC_CONTINUOUS |
| ECCTL2     | SYNCO_SEL   | EC_SYNCO_DIS  |
| ECCTL2     | SYNCI_EN    | EC_DISABLE    |
| ECCTL2     | TSCTRSTOP   | EC_RUN        |

## Example 12-2. Code Snippet for CAP Mode Absolute Time, Rising and Falling Edge Trigger

```
// Code snippet for CAP mode Absolute Time, Rising & Falling edge triggers // Run Time ( e.g. CEVT4 triggered ISR call) //========================================== TSt1 = ECAPxRegs.CAP1;// Fetch Time-Stamp captured at t1 TSt2 = ECAPxRegs.CAP2;// Fetch Time-Stamp captured at t2 TSt3 = ECAPxRegs.CAP3;// Fetch Time-Stamp captured at t3 TSt4 = ECAPxRegs.CAP4;// Fetch Time-Stamp captured at t4 Period1 = TSt3-TSt1;// Calculate 1st period DutyOnTime1 = TSt2-TSt1;// Calculate On time DutyOffTime1 = TSt3-TSt2;// Calculate Off time
```

<!-- image -->

## 12.5.2.5.3 Time Difference (Delta) Operation Rising Edge Trigger Example

Figure 12-312 shows how the ECAP module can be used to collect Delta timing data from pulse train waveforms. Here Continuous Capture mode (TSCTR counts-up without resetting, and Mod4 counter wraps around) is used. In Delta-time mode, TSCTR is Reset back to Zero on every valid event. Here Capture events are qualified as Rising edge only. On an event, TSCTR contents (time-stamp) is captured first, and then TSCTR is reset to Zero. The Mod4 counter then increments to the next state. If TSCTR reaches FFFF FFFFh (maximum value), before the next event, it wraps around to 0000 0000h and continues, a CNTOVF\_FLG (counter overflow) Flag is set, and an Interrupt (if enabled) occurs. The advantage of Delta-time Mode is that the CAP n contents directly give timing data without the need for CPU calculations: Period1 = T 1 , Period2 = T 2,…etc. As shown in Figure 12-312, the CEVT1 event is a good trigger point to read the timing data, T 1 , T 2 , T 3 , T 4 are all valid here.

t

Figure 12-312. Capture Sequence for Delta Mode Time-Stamp, Rising Edge Detect

<!-- image -->

<!-- image -->

Table 12-271. ECAP Initialization for CAP Mode Delta Time, Rising Edge Trigger

| Register   | Bit         | Value         |
|------------|-------------|---------------|
| ECCTL1     | CAP1POL     | EC_RISING     |
| ECCTL1     | CAP2POL     | EC_RISING     |
| ECCTL1     | CAP3POL     | EC_RISING     |
| ECCTL1     | CAP4POL     | EC_RISING     |
| ECCTL1     | CTRRST1     | EC_DELTA_MODE |
| ECCTL1     | CTRRST2     | EC_DELTA_MODE |
| ECCTL1     | CTRRST3     | EC_DELTA_MODE |
| ECCTL1     | CTRRST4     | EC_DELTA_MODE |
| ECCTL1     | CAPLDEN     | EC_ENABLE     |
| ECCTL1     | PRESCALE    | EC_DIV1       |
| ECCTL2     | CAP_APWM    | EC_CAP_MODE   |
| ECCTL2     | CONT_ONESHT | EC_CONTINUOUS |
| ECCTL2     | SYNCO_SEL   | EC_SYNCO_DIS  |
| ECCTL2     | SYNCI_EN    | EC_DISABLE    |
| ECCTL2     | TSCTRSTOP   | EC_RUN        |

## Example 12-3. Code Snippet for CAP Mode Delta Time, Rising Edge Trigger

```
// Code snippet for CAP mode Delta Time, Rising edge trigger // Run Time ( e.g. CEVT1 triggered ISR call) //========================================== // Note: here Time-stamp directly represents the Period value. Period4 = ECAPxRegs.CAP1;// Fetch Time-Stamp captured at T1 Period1 = ECAPxRegs.CAP2;// Fetch Time-Stamp captured at T2 Period2 = ECAPxRegs.CAP3;// Fetch Time-Stamp captured at T3 Period3 = ECAPxRegs.CAP4;// Fetch Time-Stamp captured at T4
```

<!-- image -->

## 12.5.2.5.4 Time Difference (Delta) Operation Rising and Falling Edge Trigger Example

In Figure 12-313 the ECAP operating mode is almost the same as in previous section except Capture events are qualified as either Rising or Falling edge, this now gives both Period and Duty cycle information: Period1 = T 1  + T2, Period2 = T3 + T4 , …etc Duty Cycle1 (on-time %) = T1 / Period1 × 100%, etc Duty Cycle1 (off-time %) = T2 / Period1 × 100%, etc.

During initialization, you must write to the active registers for both period and compare. This will then automatically copy the init values into the shadow values. For subsequent compare updates, that is, during run-time, only the shadow registers must be used.

Figure 12-313. Capture Sequence for Delta Mode Time-Stamp, Rising and Falling Edge Detect

<!-- image -->

<!-- image -->

## Table 12-272. ECAP Initialization for CAP Mode Delta Time, Rising and Falling Edge Triggers

| Register   | Bit         | Value         |
|------------|-------------|---------------|
| ECCTL1     | CAP1POL     | EC_RISING     |
| ECCTL1     | CAP2POL     | EC_FALLING    |
| ECCTL1     | CAP3POL     | EC_RISING     |
| ECCTL1     | CAP4POL     | EC_FALLING    |
| ECCTL1     | CTRRST1     | EC_DELTA_MODE |
| ECCTL1     | CTRRST2     | EC_DELTA_MODE |
| ECCTL1     | CTRRST3     | EC_DELTA_MODE |
| ECCTL1     | CTRRST4     | EC_DELTA_MODE |
| ECCTL1     | CAPLDEN     | EC_ENABLE     |
| ECCTL1     | PRESCALE    | EC_DIV1       |
| ECCTL2     | CAP_APWM    | EC_CAP_MODE   |
| ECCTL2     | CONT_ONESHT | EC_CONTINUOUS |
| ECCTL2     | SYNCO_SEL   | EC_SYNCO_DIS  |
| ECCTL2     | SYNCI_EN    | EC_DISABLE    |
| ECCTL2     | TSCTRSTOP   | EC_RUN        |

## Example 12-4. Code Snippet for CAP Mode Delta Time, Rising and Falling Edge Triggers

```
// Code snippet for CAP mode Delta Time, Rising and Falling edge triggers // Run Time ( e.g. CEVT1 triggered ISR call) //========================================== // Note: here Time-stamp directly represents the Duty cycle values. DutyOnTime1 =  ECAPxRegs.CAP2;// Fetch Time-Stamp captured at T2 DutyOffTime1 = ECAPxRegs.CAP3;// Fetch Time-Stamp captured at T3 DutyOnTime2 =  ECAPxRegs.CAP4;// Fetch Time-Stamp captured at T4 DutyOffTime2 = ECAPxRegs.CAP1;// Fetch Time-Stamp captured at T1 Period1 = DutyOnTime1 + DutyOffTime1; Period2 = DutyOnTime2 + DutyOffTime2;
```

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.5.2.5.5 Application of the APWM Mode

## 12.5.2.5.5.1 Simple PWM Generation (Independent Channel/s) Example

In this example, the ECAP module is configured to operate as a PWM generator. Here a very simple single channel PWM waveform is generated from output pin APWM n . The PWM polarity is active high, which means that the compare value (CAP2 reg is now a compare register) represents the on-time (high level) of the period. Alternatively, if the APWMPOL bit is configured for active low, then the compare value represents the off-time.

Figure 12-314. PWM Waveform Details of APWM Mode Operation

<!-- image -->

## Table 12-273. ECAP Initialization for APWM Mode

<!-- image -->

| Register   | Bit       | Value        |
|------------|-----------|--------------|
| CAP1       | CAP1      | 0x1000       |
| CTRPHS     | CTRPHS    | 0x0          |
| ECCTL2     | CAP_APWM  | EC_APWM_MODE |
| ECCTL2     | APWMPOL   | EC_ACTV_HI   |
| ECCTL2     | SYNCI_EN  | EC_DISABLE   |
| ECCTL2     | SYNCO_SEL | EC_SYNCO_DIS |
| ECCTL2     | TSCTRSTOP | EC_RUN       |

## Example 12-5. Code Snippet for APWM Mode

```
// Code snippet for APWM mode Example 1 // Run Time (Instant 1, e.g. ISR call) //====================== ECAPxRegs.CAP2 = 0x300;      // Set Duty cycle i.e. compare value // Run Time (Instant 2, e.g. another ISR call) //====================== ECAPxRegs.CAP2 = 0x500;      // Set Duty cycle i.e. compare value
```

## 12.5.2.5.5.2 Multichannel PWM Generation with Synchronization Example

Figure 12-315 takes advantage of the synchronization feature between the ECAP modules. Here 4 independent PWM channels are required with different frequencies, but at integer multiples of each other to avoid "beat" frequencies. Hence one ECAP module is configured as the Controller and the remaining 3 are Targets all receiving their synch pulse (CTR = PRD) from the controller. Note the Controller is chosen to have the lower frequency (F1 = 1/20,000) requirement. Here Target2 Freq = 2 × F1, Target3 Freq = 4 × F1 and Target4 Freq = 5 × F1. Note here values are in decimal notation. Also, only the APWM1 output waveform is shown.

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 12-315. Multichannel PWM Example Using 4 ECAP Modules

<!-- image -->

<!-- image -->

## Table 12-274. ECAP1 Initialization for Multichannel PWM Generation with Synchronization

| Register   | Bit       | Value        |
|------------|-----------|--------------|
| CAP1       | CAP1      | 20000        |
| CTRPHS     | CTRPHS    | 0            |
| ECCTL2     | CAP_APWM  | EC_APWM_MODE |
| ECCTL2     | APWMPOL   | EC_ACTV_HI   |
| ECCTL2     | SYNCI_EN  | EC_DISABLE   |
| ECCTL2     | SYNCO_SEL | EC_CTR_PRD   |
| ECCTL2     | TSCTRSTOP | EC_RUN       |

## Table 12-275. ECAP2 Initialization for Multichannel PWM Generation with Synchronization

| Register   | Bit       | Value        |
|------------|-----------|--------------|
| CAP1       | CAP1      | 10000        |
| CTRPHS     | CTRPHS    | 0            |
| ECCTL2     | CAP_APWM  | EC_APWM_MODE |
| ECCTL2     | APWMPOL   | EC_ACTV_HI   |
| ECCTL2     | SYNCI_EN  | EC_ENABLE    |
| ECCTL2     | SYNCO_SEL | EC_SYNCI     |
| ECCTL2     | TSCTRSTOP | EC_RUN       |

## Table 12-276. ECAP3 Initialization for Multichannel PWM Generation with Synchronization

| Register   | Bit       | Value        |
|------------|-----------|--------------|
| CAP1       | CAP1      | 5000         |
| CTRPHS     | CTRPHS    | 0            |
| ECCTL2     | CAP_APWM  | EC_APWM_MODE |
| ECCTL2     | APWMPOL   | EC_ACTV_HI   |
| ECCTL2     | SYNCI_EN  | EC_ENABLE    |
| ECCTL2     | SYNCO_SEL | EC_SYNCI     |
| ECCTL2     | TSCTRSTOP | EC_RUN       |

## Table 12-277. ECAP4 Initialization for Multichannel PWM Generation with Synchronization

| Register   | Bit       | Value        |
|------------|-----------|--------------|
| CAP1       | CAP1      | 4000         |
| CTRPHS     | CTRPHS    | 0            |
| ECCTL2     | CAP_APWM  | EC_APWM_MODE |
| ECCTL2     | APWMPOL   | EC_ACTV_HI   |
| ECCTL2     | SYNCI_EN  | EC_ENABLE    |
| ECCTL2     | SYNCO_SEL | EC_SYNCO_DIS |
| ECCTL2     | TSCTRSTOP | EC_RUN       |

## Example 12-6. Code Snippet for Multichannel PWM Generation with Synchronization

```
// Code snippet for APWM mode Example 2 // Run Time (Note: Example execution of one run-time instant) //============================================================ ECAP1Regs.CAP2 = 7000;    // Set Duty cycle i.e., compare value = 7000 ECAP2Regs.CAP2 = 2000;    // Set Duty cycle i.e., compare value = 2000 ECAP3Regs.CAP2 = 550;     // Set Duty cycle i.e., compare value = 550 ECAP4Regs.CAP2 = 6500;    // Set Duty cycle i.e., compare value = 6500
```

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.5.2.5.5.3 Multichannel PWM Generation with Phase Control Example

In Figure 12-316, the Phase control feature of the APWM mode is used to control a 3 phase Interleaved DC/DC converter topology. This topology requires each phase to be off-set by 120° from each other. Hence if "Leg" 1 (controlled by APWM1) is the reference Leg (or phase), that is, 0°, then Leg 2 need 120° off-set and Leg 3 needs 240° off-set. The waveforms in Figure 12-316 show the timing relationship between each of the phases (Legs). Note ECAP1 module is the Controller and issues a SyncOut pulse to the targets (modules 2, 3) whenever TSCTR = Period value.

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

Figure 12-316. Multiphase (channel) Interleaved PWM Example Using 3 ECAP Modules

<!-- image -->

<!-- image -->

## Table 12-278. ECAP1 Initialization for Multichannel PWM Generation with Phase Control

| Register   | Bit       | Value        |
|------------|-----------|--------------|
| CAP1       | CAP1      | 1200         |
| CTRPHS     | CTRPHS    | 0            |
| ECCTL2     | CAP_APWM  | EC_APWM_MODE |
| ECCTL2     | APWMPOL   | EC_ACTV_HI   |
| ECCTL2     | SYNCI_EN  | EC_DISABLE   |
| ECCTL2     | SYNCO_SEL | EC_CTR_PRD   |
| ECCTL2     | TSCTRSTOP | EC_RUN       |

## Table 12-279. ECAP2 Initialization for Multichannel PWM Generation with Phase Control

| Register   | Bit       | Value        |
|------------|-----------|--------------|
| CAP1       | CAP1      | 1200         |
| CTRPHS     | CTRPHS    | 800          |
| ECCTL2     | CAP_APWM  | EC_APWM_MODE |
| ECCTL2     | APWMPOL   | EC_ACTV_HI   |
| ECCTL2     | SYNCI_EN  | EC_ENABLE    |
| ECCTL2     | SYNCO_SEL | EC_SYNCI     |
| ECCTL2     | TSCTRSTOP | EC_RUN       |

## Table 12-280. ECAP3 Initialization for Multichannel PWM Generation with Phase Control

| Register   | Bit       | Value        |
|------------|-----------|--------------|
| CAP1       | CAP1      | 1200         |
| CTRPHS     | CTRPHS    | 400          |
| ECCTL2     | CAP_APWM  | EC_APWM_MODE |
| ECCTL2     | APWMPOL   | EC_ACTV_HI   |
| ECCTL2     | SYNCI_EN  | EC_ENABLE    |
| ECCTL2     | SYNCO_SEL | EC_SYNCO_DIS |
| ECCTL2     | TSCTRSTOP | EC_RUN       |

Example 12-7. Code Snippet for Multichannel PWM Generation with Phase Control

```
// Code snippet for APWM mode Example 3 // Run Time (Note: Example execution of one run-time instant) //============================================================ // All phases are set to the same duty cycle ECAP1Regs.CAP2 = 700;     // Set Duty cycle i.e. compare value = 700 ECAP2Regs.CAP2 = 700;     // Set Duty cycle i.e. compare value = 700 ECAP3Regs.CAP2 = 700;     // Set Duty cycle i.e. compare value = 700
```

## 12.5.3 Enhanced Pulse Width Modulation (EPWM) Module

This chapter describes the Enhanced Pulse Width Modulation (EPWM) module in the device.

## 12.5.3.1 EPWM Overview

An effective PWM peripheral must be able to generate complex pulse width waveforms with minimal CPU overhead or intervention. It needs to be highly programmable and very flexible while being easy to understand and use. The EPWM unit described here addresses these requirements by allocating all needed timing and control resources on a per PWM channel basis. Cross-coupling or sharing of resources has been avoided; instead, the EPWM is built up from smaller single-channel modules with separate resources and that can operate together as required to form a system. This modular approach results in an orthogonal architecture and provides a more transparent view of the peripheral structure, helping users to understand its operation quickly.

<!-- image -->

In the further description, the letter x within a signal or module name is used to indicate a generic EPWM instance on a device. For example, output signals EPWMxA and EPWMxB refer to the output signals from the EPWMx instance. Thus, EPWM1A and EPWM1B belong to EPWM1, EPWM2A and EPWM2B belong to EPWM2, and so forth.

The EPWM module represents one complete PWM channel composed of two PWM outputs: EPWMxA and EPWMxB.

As also described in Daisy-Chain Connectivity between EPWM Modules , the EPWM modules are chained together via a clock synchronization scheme that allows them to operate as a single system when required. Additionally, this synchronization scheme can be extended to the Enhanced Capture (ECAP) peripheral module. The EPWM modules can also operate stand-alone.

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Figure 12-317 shows the EPWM module overview.

<!-- image -->

## A. x = 0 to number of instances

## 12.5.3.1.1 EPWM Features

Each EPWM module supports the following features:

- Dedicated 16-bit time-base counter with period and frequency control
- Two PWM outputs (EPWMxA and EPWMxB) that can be used in the following configurations:
- -Two independent PWM outputs with single-edge operation
- -Two independent PWM outputs with dual-edge symmetric operation
- -One independent PWM output with dual-edge asymmetric operation
- Asynchronous override control of PWM signals through software
- Programmable phase-control support for lag or lead operation relative to other EPWM modules
- Hardware-locked (synchronized) phase relationship on a cycle-by-cycle basis
- Dead-band generation with independent rising and falling edge delay control
- Programmable trip zone allocation of both cycle-by-cycle trip and one-shot trip on fault conditions
- A trip condition can force either high, low, or high-impedance state logic levels at PWM outputs
- Allows events to trigger both CPU interrupts and ADC start of conversions
- Programmable event prescaling minimizes CPU overhead on interrupts
- PWM chopping by a high-frequency carrier signal, useful for pulse transformer gate drives

## 12.5.3.1.2 Unsupported Features

## OSPI Not Supported Features

See the Module Integration section for information about unsupported features

## Note

Some features may not be available. See Module Integration for more information.

## 12.5.3.1.3 Multiple EPWM Module Details

Figure 12-317. EPWM Overview

Each EPWM module is connected to the input/output signals shown in Figure 12-318.

The order in which the EPWM modules are connected may differ from what is shown in Figure 12-318. See Daisy-Chain Connectivity between EPWM Modules for the actual synchronization scheme implemented in the device. Each EPWM module consists of seven submodules and is connected within a system via the signals shown in Figure 12-319.

<!-- image -->

epwm-001

- A. x = 0 to number of instances

Figure 12-318. Multiple EPWM Modules

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

<!-- image -->

## A. x = 0 to number of instances

Figure 12-319. Submodules and Signal Connections for an EPWM Module

Figure 12-320 shows more internal details of a single EPWM module.

The main signals used by the EPWM module are:

- PWM output signals (EPWMxA and EPWMxB)

The PWM output signals are available external to the device through the GPIO peripheral.

- Trip-zone signals ( TZ0 to TZ5)

These input signals alert the EPWM module of an external fault condition. Each module on a device can be configured to either use or ignore any of the trip-zone signals. The trip-zone signal can be configured as an asynchronous input through the GPIO peripheral.

- Time-base synchronization input (EPWMxSYNCI) and output (EPWMxSYNCO) signals
- The synchronization signals daisy chain the EPWM modules together. Each module can be configured to either use or ignore its synchronization input. For more information see Daisy-Chain Connectivity between EPWM Modules .
- ADC start-of-conversion signals (EPWMxSOCA and EPWMxSOCB)

Each EPWM module has two ADC start of conversion signals (one for each sequencer). Any EPWM module can trigger a start of conversion for either sequencer. Which event triggers the start of conversion is configured in the Event-Trigger submodule of the EPWM module.

- Peripheral Bus

The peripheral bus is 32-bits wide and allows both 16-bit and 32-bit writes to the EPWM registers.

<!-- image -->

Figure 12-320 also shows the key internal submodule interconnect signals. Each submodule is described in EPWM Functional Description .

Figure 12-320. EPWM Submodule Interconnect Signals

<!-- image -->

epwm-003

<!-- image -->

## 12.5.3.2 EPWM Environment

The EPWMx (where x = 0 to number of instances) module is hereinafter referred to as EPWM module.

This section describes the EPWM external connections (environment).

Figure 12-321 shows the EPWM I/O interface signals.

<!-- image -->

Figure 12-321. EPWM I/O Interface Signals

- A. i represents a valid instance of EPWM in a domain. See the device datasheet for specifics.
- B. Pin only available on specific instances. See the device datasheet for specifics.

Table 12-281 describes the EPWM I/O signals.

## Table 12-281. EPWM I/O Signals

| Module Pin                | Device Level Signal      | I/O (1)                  | Description                       | Module Pin Reset Value (2)   |
|---------------------------|--------------------------|--------------------------|-----------------------------------|------------------------------|
| EPWMi (3)                 | EPWMi (3)                | EPWMi (3)                | EPWMi (3)                         | EPWMi (3)                    |
| EPWMi (3) A               | EHRPWMi (3) _A           | O                        | EPWMi (3) output A                | 0x0                          |
| EPWMi (3) B               | EHRPWMi (3) _B           | O                        | EPWMi (3) output B                | 0x0                          |
| EPWMi (3) SYNCI (4)       | EHRPWMi (3) _SYNCI       | I                        | EPWMi (3) Sync input              | HiZ                          |
| EPWMi (3) SYNCO (4)       | EHRPWMi (3) _SYNCO       | O                        | EPWMi (3) Sync output             | 0x0                          |
| EPWMi (3) _TRIP_TZ[0] (4) | EHRPWM_TZn_INi (3)       | I                        | EPWMi (3) TripZone input          | HiZ                          |
| EPWM Start of Conversion  | EPWM Start of Conversion | EPWM Start of Conversion | EPWM Start of Conversion          | EPWM Start of Conversion     |
| PWM_SOCA                  | EHRPWM_SOCA              | O                        | EPWM start of conversion output A | HiZ                          |
| PWM_SOCB                  | EHRPWM_SOCB              | O                        | EPWM start of conversion output B | HiZ                          |

- (4) Pin only available on specific instances. See the device datasheet for specifics.

## Note

For more information about device level signals (pull-up/down resistors, buffer type, multiplexing and others), see tables Pin Attributes and Pin Multiplexing in the device-specific Datasheet.

## 12.5.3.3 Integration

See the Module Integration section for information about clocks, resets and hardware requests.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.5.3.4 EPWM Functional Description

Seven submodules are included in each EPWM peripheral. Each of these submodules performs specific tasks that can be configured by software.

## 12.5.3.4.1 EPWM Submodule Features

Table 12-282 lists the seven key submodules together with a list of their main configuration parameters.

## Table 12-282. Submodule Configuration Parameters

| Submodule             | Configuration Parameter or Option                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Time-base (TB)        | • Scale the time-base clock (TBCLK) relative to the system clock (FICLK). • Configure the PWM time-base counter (TBCNT) frequency or period. • Time-base counter mode selection: - count-up mode: used for asymmetric PWM - count-down mode: used for asymmetric PWM - count-up-and-down mode: used for symmetric PWM • Configure the time-base phase relative to another EPWM module. • Synchronize the time-base counter between modules through hardware or software. • Configure the direction (up or down) of the time-base counter after a synchronization event. • Configure how the time-base counter will behave when the device is halted by an emulator. • Specify the source for the synchronization output of the EPWM module: - Synchronization input signal - Time-base counter equal to zero - Time-base counter equal to counter-compare B (CMPB) |
| Counter-compare (CC)  | • Specify the PWM duty cycle for output EPWMxA and/or output EPWMxB • Specify the time at which switching events occur on the EPWMxA or EPWMxB output                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Action-qualifier (AQ) | • Specify the type of action taken when a time-base or counter-compare submodule event occurs: - No action taken - Output EPWMxA and/or EPWMxB switched high - Output EPWMxA and/or EPWMxB switched low - Output EPWMxA and/or EPWMxB toggled • Force the PWM output state through software control • Configure and control the PWM dead-band through software                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| Dead-band (DB)        | • Control of traditional complementary dead-band relationship between upper and lower switches • Specify the output rising-edge-delay value • Specify the output falling-edge delay value • Bypass the dead-band module entirely. In this case the PWM waveform is passed through without modification                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| PWM-chopper (PC)      | • Create a chopping (carrier) frequency • Pulse width of the first pulse in the chopped pulse train • Duty cycle of the second and subsequent pulses • Bypass the PWM-chopper module entirely. In this case the PWM waveform is passed through without                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

## Table 12-282. Submodule Configuration Parameters (continued)

<!-- image -->

| Submodule          | Configuration Parameter or Option                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Trip-zone (TZ)     | • Configure the EPWM module to react to one, all, or none of the trip-zone pins • Specify the tripping action taken when a fault occurs: - Force EPWMxA and/or EPWMxB high - Force EPWMxA and/or EPWMxB low - Force EPWMxA and/or EPWMxB to a high-impedance state - Configure EPWMxA and/or EPWMxB to ignore any trip condition • Configure how often the EPWM will react to the trip-zone pin: - One-shot - Cycle-by-cycle • Enable the trip-zone to initiate an interrupt • Bypass the trip-zone module entirely |
| Event-trigger (ET) | • Enable the EPWM events that will trigger an interrupt. • Specify the rate at which events cause triggers (every occurrence or every second or third occurrence) • Poll, set, or clear event flags                                                                                                                                                                                                                                                                                                                 |

Some examples on various EPWM module configurations are shown below. These examples use the constant definitions shown in Example 12-8.

## Constant Definitions Used in the EPWM Code Examples

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

<!-- image -->

| #define #define   | ET_2ND ET_3RD   | 0x2 0x3   |
|-------------------|-----------------|-----------|

## 12.5.3.4.2 EPWM Time-Base (TB) Submodule

This section describes the Time-Base (TB) submodule in the PWM module.

## 12.5.3.4.2.1 Overview

Each EPWM module has its own time-base submodule that determines all of the timing events. Built-in synchronization logic allows the time-base of multiple EPWM modules (EPWMx) to work together as a single system. Figure 12-322 illustrates the time-base module's place within the EPWM.

Figure 12-322. EPWM Time-Base Submodule

<!-- image -->

## 12.5.3.4.2.2 Controlling and Monitoring the EPWM Time-Base Submodule

Table 12-283 lists the registers used to control and monitor the time-base submodule.

Table 12-283. EPWM Time-Base Submodule Registers

| Acronym    | Register Description       | Address Offset   | Shadowed   |
|------------|----------------------------|------------------|------------|
| EPWM_TBCTL | Time-Base Control Register | 0h               | No         |
| EPWM_TBSTS | Time-Base Status Register  | 2h               | No         |
| EPWM_TBPHS | Time-Base Phase Register   | 6h               | No         |
| EPWM_TBCNT | Time-Base Counter Register | 8h               | No         |
| EPWM_TBPRD | Time-Base Period Register  | Ah               | Yes        |

Figure 12-323 shows the critical signals and registers of the time-base submodule. Table 12-284 provides descriptions of the key signals associated with the time-base submodule.

<!-- image -->

www.ti.com epwm-009

<!-- image -->

Figure 12-323. EPWM Time-Base Submodule Signals and Registers

Table 12-284. EPWM Time-Base Submodule Key Signals

| Signal     | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| EPWMxSYNCI | Time-base synchronization input. Input pulse used to synchronize the time-base counter with the counter of another EPWM module earlier in the synchronization chain. An EPWM peripheral can be configured to use or ignore this signal. For the first EPWM module (EPWM0) this signal comes from a device pin. For subsequent EPWM modules this signal is passed from another EPWM peripheral. For example, EPWM2SYNCI is generated by the EPWM1 peripheral and the EPWM3SYNCI is generated (optional through internal multiplexer) by EPWM2 or from a device pin. See Section |
| EPWMxSYNCO | Time-base synchronization output.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| PRD_eq     | Time-base counter equal to the specified period. This signal is generated whenever the counter value is equal to the active period register value. That is when TBCNT = TBPRD.                                                                                                                                                                                                                                                                                                                                                                                                 |
| CNT_zero   | Time-base counter equal to zero. This signal is generated whenever the counter value is zero. That is when TBCNT equals 0000h.                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| CMPB_eq    | Time-base counter equal to active counter-compare B register (TBCNT = CMPB). This event is generated by the counter-compare submodule and used by the synchronization out logic.                                                                                                                                                                                                                                                                                                                                                                                               |

<!-- image -->

## Table 12-284. EPWM Time-Base Submodule Key Signals (continued)

| Signal   | Description                                                                                                                                                                                                  |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| CNT_dir  | Time-base counter direction. Indicates the current direction of the EPWM's time-base counter. This signal is high when the counter is increasing and low when it is decreasing.                              |
| CNT_max  | Time-base counter equal max value (TBCNT = FFFFh). Generated event when the EPWM_TBCNT register value reaches its maximum value. This signal is only used only as a status bit.                              |
| TBCLK    | Time-base clock. This is a prescaled version of the system clock - FICLK and is used by all submodules within the EPWMn. This clock determines the rate at which time-base counter increments or decrements. |

## 12.5.3.4.2.3 Calculating PWM Period and Frequency

The frequency of PWM events is controlled by the time-base period register (EPWM\_TBPRD) and the mode of the time-base counter. Figure 12-324 shows the period (Tpwm) and frequency (Fpwm) relationships for the up-count, down-count, and up-down-count time-base counter modes when the period is set to 4 (EPWM\_TBPRD[15-0] TBPRD = 0x4). The time increment for each step is defined by the time-base clock (TBCLK) which is a prescaled version of the system clock (FICLK).

The time-base counter has three modes of operation selected by the time-base control register (EPWM\_TBCTL):

- Up-Down-Count Mode: In up-down-count mode, the time-base counter starts from zero and increments until the period (TBPRD) value is reached. When the period value is reached, the time-base counter then decrements until it reaches zero. At this point the counter repeats the pattern and begins to increment.
- Up-Count Mode: In this mode, the time-base counter starts from zero and increments until it reaches the value in the period register (TBPRD). When the period value is reached, the time-base counter resets to zero and begins to increment once again.
- Down-Count Mode: In down-count mode, the time-base counter starts from the period (TBPRD) value and decrements until it reaches zero. When it reaches zero, the time-base counter is reset back to the period value and it repeats this pattern.

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 12-324. EPWM Time-Base Frequency and Period

<!-- image -->

## 12.5.3.4.2.3.1 EPWM Time-Base Period Shadow Register

The time-base period register (EPWM\_TBPRD) has a shadow register. Shadowing allows the register update to be synchronized with the hardware. The following definitions are used to describe all shadow registers in the EPWM module:

- Active Register: The active register controls the hardware and is responsible for actions that the hardware causes or invokes.
- Shadow Register: The shadow register buffers or provides a temporary holding location for the active register. It has no direct effect on any control hardware. At a strategic point in time the shadow register's content is transferred to the active register. This prevents corruption or spurious operation due to the register being asynchronously modified by software.

The memory address of the shadow period register is the same as the active register. Which register is written to or read from is determined by the EPWM\_TBCTL[3] PRDLD bit. This bit enables and disables the EPWM\_TBPRD shadow register as follows:

- Time-Base Period Shadow Mode: The EPWM\_TBPRD shadow register is enabled when EPWM\_TBCTL[3] PRDLD = 0h. Reads from and writes to the EPWM\_TBPRD register memory address go to the shadow register. The shadow register contents are transferred to the active register (EPWM\_TBPRD (Active) ← EPWM\_TBPRD (shadow)) when the time-base counter register (EPWM\_TBCNT) equals zero (TBCNT = 0000h). By default the EPWM\_TBPRD shadow register is enabled.
- Time-Base Period Immediate Load Mode: If immediate load mode is selected (EPWM\_TBCTL[3] PRDLD = 1h), then a read from or a write to the TBPRD memory address goes directly to the active register.

## 12.5.3.4.2.3.2 EPWM Time-Base Counter Synchronization

A time-base synchronization scheme connects all of the EPWM modules on a device. Each EPWM module has a synchronization input (EPWMxSYNCI) and a synchronization output (EPWMxSYNCO). The input synchronization for the first instance (EPWM0) comes from an external pin. For the device EPWM environment sync pin details refer to the Section 12.5.3.2. The possible synchronization connections for the remaining EPWM modules is shown in Figure 12-325.

Figure 12-325. EPWM Time-Base Counter Synchronization Scheme 1

<!-- image -->

Each EPWM module can be configured to use or ignore the synchronization input. If the EPWM\_TBCTL[2] PHSEN bit is set, then the time-base counter (TBCNT) of the EPWM module (EPWM\_TBCNT register) will be automatically loaded with the phase register (EPWM\_TBPHS) contents when one of the following conditions occur:

- EPWMxSYNCI: Synchronization Input Pulse: The value of the phase register is loaded into the counter register when an input synchronization pulse is detected (EPWM\_TBPHS → EPWM\_TBCNT). This operation occurs on the next valid time-base clock (TBCLK) edge.
- Software Forced Synchronization Pulse: Writing a 1h to the EPWM\_TBCTL[6] SWFSYNC control bit invokes a software forced synchronization. This pulse is ORed with the synchronization input signal, and therefore has the same effect as a pulse on EPWMxSYNCI.

This feature enables the EPWM module to be automatically synchronized to the time base of another EPWM module. Lead or lag phase control can be added to the waveforms generated by different EPWM modules to synchronize them. In up-down-count mode, the EPWM\_TBCTL[13] PHSDIR bit configures the direction of the time-base counter immediately after a synchronization event. The new direction is independent of the direction prior to the synchronization event. The TBPHS bit is ignored in count-up or count-down modes. See Figure 12-326 through Figure 12-329 for examples.

Clearing the EPWM\_TBCTL[2] PHSEN bit configures the EPWM to ignore the synchronization input pulse. The synchronization pulse can still be allowed to flow-through to the EPWMxSYNCO and be used to synchronize other EPWM modules. In this way, a controller time-base (for example: EPWM1) and downstream modules (EPWM2-EPWMx) can be set and they may select to run in synchronization with the controller.

## 12.5.3.4.2.4 Phase Locking the Time-Base Clocks of Multiple EPWM Modules

As already described in the EPWM Modules Time-Base Clock Gating , TB\_CLKEN bit in the EPWMn\_CTRL (where n = 0 to number of instances on the device) register of the device CTRL\_MMR can be used to individually control or globally synchronize the time-base clocks of all enabled EPWM modules on a device.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

When all TB\_CLKEN bits are set to 0h, the time-base clocks of all EPWMx (where x = 0 to 8) modules are stopped (default). When all TB\_CLKEN bits are simultaneously set in software to 1h, all EPWMx modules time-base clocks are started with the rising edge of TBCLK aligned. For perfectly synchronized TBCLKs, the prescaler bits in the EPWM\_TBCTL register of each EPWM module must be set identically. The proper procedure for enabling the EPWM clocks is as follows:

1. Enable the EPWM module clocks.
2. Set TB\_CLKEN = 0. This will stop the time-base clock within any enabled EPWMx module.
3. Configure the prescaler values and desired EPWM modes per each involved EPWMx.
4. Simultaneously set TB\_CLKEN bits to 1h.

## 12.5.3.4.2.5 EPWM Time-Base Counter Modes and Timing Waveforms

The time-base counter operates in one of four modes:

- Up-count mode which is asymmetrical.
- Down-count mode which is asymmetrical.
- Up-down-count which is symmetrical.
- Frozen where the time-base counter is held constant at the current value.

To illustrate the operation of the first three modes, Figure 12-326 to Figure 12-329 show when events are generated and how the time-base responds to an EPWMxSYNCI signal.

Figure 12-326. EPWM Time-Base Up-Count Mode Waveforms

<!-- image -->

<!-- image -->

<!-- image -->

epwm-013

Figure 12-327. EPWM Time-Base Down-Count Mode Waveforms

<!-- image -->

epwm-014

Figure 12-328. EPWM Time-Base Up-Down-Count Waveforms, EPWM\_TBCTL[13] PHSDIR = 0 Count Down on Synchronization Event

<!-- image -->

Figure 12-329. EPWM Time-Base Up-Down Count Waveforms, EPWM\_TBCTL[13] PHSDIR = 1 Count Up on Synchronization Event

<!-- image -->

## 12.5.3.4.3 EPWM Counter-Compare (CC) Submodule

This section describes the Counter-Compare (CC) submodule in the PWM module.

## 12.5.3.4.3.1 Overview

Figure 12-330 illustrates the counter-compare submodule within the EPWM. Figure 12-331 shows the basic structure of the counter-compare submodule.

<!-- image -->

epwm-016

## CC module features:

- Generates events based on programmable time stamps using the EPWM\_CMPA and EPWM\_CMPB registers
- -CMPA\_eq (Time-base counter equals counter-compare A register (TBCNT = CMPA)).
- -CMPB\_eq (Time-base counter equals counter-compare B register (TBCNT = CMPB)).
- Controls the PWM duty cycle if the action-qualifier submodule is configured appropriately
- Shadows new compare values to prevent corruption or glitches during the active PWM cycle.

The counter-compare submodule takes as input the time-base counter value. This value is continuously compared to the counter-compare A (EPWM\_CMPA) and counter-compare B (EPWM\_CMPB) registers. When the time-base counter is equal to one of the compare registers, the counter-compare unit generates an appropriate event.

## 12.5.3.4.3.2 Controlling and Monitoring the EPWM Counter-Compare Submodule

Table 12-285 lists the registers used to control and monitor the counter-compare submodule. Table 12-286 lists the key signals associated with the counter-compare submodule.

Table 12-285. EPWM Counter-Compare Submodule Registers

| Acronym     | Register Description              | Address Offset   | Shadowed   |
|-------------|-----------------------------------|------------------|------------|
| EPWM_CMPCTL | Counter-Compare Control Register. | Eh               | No         |
| EPWM_CMPA   | Counter-Compare A Register        | 12h              | Yes        |
| EPWM_CMPB   | Counter-Compare B Register        | 14h              | Yes        |

Figure 12-330. EPWM Counter-Compare Submodule

<!-- image -->

www.ti.com www.ti.com epwm-017

<!-- image -->

<!-- image -->

Figure 12-331. EPWM Counter-Compare Submodule Signals and Registers

Table 12-286. EPWM Counter-Compare Submodule Key Signals

| Signal   | Description of Event                                                                                                         | Register Bitfields Compared   |
|----------|------------------------------------------------------------------------------------------------------------------------------|-------------------------------|
| CMPA_eq  | Time-base counter equal to the active counter-compare A value                                                                | TBCNT = CMPA                  |
| CMPB_eq  | Time-base counter equal to the active counter-compare B value                                                                | TBCNT = CMPB                  |
| PRD_eq   | Time-base counter equal to the active period. Used to load active counter-compare A and B registers from the shadow register | TBCNT = TBPRD                 |
| CNT_zero | Time-base counter equal to zero. Used to load active counter-compare A and B registers from the shadow register              | TBCNT = 0000h                 |

## 12.5.3.4.3.3 Operational Highlights for the EPWM Counter-Compare Submodule

The counter-compare submodule is responsible for generating two independent compare events based on two compare registers:

1. CMPA: Time-base counter equal to counter-compare A register (EPWM\_TBCNT = EPWM\_CMPA).
2. CMPB: Time-base counter equal to counter-compare B register (EPWM\_TBCNT = EPWM\_CMPB).

For up-count or down-count mode, each event occurs only once per cycle. For up-down-count mode each event occurs twice per cycle, if the compare value is between 0000h and TBPRD; and occurs once per cycle, if the compare value is equal to 0000h or equal to TBPRD. These events are fed into the action-qualifier submodule where they are qualified by the counter direction and converted into actions if enabled. Refer to Section 12.5.3.4.4 for more details.

The counter-compare EPWM\_CMPA and EPWM\_CMPB registers each have an associated shadow register. Shadowing provides a way to keep updates to the registers synchronized with the hardware. When shadowing is used, updates to the active registers only occurs at strategic points. This prevents corruption or spurious operation due to the register being asynchronously modified by software. The memory address of the active register and the shadow register is identical. Which register is written to or read from is determined by the EPWM\_CMPCTL[4] SHDWAMODE and EPWM\_CMPCTL[6] SHDWBMODE bits. These bits enable and disable the EPWM\_CMPA shadow register and EPWM\_CMPB shadow register respectively. The behavior of the two load modes is described below:

## · Shadow Load Mode:

The shadow mode for the EPWM\_CMPA register is enabled by clearing the EPWM\_CMPCTL[4] SHDWAMODE bit and the shadow register for EPWM\_CMPB register is enabled by clearing the EPWM\_CMPCTL[6] SHDWBMODE bit. Shadow mode is enabled by default for both EPWM\_CMPA and EPWM\_CMPB register.

If the shadow register is enabled then the content of the shadow register is transferred to the active register on one of the following events:

- -PRD\_eq: Time-base counter equal to the period (TBCNT = TBPRD).
- -CNT\_zero: Time-base counter equal to zero (TBCNT = 0000h)
- -Both PRD\_eq and CNT\_zero events occurrence

Which of these three events will drive the counter compare module is specified by the EPWM\_CMPCTL[1-0] LOADAMODE and EPWM\_CMPCTL[3-2] LOADBMODE register bit fields. Only the active register contents are used by the counter-compare submodule to generate events to be sent to the action-qualifier.

## · Immediate Load Mode:

If immediate load mode is selected (EPWM\_CMPCTL[4] SHDWAMODE = 1h or EPWM\_CMPCTL[6] SHDWBMODE = 1h), then a read from or a write to the register will go directly to the active register.

Figure 12-332 and Figure 12-333 show Compare A and B Dual Shadow registers.

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

Figure 12-332. Compare A Dual Shadow register

<!-- image -->

Figure 12-333. Compare B Dual Shadow register

<!-- image -->

## 12.5.3.4.3.4 EPWM Counter-Compare Submodule Timing Waveforms

As described in Section 12.5.3.4.2, the Time Base (TB) module can be configured to operate in 3 distinct count modes:

- Up-count mode: used to generate an asymmetrical PWM waveform.
- Down-count mode: used to generate an asymmetrical PWM waveform.
- Up-down-count mode: used to generate a symmetrical PWM waveform.

The timing diagrams in Figure 12-334 to Figure 12-337 show how CMPA and CMPB events are generated in each of the 3 count modes and how the EPWMxSYNCI signal interacts.

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

An EPWMxSYNCI external synchronization event can cause a discontinuity in the TBCNT count sequence. This can lead to a compare event being skipped. This skipping is considered normal operation and must be taken into account.

Figure 12-334. EPWM Counter-Compare Event Waveforms in Up-Count Mode

<!-- image -->

Figure 12-335. EPWM Counter-Compare Events in Down-Count Mode

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 12-336. EPWM Counter-Compare Events in Up-Down-Count Mode, EPWM\_TBCTL[13] PHSDIR = 0 Count Down on Synchronization Event

<!-- image -->

Figure 12-337. EPWM Counter-Compare Events in Up-Down-Count Mode, EPWM\_TBCTL[13] PHSDIR = 1 Count Up on Synchronization Event

<!-- image -->

## 12.5.3.4.4 EPWM Action-Qualifier (AQ) Submodule

This section describes the Action-Qualifier (AQ) submodule in the PWM module.

## 12.5.3.4.4.1 Overview

Figure 12-338 shows the action-qualifier (AQ) submodule in the EPWM system. This submodule has the most important role in waveform construction and PWM generation. It decides which events are converted into various action types, thereby producing the required switched waveforms at the EPWMxA and EPWMxB outputs.

Figure 12-338. EPWM Action-Qualifier Submodule

<!-- image -->

## AQ module features:

- Qualifying and generating actions (set, clear, toggle) based on the following events:
- -PRD\_eq: Time-base counter equal to the period (TBCNT = TBPRD)
- -CNT\_zero: Time-base counter equal to zero (TBCNT = 0000h)
- -CMPA\_eq: Time-base counter equal to the counter-compare A register (TBCNT = CMPA)
- -CMPB\_eq: Time-base counter equal to the counter-compare B register (TBCNT = CMPB)
- Managing priority when these events occur concurrently
- Providing independent control of events when the time-base counter is increasing and when it is decreasing

## 12.5.3.4.4.2 Controlling and Monitoring the EPWM Action-Qualifier Submodule

Table 12-287 lists the registers used to control and monitor the action-qualifier submodule.

Table 12-287. EPWM Action-Qualifier Submodule Registers

| Acronym      | Register Description                                    | Address Offset   | Shadowed   |
|--------------|---------------------------------------------------------|------------------|------------|
| EPWM_AQCTLA  | Action-Qualifier Control Register For Output A (EPWMxA) | 16h              | No         |
| EPWM_AQCTLB  | Action-Qualifier Control Register For Output B (EPWMxB) | 18h              | No         |
| EPWM_AQSFRC  | Action-Qualifier Software Force Register                | 1Ah              | No         |
| EPWM_AQCSFRC | Action-Qualifier Continuous Software Force              | 1Ch              | Yes        |

The action-qualifier submodule is based on event-driven logic. It can be thought of as a programmable cross switch with events at the input and actions at the output, all of which are software controlled via the set of registers as shown in Figure 12-339. The possible input events are summarized again in Table 12-288.

<!-- image -->

www.ti.com www.ti.com The software forced action is a useful asynchronous event. This control is handled by EPWM\_AQSFRC and EPWM\_AQCSFRC registers.

<!-- image -->

Figure 12-339. EPWM Action-Qualifier Submodule Inputs and Outputs

<!-- image -->

Table 12-288. EPWM Action-Qualifier Submodule Possible Input Events

| Signal                | Description                                      | Register Bitfield Compared   |
|-----------------------|--------------------------------------------------|------------------------------|
| PRD_eq                | Time-base counter equal to the period value      | TBCNT = TBPRD                |
| CNT_zero              | Time-base counter equal to zero                  | TBCNT = 0000h                |
| CMPA_eq               | Time-base counter equal to the counter-compare A | TBCNT = CMPA                 |
| CMPB_eq               | Time-base counter equal to the counter-compare B | TBCNT = CMPB                 |
| Software forced event | Asynchronous event initiated by software         |                              |

The action-qualifier submodule controls how the two outputs EPWMxA and EPWMxB behave when a particular event occurs. The event inputs to the action-qualifier submodule are further qualified by the counter direction (up or down). This allows for independent action on outputs on both the count-up and count-down phases.

The possible actions imposed on outputs EPWMxA and EPWMxB are:

- Set High: Set output EPWMxA or EPWMxB to a high level.
- Clear Low: Set output EPWMxA or EPWMxB to a low level.
- Toggle: If EPWMxA or EPWMxB is currently pulled high, then pull the output low. If EPWMxA or EPWMxB is currently pulled low, then pull the output high.
- Do Nothing: Keep outputs EPWMxA and EPWMxB at same level as currently set. Although the "Do Nothing" option prevents an event from causing an action on the EPWMxA and EPWMxB outputs, this event can still trigger interrupts. See the Event\_Trigger (ET) submodule description in Section 12.5.3.4.8 for details.

Actions are specified independently for either output (EPWMxA or EPWMxB). Any or all events can be configured to generate actions on a given output. All qualifier actions are configured via the control registers found at the end of this section.

For clarity, the drawings in this chapter use a set of symbolic actions. These symbols are summarized in Figure 12-340. Each symbol represents an action as a marker in time. Some actions are fixed in time (zero and period) while the CMPA and CMPB actions are moveable and their time positions are programmed via the counter-compare A and B registers, respectively. To turn off or disable an action, use the "Do Nothing option"; it is the default at reset.

<!-- image -->

<!-- image -->

epwm-024

Figure 12-340. Possible Action-Qualifier Actions for EPWMxA and EPWMxB Outputs

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.5.3.4.4.3 EPWM Action-Qualifier Event Priority

It is possible for the EPWM action qualifier to receive more than one event at the same time. In this case events are assigned a priority by the hardware. The general rule is: events occurring later in time have a higher priority and software forced events always have the highest priority. The event priority levels for up-down-count mode are shown in Table 12-289. A priority level 1 is the highest priority and level 7 is the lowest. The priority changes slightly depending on the direction of TBCNT.

Table 12-289. EPWM Action-Qualifier Event Priority for Up-Down-Count Mode

| Priority Level   | Event if TBCNT is Incrementing TBCNT = 0 up to TBCNT = TBPRD   | Event if TBCNT is Decrementing TBCNT = TBPRD down to TBCNT = 1   |
|------------------|----------------------------------------------------------------|------------------------------------------------------------------|
| 1 (Highest)      | Software forced event                                          | Software forced event                                            |
| 2                | Counter equals CMPB on up-count (CBU)                          | Counter equals CMPB on down-count (CBD)                          |
| 3                | Counter equals CMPA on up-count (CAU)                          | Counter equals CMPA on down-count (CAD)                          |
| 4                | Counter equals zero                                            | Counter equals period (TBPRD in EPWM_TBPRD active register)      |
| 5                | Counter equals CMPB on down-count (CBD) (1)                    | Counter equals CMPB on up-count (CBU) (1)                        |
| 6 (Lowest)       | Counter equals CMPA on down-count (CAD) (1)                    | Counter equals CMPA on up-count (CBU) (1)                        |

Table 12-290 shows the action-qualifier priority for up-count mode. In this case, the counter direction is always defined as up and thus down-count events will never be taken.

Table 12-290. EPWM Action-Qualifier Event Priority for Up-Count Mode

| Priority Level   | Event                                   |
|------------------|-----------------------------------------|
| 1 (Highest)      | Software forced event                   |
| 2                | Counter equal to period (TBPRD)         |
| 3                | Counter equal to CMPB on up-count (CBU) |
| 4                | Counter equal to CMPA on up-count (CAU) |
| 5 (Lowest)       | Counter equal to Zero                   |

Table 12-291 shows the action-qualifier priority for down-count mode. In this case, the counter direction is always defined as down and thus up-count events will never be taken.

Table 12-291. EPWM Action-Qualifier Event Priority for Down-Count Mode

| Priority Level   | Event                                     |
|------------------|-------------------------------------------|
| 1 (Highest)      | Software forced event                     |
| 2                | Counter equal to Zero                     |
| 3                | Counter equal to CMPB on down-count (CBD) |
| 4                | Counter equal to CMPA on down-count (CAD) |
| 5 (Lowest)       | Counter equal to period (TBPRD)           |

<!-- image -->

It is possible to set the compare value greater than the period. In this case the action will take place as shown in Table 12-292.

Table 12-292. Behavior if CMPA/CMPB is Greater than the Period

| Counter Mode       | Compare on Up-Count Event CAU/CBU                                                                                                                                                                  | Compare on Down-Count Event CAU/CBU                                                                                                                                                         |
|--------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Up-Count Mode      | If CMPA/CMPB ≤ TBPRD period, then the event occurs on a compare match (TBCNT = CMPA or CMPB). If CMPA/CMPB > TBPRD, then the event will not occur.                                                 | Never occurs.                                                                                                                                                                               |
| Down-Count Mode    | Never occurs.                                                                                                                                                                                      | If CMPA/CMPB < TBPRD, the event will occur on a compare match (TBCNT = CMPA or CMPB). If CMPA/CMPB ≥ TBPRD, the event will occur on a period match (TBCNT = TBPRD).                         |
| Up-Down-Count Mode | If CMPA/CMPB < TBPRD and the counter is incrementing, the event occurs on a compare match (TBCNT = CMPA or CMPB). If CMPA/CMPB is ≥ TBPRD, the event will occur on a period match (TBCNT = TBPRD). | If CMPA/CMPB < TBPRD and the counter is decrementing, the event occurs on a compare match (TBCNT = CMPA or CMPB). If CMPA/CMPB ≥ TBPRD, the event occurs on a period match (TBCNT = TBPRD). |

## 12.5.3.4.4.4 Waveforms for Common EPWM Configurations

## Note

The waveforms in this chapter show the EPWMs behavior for a static compare register value. In a running system, the active compare registers (EPWM\_CMPA and EPWM\_CMPB) are typically updated from their respective shadow registers once every period. The user specifies when the update will take place - either when the time-base counter reaches zero or when the time-base counter reaches period. There are some cases when the action based on the new value can be delayed by one period or the action based on the old value can take effect for an extra period. Some PWM configurations avoid this situation. These include, but are not limited to, the following:

## Use up-down-count mode to generate a symmetric PWM:

- If EPWM\_CMPA / EPWM\_CMPB is loaded on zero, then use EPWM\_CMPA / EPWM\_CMPB values greater than or equal to 1.
- If EPWM\_CMPA / EPWM\_CMPB is loaded on period, then use EPWM\_CMPA / EPWM\_CMPB values less than or equal to TBPRD - 1.

This means there will always be a pulse of at least one TBCLK cycle in a PWM period which, when very short, tend to be ignored by the system.

## Use up-down-count mode to generate an asymmetric PWM:

- To achieve 50-0% asymmetric PWM use the following configuration: Load EPWM\_CMPA / EPWM\_CMPB on period and use the period action to clear the PWM and a compare-up action to set the PWM. Modulate the compare value from 0 to TBPRD to achieve 50-0% PWM duty.

## When using up-count mode to generate an asymmetric PWM:

- To achieve 0-100% asymmetric PWM use the following configuration: Load EPWM\_CMPA / EPWM\_CMPB on TBPRD. Use the Zero action to set the PWM and a compare-up action to clear the PWM. Modulate the compare value from 0 to TBPRD+1 to achieve 0-100% PWM duty.

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 12-341 shows how a symmetric PWM waveform can be generated using the up-down-count mode of the TBCNT. In this mode 0-100% DC modulation is achieved by using equal compare matches on the up count and down count portions of the waveform. In the example shown, CMPA is used to make the comparison. When the counter is incrementing the CMPA match will pull the PWM output high. Likewise, when the counter is decrementing the compare match will pull the PWM signal low. When CMPA = 0, the PWM signal is low for the entire period giving the 0% duty waveform. When EPWM\_CMPA = EPWM\_TBPRD, the PWM signal is high achieving 100% duty.

When using this configuration in practice, if CMPA/CMPB is loaded on zero, then use CMPA/CMPB values greater than or equal to 1. If CMPA/CMPB is loaded on period, then use CMPA/CMPB values less than or equal to TBPRD - 1. This means there will always be a pulse of at least one TBCLK cycle in a PWM period which, when very short, tend to be ignored by the system.

Figure 12-341. EPWM Up-Down-Count Mode Symmetrical Waveform

<!-- image -->

<!-- image -->

The PWM waveforms in Figure 12-342 through Figure 12-347 show some common action-qualifier configurations. Some conventions used in the figures are as follows:

- TBPRD, CMPA, and CMPB refer to the value written in their respective registers (EPWM\_TBPRD, EPWM\_CMPA, and EPWM\_CMPB). The active register, not the shadow register, is used by the hardware.
- CMPx, refers to either CMPA or CMPB.
- EPWMxA and EPWMxB refer to the output signals from EPWMx
- Up-Down means Count-up-and-down mode, Up means up-count mode and Dwn means down-count mode
- Sym = Symmetric, Asym = Asymmetric

Table 12-293 and Table 12-294 contain initialization and runtime register configurations for the waveforms in Figure 12-342.

<!-- image -->

- A. PWM period = (TBPRD + 1) × TTBCLK
- B. Duty modulation for EPWMxA is set by CMPA, and is active high (that is, high time duty proportional to CMPA).
- C. Duty modulation for EPWMxB is set by CMPB and is active high (that is, high time duty proportional to CMPB).
- D. The "Do Nothing" actions ( X ) are shown for completeness, but will not be shown on subsequent diagrams.
- E. Actions at zero and period, although appearing to occur concurrently, are actually separated by one TBCLK period. TBCNT wraps from period to 0000h.

Figure 12-342. Up, Single Edge Asymmetric Waveform, With Independent Modulation on EPWMxA and EPWMxB - Active High

<!-- image -->

www.ti.com Table 12-295 and Table 12-296 contain initialization and runtime register configurations for the waveforms in Figure 12-343.

Table 12-293. EPWMx Initialization for Figure 12-342

| Register    | Bitfield   | Value           | Comments                     |
|-------------|------------|-----------------|------------------------------|
| EPWM_TBPRD  | TBPRD      | 600 (258h)      | Period = 601 TBCLK counts    |
| EPWM_TBPHS  | TBPHS      | 0               | Clear Phase Register to 0    |
| EPWM_TBCNT  | TBCNT      | 0               | Clear TB counter             |
| EPWM_TBCTL  | CTRMODE    | TB_UP           |                              |
|             | PHSEN      | TB_DISABLE      | Phase loading disabled       |
|             | PRDLD      | TB_SHADOW       |                              |
|             | SYNCOSEL   | TB_SYNC_DISABLE |                              |
|             | HSPCLKDIV  | TB_DIV1         | TBCLK = FICLK                |
|             | CLKDIV     | TB_DIV1         |                              |
| EPWM_CMPA   | CMPA       | 350 (15Eh)      | Compare A = 350 TBCLK counts |
| EPWM_CMPB   | CMPB       | 200 (C8h)       | Compare B = 200 TBCLK counts |
| EPWM_CMPCTL | SHDWAMODE  | CC_SHADOW       |                              |
|             | SHDWBMODE  | CC_SHADOW       |                              |
|             | LOADAMODE  | CC_CTR_ZERO     | Load on TBCNT = 0            |
|             | LOADBMODE  | CC_CTR_ZERO     | Load on TBCNT = 0            |
| EPWM_AQCTLA | ZRO        | AQ_SET          |                              |
|             | CAU        | AQ_CLEAR        |                              |
| EPWM_AQCTLB | ZRO        | AQ_SET          |                              |
|             | CBU        | AQ_CLEAR        |                              |

Table 12-294. EPWMx Run Time Changes for Figure 12-342

| Register   | Bitfield   | Value   | Comments                      |
|------------|------------|---------|-------------------------------|
| EPWM_CMPA  | CMPA       | Duty1A  | Adjust duty for output EPWM1A |
| EPWM_CMPB  | CMPB       | Duty1B  | Adjust duty for output EPWM1B |

<!-- image -->

<!-- image -->

- A. PWM period = (TBPRD + 1) × TTBCLK
- B. Duty modulation for EPWMxA is set by CMPA, and is active low (that is, the low time duty is proportional to CMPA).
- C. Duty modulation for EPWMxB is set by CMPB and is active low (that is, the low time duty is proportional to CMPB).
- D. The Do Nothing actions ( X ) are shown for completeness here, but will not be shown on subsequent diagrams.
- E. Actions at zero and period, although appearing to occur concurrently, are actually separated by one TBCLK period. TBCNT wraps from period to 0000h.

Figure 12-343. Up, Single Edge Asymmetric Waveform With Independent Modulation on EPWMxA and EPWMxB - Active Low

<!-- image -->

www.ti.com Table 12-297 and Table 12-298 contain initialization and runtime register configurations for the waveforms Figure 12-344. Use the code in Example 12-8 to define the headers.

Table 12-295. EPWMx Initialization for Figure 12-343

| Register    | Bitfield   | Value           | Comments                     |
|-------------|------------|-----------------|------------------------------|
| EPWM_TBPRD  | TBPRD      | 600 (258h)      | Period = 601 TBCLK counts    |
| EPWM_TBPHS  | TBPHS      | 0               | Clear Phase Register to 0    |
| EPWM_TBCNT  | TBCNT      | 0               | Clear TB counter             |
| EPWM_TBCTL  | CTRMODE    | TB_UP           |                              |
|             | PHSEN      | TB_DISABLE      | Phase loading disabled       |
|             | PRDLD      | TB_SHADOW       |                              |
|             | SYNCOSEL   | TB_SYNC_DISABLE |                              |
|             | HSPCLKDIV  | TB_DIV1         | TBCLK = FICLK                |
|             | CLKDIV     | TB_DIV1         |                              |
| EPWM_CMPA   | CMPA       | 350 (15Eh)      | Compare A = 350 TBCLK counts |
| EPWM_CMPB   | CMPB       | 200 (C8h)       | Compare B = 200 TBCLK counts |
| EPWM_CMPCTL | SHDWAMODE  | CC_SHADOW       |                              |
|             | SHDWBMODE  | CC_SHADOW       |                              |
|             | LOADAMODE  | CC_CTR_ZERO     | Load on TBCNT = 0            |
|             | LOADBMODE  | CC_CTR_ZERO     | Load on TBCNT = 0            |
| EPWM_AQCTLA | PRD        | AQ_CLEAR        |                              |
|             | CAU        | AQ_SET          |                              |
| EPWM_AQCTLB | PRD        | AQ_CLEAR        |                              |
|             | CBU        | AQ_SET          |                              |

Table 12-296. EPWMx Run Time Changes for Figure 12-343

| Register   | Bit   | Value   | Comments                      |
|------------|-------|---------|-------------------------------|
| EPWM_CMPA  | CMPA  | Duty1A  | Adjust duty for output EPWM1A |
| EPWM_CMPB  | CMPB  | Duty1B  | Adjust duty for output EPWM1B |

<!-- image -->

<!-- image -->

- A. PWM frequency = 1/( (TBPRD + 1) × TTBCLK )
- B. Pulse can be placed anywhere within the PWM cycle (0000h - TBPRD)
- C. High time duty proportional to (CMPB - CMPA)
- D. EPWMxB can be used to generate a 50% duty square wave with frequency = 1/2 × ((TBPRD + 1) × TBCLK)

Figure 12-344. Up-Count, Pulse Placement Asymmetric Waveform With Independent Modulation on EPWMxA

<!-- image -->

[www.ti.com](https://www.ti.com/)

Table 12-297. EPWMx Initialization for Figure 12-344

| Register    | Bitfield   | Value           | Comments                     |
|-------------|------------|-----------------|------------------------------|
| EPWM_TBPRD  | TBPRD      | 600 (258h)      | Period = 601 TBCLK counts    |
| EPWM_TBPHS  | TBPHS      | 0               | Clear Phase Register to 0    |
| EPWM_TBCNT  | TBCNT      | 0               | Clear TB counter             |
| EPWM_TBCTL  | CTRMODE    | TB_UP           |                              |
|             | PHSEN      | TB_DISABLE      | Phase loading disabled       |
|             | PRDLD      | TB_SHADOW       |                              |
|             | SYNCOSEL   | TB_SYNC_DISABLE |                              |
|             | HSPCLKDIV  | TB_DIV1         | TBCLK = FICLK                |
|             | CLKDIV     | TB_DIV1         |                              |
| EPWM_CMPA   | CMPA       | 200 (C8h)       | Compare A = 200 TBCLK counts |
| EPWM_CMPB   | CMPB       | 400 (190h)      | Compare B = 400 TBCLK counts |
| EPWM_CMPCTL | SHDWAMODE  | CC_SHADOW       |                              |
|             | SHDWBMODE  | CC_SHADOW       |                              |
|             | LOADAMODE  | CC_CTR_ZERO     | Load on TBCNT = 0            |
|             | LOADBMODE  | CC_CTR_ZERO     | Load on TBCNT = 0            |
| EPWM_AQCTLA | CAU        | AQ_SET          |                              |
|             | CBU        | AQ_CLEAR        |                              |
| EPWM_AQCTLB | ZRO        | AQ_TOGGLE       |                              |

## Table 12-298. EPWMx Run Time Changes for Figure 12-344

| Register   | Bitfield   | Value    | Comments                      |
|------------|------------|----------|-------------------------------|
| EPWM_CMPA  | CMPA       | EdgePosA | Adjust duty for output EPWM1A |
| EPWM_CMPB  | CMPB       | EdgePosB |                               |

<!-- image -->

Table 12-299 and Table 12-300 contain initialization and runtime register configurations for the waveforms in Figure 12-345. Use the code in Example 12-8 to define the headers.

<!-- image -->

- A. PWM period = 2 x TBPRD × TTBCLK
- B. Duty modulation for EPWMxA is set by CMPA, and is active low (that is, the low time duty is proportional to CMPA).
- C. Duty modulation for EPWMxB is set by CMPB and is active low (that is, the low time duty is proportional to CMPB).
- D. Outputs EPWMxA and EPWMxB can drive independent power switches.

Figure 12-345. Up-Down-Count, Dual Edge Symmetric Waveform, With Independent Modulation on EPWMxA and EPWMxB - Active Low

<!-- image -->

www.ti.com Table 12-301 and Table 12-302 contain initialization and runtime register configurations for the waveforms in Figure 12-346. Use the code in Example 12-8 to define the headers.

Table 12-299. EPWMx Initialization for Figure 12-345

| Register    | Bitfield   | Value           | Comments                     |
|-------------|------------|-----------------|------------------------------|
| EPWM_TBPRD  | TBPRD      | 600 (258h)      | Period = 601 TBCLK counts    |
| EPWM_TBPHS  | TBPHS      | 0               | Clear Phase Register to 0    |
| EPWM_TBCNT  | TBCNT      | 0               | Clear TB counter             |
| EPWM_TBCTL  | CTRMODE    | TB_UPDOWN       |                              |
|             | PHSEN      | TB_DISABLE      | Phase loading disabled       |
|             | PRDLD      | TB_SHADOW       |                              |
|             | SYNCOSEL   | TB_SYNC_DISABLE |                              |
|             | HSPCLKDIV  | TB_DIV1         | TBCLK = FICLK                |
|             | CLKDIV     | TB_DIV1         |                              |
| EPWM_CMPA   | CMPA       | 400 (190h)      | Compare A = 400 TBCLK counts |
| EPWM_CMPB   | CMPB       | 500 (1F4h)      | Compare B = 500 TBCLK counts |
| EPWM_CMPCTL | SHDWAMODE  | CC_SHADOW       |                              |
|             | SHDWBMODE  | CC_SHADOW       |                              |
|             | LOADAMODE  | CC_CTR_ZERO     | Load on TBCNT = 0            |
|             | LOADBMODE  | CC_CTR_ZERO     | Load on TBCNT = 0            |
| EPWM_AQCTLA | CAU        | AQ_SET          |                              |
|             | CAD        | AQ_CLEAR        |                              |
| EPWM_AQCTLB | CBU        | AQ_SET          |                              |
|             | CBD        | AQ_CLEAR        |                              |

Table 12-300. EPWMx Run Time Changes for Figure 12-345

| Register   | Bitfield   | Value   | Comments                      |
|------------|------------|---------|-------------------------------|
| EPWM_CMPA  | CMPA       | Duty1A  | Adjust duty for output EPWM1A |
| EPWM_CMPB  | CMPB       | Duty1B  | Adjust duty for output EPWM1B |

<!-- image -->

<!-- image -->

- A. PWM period = 2 × TBPRD × TTBCLK
- B. Duty modulation for EPWMxA is set by CMPA, and is active low, that is, low time duty proportional to CMPA.
- C. Duty modulation for EPWMxB is set by CMPB and is active high, that is, high time duty proportional to CMPB.
- D. Outputs EPWMx can drive upper/lower (complementary) power switches.
- E. Dead-band = CMPB - CMPA (fully programmable edge placement by software). Note the dead-band module is also available if the more classical edge delay method is required.

Figure 12-346. Up-Down-Count, Dual Edge Symmetric Waveform, With Independent Modulation on EPWMxA and EPWMxB - Complementary

<!-- image -->

www.ti.com Table 12-303 and Table 12-304 contain initialization and runtime register configurations for the waveforms in Figure 12-347. Use the code in Example 12-8 to define the headers.

Table 12-301. EPWMx Initialization for Figure 12-346

| Register    | Bitfield   | Value           | Comments                     |
|-------------|------------|-----------------|------------------------------|
| EPWM_TBPRD  | TBPRD      | 600 (258h)      | Period = 601 TBCLK counts    |
| EPWM_TBPHS  | TBPHS      | 0               | Clear Phase Register to 0    |
| EPWM_TBCNT  | TBCNT      | 0               | Clear TB counter             |
| EPWM_TBCTL  | CTRMODE    | TB_UPDOWN       |                              |
|             | PHSEN      | TB_DISABLE      | Phase loading disabled       |
|             | PRDLD      | TB_SHADOW       |                              |
|             | SYNCOSEL   | TB_SYNC_DISABLE |                              |
|             | HSPCLKDIV  | TB_DIV1         | TBCLK = FICLK                |
|             | CLKDIV     | TB_DIV1         |                              |
| EPWM_CMPA   | CMPA       | 350 (15Eh)      | Compare A = 350 TBCLK counts |
| EPWM_CMPB   | CMPB       | 400 (190h)      | Compare B = 400 TBCLK counts |
| EPWM_CMPCTL | SHDWAMODE  | CC_SHADOW       |                              |
|             | SHDWBMODE  | CC_SHADOW       |                              |
|             | LOADAMODE  | CC_CTR_ZERO     | Load on TBCNT = 0            |
|             | LOADBMODE  | CC_CTR_ZERO     | Load on TBCNT = 0            |
| EPWM_AQCTLA | CAU        | AQ_SET          |                              |
|             | CAD        | AQ_CLEAR        |                              |
| EPWM_AQCTLB | CBU        | AQ_CLEAR        |                              |
|             | CBD        | AQ_SET          |                              |

Table 12-302. EPWMx Run Time Changes for Figure 12-346

| Register   | Bitfield   | Value   | Comments                      |
|------------|------------|---------|-------------------------------|
| EPWM_CMPA  | CMPA       | Duty1A  | Adjust duty for output EPWM1A |
| EPWM_CMPB  | CMPB       | Duty1B  | Adjust duty for output EPWM1B |

<!-- image -->

<!-- image -->

- A. PWM period = 2 × TBPRD × TBCLK
- B. Rising edge and falling edge can be asymmetrically positioned within a PWM cycle. This allows for pulse placement techniques.
- C. Duty modulation for EPWMxA is set by CMPA and CMPB.
- D. Low time duty for EPWMxA is proportional to (CMPA + CMPB).
- E. To change this example to active high, CMPA and CMPB actions need to be inverted (that is, Set ! Clear and Clear Set).
- F. Duty modulation for EPWMxB is fixed at 50% (utilizes spare action resources for EPWMxB).

Figure 12-347. Up-Down-Count, Dual Edge Asymmetric Waveform, With Independent Modulation on EPWMxA - Active Low

<!-- image -->

[www.ti.com](https://www.ti.com/)

Table 12-303. EPWMx Initialization for Figure 12-347

| Register    | Bitfield   | Value           | Comments                     |
|-------------|------------|-----------------|------------------------------|
| EPWM_TBPRD  | TBPRD      | 600 (258h)      | Period = 601 TBCLK counts    |
| EPWM_TBPHS  | TBPHS      | 0               | Clear Phase Register to 0    |
| EPWM_TBCNT  | TBCNT      | 0               | Clear TB counter             |
| EPWM_TBCTL  | CTRMODE    | TB_UPDOWN       |                              |
|             | PHSEN      | TB_DISABLE      | Phase loading disabled       |
|             | PRDLD      | TB_SHADOW       |                              |
|             | SYNCOSEL   | TB_SYNC_DISABLE |                              |
|             | HSPCLKDIV  | TB_DIV1         | TBCLK = FICLK                |
|             | CLKDIV     | TB_DIV1         |                              |
| EPWM_CMPA   | CMPA       | 250 (FAh)       | Compare A = 250 TBCLK counts |
| EPWM_CMPB   | CMPB       | 450 (1C2h)      | Compare B = 450 TBCLK counts |
| EPWM_CMPCTL | SHDWAMODE  | CC_SHADOW       |                              |
|             | SHDWBMODE  | CC_SHADOW       |                              |
|             | LOADAMODE  | CC_CTR_ZERO     | Load on TBCNT = 0            |
|             | LOADBMODE  | CC_CTR_ZERO     | Load on TBCNT = 0            |
| EPWM_AQCTLA | CAU        | AQ_SET          |                              |
|             | CBD        | AQ_CLEAR        |                              |
| EPWM_AQCTLB | ZRO        | AQ_CLEAR        |                              |
|             | PRD        | AQ_SET          |                              |

Table 12-304. EPWMx Run Time Changes for Figure 12-347

| Register   | Bitfield   | Value    | Comments                      |
|------------|------------|----------|-------------------------------|
| EPWM_CMPA  | CMPA       | EdgePosA | Adjust duty for output EPWM1A |
| EPWM_CMPB  | CMPB       | EdgePosB | Adjust duty for output EPWM1B |

## 12.5.3.4.5 EPWM Dead-Band Generator (DB) Submodule

This section describes the Dead-Band Generator (DB) submodule in the PWM module.

## 12.5.3.4.5.1 Overview

Figure 12-348 illustrates the dead-band generator submodule within the EPWM module.

Figure 12-348. Dead-Band Generator Submodule

<!-- image -->

The "Action-qualifier (AQ) Module" section discussed how it is possible to generate the required dead-band by having full control over edge placement using both the CMPA and CMPB resources of the EPWM module. However, if the more classical edge delay-based dead-band with polarity control is required, then the dead-band generator submodule should be used.

The key functions of the dead-band generator submodule are:

- Generating appropriate signal pairs (EPWMxA and EPWMxB) with dead-band relationship from a single EPWMxA input
- Programming signal pairs for:
- -Active high (AH)
- -Active low (AL)
- -Active high complementary (AHC)
- -Active low complementary (ALC)
- Adding programmable delay to rising edges (RED)
- Adding programmable delay to falling edges (FED)
- Can be totally bypassed from the signal path (note dotted lines in Figure 12-348)

## 12.5.3.4.5.2 Controlling and Monitoring the EPWM Dead-Band Submodule

The dead-band generator submodule operation is controlled and monitored via the following registers:

Table 12-305. Dead-Band Generator Submodule Registers

| Acronym    | Register Description                        | Address Offset   | Shadowed   |
|------------|---------------------------------------------|------------------|------------|
| EPWM_DBCTL | Dead-Band Control Register                  | 1Eh              | No         |
| EPWM_DBRED | Dead-Band Rising Edge Delay Count Register  | 20h              | No         |
| EPWM_DBFED | Dead-Band Falling Edge Delay Count Register | 22h              | No         |

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

## 12.5.3.4.5.3 Operational Highlights for the EPWM Dead-Band Generator Submodule

The dead-band submodule has two groups of independent selection options as shown in Figure 12-349.

- Input Source Selection: The input signals to the dead-band module are the EPWMxA and EPWMxB output signals from the action-qualifier. In this section they will be referred to as EPWMxA In and EPWMxB In. Using the EPWM\_DBCTL[5-4] IN\_MODE control bits, the signal source for each delay, falling-edge or rising-edge, can be selected:
- -EPWMxA In is the source for both falling-edge and rising-edge delay. This is the default mode.
- -EPWMxA In is the source for falling-edge delay, EPWMxB In is the source for rising-edge delay.
- -EPWMxA In is the source for rising edge delay, EPWMxB In is the source for falling-edge delay.
- -EPWMxB In is the source for both falling-edge and rising-edge delay.
- Output Mode Control: The output mode is configured by way of the EPWM\_DBCTL[1-0] OUT\_MODE bit fields. These bits determine if the falling-edge delay, rising-edge delay, neither, or both are applied to the input signals.
- Polarity Control: The polarity control (EPWM\_DBCTL[3-2] POLSEL) allows to be specified whether the rising-edge delayed signal and/or the falling-edge delayed signal is to be inverted before being sent out of the dead-band submodule.

<!-- image -->

epwm-033

Figure 12-349. Configuration Options for the EPWM Dead-Band Generator Submodule

<!-- image -->

Although all combinations are supported, not all are typical usage modes. Table 12-306 lists some classical dead-band configurations. These modes assume that the EPWM\_DBCTL[5-4] IN\_MODE is configured such that EPWMxA In is the source for both falling-edge and rising-edge delay. Enhanced, or non-traditional modes can be achieved by changing the input signal source. The modes shown in Table 12-306 fall into the following categories:

- Mode 1: Bypass both falling-edge delay (FED) and rising-edge delay (RED) Allows to be fully disabled the dead-band submodule from the PWM signal path.
- Mode 2-5: Classical Dead-Band Polarity Settings These represent typical polarity configurations that should address all the active high/low modes required by available industry power switch gate drivers. The waveforms for these typical cases are shown in Figure 12-350. Note that to generate equivalent waveforms to Figure 12-350, configure the action-qualifier submodule to generate the signal as shown for EPWMxA.
- Mode 6: Bypass rising-edge-delay and Mode 7: Bypass falling-edge-delay Finally the last two entries in Table 12-306 show combinations where either the falling-edge-delay (FED) or rising-edge-delay (RED) blocks are bypassed.

Table 12-306. Classical Dead-Band Operating Modes

|      |                                                                                    | EPWM_DBCTL[3-2] POLSEL   | EPWM_DBCTL[3-2] POLSEL   | EPWM_DBCTL[1-0] OUT_MODE   | EPWM_DBCTL[1-0] OUT_MODE   |
|------|------------------------------------------------------------------------------------|--------------------------|--------------------------|----------------------------|----------------------------|
| Mode | Mode Description (1)                                                               | S3                       | S2                       | S1                         | S0                         |
| 1    | EPWMxA and EPWMxB Passed Through (No Delay)                                        | x                        | x                        | 0                          | 0                          |
| 2    | Active High Complementary (AHC)                                                    | 1                        | 0                        | 1                          | 1                          |
| 3    | Active Low Complementary (ALC)                                                     | 0                        | 1                        | 1                          | 1                          |
| 4    | Active High (AH)                                                                   | 0                        | 0                        | 1                          | 1                          |
| 5    | Active Low (AL)                                                                    | 1                        | 1                        | 1                          | 1                          |
| 6    | EPWMxA Out = EPWMxA In (No Delay) EPWMxB Out = EPWMxA In with Falling Edge Delay   | 0 or 1                   | 0 or 1                   | 0                          | 1                          |
| 7    | EPWMxA Out = EPWMxA In with Rising Edge Delay EPWMxB Out = EPWMxB In with No Delay | 0 or 1                   | 0 or 1                   | 1                          | 0                          |

Figure 12-350 shows waveforms for typical cases where 0% &lt; duty &lt; 100%.

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 12-350. Dead-Band Waveforms for Typical Cases (0% &lt; Duty &lt; 100%)

<!-- image -->

The dead-band submodule supports independent values for rising-edge (RED) and falling-edge (FED) delays. The amount of delay is programmed using the EPWM\_DBRED and EPWM\_DBFED registers. These are 10-bit registers and their value represents the number of time-base clock, TBCLK, periods a signal edge is delayed by. For example, the formulas to calculate falling-edge-delay and rising-edge-delay are:

FED = EPWM\_DBFED × TTBCLK

RED = EPWM\_DBRED × TTBCLK

Where TTBCLK is the period of TBCLK, the prescaled version of FICLK.

## 12.5.3.4.6 EPWM-Chopper (PC) Submodule

This section describes the PWM-Chopper (PC) submodule in the PWM module.

## 12.5.3.4.6.1 Overview

Figure 12-351 illustrates the PWM-chopper (PC) submodule within the EPWM module. The PWM-chopper submodule allows a high-frequency carrier signal to modulate the PWM waveform generated by the actionqualifier and dead-band submodules. This capability is important if a pulse transformer-based gate drivers to control the power switching elements is needed.

Figure 12-351. PWM-Chopper Submodule

<!-- image -->

epwm-035

## 12.5.3.4.6.2

## PC module key features:

- Programmable chopping (carrier) frequency
- Programmable pulse width of first pulse
- Programmable duty cycle of second and subsequent pulses
- Can be fully bypassed if not required

## 12.5.3.4.6.3 Controlling the EPWM-Chopper Submodule

The EPWM-chopper submodule operation is controlled via the register in Table 12-307.

Table 12-307. EPWM-Chopper Submodule Registers

| Acronym    | Register Description         | Address Offset   | Shadowed   |
|------------|------------------------------|------------------|------------|
| EPWM_PCCTL | PWM-chopper Control Register | 3Ch              | No         |

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

## 12.5.3.4.6.4 Operational Highlights for the EPWM-Chopper Submodule

Figure 12-352 shows the operational details of the EPWM-chopper submodule. The carrier clock is derived from FICLK. Its frequency and duty cycle are controlled via the CHPFREQ and CHPDUTY bits in the EPWM\_PCCTL register. The one-shot block is a feature that provides a high energy first pulse to ensure hard and fast power switch turn on, while the subsequent pulses sustain pulses, ensuring the power switch remains on. The one-shot width is programmed via the OSHTWTH bits. The PWM-chopper submodule can be fully disabled (bypassed) via the CHPEN bit.

Figure 12-352. PWM-Chopper Submodule Signals and Registers

<!-- image -->

## 12.5.3.4.6.5 EPWM-Chopper Waveforms

Figure 12-353 shows simplified waveforms of the chopping action only; one-shot and duty-cycle control are not shown. Details of the one-shot and duty-cycle control are discussed in the following sections.

Figure 12-353. Simple EPWM-Chopper Submodule Waveforms Showing Chopping Action Only

<!-- image -->

## 12.5.3.4.6.5.1 EPWM-Chopper One-Shot Pulse

The width of the first pulse can be programmed to any of 16 possible pulse width values. The width or period of the first pulse is given by:

T1stpulse = T FICLK × 8 × OSHTWTH

Where TFICLK is the period of the system clock (FICLK) and OSHTWTH is the four control bits (value from 1 to 16)

Figure 12-354 shows the first and subsequent sustaining pulses.

<!-- image -->

Figure 12-354. EPWM-Chopper Submodule Waveforms Showing the First Pulse and Subsequent Sustaining Pulses

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.5.3.4.6.5.2 EPWM-Chopper Duty Cycle Control

Pulse transformer-based gate drive designs need to comprehend the magnetic properties or characteristics of the transformer and associated circuitry. Saturation is one such consideration. To assist the gate drive designer, the duty cycles of the second and subsequent pulses have been made programmable. These sustaining pulses ensure the correct drive strength and polarity is maintained on the power switch gate during the on period, and hence a programmable duty cycle allows a design to be tuned or optimized via software control.

Figure 12-355 shows the duty cycle control that is possible by programming the CHPDUTY bits. One of seven possible duty ratios can be selected ranging from 12.5 to 87.5%.

Figure 12-355. EPWM-Chopper Submodule Waveforms Showing the Pulse Width (Duty Cycle) Control of Sustaining Pulses

<!-- image -->

## 12.5.3.4.7 EPWM Trip-Zone (TZ) Submodule

This section describes the Trip-Zone (TZ) submodule in the PWM module.

## 12.5.3.4.7.1 Overview

Figure 12-356 shows how the trip-zone (TZ) submodule fits within the EPWM module. Each EPWM module is connected to six TZ signals ( TZ0 to TZ5) that are sourced from the GPIO MUX. These signals indicates external fault or trip conditions, and the EPWM outputs can be programmed to respond accordingly when faults occur. See EPWM Integration to determine the number of trip-zone pins available for the device.

Figure 12-356. EPWM Trip-Zone Submodule

<!-- image -->

The key functions of the trip-zone submodule are:

- Trip inputs TZ0 to TZ5 can be flexibly mapped to any EPWM module.
- Upon a fault condition, outputs EPWMxA and EPWMxB can be forced to one of the following:
- -High
- -Low
- -High-impedance
- -No action taken
- Support for one-shot trip (OSHT) for major short circuits or over-current conditions.
- Support for cycle-by-cycle tripping (CBC) for current limiting operation.
- Each trip-zone input pin can be allocated to either one-shot or cycle-by-cycle operation.
- Interrupt generation is possible on any trip-zone pin.
- Software-forced tripping is also supported.
- The trip-zone submodule can be fully bypassed if it is not required.

## Note

For each EPWMx module, 6 tripzone input events are supported ( EPWMx\_TRIP\_TZ[5:0]). Each tripzone input for all EPWMx modules are tied to a common tripzone input pin, so that any EPWMx can be triggered by any of the six tripzone inputs.

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

## 12.5.3.4.7.2 Controlling and Monitoring the EPWM Trip-Zone Submodule

The trip-zone submodule operation is controlled and monitored through the following registers:

Table 12-308. EPWM Trip-Zone Submodule Registers

| Acronym     | Register Description                    | Address Offset   | Shadowed   |
|-------------|-----------------------------------------|------------------|------------|
| EPWM_TZSEL  | Trip-Zone Select Register (1)           | 24h              | No         |
| EPWM_TZCTL  | Trip-Zone Control Register (1)          | 28h              | No         |
| EPWM_TZEINT | Trip-Zone Enable Interrupt Register (1) | 2Ah              | No         |
| EPWM_TZFLG  | Trip-Zone Flag Register (1)             | 2Ch              | No         |
| EPWM_TZCLR  | Trip-Zone Clear Register (1)            | 2Eh              | No         |
| EPWM_TZFRC  | Trip-Zone Force Register (1)            | 30h              | No         |

## 12.5.3.4.7.3 Operational Highlights for the EPWM Trip-Zone Submodule

The trip-zone signals at pin TZ0 to TZ5 is an active-low input signal. When the pin goes low, it indicates that a trip event has occurred. Each EPWM module can be individually configured to ignore or use each of the trip-zone pins. Which trip-zone pins are used by a particular EPWM module is determined by the EPWM\_TZSEL register for that specific EPWM module. The trip-zone signal may or may not be synchronized to the system clock (FICLK). A minimum of 1 FICLK low pulse on the TZ0 to TZ5 inputs is sufficient to trigger a fault condition in the EPWM module. The asynchronous trip makes sure that if clocks are missing for any reason, the outputs can still be tripped by a valid event present on the TZ0 to TZ5 inputs.

The TZ0 to TZ5 inputs can be individually configured to provide either a cycle-by-cycle or one-shot trip event for a EPWM module. The configuration is determined by the EPWM\_TZSEL[5-0] CBCk and EPWM\_TZSEL[13-8] OSHTk bit field (where k = 0 to 5 corresponds to the trip pin), respectively.

- Cycle-by-Cycle (CBC): When a cycle-by-cycle trip event occurs, the action specified in the EPWM\_TZCTL register is carried out immediately on the EPWMxA and/or EPWMxB output. Table 12-309 lists the possible actions. In addition, the cycle-by-cycle trip event flag (EPWM\_TZFLG[1] CBC) is set and a EPWMxTZINT interrupt is generated if it is enabled in the EPWM\_TZEINT register.

The specified condition on the pins is automatically cleared when the EPWM time-base counter reaches zero (EPWM\_TBCNT[15-0] TBCNT = 0000h) if the trip event is no longer present. Therefore, in this mode, the trip event is cleared or reset every PWM cycle. The EPWM\_TZFLG[1] CBC flag bit will remain set until it is manually cleared by writing to the EPWM\_TZCLR[1] CBC bit. If the cycle-by-cycle trip event is still present when the EPWM\_TZFLG[1] CBC bit is cleared, then it will again be immediately set.

- One-Shot (OSHT): When a one-shot trip event occurs, the action specified in the EPWM\_TZCTL register is carried out immediately on the EPWMxA and/or EPWMxB output. Table 12-309 lists the possible actions. In addition, the one-shot trip event flag (EPWM\_TZFLG[2] OST) is set and a EPWMxTZINT interrupt is generated if it is enabled in the EPWM\_TZEINT register. The one-shot trip condition must be cleared manually by writing to the EPWM\_TZCLR[2] OST bit.

The action taken when a trip event occurs can be configured individually for each of the EPWM output pins by way of the EPWM\_TZCTL[1-0] TZA and EPWM\_TZCTL[3-2] TZB register bit field. One of four possible actions, shown in Table 12-309, can be taken on a trip event.

<!-- image -->

Table 12-309. Possible Actions On an EPWM Trip Event

| EPWM_TZCTL[1-0] TZA and/or EPWM_TZCTL[3-2] TZB   | EPWMxA and/or EPWMxB   | Comment                                      |
|--------------------------------------------------|------------------------|----------------------------------------------|
| 0                                                | High- Impedance        | Tripped                                      |
| 1h                                               | Force to High State    | Tripped                                      |
| 2h                                               | Force to Low State     | Tripped                                      |
| 3h                                               | No Change              | Do Nothing. No change is made to the output. |

## Example of EPWM Trip-Zone Configurations

A one-shot trip event on TZ0 pulls both EPWM1A, EPWM1B low and also forces EPWM2A and EPWM2B high.

- Configure the EPWM1 registers as follows:
- -EPWM\_TZSEL[8] OSHT1 = 1: enables TZ as a one-shot event source for EPWM1
- -EPWM\_TZCTL[1-0] TZA = 2: EPWM1A will be forced low on a trip event
- -EPWM\_TZCTL[3-2] TZB = 2: EPWM1B will be forced low on a trip event
- Configure the EPWM2 registers as follows:
- -EPWM\_TZSEL[8] OSHT1 = 1: enables TZ as a one-shot event source for EPWM2
- -EPWM\_TZCTL[1-0] TZA = 1: EPWM2A will be forced high on a trip event
- -EPWM\_TZCTL[3-2] TZB = 1: EPWM2B will be forced high on a trip event

## 12.5.3.4.7.4 Generating EPWM Trip-Event Interrupts

Figure 12-357 and Figure 12-358 illustrate the trip-zone submodule control and interrupt logic, respectively.

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

Figure 12-357. EPWM Trip-Zone Submodule Mode Control Logic

<!-- image -->

<!-- image -->

Figure 12-358. EPWM Trip-Zone Submodule Interrupt Logic

<!-- image -->

## 12.5.3.4.8 EPWM Event-Trigger (ET) Submodule

This section describes the Event-Trigger (ET) submodule in the PWM module.

## 12.5.3.4.8.1 Overview

Figure 12-359 shows the event-trigger (ET) submodule in the EPWM system. The event-trigger submodule manages the events generated by the time-base submodule and the counter-compare submodule to generate an aggregated interrupt request.

Figure 12-359. EPWM Event-Trigger Submodule

<!-- image -->

The key functions of the event-trigger submodule are:

- Receives event inputs generated by the time-base and counter-compare submodules
- Uses the time-base direction information for up/down event qualification
- Uses prescaling logic to issue interrupt requests at:
- -Every event
- -Every second event
- -Every third event
- Provides full visibility of event generation via event counters and flags

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.5.3.4.8.2 Controlling and Monitoring the EPWM Event-Trigger Submodule

The key registers used to configure the event-trigger submodule are shown in Table 12-310:

## Table 12-310. EPWM Event-Trigger Submodule Registers

| Acronym    | Register Description             | Address Offset   | Shadowed   |
|------------|----------------------------------|------------------|------------|
| EPWM_ETSEL | Event-Trigger Selection Register | 32h              | No         |
| EPWM_ETPS  | Event-Trigger Prescale Register  | 34h              | No         |
| EPWM_ETFLG | Event-Trigger Flag Register      | 36h              | No         |
| EPWM_ETCLR | Event-Trigger Clear Register     | 38h              | No         |
| EPWM_ETFRC | Event-Trigger Force Register     | 3Ah              | No         |

## 12.5.3.4.8.3 Operational Overview of the EPWM Event-Trigger Submodule

Each EPWM module has one interrupt request line as shown in Figure 12-360. Mapping interrupt lines to device host interrupt controllers is device specific and is covered in EPWM Integration .

Figure 12-360. EPWM Event-Trigger Submodule Inter-Connectivity to Interrupt Controller

<!-- image -->

The event-trigger submodule monitors various event conditions (the left side inputs to event-trigger submodule shown in Figure 12-361) and can be configured to prescale these events before issuing an Interrupt request. The event-trigger prescaling logic can issue Interrupt requests at:

- Every event
- Every second event
- Every third event

<!-- image -->

Figure 12-361. EPWM Event-Trigger Submodule Showing Event Inputs and Prescaled Outputs

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

- ETSEL - This selects which of the possible events will trigger an interrupt.
- ETPS - This programs the event prescaling options previously mentioned.
- ETFLG - These are flag bits indicating status of the selected and prescaled events.
- ETCLR - These bits allow to clear the flag bits in the EPWM\_ETFLG register via software.
- ETFRC - These bits allow software forcing of an event. Useful for debugging or software intervention.

A more detailed look at how the various register bits interact with the Interrupt is shown in Figure 12-362.

Figure 12-362 shows the event-trigger's interrupt generation logic. The interrupt-period (EPWM\_ETPS[1-0] INTPRD) bits specify the number of events required to cause an interrupt pulse to be generated. The choices available are:

- Do not generate an interrupt
- Generate an interrupt on every event
- Generate an interrupt on every second event
- Generate an interrupt on every third event

An interrupt cannot be generated on every fourth or more events.

Which event can cause an interrupt is configured by the interrupt selection (EPWM\_ETSEL[2-0] INTSEL) bits. The event can be one of the following:

- Time-base counter equal to zero (EPWM\_TBCNT[15-0] TBCNT = 0000h).
- Time-base counter equal to period (EPWM\_TBCNT[15-0] TBCNT = EPWM\_TBPRD[15-0] TBPRD).
- Time-base counter equal to the compare A register (EPWM\_CMPA) when the timer is incrementing.
- Time-base counter equal to the compare A register (EPWM\_CMPA) when the timer is decrementing.
- Time-base counter equal to the compare B register (EPWM\_CMPB) when the timer is incrementing.
- Time-base counter equal to the compare B register (EPWM\_CMPB) when the timer is decrementing.

The number of events that have occurred can be read from the interrupt event counter (EPWM\_ETPS[3-2] INTCNT) register bits. That is, when the specified event occurs the EPWM\_ETPS[3-2] INTCNT bits are incremented until they reach the value specified by the EPWM\_ETPS[1-0] INTPRD bit field. When EPWM\_ETPS[3-2] INTCNT = EPWM\_ETPS[1-0] INTPRD the counter stops counting and its output is set. The counter is only cleared when an interrupt is sent to the interrupt controller.

When EPWM\_ETPS[3-2] INTCNT reaches EPWM\_ETPS[1-0] INTPRD, one of the following behaviors will occur:

- If interrupts are enabled, EPWM\_ETSEL[3] INTEN = 1h and the interrupt flag is clear, EPWM\_ETFLG[0] INT = 0h, then an interrupt pulse is generated and the interrupt flag is set, EPWM\_ETFLG[0] INT = 1h, and the event counter is cleared EPWM\_ETPS[3-2] INTCNT = 0h. The counter will begin counting events again.
- If interrupts are disabled, EPWM\_ETSEL[3] INTEN = 0h, or the interrupt flag is set, EPWM\_ETFLG[0] INT = 1h, the counter stops counting events when it reaches the period value EPWM\_ETPS[3-2] INTCNT = EPWM\_ETPS[1-0] INTPRD.
- If interrupts are enabled, but the interrupt flag is already set, then the counter will hold its output high until the ENTFLG[0] INT flag is cleared. This allows for one interrupt to be pending while one is serviced.

Writing to the INTPRD bits will automatically clear the counter INTCNT = 0 and the counter output will be reset (so no interrupts are generated). Writing a 1h to the EPWM\_ETFRC[0] INT bit will increment the event counter INTCNT. The counter will behave as described above when INTCNT = INTPRD. When INTPRD = 0h, the counter is disabled and hence no events will be detected and the EPWM\_ETFRC[0] INT bit is also ignored.

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 12-362. EPWM Event-Trigger Interrupt Generator

<!-- image -->

## 12.5.3.4.8.4 Operation Overview of the EPWM SOCx Pulse Generator

Figure 12-363 shows the operation of the event-trigger's start-of-conversion-A (SOCA) pulse generator. The EPWM\_ETPS[11-10] SOCACNT counter and EPWM\_ETPS[9-8] SOCAPRD period values behave similarly to the interrupt generator except that the pulses are continuously generated. That is, the pulse flag EPWM\_ETFLG[2] SOCA is latched when a pulse is generated, but it does not stop further pulse generation. The enable/disable EPWM\_ETSEL[11] SOCAEN bit stops pulse generation, but input events can still be counted until the period value is reached as with the interrupt generation logic. The event that will trigger an SOCA and SOCB pulse can be configured separately in the EPWM\_ETSEL[10-8] SOCASEL and EPWM\_ETSEL[14-12] SOCBSEL bit field. The possible events are the same events that can be specified for the interrupt generation logic.

Figure 12-363. EPWM Event-Trigger SOCA Pulse Generator

<!-- image -->

Figure 12-364 shows the operation of the event-trigger's start-of-conversion-B (SOCB) pulse generator. The event-trigger's SOCB pulse generator operates the same way as the SOCA.

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 12-364. EPWM Event-Trigger SOCB Pulse Generator

<!-- image -->

## 12.5.3.4.9 EPWM Functional Register Groups

The Table 12-311 lists the groups of EPWM module registers according to their functionalities.

Table 12-311. EPWM Module Control and Status Registers Grouped by Submodule

| Register Name                                | Offset                                       | Size (×16)                                   | Shadow                                       | Register Description                                    |
|----------------------------------------------|----------------------------------------------|----------------------------------------------|----------------------------------------------|---------------------------------------------------------|
| Time-Base (TB) Submodule Registers           | Time-Base (TB) Submodule Registers           | Time-Base (TB) Submodule Registers           | Time-Base (TB) Submodule Registers           | Time-Base (TB) Submodule Registers                      |
| EPWM_TBCTL                                   | 0h                                           | 1                                            | No                                           | Time-Base Control Register                              |
| EPWM_TBSTS                                   | 2h                                           | 1                                            | No                                           | Time-Base Status Register                               |
| EPWM_TBPHS                                   | 6h                                           | 1                                            | No                                           | Time-Base Phase Register                                |
| EPWM_TBCNT                                   | 8h                                           | 1                                            | No                                           | Time-Base Counter Register                              |
| EPWM_TBPRD                                   | Ah                                           | 1                                            | Yes                                          | Time-Base Period Register                               |
| Counter-Compare (CC) Submodule Registers     | Counter-Compare (CC) Submodule Registers     | Counter-Compare (CC) Submodule Registers     | Counter-Compare (CC) Submodule Registers     | Counter-Compare (CC) Submodule Registers                |
| EPWM_CMPCTL                                  | Eh                                           | 1                                            | No                                           | Counter-Compare Control Register                        |
| EPWM_CMPA                                    | 12h                                          | 1                                            | Yes                                          | Counter-Compare A Register                              |
| EPWM_CMPB                                    | 14h                                          | 1                                            | Yes                                          | Counter-Compare B Register                              |
| Action-Qualifier (AQ) Submodule Registers    | Action-Qualifier (AQ) Submodule Registers    | Action-Qualifier (AQ) Submodule Registers    | Action-Qualifier (AQ) Submodule Registers    | Action-Qualifier (AQ) Submodule Registers               |
| EPWM_AQCTLA                                  | 16h                                          | 1                                            | No                                           | Action-Qualifier Control Register for Output A (EPWMxA) |
| EPWM_AQCTLB                                  | 18h                                          | 1                                            | No                                           | Action-Qualifier Control Register for Output B (EPWMxB) |
| EPWM_AQSFRC                                  | 1Ah                                          | 1                                            | No                                           | Action-Qualifier Software Force Register                |
| EPWM_AQCSFRC                                 | 1Ch                                          | 1                                            | Yes                                          | Action-Qualifier Continuous S/W Force Register Set      |
| Dead-Band (DB) Generator Submodule Registers | Dead-Band (DB) Generator Submodule Registers | Dead-Band (DB) Generator Submodule Registers | Dead-Band (DB) Generator Submodule Registers | Dead-Band (DB) Generator Submodule Registers            |
| EPWM_DBCTL                                   | 1Eh                                          | 1                                            | No                                           | Dead-Band Generator Control Register                    |
| EPWM_DBRED                                   | 20h                                          | 1                                            | No                                           | Dead-Band Generator Rising Edge Delay Count Register    |
| EPWM_DBFED                                   | 22h                                          | 1                                            | No                                           | Dead-Band Generator Falling Edge Delay Count Register   |
| Trip-Zone (TZ) Submodule Registers           | Trip-Zone (TZ) Submodule Registers           | Trip-Zone (TZ) Submodule Registers           | Trip-Zone (TZ) Submodule Registers           | Trip-Zone (TZ) Submodule Registers                      |
| EPWM_TZSEL                                   | 24h                                          | 1                                            | No                                           | Trip-Zone Select Register (1)                           |
| EPWM_TZCTL                                   | 28h                                          | 1                                            | No                                           | Trip-Zone Control Register (1)                          |
| EPWM_TZEINT                                  | 2Ah                                          | 1                                            | No                                           | Trip-Zone Enable Interrupt Register (1)                 |

<!-- image -->

## Table 12-311. EPWM Module Control and Status Registers Grouped by Submodule (continued)

| Register Name                          | Offset                                 | Size (×16)                             | Shadow                                 | Register Description                   |
|----------------------------------------|----------------------------------------|----------------------------------------|----------------------------------------|----------------------------------------|
| EPWM_TZFLG                             | 2Ch                                    | 1                                      | No                                     | Trip-Zone Flag Register (1)            |
| EPWM_TZCLR                             | 2Eh                                    | 1                                      | No                                     | Trip-Zone Clear Register (1)           |
| EPWM_TZFRC                             | 30h                                    | 1                                      | No                                     | Trip-Zone Force Register (1)           |
| Event-Trigger (ET) Submodule Registers | Event-Trigger (ET) Submodule Registers | Event-Trigger (ET) Submodule Registers | Event-Trigger (ET) Submodule Registers | Event-Trigger (ET) Submodule Registers |
| EPWM_ETSEL                             | 32h                                    | 1                                      | No                                     | Event-Trigger Selection Register       |
| EPWM_ETPS                              | 34h                                    | 1                                      | No                                     | Event-Trigger Pre-Scale Register       |
| EPWM_ETFLG                             | 36h                                    | 1                                      | No                                     | Event-Trigger Flag Register            |
| EPWM_ETCLR                             | 38h                                    | 1                                      | No                                     | Event-Trigger Clear Register           |
| EPWM_ETFRC                             | 3Ah                                    | 1                                      | No                                     | Event-Trigger Force Register           |
| PWM-Chopper Submodule Registers        | PWM-Chopper Submodule Registers        | PWM-Chopper Submodule Registers        | PWM-Chopper Submodule Registers        | PWM-Chopper Submodule Registers        |
| EPWM_PCCTL                             | 3Ch                                    | 1                                      | No                                     | PWM-Chopper Control Register           |

## 12.5.3.4.10 Proper EPWM Interrupt Initialization Procedure

When the EPWM peripheral clock is enabled it is possible that interrupt flags may be set due to spurious events as the EPWM registers not being properly initialized. The proper procedure for initializing the EPWM peripheral is:

1. Disable global interrupts (CPU INTM flag)
2. Disable EPWM interrupts
3. Initialize peripheral registers
4. Clear any spurious EPWM flags
5. Enable EPWM interrupts
6. Enable global interrupts

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.5.4 Enhanced Quadrature Encoder Pulse (EQEP) Module

This section describes the Enhanced Quadrature Encoder Pulse (EQEP) module in the device.

## 12.5.4.1 EQEP Overview

The Enhanced Quadrature Encoder Pulse (EQEP) peripheral is used for direct interface with a linear or rotary incremental encoder to get position, direction and speed information from a rotating machine for use in high performance motion and position control system. The disk of an incremental encoder is patterned with a single track of slots patterns, as shown in Figure 12-365. These slots create an alternating pattern of dark and light lines. The disk count is defined as the number of dark/light line pairs that occur per revolution (lines per revolution). As a rule, a second track is added to generate a signal that occurs once per revolution (index signal: QEPI), which can be used to indicate an absolute position. Encoder manufacturers identify the index pulse using different terms such as index, marker, home position and zero reference.

<!-- image -->

QEPA

QEPB

QEPI

Figure 12-365. Optical Encoder Disk

To derive direction information, the lines on the disk are read out by two different photo-elements that "look" at the disk pattern with a mechanical shift of 1/4 the pitch of a line pair between them. This shift is realized with a reticle or mask that restricts the view of the photo-element to the desired part of the disk lines. As the disk rotates, the two photo-elements generate signals that are shifted 90 degrees out of phase from each other. These are commonly called the quadrature QEPA and QEPB signals. The clockwise direction for most encoders is defined as the QEPA channel going positive before the QEPB channel and vise versa as shown in Figure 12-366.

The encoder wheel typically makes one revolution for every revolution of the motor or the wheel may be at a geared rotation ratio with respect to the motor. Therefore, the frequency of the digital signal coming from the QEPA and QEPB outputs varies proportionally with the velocity of the motor. For example, a 2000-line encoder directly coupled to a motor running at 5000 revolutions per minute (rpm) results in a frequency of 166.6 kHz, so by measuring the frequency of either the QEPA or QEPB output, the processor can determine the velocity of the motor.

eqep-001

<!-- image -->

Figure 12-366. QEP Encoder Output Signal for Forward/Reverse Movement

<!-- image -->

Quadrature encoders from different manufacturers come with two forms of index pulse (gated index pulse or ungated index pulse) as shown in Figure 12-367. A nonstandard form of index pulse is ungated. In the ungated configuration, the index edges are not necessarily coincident with A and B signals. The gated index pulse is aligned to any of the four quadrature edges and width of the index pulse and can be equal to a quarter, half, or full period of the quadrature signal.

Figure 12-367. Index Pulse Example

<!-- image -->

Some typical applications for rotary encoders range from fax machines to motor controllers, and even robot localization. Rotary sensors are fundamental to the robotics and motion control systems found today. The optical shaft encoder can be used to improve a robot in various ways. The encoder can measure rotational distance traveled and speed, which can be used to monitor, for example, the angular position of a robot gripper arm or the speed of a robot.

<!-- image -->

[www.ti.com](https://www.ti.com/)

General Issues: Estimating velocity from a digital position sensor is a cost-effective strategy in motor control. Two different first order approximations for velocity may be written as:

<!-- formula-not-decoded -->

where

<!-- formula-not-decoded -->

v(k): Velocity at time instant k

x(k): Position at time instant k

x(k-1): Position at time instant k - 1

T: Fixed unit time or inverse of velocity calculation rate

ΔX: Incremental position movement in unit time

t(k): Time instant "k"

t(k-1): Time instant "k - 1"

X: Fixed unit position

ΔT: Incremental time elapsed for unit position movement.

Equation 2 is the conventional approach to velocity estimation and it requires a time base to provide unit time event for velocity calculation. Unit time is the inverse of the velocity calculation rate.

The encoder count (position) is read once during each unit time event. The quantity [x(k) - x(k-1)] is formed by subtracting the previous reading from the current reading. Then the velocity estimate is computed by multiplying by the known constant 1/T (where T is the constant time between unit time events and is known in advance).

Estimation based on Equation 2 has an inherent accuracy limit directly related to the resolution of the position sensor and the unit time period T. For example, consider a 500-line per revolution quadrature encoder with a velocity calculation rate of 400 Hz. When used for position the quadrature encoder gives a four-fold increase in resolution, in this case, 2000 counts per revolution. The minimum rotation that can be detected is therefore 0.0005 revolutions, which gives a velocity resolution of 12 rpm when sampled at 400 Hz. While this resolution may be satisfactory at moderate or high speeds, for example, 1% error at 1200 rpm, it would clearly prove inadequate at low speeds. In fact, at speeds below 12 rpm, the speed estimate would erroneously be zero much of the time.

At low speed, Equation 3 provides a more accurate approach. It requires a position sensor that outputs a fixed interval pulse train, such as the aforementioned quadrature encoder. The width of each pulse is defined by motor speed for a given sensor resolution. Equation 3 can be used to calculate motor speed by measuring the elapsed time between successive quadrature pulse edges. However, this method suffers from the opposite limitation of Equation 2. A combination of relatively large motor speeds and high sensor resolution makes the time interval ΔT small, and thus more greatly influenced by the timer resolution. This can introduce considerable error into high-speed estimates.

For systems with a large speed range (that is, speed estimation is needed at both low and high speeds), one approach is to use Equation 3 at low speed and have the software switch over to Equation 2 when the motor speed rises above some specified threshold.

Figure 12-368 shows the EQEP module overview.

Figure 12-368. EQEP Overview

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

## A. i = 0 to number of instances - 1.

## 12.5.4.1.1 EQEP Features

The EQEP module includes the following features:

- Input synchronization
- Three stage/six stage digital noise filter
- Quadrature decoder unit
- Position counter and control unit for position measurement
- Quadrature edge capture unit for low-speed measurement
- Unit time base for speed and frequency measurement
- Watchdog timer for detecting stalls
- EQEP inputs (A/B/INDEX and STROBE) are available at chip level
- EQEP phase error output is also available. The status of the phase error can be observed by software through the MAIN\_CTRL\_MMR\_CFG0\_EQEP\_STAT register in the CTRL\_MMR0 module.

<!-- image -->

## [www.ti.com](https://www.ti.com/)

- Counting modes:
- -Quadrature
- -Clockwise / Counter Clockwise
- -Count / Direction
- Start of Convert input for on-chip Strobe
- EQEP internal strobe (EQEP Strobe input is logically ORed with EQEP A and B inputs) may be used to:
- -Initialize the Position Counter with a non-zero value (for example, due to a limit switch input becoming active)
- -Snapshot the Position Counter into the EQEP\_QPOSSLAT register
- -Gate the EQEP Index input preventing it from resetting the Position Counter

## 12.5.4.1.2 Unsupported Features

## OSPI Not Supported Features

See the Module Integration section for information about unsupported features

## Note

Some features may not be available. See Module Integration for more information.

## 12.5.4.2 EQEP Environment 12.5.4.2.1 EQEP I/O Interface

The EQEPi (where i = 0 to 2) module is hereinafter referred to as EQEP module.

This section describes the EQEP external connections (environment).

Figure 12-369 shows the EQEP interface signals.

Figure 12-369. EQEP External Interface I/Os

<!-- image -->

Table 12-312 describes the EQEP I/O signals.

Table 12-312. EQEP I/O Signals

| Module Pin        | Device Level Signal Name   | I/O Type (1)   | Description                   | Module Pin Reset Value (2)   |
|-------------------|----------------------------|----------------|-------------------------------|------------------------------|
| EQEPi (4)         | EQEPi (4)                  | EQEPi (4)      | EQEPi (4)                     | EQEPi (4)                    |
| EQEPi (4) _A      | EQEPi (4) _A               | I              | EQEPi (4) Quadrature input A  | HiZ                          |
| EQEPi (4) _B      | EQEPi (4) _B               | I              | EQEPi (4) Quadrature input B  | HiZ                          |
| EQEPi (4) _INDEX  | EQEPi (4) _I               | I/O (3)        | EQEPi (4) Index input/output  | HiZ                          |
| EQEPi (4) _STROBE | EQEPi (4) _S               | I/O (3)        | EQEPi (4) Strobe input/output | HiZ                          |

## Note

For more information about device level signals (pull-up/down resistors, buffer type, multiplexing and others), see tables Pin Attributes and Pin Multiplexing in the device-specific Datasheet.

## 12.5.4.3 Integration

See the Module Integration section for information about clocks, resets and hardware requests.

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

## 12.5.4.4 EQEP Functional Description

This section provides the EQEP functional description and corresponding functional details about EQEPx inputs.

## Note

Multiple identical EQEP modules can be contained in a system. For actual number of EQEP modules integrated in the device, refer to EQEP Integration . The letter x within a signal or module name is used to indicate a generic EQEP instance on a device. For example, output interrupt request, EQEP0\_EQEP\_INT\_OUT\_0 belongs to EQEP0, EQEP1\_EQEP\_INT\_OUT\_0 belongs to EQEP1, and so forth.

The EQEP peripheral contains the following major functional units (as shown in Figure 12-370):

- Programmable input qualification for each pin (part of the GPIO MUX)
- Three stage/six stage digital noise filter
- Quadrature decoder unit (QDU)
- Position counter and control unit for position measurement (PCCU)
- Quadrature edge-capture unit for low-speed measurement (QCAP)
- Unit time base for speed/frequency measurement (UTIME)
- Watchdog timer for detecting stalls (QWDOG).

Figure 12-370. Functional Block Diagram of the EQEP Peripheral

<!-- image -->

## 12.5.4.4.1 EQEP Inputs

The EQEP inputs include two pins for quadrature-clock mode or direction-count mode, an index (or 0 marker), and a strobe input.

- EQEPx\_A and EQEPx\_B: These two pins can be used in quadrature-clock mode or direction-count mode.
- -Quadrature-clock mode: The EQEP encoders provide two square wave signals (A and B) 90 electrical degrees out of phase whose phase relationship is used to determine the direction of rotation of the input shaft and number of EQEP pulses from the index position to derive the relative position information. For forward or clockwise rotation, QEPA signal leads QEPB signal and vice versa. The quadrature decoder uses these two inputs to generate quadrature-clock and direction signals.
- -Direction-count mode: In direction-count mode, direction and clock signals are provided directly from the external source. Some position encoders have this type of output instead of quadrature output. The EQEPx\_A pin provides the clock input and the EQEPx\_B pin provides the direction input.
- EQEPx\_I: Index or Zero Marker: The EQEP encoder uses an index signal to assign an absolute start position from which position information is incrementally encoded using quadrature pulses. This pin is connected to the index output of the EQEP encoder to optionally reset the position counter for each revolution. This signal can be used to initialize or latch the position counter on the occurrence of a desired event on the index pin.
- EQEPx\_S: Strobe Input: This general-purpose strobe signal can initialize or latch the position counter on the occurrence of a desired event on the strobe pin. This signal is typically connected to a sensor or limit switch to notify that the motor has reached a defined position.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.5.4.4.2 EQEP Quadrature Decoder Unit (QDU)

Figure 12-371 shows a functional block diagram of the QDU.

<!-- image -->

eqep-007

Figure 12-371. Functional Block Diagram of Decoder Unit

## 12.5.4.4.2.1 EQEP Position Counter Input Modes

Clock and direction input to position counter is selected using the QSRC bit in the EQEP decoder and control register (EQEP\_QDEC\_QEP\_CTL), based on interface input requirement as follows:

- Quadrature-count mode
- Direction-count mode
- UP-count mode
- DOWN-count mode.

## 12.5.4.4.2.1.1 Quadrature Count Mode

The quadrature decoder generates the direction and clock to the position counter in quadrature count mode.

## Direction Decoding

The direction decoding logic of the EQEP circuit determines which one of the sequences (EQEPA, EQEPB) is the leading sequence and accordingly updates the direction information in the QDF bit in the EQEP status register (EQEP\_QEP\_STS\_CT). Table 12-313 and Figure 12-372 show the direction decoding logic in truth table and state machine form. Both edges of the EQEPA and EQEPB signals are sensed to generate count pulses for the position counter. Therefore, the frequency of the clock generated by the EQEP logic is four times that of each input sequence. Figure 12-373 shows the direction decoding and clock generation from the EQEP input signals.

## Phase Error Flag

## Count Multiplication

## Reverse Count

In normal operating conditions, quadrature inputs EQEPA and EQEPB will be 90 degrees out of phase. The phase error flag (QPEI\_FLG) is set in the EQEP\_QINT\_EN\_FLG register when edge transition is detected simultaneously on the EQEPA and EQEPB signals to optionally generate interrupts. State transitions marked by dashed lines in Figure 12-372 are invalid transitions that generate a phase error.

The EQEP position counter provides 4× times the resolution of an input clock by generating a quadrature-clock (QCLK) on the rising/falling edges of both EQEP input clocks (EQEPA and EQEPB) as shown in Figure 12-373.

In normal quadrature count operation, EQEPA input is fed to the QA input of the quadrature decoder and the EQEPB input is fed to the QB input of the quadrature decoder. Reverse counting is enabled by setting the SWAP bit in the EQEP decoder and control register (EQEP\_QDEC\_QEP\_CTL). This will swap the input to the quadrature decoder thereby reversing the counting direction.

Table 12-313. Quadrature Decoder Truth Table

| Previou s Edge   | Present Edge   | QDIR           | QPOSCNT                                                        |
|------------------|----------------|----------------|----------------------------------------------------------------|
| QA↑              | QB↑ QB↓        | UP DOWN        | Increment (+1) Decrement (-1)                                  |
| QA↓              | QB↓ QB↑ QA↑    | UP DOWN TOGGLE | Increment (+1) Decrement(-1) Increment (+1) or Decrement (-1)  |
| QB↑              | QA↑ QA↓ QB↓    | DOWN UP TOGGLE | Increment (+1) Decrement (-1) Increment (+1) or Decrement (-1) |
| QB↓              | QA↓ QA↑ QB↑    | DOWN UP TOGGLE | Increment (+1) Decrement (-1) Increment (+1) or Decrement (-1) |

<!-- image -->

<!-- image -->

Figure 12-373. Quadrature-clock and Direction Decoding

<!-- image -->

## 12.5.4.4.2.1.2 EQEP Direction-count Mode

Some position encoders provide direction and clock outputs, instead of quadrature outputs. In such cases, direction-count mode can be used. EQEPA input will provide the clock for position counter and the EQEPB input will have the direction information. The position counter is incremented on every rising edge of a EQEPA input when the direction input is high and decremented when the direction input is low.

## 12.5.4.4.2.1.3 EQEP Up-Count Mode

The counter direction signal is hard-wired for up count and the position counter is used to measure the frequency of the EQEPA input. Setting of the XCR bit in the EQEP decoder and control register (EQEP\_QDEC\_QEP\_CTL) enables clock generation to the position counter on both edges of the QEPA input, thereby increasing the measurement resolution by 2× factor.

## 12.5.4.4.2.1.4 EQEP Down-Count Mode

The counter direction signal is hardwired for a down count and the position counter is used to measure the frequency of the EQEPA input. Setting of the XCR bit in the EQEP decoder and control register (EQEP\_QDEC\_QEP\_CTL) enables clock generation to the position counter on both edges of a EQEPA input, thereby increasing the measurement resolution by 2× factor.

## 12.5.4.4.2.2 EQEP Input Polarity Selection

Each EQEP input can be inverted using the in the EQEP decoder and control register (EQEP\_QDEC\_QEP\_CTL[8-5]) control bits. As an example, setting of the QIP bit in EQEP\_QDEC\_QEP\_CTL inverts the index input.

## 12.5.4.4.2.3 EQEP Position-Compare Sync Output

The EQEP peripheral includes a position-compare unit that is used to generate the position-compare sync signal on compare match between the position counter register (EQEP\_QPOSCNT) and the position-compare register (EQEP\_QPOSCMP). This sync signal can be output using an index pin or strobe pin of the EQEP peripheral.

Setting the SOEN bit in the EQEP decoder and control register (EQEP\_QDEC\_QEP\_CTL) enables the positioncompare sync output and the SPSEL bit in EQEP\_QDEC\_QEP\_CTL selects either an EQEP index pin or an EQEP strobe pin.

## 12.5.4.4.3 EQEP Position Counter and Control Unit (PCCU)

The position counter and control unit provides two configuration registers (EQEP\_QDEC\_QEP\_CTL and EQEP\_QCAP\_QPOS\_CTL) for setting up position counter operational modes, position counter initialization/latch modes and position-compare logic for sync signal generation.

## 12.5.4.4.3.1 EQEP Position Counter Operating Modes

Position counter data may be captured in different manners. In some systems, the position counter is accumulated continuously for multiple revolutions and the position counter value provides the position information with respect to the known reference. An example of this is the quadrature encoder mounted on the motor controlling the print head in the printer. Here the position counter is reset by moving the print head to the home position and then position counter provides absolute position information with respect to home position.

In other systems, the position counter is reset on every revolution using index pulse and position counter provides rotor angle with respect to index pulse position.

## Position counter can be configured to operate in following four modes

- Position Counter Reset on Index Event
- Position Counter Reset on Maximum Position
- Position Counter Reset on the first Index Event
- Position Counter Reset on Unit Time Out Event (Frequency Measurement).

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

In all the above operating modes, position counter is reset to 0 on overflow and to QPOSMAX bifield value in EQEP\_QPOSMAX register on underflow. Overflow occurs when the position counter counts up after QPOSMAX value. Underflow occurs when position counter counts down after "0". Interrupt flag is set to indicate overflow/ underflow in EQEP\_QINT\_EN\_FLG register.

## 12.5.4.4.3.1.1 EQEP Position Counter Reset on Index Event (EQEP\_QDEC\_QEP\_CTL[29-28] PCRM] = 0b00)

If the index event occurs during the forward movement, then position counter is reset to 0 on the next EQEP clock. If the index event occurs during the reverse movement, then the position counter is reset to the value in the EQEP\_QPOSMAX register on the next EQEP clock.

First index marker is defined as the quadrature edge following the first index edge. The EQEP peripheral records the occurrence of the first index marker (EQEP\_QEP\_STS\_CT[1] FIMF) and direction on the first index event marker (EQEP\_QEP\_STS\_CT[6] FIDF) in EQEP\_QEP\_STS\_CT registers, it also remembers the quadrature edge on the first index marker so that same relative quadrature transition is used for index event reset operation.

For example, if the first reset operation occurs on the falling edge of EQEPB during the forward direction, then all the subsequent reset must be aligned with the falling edge of EQEPB for the forward rotation and on the rising edge of EQEPB for the reverse rotation as shown in Figure 12-374.

The position-counter value is latched to the EQEP\_QPOSILAT register and direction information is recorded in the EQEP\_QEP\_STS\_CT[4] QDLF bit on every index event marker. The position-counter error flag (EQEP\_QEP\_STS\_CT[0] PCEF) and error interrupt flag (EQEP\_QINT\_EN\_FLG[17] PCEI\_FLG) are set if the latched value is not equal to 0 or QPOSMAX. The position-counter error flag (EQEP\_QEP\_STS\_CT[0] PCEF) is updated on every index event marker and an interrupt flag (EQEP\_QINT\_EN\_FLG[17] PCEI\_FLG) will be set on error that can be cleared only through software.

The index event latch configuration EQEP\_QDEC\_QEP\_CTL[21-20] IEL bits are ignored in this mode and position counter error flag/interrupt flag are generated only in index event reset mode.

Figure 12-374. Position Counter Reset by Index Pulse for 1000 Line Encoder (QPOSMAX = 3999 or F9Fh)

<!-- image -->

<!-- image -->

## 12.5.4.4.3.1.2 EQEP Position Counter Reset on Maximum Position (EQEP\_QDEC\_QEP\_CTL[29-28] PCRM = 0b01)

If the position counter is equal to QPOSMAX (in EQEP\_QPOSMAX register), then the position counter is reset to 0 on the next EQEP clock for forward movement and position counter overflow flag is set. If the position counter is equal to 0, then the position counter is reset to QPOSMAX on the next QEP clock for reverse movement and position counter underflow flag is set. Figure 12-375 shows the position counter reset operation in this mode.

First index marker is defined as the quadrature edge following the first index edge. The EQEP peripheral records the occurrence of the first index marker (EQEP\_QEP\_STS\_CT[1] FIMF) and direction on the first index event marker (EQEP\_QEP\_STS\_CT[6] FIDF); it also remembers the quadrature edge on the first index marker so that the same relative quadrature transition is used for the software index marker (EQEP\_QDEC\_QEP\_CTL[21-20] IEL= 0b11).

Figure 12-375. Position Counter Underflow/Overflow (QPOSMAX = 4)

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.5.4.4.3.1.3 Position Counter Reset on the First Index Event (EQEP\_QDEC\_QEP\_CTL[29-28] PCRM = 0b10)

If the index event occurs during forward movement, then the position counter is reset to 0 on the next EQEP clock. If the index event occurs during the reverse movement, then the position counter is reset to the value in the EQEP\_QPOSMAX register on the next EQEP clock. Note that this is done only on the first occurrence and subsequently the position counter value is not reset on an index event; rather, it is reset based on maximum position as described in Section 12.5.4.4.3.1.2.

First index marker is defined as the quadrature edge following the first index edge. The EQEP peripheral records the occurrence of the first index marker (EQEP\_QEP\_STS\_CT[1] FIMF) and direction on the first index event marker (EQEP\_QEP\_STS\_CT[6] FIDF) in EQEP\_QEP\_STS\_CT registers. It also remembers the quadrature edge on the first index marker so that same relative quadrature transition is used for software index marker (EQEP\_QDEC\_QEP\_CTL[21-20] IEL = 0b11).

## 12.5.4.4.3.1.4 Position Counter Reset on Unit Time out Event (EQEP\_QDEC\_QEP\_CTL[29-28] PCRM = 0b11)

In this mode, the QPOSCNT value is latched to the EQEP\_QPOSLAT register and then the QPOSCNT field is reset (to 0 or the QPOSMAX value in the EQEP\_QPOSMAX register, depending on the direction mode selected by EQEP\_QDEC\_QEP\_CTL[15-14] QSRC bits on a unit time event). This is useful for frequency measurement.

## 12.5.4.4.3.2 EQEP Position Counter Latch

The EQEP index and strobe input can be configured to latch the position counter QPOSCNT (EQEP\_QPOSCNT) into QPOSILAT (EQEP\_QPOSILAT register) and QPOSSLAT (EQEP\_QPOSSLAT register) bitfields, respectively, on occurrence of a definite event on these pins.

## 12.5.4.4.3.2.1 Index Event Latch

In some applications, it may not be desirable to reset the position counter on every index event and instead it may be required to operate the position counter in full 32-bit mode (EQEP\_QDEC\_QEP\_CTL[29-28] PCRM = 0b01 and EQEP\_QDEC\_QEP\_CTL[29-28] PCRM = 0b10 modes).

In such cases, the EQEP position counter can be configured to latch on the following events and direction information is recorded in the EQEP\_QEP\_STS\_CT[4] QDLF bit on every index event marker.

- Latch on Rising edge (EQEP\_QDEC\_QEP\_CTL[21-20] IEL = 0b01)
- Latch on Falling edge (EQEP\_QDEC\_QEP\_CTL[21-20] IEL = 0b10)
- Latch on Index Event Marker (EQEP\_QDEC\_QEP\_CTL[21-20] IEL = 0b11)

This is particularly useful as an error checking mechanism to check if the position counter accumulated the correct number of counts between index events. As an example, the 1000-line encoder must count 4000 times when moving in the same direction between the index events.

The index event latch interrupt flag (EQEP\_QINT\_EN\_FLG[26] IELI\_FLG) is set when the position counter is latched to the EQEP\_QPOSILAT register. The index event latch configuration bits are ignored when EQEP\_QDEC\_QEP\_CTL[29-28] PCRM = 0b00.

When Position counter reset on an index event mode is selected through EQEP\_QDEC\_QEP\_CTL[29-28] PCRM bit field (value: 0h), EQEP\_QDEC\_QEP\_CTL[21-20] IEL bit field must be configured to 0h and position counter value is latched into the EQEP\_QPOSILAT[31-0] QPOSILAT register for every index marker.

Latch on Rising Edge (EQEP\_QDEC\_QEP\_CTL[21-20] IEL = 0b01)

Latch on Falling Edge (EQEP\_QDEC\_QEP\_CTL[21-20] IEL = 0b10)

Latch on Index Event Marker/Software Index Marker (EQEP\_QDEC\_QEP\_CTL[21-20] IEL = 0b11)

The position counter value (QPOSCNT) is latched to the EQEP\_QPOSILAT register on every rising edge of an index input.

The position counter value (QPOSCNT) is latched to the EQEP\_QPOSILAT register on every falling edge of index input.

The first index marker is defined as the quadrature edge following the first index edge. The EQEP peripheral records the occurrence of the first index marker (EQEP\_QEP\_STS\_CT[1] FIMF) and direction on the first index event marker (EQEP\_QEP\_STS\_CT[6] FIDF) in the EQEP\_QEP\_STS\_CT registers. It also remembers the quadrature edge on the first index marker so that same relative quadrature transition is used for latching the position counter (EQEP\_QDEC\_QEP\_CTL[21-20] IEL = 0b11).

<!-- image -->

Figure 12-376 shows the position counter latch using an index event marker.

<!-- image -->

Figure 12-376. Software Index Marker for 1000-line Encoder (EQEP\_QDEC\_QEP\_CTL[21-20] IEL = 0b01)

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.5.4.4.3.2.2 EQEP Strobe Event Latch

The position-counter value is latched to the EQEP\_QPOSSLAT register on the rising edge of the strobe input (QCLK) by clearing the EQEP\_QDEC\_QEP\_CTL[22] SEL bit. Latching on the falling edge of the strobe input (QCLK) can be done by inverting the strobe input using the EQEP\_QDEC\_QEP\_CTL[5] QSP bit.

If the EQEP\_QDEC\_QEP\_CTL[22] SEL bit is set, then the position counter value is latched to the EQEP\_QPOSSLAT register on the rising edge of the strobe input for forward direction and on the falling edge of the strobe input for reverse direction as shown in Figure 12-377.

The strobe event latch interrupt flag (EQEP\_QINT\_EN\_FLG[25] SELI\_FLG) is set when the position counter is latched to the EQEP\_QPOSSLAT register.

Figure 12-377. EQEP Strobe Event Latch (EQEP\_QDEC\_QEP\_CTL[22] SEL = 0b1)

<!-- image -->

## 12.5.4.4.3.3 EQEP Position Counter Initialization

The position counter can be initialized using following events:

- Index event
- Strobe event
- Software initialization

## Note

When all of the above events occur simultaneously, the sequence of priority is as follows: 1) Software Initialization, 2) strobe event initialization, 3) Index Event Initialization.

## Index Event Initialization (IEI)

## Strobe Event Initialization (SEI)

## Software Initialization (SWI)

The EQEPx\_I index input can be used to trigger the initialization of the position counter at the rising or falling edge of the index input.

If the EQEP\_QDEC\_QEP\_CTL[25-24] IEI bits are 2h, then the position counter (EQEP\_QPOSCNT) is initialized with a value in the EQEP\_QPOSINIT register on the rising edge of strobe input for forward direction and on the falling edge of strobe input for reverse direction.

The index event initialization interrupt flag (EQEP\_QDEC\_QEP\_CTL[25-24] IEI) is set when the position counter is initialized with a value in the EQEP\_QPOSINIT register.

If EQEP\_QDEC\_QEP\_CTL[25-24] IEI bit field is configured with value 0h (default) or 1h, the index event initialization of position counter is disabled.

If EQEP\_QDEC\_QEP\_CTL[25-24] IEI bit field is configured with value 3h, then the the position counter (EQEP\_QPOSCNT) is initialized with a value in the EQEP\_QPOSINIT register on the falling edge of strobe input signal.

If the EQEP\_QDEC\_QEP\_CTL[27-26] SEI bits are 2h, then the position counter is initialized with a value in the EQEP\_QPOSINIT register on the rising edge of strobe input.

If the EQEP\_QDEC\_QEP\_CTL[27-26] SEI bits are 3h, then the position counter (EQEP\_QPOSCNT) is initialized with a value in the EQEP\_QPOSINIT register on the rising edge of strobe input for forward direction and on the falling edge of strobe input for reverse direction.

The strobe event initialization interrupt flag (EQEP\_QDEC\_QEP\_CTL[27-26] SEI) is set when the position counter is initialized with a value in the EQEP\_QPOSINIT register.

If EQEP\_QDEC\_QEP\_CTL[27-26] SEI bit field is configured with value 0h (default) or 1h, the strobe event initialization of position counter is disabled.

The position counter can be initialized in software by writing a 1h to the EQEP\_QDEC\_QEP\_CTL[23] SWI bit, which will automatically be cleared after initialization.

## 12.5.4.4.3.4 EQEP Position-Compare Unit

The EQEP peripheral includes a position-compare unit that is used to generate a sync output and/or interrupt on a position-compare match. Figure 12-378 shows a diagram. The position-compare (EQEP\_QPOSCMP) register is shadowed and shadow mode can be enabled or disabled using the EQEP\_QCAP\_QPOS\_CTL[31] PCSHDW bit. If the shadow mode is not enabled, the CPU writes directly to the active position compare register.

<!-- image -->

www.ti.com www.ti.com In shadow mode, SW can configure the position-compare unit (EQEP\_QCAP\_QPOS\_CTL[30] PCLOAD) to load the shadow register value into the active register on the following events and to generate the position-compare ready (EQEP\_QINT\_EN\_FLG[23] PCRI\_FLG) interrupt after loading.

<!-- image -->

Figure 12-378. EQEP Position-compare Unit

<!-- image -->

- Load on compare match
- Load on position-counter zero event.

The position-compare match (EQEP\_QINT\_EN\_FLG[24] PCMI\_FLG) is set when the position-counter value (QPOSCNT) matches with the active position-compare register (EQEP\_QPOSCMP) and the position-compare sync output of the programmable pulse width is generated on compare match to trigger an external device.

For example, if EQEP\_QPOSCMP bitfield POSCMP = 0x2, the position-compare unit generates a positioncompare event on the transition from 1 to 2 of the EQEP position counter for forward counting direction and on the transition from 3 to 2 of the EQEP position counter for reverse counting direction (see Figure 12-379).

## Note

When EQEP\_QCAP\_QPOS\_CTL[30] PCLOAD = 0h, the shadow register is loaded into the active register as soon as POSCNT becomes zero, and it should not generate another shadow load if the POSCNT continues to stay at zero

eqep-014

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 12-379. EQEP Position-compare Event Generation Points

<!-- image -->

The pulse stretcher logic in the position-compare unit generates a programmable position-compare sync pulse output on the position-compare match. In the event of a new position-compare match while a previous positioncompare pulse is still active, then the pulse stretcher generates a pulse of specified duration from the new position-compare event as shown in Figure 12-380.

Figure 12-380. EQEP Position-compare Sync Output Pulse Stretcher

<!-- image -->

## 12.5.4.4.4 EQEP Edge Capture Unit

The EQEP peripheral includes an integrated edge capture unit to measure the elapsed time between the unit position events as shown in Figure 12-381. This feature is typically used for low speed measurement using the following equation:

<!-- formula-not-decoded -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## where,

- X - Unit position is defined by integer multiple of quadrature edges (see Figure 12-382)
- ΔT - Elapsed time between unit position events
- v(k) - Velocity at time instant "k"

The EQEP capture timer (QCTMR bitfield in EQEP\_QCTMR register) runs from prescaled SYSCLKOUT and the prescaler is programmed by the EQEP\_QCAP\_QPOS\_CTL[6-4] CCPS bits. The capture timer QCTMR value is latched into the capture period register (EQEP\_QC\_PRD\_TLAT) on every unit position event and then the capture timer is reset.

Time measurement (ΔT) between unit position events will be correct if the following conditions are met:

- No more than 65,535 counts have occurred between unit position events.
- No direction change between unit position events.

The capture unit sets the EQEP overflow error flag (EQEP\_QEP\_STS\_CT[3] COEF) in the event of capture timer overflow between unit position events. If a direction change occurs between the unit position events, then an error flag is set in the status register (EQEP\_QEP\_STS\_CT[2] CDEF).

Capture Timer (EQEP\_QCTMR register) and Capture period register (EQEP\_QC\_PRD\_TLAT) can be configured to latch on following events.

- CPU read of EQEP\_QPOSCNT register
- Unit time-out event

If the EQEP\_QDEC\_QEP\_CTL[18] QCLM bit is cleared, then the capture timer and capture period values are latched into the EQEP\_QC\_PRD\_TLAT and EQEP\_QCPRDLAT registers, respectively, when the CPU reads the position counter in EQEP\_QPOSCNT.

## Note

Capture timer and capture period values are not latched for an emulation read.

If the EQEP\_QDEC\_QEP\_CTL[18] QCLM bit is set, then the position counter, capture timer, and capture period values are latched into the EQEP\_QPOSLAT, EQEP\_QC\_PRD\_TLAT and EQEP\_QCPRDLAT registers, respectively, on unit time out.

Figure 12-383 shows the capture unit operation along with the position counter.

## Note

The EQEP\_QCAP\_QPOS\_CTL register should not be modified dynamically (such as switching CAPCLK prescaling mode from SYSCLKOUT/4 to SYSCLKOUT/8, where SYSCLKOUT is equivalent to EQEPx\_FICLK). The capture unit must be disabled before changing the prescaler.

<!-- image -->

<!-- image -->

Figure 12-381. EQEP Edge Capture Unit

<!-- image -->

Figure 12-382. Unit Position Event for Low Speed Measurement (EQEP\_QCAP\_QPOS\_CTL[UPPS] = 0010)

eqep-018

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 12-383. EQEP Edge Capture Unit - Timing Details

<!-- image -->

## Velocity Calculation Equations:

OR

## where

<!-- formula-not-decoded -->

- v(k): Velocity at time instant k
- x(k): Position at time instant k

x(k-1): Position at time instant k - 1

- T: Fixed unit time or inverse of velocity calculation rate
- ΔX: Incremental position movement in unit time
- X: Fixed unit position
- ΔT: Incremental time elapsed for unit position movement
- t(k): Time instant "k"
- t(k-1): Time instant "k - 1"

<!-- formula-not-decoded -->

<!-- image -->

Unit time (T) and unit period (X) are configured using the EQEP\_QUPRD and EQEP\_QCAP\_QPOS\_CTL[3-0] UPPS registers. Incremental position output and incremental time output is available in the EQEP\_QPOSLAT and EQEP\_QCPRDLAT registers.

| Parameter   | Relevant Register to Configure or Read the Information                      |
|-------------|-----------------------------------------------------------------------------|
| T           | Unit Period Register (EQEP_QUPRD)                                           |
| ΔX          | Incremental Position = QPOSLAT(k) - QPOSLAT(k - 1)                          |
| X           | Fixed unit position defined by sensor resolution and QCAPCTL[3-0] UPPS bits |
| ΔT          | Capture Period Latch (EQEP_QCPRDLAT)                                        |

## 12.5.4.4.5 EQEP Watchdog

The EQEP peripheral contains a 16-bit watchdog timer that monitors the quadrature-clock to indicate proper operation of the motion-control system. The EQEP watchdog timer is clocked from SYSCLKOUT/64 and the quadrate clock event (pulse) resets the watchdog timer. If no quadrature-clock event is detected until a period match (QWDPRD = QWDTMR), then the watchdog timer will time out and the watchdog interrupt flag will be set (EQEP\_QINT\_EN\_FLG[20] WTOI\_FLG). The time-out value is programmable through the watchdog period bit field (EQEP\_QWD\_TMR\_PRD[31-16] QWDPRD).

Figure 12-384. EQEP Watchdog Timer

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 12.5.4.4.6 Unit Timer Base

The EQEP peripheral includes a 32-bit timer (QUTMR) that is clocked by SYSCLKOUT to generate periodic interrupts for velocity calculations. The unit time out interrupt is set (EQEP\_QINT\_EN\_FLG[27] UTOI\_FLG) when the unit timer (QUTMR) matches the unit period register (EQEP\_QUPRD).

The EQEP peripheral can be configured to latch the position counter, capture timer, and capture period values on a unit time out event. The latched values are used for velocity calculation as described in Section Section 12.5.4.4.4.

Figure 12-385. EQEP Unit Time Base

<!-- image -->

## 12.5.4.4.7 EQEP Interrupt Structure

Figure 12-386 shows how the interrupt mechanism works in the EQEP module.

Figure 12-386. EQEP Interrupt Generation

<!-- image -->

Eleven interrupt events (PCE, PHE, QDC, WTO, PCU, PCO, PCR, PCM, SEL, IEL, and UTO) can be generated. The interrupt control register (EQEP\_QINT\_EN\_FLG) is used to enable/disable individual interrupt event sources. The interrupt flag register (EQEP\_QINT\_EN\_FLG) indicates if any interrupt event has been latched and contains the global interrupt flag bit (INT). An interrupt pulse is only generated to the interrupt controller if any of the interrupt events is enabled, the flag bit is 1 and the INT flag bit is 0. The interrupt service routine will need to clear the global interrupt flag bit and the serviced event, via the interrupt clear register (EQEP\_QINT\_CLR\_FRC), before any other interrupt pulses are generated. SW can force an interrupt event by way of the interrupt force register (EQEP\_QINT\_CLR\_FRC), which is useful for test purposes.