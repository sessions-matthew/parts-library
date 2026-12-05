System Interconnect www.ti.com

## Chapter 3

## System Interconnect

<!-- image -->

| 3.1 Terminology ................................................................................................................................................................ 69    |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 3.2 System Interconnect Overview ................................................................................................................................. 69                  |
| 3.3 Initiator/Target Connectivity ......................................................................................................................................70             |
| 3.4 Interrupt Condition for Interconnect .........................................................................................................................70                   |
| 3.5 IO Coherency Support ................................................................................................................................................76            |
| 3.6 Quality of Service (QoS) Block ..................................................................................................................................77                |
| 3.7 Route ID .......................................................................................................................................................................80 |
| 3.8 ISC and Firewall ..........................................................................................................................................................80      |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 3.1 Terminology

- CBASS : Crossbar module to provide physical connections among the initiators and targets
- VBUSP Interface : Single-issue interface
- VBUSM Interface : Multi-issue interface
- Channel ID: Channel ID for an interface indicates a logical flow. All transactions with the same channel ID and initiator are consider an orthogonal and independent flow.
- Order ID : 4 bit value associated with each transaction. All transactions with the same initiator, target end point, and Order ID are executed in order. Order ID is also to be used to select real-time and non-real time path for the transaction. Order ID 8-15 is reserved for real-time path.
- ASEL: Address Selection is an attribute associated with each transaction. ASEL can be either used to select a unique memory map or be used to indicate IO coherent transactions.
- PrivID : PrivID is an attribute associated with each transaction. The privID value indicates the security access group. PrivID is either assigned by the ISC block or DMA configuration.
- Priv: Priv is a transaction attribute to determine whether the transaction has supervisor privilege. Priv =1 indicates supervisor privilege. Priv=0 indicates user privilege.
- Secure : this is a single bit control signal carried with each transaction. If it is set to 1b1, it means this is a secure transaction. If it is set to 1b0, then it is a non-secure transaction.
- ISC : Initiator Security Control. ISC can add or overwrite the transaction attributes such as PrivID, Priv and Secure.
- Region Based Firewall : Firewall block based on address region. The minimal region granularity is 4KB. User can configure each the protection region and its access privilege.
- Channelized firewall : provide protection for a predefined region size, the predefined region size can be as small as 4B.
- QoS : Quality of Service allows user to add additional sideband signals to the transaction to fine tune system level performance.

## 3.2 System Interconnect Overview

The SoC is divided into domains: MCU Domain and MAIN Domain. Inside each domain resides multiple CBASS crossbar IPs to provide connectivity among initiators and targets.

The MAIN Domain contains the following CBASS IPs:

- CBASS0
- CBASS\_INFRA1
- CBASS\_FW0
- CBASS\_DBG0
- CBASS\_IPCSS0
- CBASS\_CENTRAL2
- CBASS\_MCASP0

The MCU Domain contains the following CBASS IP:

- MCU\_CBASS0

The WKUP Domain contains the following CBASS IP:

- WKUP\_CBASS0

CBASS\_FW0 is dedicated to route the firewall, QoS Block and ISC Block configurations. CBASS\_DBG0 is dedicated to route all debug configuration related transactions.

Figure 3-1. Device System Interconnect Overview

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

## 3.3 Initiator/Target Connectivity

All processors and DMA have the physical path to read from and write to any memory mapped end points listed in the SoC memory map.

The configuration of the crypto DMSS is only accessible by TIFS M4F core, and is not included in the SoC level memory map.

## 3.4 Interrupt Condition for Interconnect

Each CBASS crossbar IP may generate up to two interrupts:

- default\_err\_intr: the intent of this interrupt is for debug purposes. Any illegal transactions will trigger this interrupt and the illegal transaction information is logged by CBASS IP.
- default\_exp: this interrupt is asserted whenever there is a firewall violation. Only the CBASS IP contains firewall module that can generate this interrupt.

The illegal transactions triggering default\_err\_intr can be caused by multiple reasons:

- The transaction is sent to a memory region not implemented in CBASS
- The target interface or target peripheral is in disabled state

<!-- image -->

[www.ti.com](https://www.ti.com/)

When CBASS detects an illegal transaction, it terminates the transaction gracefully to avoid a system hang. In addition, the CBASS sends return status back to the initiator with error status. If this illegal transaction is a read transaction, the read data is returned with all zeros. If this illegal transaction is a write transaction, this write transaction is terminated and returns a write error back to initiator. The interrupt and illegal transaction logging can be found in the CBASS's err\_regs region.

For any transaction blocked by the firewall, the transaction is terminated gracefully and the initiator will receive error status for the blocked transaction. If this blocked transaction is read, the read data is returned with all zeros. If this blocked transaction is a write transaction, this write transaction is terminated and returns a write error back to the initiator. The default\_exp interrupt and the blocked transaction information can be found in the glb\_regs region.

## Table 3-1. CBASS Interrupt

| CBASS Name     | default_err_intr supported   | default_exp Interrupt supported   |
|----------------|------------------------------|-----------------------------------|
| CBASS0         | Yes                          | Yes                               |
| MCU_CBASS0     | Yes                          | No                                |
| CBASS_INFRA1   | Yes                          | Yes                               |
| CBASS_FW0      | Yes                          | No                                |
| CBASS_DBG0     | Yes                          | No                                |
| CBASS_IPCSS0   | Yes                          | Yes                               |
| CBASS_CENTRAL2 | Yes                          | Yes                               |
| CBASS_MCASP0   | Yes                          | No                                |
| WKUP_CBASS0    | Yes                          | Yes                               |

## 3.4.1 Register MMR for default\_err\_intr

Each CBASS supports default\_err\_intr containing an err\_regs region, which includes the following registers:

| Address Offset   | Register Mnemonic         | Register Name                            |
|------------------|---------------------------|------------------------------------------|
| 0x0              | PID                       | Revision Register                        |
| 0x4              | DESTINATION_ID            | Destination ID Register                  |
| 0x24             | EXCEPTION_LOGGING_HEADER0 | Exception Logging Header 0 Register      |
| 0x28             | EXCEPTION_LOGGING_HEADER1 | Exception Logging Header 1 Register      |
| 0x2c             | EXCEPTION_LOGGING_DATA0   | Exception Logging Data 0 Register        |
| 0x30             | EXCEPTION_LOGGING_DATA1   | Exception Logging Data 1 Register        |
| 0x34             | EXCEPTION_LOGGING_DATA2   | Exception Logging Data 2 Register        |
| 0x38             | EXCEPTION_LOGGING_DATA3   | Exception Logging Data 3 Register        |
| 0x50             | ERR_INTR_RAW_STAT         | Global Interrupt Raw Status Register     |
| 0x54             | ERR_INTR_ENABLED_STAT     | Global Interrupt Enabled Status Register |
| 0x58             | ERR_INTR_ENABLE_SET       | Interrupt Enable Set Register            |
| 0x5c             | ERR_INTR_ENABLE_CLR       | Interrupt Enable Clear Register          |
| 0x60             | ERR_EOI                   | EOI Register                             |

PID (Revision Register) is located at offset 0x0. The following shows the definition of each field of this register.

The Revision Register contains the major and minor revisions for the module.

| Bit   | Name   | Type   | Reset   | Description                                   |
|-------|--------|--------|---------|-----------------------------------------------|
| 31:30 | scheme | r      | 0x1     | PID register scheme                           |
| 29:28 | bu     | r      | 0x2     | Business Unit: 10 = Processors                |
| 27:16 | func   | r      | 0x600   | Module ID                                     |
| 15:11 | rtl    | r      | 0x6     | RTL revision. Will vary depending on release. |
| 10:8  | major  | r      | 0x1     | Major revision                                |
| 7:6   | custom | r      | 0x0     | Custom                                        |
| 5:0   | minor  | r      | 0x2     | Minor revision                                |

DESTINATION\_ID (Destination ID Register) has offset 0x4.

The Destination ID Register defines the destination ID value for error messages.

| Bit   | Name     | Type   | Reset   | Description         |
|-------|----------|--------|---------|---------------------|
| 31:8  | reserved | r      | 0x0     | Reserved            |
| 7:0   | dest_id  | rw     | 0x0     | The destination ID. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

EXCEPTION\_LOGGING\_HEADER0 (Exception Logging Header 0 Register), (0x24)

The Exception Logging Header 0 Register contains the first word of the header.

| Bit   | Name    | Type   | Reset   | Description          |
|-------|---------|--------|---------|----------------------|
| 31:24 | type_f  | r      | 0x0     | Type. 7 = CBASS.     |
| 23:8  | src_id  | r      | 0x0     | Source ID. Always 0. |
| 7:0   | dest_id | r      | 0x0     | Destination ID.      |

EXCEPTION\_LOGGING\_HEADER1 (Exception Logging Header 1 Register) has offset 0x28.

The Exception Logging Header 1 Register contains the second word of the header.

| Bit   | Name     | Type   | Reset   | Description                   |
|-------|----------|--------|---------|-------------------------------|
| 31:24 | group    | r      | 0x0     | Group. Always 0.              |
| 23:16 | code     | r      | 0x0     | Code. 0 = CBASS decode error. |
| 15:0  | reserved | r      | 0x0     | Reserved                      |

EXCEPTION\_LOGGING\_DATA0 (Exception Logging Data 0 Register) has offset 0x2c.

The Exception Logging Data 0 Register contains the first word of the data.

| Bit   | Name   | Type   | Reset   | Description            |
|-------|--------|--------|---------|------------------------|
| 31:0  | addr_l | r      | 0x0     | Address lower 32 bits. |

EXCEPTION\_LOGGING\_DATA1 (Exception Logging Data 1 Register), (0x30)

The Exception Logging Data 1 Register contains the second word of the data.

| Bit   | Name     | Type   | Reset   | Description            |
|-------|----------|--------|---------|------------------------|
| 31:16 | reserved | r      | 0x0     | Reserved               |
| 15:0  | addr_h   | r      | 0x0     | Address upper 16 bits. |

EXCEPTION\_LOGGING\_DATA2 (Exception Logging Data 2 Register has offset 0x34.

The Exception Logging Data 2 Register contains the third word of the data.

| Bit   | Name      | Type   | Reset   | Description   |
|-------|-----------|--------|---------|---------------|
| 31:28 | reserved  | r      | 0x0     | Reserved      |
| 27:16 | routeid   | r      | 0x0     | Route ID.     |
| 15:14 | reserved  | r      | 0x0     | Reserved      |
| 13    | write     | r      | 0x0     | Write.        |
| 12    | read      | r      | 0x0     | Read.         |
| 11    | debug     | r      | 0x0     | Debug.        |
| 10    | cacheable | r      | 0x0     | Cacheable.    |
| 9     | priv      | r      | 0x0     | Priv.         |
| 8     | secure    | r      | 0x0     | Secure.       |
| 7:0   | priv_id   | r      | 0x0     | Priv ID.      |

EXCEPTION\_LOGGING\_DATA3 (Exception Logging Data 3 Register) has offset 0x38.

The Exception Logging Data 3 Register contains the fourth word of the data.

| Bit   | Name     | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:10 | reserved | r      | 0x0     | Reserved      |

<!-- image -->

| Bit   | Name    | Type   | Reset   | Description   |
|-------|---------|--------|---------|---------------|
| 9:0   | bytecnt | r      | 0x0     | Byte count.   |

## ERR\_INTR\_RAW\_STAT (Global Interrupt Raw Status Register), (0x50)

The interrupt raw status register indicates if there is null interrupt regardless of interrupt enable

| Bit   | Name     | Type   | Reset   | Description            |
|-------|----------|--------|---------|------------------------|
| 31:1  | reserved | r      | 0x0     | Reserved               |
| 0     | intr     | rw1ts  | 0x0     | Level Interrupt status |

## ERR\_INTR\_ENABLED\_STAT (Global Interrupt Enabled Status Register), (0x54)

The interrupt status register is gated by the interrupt enable

| Bit   | Name         | Type   | Reset   | Description                    |
|-------|--------------|--------|---------|--------------------------------|
| 31:1  | reserved     | r      | 0x0     | Reserved                       |
| 0     | enabled_intr | rw1tc  | 0x0     | Level Enabled Interrupt status |

ERR\_INTR\_ENABLE\_SET (Interrupt Enable Set Register), (0x58)

Only when this register is set, null access will cause interrupt to be generated.

| Bit   | Name            | Type   | Reset   | Description                   |
|-------|-----------------|--------|---------|-------------------------------|
| 31:1  | reserved        | r      | 0x0     | Reserved                      |
| 0     | intr_enable_set | rw1ts  | 0x0     | Interrupt Enable Set Register |

## ERR\_INTR\_ENABLE\_CLR (Interrupt Enable Clear Register), (0x5c)

Setting this register disables the null interrupt generation

| Bit   | Name            | Type   | Reset   | Description                     |
|-------|-----------------|--------|---------|---------------------------------|
| 31:1  | reserved        | r      | 0x0     | Reserved                        |
| 0     | intr_enable_clr | rw1tc  | 0x0     | Interrupt Enable Clear Register |

ERR\_EOI (EOI Register), (0x60)

Writing to EOI Register indicates that current interrupt has been serviced which then allows next interrupt to be generated

| Bit   | Name     | Type   | Reset   | Description               |
|-------|----------|--------|---------|---------------------------|
| 31:16 | reserved | r      | 0x0     | Reserved                  |
| 15:0  | eoi_wr   | rw     | 0x0     | End Of Interrupt Register |

## 3.4.2 Register MMR for default\_exp

All of the registers for default\_exp\_intr are located in the glb\_regs region of the CBASS which supports this feature. For each glb\_reg region, the following registers are supported.

Table 3-2. glb\_regs for default\_exp\_intr

| Address Offset   | Register Mnemonic         | Register Name                       |
|------------------|---------------------------|-------------------------------------|
| 0x0              | PID                       | Revision Register                   |
| 0x4              | DESTINATION_ID            | Destination ID Register             |
| 0x20             | EXCEPTION_LOGGING_CONTROL | Exception Logging Control Register  |
| 0x24             | EXCEPTION_LOGGING_HEADER0 | Exception Logging Header 0 Register |
| 0x28             | EXCEPTION_LOGGING_HEADER1 | Exception Logging Header 1 Register |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 3-2. glb\_regs for default\_exp\_intr (continued)

| Address Offset   | Register Mnemonic       | Register Name                            |
|------------------|-------------------------|------------------------------------------|
| 0x2c             | EXCEPTION_LOGGING_DATA0 | Exception Logging Data 0 Register        |
| 0x30             | EXCEPTION_LOGGING_DATA1 | Exception Logging Data 1 Register        |
| 0x34             | EXCEPTION_LOGGING_DATA2 | Exception Logging Data 2 Register        |
| 0x38             | EXCEPTION_LOGGING_DATA3 | Exception Logging Data 3 Register        |
| 0x40             | EXCEPTION_PEND_SET      | Exception Logging Pending Set Register   |
| 0x44             | EXCEPTION_PEND_CLEAR    | Exception Logging Pending Clear Register |

The Revision Register contains the major and minor revisions for the module.

| Bit   | Name   | Type   | Reset   | Description                                   |
|-------|--------|--------|---------|-----------------------------------------------|
| 31:30 | scheme | r      | 0x1     | PID register scheme                           |
| 29:28 | bu     | r      | 0x2     | Business Unit: 10 = Processors                |
| 27:16 | func   | r      | 0x600   | Module ID                                     |
| 15:11 | rtl    | r      | 0x6     | RTL revision. Will vary depending on release. |
| 10:8  | major  | r      | 0x1     | Major revision                                |
| 7:6   | custom | r      | 0x0     | Custom                                        |
| 5:0   | minor  | r      | 0x2     | Minor revision                                |

The Destination ID Register defines the destination ID value for error messages.

| Bit   | Name     | Type   | Reset   | Description         |
|-------|----------|--------|---------|---------------------|
| 31:8  | reserved | r      | 0x0     | Reserved            |
| 7:0   | dest_id  | rw     | 0x0     | The destination ID. |

The Exception Logging Control Register controls the exception logging.

| Bit   | Name         | Type   | Reset   | Description                        |
|-------|--------------|--------|---------|------------------------------------|
| 31:2  | reserved     | r      | 0x0     | Reserved                           |
| 1     | disable_pend | rw     | 0x0     | Disables logging pending when set. |
| 0     | disable_f    | rw     | 0x0     | Disables logging when set.         |

The Exception Logging Header 0 Register contains the first word of the header.

| Bit   | Name    | Type   | Reset   | Description     |
|-------|---------|--------|---------|-----------------|
| 31:24 | type_f  | r      | 0x0     | Type.           |
| 23:8  | src_id  | r      | 0x0     | Source ID.      |
| 7:0   | dest_id | r      | 0x0     | Destination ID. |

The Exception Logging Header 1 Register contains the second word of the header.

| Bit   | Name     | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:24 | group    | r      | 0x0     | Group.        |
| 23:16 | code     | r      | 0x0     | Code.         |
| 15:0  | reserved | r      | 0x0     | Reserved      |

The Exception Logging Data 0 Register contains the first word of the data.

<!-- image -->

| Bit   | Name   | Type   | Reset   | Description            |
|-------|--------|--------|---------|------------------------|
| 31:0  | addr_l | r      | 0x0     | Address lower 32 bits. |

The Exception Logging Data 1 Register contains the second word of the data.

| Bit   | Name     | Type   | Reset   | Description            |
|-------|----------|--------|---------|------------------------|
| 31:16 | reserved | r      | 0x0     | Reserved               |
| 15:0  | addr_h   | r      | 0x0     | Address upper 16 bits. |

## The Exception Logging Data 2 Register contains the third word of the data.

| Bit   | Name      | Type   | Reset   | Description   |
|-------|-----------|--------|---------|---------------|
| 31:28 | reserved  | r      | 0x0     | Reserved      |
| 27:16 | routeid   | r      | 0x0     | Route ID.     |
| 15:14 | reserved  | r      | 0x0     | Reserved      |
| 13    | write     | r      | 0x0     | Write.        |
| 12    | read      | r      | 0x0     | Read.         |
| 11    | debug     | r      | 0x0     | Debug.        |
| 10    | cacheable | r      | 0x0     | Cacheable.    |
| 9     | priv      | r      | 0x0     | Priv.         |
| 8     | secure    | r      | 0x0     | Secure.       |
| 7:0   | priv_id   | r      | 0x0     | Priv ID.      |

The Exception Logging Data 3 Register contains the fourth word of the data.

| Bit   | Name     | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:10 | reserved | r      | 0x0     | Reserved      |
| 9:0   | bytecnt  | r      | 0x0     | Byte count.   |

The Exception Logging Pending Set Register allows to set the pend signal.

| Bit   | Name     | Type   | Reset   | Description                                 |
|-------|----------|--------|---------|---------------------------------------------|
| 31:1  | reserved | r      | 0x0     | Reserved                                    |
| 0     | pend_set | rw1ts  | 0x0     | Write a 1 to set the exception pend signal. |

The Exception Logging Pending Clear Register allows to clear the pend signal.

| Bit   | Name     | Type   | Reset   | Description                                   |
|-------|----------|--------|---------|-----------------------------------------------|
| 31:1  | reserved | r      | 0x0     | Reserved                                      |
| 0     | pend_clr | rw1tc  | 0x0     | Write a 1 to clear the exception pend signal. |

## 3.5 IO Coherency Support

The SoC has limited IO Coherency support through the ACP interface of the MPU Cluster. Sending transactions to the ACP interface allows those transactions, outside of the MPU cluster, to directly go through the shared L2 cache controller. There are two types of cache operations supported through ACP: write allocation and write through. Read through ACP interface has no impact on the cache operation. The main function of the ACP interface is to allow write transactions from the SoC side to push data directly into the MPU's L2 cache. Therefore, the MPU can access this data much faster from the L2 cache rather than fetching it from system memory, while still maintaining the cache coherency.

<!-- image -->

[www.ti.com](https://www.ti.com/)

Not all initiators have the capability to send transactions to ACP interface for IO coherency. This feature is limited to a subset of the initiators such as BCDMA, pktDMA, and some high-speed peripherals such as USB and EMMC. The transactions sent to the ACP interface must have the ASEL value set to either 14 or 15.

- Write transactions with ASEL=14 cause MPU L2 cache allocation: for cache warming feature
- Write transactions with ASEL=15 do not cause MPU A53SS L2 cache allocation
- Read transactions with ASEL=14 and 15 do not cause L2 cache allocation
- -All the transactions to ACP port can be protected by firewall if firewall is inserted by the SoC level interconnect

By default, all transactions have ASEL set to zero. For any transactions from pktDMA and BCDMA, the ASEL can be set as part of the DMA configuration. For all other transactions, the ASEL value can be set through QoS MMR. For more details, see Quality of Service (QoS) Block.

Not all initiators have a connection to the ACP interface. MPU A53SS, DebugSS and Security Manager do not have access to ACP interfaces even with the ASEL value set to 14 or 15.

## 3.6 Quality of Service (QoS) Block

CBASS arbitrates the transaction based on priority from high to low. If the transactions going to the same end point have the same priority, then the CBASS uses round robin method for these transactions.

In the CBASS with parallel paths, orderID is used to determine how the transactions are forwarded to those parallel paths. The parallel paths are defined as two target interfaces with the exact same memory map assignment.

By default, all the target interfaces have a certain address assigned and CBASS routes the transactions based on this address. However, some of the special target interfaces can be routed through a different mechanism using the ASEL signal, such as MPU A53SS's ACP interface and PCIe target interfaces.

By default, the majority of the transactions default to the lowest priority level, ASEL value to zero and orderID to zero. The transactions from BCDMA and pktDMA have those attributes as part of the DMA configuration. ASEL value is part of the address information passed to the DMA engine. It is normally specified in descriptors such as host packet descriptor and host buffer descriptor for pktDMA, and Transfer Request (TR) packet descriptor for BCDMA. The priority and orderID information can be configured through each DMA channel's priority control register.

For the rest of the initiators, the CBASS IP provides QoS block to allow the user to program the transaction's attributes such as priority level, ASEL coding and orderID.

The QoS block programming is through CBASS's qos\_regs region. Each initiator, except the BCDMA, pktDMA, and debugss, has an MMR to allow the user to set the priority, ASEL, and orderID value. There is another exception on priority setting. The display IP implements dynamic priority schedule based on the FIFO threshold. The QoS block inside CBASS does not have the ability to overwrite the priority value coming from the display IP.

Section 3.6.2 shows the mapping between initiators and QoS block physical addresses.

Each QoS block has one 4B MAP register per channel that allows the user to program ASEL, orderID, and priority. The first MAP register is at offset 0x100 and the MAP register for channel X is located at offset 0x100+400x. See Section 3.6.1.

For any write to address range 0x4500\_0000 to 0x45FF\_FFFF, it is recommended to read back the value after the write to make sure the write landed. The registers in this regions are mainly for firewall configuration, ISC/DMA credential configuration, QoS MMR configuration.

On QoS MMR configuration, in order to configure certain transaction to be the highest priority, the priority field needs to be set to zero for that transaction. In order to make sure that priority field is indeed to set to zero, the following sequence should be followed:

1. Read the priority field, if it is non-zero value, follow a write to overwrite priority field to be 0x0.

<!-- image -->

2. If read back priority field is zero, write to QoS MMR register to set priority field to be 0x7. Read back the same priority field. If the read back value is 0x7, write to QoS MMR register to set priority field to be 0x0. If the read back value is 0x0, it means this register is not implemented and priority setting is not working.

## 3.6.1 QoS Block MMR

Each QoS block has one 4B MAP register per channel. It defines ASEL, orderID and priority field user can program. The first MAP register is at offset 0x100 and the MAP register for channel X is located at offset 0x100+4*x.

| Bit   | Name      | Type   | Reset   | Description                                                                                                                                                           |
|-------|-----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:30 | reserved  | r      | 0x0     | Reserved                                                                                                                                                              |
| 29:28 | atype     | rw     | 0x0     | atype signal for channel N. 0 = physical. 1 = intermediate. 2 = virtual. 3 = physical with coherence. Keep it as default value. Do not program it to different value. |
| 27:16 | virtid    | rw     | 0x0     | virtid signal for channel N. Shall be 0x0.                                                                                                                            |
| 15    | reserved  | r      | 0x0     | Reserved                                                                                                                                                              |
| 14:12 | epriority | rw     | 0x7     | epriority signal for channel N. 0x7 is the lowest priority, 0x0 is the highest priority.                                                                              |
| 11:8  | asel      | rw     | 0x0     | ASEL signal for channel N. Default to zero. Set to either 0xE or 0xF for IO coherency transactions.                                                                   |
| 7:4   | orderid   | rw     | 0x0     | orderid signal for channel N. Default to zero and keep it to 0x0.                                                                                                     |
| 3     | reserved  | r      | 0x0     | Reserved                                                                                                                                                              |
| 2:0   | qos       | rw     | 0x0     | qos signal for channel N. Not used. No impacted if it is programed to different value.                                                                                |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 3.6.2 QoS Summary Table

| Initiator                                |   QoS Index |   Channel Count | Virtual ID Capable   | Order ID Capable   | Transaction Priority Capable   | Address Type Capable   | Asel Capable   | QoS Block Physical Address   |
|------------------------------------------|-------------|-----------------|----------------------|--------------------|--------------------------------|------------------------|----------------|------------------------------|
| ICSSM0_PR1_MST_VBUSP0                    |          16 |               1 | N                    | Y                  | Y                              | N                      | Y              | 0x45D04000                   |
| ICSSM0_PR1_MST_VBUSP1                    |          17 |               1 | N                    | Y                  | Y                              | N                      | Y              | 0x45D04400                   |
| WKUP_R5FSS0_CPU0_RMST                    |          80 |               1 | N                    | Y                  | Y                              | N                      | Y              | 0x45D14000                   |
| WKUP_R5FSS0_CPU0_WMST                    |          81 |               1 | N                    | Y                  | Y                              | N                      | Y              | 0x45D14400                   |
| WKUP_R5FSS0_CPU0_PMST                    |          82 |               1 | N                    | Y                  | Y                              | N                      | Y              | 0x45D14800                   |
| MCU_M4FSS0_VBUSP_M                       |          96 |               1 | N                    | N                  | Y                              | N                      | Y              | 0x45D18000                   |
| COMPUTE_CLUSTER0_A53_QUAD_WRAP_CBA_AXI_R |         129 |               1 | N                    | Y                  | Y                              | N                      | Y              | 0x45D20400                   |
| COMPUTE_CLUSTER0_A53_QUAD_WRAP_CBA_AXI_W |         130 |               1 | N                    | Y                  | Y                              | N                      | Y              | 0x45D20800                   |
| GPU0_K3_GPU_M_VBUSM_W                    |         131 |               6 | N                    | Y                  | Y                              | N                      | Y              | 0x45D20C00                   |
| GPU0_K3_GPU_M_VBUSM_R                    |         132 |               6 | N                    | Y                  | Y                              | N                      | Y              | 0x45D21000                   |
| DEBUGSS_WRAP0_VBUSMW                     |         134 |               1 | N                    | Y                  | Y                              | N                      | Y              | 0x45D21800                   |
| DEBUGSS_WRAP0_VBUSMR                     |         135 |               1 | N                    | Y                  | Y                              | N                      | Y              | 0x45D21C00                   |
| GICSS0_MEM_WR_VBUSM                      |         136 |               1 | N                    | Y                  | Y                              | N                      | Y              | 0x45D22000                   |
| GICSS0_MEM_RD_VBUSM                      |         137 |               1 | N                    | Y                  | Y                              | N                      | Y              | 0x45D22400                   |
| MMCSD0_EMMCSDSS_RD                       |         138 |               1 | N                    | Y                  | Y                              | N                      | Y              | 0x45D22800                   |
| MMCSD0_EMMCSDSS_WR                       |         139 |               1 | N                    | Y                  | Y                              | N                      | Y              | 0x45D22C00                   |
| MMCSD1_EMMCSDSS_RD                       |         140 |               1 | N                    | Y                  | Y                              | N                      | Y              | 0x45D23000                   |
| MMCSD1_EMMCSDSS_WR                       |         141 |               1 | N                    | Y                  | Y                              | N                      | Y              | 0x45D23400                   |
| MMCSD2_EMMCSDSS_WR                       |         142 |               1 | N                    | Y                  | Y                              | N                      | Y              | 0x45D23800                   |
| MMCSD2_EMMCSDSS_RD                       |         143 |               1 | N                    | Y                  | Y                              | N                      | Y              | 0x45D23C00                   |
| USB0_MSTW0                               |         144 |               1 | N                    | Y                  | Y                              | N                      | Y              | 0x45D24000                   |
| USB0_MSTR0                               |         145 |               1 | N                    | Y                  | Y                              | N                      | Y              | 0x45D24400                   |
| USB1_MSTR0                               |         146 |               1 | N                    | Y                  | Y                              | N                      | Y              | 0x45D24800                   |
| USB1_MSTW0                               |         147 |               1 | N                    | Y                  | Y                              | N                      | Y              | 0x45D24C00                   |
| DSS0_VBUSM_DMA                           |         148 |               4 | N                    | Y                  | N                              | N                      | Y              | 0x45D25000                   |
| SA3_SS0_CTXCACH_EXT_DMA                  |         149 |               1 | N                    | Y                  | Y                              | N                      | Y              | 0x45D25400                   |

## Table 3-3. QoS Summary Table

## 3.7 Route ID

The route ID is used by the interconnect to route return status and data back to the transaction initiator. Each initiator has one or multiple unique route IDs assigned to it. The route ID has no other usage. There are no software controls for the route ID. The initiator-to-route-ID assignment is shown in Section 3.7.1.

## 3.7.1 Route ID Table

| Module Name      | Initiator Interface     | Which CBASS it is connected to   | Route ID    | Physical Address   |
|------------------|-------------------------|----------------------------------|-------------|--------------------|
| COMPUTE_CLUSTER0 | A53_QUAD_WRAP_CBA_AXI_W | CBASS0                           | 0 - 7       | 0x45D20800         |
| COMPUTE_CLUSTER0 | A53_QUAD_WRAP_CBA_AXI_R | CBASS0                           | 16 - 23     | 0x45D20400         |
| GPU0             | K3_GPU_M_VBUSM_W        | CBASS0                           | 64          | 0x45D20C00         |
| GPU0             | K3_GPU_M_VBUSM_R        | CBASS0                           | 65          | 0x45D21000         |
| DSS0             | VBUSM_DMA               | CBASS0                           | 160         | 0x45D25000         |
| MMCSD0           | EMMCSDSS_WR             | CBASS0                           | 256         | 0x45D22C00         |
| MMCSD0           | EMMCSDSS_RD             | CBASS0                           | 257         | 0x45D22800         |
| DEBUGSS_WRAP0    | VBUSMR                  | CBASS0                           | 258         | 0x45D21C00         |
| DEBUGSS_WRAP0    | VBUSMW                  | CBASS0                           | 259         | 0x45D21800         |
| MMCSD1           | EMMCSDSS_WR             | CBASS0                           | 269         | 0x45D23400         |
| MMCSD1           | EMMCSDSS_RD             | CBASS0                           | 270         | 0x45D23000         |
| MMCSD2           | EMMCSDSS_WR             | CBASS0                           | 271         | 0x45D23800         |
| MMCSD2           | EMMCSDSS_RD             | CBASS0                           | 272         | 0x45D23C00         |
| SA3_SS0          | CTXCACH_EXT_DMA         | CBASS0                           | 277         | 0x45D25400         |
| GICSS0           | MEM_WR_VBUSM            | CBASS0                           | 302         | 0x45D22000         |
| GICSS0           | MEM_RD_VBUSM            | CBASS0                           | 303         | 0x45D22400         |
| USB0             | MSTR0                   | CBASS0                           | 304         | 0x45D24400         |
| USB0             | MSTW0                   | CBASS0                           | 305         | 0x45D24000         |
| USB1             | MSTR0                   | CBASS0                           | 306         | 0x45D24800         |
| USB1             | MSTW0                   | CBASS0                           | 307         | 0x45D24C00         |
| ICSSM0           | PR1_MST_VBUSP0          | CBASS_CENTRAL2                   | 456         | 0x45D04000         |
| ICSSM0           | PR1_MST_VBUSP1          | CBASS_CENTRAL2                   | 457         | 0x45D04400         |
| WKUP_R5FSS0      | CPU0_RMST               | WKUP_CBASS0                      | 4088        | 0x45D14000         |
| WKUP_R5FSS0      | CPU0_WMST               | WKUP_CBASS0                      | 4089        | 0x45D14400         |
| WKUP_R5FSS0      | CPU0_PMST               | WKUP_CBASS0                      | 4090        | 0x45D14800         |
| MCU_M4FSS0       | VBUSP_M                 | MCU_CBASS0                       | 4092 - 4095 | 0x45D18000         |

## 3.8 ISC and Firewall

There are two basic building blocks to achieve security isolation on the SoC level: firewall block and ISC block.

## 3.8.1 Initiator-Side Security Controls (ISC)

The purpose of the ISC block is to provide a mechanism to either add or overwrite the attributes of the transaction, such as privID, priv, and secure. Each transaction in the system carries those attributes, either driven internally by the IP, or added/modified by the ISC block for that initiator.

All the transactions coming from pktDMA, BCDMA, and DMSS\_crypto, the privID, priv, and secure attributes are driven internally by the DMA engine. There is no ISC block to override the values for these transactions. For the transactions from pktDMA, BCDMA, and XLCDMA, the secure, priv, and privID values are determined by the credential register for each DMA flow.

Table 3-4. Route ID Table

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

Transactions from all other initiators, attributes can be added or overridden by the ISC block.

The majority of the ISC blocks only contain one region, therefore all the transactions through that ISC block share the same ISC setting. There are a few ISC blocks supporting either multiple channels or multiple regions. The default setting for those ISC blocks with multiple channels, or multiple regions, are the same. However, the transaction attributes can be modified in a finer granularity by utilizing the multiple channel/region mode. If the channel mode is enabled, the starting address and the end address MMRs should be programmed to the starting and end channel number for that ISC region. If the region mode is enabled, the starting and end address MMRs are the address range the transactions are sent to.

Section 3.8.1.1 shows the default setting for privID/priv setting. It is recommended not to change those settings except some specific conditions.

## 3.8.1.1 ISC and Priv-ID

|   Default Priv ID | Inititator       | ISC Interface           |   ISC ID | MMR Base Address   |   Region Count |
|-------------------|------------------|-------------------------|----------|--------------------|----------------|
|                 4 | COMPUTE_CLUSTER0 | A53_QUAD_WRAP_CBA_AXI_R |      129 | 0x45820400         |              1 |
|                 4 | COMPUTE_CLUSTER0 | A53_QUAD_WRAP_CBA_AXI_W |      130 | 0x45820800         |              1 |
|               100 | MCU_M4FSS0       | VBUSP_M                 |       96 | 0x45818000         |              1 |
|               128 | MMCSD0           | EMMCSDSS_RD             |      138 | 0x45822800         |              1 |
|               128 | MMCSD0           | EMMCSDSS_WR             |      139 | 0x45822C00         |              1 |
|               129 | MMCSD1           | EMMCSDSS_RD             |      140 | 0x45823000         |              1 |
|               129 | MMCSD1           | EMMCSDSS_WR             |      141 | 0x45823400         |              1 |
|               130 | MMCSD2           | EMMCSDSS_WR             |      142 | 0x45823800         |              1 |
|               130 | MMCSD2           | EMMCSDSS_RD             |      143 | 0x45823C00         |              1 |
|               138 | ICSSM0           | PR1_MST_VBUSP0          |       16 | 0x45804000         |              1 |
|               138 | ICSSM0           | PR1_MST_VBUSP1          |       17 | 0x45804400         |              1 |
|               152 | SA3_SS0          | CTXCACH_EXT_DMA         |      149 | 0x45825400         |              1 |
|               154 | GICSS0           | MEM_WR_VBUSM            |      136 | 0x45822000         |              1 |
|               154 | GICSS0           | MEM_RD_VBUSM            |      137 | 0x45822400         |              1 |
|               155 | USB0             | MSTW0                   |      144 | 0x45824000         |              1 |
|               155 | USB0             | MSTR0                   |      145 | 0x45824400         |              1 |
|               156 | USB1             | MSTR0                   |      146 | 0x45824800         |              1 |
|               156 | USB1             | MSTW0                   |      147 | 0x45824C00         |              1 |
|               173 | DSS0             | VBUSM_DMA               |      148 | 0x45825000         |              4 |
|               177 | DEBUGSS_WRAP0    | VBUSMW                  |      134 | 0x45821800         |              1 |
|               177 | DEBUGSS_WRAP0    | VBUSMR                  |      135 | 0x45821C00         |              1 |
|               187 | GPU0             | K3_GPU_M_VBUSM_W        |      131 | 0x45820C00         |              6 |
|               187 | GPU0             | K3_GPU_M_VBUSM_R        |      132 | 0x45821000         |              6 |
|               212 | WKUP_R5FSS0      | CPU0_RMST               |       80 | 0x45814000         |              4 |
|               212 | WKUP_R5FSS0      | CPU0_WMST               |       81 | 0x45814400         |              4 |
|               212 | WKUP_R5FSS0      | CPU0_PMST               |       82 | 0x45814800         |              4 |

## 3.8.1.2 ISC Registers

CBASS ISC Registers are described in Table 3-6.

Each ISC block contains a set of MMRs for each region/channel: Control MMR, start address, and end address. If an ISC block is configured to have x region/channels, this ISC block contains x+1 sets of MMRs.

Table 3-5. ISC and Priv-ID

Table 3-6. ISC Registers

| Address Offset         | Register Mnemonic      | Register Name                              |
|------------------------|------------------------|--------------------------------------------|
| (b*0x20), b=0..31      | REGION[b]_CONTROL      | ISC a Region b Control Register            |
| (b*0x20)+0x10, b=0..31 | REGION[b]_START_ADDR_L | ISC a Region b Start Address Low Register  |
| (b*0x20)+0x14, b=0..31 | REGION[b]_START_ADDR_H | ISC a Region b Start Address High Register |
| (b*0x20)+0x18, b=0..31 | REGION[b]_END_ADDR_L   | ISC a Region b End Address Low Register    |
| (b*0x20)+0x1c, b=0..31 | REGION[b]_END_ADDR_H   | ISC a Region b End Address High Register   |

Each ISC can be configured in one of two modes: region mode and channel mode.

When the region mode is configured, the start and end address MMRs shall be programmed with an SoC address range.

When ISC is configured as channel mode, the start and end address MMRs shall be programmed using channel number.

Each region and channel can be configured to determine whether to overwrite or add values for priv, privID, and secure attributes. A default value for the control MMR, located at offset x*0x20, is used so that transactions do not map to a valid region.

The following is the SW sequence to modify the default ISC setting for region/channel b:

- If channel mode is needed, set ch\_mode field to 0x1. Program the start and end address MMRs to be the channel ID
- If region mode is needed, set ch\_mode field to be 0x0. Program the start and the end address MMRs to match the address range.
- Set enable field to be 0xA
- If lock field is set to 0x1, then this control MMR can't be changed until it is reset to 0x0
- PrivID: if the transaction carries privID attribute, ISC can either direct use the privID attribute from the transaction by setting the pass field to 0x0, or overwrite it using the new value define in this control register by setting the pass field to be 0x1. If the transaction does not have privID attribute, the ISC will add the privID to this transaction, regardless of the value in the pass field.
- Secure attribute: the transaction can either be forced to be non-secure mode by setting nonsec field to be 0x1, or force the transaction to be secure by setting sec field to be 0xA, or just pass through the secure attribute if the original transaction carries secure attribute. For an initiator which does not provide secure attributes, it is default set to non-secure.
- Priv attribute: by default priv attribute is not set. ISC can be used to overwrite priv attribute either to be user mode by setting nopri field to 0xF, or supervisor mode by setting priv field to be 0xF

## 3.8.2 Transaction Attributes for BCDMA and PktDMA Transactions

Section 3.6 and Section 3.8.1 provide information on how to set up the attributes on the generic transaction. But the BCDMA and pktDMA transactions do not rely on the ISC block and QoS block to set the transaction attributes. Instead, those attributes are determined by the various DMA configuration registers:

Table 3-7. BCDMA and PktDMA Transaction Attributes

|          | How to configure BCDMA/PktDMA Transactions                                                                                | Link                                  |
|----------|---------------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| ASEL     | descriptors: host packet descriptor and host buffer descriptor for pktDMA and Transfer Request (TR) descriptors for BCDMA | See DMASS Transfer Request Descriptor |
| priority | channel priority control register                                                                                         | See Channel Priority Control Register |
| orderID  | channel priority control register                                                                                         | See Channel Priority Control Register |
| secure   | flow credential registers                                                                                                 | See Flow Credential Register          |
| priv     | flow credential registers                                                                                                 | See Flow Credential Register          |
| privID   | flow credential registers                                                                                                 | See Flow Credential Register          |
| atype    | channel configuration MMR. Fixed to 2b'00                                                                                 | See Flow Credential Register          |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 3.8.3 Firewall Block

There are two types of firewall: region based firewall and channelized firewall.

The channelized firewall is only implemented to protect the registers which control the power domain and LPSC for security enclave. User can't modify the channelized firewall setting.

Region based firewalls are inserted at the target end point in the interconnect. Normally a group of the target interfaces share one region-based firewall. Each region-based firewall has its unique configuration of:

- FWID: this is a unique index of firewall block.
- Number of protected regions: this is to indicate how many protected regions users can define and program
- Memory regions behind this firewall: transactions sent to those memory regions will go through this firewall protection

Majority of the memory regions in the SoC are protected by region-based firewalls, except the public boot ROM, debug cell, and STM.

Section 3.8.3.1 shows the firewall summary on SoC.

## 3.8.3.1 Region Based Firewalls

| IP     | Target           |   Firewall ID |   Number of Priv IDs per Region |   Firewall Regions | Firewall Physical Address   | Instance         | Interface     | Start Address   | End Address   | ASEL Capable   |
|--------|------------------|---------------|---------------------------------|--------------------|-----------------------------|------------------|---------------|-----------------|---------------|----------------|
| CBASS0 | DDR16SS0         |             1 |                               3 |                  8 | 0x45000400                  | DDR16SS0         | SDRAM         | 0x80000000      | 0xFFFFFFFF    | No             |
| CBASS0 | DDR16SS0         |             1 |                               3 |                  8 | 0x45000400                  | DDR16SS0         | SDRAM         | 0x880000000     | 0x8FFFFFFFF   | No             |
| CBASS0 | DDR16SS0         |             1 |                               3 |                  8 | 0x45000400                  | DDR16SS0         | SDRAM         | 0x900000000     | 0x9FFFFFFFF   | No             |
| CBASS0 | COMPUTE_CLUSTER0 |             2 |                               3 |                  8 | 0x45000800                  | COMPUTE_CLUSTER0 |               |                 |               | Yes            |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | ROM_TABLE_0_0 | 0x700000000     | 0x700000FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | RESV0_0       | 0x700001000     | 0x700001FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | CFGAP0        | 0x700002000     | 0x7000020FF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | APBAP0        | 0x700002100     | 0x7000021FF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | AXIAP0        | 0x700002200     | 0x7000022FF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | PWRAP0        | 0x700002300     | 0x7000023FF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | PVIEW0        | 0x700002400     | 0x7000024FF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | JTAGAP0       | 0x700002500     | 0x7000025FF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | SECAP0        | 0x700002600     | 0x7000026FF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | CORTEX0_CFG0  | 0x700002700     | 0x7000027FF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | CORTEX1_CFG0  | 0x700002800     | 0x7000028FF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | CORTEX2_CFG0  | 0x700002900     | 0x7000029FF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | CORTEX3_CFG0  | 0x700002A00     | 0x700002AFF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | CORTEX4_CFG0  | 0x700002B00     | 0x700002BFF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | CORTEX5_CFG0  | 0x700002C00     | 0x700002CFF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | CORTEX6_CFG0  | 0x700002D00     | 0x700002DFF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | CORTEX7_CFG0  | 0x700002E00     | 0x700002EFF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | CORTEX8_CFG0  | 0x700002F00     | 0x700002FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | RESV1_0       | 0x700003000     | 0x700003FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | RESV2_0       | 0x700004000     | 0x702003FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | ROM_TABLE_1_0 | 0x720000000     | 0x720000FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | cscti         | 0x720001000     | 0x720001FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | DRM0          | 0x720002000     | 0x720002FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | RESV3_0       | 0x720003000     | 0x720003FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | CSTPIU0       | 0x720004000     | 0x720004FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | CTF0          | 0x720005000     | 0x720005FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | RESV4_0       | 0x720006000     | 0x721005FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0    |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0    | EXT_APB0      | 0x730000000     | 0x73FFFFFFF   | No             |

Table 3-8. Region Based Firewalls

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

| IP     | Target            |   Firewall ID |   Number of Priv IDs per Region |   Firewall Regions | Firewall Physical Address   | Instance          | Interface     | Start Address   | End Address   | ASEL Capable   |
|--------|-------------------|---------------|---------------------------------|--------------------|-----------------------------|-------------------|---------------|-----------------|---------------|----------------|
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | ROM_TABLE_0_1 | 0x740000000     | 0x740000FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | RESV0_1       | 0x740001000     | 0x740001FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | CFGAP1        | 0x740002000     | 0x7400020FF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | APBAP1        | 0x740002100     | 0x7400021FF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | AXIAP1        | 0x740002200     | 0x7400022FF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | PWRAP1        | 0x740002300     | 0x7400023FF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | PVIEW1        | 0x740002400     | 0x7400024FF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | JTAGAP1       | 0x740002500     | 0x7400025FF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | SECAP1        | 0x740002600     | 0x7400026FF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | CORTEX0_CFG1  | 0x740002700     | 0x7400027FF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | CORTEX1_CFG1  | 0x740002800     | 0x7400028FF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | CORTEX2_CFG1  | 0x740002900     | 0x7400029FF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | CORTEX3_CFG1  | 0x740002A00     | 0x740002AFF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | CORTEX4_CFG1  | 0x740002B00     | 0x740002BFF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | CORTEX5_CFG1  | 0x740002C00     | 0x740002CFF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | CORTEX6_CFG1  | 0x740002D00     | 0x740002DFF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | CORTEX7_CFG1  | 0x740002E00     | 0x740002EFF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | CORTEX8_CFG1  | 0x740002F00     | 0x740002FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | RESV1_1       | 0x740003000     | 0x740003FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | RESV2_1       | 0x740004000     | 0x742003FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | ROM_TABLE_1_1 | 0x760000000     | 0x760000FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | cscti         | 0x760001000     | 0x760001FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | DRM1          | 0x760002000     | 0x760002FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | RESV3_1       | 0x760003000     | 0x760003FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | CSTPIU1       | 0x760004000     | 0x760004FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | CTF1          | 0x760005000     | 0x760005FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | RESV4_1       | 0x760006000     | 0x761005FFF   | No             |
| CBASS0 | DEBUGSS_WRAP0     |             3 |                               3 |                  4 | 0x45000C00                  | DEBUGSS_WRAP0     | EXT_APB1      | 0x770000000     | 0x77FFFFFFF   | No             |
| CBASS0 | PDMA0             |             8 |                               3 |                  8 | 0x45002000                  | PDMA0             | REGS          | 0x00C00000      | 0x00C003FF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_ECC_AGGR_0 | ECCAGGR       | 0x3F005000      | 0x3F0053FF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_INTAGGR_0  | INTAGGR_INTR  | 0x48000000      | 0x480FFFFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_INTAGGR_0  | INTAGGR_IMAP  | 0x48100000      | 0x48103FFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_INTAGGR_0  | INTAGGR_CFG   | 0x48110000      | 0x4811001F    | No             |

## Table 3-8. Region Based Firewalls (continued)

## Table 3-8. Region Based Firewalls (continued)

<!-- image -->

| IP     | Target            |   Firewall ID |   Number of Priv IDs per Region |   Firewall Regions | Firewall Physical Address   | Instance           | Interface       | Start Address   | End Address   | ASEL Capable   |
|--------|-------------------|---------------|---------------------------------|--------------------|-----------------------------|--------------------|-----------------|-----------------|---------------|----------------|
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_INTAGGR_0   | INTAGGR_L2G     | 0x48120000      | 0x481203FF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_PSILCFG_0   | PSILCFG_PROXY   | 0x48130000      | 0x481301FF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_PSILSS_0    | PSILSS_MMRS     | 0x48140000      | 0x48140FFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_INTAGGR_0   | INTAGGR_UNMAP   | 0x48180000      | 0x4819FFFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_INTAGGR_0   | INTAGGR_MCAST   | 0x48210000      | 0x48210FFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_INTAGGR_0   | INTAGGR_GCNTCFG | 0x48220000      | 0x48221FFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_PSILSS_0    | ETLSW_MMRS      | 0x48230000      | 0x48230FFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_RINGACC_0   | RINGACC_GCFG    | 0x48240000 (1)  | 0x482403FF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_SEC_PROXY_0 | SEC_PROXY_MMRS  | 0x48250000      | 0x482500FF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_BCDMA_0     | BCDMA_BCHAN     | 0x48420000      | 0x48421FFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_PKTDMA_0    | PKTDMA_RFLOW    | 0x48430000      | 0x48430FFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_PKTDMA_0    | PKTDMA_TCHAN    | 0x484A0000      | 0x484A1FFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_BCDMA_0     | BCDMA_TCHAN     | 0x484A4000      | 0x484A5FFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_PKTDMA_0    | PKTDMA_RCHAN    | 0x484C0000      | 0x484C1FFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_BCDMA_0     | BCDMA_RCHAN     | 0x484C2000      | 0x484C3FFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_PKTDMA_0    | PKTDMA_GCFG     | 0x485C0000      | 0x485C00FF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_BCDMA_0     | BCDMA_GCFG      | 0x485C0100      | 0x485C01FF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_PKTDMA_0    | PKTDMA_RING     | 0x485E0000      | 0x485EFFFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_BCDMA_0     | BCDMA_RING      | 0x48600000      | 0x48607FFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_RINGACC_0   | RINGACC_RT      | 0x49000000      | 0x493FFFFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_RINGACC_0   | RINGACC_CFG     | 0x49800000      | 0x4983FFFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_INTAGGR_0   | INTAGGR_GCNTRTI | 0x4A000000      | 0x4A0FFFFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_SEC_PROXY_0 | SEC_PROXY_SCFG  | 0x4A400000      | 0x4A47FFFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_SEC_PROXY_0 | SEC_PROXY_RT    | 0x4A600000      | 0x4A67FFFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_PKTDMA_0    | PKTDMA_RCHANRT  | 0x4A800000      | 0x4A81FFFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_BCDMA_0     | BCDMA_RCHANRT   | 0x4A820000      | 0x4A83FFFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_PKTDMA_0    | PKTDMA_TCHANRT  | 0x4AA00000      | 0x4AA1FFFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_BCDMA_0     | BCDMA_TCHANRT   | 0x4AA40000      | 0x4AA5FFFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_PKTDMA_0    | PKTDMA_RINGRT   | 0x4B800000      | 0x4B9FFFFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_BCDMA_0     | BCDMA_RINGRT    | 0x4BC00000      | 0x4BCFFFFF    | No             |
| CBASS0 | DMASS0_ECC_AGGR_0 |             9 |                               3 |                 24 | 0x45002400                  | DMASS0_BCDMA_0     | BCDMA_BCHANRT   | 0x4C000000      | 0x4C01FFFF    | No             |
| CBASS0 | CBASS_DBG0        |            10 |                               3 |                  8 | 0x45002800                  | CBASS_DBG0         | ERR             | 0x00200000      | 0x002003FF    | No             |
| CBASS0 | CBASS_DBG0        |            10 |                               3 |                  8 | 0x45002800                  | PBIST1             | MEM             | 0x00310000      | 0x003103FF    | No             |

<!-- image -->

[www.ti.com](https://www.ti.com/)

| IP     | Target     |   Firewall ID |   Number of Priv IDs per Region |   Firewall Regions | Firewall Physical Address   | Instance                  | Interface                                       | Start Address   | End Address   | ASEL Capable   |
|--------|------------|---------------|---------------------------------|--------------------|-----------------------------|---------------------------|-------------------------------------------------|-----------------|---------------|----------------|
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | COMPUTE_CLUSTER0_PBIS T_0 | PBIST                                           | 0x00330000      | 0x003303FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB0                      | DEBUG_TRACE_MMR_TRACE_VBUSP _USB2SS_DEBUG_TRACE | 0x00703000      | 0x007031FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB1                      | DEBUG_TRACE_MMR_TRACE_VBUSP _USB2SS_DEBUG_TRACE | 0x0070C000      | 0x0070C1FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | A53SS0                    | SS_ECC_AGGR                                     | 0x00718000      | 0x007183FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | A53SS0                    | CORE0_ECC_AGGR                                  | 0x00718400      | 0x007187FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | A53SS0                    | CORE1_ECC_AGGR                                  | 0x00718800      | 0x00718BFF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | A53SS0                    | CORE2_ECC_AGGR                                  | 0x00718C00      | 0x00718FFF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | A53SS0                    | CORE3_ECC_AGGR                                  | 0x00719000      | 0x007193FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | TIMER0                    | CFG                                             | 0x02400000      | 0x024003FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | TIMER1                    | CFG                                             | 0x02410000      | 0x024103FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | TIMER2                    | CFG                                             | 0x02420000      | 0x024203FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | TIMER3                    | CFG                                             | 0x02430000      | 0x024303FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | TIMER4                    | CFG                                             | 0x02440000      | 0x024403FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | TIMER5                    | CFG                                             | 0x02450000      | 0x024503FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | TIMER6                    | CFG                                             | 0x02460000      | 0x024603FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | TIMER7                    | CFG                                             | 0x02470000      | 0x024703FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | RTI0                      | CFG                                             | 0x0E000000      | 0x0E0000FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | RTI1                      | CFG                                             | 0x0E010000      | 0x0E0100FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | RTI2                      | CFG                                             | 0x0E020000      | 0x0E0200FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | RTI3                      | CFG                                             | 0x0E030000      | 0x0E0300FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | RTI15                     | CFG                                             | 0x0E0F0000      | 0x0E0F00FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | DDR16SS0                  | SS_CFG                                          | 0x0F300000      | 0x0F3001FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | DDR16SS0                  | CTLPHY_WRAP_CTL_CFG_CTLCFG                      | 0x0F308000      | 0x0F30FFFF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB0                      | MMR_MMRVBP_USB2SS_CFG                           | 0x0F900000      | 0x0F9007FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB0                      | PHY2                                            | 0x0F908000      | 0x0F9083FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB1                      | MMR_MMRVBP_USB2SS_CFG                           | 0x0F910000      | 0x0F9107FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB1                      | PHY2                                            | 0x0F918000      | 0x0F9183FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB0                      | ECC_AGGR_CFG                                    | 0x0F980000      | 0x0F9803FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB1                      | ECC_AGGR_CFG                                    | 0x0F990000      | 0x0F9903FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | GPU0                      | RGX_CR                                          | 0x0FD00000      | 0x0FD1FFFF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | ELM0                      | MEM                                             | 0x25010000      | 0x25010FFF    | No             |

## Table 3-8. Region Based Firewalls (continued)

## Table 3-8. Region Based Firewalls (continued)

<!-- image -->

| IP     | Target     |   Firewall ID |   Number of Priv IDs per Region |   Firewall Regions | Firewall Physical Address   | Instance   | Interface                                         | Start Address   | End Address   | ASEL Capable   |
|--------|------------|---------------|---------------------------------|--------------------|-----------------------------|------------|---------------------------------------------------|-----------------|---------------|----------------|
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | DPHY_RX0   | VBUS2APB_WRAP_VBUSP_K3_DPHY_ RX                   | 0x30110000      | 0x30110FFF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | DPHY_RX0   | MMR_SLV_K3_DPHY_WRAP                              | 0x30111000      | 0x301110FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB0       | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_CAP        | 0x31000000      | 0x3100001F    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB0       | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_OPER       | 0x31000020      | 0x3100005F    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB0       | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_PORT       | 0x31000420      | 0x3100043F    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB0       | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_RUNTIME    | 0x31000440      | 0x3100045F    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB0       | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_INTR       | 0x31000460      | 0x3100049F    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB0       | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_DB         | 0x31000560      | 0x3100075F    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB0       | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_EXTCAP     | 0x31000960      | 0x3100096F    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB0       | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_SUPPRTCAP2 | 0x31000970      | 0x3100097F    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB0       | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_SUPPRTCAP3 | 0x31000980      | 0x3100099F    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB0       | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_GBL        | 0x3100C100      | 0x3100C8FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB0       | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_DEV        | 0x3100C700      | 0x3100CEFF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB0       | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_LINK       | 0x3100D000      | 0x3100D07F    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB0       | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_DEBUG      | 0x3100D800      | 0x3100D9FF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB0       | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_DEBUG_RAM0 | 0x31040000      | 0x3104FFFF    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB1       | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_CAP        | 0x31100000      | 0x3110001F    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB1       | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_OPER       | 0x31100020      | 0x3110005F    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB1       | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_PORT       | 0x31100420      | 0x3110043F    | No             |
| CBASS0 | CBASS_DBG0 |            10 |                               3 |                  8 | 0x45002800                  | USB1       | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_RUNTIME    | 0x31100440      | 0x3110045F    | No             |

<!-- image -->

[www.ti.com](https://www.ti.com/)

| IP     | Target       |   Firewall ID |   Number of Priv IDs per Region |   Firewall Regions | Firewall Physical Address   | Instance     | Interface                                         | Start Address   | End Address   | ASEL Capable   |
|--------|--------------|---------------|---------------------------------|--------------------|-----------------------------|--------------|---------------------------------------------------|-----------------|---------------|----------------|
| CBASS0 | CBASS_DBG0   |            10 |                               3 |                  8 | 0x45002800                  | USB1         | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_INTR       | 0x31100460      | 0x3110049F    | No             |
| CBASS0 | CBASS_DBG0   |            10 |                               3 |                  8 | 0x45002800                  | USB1         | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_DB         | 0x31100560      | 0x3110075F    | No             |
| CBASS0 | CBASS_DBG0   |            10 |                               3 |                  8 | 0x45002800                  | USB1         | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_EXTCAP     | 0x31100960      | 0x3110096F    | No             |
| CBASS0 | CBASS_DBG0   |            10 |                               3 |                  8 | 0x45002800                  | USB1         | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_SUPPRTCAP2 | 0x31100970      | 0x3110097F    | No             |
| CBASS0 | CBASS_DBG0   |            10 |                               3 |                  8 | 0x45002800                  | USB1         | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_SUPPRTCAP3 | 0x31100980      | 0x3110099F    | No             |
| CBASS0 | CBASS_DBG0   |            10 |                               3 |                  8 | 0x45002800                  | USB1         | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_GBL        | 0x3110C100      | 0x3110C8FF    | No             |
| CBASS0 | CBASS_DBG0   |            10 |                               3 |                  8 | 0x45002800                  | USB1         | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_DEV        | 0x3110C700      | 0x3110CEFF    | No             |
| CBASS0 | CBASS_DBG0   |            10 |                               3 |                  8 | 0x45002800                  | USB1         | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_LINK       | 0x3110D000      | 0x3110D07F    | No             |
| CBASS0 | CBASS_DBG0   |            10 |                               3 |                  8 | 0x45002800                  | USB1         | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_DEBUG      | 0x3110D800      | 0x3110D9FF    | No             |
| CBASS0 | CBASS_DBG0   |            10 |                               3 |                  8 | 0x45002800                  | USB1         | VBP2AHB_WRAP_CONTROLLER_VBP _USB3_CORE_DEBUG_RAM0 | 0x31140000      | 0x3114FFFF    | No             |
| CBASS0 | CBASS_DBG0   |            10 |                               3 |                  8 | 0x45002800                  | PBIST0       | MEM                                               | 0x3F110000      | 0x3F1103FF    | No             |
| CBASS0 | CBASS_MCASP0 |            11 |                               3 |                 16 | 0x45002C00                  | CBASS_MCASP0 | ERR                                               | 0x00240000      | 0x002403FF    | No             |
| CBASS0 | CBASS_MCASP0 |            11 |                               3 |                 16 | 0x45002C00                  | CPSW0        | ECC                                               | 0x00704000      | 0x007043FF    | No             |
| CBASS0 | CBASS_MCASP0 |            11 |                               3 |                 16 | 0x45002C00                  | MMCSD0       | ECC_AGGR_RXMEM                                    | 0x00706000      | 0x007063FF    | No             |
| CBASS0 | CBASS_MCASP0 |            11 |                               3 |                 16 | 0x45002C00                  | MMCSD0       | ECC_AGGR_TXMEM                                    | 0x00707000      | 0x007073FF    | No             |
| CBASS0 | CBASS_MCASP0 |            11 |                               3 |                 16 | 0x45002C00                  | MMCSD1       | ECC_AGGR_RXMEM                                    | 0x00708000      | 0x007083FF    | No             |
| CBASS0 | CBASS_MCASP0 |            11 |                               3 |                 16 | 0x45002C00                  | MMCSD1       | ECC_AGGR_TXMEM                                    | 0x00709000      | 0x007093FF    | No             |
| CBASS0 | CBASS_MCASP0 |            11 |                               3 |                 16 | 0x45002C00                  | MMCSD2       | ECC_AGGR_TXMEM                                    | 0x0070A000      | 0x0070A3FF    | No             |
| CBASS0 | CBASS_MCASP0 |            11 |                               3 |                 16 | 0x45002C00                  | MMCSD2       | ECC_AGGR_RXMEM                                    | 0x0070B000      | 0x0070B3FF    | No             |
| CBASS0 | CBASS_MCASP0 |            11 |                               3 |                 16 | 0x45002C00                  | CSI_RX_IF0   | ECC_AGGR_CFG                                      | 0x0070E000      | 0x0070E3FF    | No             |
| CBASS0 | CBASS_MCASP0 |            11 |                               3 |                 16 | 0x45002C00                  | FSS0_OSPI_0  | OSPI0_ECC_AGGR                                    | 0x00716000      | 0x007163FF    | No             |
| CBASS0 | CBASS_MCASP0 |            11 |                               3 |                 16 | 0x45002C00                  | GICSS0       | GIC_TRANSLATER                                    | 0x01000000      | 0x013FFFFF    | No             |
| CBASS0 | CBASS_MCASP0 |            11 |                               3 |                 16 | 0x45002C00                  | GICSS0       | GIC                                               | 0x01800000      | 0x018FFFFF    | No             |
| CBASS0 | CBASS_MCASP0 |            11 |                               3 |                 16 | 0x45002C00                  | CPSW0        | NUSS                                              | 0x08000000      | 0x081FFFFF    | No             |
| CBASS0 | CBASS_MCASP0 |            11 |                               3 |                 16 | 0x45002C00                  | MMCSD1       | CTL_CFG                                           | 0x0FA00000      | 0x0FA00FFF    | No             |
| CBASS0 | CBASS_MCASP0 |            11 |                               3 |                 16 | 0x45002C00                  | MMCSD1       | SS_CFG                                            | 0x0FA08000      | 0x0FA083FF    | No             |
| CBASS0 | CBASS_MCASP0 |            11 |                               3 |                 16 | 0x45002C00                  | MMCSD0       | CTL_CFG                                           | 0x0FA10000      | 0x0FA10FFF    | No             |

## Table 3-8. Region Based Firewalls (continued)

## Table 3-8. Region Based Firewalls (continued)

<!-- image -->

| IP          | Target            |   Firewall ID |   Number of Priv IDs per Region |   Firewall Regions | Firewall Physical Address   | Instance           | Interface                       | Start Address   | End Address   | ASEL Capable   |
|-------------|-------------------|---------------|---------------------------------|--------------------|-----------------------------|--------------------|---------------------------------|-----------------|---------------|----------------|
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | MMCSD0             | SS_CFG                          | 0x0FA18000      | 0x0FA183FF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | MMCSD2             | CTL_CFG                         | 0x0FA20000      | 0x0FA20FFF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | MMCSD2             | SS_CFG                          | 0x0FA28000      | 0x0FA283FF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | FSS0               | CFG                             | 0x0FC00000      | 0x0FC000FF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | FSS0_FSAS_0        | FSAS_CFG                        | 0x0FC10000      | 0x0FC100FF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | FSS0_FSAS_0        | OTFA_CFG                        | 0x0FC20000      | 0x0FC20FFF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | FSS0_OSPI_0        | OSPI0_CTRL                      | 0x0FC40000      | 0x0FC400FF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | FSS0_OSPI_0        | OSPI0_SS_CFG                    | 0x0FC44000      | 0x0FC441FF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | CSI_RX_IF0         | CP_INTD_CFG_INTD_CFG            | 0x30100000      | 0x30100FFF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | CSI_RX_IF0         | VBUS2APB_WRAP_VBUSP_APB_CSI2 RX | 0x30101000      | 0x30101FFF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | CSI_RX_IF0         | RX_SHIM_VBUSP_MMR_CSI2RXIF      | 0x30102000      | 0x30102FFF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | DSS0               | COMMON                          | 0x30200000      | 0x30200FFF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | DSS0               | COMMON1                         | 0x30201000      | 0x30201FFF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | DSS0               | VIDL1                           | 0x30202000      | 0x30202FFF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | DSS0               | VID                             | 0x30206000      | 0x30206FFF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | DSS0               | OVR1                            | 0x30207000      | 0x30207FFF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | DSS0               | OVR2                            | 0x30208000      | 0x30208FFF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | DSS0               | VP1                             | 0x3020A000      | 0x3020AFFF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | DSS0               | VP2                             | 0x3020B000      | 0x3020BFFF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | GPU_WS_BW_LIMITER3 | REGS                            | 0x30400000      | 0x30400FFF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | GPU_RS_BW_LIMITER2 | REGS                            | 0x30401000      | 0x30401FFF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | A53_WS_BW_LIMITER1 | REGS                            | 0x30402000      | 0x30402FFF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | A53_RS_BW_LIMITER0 | REGS                            | 0x30403000      | 0x30403FFF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | CBASS0             | ERR                             | 0x3A000000      | 0x3A0003FF    | No             |
| CBASS0      | CBASS_MCASP0      |            11 |                               3 |                 16 | 0x45002C00                  | GICSS0             | REGS                            | 0x3F004000      | 0x3F0043FF    | No             |
| WKUP_CBASS0 | WKUP_R5FSS0_CORE0 |            32 |                               3 |                  4 | 0x45008000                  | WKUP_R5FSS0_CORE0  | CORE0_ICACHE                    | 0x74000000      | 0x747FFFFF    | No             |
| WKUP_CBASS0 | WKUP_R5FSS0_CORE0 |            32 |                               3 |                  4 | 0x45008000                  | WKUP_R5FSS0_CORE0  | CORE0_DCACHE                    | 0x74800000      | 0x74FFFFFF    | No             |
| WKUP_CBASS0 | WKUP_R5FSS0_CORE0 |            32 |                               3 |                  4 | 0x45008000                  | WKUP_R5FSS0_CORE0  | CORE0_ATCM                      | 0x78000000      | 0x78007FFF    | No             |
| WKUP_CBASS0 | WKUP_R5FSS0_CORE0 |            32 |                               3 |                  4 | 0x45008000                  | WKUP_R5FSS0_CORE0  | CORE0_BTCM                      | 0x78100000      | 0x78107FFF    | No             |
| WKUP_CBASS0 | PSRAMECC0         |            33 |                               3 |                 16 | 0x45008400                  | PSRAMECC0          | RAM                             | 0x00000000      | 0x000003FF    | No             |
| WKUP_CBASS0 | WKUP_GTC0         |            34 |                               3 |                  8 | 0x45008800                  | WKUP_GTC0          | CFG0                            | 0x00A80000      | 0x00A803FF    | No             |
| WKUP_CBASS0 | WKUP_GTC0         |            34 |                               3 |                  8 | 0x45008800                  | WKUP_GTC0          | CFG1                            | 0x00A90000      | 0x00A93FFF    | No             |
| WKUP_CBASS0 | WKUP_GTC0         |            34 |                               3 |                  8 | 0x45008800                  | WKUP_GTC0          | CFG2                            | 0x00AA0000      | 0x00AA3FFF    | No             |

<!-- image -->

[www.ti.com](https://www.ti.com/)

| IP              | Target        |   Firewall ID |   Number of Priv IDs per Region |   Firewall Regions | Firewall Physical Address   | Instance            | Interface           | Start Address   | End Address   | ASEL Capable   |
|-----------------|---------------|---------------|---------------------------------|--------------------|-----------------------------|---------------------|---------------------|-----------------|---------------|----------------|
| WKUP_CBASS0     | WKUP_GTC0     |            34 |                               3 |                  8 | 0x45008800                  | WKUP_GTC0           | CFG3                | 0x00AB0000      | 0x00AB3FFF    | No             |
| WKUP_CBASS0     | WKUP_GTC0     |            34 |                               3 |                  8 | 0x45008800                  | WKUP_VTM0           | VTM_CFG1            | 0x00B00000      | 0x00B003FF    | No             |
| WKUP_CBASS0     | WKUP_GTC0     |            34 |                               3 |                  8 | 0x45008800                  | WKUP_VTM0           | VTM_CFG2            | 0x00B01000      | 0x00B013FF    | No             |
| WKUP_CBASS0     | WKUP_GTC0     |            34 |                               3 |                  8 | 0x45008800                  | WKUP_VTM0           | ECCAGGR_CFG         | 0x00B02000      | 0x00B023FF    | No             |
| WKUP_CBASS0     | WKUP_GTC0     |            34 |                               3 |                  8 | 0x45008800                  | WKUP_RTI0           | CFG                 | 0x2B000000      | 0x2B0000FF    | No             |
| WKUP_CBASS0     | WKUP_GTC0     |            34 |                               3 |                  8 | 0x45008800                  | WKUP_RTCSS0         | RTC                 | 0x2B1F0000      | 0x2B1F007F    | No             |
| WKUP_CBASS0     | WKUP_GTC0     |            34 |                               3 |                  8 | 0x45008800                  | WKUP_I2C0           | CFG                 | 0x2B200000      | 0x2B2000FF    | No             |
| WKUP_CBASS0     | WKUP_GTC0     |            34 |                               3 |                  8 | 0x45008800                  | WKUP_UART0          | MEM                 | 0x2B300000      | 0x2B3001FF    | No             |
| WKUP_CBASS0     | WKUP_GTC0     |            34 |                               3 |                  8 | 0x45008800                  | WKUP_CBASS0         | ERR                 | 0x2B400000      | 0x2B4003FF    | No             |
| WKUP_CBASS0     | WKUP_GTC0     |            34 |                               3 |                  8 | 0x45008800                  | WKUP_PBIST0         | MEM                 | 0x2B500000      | 0x2B5003FF    | No             |
| WKUP_CBASS0     | WKUP_GTC0     |            34 |                               3 |                  8 | 0x45008800                  | WKUP_ECC_AGGR0      | REGS                | 0x2B600000      | 0x2B6003FF    | No             |
| WKUP_CBASS0     | WKUP_GTC0     |            34 |                               3 |                  8 | 0x45008800                  | WKUP_R5FSS0_COMMON0 | EVNT_BUS_VBUSP_MMRS | 0x3C018000      | 0x3C0180FF    | No             |
| WKUP_CBASS0     | WKUP_GTC0     |            34 |                               3 |                  8 | 0x45008800                  | WKUP_R5FSS0_COMMON0 | CORE0_ECC_AGGR      | 0x3F00D000      | 0x3F00D3FF    | No             |
| WKUP_CBASS0     | WKUP_GTC0     |            34 |                               3 |                  8 | 0x45008800                  | WKUP_CTRL_MMR0      | CFG0                | 0x43000000      | 0x4301FFFF    | No             |
| WKUP_CBASS0     | WKUP_PSC0     |            35 |                               3 |                 16 | 0x45008C00                  | WKUP_PSC0           | psc                 | 0x04000000      | 0x04000FFF    | No             |
| CBASS_CENTRAL 2 | PSRAMECC_16K0 |            64 |                               3 |                  4 | 0x45010000                  | PSRAMECC_16K0       | RAM                 | 0x70000000      | 0x7000FFFF    | No             |
| CBASS_CENTRAL 2 | MCU_TIMEOUT0  |            65 |                               3 |                  8 | 0x45010400                  | MCU_TIMEOUT0        | CFG                 | 0x04300000      | 0x043003FF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0     |            66 |                               3 |                  4 | 0x45010800                  | CBASS_FW0           | ERR                 | 0x00220000      | 0x002203FF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0     |            66 |                               3 |                  4 | 0x45010800                  | CBASS_IPCSS0        | ERR                 | 0x00230000      | 0x002303FF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0     |            66 |                               3 |                  4 | 0x45010800                  | SA3_SS0_SA_UL_0     | ECC_AGGR            | 0x00712000      | 0x007123FF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0     |            66 |                               3 |                  4 | 0x45010800                  | MAILBOX0_CLUSTER_0  | REGS0               | 0x29000000      | 0x290001FF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0     |            66 |                               3 |                  4 | 0x45010800                  | SPINLOCK0           | REGS                | 0x2A000000      | 0x2A007FFF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0     |            66 |                               3 |                  4 | 0x45010800                  | ICSSM0              | DRAM0_SLV_RAM       | 0x30040000      | 0x30041FFF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0     |            66 |                               3 |                  4 | 0x45010800                  | ICSSM0              | DRAM1_SLV_RAM       | 0x30042000      | 0x30043FFF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0     |            66 |                               3 |                  4 | 0x45010800                  | ICSSM0              | RAT_SLICE0_CFG      | 0x30048000      | 0x30048FFF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0     |            66 |                               3 |                  4 | 0x45010800                  | ICSSM0              | RAT_SLICE1_CFG      | 0x30049000      | 0x30049FFF    | No             |

## Table 3-8. Region Based Firewalls (continued)

## Table 3-8. Region Based Firewalls (continued)

<!-- image -->

| IP              | Target    |   Firewall ID |   Number of Priv IDs per Region |   Firewall Regions | Firewall Physical Address   | Instance       | Interface                           | Start Address   | End Address   | ASEL Capable   |
|-----------------|-----------|---------------|---------------------------------|--------------------|-----------------------------|----------------|-------------------------------------|-----------------|---------------|----------------|
| CBASS_CENTRAL 2 | CBASS_FW0 |            66 |                               3 |                  4 | 0x45010800                  | ICSSM0         | RAM_SLV_RAM                         | 0x30050000      | 0x30057FFF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0 |            66 |                               3 |                  4 | 0x45010800                  | ICSSM0         | pr1_icss_intc_intc_slv              | 0x30060000      | 0x30061FFF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0 |            66 |                               3 |                  4 | 0x45010800                  | ICSSM0         | PR1_PDSP0_IRAM                      | 0x30062000      | 0x300620FF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0 |            66 |                               3 |                  4 | 0x45010800                  | ICSSM0         | PR1_PDSP0_IRAM_DEBUG                | 0x30062400      | 0x300624FF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0 |            66 |                               3 |                  4 | 0x45010800                  | ICSSM0         | PR1_PDSP1_IRAM                      | 0x30064000      | 0x300640FF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0 |            66 |                               3 |                  4 | 0x45010800                  | ICSSM0         | PR1_PDSP1_IRAM_DEBUG                | 0x30064400      | 0x300644FF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0 |            66 |                               3 |                  4 | 0x45010800                  | ICSSM0         | PR1_PROTECT_SLV                     | 0x30064C00      | 0x30064CFF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0 |            66 |                               3 |                  4 | 0x45010800                  | ICSSM0         | PR1_CFG_SLV                         | 0x30066000      | 0x300661FF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0 |            66 |                               3 |                  4 | 0x45010800                  | ICSSM0         | pr1_icss_uart_uart_slv              | 0x30068000      | 0x3006803F    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0 |            66 |                               3 |                  4 | 0x45010800                  | ICSSM0         | PR1_IEP0_SLV                        | 0x3006E000      | 0x3006EFFF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0 |            66 |                               3 |                  4 | 0x45010800                  | ICSSM0         | PR1_ICSS_ECAP0_ECAP_SLV             | 0x30070000      | 0x300700FF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0 |            66 |                               3 |                  4 | 0x45010800                  | ICSSM0         | PR1_MII_RT_PR1_MII_RT_CFG           | 0x30072000      | 0x300720FF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0 |            66 |                               3 |                  4 | 0x45010800                  | ICSSM0         | PR1_MDIO_V1P7_MDIO                  | 0x30072400      | 0x300724FF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0 |            66 |                               3 |                  4 | 0x45010800                  | ICSSM0         | PR1_MII_RT_PR1_MII_RT_G_CFG_RE GS_G | 0x30073000      | 0x30073FFF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0 |            66 |                               3 |                  4 | 0x45010800                  | ICSSM0         | PR1_PDSP0_IRAM_RAM                  | 0x30074000      | 0x30077FFF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0 |            66 |                               3 |                  4 | 0x45010800                  | ICSSM0         | PR1_PDSP1_IRAM_RAM                  | 0x30078000      | 0x3007BFFF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0 |            66 |                               3 |                  4 | 0x45010800                  | PSRAMECC_16K0  | REGS                                | 0x3F001000      | 0x3F0013FF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0 |            66 |                               3 |                  4 | 0x45010800                  | ICSSM0         | ECC_AGGR                            | 0x3F00C000      | 0x3F00C3FF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0 |            66 |                               3 |                  4 | 0x45010800                  | ECC_AGGR0      | REGS                                | 0x3F00F000      | 0x3F00F3FF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0 |            66 |                               3 |                  4 | 0x45010800                  | CBASS_CENTRAL2 | ERR                                 | 0x3F012000      | 0x3F0123FF    | No             |

<!-- image -->

[www.ti.com](https://www.ti.com/)

| IP              | Target              |   Firewall ID |   Number of Priv IDs per Region |   Firewall Regions | Firewall Physical Address   | Instance            | Interface                 | Start Address   | End Address   | ASEL Capable   |
|-----------------|---------------------|---------------|---------------------------------|--------------------|-----------------------------|---------------------|---------------------------|-----------------|---------------|----------------|
| CBASS_CENTRAL 2 | CBASS_FW0           |            66 |                               3 |                  4 | 0x45010800                  | SA3_SS0_SA_UL_0     | REGS                      | 0x40900000      | 0x40900FFF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0           |            66 |                               3 |                  4 | 0x45010800                  | SA3_SS0_SA_UL_0     | MMRA                      | 0x40901000      | 0x409011FF    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0           |            66 |                               3 |                  4 | 0x45010800                  | SA3_SS0_SA_UL_0     | EIP_76                    | 0x40910000      | 0x4091007F    | No             |
| CBASS_CENTRAL 2 | CBASS_FW0           |            66 |                               3 |                  4 | 0x45010800                  | SA3_SS0_SA_UL_0     | EIP_29T2                  | 0x40920000      | 0x4092FFFF    | No             |
| MSMC            | PSC0                |           128 |                               3 |                  5 | 0x45020000                  | PSC0                | psc                       | 0x00400A6C      | 0x00400A6F    | No             |
| MSMC            | PSC0                |           128 |                               3 |                  5 | 0x45020000                  | PSC0                | psc                       | 0x00400A74      | 0x00400A77    | No             |
| MSMC            | PSC0                |           128 |                               3 |                  5 | 0x45020000                  | PSC0                | psc                       | 0x00400A78      | 0x00400A7B    | No             |
| MSMC            | PSC0                |           128 |                               3 |                  5 | 0x45020000                  | PSC0                | psc                       | 0x00400A7C      | 0x00400A7F    | No             |
| MSMC            | PSC0                |           128 |                               3 |                  5 | 0x45020000                  | PSC0                | psc                       | 0x00400A80      | 0x00400A83    | No             |
| CBASS_IPCSS0    | DMASS0_SEC_PROXY_0  |           160 |                               3 |                  8 | 0x45028000                  | DMASS0_SEC_PROXY_0  | SEC_PROXY_SRC_TARGET_DATA | 0x4D000000      | 0x4D07FFFF    | No             |
| CBASS_IPCSS0    | SA3_SS0_SEC_PROXY_0 |           161 |                               3 |                  8 | 0x45028400                  | SA3_SS0_SEC_PROXY_0 | SEC_PROXY_SRC_TARGET_DATA | 0x43600000      | 0x4360FFFF    | No             |

## Table 3-8. Region Based Firewalls (continued)

(1) This region is used by DMSS to flush any in flight data during a channel teardown. It is a requirement that this firewall be configured to allow write access by DMSS initiators.

## 3.8.3.2 Region Based Firewall Programming

Each firewall block can be configured to support multiple regions and each region can be configured individually. See Section 3.8.3.1.

<!-- image -->