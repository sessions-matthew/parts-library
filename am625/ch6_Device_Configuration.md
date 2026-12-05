Device Configuration www.ti.com

## Chapter 6 Device Configuration

<!-- image -->

This chapter describes the device configuration details including information related to Control MMR's, Power, Reset, and Clocking.

| 6.1 Memory Mapped Control Register Modules (CTRL_MMR) ...................................................................................493                                            |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 6.2 Power .........................................................................................................................................................................500  |
| 6.3 Reset ..........................................................................................................................................................................536 |
| 6.4 Clocking .....................................................................................................................................................................579   |

<!-- image -->

## 6.1 Memory Mapped Control Register Modules (CTRL\_MMR)

This chapter covers three categories of device level control register modules:

- General-Purpose Control Register Modules
- Pad Configuration Register Modules
- Security Control Register Modules

Each category of module is described in its own section, along with detailed register descriptions for each module.

## 6.1.1 General Purpose Control Register Modules

The following sections describe the CTRL\_MMR0 and PADCFG\_CTRL0\_CFG0 modules.

## 6.1.1.1 General Purpose Control Register Modules Overview

There are three General Purpose Control Register Modules on the Device:

- CTRL\_MMR0 for the MAIN domain
- WKUP\_CTRL\_MMR0 for the WKUP domain
- MCU\_CTRL\_MMR0 shared between the WKUP and MCU domains, with Parity Protection.

## Note

Some features may not be available. See Module Integration for more information.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 6.1.1.2 General Purpose Control Register Modules Functional Description

## 6.1.1.2.1 Description for General Purpose Control Register Module Register Types

The following sub-sections provide summary and description for most of the registers which are part of the CTRL\_MMR0, WKUP\_CTRL\_MMR0 and MCU\_CTRL\_MMR0 modules memory spaces. The rest of the registers are described in the corresponding chapters where the functionality associated with particular register is covered in more detail.

## 6.1.1.2.1.1 Register Partitions

The CTRL\_MMR0 memory space is divided into the partitions shown in Table 6-1.

Table 6-1. CTRL\_MMR0 Register Partitions

| Partition (1)   | Description                        | Proxy0 Offset Range   | Proxy1 Offset Range   |
|-----------------|------------------------------------|-----------------------|-----------------------|
| Partition 0     | General configuration and IPC regs | 0000h to 1FFFh        | 2000h to 3FFFh        |
| Partition 1     | IP control/status regs             | 4000h to 5FFFh        | 6000h to 7FFFh        |
| Partition 2     | Clock control/status regs          | 8000h to 9FFFh        | A000h to BFFFh        |
| Partition 6     | Power and reset control and status | 1 8000h to 1 9FFFh    | 1 A000h to 1 BFFFh    |

The MCU\_CTRL\_MMR0 memory space is divided into the partitions shown in Table 6-2.

Table 6-2. MCU\_CTRL\_MMR0 Register Partitions

| Partition (1)   | Description                               | Proxy0 Offset Range   | Proxy1 Offset Range   |
|-----------------|-------------------------------------------|-----------------------|-----------------------|
| Partition 0     | General configuration and IPC regs        | 0000h to 1FFFh        | 2000h to 3FFFh        |
| Partition 1     | IP control/status regs                    | 4000h to 5FFFh        | 6000h to 7FFFh        |
| Partition 2     | Clock control/status regs                 | 8000h to 9FFFh        | A000h to BFFFh        |
| Partition 3     | BIST control/status regs                  | C000h to DFFFh        | E000h to FFFFh        |
| Partition 4     | Verification and test/control status regs | 1 0000h to 1 1FFFh    | 1 2000h to 1 3FFFh    |
| Partition 6     | Power and reset control and status        | 1 8000h to 1 9FFFh    | 1 A000h to 1 BFFFh    |

The WKUP\_CTRL\_MMR0 memory space is divided into the partitions shown in Table 6-3.

Table 6-3. WKUP\_CTRL\_MMR0 Register Partitions

| Partition (1)   | Description                               | Proxy0 Offset Range   | Proxy1 Offset Range   |
|-----------------|-------------------------------------------|-----------------------|-----------------------|
| Partition 0     | General configuration and IPC regs        | 0000h to 1FFFh        | 2000h to 3FFFh        |
| Partition 1     | IP control/status regs                    | 4000h to 5FFFh        | 6000h to 7FFFh        |
| Partition 2     | Clock control/status regs                 | 8000h to 9FFFh        | A000h to BFFFh        |
| Partition 3     | EFUSE CRC status regs                     | C000h to DFFFh        | E000h to FFFFh        |
| Partition 4     | Verification and test control/status regs | 1 0000h to 1 1FFFh    | 1 2000h to 1 3FFFh    |
| Partition 5     | DDR frequency Control                     | 1 4000h to 1 5FFFh    | 1 6000h to 1 7FFFh    |
| Partition 6     | Power and reset control and status        | 1 8000h to 1 9FFFh    | 1 A000h to 1 BFFFh    |
| Partition 7     | Backup Data for Deep Sleep                | 1 C000h to 1 DFFFh    | 1 E000h to 1 FFFFh    |

## 6.1.1.2.1.2 Pad Configuration Registers

The pad configuration registers are used to configure most of the device pads. Each pad configuration register is associated with one pad and has bits as described in Pad Configuration Register Functional Description .

Many of the device pads support pad multiplexing. This means that their function can be independently chosen from two or more options. The selection of functions available on each pad is enumerated in table 'Pin Multiplexing' of the device-specific Datasheet. The desired function is selected via the MUXMODE field of the associated pad configuration register.

<!-- image -->

The PADCFG\_CTRL0\_MMR\_CFG0\_PADCONFIGx registers control the signal multiplexing of modules in the device MAIN domain.

## Note

It is recommended to first configure the PADCONFIG and debounce, as well as the debounce counter values in the SoC MMR, prior to enabling the IP.

## 6.1.1.2.1.3 Kick Protection Registers

There are Kick and Proxy registers associated with each CTRL\_MMR register partition. This section describes the Kick registers. For information about the Proxy registers see Proxy Addressing Registers.

The Kick registers provide a protection mechanism which prevents spurious writes from changing the values of its registers. The LOCKi\_KICK0 and LOCKi\_KICK1 registers are used for this purpose. A write is required first to the LOCKi\_KICK0[31-1] KEY field and then to the LOCKi\_KICK1[31-0] KEY field with exact data values to unlock the protection mechanism. Once released then all registers within Partition "i" having write permissions can be written to. The read only registers are still read only. An indication for unlocked Partition "i" is when the LOCKi\_KICK0[0] UNLOCKED bit is set to 1h. When the protection mechanism is locked (indicated by LOCKi\_KICK0[0] UNLOCKED = 0h) none of the registers within Partition "i" can be written to. They can only be read..

The key values for all partitions are:

- LOCKi\_KICK0 Key: 68EF 3490h
- LOCKi\_KICK1 Key: D172 BC5Ah

See Kick Protection Registers for Partition Unlock Values.

Writing any other data value to either of these registers locks the protection mechanism and blocks any writes to the registers that reside in Partition "i".

## Note

In order to ensure that all registers from all partitions are write protected, software must always re-lock the protection mechanism after completing the register writes.

## 6.1.1.2.1.4 I/O Debounce Control Registers

Some device pads have debounce logic. The following MCU\_CTRL\_MMR0 registers are used to configure the debounce period as shown in Table 6-4.

## Table 6-4. Debounce period

| MCU_CTRL_MMR Debounce Register   | PADCONFIGx[13-11] DEBOUNCE_SEL setting   |
|----------------------------------|------------------------------------------|
| MCU_CTRL_MMR_CFG0_DBOUNCE_CFG1   | 1h                                       |
| MCU_CTRL_MMR_CFG0_DBOUNCE_CFG2   | 2h                                       |
| MCU_CTRL_MMR_CFG0_DBOUNCE_CFG3   | 3h                                       |
| MCU_CTRL_MMR_CFG0_DBOUNCE_CFG4   | 4h                                       |
| MCU_CTRL_MMR_CFG0_DBOUNCE_CFG5   | 5h                                       |
| MCU_CTRL_MMR_CFG0_DBOUNCE_CFG6   | 6h                                       |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Note

The debounce logic is not associated with all signals that can be multiplexed on a pad. Only certain signals can use it.

For information about each signal that has associated debounce logic, see Signal Descriptions in the device Datasheet.

## Note

It is recommended to first configure the PADCONFIG and debounce, as well as the debounce counter values in the SoC MMR, prior to enabling the IP.

For information about the PADCONFIGx registers, see Pad Configuration Registers .

Table 6-5 shows the debounce period values to load in the MCU\_CTRL\_MMR\_CFG0\_DBOUNCE\_CFGx[5-0] DB\_CFG field.

## Note

The debounce clock selection should happen before the consumer of the debounced signals is enabled as the clock multiplexers for the debounce logic are NOT glitch-free.

## Table 6-5. Debounce Period Values

| MCU_CTRL_MMR_CFG0_DBOUN CE_CFGx[5:0] DB_CFG Decimal Value   | Slow Inputs (32.768kHz (1) )   | Fast Inputs (25MHz (1) )   | MCU_CTRL_MMR_CFG0_DBOUN CE_CFGx[5:0] DB_CFG Decimal Value   | Slow Inputs (25MHz (1) )   | Fast Inputs (250MHz (1) )   |
|-------------------------------------------------------------|--------------------------------|----------------------------|-------------------------------------------------------------|----------------------------|-----------------------------|
| MCU_CTRL_MMR_CFG0_DBOUN CE_CFGx[5:0] DB_CFG Decimal Value   | Delay[ms]                      | Delay[µs]                  | MCU_CTRL_MMR_CFG0_DBOUN CE_CFGx[5:0] DB_CFG Decimal Value   | Delay[µs]                  | Delay[ns]                   |
| 0                                                           | bypassed                       | n/a                        | 32                                                          | 0.04                       | 4                           |
| 1                                                           | 1.95                           | 2.56                       | 33                                                          | 0.08                       | 8                           |
| 2                                                           | 2.93                           | 3.84                       | 34                                                          | 0.12                       | 12                          |
| 3                                                           | 3.91                           | 5.12                       | 35                                                          | 0.16                       | 16                          |
| 4                                                           | 4.88                           | 6.40                       | 36                                                          | 0.20                       | 20                          |
| 5                                                           | 5.86                           | 7.68                       | 37                                                          | 0.24                       | 24                          |
| 6                                                           | 6.84                           | 8.96                       | 38                                                          | 0.28                       | 28                          |
| 7                                                           | 7.81                           | 10.24                      | 39                                                          | 0.32                       | 32                          |
| 8                                                           | 8.79                           | 11.52                      | 40                                                          | 0.36                       | 36                          |
| 9                                                           | 9.77                           | 12.80                      | 41                                                          | 0.40                       | 40                          |
| 10                                                          | 10.74                          | 14.08                      | 42                                                          | 0.44                       | 44                          |
| 11                                                          | 11.72                          | 15.36                      | 43                                                          | 0.48                       | 48                          |
| 12                                                          | 12.7                           | 16.64                      | 44                                                          | 0.52                       | 52                          |
| 13                                                          | 13.67                          | 17.92                      | 45                                                          | 0.56                       | 56                          |
| 14                                                          | 14.65                          | 19.20                      | 46                                                          | 0.60                       | 60                          |
| 15                                                          | 15.63                          | 20.48                      | 47                                                          | 0.64                       | 64                          |
| 16                                                          | 16.6                           | 21.76                      | 48                                                          | 0.68                       | 68                          |
| 17                                                          | 17.58                          | 23.04                      | 49                                                          | 0.72                       | 72                          |
| 18                                                          | 18.55                          | 24.32                      | 50                                                          | 0.76                       | 76                          |
| 19                                                          | 19.53                          | 25.60                      | 51                                                          | 0.80                       | 80                          |
| 20                                                          | 20.51                          | 26.88                      | 52                                                          | 0.84                       | 84                          |
| 21                                                          | 21.48                          | 28.16                      | 53                                                          | 0.88                       | 88                          |
|                                                             | Delay[ms]                      | Delay[µs]                  |                                                             | Delay[µs]                  | Delay[µs]                   |
| 22                                                          | 15.63                          | 20.48                      | 54                                                          | 20.48                      | 2.048                       |
| 23                                                          | 31.25                          | 40.96                      | 55                                                          | 40.96                      | 4.096                       |
| 24                                                          | 46.88                          | 61.44                      | 56                                                          | 61.44                      | 6.144                       |
| 25                                                          | 62.5                           | 81.92                      | 57                                                          | 81.92                      | 8.192                       |
| 26                                                          | 78.13                          | 102.40                     | 58                                                          | 102.40                     | 10.24                       |
| 27                                                          | 93.75                          | 122.88                     | 59                                                          | 122.88                     | 12.288                      |
| 28                                                          | 109.38                         | 143.36                     | 60                                                          | 143.36                     | 14.336                      |
| 29                                                          | 125                            | 163.84                     | 61                                                          | 163.84                     | 16.384                      |
| 30                                                          | 140.63                         | 184.32                     | 62                                                          | 184.32                     | 18.432                      |
| 31                                                          | 156.25                         | 204.80                     | 63                                                          | 204.80                     | 20.48                       |

## 6.1.1.2.1.5 Proxy Addressing Registers

There are Kick and Proxy registers associated with each CTRL\_MMR partition. This section describes the Proxy registers. For information about the Kick registers see Kick Protection Registers.

The Proxy registers provide proxy addressing, allowing each of the CTRL\_MMR registers to be accessed through two different addresses - Proxy0 and Proxy1. Each partition is 16KB. The first 8KB are for Proxy0 addresses, and the second 8KB are for Proxy1 addresses. The Proxy0 address is intended as the normal read and write access address. The Proxy1 address provides exclusive register write control.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

When a bit from the P x \_CLAIM y [31-0] PROXY1\_CLAIMED field is set to 1h, a register becomes read-only at its Proxy0 address and may only be written through its Proxy1 address. The Proxy registers themselves may always be read through their Proxy0 address but may only be written through their Proxy1 address.

The x (representing the partition) and y indices can be calculated through the following equations:

- x = INT(HEX2DEC(address\_offset)/16384))
- y = INT(MOD(HEX2DEC(address\_offset),16384)/128)

## where:

- INT() rounds down to the nearest integer
- HEX2DEC() converts from hexadecimal to decimal
- MOD() returns the reminder of HEX2DEC(address\_offset)/16384

## 6.1.2 Security Control Register Modules

The following sections describe the CTRL\_MMR0 and PADCFG\_CTRL0\_CFG0 modules.

## 6.1.2.1 Security Control Register Modules Overview

There are two Security Control Register Modules on the Device:

- MAIN\_SEC\_MMR0 for the MAIN and MCU domains
- WKUP\_SEC\_MMR0 for the WKUP domain

## 6.2 Power

This chapter describes the power-management architecture implemented in the device.

## 6.2.1 Power Management Overview

To provide a versatile architecture that supports multiple power-management techniques, the power management framework is built with three levels of resource management: clock, power, and voltage.

These management levels are enforced by defining the managed entities or building blocks of the power management architecture, called the clock, power, and voltage domains. A domain is a group of modules or subsections of the device that share a common entity (for example, common clock source, common voltage source, or common power switch).

To minimize device power consumption, the clocks can be gated (turned off), or the power to the modules can be switched off, when they are not in use. Independent power and clock control of sections of the device allows for turning on and off specific sections of the device without affecting other sections.

## 6.2.2 Power Control Modules

The Power Control Modules are divided into two sections, dependent on their functionality - Power Sleep Controller section and Device Manager section.

## 6.2.2.1 Power Sleep Controller

## 6.2.2.1.1 PSC Architecture

Power Sleep Controller (PSC) is a control component to manage the power domain and module's clock and reset transition. Each PSC module contains multiple power domains, within each power domain, it can contain multiple LPSC. Each LPSC can be used to manage the one or multiple module's reset and clock stop status, see Figure 6-1.

Each power domain has a unique index, starting from number 0. The power domain 0 is a special power domain, which is always on. The status of power domain 0 can't be changed after the device is out of reset.

Each power domain can have one or more Local Power Sleep Control (LPSC). Each LPSC in the same PSC has a unique index value as well. LPSC 0 is special, which user can't change its status. LPSC 0 is always set to be enabled after the device is out of reset.

One LPSC can be used to control the reset and clock status for one or more modules. Some of the LPSC can be used to provide local reset function for the processors, such as A53 and R5 and M4F core. LPSC can also be used to manage the clock stop interface for the interfaces between two interconnect IPs. This is mainly used for providing isolation features required by some special features such as security isolation, functional safety isolation or reset isolation between different parts of the SoC.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 6-1. PSC Architecture

<!-- image -->

## Note

PSC functions are controlled via Device Manager. For more information how to use Device Manager, see TISCI API available at ti.com.

## 6.2.2.1.2 PSC Configurations

Device is partition into two PSC control portions, each portion has its own dedicated PSC module: PSC0 and MCU PSC.

Table 6-6 presents Power Domain features for the processor.

## Table 6-6. Power Domain Features

| PSC     | PD name          |   PD index | GP / PD   | Default Power Domain State   | PD State Software Controlled   |
|---------|------------------|------------|-----------|------------------------------|--------------------------------|
| MCU PSC | GP_Core_CTL_MCU  |          0 | GP (1)    | AO (3)                       | NO                             |
| MCU PSC | PD_MCU_M4F       |          1 | PD (2)    | ON                           | YES                            |
| PSC0    | GP_Core_CTL      |          0 | GP (1)    | AO (3)                       | NO                             |
| PSC0    | PD_ICSSM         |          1 | PD (2)    | OFF                          | YES                            |
| PSC0    | PD_CPSW          |          2 | PD (2)    | ON                           | YES                            |
| PSC0    | PD_A53_cluster_0 |          3 | PD (2)    | OFF                          | YES                            |
| PSC0    | PD_A53_0         |          4 | PD (2)    | OFF                          | YES                            |
| PSC0    | PD_A53_1         |          5 | PD (2)    | OFF                          | YES                            |
| PSC0    | PD_A53_2         |          6 | PD (2)    | OFF                          | YES                            |

## Table 6-6. Power Domain Features (continued)

| PSC   | PD name   |   PD index | GP / PD   | Default Power Domain State   | PD State Software Controlled   |
|-------|-----------|------------|-----------|------------------------------|--------------------------------|
| PSC0  | PD_A53_3  |          7 | PD (2)    | OFF                          | YES                            |
| PSC0  | PD_GPU    |          8 | PD (2)    | OFF                          | YES                            |
| PSC0  | PD_DSS    |          9 | PD (2)    | OFF                          | YES                            |

- (1) Group with common power - means that there are no power switches. The group is considered always-on.
- (2) Power switched domain - means this is a full power switched domain.

(3) AO = Always On

## 6.2.2.1.3 PSC0 LPSC Features

| PSC   | Power Domain Name   | LPSC Name          | LPSC Index   | Default State Software Controllable   | Modules                 |
|-------|---------------------|--------------------|--------------|---------------------------------------|-------------------------|
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | CMP_EVENT_INTROUTER0    |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | CTRL_MMR0               |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | MAIN_GPIOMUX_INTROUTER0 |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | PLL0                    |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | TIMESYNC_EVENT_ROUTER0  |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | WKUP_CTRL_MMR0          |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | WKUP_WKUP_SEC_MMR0      |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | PADCFG_CTRL0            |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | DCC0                    |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | DCC1                    |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | DCC2                    |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | DCC3                    |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | DCC4                    |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | DCC5                    |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | DCC6                    |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | WKUP_TIMER0             |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | WKUP_TIMER1             |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | ESM0                    |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | GPIO0                   |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | GPIO1                   |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | WKUP_GTC0               |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | DDPA0                   |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | WKUP_VTM0               |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | WKUP_I2C0               |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | PSRAMECC0               |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | WKUP_ROM0               |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | WKUP_RTCSS0             |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | EFUSE0                  |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_ALWAYSON | 0 ON         | NO                                    | WKUP_UART0              |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_DM       | 1 OFF        | YES                                   | WKUP_R5FSS0_CORE0       |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_DM       | 1 OFF        | YES                                   | WKUP_RTI0               |
| PSC0  | GP_CORE_CTL         | LPSC_DM_PBIST      | 2 ON         | YES                                   | WKUP_PBIST0             |
| PSC0  | GP_CORE_CTL         | LPSC_EMIF_LOCAL    | 9 OFF        | YES                                   | DDR16SS0                |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_TEST     | 14 ON        | YES                                   | DFTSS0                  |
| PSC0  | GP_CORE_CTL         | LPSC_GPMC          | 15 OFF       | YES                                   | ELM0                    |
| PSC0  | GP_CORE_CTL         | LPSC_GPMC          | 15 OFF       | YES                                   | GPMC0                   |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_MCASP_0  | 17 OFF       | YES                                   | MCASP0                  |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_MCASP_1  | 18 OFF       | YES                                   | MCASP1                  |

## Table 6-7. PSC0 LPSC Features

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 6-7. PSC0 LPSC Features (continued)

| PSC   | Power Domain Name   | LPSC Name         |   LPSC Index | Default State   | Software Controllable   | Modules            |
|-------|---------------------|-------------------|--------------|-----------------|-------------------------|--------------------|
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_MCASP_2 |           19 | OFF             | YES                     | MCASP2             |
| PSC0  | GP_CORE_CTL         | LPSC_EMMC_8B      |           20 | OFF             | YES                     | MMCSD0             |
| PSC0  | GP_CORE_CTL         | LPSC_EMMC_4B_0    |           21 | OFF             | YES                     | MMCSD1             |
| PSC0  | GP_CORE_CTL         | LPSC_EMMC_4B_1    |           22 | OFF             | YES                     | MMCSD2             |
| PSC0  | GP_CORE_CTL         | LPSC_USB_0        |           23 | OFF             | YES                     | USB0               |
| PSC0  | GP_CORE_CTL         | LPSC_USB_1        |           24 | OFF             | YES                     | USB1               |
| PSC0  | GP_CORE_CTL         | LPSC_CSI_RX_0     |           25 | OFF             | YES                     | CSI_RX_IF0         |
| PSC0  | GP_CORE_CTL         | LPSC_DPHY_0       |           26 | OFF             | YES                     | DPHY_RX0           |
| PSC0  | GP_CORE_CTL         | LPSC_SMS_COMMON   |           27 | ON              | YES                     | MAIN_SEC_MMR0      |
| PSC0  | GP_CORE_CTL         | LPSC_SMS_COMMON   |           27 | ON              | YES                     | CPT2_AGGR1         |
| PSC0  | GP_CORE_CTL         | LPSC_SMS_COMMON   |           27 | ON              | YES                     | MAILBOX0_CLUSTER_0 |
| PSC0  | GP_CORE_CTL         | LPSC_SMS_COMMON   |           27 | ON              | YES                     | PSRAMECC_16K0      |
| PSC0  | GP_CORE_CTL         | LPSC_SMS_COMMON   |           27 | ON              | YES                     | SPINLOCK0          |
| PSC0  | GP_CORE_CTL         | LPSC_FSS_OSPI     |           28 | ON              | YES                     | FSS0_FSAS_0        |
| PSC0  | GP_CORE_CTL         | LPSC_FSS_OSPI     |           28 | ON              | YES                     | FSS0_OSPI_0        |
| PSC0  | GP_CORE_CTL         | LPSC_SA3UL        |           31 | ON              | YES                     | SA3_SS0_DMSS_HSM_0 |
| PSC0  | GP_CORE_CTL         | LPSC_SA3UL        |           31 | ON              | YES                     | SA3_SS0_SA_UL_0    |
| PSC0  | GP_CORE_CTL         | LPSC_DEBUGSS      |           33 | ON              | YES                     | DBGSUSPENDROUTER0  |
| PSC0  | GP_CORE_CTL         | LPSC_DEBUGSS      |           33 | ON              | YES                     | STM0               |
| PSC0  | GP_CORE_CTL         | LPSC_DEBUGSS      |           33 | ON              | YES                     | DEBUGSS_WRAP0      |
| PSC0  | GP_CORE_CTL         | LPSC_DEBUGSS      |           33 | ON              | YES                     | DEBUGSS0           |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | CPT2_AGGR0         |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | DMASS0_BCDMA_0     |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | DMASS0_CBASS_0     |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | DMASS0_ECC_AGGR_0  |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | DMASS0_INTAGGR_0   |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | DMASS0_IPCSS_0     |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | DMASS0_PKTDMA_0    |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | DMASS0_PSILCFG_0   |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | DMASS0_PSILSS_0    |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | DMASS0_RINGACC_0   |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | DMASS0_SEC_PROXY_0 |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | TIMER0             |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | TIMER1             |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | TIMER2             |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | TIMER3             |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | TIMER4             |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | TIMER5             |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | TIMER6             |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | TIMER7             |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | ECAP0              |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | ECAP1              |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | ECAP2              |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | EQEP0              |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | EQEP1              |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | EQEP2              |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | EPWM0              |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | EPWM1              |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP      |           34 | ON              | YES                     | EPWM2              |

## Table 6-7. PSC0 LPSC Features (continued)

| PSC   | Power Domain Name   | LPSC Name                  | LPSC Index   | Default State Software Controllable   | Modules                  |
|-------|---------------------|----------------------------|--------------|---------------------------------------|--------------------------|
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP               | 34 ON        | YES                                   | MCRC64_0                 |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP               | 34 ON        | YES                                   | I2C0                     |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP               | 34 ON        | YES                                   | I2C1                     |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP               | 34 ON        | YES                                   | I2C2                     |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP               | 34 ON        | YES                                   | I2C3                     |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP               | 34 ON        | YES                                   | PDMA2                    |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP               | 34 ON        | YES                                   | PDMA0                    |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP               | 34 ON        | YES                                   | PDMA1                    |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP               | 34 ON        | YES                                   | MCSPI0                   |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP               | 34 ON        | YES                                   | MCSPI1                   |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP               | 34 ON        | YES                                   | MCSPI2                   |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP               | 34 ON        | YES                                   | UART0                    |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP               | 34 ON        | YES                                   | UART1                    |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP               | 34 ON        | YES                                   | UART2                    |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP               | 34 ON        | YES                                   | UART3                    |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP               | 34 ON        | YES                                   | UART4                    |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP               | 34 ON        | YES                                   | UART5                    |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_IP               | 34 ON        | YES                                   | UART6                    |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_MCANSS_0         | 35 OFF       | YES                                   | MCAN0                    |
| PSC0  | GP_CORE_CTL         | LPSC_GIC                   | 36 ON        | YES                                   | GICSS0                   |
| PSC0  | GP_CORE_CTL         | LPSC_MAIN_PBIST            | 37 ON        | YES                                   | PBIST0                   |
| PSC0  | PD_ICSSM            | LPSC_ICSSM                 | 40 OFF       | YES                                   | ICSSM0                   |
| PSC0  | PD_CPSW             | LPSC_CPSW3G                | 41 OFF       | YES                                   | CPSW0                    |
| PSC0  | PD_A53_CLUSTER_0    | LPSC_A53_CLUSTER_0         | 42 OFF       | YES                                   | A53SS0                   |
| PSC0  | PD_A53_CLUSTER_0    | LPSC_A53_CLUSTER_0_PBIST_0 | 43 OFF       | YES                                   | COMPUTE_CLUSTER0_PBIST_0 |
| PSC0  | PD_A53_0            | LPSC_A53_0                 | 45 OFF       | YES                                   | RTI0                     |
| PSC0  | PD_A53_0            | LPSC_A53_0                 | 45 OFF       | YES                                   | A53SS0_CORE_0            |
| PSC0  | PD_A53_1            | LPSC_A53_1                 | 46 OFF       | YES                                   | RTI1                     |
| PSC0  | PD_A53_1            | LPSC_A53_1                 | 46 OFF       | YES                                   | A53SS0_CORE_1            |
| PSC0  | PD_A53_2            | LPSC_A53_2                 | 47 OFF       | YES                                   | RTI2                     |
| PSC0  | PD_A53_2            | LPSC_A53_2                 | 47 OFF       | YES                                   | A53SS0_CORE_2            |
| PSC0  | PD_A53_3            | LPSC_A53_3                 | 48 OFF       | YES                                   | RTI3                     |
| PSC0  | PD_A53_3            | LPSC_A53_3                 | 48 OFF       | YES                                   | A53SS0_CORE_3            |
| PSC0  | PD_GPU              | LPSC_GPU                   | 49 OFF       | YES                                   | GPU0                     |
| PSC0  | PD_GPU              | LPSC_GPU                   | 49 OFF       | YES                                   | RTI15                    |
| PSC0  | PD_GPU              | LPSC_GPU_PBIST             | 50 OFF       | YES                                   | PBIST1                   |
| PSC0  | PD_DSS              | LPSC_DSS                   | 51 OFF       | YES                                   | DSS0                     |

## 6.2.2.1.4 WKUP\_PSC0 LPSC Features

## Table 6-8. WKUP\_PSC0 LPSC Features

| PSC       | Power Domain Name   | LPSC Name         |   LPSC Index | Default State   | Software Controllable   | Modules                     |
|-----------|---------------------|-------------------|--------------|-----------------|-------------------------|-----------------------------|
| WKUP_PSC0 | GP_CORE_CTL_MCU     | LPSC_MCU_ALWAYSON |            0 | ON              | NO                      | MCU_CTRL_MMR0               |
| WKUP_PSC0 | GP_CORE_CTL_MCU     | LPSC_MCU_ALWAYSON |            0 | ON              | NO                      | WKUP_MCU_GPIOMUX_INTROUTER0 |
| WKUP_PSC0 | GP_CORE_CTL_MCU     | LPSC_MCU_ALWAYSON |            0 | ON              | NO                      | WKUP_PLL0                   |
| WKUP_PSC0 | GP_CORE_CTL_MCU     | LPSC_MCU_ALWAYSON |            0 | ON              | NO                      | MCU_PADCFG_CTRL0            |
| WKUP_PSC0 | GP_CORE_CTL_MCU     | LPSC_MCU_ALWAYSON |            0 | ON              | NO                      | MCU_DCC0                    |
| WKUP_PSC0 | GP_CORE_CTL_MCU     | LPSC_MCU_ALWAYSON |            0 | ON              | NO                      | WKUP_ESM0                   |
| WKUP_PSC0 | GP_CORE_CTL_MCU     | LPSC_MCU_ALWAYSON |            0 | ON              | NO                      | MCU_GPIO0                   |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 6-8. WKUP\_PSC0 LPSC Features (continued)

| PSC       | Power Domain Name   | LPSC Name         |   LPSC Index | Default State   | Software Controllable   | Modules                    |
|-----------|---------------------|-------------------|--------------|-----------------|-------------------------|----------------------------|
| WKUP_PSC0 | PD_M4F              | LPSC_MCU_M4F      |            6 | OFF             | YES                     | MCU_M4FSS0_CBASS_0         |
| WKUP_PSC0 | PD_M4F              | LPSC_MCU_M4F      |            6 | OFF             | YES                     | MCU_M4FSS0_CORE0           |
| WKUP_PSC0 | PD_M4F              | LPSC_MCU_M4F      |            6 | OFF             | YES                     | MCU_M4FSS0_CORTEX_M4F_SS_0 |
| WKUP_PSC0 | PD_M4F              | LPSC_MCU_M4F      |            6 | OFF             | YES                     | MCU_M4FSS0_DRAM_0          |
| WKUP_PSC0 | PD_M4F              | LPSC_MCU_M4F      |            6 | OFF             | YES                     | MCU_M4FSS0_ECC_AGGR_0      |
| WKUP_PSC0 | PD_M4F              | LPSC_MCU_M4F      |            6 | OFF             | YES                     | MCU_M4FSS0_IRAM_0          |
| WKUP_PSC0 | PD_M4F              | LPSC_MCU_M4F      |            6 | OFF             | YES                     | MCU_M4FSS0_RAT_0           |
| WKUP_PSC0 | PD_M4F              | LPSC_MCU_M4F      |            6 | OFF             | YES                     | MCU_RTI0                   |
| WKUP_PSC0 | PD_M4F              | LPSC_MCU_MCANSS_0 |            7 | OFF             | YES                     | MCU_MCAN0                  |
| WKUP_PSC0 | PD_M4F              | LPSC_MCU_MCANSS_1 |            8 | OFF             | YES                     | MCU_MCAN1                  |
| WKUP_PSC0 | PD_M4F              | LPSC_MCU_COMMON   |            9 | ON              | YES                     | MCU_TIMER0                 |
| WKUP_PSC0 | PD_M4F              | LPSC_MCU_COMMON   |            9 | ON              | YES                     | MCU_TIMER1                 |
| WKUP_PSC0 | PD_M4F              | LPSC_MCU_COMMON   |            9 | ON              | YES                     | MCU_TIMER2                 |
| WKUP_PSC0 | PD_M4F              | LPSC_MCU_COMMON   |            9 | ON              | YES                     | MCU_TIMER3                 |
| WKUP_PSC0 | PD_M4F              | LPSC_MCU_COMMON   |            9 | ON              | YES                     | MCU_MCRC64_0               |
| WKUP_PSC0 | PD_M4F              | LPSC_MCU_COMMON   |            9 | ON              | YES                     | MCU_I2C0                   |
| WKUP_PSC0 | PD_M4F              | LPSC_MCU_COMMON   |            9 | ON              | YES                     | MCU_MCSPI0                 |
| WKUP_PSC0 | PD_M4F              | LPSC_MCU_COMMON   |            9 | ON              | YES                     | MCU_MCSPI1                 |
| WKUP_PSC0 | PD_M4F              | LPSC_MCU_COMMON   |            9 | ON              | YES                     | MCU_UART0                  |

## 6.2.2.1.5 Software Sequence to enable an IP through PSC

In order to enable a module, user needs to program the PSC to put LPSC into enable state. There is dependence between power domain and LPSC and among different LPSC controls.

First of all, in order to enable any LPSC, the power domain which that LPSC belongs needs to be enabled first. The LPSC can't put into any state other than disable if the power domain is not enabled.

Among different LPSC, there is also a special sequence needs to be followed to make sure the device is not getting into undefined state.

Similarly, a special sequence shall be followed to disable the LPSC to prevent device getting into undefined states. Before a power domain can be turned off, all the LPSCs within that power domain shall be disabled first. Normally, user can turn off the power domain to save power. However, it is not necessary to turn off the power domain when all the LPSCs inside that power domain are disabled.

Figure 6-2 shows how to understand the dependent relationship between two LPSCs. In order to enable LPSC\_2, LPSC\_1 shall be enabled first.

If user wants to disable LPSC\_1, LPSC\_2 shall be disabled first.

Figure 6-2. LPSC Dependence

<!-- image -->

Figure 6-3 shows the dependent relationship among all the LPSCs in the device.

## 6.2.2.2 Device Manager

The device has one Device Manager located in WKUP domain. Device Manager is responsible for entry/exit to low power modes. Also, Device Manager hosts RM/PM (Resource Manager/Power Manager) SYSFW code for providing RM/PM services to HLOS. As part of boot, public ROM is executed over Device Manager.

## Device Manager Features

- Single Core Cortex-R5 subsystem
- -ARMv7-R architecture with following extensions
- Advanced SIMD extension for integer and floating-point vector operations
- Vector Floating Point Version 3 (VFPv3)
- -L1 memory architecture
- 32KB I-cache with 64-bit ECC error checking
- 32KB D-cache with 64-bit ECC error checking
- -64Kbyte TCM(L2) with 32-bit ECC error checking
- -32-bit AXI3 initiator interface for accessing local peripherals
- 1x RTI/WWDT
- 2x Timer
- 1x UART
- 1x I2C
- Wake-up logic
- Public ROM
- RTC digital
- VTM

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

Figure 6-3. LPSC Dependency Tree

<!-- image -->

<!-- image -->

## · LFOSC

## Note

PSC functions are controlled via Device Manager. For more information how to use Device Manager, see TISCI API available at ti.com.

## 6.2.3 Power Management Techniques

The following section describes the power management techniques supported by the processor.

## 6.2.3.1 Dynamic Frequency Scaling (DFS)

DFS is a power management technique where the operating frequency is dynamically scaled across device Operating Performance Points (OPP). An OPP is a voltage/frequency pair that defines a specific power consumption operating condition (specific power state.) For each OPP, software controls clock frequency in order to adjust the performance and power to the optimum point. The Device supports DFS for Cortex-A53 only.

## 6.2.3.2 OPP Low

The device supports lower bus frequency operation as OPP Low. The OPP Low must be configured at boot time. In OPP Low, the main CBASS clock frequency is reduced in half in order to lower active power consumption with reduced performance. The performance of some peripheral modules is limited or not available in this operating condition.

Refer to the device datasheet to determine the supported features and the clock frequency of cores, modules, and peripheral I/Os in OPP Low.

## 6.2.4 Power Modes

The following sections describe a high-level description of the different power modes of the device. They are listed in order from highest power consumption, lowest wakeup latency (Standby), to lowest power consumption, highest wakeup latency (Partial IO). If your application requires some sort of power management, you must determine which power mode level described below satisfies your requirements. Each level must be evaluated based on power consumed and latency (the time it takes to wakeup to Active mode). Specific values are detailed in the device-specific data sheet. Note that not all modes are supported by software packages supplied by Texas Instruments.

Table 6-9. Low Power Modes

| Low Power Modes   | Wakeup Sources                                                     | Application State and Use Case                                                                                                                                                                                                                                                                                                                                                                          |
|-------------------|--------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Partial IO        | CANUART I/O Bank pins                                              | The entire SoC is OFF except I/O pins in CANUART I/O Bank to maintain I/O wakeup capability from CANUART I/O Bank I/O pins.                                                                                                                                                                                                                                                                             |
| DeepSleep         | GP Timers, RTC Timer, UART, I2C, WKUP GPIO, I/O Daisy Chain        | Core domain register information will be lost. On-chip peripheral register (context) information of core domain needs to be saved by application to DDR before entering this mode. DDR is in self-refresh. Boot ROM executes and branches to peripheral context restore for wakeup, followed by system resume. This mode is primarily used for Suspend to RAM for battery lifetime or backup operation. |
| MCU Only          | DeepSleep wakeup events, Interrupt events supported in MCU channel | The MCU subsystem runs at the MCU PLL clock. The rest of the SoC status is the same as DeepSleep. DDR is in self-refresh. MCU can run applications with MCU domain peripherals while in this low power mode.                                                                                                                                                                                            |
| Standby           | Any SoC interrupt event                                            | On-chip contents are fully preserved. Any SoC interrupt event can cause a wakeup event from this low power mode. A53 and MCU M4F are in WFI or Power Down. DDR memory is in self-refresh. The device can run low-level processing with non-Wakeup/MCU domain peripherals and support wakeup from those peripherals.                                                                                     |

## Table 6-10. Voltage, Power and Clock Domain Status

<!-- image -->

|                 | Voltage Domain       | Voltage Domain   | Voltage Domain   | Voltage Domain      | Power Domain   | Power Domain   | Power Domain   | Power Domain     | Power Domain   | Power Domain   | Power Domain   | Power Domain    | Power Domain   | Clocks   | Clocks           |               |
|-----------------|----------------------|------------------|------------------|---------------------|----------------|----------------|----------------|------------------|----------------|----------------|----------------|-----------------|----------------|----------|------------------|---------------|
| Low Power Modes | VDD_CORE / VDDR_CORE | VDDS_DDR         | 1.8 Analog Rails | 1.8V/3.3V I/O Rails | GP_Core_CTL    | PD_ICSSM       | PD_CPSW        | PD_A53_cluster_0 | PD_A53_x       | PD_GPU         | PD_DSS         | GP_Core_CTL_MCU | PD_MCU_M4F     | Main OSC | DPLLs            | DDR           |
| Partial IO      | OFF                  | OFF              | OFF              | Partial On          | OFF            | OFF            | OFF            | OFF              | OFF            | OFF            | OFF            | OFF             | OFF            | OFF      | OFF              | OFF           |
| DeepSleep       | ON                   | ON               | ON               | ON                  | ON             | OFF            | OFF            | OFF              | OFF            | OFF            | OFF            | OFF             | OFF            | OFF      | OFF              | Self- Refresh |
| MCU Only        | ON                   | ON               | ON               | ON                  | ON             | OFF            | OFF            | OFF              | OFF            | OFF            | OFF            | ON              | ON             | ON       | MCU DPLL locke d | Self- Refresh |
| Standby         | ON                   | ON               | ON               | ON                  | ON             | ON             | ON             | ON               | ON             | ON             | ON             | ON              | ON             | ON       | Bypas s          | Self- Refresh |

## 6.2.4.1 Active

In Active mode, the supply to all voltage rails must be maintained. All power domains come up in ON state and the device is fully functional.

## 6.2.4.2 Standby

The device can be placed in Standby mode to reduce power consumption during low activity levels. This first level of power management allows you to maintain the device context for fast resume times. The main characteristics of this mode that distinguish it from Active mode are:

- All modules are clock gated except GPIOs
- PLLs may be placed in bypass mode if downstream clocking does not require full performance
- The VDD\_CORE voltage level is maintained.
- Power domain may be turned off if it's not used for the contexts can be saved and restored.
- DDR memory is in low power self-refresh mode.

The above conditions result in lower power consumption than Active mode but require the user to save the switched-off power domain context to On-Chip Memory or DDR and restore the contexts to resume properly upon wakeup.

Wakeup in Standby mode is achieved using any GPIO. GPIO wakeup is possible by switching the pad to GPIO mode and configuring the corresponding GPIO bank for generating an interrupt to the Device Manager. Note that pads that do not have a GPIO muxmode (for example, USB) cannot cause these wakeups. If additional or other wakeup sources are required, the associated peripheral module clock and interconnect clock domain should remain enabled (this may require the associated PLL to remain locked) and the module must be configured appropriately for wakeup by configuring it to generate an interrupt to the Device Manager.

## 6.2.4.3 MCU-Only

MCU-Only can be used for low power use cases that require low-level processing during a low power mode. The status of the SoC is the same as DeepSleep, except the MCU channel is fully active to run applications with MCU channel resources and peripherals. Any interrupt event in the MCU channel can initiate a wakeup from MCU-Only and the wakeup events supported in DeepSleep can also trigger wakeup from MCU-Only.

The main characteristics of the mode which distinguish it from other low power modes are:

- Main domain status is the same as DeepSleep

<!-- image -->

[www.ti.com](https://www.ti.com/)

- VDD\_CORE power (except VDDA analog) to PLLs is turned OFF except MCU PLL
- The main oscillator is active to keep MCU channel running.
- MCU Channel is fully active to run applications with the peripherals in the channel.
- DDR memory is in low power self-refresh mode.

## 6.2.4.4 DeepSleep

DeepSleep mode enables lower power consumption than Standby or MCU-Only. The main characteristics of the mode which distinguish it from other higher power modes are:

- All on-chip power domains are shut off (except GP\_Core\_CTL and GP\_Core\_CTL\_MPU remain ON) to reduce power leakage
- VDD\_CORE power (except VDDA analog) to PLLs is turned OFF
- The main and RTC oscillators may be turned off if they're not used to keeping timers on as a wakeup source.

DeepSleep mode is typically used during inactivity when the user requires very low power while waiting for an event that requires processing or higher performance. DeepSleep is the lowest power mode which still includes DDR in self-refresh, so wakeup events do not require a full cold boot, significantly reducing wakeup latencies.

The lowest power in this mode can be achieved by disabling both oscillators when the RTC or other timer function is not required.

The main On-Chip SRAM (OCM) contents are lost because the power domain is turned OFF.

Before entering DeepSleep mode, peripheral and MPU context must be saved in the DDR. Upon wakeup, the boot ROM executes and checks to see if it has resumed from a DeepSleep state. If so, it redirects to the DDR to continue the resume process. Because the power to Always-On power domains (GP\_Core\_CTL and GP\_Core\_CTL\_MU) are ON throughout DeepSleep, power to key modules such as GPIO0 and others is maintained to allow wakeup events to exit out of this mode. In addition, the Wakeup On-Chip SRAM (OCM) power is maintained to preserve information internally during DeepSleep.

Activity on wakeup peripherals via wakeup events enables the high frequency oscillator by using the oscillator control circuit. The wakeup events also interrupt the Device Manager, which controls proper enabling of power domains and clocks in the PSC. See 1.4.7, Wakeup Sources/Events, for details on wakeup sources during DeepSleep and other low power modes mentioned.

## 6.2.4.5 Partial IO

In Partial IO, I/O pins and small logics in the CANUART I/O Bank are active, and the rest of the SoC is turned off. The user can use the I/O pins to aggregate multiple I/O wakeup events and toggle PMIC\_LPM\_EN pin to enable PMIC or discrete power solution when an I/O wakeup event is triggered. The information on the I/O wakeup event is logged in the MMR in the CANUART I/O bank and helps the software to distinguish between cold boot and wakeup to respond to the wakeup event faster.

## 6.2.4.6 Power States and Transitions

The Low power mode transition always starts from the active state. If the device needs to transition from one low power mode to another low power mode, it must go through the active state first. Typically, the software initiates a transition from active mode to a low power mode and a wakeup event triggers a transition from a low power mode to active.

Figure 6-4 shows the power state transition supported by the device.

## 6.2.4.7 Wakeup Sources/Events

Table 6-11 shows the wake sources supported in each low power mode. High-frequency or Low -frequency oscillator remains ON when a timer wakeup event is selected in DeepSleep. DeepSleep wakeup events are part of the Wakeup Power domain and remain always ON.

Table 6-11. Low Power Mode Wakeup Events

| Low Power Modes   | Wakeup Events                                               |
|-------------------|-------------------------------------------------------------|
| Partial IO        | CANUART I/O Bank pins                                       |
| DeepSleep         | GP Timers, RTC Timer, UART, I2C, WKUP GPIO, I/O Daisy Chain |
| MCU Only          | DeepSleep wakeup events, Any MCU channel interrupt event    |
| Standby           | Any SoC interrupt event                                     |

## 6.2.4.8 USB Wakeup Scenarios

Table 6-12 summarizes different USB wakeup use cases which are supported in each system sleep state (DeepSleep, MCU-only or Standby). Three use case scenarios exist:

- USB Connect : Wakeup is cause by physically inserting the USB cable.
- USB Disconnect : Wakeup is caused by physically removing the USB cable.
- USB Resume/Remote Wakeup : Wakeup is caused by a USB resume or remote wakeup. For example, a USB mouse click can cause a USB remote wakeup.

Within each wakeup use case, each row describes whether or not that type of wakeup is supported in each system sleep mode. USB mode (host or device) is also considered.

There are three possible Wakeup events that are generated:

- PHY Signal WKUP : this is an internal wakeup signal to the wakeup processor that is generated by the USB PHY based off of USB signaling.
- PHY VBUS WKUP : this is an internal wakeup signal to the wakeup processor that is generated by the USB PHY based off of a level change on VBUS voltage. Ensure you level shift the voltage to conform to the I/O requirements. When VBUS transitions from 0V to 5V (or vice versa), the transition will trigger a wakeup.
- ID Status WKUP : this is a wakeup signal generated by a status change on the USB ID pin.

<!-- image -->

Figure 6-4. Power State Transition Diagram

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 6-12. USB Wakeup Use Cases Supported in System Sleep States

|   No. | USB Wakeup Use Case        | System Sleep State   | USB Controller State                   | USB Mode     | Supported   | USB Wakeup Event                |
|-------|----------------------------|----------------------|----------------------------------------|--------------|-------------|---------------------------------|
|     1 | USB Connect                | DS/MCU-only/ Standby | Clock Gated Register Contexts Retained | Host         | Yes         | PHY Signal WKUP                 |
|     2 | USB Connect                | DS/MCU-only/ Standby | Clock Gated Register Contexts Retained | Device       | Yes         | PHY VBUS WKUP                   |
|     3 | USB Connect                | DS/MCU-only/ Standby | Clock Gated Register Contexts Retained | Undetermined | Yes         | ID Status WKUP                  |
|     4 | USB Resume / Remote Wakeup | DS/MCU-only/ Standby | Clock Gated Register Contexts Retained | Host         | Yes         | PHY Signal WKUP                 |
|     5 | USB Resume / Remote Wakeup | DS/MCU-only/ Standby | Clock Gated Register Contexts Retained | Device       | Yes         | PHY Signal WKUP                 |
|     6 | USB Disconnect             | DS/MCU-only/ Standby | Clock Gated Register Contexts Retained | Host         | Yes         | PHY Signal WKUP, ID Status WKUP |
|     7 | USB Disconnect             | DS/MCU-only/ Standby | Clock Gated Register Contexts Retained | Device       | Yes         | PHY VBUS WKUP                   |

## 6.2.4.9 Main Oscillator Control During DeepSleep

The DeepSleep oscillator circuit is used to control the main oscillator by disabling it during deep sleep and enabling during active/wakeup. By default, during reset, the oscillator is enabled and the oscillator control circuit comes up disabled (in-active). In order to activate the oscillator control circuit for DeepSleep, a register must be programmed. Once this is set and whenever the Device Manager enters DeepSleep, the oscillator control will disable the oscillator causing the clock to be shut OFF. Any event from the wakeup sources will cause the oscillator control to re-enable the oscillator after a programmed period in a register.

The Device Manager will always be powered up. But when the main oscillator is in power down / OFF state, the Device Manager will not receive any clock.

## 6.2.4.10 Low Power Mode Sequencing with Device Manager

The device contains a Device Manager (DM) to handle all of the low-level power management control of the device including the Low Power Mode transitions. It is part of the DM Always ON (AON) power domain as shown in Figure 6-5. A firmware is provided by Texas Instruments that includes all of the necessary functions to achieve low power modes. Inter-Processor Communication (IPC) registers are available to communicate with the Device Manager so the user can provide certain configuration parameters based on the level of low power that is required.

Figure 6-5. Key SoC Components for Low Power Modes

<!-- image -->

<!-- image -->

The followings are prerequisites to start a low power mode sequence.

- All IO Pad config MMRs configured appropriately for a target low power mode
- Save device configuration / context information to external DDR
- Power initiator, likely A53 running RTOS or Linux or MCU M4 running RTOS, is responsible for putting other application cores in proper state (OFF) and restarts after resume.
- Power initiator core will signal for DM sleep sequence to begin.
- Application software is responsible for DS padconf configuration for all states needed in low power mode.
- Secure Stub must be signed and encrypted as a bootable image and loaded to SPS region by HLOS or bootloader
- DM Stub must be loaded to NSPS region by HLOS or bootloader
- TISCI\_MSG\_PREPARE\_SLEEP comes from PM initiator (Secure or Non-secure)
- -Contains Desired State to Enter (DeepSleep, MCU-Only, Standby)
- -Flags that can be used to set HALT points for debug
- -Memory address to be used for TIFS context encrypt and save. If bad address is given on resume, decrypt will fail.
- TISCI\_MSG\_ENTER\_SLEEP message must contain resume address of cores to be restarted by firmware
- WKUP\_CTRL.PMCTRL\_SYS.lpm\_en should be configured to let DeepSleep Logic control PMIC\_LPM\_EN output before sequence.

## Sleep Sequencing

1. During Active power mode, the MPU sends TISCI\_MSG\_PREPARE\_SLEEP with DeepSleep selected to the DM and TISCI\_MSG\_ENTER\_SLEEP with resume address to the TIFS core.
2. TIFS Core prepares for DeepSleep and messages HSM core to tell it to enter WFI
3. HSM Core prepares for DeepSleep and enters WFI
4. TIFS Core sends TISCI to DM for suspend finish and enters WFI.
5. DM waits for all cores to enter WFI, timeout and abort if they do not.
6. DM executes DM Stub sequence, place DDR into Self Refresh, configures selected wakeup sources and HFOSC clock and PD.
7. DM enters in WFI
8. DS HW Logic gates off HFOSC0 and Powers-off

<!-- image -->

[www.ti.com](https://www.ti.com/)

9. DS state is captured in MMR.
10. Device in DS state

## Wakeup Sequencing

1. Event of IO daisy chain or internal Timer/RTC events generates async wake-up event
2. This async wake-up event turns on high frequency oscillator (HFOSC)
3. DM exists WFI as soon as HFOSC clock is available.
4. DM detects that it is resuming from Deep sleep mode
5. DM goes through wake-up sequence: enabling MCU PLL etc
6. DM Powers-on MCU, SMS, DEBUGSS
7. DM configures DS\_MAIN\_POR\_PDOFF register to deassert MCU PORz and Main PD Domains (SMS, DEBUGSS, MAINIP)
8. Wait for RESETSTATz indication to determine Main is out of Reset
9. TIFS Boots-up -it detects that it is resuming from DeepSleep state
10. DM and TIFS handshake to start the device restore
11. Decrypts Secure Stub from DM Secure RAM and Messages DM on completion
12. DM configures Main Domain PLLs
13. DM programs Main PSC to enable clocks to Main components (DDR, USB, Peripherals)
14. DM checks PSC to ensure DDR and USB are enabled and resets are de-asserted.
15. DM configures DDR to restore to the state it was prior to entering sleep mode
16. DM enables A53 -enables PLLs, programs Reset Vector, etc...
17. A53 reads context data from external DDR and restores MAIN/WKUP/MCU configuration including IO pads etc
18. Device enters normal mode of operation

## Note

Low Power Mode sequencing is controlled via Device Manager. For more information how to use Device Manager, see TISCI API available at ti.com.

## 6.2.4.11 I/O Power Management and Daisy Chaining

I/O power management is useful when the main oscillator is clock gated and the power domains for the peripherals connected to LVCMOS I/Os are OFF (power-gated state) in DeepSleep or MCU-Only. Since the I/Os are controlled by modules in power-gated state, I/O power management is required to have flexibility when interfacing with external devices. During DeepSleep or MCU-Only, the wakeup feature is active, described in Wakeup below. Isolation is required to be activated and deactivated during sleep and wakeup sequencing, respectively (see following description of Isolation ).

Three aspects comprise I/O cell power management:

- Isolation - Isolation from power state transitions.
- -When ISOLATED, the I/Os will hold their previous state (0,1, tristate) until the ISOLATION is released. The controls for the ISOLATION travel through the chain. Isolation is controlled during sleep and wakeup sequencing.

## Note

The Device Manager must have the optional feature to remove isolation from DDR I/Os while allowing rest of the I/O isolation to be removed later. This allows for software to restore any critical peripherals from DDR and ensure the peripheral is in a required or valid state (like GPIO) before the remaining I/Os are removed from Isolation.

- Wakeup - I/O PAD can be individually enabled for wakeup using PADCONFx.wkup\_en register bit.
- -The wakeup controls and events (as well as enable and disable controls) travels through asynchronously through the chain during DeepSleep or MCU-Only. The global wakeup chain is enabled/controlled by the Device Manager. This is global control is achieved by qualifying each of the I/O PAD wakeup enables with global wakeup daisy chain control coming from Device Manager.
- PADCONFIG - Individual control on what will be the IO state during Isolation using PADCONFIGx control register bits.
- -The PADCONFIG registers must be used only if the default state of the I/O during the low power state does not meet system requirements.

The following terminal signal names are unique and are excluded from the isolation and wakeup daisy chains. Control of these signals can remain with GPIO even when I/O isolation is enabled. Refer to the device datasheet to determine which pins map to each signal name. Each pin has a corresponding GPIO that can be mapped to one of the GPIOs in the GPIO module.

- System signals: MCU\_RESETSTATz, WKUP\_CLKOUT0, EXT\_REFCLK1
- OLDI0 interface: All OLDI0\_x signals

The following terminal signal names are excluded from the isolation and wakeup daisy chains and not muxed with GPIO signals. Hence, these signals cannot be used as a wakeup event.

- System signals: MCU\_RESETz, MCU\_PORz, MCU\_ERRORn, WKUP\_CLKOUT0, EXT\_REFCLK1, RESET\_REQz, RESETSTATz, PORz\_OUT
- JTAG interface: TMS, TDI, TDO, TCK, TRSTn, EMU0, EMU1
- Oscillator signals: MCU\_OSC0\_XO, MCU\_OSC0\_XI, WKUP\_LFOSC0\_XO, WKUP\_LFOSC0\_XI
- CSI0 interface: All CSI0\_x signals
- USB signals: USB0\_DP, USB0\_DM, USB0\_RCALIB, USB0\_VBUS, USB1\_DP, USB1\_DM, USB1\_RCALIB, USB1\_VBUS
- DDR interface: All DDR0\_x signals

## 6.2.5 Power Supply Modules

## 6.2.5.1 Power OK (POK) Modules

## Note

All POK modules are in MCU domain regardless of the domain of the voltage they monitor.

## Note

In this family of devices, the Power-on-reset module is used only for voltage monitoring, as three additional POK modules. For more information about POK functionality in POR module - voltage being monitored and type (under voltage or over voltage), see Section 6.2.5.2.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

POK modules are responsible for accurately detecting the voltage levels. Each module is trimmed to account for process and temperature variations. The trim values are provided by eFuse chains enabled by a POR/Reset Generator (PRG) module.

Two types of POK modules are implemented in this family of devices - POK and POK\_SA. See Table 6-13 about the type of a POK and the voltage it is monitoring. More information about the two types of POKs is given further in this section.

Table 6-13. POK Module Overview

| POK Module Instance Name   | PRG Index (3)   |   POK Index (1) | Voltage Monitored   | Module Type   | OV/ UV (2)   | Description                                  |
|----------------------------|-----------------|-----------------|---------------------|---------------|--------------|----------------------------------------------|
| IPOK_VDD_CORE_OV           | PRG0            |               4 | VDD_CORE            | POK_CORE      | OV           | Voltage Monitor for VDD_CORE                 |
| IPOK_VDDA_PMIC_IN_UV       | PRG0            |               3 | VMON_ER_VSYS        | POK_SA        | UV           | Voltage Monitor for PMIC_IN                  |
| IPOK_VDDS_DDRIO            | PRG1            |               4 | VDDS_DDR            | POK_CORE      | UV/OV        | Voltage Monitors for DDRIO                   |
| IPOK_VDDR_CORE             | PRG1            |               3 | VDDR_CORE           | POK_CORE      | UV/OV        | Voltage Monitors for VDDR_CORE               |
| IPOK_VDDS_CAP_MCU          | PRG1            |               2 | CAP_VDDS_MCU        | POK_CORE      | UV/OV        | Voltage Monitors for MCU mid-rail            |
| IPOK_VDDS_MCU_1P8          | PRG1            |               1 | VMON_1P8_SOC        | POK_1P8       | UV/OV        | Voltage Monitors for 1.8-V I/O supply in MCU |
| IPOK_VDDSHV_MCU_3P3        | PRG1            |               0 | VMON_3P3_SOC        | POK_3P3       | UV/OV        | Voltage Monitors for 3.3-V I/O supply in MCU |

- (1) The POK Index also represents the mapping index for relevant under and overvoltage status and interrupts where applicable.
- (2) UV: POK is set for undervoltage detection. OV: POK is set for overvoltage detection. UV/OV: POK monitors both OV and UV through a Ping-Pong mechanism.
- (3) Ping-pong mechanism is only applicable to PRG1.

Figure 6-6 and Figure 6-7 represent the block diagrams of the two POK types.

Figure 6-6. POK Block Diagram

<!-- image -->

Table 6-14. POK Configuration Registers

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 6-7. POK\_SA Block Diagram

<!-- image -->

Vref for both POK and POK\_SA types in Figure 6-6 and Figure 6-7 is supplied from POK module, see Section 6.2.5.2

## 6.2.5.1.1 Configuration Registers

Configuration registers needed for POK (Supervisor Module) are given in Table 6-14. For each POK there is one comparator that is controlled through the registers. These registers decide the functionality of the POK Comparator. It decides if it is UV/OV mode and also the threshold voltages.

Comparator threshold levels and corresponding configuration register settings are given in the following tables:

- •

- POK\_CORE: Table 6-15

- POK\_1P8: Table 6-16

- POK\_3P3: Table 6-17

| Register Name                                           | POK Type   |
|---------------------------------------------------------|------------|
| MCU_CTRL_MMR_CFG0_POK_VDD_CORE_OV_CTRL[7:0]             | POK_CORE   |
| MCU_CTRL_MMR_CFG0_POK_VDDR_CORE_UV_CTRL[7:0]            | POK_CORE   |
| MCU_CTRL_MMR_CFG0_POK_VDDR_CORE_OV_CTRL[7:0]            | POK_CORE   |
| MCU_CTRL_MMR_CFG0_POK_VMON_CAP_MCU_GENERAL_UV_CTRL[7:0] | POK_1P8    |
| MCU_CTRL_MMR_CFG0_POK_VMON_CAP_MCU_GENERAL_OV_CTRL[7:0] | POK_1P8    |
| MCU_CTRL_MMR_CFG0_POK_VDDSHV_MAIN_1P8_UV_CTRL[7:0]      | POK_1P8    |
| MCU_CTRL_MMR_CFG0_POK_VDDSHV_MAIN_1P8_OV_CTRL[7:0]      | POK_1P8    |
| MCU_CTRL_MMR_CFG0_POK_VDDSHV_MAIN_3P3_UV_CTRL[7:0]      | POK_3P3    |
| MCU_CTRL_MMR_CFG0_POK_VDDSHV_MAIN_3P3_OV_CTRL[7:0]      | POK_3P3    |
| MCU_CTRL_MMR_CFG0_POK_VDDS_DDRIO_UV_CTRL[7:0]           | POK_CORE   |
| MCU_CTRL_MMR_CFG0_POK_VDDS_DDRIO_OV_CTRL[7:0]           | POK_CORE   |

pok-002

<!-- image -->

[www.ti.com](https://www.ti.com/)

| POK Configuration Register bits   | POK Configuration Register bits   | THRESHOLD (V)                |
|-----------------------------------|-----------------------------------|------------------------------|
| [7]                               | [6:0]                             |                              |
| 0 1                               | XXX XXXX XXX XXXX                 | 474mV - 1.35V 726mV - 1.645V |
| 0                                 | 000 0000                          | 0.4743                       |
| 0                                 | 000 0001                          | 0.4875                       |
| 0                                 | 000 0010                          | 0.5000                       |
| 0                                 | 000 0011                          | 0.5125                       |
| 0                                 | 000 0100                          | 0.5250                       |
| 0                                 | 000 0101                          | 0.5375                       |
| 0                                 | 000 0110                          | 0.5513                       |
| 0                                 | 000 0111                          | 0.5631                       |
| 0                                 | 000 1000                          | 0.5754                       |
| 0                                 | 000 1001                          | 0.5883                       |
| 0                                 | 000 1010                          | 0.6017                       |
| 0                                 | 000 1011                          | 0.6122                       |
| 0                                 | 000 1100                          | 0.6268                       |
| 0                                 | 000 1101                          | 0.6382                       |
| 0                                 | 000 1111                          | 0.6623                       |
| 0                                 | 001 0001                          | 0.6882                       |
| 0                                 | 001 0010                          | 0.7020 0.7115                |
| 0                                 | 001 0011                          |                              |
| 0                                 | 001 0100                          | 0.7262                       |
| 0                                 | 001 0101                          | 0.7363 0.7521                |
| 0                                 | 001 0110                          |                              |
| 0 0                               | 001 0111 001 1000                 | 0.7630 0.7742                |
| 0                                 | 001 1001                          | 0.7858                       |
| 0                                 | 001 1011                          | 0.8100                       |
| 0                                 | 001 1100                          | 0.8226                       |
| 0                                 | 001 1101                          | 0.8356                       |
| 0                                 | 001 1110                          | 0.8491                       |
| 0                                 | 010 0000                          | 0.8774                       |
| 0                                 | 010 0001                          | 0.8848                       |
| 0                                 | 010 0011                          | 0.9155                       |
| 0                                 | 010 0100                          | 0.9235                       |
| 0                                 | 010 0110                          | 0.9485                       |
|                                   | 010 0111                          | 0.9659                       |
| 0                                 | 010 1000                          | 0.9748                       |
| 0 0                               | 010 1001                          | 0.9839                       |

## Table 6-15. Bit Settings of POK\_CORE with VMON Threshold Values

<!-- image -->

## Table 6-15. Bit Settings of POK\_CORE with VMON Threshold Values (continued)

| POK Programmability                                                                                                  | POK Configuration Register bits   | POK Configuration Register bits   | THRESHOLD (V)                |
|----------------------------------------------------------------------------------------------------------------------|-----------------------------------|-----------------------------------|------------------------------|
|                                                                                                                      | [7]                               | [6:0]                             |                              |
| Under Voltage Detection                                                                                              | 0                                 | XXX XXXX XXX XXXX                 | 474mV - 1.35V 726mV - 1.645V |
| Over Voltage Detection 1 VMON Selection (Under Voltage Detection) hys_en=0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 |                                   | 010 1010                          | 1.0030                       |
|                                                                                                                      |                                   | 010 1011                          | 1.0120                       |
|                                                                                                                      |                                   | 010 1100                          | 1.0220                       |
|                                                                                                                      |                                   | 010 1101                          | 1.0320                       |
|                                                                                                                      |                                   | 010 1110                          | 1.0530                       |
|                                                                                                                      |                                   | 010 1111                          | 1.0630                       |
|                                                                                                                      |                                   | 011 0000                          | 1.0740                       |
|                                                                                                                      |                                   | 011 0001                          | 1.0850                       |
|                                                                                                                      |                                   | 011 0010                          | 1.0970                       |
|                                                                                                                      |                                   | 011 0011                          | 1.1140                       |
|                                                                                                                      |                                   | 011 0100                          | 1.1260                       |
|                                                                                                                      |                                   | 011 0101                          | 1.1380                       |
|                                                                                                                      |                                   | 011 0110                          | 1.1510                       |
|                                                                                                                      |                                   | 011 0111                          | 1.1630                       |
|                                                                                                                      |                                   | 011 1000                          | 1.1760                       |
|                                                                                                                      |                                   | 011 1001                          | 1.1900                       |
|                                                                                                                      |                                   | 011 1011                          | 1.2100                       |
|                                                                                                                      |                                   | 011 1100                          | 1.2240                       |
|                                                                                                                      |                                   | 011 1101                          | 1.2380 1.2530                |
|                                                                                                                      |                                   | 011 1110                          |                              |
|                                                                                                                      | 0                                 | 100 0000                          | 1.2760                       |
|                                                                                                                      | 0                                 | 100 0001                          | 1.2920                       |
|                                                                                                                      | 0                                 | 100 0010 100 0011                 | 1.3000                       |
|                                                                                                                      | 0                                 |                                   | 1.3160                       |
|                                                                                                                      | 0                                 | 100 0101                          | 1.3410                       |
|                                                                                                                      | 0                                 | 100 0110                          | 1.3500                       |
| 1                                                                                                                    |                                   | 000 0000                          | 0.7262                       |
| VMON Selection (Over Voltage Detection) hys_en=0 1 1 1 1 1 1 1                                                       |                                   | 000 0001                          | 0.7363                       |
| 1                                                                                                                    |                                   | 000 0010                          | 0.7521                       |
| 1                                                                                                                    |                                   | 000 0011                          | 0.7630                       |
| 1                                                                                                                    |                                   | 000 0100                          | 0.7743                       |
| 1                                                                                                                    |                                   | 000 0101                          | 0.7858                       |
| 1                                                                                                                    |                                   | 000 0110                          | 0.7977                       |
| 1                                                                                                                    |                                   | 000 0111                          | 0.8100                       |
| 1                                                                                                                    |                                   | 000 1000                          | 0.8226                       |
| 1                                                                                                                    | 1                                 | 000 1001                          | 0.8357                       |
| 1                                                                                                                    | 1                                 | 000 1010                          | 0.8491                       |
| 1                                                                                                                    | 1                                 | 000 1011                          | 0.8630                       |
| 1                                                                                                                    | 1                                 | 000 1100                          | 0.8774                       |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 6-15. Bit Settings of POK\_CORE with VMON Threshold Values (continued)

| POK Configuration Register bits   | POK Configuration Register bits   | THRESHOLD (V)                |
|-----------------------------------|-----------------------------------|------------------------------|
| [7]                               | [6:0]                             |                              |
| 0 1                               | XXX XXXX XXX XXXX                 | 474mV - 1.35V 726mV - 1.645V |
| 1                                 | 000 1101                          | 0.8848                       |
| 1                                 | 000 1110                          | 0.8999                       |
| 1                                 | 000 1111                          | 0.9155                       |
| 1                                 | 001 0000                          | 0.9236                       |
| 1                                 | 001 0001                          | 0.9400                       |
| 1                                 | 001 0010                          | 0.9485                       |
| 1                                 | 001 0011                          | 0.9659                       |
| 1                                 | 001 0100                          | 0.9748                       |
| 1                                 | 001 0101                          | 0.9839                       |
| 1                                 | 001 0110                          | 1.0030                       |
| 1                                 | 001 0111                          | 1.0120                       |
| 1                                 | 001 1000                          | 1.0220                       |
| 1                                 | 001 1001                          | 1.0320                       |
| 1                                 | 001 1010                          | 1.0530                       |
| 1                                 | 001 1011                          | 1.0630                       |
| 1                                 | 001 1100                          | 1.0740                       |
| 1                                 | 001 1101                          | 1.0850                       |
| 1                                 | 001 1110                          | 1.0970                       |
| 1                                 | 001 1111                          | 1.1140                       |
| 1                                 | 010 0000                          | 1.1260                       |
| 1                                 | 010 0001                          | 1.1380                       |
| 1                                 | 010 0011                          | 1.1630                       |
|                                   | 010 0100                          |                              |
| 1                                 |                                   | 1.1760                       |
| 1                                 | 010 0110                          | 1.1960                       |
| 1                                 | 010 0111                          | 1.2100                       |
| 1                                 | 010 1000                          | 1.2240                       |
| 1                                 | 010 1001                          | 1.2380                       |
| 1                                 | 010 1010                          | 1.2530                       |
| 1                                 | 010 1011                          | 1.2610                       |
| 1                                 | 010 1100                          | 1.2760                       |
| 1                                 | 010 1101                          | 1.2920                       |
| 1                                 | 010 1110                          | 1.3000                       |
| 1                                 | 010 1111                          | 1.3160                       |
| 1                                 | 011 0000                          | 1.3240                       |
| 1                                 | 011 0001                          | 1.3410                       |
| 1                                 | 011 0010                          | 1.3500                       |
| 1                                 | 011 0011                          | 1.3670                       |
| 1                                 | 011 0100                          | 1.3760                       |
| 1                                 | 011 0101                          | 1.3850                       |
| 1                                 | 011 0110                          | 1.4040                       |

<!-- image -->

## Table 6-15. Bit Settings of POK\_CORE with VMON Threshold Values (continued)

| POK Programmability                                       | POK Configuration Register bits   | POK Configuration Register bits   | THRESHOLD (V)   |
|-----------------------------------------------------------|-----------------------------------|-----------------------------------|-----------------|
| POK Programmability                                       | [7]                               | [6:0]                             | THRESHOLD (V)   |
| Under Voltage Detection                                   | 0                                 | XXX XXXX                          | 474mV - 1.35V   |
| Over Voltage Detection                                    | 1                                 | XXX XXXX                          | 726mV - 1.645V  |
| POK_CORE VMON Selection (Over Voltage Detection) hys_en=0 | 1                                 | 011 0111                          | 1.4130          |
| POK_CORE VMON Selection (Over Voltage Detection) hys_en=0 | 1                                 | 011 1000                          | 1.4230          |
| POK_CORE VMON Selection (Over Voltage Detection) hys_en=0 | 1                                 | 011 1001                          | 1.4420          |
| POK_CORE VMON Selection (Over Voltage Detection) hys_en=0 | 1                                 | 011 1010                          | 1.4520          |
| POK_CORE VMON Selection (Over Voltage Detection) hys_en=0 | 1                                 | 011 1011                          | 1.4620          |
| POK_CORE VMON Selection (Over Voltage Detection) hys_en=0 | 1                                 | 011 1100                          | 1.4720          |
| POK_CORE VMON Selection (Over Voltage Detection) hys_en=0 | 1                                 | 011 1101                          | 1.4830          |
| POK_CORE VMON Selection (Over Voltage Detection) hys_en=0 | 1                                 | 011 1110                          | 1.5040          |
| POK_CORE VMON Selection (Over Voltage Detection) hys_en=0 | 1                                 | 011 1111                          | 1.5150          |
| POK_CORE VMON Selection (Over Voltage Detection) hys_en=0 | 1                                 | 100 0000                          | 1.5260          |
| POK_CORE VMON Selection (Over Voltage Detection) hys_en=0 | 1                                 | 100 0001                          | 1.5370          |
| POK_CORE VMON Selection (Over Voltage Detection) hys_en=0 | 1                                 | 100 0010                          | 1.5480          |
| POK_CORE VMON Selection (Over Voltage Detection) hys_en=0 | 1                                 | 100 0011                          | 1.5600          |
| POK_CORE VMON Selection (Over Voltage Detection) hys_en=0 | 1                                 | 100 0100                          | 1.5710          |
| POK_CORE VMON Selection (Over Voltage Detection) hys_en=0 | 1                                 | 100 0101                          | 1.5830          |
| POK_CORE VMON Selection (Over Voltage Detection) hys_en=0 | 1                                 | 100 0110                          | 1.5950          |
| POK_CORE VMON Selection (Over Voltage Detection) hys_en=0 | 1                                 | 100 0111                          | 1.6070          |
| POK_CORE VMON Selection (Over Voltage Detection) hys_en=0 | 1                                 | 100 1000                          | 1.6200          |
| POK_CORE VMON Selection (Over Voltage Detection) hys_en=0 | 1                                 | 100 1001                          | 1.6320          |
| POK_CORE VMON Selection (Over Voltage Detection) hys_en=0 | 1                                 | 100 1010                          | 1.6450          |

<!-- image -->

[www.ti.com](https://www.ti.com/)

| POK Programmability                                               | POK Configuration Register bits   | POK Configuration Register bits   | THRESHOLD (V)                 |
|-------------------------------------------------------------------|-----------------------------------|-----------------------------------|-------------------------------|
|                                                                   | [7]                               | [6:0]                             |                               |
| Under Voltage Detection                                           | 0 1                               | XXX XXXX XXX XXXX                 | 1.44V - 2.173V 1.44V - 2.173V |
| Over Voltage Detection POK_1P8 (Under Voltage Detection) hys_en=0 | 0                                 | 010 0000                          | 1.44                          |
| Over Voltage Detection POK_1P8 (Under Voltage Detection) hys_en=0 | 0                                 | 010 0001                          | 1.452                         |
| Over Voltage Detection POK_1P8 (Under Voltage Detection) hys_en=0 | 0                                 | 010 0010                          | 1.477                         |
| Over Voltage Detection POK_1P8 (Under Voltage Detection) hys_en=0 | 0                                 | 010 0011                          | 1.502                         |
| Over Voltage Detection POK_1P8 (Under Voltage Detection) hys_en=0 | 0                                 | 010 0100                          | 1.515                         |
| Over Voltage Detection POK_1P8 (Under Voltage Detection) hys_en=0 | 0                                 | 010 0101                          | 1.543                         |
| Over Voltage Detection POK_1P8 (Under Voltage Detection) hys_en=0 | 0                                 | 010 0110                          | 1.556                         |
| Over Voltage Detection POK_1P8 (Under Voltage Detection) hys_en=0 | 0                                 | 010 0111                          | 1.585                         |
| Over Voltage Detection POK_1P8 (Under Voltage Detection) hys_en=0 | 0                                 | 010 1000                          | 1.6                           |
| Over Voltage Detection POK_1P8 (Under Voltage Detection) hys_en=0 | 0                                 | 010 1001                          | 1.615                         |
| Over Voltage Detection POK_1P8 (Under Voltage Detection) hys_en=0 | 0                                 | 010 1010                          | 1.645                         |
| Over Voltage Detection POK_1P8 (Under Voltage Detection) hys_en=0 | 0                                 | 010 1011                          | 1.661                         |
| Over Voltage Detection POK_1P8 (Under Voltage Detection) hys_en=0 | 0                                 | 010 1100                          | 1.677                         |
| Over Voltage Detection POK_1P8 (Under Voltage Detection) hys_en=0 | 0 0                               | 010 1101 010 1110                 | 1.694 1.728                   |
| Over Voltage Detection POK_1P8 (Under Voltage Detection) hys_en=0 | 0                                 | 010 1111                          | 1.745                         |
| Over Voltage Detection POK_1P8 (Under Voltage Detection) hys_en=0 | 0                                 | 011 0001                          | 1.781                         |
| Over Voltage Detection POK_1P8 (Under Voltage Detection) hys_en=0 | 0                                 |                                   |                               |
| Over Voltage Detection POK_1P8 (Under Voltage Detection) hys_en=0 |                                   | 011 0010                          | 1.799                         |
| Over Voltage Detection POK_1P8 (Under Voltage Detection) hys_en=0 | 0 0                               | 011 0011 011 0100                 | 1.828                         |
|                                                                   |                                   |                                   | 1.848                         |
|                                                                   | 0                                 | 011 0101                          | 1.868                         |
|                                                                   | 0                                 | 011 0110                          | 1.888                         |
|                                                                   | 0                                 | 011 0111                          | 1.909                         |
|                                                                   | 0                                 | 011 1000                          | 1.93                          |
|                                                                   | 0                                 | 011 1001                          | 1.952                         |
|                                                                   | 0                                 | 011 1010                          | 1.963                         |
|                                                                   | 0                                 | 011 1011                          | 1.986                         |
|                                                                   | 0 0                               | 011 1100 011 1101                 | 2.009 2.032                   |
|                                                                   |                                   | 011 1110                          | 2.056                         |
|                                                                   | 0                                 |                                   |                               |
|                                                                   | 0                                 | 100 0000                          | 2.094                         |
|                                                                   | 0                                 | 100 0001                          | 2.12                          |
|                                                                   | 0                                 | 100 0010                          | 2.133                         |
|                                                                   | 0                                 | 100 0011                          | 2.159                         |
| POK_1P8 (Under Voltage Detection) hys_en=0 1                      | 1                                 | 000 1100                          | 1.44                          |
|                                                                   | 1                                 | 000 1101                          |                               |
|                                                                   |                                   | 000 1110                          | 1.452 1.477                   |
|                                                                   | 1                                 | 000 1111                          | 1.502                         |
|                                                                   | 1                                 | 001 0000                          | 1.515                         |

## Table 6-16. Bit Settings of POK\_1P8 with VMON Threshold Values

<!-- image -->

## Table 6-16. Bit Settings of POK\_1P8 with VMON Threshold Values (continued)

| POK Programmability                        | POK Configuration Register bits   | POK Configuration Register bits   | THRESHOLD (V)   |
|--------------------------------------------|-----------------------------------|-----------------------------------|-----------------|
|                                            | [7]                               | [6:0]                             |                 |
| Under Voltage Detection                    | 0                                 | XXX XXXX                          | 1.44V - 2.173V  |
| Over Voltage Detection                     | 1                                 | XXX XXXX                          | 1.44V - 2.173V  |
| POK_1P8 (Under Voltage Detection) hys_en=0 | 1                                 | 001 0001                          | 1.543           |
|                                            | 1                                 | 001 0010                          | 1.556           |
|                                            | 1                                 | 001 0011                          | 1.585           |
|                                            | 1                                 | 001 0100                          | 1.6             |
|                                            | 1                                 | 001 0101                          | 1.615           |
|                                            | 1                                 | 001 0110                          | 1.645           |
|                                            | 1                                 | 001 0111                          | 1.661           |
|                                            | 1                                 | 001 1000                          | 1.677           |
|                                            | 1                                 | 001 1001                          | 1.694           |
|                                            | 1                                 | 001 1010                          | 1.728           |
|                                            | 1                                 | 001 1011                          | 1.745           |
|                                            | 1                                 | 001 1100                          | 1.763           |
|                                            | 1                                 | 001 1101                          | 1.781           |
|                                            | 1                                 | 001 1110                          | 1.799           |
|                                            | 1                                 | 001 1111                          | 1.828           |
|                                            | 1                                 | 010 0000                          | 1.848           |
|                                            | 1                                 | 010 0001                          | 1.868           |
|                                            | 1                                 | 010 0010                          | 1.888           |
|                                            | 1                                 | 010 0011                          | 1.909           |
|                                            | 1                                 | 010 0100                          | 1.93            |
|                                            | 1                                 | 010 0101                          | 1.952           |
|                                            | 1                                 | 010 0110                          | 1.963           |
|                                            | 1                                 | 010 0111                          | 1.986           |
|                                            | 1                                 | 010 1000                          | 2.009           |
|                                            | 1                                 | 010 1001                          | 2.032           |
|                                            | 1                                 | 010 1010                          | 2.056           |
|                                            | 1                                 | 010 1011                          | 2.069           |
|                                            | 1                                 | 010 1100                          | 2.094           |
|                                            | 1                                 | 010 1101                          | 2.12            |
|                                            | 1                                 | 010 1110                          | 2.133           |
|                                            | 1                                 | 010 1111                          | 2.159           |
|                                            | 1                                 | 011 0000                          | 2.173           |

<!-- image -->

[www.ti.com](https://www.ti.com/)

| POK Programmability                        | POK Configuration Register bits   | POK Configuration Register bits   | THRESHOLD (V)                   |
|--------------------------------------------|-----------------------------------|-----------------------------------|---------------------------------|
|                                            | [7]                               | [6:0]                             |                                 |
| Under Voltage Detection                    | 0 1                               | XXX XXXX XXX XXXX                 | 1.427V - 3.982V 2.184V - 3.958V |
| Over Voltage Detection                     | 0                                 | 000 0000                          | 1.427                           |
|                                            | 0                                 | 000 0001                          | 1.466                           |
|                                            | 0                                 | 000 0010                          | 1.501                           |
|                                            | 0                                 | 000 0011                          | 1.545                           |
|                                            | 0                                 | 000 0100                          | 1.576                           |
|                                            | 0                                 | 000 0101                          | 1.616                           |
|                                            | 0                                 | 000 0110                          | 1.658                           |
|                                            | 0                                 | 000 0111                          | 1.694                           |
|                                            | 0                                 | 000 1000                          | 1.731                           |
|                                            | 0                                 | 000 1001                          | 1.769                           |
|                                            | 0                                 | 000 1010                          | 1.81                            |
|                                            | 0                                 | 000 1011                          | 1.841                           |
|                                            | 0                                 | 000 1100                          | 1.885                           |
|                                            | 0 0                               | 000 1101 000 1110                 | 1.919 1.955                     |
|                                            | 0                                 | 000 1111                          | 1.992                           |
|                                            | 0                                 | 001 0001                          | 2.07                            |
|                                            |                                   |                                   | 2.111                           |
|                                            | 0                                 | 001 0010                          | 2.14                            |
|                                            | 0                                 | 001 0011                          |                                 |
| POK_3P3 (Under Voltage Detection) hys_en=0 | 0                                 | 001 0100                          | 2.184                           |
|                                            | 0                                 | 001 0101                          | 2.215                           |
|                                            | 0                                 | 001 0110                          | 2.262                           |
|                                            | 0                                 | 001 0111                          | 2.295                           |
|                                            | 0                                 | 001 1000                          | 2.329                           |
|                                            | 0                                 | 001 1001                          | 2.363                           |
|                                            | 0 0                               | 001 1010 001 1011                 | 2.399 2.436                     |
|                                            |                                   | 001 1100                          | 2.474                           |
|                                            | 0 0                               | 001 1101                          | 2.513                           |
|                                            | 0                                 | 001 1110                          | 2.554                           |
|                                            | 0                                 | 001 1111                          | 2.596                           |
|                                            | 0                                 | 010 0000                          | 2.639                           |
|                                            | 0                                 | 010 0001                          | 2.661                           |
|                                            | 0                                 | 010 0011                          | 2.753                           |
|                                            | 0                                 | 010 0100                          | 2.778                           |
|                                            | 0                                 | 010 0110                          | 2.853                           |
|                                            | 0                                 | 010 0111                          | 2.905                           |
|                                            | 0                                 | 010 1000                          | 2.932                           |
|                                            | 0                                 | 010 1001                          | 2.959                           |

## Table 6-17. Bit Settings of POK\_3P3 with VMON Threshold Values

<!-- image -->

Table 6-17. Bit Settings of POK\_3P3 with VMON Threshold Values (continued)

| POK Programmability                           | POK Configuration Register bits   | POK Configuration Register bits   | THRESHOLD (V)                   |
|-----------------------------------------------|-----------------------------------|-----------------------------------|---------------------------------|
|                                               | [7]                               | [6:0]                             |                                 |
| Under Voltage Detection                       | 0 1                               | XXX XXXX XXX XXXX                 | 1.427V - 3.982V 2.184V - 3.958V |
| Over Voltage Detection                        | 0                                 | 010 1010                          | 3.015                           |
| Over Voltage Detection                        | 0                                 | 010 1011                          | 3.044                           |
| Over Voltage Detection                        | 0                                 | 010 1100                          | 3.074                           |
| Over Voltage Detection                        | 0                                 | 010 1101                          | 3.104                           |
| Over Voltage Detection                        | 0                                 | 010 1110                          | 3.166                           |
| Over Voltage Detection                        | 0                                 | 010 1111                          | 3.198                           |
| Over Voltage Detection                        | 0                                 | 011 0000                          | 3.231                           |
| Over Voltage Detection                        | 0                                 | 011 0001                          | 3.264                           |
| Over Voltage Detection                        | 0                                 | 011 0010                          | 3.298                           |
| Over Voltage Detection                        | 0                                 | 011 0011                          | 3.35                            |
| Over Voltage Detection                        | 0                                 | 011 0100                          | 3.386                           |
| Over Voltage Detection                        | 0                                 | 011 0101                          | 3.423                           |
| Over Voltage Detection                        | 0                                 | 011 0110                          | 3.46                            |
| POK_3P3 (Under Voltage Detection) hys_en=0    | 0                                 |                                   | 3.498                           |
| POK_3P3 (Under Voltage Detection) hys_en=0    | 0                                 | 011 0111 011 1000                 | 3.538                           |
| POK_3P3 (Under Voltage Detection) hys_en=0    | 0                                 | 011 1001                          | 3.577                           |
| POK_3P3 (Under Voltage Detection) hys_en=0    | 0                                 | 011 1011                          | 3.639                           |
| POK_3P3 (Under Voltage Detection) hys_en=0    | 0                                 | 011 1100                          | 3.681                           |
| POK_3P3 (Under Voltage Detection) hys_en=0    | 0                                 | 011 1110                          | 3.769                           |
| POK_3P3 (Under Voltage Detection) hys_en=0    | 0                                 | 100 0000                          | 3.837                           |
| POK_3P3 (Under Voltage Detection) hys_en=0    | 0                                 | 100 0001                          | 3.884                           |
| POK_3P3 (Under Voltage Detection) hys_en=0    | 0                                 | 100 0011                          | 3.957                           |
| POK_3P3 (Under Voltage Detection) hys_en=0    |                                   | 100 0100                          | 3.982                           |
| 0 1                                           | 1                                 | 000 0000                          | 2.184                           |
| POK_3P3 (Over Voltage Detection) hys_en=0 1 1 | 1                                 | 000 0001                          | 2.215                           |
| POK_3P3 (Over Voltage Detection) hys_en=0 1 1 |                                   | 000 0010                          | 2.262                           |
| POK_3P3 (Over Voltage Detection) hys_en=0 1 1 | 1                                 | 000 0011                          | 2.295                           |
| POK_3P3 (Over Voltage Detection) hys_en=0 1 1 |                                   | 000 0100                          | 2.329                           |
| POK_3P3 (Over Voltage Detection) hys_en=0 1 1 | 1                                 | 000 0101                          | 2.363                           |
| POK_3P3 (Over Voltage Detection) hys_en=0 1 1 |                                   | 000 0110                          |                                 |
| POK_3P3 (Over Voltage Detection) hys_en=0 1 1 | 1                                 | 000 0111                          | 2.399 2.436                     |
| POK_3P3 (Over Voltage Detection) hys_en=0 1 1 | 1                                 | 000 1000                          | 2.474                           |
| POK_3P3 (Over Voltage Detection) hys_en=0 1 1 |                                   |                                   | 2.513                           |
| POK_3P3 (Over Voltage Detection) hys_en=0 1 1 | 1 1                               | 000 1001 000 1010                 | 2.554                           |
| POK_3P3 (Over Voltage Detection) hys_en=0 1 1 | 1                                 | 000 1011                          | 2.596                           |
| POK_3P3 (Over Voltage Detection) hys_en=0 1 1 | 1                                 | 000 1100                          | 2.639                           |
| POK_3P3 (Over Voltage Detection) hys_en=0 1 1 | 1                                 | 000 1101                          | 2.661                           |
| POK_3P3 (Over Voltage Detection) hys_en=0 1 1 | 1                                 | 000 1110                          | 2.707                           |

<!-- image -->

[www.ti.com](https://www.ti.com/)

Table 6-17. Bit Settings of POK\_3P3 with VMON Threshold Values (continued)

| POK Programmability                       | POK Configuration Register bits   | POK Configuration Register bits   | THRESHOLD (V)   |
|-------------------------------------------|-----------------------------------|-----------------------------------|-----------------|
|                                           | [7]                               | [6:0]                             |                 |
| Under Voltage Detection                   | 0                                 | XXX XXXX                          | 1.427V - 3.982V |
| Over Voltage Detection                    | 1                                 | XXX XXXX                          | 2.184V - 3.958V |
| POK_3P3 (Over Voltage Detection) hys_en=0 | 1                                 | 000 1111                          | 2.754           |
|                                           | 1                                 | 001 0000                          | 2.778           |
|                                           | 1                                 | 001 0001                          | 2.827           |
|                                           | 1                                 | 001 0010                          | 2.853           |
|                                           | 1                                 | 001 0011                          | 2.905           |
|                                           | 1                                 | 001 0100                          | 2.932           |
|                                           | 1                                 | 001 0101                          | 2.959           |
|                                           | 1                                 | 001 0110                          | 3.016           |
|                                           | 1                                 | 001 0111                          | 3.045           |
|                                           | 1                                 | 001 1000                          | 3.074           |
|                                           | 1                                 | 001 1001                          | 3.104           |
|                                           | 1                                 | 001 1010                          | 3.166           |
|                                           | 1                                 | 001 1011                          | 3.198           |
|                                           | 1                                 | 001 1100                          | 3.231           |
|                                           | 1                                 | 001 1101                          | 3.264           |
|                                           | 1                                 | 001 1110                          | 3.298           |
|                                           | 1                                 | 001 1111                          | 3.35            |
|                                           | 1                                 | 010 0000                          | 3.386           |
|                                           | 1                                 | 010 0001                          | 3.423           |
|                                           | 1                                 | 010 0010                          | 3.46            |
|                                           | 1                                 | 010 0011                          | 3.499           |
|                                           | 1                                 | 010 0100                          | 3.538           |
|                                           | 1                                 | 010 0101                          | 3.578           |
|                                           | 1                                 | 010 0110                          | 3.598           |
|                                           | 1                                 | 010 0111                          | 3.639           |
|                                           | 1                                 | 010 1000                          | 3.682           |
|                                           | 1                                 | 010 1001                          | 3.725           |
|                                           | 1                                 | 010 1010                          | 3.769           |
|                                           | 1                                 | 010 1011                          | 3.792           |
|                                           | 1                                 | 010 1100                          | 3.838           |
|                                           | 1                                 | 010 1101                          | 3.885           |
|                                           | 1                                 | 010 1110                          | 3.909           |
|                                           | 1                                 | 010 1111                          | 3.958           |

## 6.2.5.2 Power on Reset (POR) Module

This section describes the Power on Reset (POR) module.

## 6.2.5.2.1 POR Overview

POR module in this family of devices is responsible for detecting proper operating voltage levels on VDDA\_MCU (under voltage), and both under and over voltages for analog supply in MCU domain.

Table 6-18 shows POR modules allocation within device domains.

Table 6-18. POR Modules Allocation within Device Domains

|                 | Domain   | Domain   |
|-----------------|----------|----------|
| Module Instance | MCU      | MAIN     |
| POR0            | ✓        | -        |

## 6.2.5.2.2 POR Integration

The device supports one instance of a Power on Reset (POR) module - MCU\_POR0. MCU\_POR0 is located in MCU domain. Figure 6-8 shows the integration of MCU\_POR0.

Figure 6-8. POR Integration

<!-- image -->

Table 6-19. POR Modules

| POR Module Instance Name   | PRG Index   |   POK Index | Voltage Monitored   | Module Type   | OV/ UV (1)   | Description                                                                |
|----------------------------|-------------|-------------|---------------------|---------------|--------------|----------------------------------------------------------------------------|
| POKHV                      | PRG0        |           2 | VDDA_MCU            | POR           | UV           | Internal POR generation and power monitoring for 1.8-V supply and VDD_CORE |
| POKLVA                     | PRG0        |           1 | VDDA_MCU            | POR           | OV           | Internal POR generation and power monitoring for 1.8-V supply and VDD_CORE |
| POKLVB                     | PRG0        |           0 | VDD_CORE            | POR           | UV           | Internal POR generation and power monitoring for 1.8-V supply and VDD_CORE |

- (1) UV: POK is set for under voltage detection. OV: POK is set for over voltage detection. UV/OV: POK monitors both OV and UV via Ping-Pong mechanism.

<!-- image -->

<!-- image -->

## 6.2.5.3 PoR/Reset Generator (PRG) Modules

This device has two PoR/Reset Generator (PRG) modules - PRG\_PP\_0 and PRG\_PP\_1. Both of these modules are located in the MCU domain.

## 6.2.5.3.1 PRG Overview

A PRG module is responsible for implementing enable/disable controls and event/interrupt masking logic on all POK outputs.

Figure 6-9 shows the PRG module overview.

Figure 6-9. PRG0 Overview

<!-- image -->

Figure 6-10 shows the PRG module overview.

## 6.2.5.4 Power Glitch Detect (PGD) Modules

A Power Glitch Detect (PGD) circuit is used to detect short duration 'glitches' on the core and MPU power supplies. The PGD provides a low output when no glitch is detected and a high output when a glitch is detected.

Table 6-20 shows PGD modules allocation within device domains.

Table 6-20. PGD Allocation within Device Domains

|                 | Domain   | Domain   | Domain   |
|-----------------|----------|----------|----------|
| Module Instance | WKUP     | MCU      | MAIN     |
| IPGD_VDD_CORE   | -        | ✓        | -        |

Figure 6-11 shows the PGD block diagram.

Figure 6-10. PRG1 Overview

<!-- image -->

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 6-11. PGD Block Diagram

<!-- image -->

## Table 6-21 Summarizes the PGD integration.

## Table 6-21. PGD Integration Summary

| Module Instance   | Monitored Voltage   | PGD Control/Status Registers (1)   |
|-------------------|---------------------|------------------------------------|
| IPGD_VDD_CORE     | VDD_CORE            |                                    |

- (1) For more information about control registers, see , Control Module (CTRL\_MMR) .

## Note

A flag status bit in corresponding STAT register is cleared by clearing the [30] RSTB bit in the corresponding CTRL register, see for STAT and CTRL registers for a certain PGD module.

## Note

For more information on the interconnects, see , System Interconnect .

For more information on the power, reset and clock management, see the corresponding sections within , Device Configuration .

For more information on the device interrupt controllers, see , Interrupt Controllers .

## 6.2.5.5 Voltage and Thermal Manager (VTM)

## 6.2.5.5.1 VTM Overview

This section describes the Voltage and Thermal Manager (VTM) module in the device.

The VTM module supports voltage and thermal management of the device by providing control of on-chip temperature sensors.

The device supports a single VTM module, VTM0, which is located in the WKUP domain. VTM0 has two associated temperature monitors, Temp\_Sensor\_Main\_0, and Temp\_Sensor\_Main\_1, each of which are located near hotspots in the device die.

Figure 6-12 shows VTM module allocation within device domains.

<!-- image -->

Figure 6-12. VTM Overview

## 6.2.5.5.1.1 VTM Features

VTM module supports the following features:

- Programming of temperature-crossing thresholds
- Signals when programed thresholds are exceeded - up to 3 alerts:
- -Three full reference 10-bit temperature threshold points, THPT1, THPT2 and THPT0.

<!-- image -->

<!-- image -->

## [www.ti.com](https://www.ti.com/)

- -Two relative 4-bit delta values vs THPT1 (one an increment and another a decrement), each able to set additional threshold point, THPT2 and THPT0.
- Supports up to 8 temperature monitors
- Allows resolution of 0.5°C for temperature reading and threshold point temperature alert/interrupt generation.
- Supports PMIC/LDO set-up with Class-0 VDD-VID settings
- Support of tentative customization of OPP voltage per device (in support of multiple OPPs)
- Maximum temperature alert
- Supports one shot sampling mode and continuous monitoring mode for the sensors
- Contains registers with reset defaults from e-fuse values needed to supports SR-Class0 via e-fuse/ manufacturing calibration and firmware and/or software using those values to program the PMIC/LDO with the Class-0 VDD-VID setting.
- Contains registers with reset defaults from e-fuse values per SOC for a tentative customization of OPP voltage per device (in support of multiple OPPs/DVFS).
- Core voltage domains that don't require any SR-Class0 or thermal management shall not be controlled or map to any of the MCU\_VTM0 voltage domain group.
- Contains registers with reset defaults from e-fuse values or TIE-OFFs to provide control for temperature monitors and interrupt generation needed to support thermal management customized if necessary in a per voltage domain basis.
- Provides register control, status and interrupt generation, and alerts for up to 8 temperature monitors.
- Stores in the registers the defaults for temperature detection threshold points and other temperature monitor control values for Firmware usage.
- Samples, captures, and allows for register read of the on-die temperature monitor present reading.
- Provides interrupt and status for out of range temperature reading.
- Provides one full reference 10-bit temperature threshold point, THPT1.
- Provides 2 relative 3-bit delta values versus THPT1, one an increment and another a decrement, which yields 2 additional threshold points, THPT2 and THPT0, in close proximity to THPT1.
- Provides 3 temperature threshold point alert signals (level), GT\_TH1\_ALERT, GT\_TH2\_ALERT and LT\_TH0\_ALERT, for each one of the up to 8 temperature monitors.
- Provides 3 temperature threshold point interrupt flags, GT\_TH1\_INT, GT\_TH2\_INT and LT\_TH0\_INT, for each one of the up to 8 voltage domains.
- Provides 3 temperature threshold point interrupts (level-only) for the entire MCU\_VTM0, GT\_TH1\_INT, GT\_TH2\_INT and LT\_TH0\_INT, which are driven out of MCU\_VTM0 and are shared by the 8 voltage domains. The output port interrupts correspond to the OR function of the contributions of the 8 voltage domains.
- Software must read the corresponding flags in each of the 8 voltage domains to identify which voltage domain is active.
- Allows for temperature reading and threshold point temperature alert and interrupt generation with 0.5°C of resolution.

## 6.2.5.5.1.2 VTM Not Supported Features

- No support for AVS-Class0 with temperature compensation (AVS0 + TC)
- No support for K1 or K2 4/6-bit VCNTL/VID parallel or 2-step interfaces.
- No integrated I2C inside VTM
- No direct hardware triggering of I2C transactions by VTM. Only interrupt and event generation is supported.
- No support for voltage and thermal management of I/O voltage domains. Only core domain voltage/thermal management is supported.
- VTM0 does not contain or support register groups or control hooks for I/O voltage domains.
- Core voltage domains that do not require any voltage or thermal management are not controlled or mapped to any of the VTM0 voltage domain groups.
- Everything else not explicitly listed in Section 6.2.5.5.1.1 is not supported.
- No oversampling of the temperature reading
- No support for eFuse defaults of all register values

## 6.2.5.5.2 VTM Functional Description

## 6.2.5.5.2.1 VTM Temperature Status and Thermal Management

VTM module provides temperature reading and interrupt/alert information for thermal management.

VTM controls the temperature monitors in the die. A single VTM can control up to 8 monitors via its registers. The VTM enables the sensors periodically to keep the reported data continually updated becuase the device sensors are not periodical. The temperature value coming back from the monitor is captured and reported by the VTM registers. The VTM keeps the sensors in reset state when not enabled to save power and reduce sensor usage to maximize the sensor life.

## Note

A temperature diode sensor is used to measure silicon junction temperature, for more information about temperature diode, see the device-specific Datasheet.

## 6.2.5.5.2.1.1 10-bit Temperature Values Versus Temperature

Table 6-22 shows a table lookup method for translating code to temperature from temperature monitors which correspond to the temperature measured read from the VTM0\_VTM\_TMPSENS\_STAT\_J [9-0] DATA\_OUT bitfields. Table 6-22 also provides the values for the temperatures coded in VTM0\_VTM\_MISC\_CTRL2 [25-16] MAXT\_OUTRG\_ALERT\_THR0 and VTM0\_VTM\_MISC\_CTRL2 [9-0] MAXT\_OUTRG\_ALERT\_THR thresholds.

Table 6-22. Temperature Translation Table

| Parameter Type               |   Value |   Value |   Value |   Value |   Value |   Value |   Value |   Value |   Value |
|------------------------------|---------|---------|---------|---------|---------|---------|---------|---------|---------|
| Temperature [°C] (rounded)   |     -40 |     -25 |       0 |      25 |      50 |      75 |     100 |     125 |     150 |
| Temperature [°C] (unrounded) |  -40.03 |  -24.95 |    0.01 |   25.02 |   49.94 |   75.03 |  100.02 |  124.97 |  150.00 |
| DATA_OUT Code                |      28 |      77 |     164 |     260 |     366 |     485 |     620 |     773 |     949 |

Table 6-23 shows a table that gives coefficients of polynomial to calculate code or temperature. The equation to calculate code or temperature is:

<!-- formula-not-decoded -->

## Table 6-23. Equation Method to Calculate Code or Temperature

| Function              | Unit                  | Coefficient   | Coefficient   | Coefficient   | Coefficient   | Coefficient   |
|-----------------------|-----------------------|---------------|---------------|---------------|---------------|---------------|
|                       |                       | a4            | a3            | a2            | a1            | a0            |
| Code = f(Temperature) | Decimal value of code | 4.9847E-08    | 1.6972E-05    | 6.8759E-03    | 3.6509E+00    | 1.6407E+02    |
| Temperature = f(Code) | °C                    | -9.2627E-12   | 6.0373E-08    | -1.7058E-04   | 3.2512E-01    | -4.9002E+01   |

## 6.2.5.5.2.2 VTM Temperature Driven Alerts and Interrupts

All 3 alerts from the temperature monitors are available as inputs of the mask and alert merging logic block of each voltage domain, such that the temperature monitors that are relevant to each voltage domain can be selected as the contributors to the generation of the 3 combined interrupts in each voltage domain (5 shown in sketch; 3 ). This logic is presented in Figure 6-13. The THERM\_MAXTEMP\_OUTRANGE\_ALERT is not shown in this figure. Notice that the same temperature sensor can contribute to more than one voltage domain and each voltage domain can have multiple sensors contributing to the interrupt generation in that VD, see VTM\_CFG1\_VD\_EVT\_SET\_j and VTM\_CFG1\_VD\_EVT\_CLR\_j registers.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 6-13. VTM Alert and Interrupt Generation

<!-- image -->

## Note

The interrupts are only active when the sensor is in continuous mode. A one-shot sampling of the sensor will not trigger any interrupts.

Table 6-24 presents the connection of VTM TEMPSENSOR registers groups to voltage domains.

## Table 6-24. VTM TEMPSENSOR Register Groups Mapping to Voltage Domains

| Register Group          | Voltage Domain                                 |
|-------------------------|------------------------------------------------|
| WKUP_VTM_TMPSENS_*_0    | Sensor in VD_WKUP.                             |
| WKUP_VTM_TMPSENS_*_1    | Sensor in VD_CORE near near MPU region.        |
| WKUP_VTM_TMPSENS2_*_2   | Sensor in VD_CC near C7x region.               |
| WKUP_VTM_TMPSENS_*_3    | Sensor in VD_CORE near GPU region.             |
| WKUP_VTM_TMPSENS_*_4    | Sensor in VD_CORE near CPSW0 and R5FSS region. |
| WKUP_VTM_TMPSENS_*[7-6] | Not-used.                                      |

## 6.2.5.5.2.3 VTM VID Voltage Domains

Table 6-25 presents the connection of VTM VD registers groups to voltage domains.

## Table 6-25. VTM VD Register Groups Mapping to Voltage Domains

Table 6-26 shows the relation between the VID bit-field values and voltage.

| Register Group        | Voltage Domain   |
|-----------------------|------------------|
| WKUP_VTM_*_VD_*[1-0]  | Not-used.        |
| WKUP_VTM_*_VD_*_2     | Maps to VD_CC    |
| WKUP_VTM_*_VD_*_[7-3] | Not-used.        |

## Table 6-26. VID Bit-field Values and Their Corresponding Voltage

| VID Bitfield Value, HEX   | Voltage, V     | VID Bitfield Value, HEX   |   Voltage, V | VID Bitfield Value, HEX   |   Voltage, V | VID Bitfield Value, HEX   |   Voltage, V |
|---------------------------|----------------|---------------------------|--------------|---------------------------|--------------|---------------------------|--------------|
| 0x0-0x1D                  | Invalid Values | 0x3B                      |        0.745 | 0x59                      |        0.895 | 0x77                      |        1.045 |
| 0x1E                      | 0.6            | 0x3C                      |         0.75 | 0x5A                      |          0.9 | 0x78                      |         1.05 |

<!-- image -->

## Table 6-26. VID Bit-field Values and Their Corresponding Voltage (continued)

| VID Bitfield Value, HEX   |   Voltage, V | VID Bitfield Value, HEX   |   Voltage, V | VID Bitfield Value, HEX   |   Voltage, V | VID Bitfield Value, HEX   | Voltage, V     |
|---------------------------|--------------|---------------------------|--------------|---------------------------|--------------|---------------------------|----------------|
| 0x1F                      |        0.605 | 0x3D                      |        0.755 | 0x5B                      |        0.905 | 0x79                      | 1.055          |
| 0x20                      |         0.61 | 0x3E                      |         0.76 | 0x5C                      |         0.91 | 0x7A                      | 1.06           |
| 0x21                      |        0.615 | 0x3F                      |        0.765 | 0x5D                      |        0.915 | 0x7B                      | 1.065          |
| 0x22                      |         0.62 | 0x40                      |         0.77 | 0x5E                      |         0.92 | 0x7C                      | 1.07           |
| 0x23                      |        0.625 | 0x41                      |        0.775 | 0x5F                      |        0.925 | 0x7D                      | 1.075          |
| 0x24                      |         0.63 | 0x42                      |         0.78 | 0x60                      |         0.93 | 0x7E                      | 1.08           |
| 0x25                      |        0.635 | 0x43                      |        0.785 | 0x61                      |        0.935 | 0x7F                      | 1.085          |
| 0x26                      |         0.64 | 0x44                      |         0.79 | 0x62                      |         0.94 | 0x80                      | 1.09           |
| 0x27                      |        0.645 | 0x45                      |        0.795 | 0x63                      |        0.945 | 0x81                      | 1.095          |
| 0x28                      |         0.65 | 0x46                      |          0.8 | 0x64                      |         0.95 | 0x82                      | 1.1            |
| 0x29                      |        0.655 | 0x47                      |        0.805 | 0x65                      |        0.955 | 0x83                      | 1.11           |
| 0x2A                      |         0.66 | 0x48                      |         0.81 | 0x66                      |         0.96 | 0x84                      | 1.12           |
| 0x2B                      |        0.665 | 0x49                      |        0.815 | 0x67                      |        0.965 | 0x85                      | 1.13           |
| 0x2C                      |         0.67 | 0x4A                      |         0.82 | 0x68                      |         0.97 | 0x86                      | 1.14           |
| 0x2D                      |        0.675 | 0x4B                      |        0.825 | 0x69                      |        0.975 | 0x87                      | 1.15           |
| 0x2E                      |         0.68 | 0x4C                      |         0.83 | 0x6A                      |         0.98 | 0x88                      | 1.16           |
| 0x2F                      |        0.685 | 0x4D                      |        0.835 | 0x6B                      |        0.985 | 0x89                      | 1.17           |
| 0x30                      |         0.69 | 0x4E                      |         0.84 | 0x6C                      |         0.99 | 0x8A                      | 1.18           |
| 0x31                      |        0.695 | 0x4F                      |        0.845 | 0x6D                      |        0.995 | 0x8B                      | 1.19           |
| 0x32                      |          0.7 | 0x50                      |         0.85 | 0x6E                      |            1 | 0x8C                      | 1.2            |
| 0x33                      |        0.705 | 0x51                      |        0.855 | 0x6F                      |        1.005 | 0x8D                      | 1.21           |
| 0x34                      |         0.71 | 0x52                      |         0.86 | 0x70                      |         1.01 | 0x8E                      | 1.22           |
| 0x35                      |        0.715 | 0x53                      |        0.865 | 0x71                      |        1.015 | 0x8F                      | 1.23           |
| 0x36                      |         0.72 | 0x54                      |         0.87 | 0x72                      |         1.02 | 0x90                      | 1.24           |
| 0x37                      |        0.725 | 0x55                      |        0.875 | 0x73                      |        1.025 | 0x91                      | 1.25           |
| 0x38                      |         0.73 | 0x56                      |         0.88 | 0x74                      |         1.03 | 0x92-0xFF                 | Invalid Values |
| 0x39                      |        0.735 | 0x57                      |        0.885 | 0x75                      |        1.035 |                           |                |
| 0x3A                      |         0.74 | 0x58                      |         0.89 | 0x76                      |         1.04 |                           |                |

## 6.2.5.5.2.4 VTM Clocking

The VTM has 2 reference clock inputs, WKUP\_VTM0\_FIX\_REF\_CLK and WKUP\_VTM0\_FIX\_REF2\_CLK. The WKUP\_VTM0\_FIX\_REF\_CLK is the high precision clock that is used for the sensors. The WKUP\_VTM0\_FIX\_REF2\_CLK is a lower precision clock that can be used during low power scenarios to keep the sensors running when the WKUP\_VTM0\_FIX\_REF\_CLK is shut off. WKUP\_VTM\_CLK\_CTRL[31] TSENS\_CLK\_SEL and WKUP\_VTM\_CLK\_CTRL[4-0] TSENS\_CLK\_DIV are used to switch between the clocks and to choose the divider value. All the sensors in all VDs controlled by this VTM will run off of the same reference clock.

## Note

Software must disable all sensors before switching the reference clock.

For more information about propagation sequence of the sensor changes, see Section 6.2.5.5.2.7.3, Sensors Programming Sequences .

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 6.2.5.5.2.5 VTM Retention Interface

VTM has a general purpose retention interface, consistent of 16 sets of 3 signals that can operate totally independently in order to provide retention for 16 signals in the SoC:

- LPMODE\_SLEEP\_RETIN[15:0]
- LPMODE\_SLEEP\_RETEN[15:0]
- LPMODE\_SLEEP\_RETOUT[15:0]

The input LPMODE\_SLEEP\_RETIN[n] is sampled and synchronized continuously while LPMODE\_SLEEP\_RETEN[n] = 0. The synchronized output is send out via LPMODE\_SLEEP\_RETOUT[n]. Once LPMODE\_SLEEP\_RETEN[n] = 1, then the synchronizer will latch the value and continue providing that latched value via LPMODE\_SLEEP\_RETOUT[n].

## 6.2.5.5.2.6 VTM ECC Aggregator

## Note

For more information about ECC Aggregator functionality, see ECC Aggregator .

## 6.2.5.5.2.7 VTM Programming Model

## 6.2.5.5.2.7.1 VTM Maximum Temperature Outrange Alert

THERM\_MAXTEMP\_OUTRANGE\_ALERT is used at the device level in order to generate device warm reset. The alert is asserted when the device overheats and exceeds the maximum temperature limit specified for the device, namely 125°C.

The following is the sequence to assert the THERM\_MAXTEMP\_OUTRANGE\_ALERT:

1. For the output to go active ('1'), the VTM has to be configured to operate with at least one of its temperature sensors enabled, and VTM\_CFG1\_TMPSENS\_CTRL\_j[11] MAXT\_OUTRG\_EN = 1 for the corresponding enabled sensor.
2. In addition, VTM\_CFG2\_MISC\_CTRL[0] ANYMAXT\_OUTRG\_ALERT\_EN has to be set to '1'.
3. With the previous configuration set and at least one of the temperature sensors properly configured, and enabled, if the temperature of the die ever exceeds the programmed value in VTM\_CFG2\_MISC\_CTRL2, the VTM output will be driven '1' once the sensor detects the programmed maximum temperature.
4. At the device level the VTM output, THERM\_MAXTEMP\_OUTRANGE\_ALERT, will drive the PLL controllers into warm reset state with the PLL controllers entering condition, at the same time that all the PLLs go into clock bypass mode.
5. By the actions described in No.4, the device will considerably reduce its power consumption, which over the passing of a few seconds will cause the device to reduce its temperature.
6. The VTM sensor continues to read the temperature and once the code corresponding to the programmed value in VTM\_CFG2\_MISC\_CTRL2[25-16] MAXT\_OUTRG\_ALERT\_THR0 is detected the VTM drives THERM\_MAXTEMP\_OUTRANGE\_ALERT = 0.
7. After No.6 is fulfilled, the PLL controllers no longer have the THERM\_MAXTEMP\_OUTRANGE\_ALERT driving the request and thus the PLL controllers bring the SoC out of reset and the boot sequence re-starts. At the same time the PLLs get out of bypass mode and start with their target programmed frequencies for the boot process.

## Note

THERM\_MAXTEMP\_OUTRANGE\_ALERT output of VTM is mapped to VTM\_CFG2\_MISC\_CTRL[0] ANY\_MAXT\_OUTRG\_ALERT\_EN.

Notice that exceeding of the programmed value in VTM\_CFG2\_MISC\_CTRL2[9-0]

MAXT\_OUTRG\_ALERT\_THR boundary doesn't result in a PORz (cold reset) event, but instead a event. Otherwise if cold reset is applied to the MCU/WKUP domains of the device, the VTM will be fully reset and the output THERM\_MAXTEMP\_OUTRANGE\_ALERT will be cleared to '0' immediately.

## 6.2.5.5.2.7.2 Temperature Monitor during Low Power Modes

For more information about device Low Power Modes (LPM), see Device Power States .

The following sequence has to be follow in LPM:

1. During MCU\_ONLY LPM VD\_CORE is OFF and VD\_MCU and VD\_WKUP are ON, so:
- WKUP\_VTM\_TMPSENS\_CTRL\_1[1] TMPSOFF needs to be programmed for the sensor to be disabled and WKUP\_VTM\_TMPSENS\_CTRL\_1, and VTM\_TMPSENS\_TRIM\_1 registers settings for this sensor to go to its reset state.
2. If the exit from low power modes in the device results in the VD\_CORE also being ON, then at that point the remaining TMPSENS modules can be enabled (WKUP\_VTM\_TMPSENS\_CTRL\_1, WKUP\_VTM\_TMPSENS\_TRIM\_1 registers).

## 6.2.5.5.2.7.3 Sensors Programming Sequences

## Sensors Control Modifications Sequence:

1. Write changes to registers.
2. Wait for 900ns to 1us (long enough for sensor period of slowest 1.15 MHz sensor clock plus some extra).
3. New changes can be written to registers.

## Reset Sensors Sequence:

1. Set the WKUP\_VTM\_TMPSENS\_CTRL\_j[6] CLRZ bit to enable the sensor (so that it has the ENA input high).
2. Wait for 900ns to 1us for the sensor clock to toggle and register the updated ENA pin.
3. Clear WKUP\_VTM\_TMPSENS\_CTRL\_j[6] CLRZ to disable and reset the sensor (as it requires an ENA transition from 1 to 0 to reset initially) .
4. Wait for 900ns to 1us for the sensor clock to toggle and register the updated ENA pin.
5. Now the sensor can be configured and enabled normally.

## 6.2.5.5.2.8 AVS-Class0

Adaptive Voltage Scaling (AVS) Class 0 is a procedure for lowering the voltage on certain device power rails. AVS Class 0 attempts to normalize the power consumption across all devices. The optimal voltage for each AVS supported rail of each device is determined after analysis in the factory, based on the strength of the device during manufacturing. This value is written in the device eFuse where it can be read through dedicated registers.

AVS can be enabled by system software after primary boot. Refer to AVS Support on how to enable AVS based on these registers.

## 6.3 Reset

This chapter describes the device reset signals and contains details on reset management.

## 6.3.1 Overview

## Reset Introduction

A reset is designed to bring a device or subsystem into a known state. Resets occur after power up events, as well as through software and hardware reset requests. This section introduces the device reset capabilities and functionality.

## Device Resets

The Device Power-on-Reset (POR) is controlled by the external pin MCU\_PORz. This pin is driven by an external (off-chip) "Power-Good" Circuit or Power Management IC (PMIC). The MCU\_PORz pin should be held active LOW (0) during the entire power-up phase. The device should be held in reset until all power supplies are stable with an additional delay for the High Frequency Oscillator (HFOSC0) clock to stabilize.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

The SoC is divided into two separate functional Reset Domains: MCU Reset Domain and MAIN Reset Domain (each containing specific processing cores and peripherals).

- MCU Reset Domain: Managed by the MCU Domain, PLLCTRL and PSC, this includes ARM ®  Cortex ® - M4F MCU Processor (M4FSS).
- MAIN Reset Domain: Managed by the MAIN Domain, PLLCTRL and PSC, this includes the high performance application Arm Cortex-A53 cores (A53SS), Device Management and Low Power Management (DM R5F), Security Controller (SMS0 - Dual core M4F) and Programmable Real-Time Unit Subsystem (PRUSS0).
- A subset of MAIN and MCU domains is logically grouped ad WKUP domain. This domain is always on and is responsible for device low power management. DM R5F is located in this domain. See Figure 6-16.
- Security controller SMS has 2 submodules:
- -TIFS (TI Foundational Security) has a dedicated M4F responsible for device security
- -HSM (Hardware Security Mode) has a dedicated M4F responsible for customer/application centric security (such as AutoSAR)

Figure 6-14 illustrates the high-level reset domain partition.

<!-- image -->

Figure 6-14. High Level Reset Control

## 6.3.1.1 MCU Domain Supported Resets

- Power-On-Resets
- -MCU\_PORx device pin: This power-on-reset will reset the entire device including MCU and MAIN domains.
- Warm Resets
- -MCU\_RESETz device pin
- -MCU domain software warm reset
- -MCU domain ESM error reset
- -SMS cold reset

The warm resets listed above will reset the entire device including MCU and MAIN domains.

- Local Module Resets
- -MCU domain LPSC module local reset: This reset is generated by the MCU PSC to locally reset the M4F CPU core

## 6.3.1.2 MAIN Domain Supported Resets

- Power-On-Resets
- -MAIN domain software POR reset
- -MAIN domain hardware POR reset generated by MCU\_PORz
- Warm Resets
- -RESETz\_REQ device pin
- -MAIN domain ESM error reset
- -MAIN domain software warm reset
- -SMS cold reset
- -MCU domain warm reset will also generate a MAIN domain warm reset
- Local Module Resets
- -MAIN domain LPSC module local reset: This reset is generated by the MAIN PSC to locally reset the Processor cores (A53, SMS M4F, DM R5F, PRUSS)

The device can be configured via software such that a Main domain resets can be isolated from MCU domain. When the MCU domain is configured for reset isolation, MAIN domain resets will only reset the MAIN domain and the MCU domain will remain unaffected by all MAIN domain resets. All MCU domain resets will cause a reset to the entire device (including MAIN and MCU domains).

## 6.3.1.3 High-Level Reset Flow

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

High Level Reset Flow explains the high-level device power-up and reset use cases.

Figure 6-15. High Level Reset Flow

<!-- image -->

## 6.3.1.4 Reset Terminology

DM

Device Management (including Low Power Management)

POR

Power-On-Reset

ESM

Error Signaling Module

Reset Isolation

The module or domain is exempt from specific resets

PSC

Power Sleep Controller

LPSC

Local Power Sleep Controller

PD

Power Domain

VD

Voltage Domain

PRG

Power Reset Generator

POK

Power OK

PGD

Power Glitch Detector

PLLCTRL

PLL and Reset Controller

HHV

High Heating Value mode (IO Pin Fail-safe Control (Tri-State Output))

VTM

Voltage and Temperature Monitor

HFOSC

Internal Device High-Frequency Oscillator

SMS

Security Management Subsystem

TIFS

Texas Instruments Foundational Security

HSM

Hardware Security Module

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 6.3.1.5 Reset Architecture

## 6.3.1.5.1 Reset Architecture Block Diagram

Reset Architecture Block Diagram shows the device reset architecture block diagram. It describes the device reset sub-modules and critical internal signal interconnections.

<!-- image -->

Figure 6-16. Reset Architecture Block Diagram

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 6.3.1.5.2 SoC Reset Hardware Logic Diagram

SoC Reset Hardware Logic Diagram shows the reset hardware logic diagram. It describes the MAIN and MCU reset domains and processors connections as well as the available reset sources including reset pins and CTRLMMRs.

Figure 6-17. SoC Reset Hardware Logic Diagram

<!-- image -->

## 6.3.1.5.3 MCU Domain Reset Hardware Logic Diagram

MCU Domain Reset Hardware Logic Diagram shows the external and internal signals associated with the MCU domain resets.

<!-- image -->

Figure 6-18. MCU Domain Reset Hardware Logic Diagram

<!-- image -->

<!-- image -->

## 6.3.1.5.4 MAIN Domain Reset and PORz Hardware Logic Diagrams

Figure 6-19. MAIN Domain Resetz Hardware Logic Diagram

<!-- image -->

Figure 6-20. MAIN Domain PORz Hardware Logic Diagram

<!-- image -->

## 6.3.2 Reset Sources

Device Reset Sources summarizes the available reset sources that are supported by the device.

Table 6-27. Device Reset Sources

| Reset Name         | Device Domain   | Reset Type                                 | Sync/ Async   | Pin/ Register/ Internal   | Details                         |
|--------------------|-----------------|--------------------------------------------|---------------|---------------------------|---------------------------------|
| MCU_PORz           | MCU MAIN        | Hardware POR                               | Async         | MCU_PORz HW Pin           | MCU_PORz Details                |
| SW_MAIN_PORz       | MAIN            | Software POR                               | Sync          | MMR                       | SW_MAIN_PORz Details            |
| MCU_RESETz         | MCU MAIN        | Hardware warm reset                        | Async         | MCU_RESETz HW Pin         | MCU_RESETz Details              |
| SW_MCU_WARMRSTz    | MCU MAIN        | Software warm reset                        | Sync          | MMR                       | SW_MCU_WARMRSTz Details         |
| MAIN_RESETz_REQ    | MAIN            | Hardware warm reset                        | Sync          | RESETz_REQ HW Pin         | MAIN_RESETz_REQ Details         |
| SW_MAIN_WARMRSTz   | MAIN            | Software warm reset                        | Sync          | MMR                       | SW_MAIN_WARMRSTz Details        |
| VTM Thermal Reset  | MCU MAIN        | Thermal error warm reset                   | Async         | Internal Signal           | VTM Thermal Alert Reset Details |
| ESM_ERRORz         | MCU MAIN        | ESM error warm reset                       | Async         | Internal Signal           | ESM_ERRORz Reset Details        |
| SMS_COLD_OUT_RST_n | MCU MAIN        | SMS0 cold reset                            | Async         | Internal Signal           | SMS Reset Details               |
| SMS_WARM_OUT_RST_n | MAIN            | SMS0 warm reset                            | Async         | Internal Signal           | SMS Reset Details               |
| DM_WDT_RST_n       | MCU MAIN        | DM Watchdog Timeout Reset during Deepsleep | Async         | Internal Signal           | MCU_RESETz Details              |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 6.3.3 Reset Status

Reset Status shows the Reset Status functionality. An output pin or software bit is used to represent the status of a specific individual reset.

Table 6-28. Reset Status

| Reset Status Name                           | Reset Status Source   | Reset Status Info                                          | Signal Active Level                                                   | Reset Signal Details          |
|---------------------------------------------|-----------------------|------------------------------------------------------------|-----------------------------------------------------------------------|-------------------------------|
| MCU_CTRL_MMR_CFG0_RST_STAT Status Register  | Register              | 4 bits in CTRLMMR on MCU warm reset status and assertion.  | Status bits read active HIGH (1) when a particular reset is asserted. |                               |
| WKUP_CTRL_MMR_CFG0_RST_STAT Status Register | Register              | 4 bits in CTRLMMR on WKUP warm reset status and assertion. | Status bits read active HIGH (1) when a particular reset is asserted. |                               |
| PORz_OUTz                                   | Output Pin            | On/Off pin status of MAIN PORz reset                       | Active LOW (0)                                                        | MAIN_PORz_OUT Status Pin      |
| RESETSTATz                                  | Output Pin            | On/Off pin status of MAIN warm reset                       | Active LOW (0)                                                        | MAIN_RESETSTATzSt atus Pin    |
| MCU_RESETSTATz                              | Output Pin            | On/Off pin status of MCU PORz reset                        | Active LOW (0)                                                        | MCU_RESETSTATz Status Pin     |
| MCU_ERRORn                                  | Output Pin            | On/Off pin status of MCU ESM_ERROR reset                   | Active LOW (0)                                                        | MCU_SAFETY_ERRO Rn Status Pin |

## 6.3.3.1 Reset Source Status Registers

All warm reset sources which trigger a device/domain warm reset are captured in the MCU domain CTRLMMR reset status register MCU\_CTRL\_MMR\_CFG0\_RST\_SRC . This register is only reset on MCU\_PORz.

The MCU domain CTRLMMR MCU\_CTRL\_MMR\_CFG0\_RST\_SRC register is shadowed in WKUP domain CTRLMMR WKUP\_CTRL\_MMR\_CFG0\_RST\_SRC so that MAIN domain processors can read it without directly accessing the MCU domain CTRLMMR.

After recovery from warm reset, software can read the CTRLMMR reset source register WKUP\_CTRL\_MMR\_CFG0\_RST\_SRC to identify the source of previous reset. After reading this reset source register, software must clear the register by writing to the MCU domain CTRLMMR, MCU\_CTRL\_MMR\_CFG0\_RST\_SRC .

Reset status bits read active HIGH (1) when a particular reset is triggered.

The following reset sources, which cause MCU and MAIN domain resets, are captured in the MCU domain CTRLMMR reset source register:

- MCU\_RESETz (Reset by Hardware Pin)
- SW\_MCU\_WARMRSTz (Reset by MCU domain CTRLMMR  1  )
- SW\_MAIN\_PORz\_MCUMMR (Reset by MCU domain CTRLMMR  1  )
- SW\_MAIN\_PORz\_MAINMMR (Reset by MAIN domain CTRLMMR  1  )
- MAIN\_RESET\_REQz (Reset by Hardware Pin)
- SW\_MAIN\_WARMRSTz\_MCUMMR (Reset by MCU domain CTRLMMR  1  )
- SW\_MAIN\_WARMRSTz\_MAINMMR (Reset by MAIN domain CTRLMMR  1  )
- SMS\_COLD\_OUT\_RST\_n (Reset by SMS)
- SMS\_WARM\_OUT\_RST\_n (Reset by SMS)
- THERM\_MAXTEMP\_OUTRANGE\_ALERT (Reset by VTM Max Temperature Alert)
- SYSR\_ASSERTRESET\_n (Reset by DEBUGSS)
- ESM\_ERROR\_RST\_n (Reset by ESM Error)
- DM\_WDT RST\_n (Reset by WKUP WDT Timeout during Deepsleep mode)
- DM\_MAIN\_PORz (Reset by DS\_MAIN\_POR\_PDOFF a WKUP domain CTRLMMR  1  during deepsleep)
- -MCU ESM Error will reset entire device
- -MAIN ESM Error will only reset MAIN domain when MCU domain is isolated. When MCU domain is not isolated, it will warm reset both MCU and MAIN domains.

## Note

1. MAIN domain software WARMRSTz and PORz control registers are defined in both WKUP domain CTRLMMR and MCU domain CTRLMMR.

When the MCU domain is isolated from MAIN domain, MCU M4FSS processor can reset the MAINdomain, by programming the reset control registers defined in the MCU domain CTRLMMR. This way MCU M4FSS does not need to access MAIN domain CTRLMMR for MAIN domain reset action.

Whena MAIN domain processor (A53, SMS, R5F) needs to issue resets to MAIN domain on error detection they will use the WARMRESETz and PORz MMR bits defined in the WKUP domain CTRLMMR.

## 6.3.3.2 MCU\_RESETSTATz Status Pin

The MCU\_RESETSTATz pin indicates the internal reset status of the device (active LOW). When LOW, it indicates that the MCU and MAIN domains are in warm reset state. When HIGH, it indicates that the MCU is out of warm reset state. Refer to Section 6.3.3.4 for MAIN domain reset status.

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

## 6.3.3.3 MCU\_ERRORn Status Pin

The MCU\_ERRORn pin indicates the MCU domain ESM status. This Output is used to signal an external agent that it needs to (or may need to) intervene because of an error. The Error Pin Output is active Low or PWM, based on the ESM Error Pin Control register pwm\_en field (Refer ESM IP) . This pwm\_en field should only be modified when the ESM is disabled, based on the Global Enable register. Refer ESM chapter for details.

While in Power-On-Reset, the Error Pin is active (asserted low). SoC drives a Low via a weak internal pull-down. After Power-On-Reset condition is removed, ESM will drive the Error Pin. During a Warm Reset the state of the Error Pin is unchanged (i.e. the Error Pin logic is only reset by asserting MCU\_PORz low).

When MCU\_ERRORn output pin is configured to operate in level mode, a LOW indicates the MCU ESM module has registered an error. A HIGH indicates that there are no MCU ESM errors.

When MCU\_ERRORn output pin is configured to operate in PWM mode, no error is indicated by continuous toggle according to programmable MMR widths for high and low periods. When an error occurs, the error pin stops toggling and remains constant until the error is cleared. An external device (such as a PMIC) that is detecting the PWM toggles can identify the error if the pin stops toggling. The periods should be programmed such that they fit within the expectation of the external device.

## Note

This signal can be used by external safety devices to determine the device status and assert MCU\_PORz if necessary.

## 6.3.3.4 RESETSTATz Status Pin

This pin indicates warm reset status (active LOW) of the MAIN domain.

When LOW, it indicates that the MAIN domain is in a warm reset state.

When HIGH, it indicates that the MAIN domain is out of reset.

The status of this signal will be captured in MCU CTRLMMR registers.

## 6.3.3.5 PORz\_OUT Status Pin

This pin indicates the POR status of the MAIN domain (active LOW).

When LOW, it indicates the MAIN domain is in the POR state.

When HIGH, it indicates the MAIN domain is out of the POR state.

## Note

PORz\_OUT may be used to enable and/or disable output buffers of attached devices that share pins associated with BOOTMODE inputs, such that appropriate boot configuration values are allowed to propagate into the device without contention.

## 6.3.4 Reset Controls

The reset control registers enable, disable, and adjust specific reset operations. This section explains how to control certain device resets.

## 6.3.4.1 Reset Control Registers

MCU Domain Reset Control Registers shows the CTRLMMR registers that are able to enable and disable reset abilities and options.

## Table 6-29. MCU Domain Reset Control Registers

| Control Name          | Control Action                      | Control Register           |
|-----------------------|-------------------------------------|----------------------------|
| MCU_ESM_ERROR_RST_ENz | Enable MCU ESM_ERRORz reset         | MCU_CTRL_MMR_CFG0_RST_CTRL |
| SMS_COLD_RESET_ENz    | Enable SMS cold reset of MCU domain | MCU_CTRL_MMR_CFG0_RST_CTRL |

## Table 6-30. MAIN Domain Reset Control Registers

| Control Name           | Control Action                       | Control Register            |
|------------------------|--------------------------------------|-----------------------------|
| MAIN_ESM_ERROR_RST_ENz | Enable MAIN ESM_ERRORz Reset         | WKUP_CTRL_MMR_CFG0_RST_CTRL |
| SMS_COLD_RESET_ENz     | Enable SMS Cold Reset of MAIN Domain | WKUP_CTRL_MMR_CFG0_RST_CTRL |

## Note

For more information, see Control Module (CTRLMMR) .

<!-- image -->

<!-- image -->

## 6.3.4.2 Reset Isolation

## Reset Isolation Introduction

It is possible to isolate certain SoC modules and subsystems and prevent them from undergoing an arbitrarily generated warm reset. This is known as Reset Isolation. This section describes the device reset isolation capabilities.

Simple Reset Isolation Sequence Diagram shows a simple description of the device reset isolation sequence.

## RESET ISOLATION SEQUENCE

Figure 6-21. Simple Reset Isolation Sequence Diagram

<!-- image -->

## MCU Reset Isolation Details

Detailed Reset Isolation Sequence Diagram shows a detailed description of the MCU reset isolation sequences.

## MCU RESET ISOLATION SEQUENCE

<!-- image -->

Figure 6-22. Detailed Reset Isolation Sequence Diagram

<!-- image -->

<!-- image -->

## 6.3.5 Reset Details

## Reset Details Introduction

The Reset Details section will break down the available device resets and explain operating details such as sequencing and reset logic diagrams. It also includes any additional information related to the device resets.

## 6.3.5.1 POR Resets

## 6.3.5.1.1 SW\_MAIN\_PORz Reset

## Reset Overview

This reset is a software controlled MAIN domain POR reset defined in WKUP\_CTRL\_MMR\_CFG0\_RST\_CTRL and MCU\_CTRL\_MMR\_CFG0\_RST\_CTRL .

This software reset will generate a MAIN domain PORz.

M4FSS processor in MCU domain can trigger PORz to the MAIN domain by writing to the MCU\_CTRL\_MMR\_CFG0\_RST\_CTRL register.

MAIN domain processors can reset the MAIN domain by writing to the WKUP\_CTRL\_MMR\_CFG0\_RST\_CTRL register.

When the MCU domain is configured as a safety domain it must be isolated from SW\_MAIN\_PORz.

A reset isolation sequence for the MCU domain must be complete prior to reset propagation.

WKUP\_CTRL\_MMR\_CFG0\_RST\_CTRL and MCU\_CTRL\_MMR\_CFG0\_RST\_CTRL define a 4-bit field, SW\_MAIN\_POR[7:4], for generating a software-controlled POR for the MAIN domain (SW\_MAIN\_PORz).

When SW\_MAIN\_POR [7:4] field is set to '0110', the MAIN domain is in POR reset state (SW\_MAIN\_PORz = LOW).

When SW\_MAIN\_POR [7:4] is set to any other value, the MAIN domain is out of POR reset state (SW\_MAIN\_PORz = HIGH).

This bit field is reset to '1111' (Inactive State) by default.

## MCU Domain Effect

When MCU domain is configured as an independent domain, then the entire MCU domain is reset isolated. When MCU domain is not configured as independent domain then this SW\_MAIN\_PORz must not be used. Instead MCU\_PORz pin functions should be used.

MCU IOs are not affected.

## MAIN Domain Effect

All modules in MAIN domain are reset (including reset isolated modules).

IOs will enter safe state (as defined in the BALL STATE DURING RESET column of the Datasheet Pin Attributes table while this reset is active.

MAIN domain CTRLMMR boot configuration register is reset.

Device BOOTMODE pins will be re-latched after this reset is de-asserted.

Device will re-boot. During boot-up, R5FSS (secondary boot loader) will poll the CTRLMMR reset status and MCU ACTIVE MAGIC WORD registers and configure MCU domain/M4FSS processor accordingly.

## Additional Details

PORz\_OUT:

This pin indicates POR status output of the MAIN domain (active LOW).

When LOW, it indicates the MAIN domain is in POR state.

When HIGH, it indicates that the MAIN domain is out of POR state.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Note

PORz\_OUT may be used to enable and/or disable output buffers of attached devices that share IOs associated with BOOTMODE inputs, such that appropriate boot configuration values are allowed to propagate into the device without contention

## Note

The boot mode pins are latched internally on the rising edge of PORz\_OUT and are reset isolated from all other device resets.

## 6.3.5.1.2 MCU\_PORz Reset

## Reset Overview

This is the POR reset signal (active LOW) for the entire device, controlled by the MCU\_PORz HW Pin.

When LOW, it performs a POR reset on the entire device (MCU and MAIN domains) and puts IOs in a safe state (as defined in the BALL STATE DURING RESET column of the datasheet Pin Attributes table).

## MCU Domain Effect

All modules in MCU domain are reset.

MCU IOs are in HHV state (Reset State).

When MCU\_PORz is de-asserted, MCU IOs will enter the default state defined in the device Datasheet. MCU domain will be reconfigured by the device boot processor (secondary boot loader).

## MAIN Domain Effect

All modules in the MAIN domain are reset.

MAIN domain IOs are in HHV state (as defined in the BALL STATE DURING RESET column of the datasheet Pin Attributes table).

When MCU\_PORz is de-asserted, the MAIN domain IOs will enter default state as defined in the BALL STATE AFTER RESET column of the datasheet Pin Attributes table.

The device boot processor (secondary boot loader) will setup M4FSS as Safety or General-Purpose Processor.

## 6.3.5.2 Warm Resets

## 6.3.5.2.1 MAIN Domain Warm Reset Sequence Flow

MAIN Domain Warm Reset Sequence Flowchart explains the process for a typical MAIN domain warm reset.

## Main Warm Reset Sequence

<!-- image -->

Figure 6-23. MAIN Domain Warm Reset Sequence Flowchart

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 6.3.5.2.2 MAIN\_RESETz\_REQ Reset

## Reset Overview

This reset signal is the MAIN domain warm reset request (active LOW) controlled by the RESET\_REQz HW pin.

When LOW is detected, reset hardware generates an interrupt to processors (A53SS/R5FSS/M4FSS) so they can complete the reset isolation sequence before reset is propagated.

## MCU Domain Effect

When MCU domain is configured to operate independently, MCU domain reset isolation sequence is completed before propagating the RESETz to MAIN domain.

MCU IOs are not affected.

When MCU domain is not configured as independent, then this reset will also warm reset MCU domain.

## MAIN Domain Effect

This is a MAIN domain warm reset request. First, the reset isolation sequence is applied and then the reset is propagated.

All modules in MAIN domain are reset except for warm reset isolated modules and MAIN domain CTRLMMR register bits which are reset only on MAIN\_PORz.

IOs are not affected.

All processor cores are reset (A53SS, SMS, and R5FSS).

Reason for this reset is captured in the CTRLMMR reset source register

WKUP\_CTRL\_MMR\_CFG0\_RST\_SRC . After reset is de-asserted, device will boot-up. During device boot-up, DM R5F secondary boot loader will read the reset status and MCU ACTIVE MAGIC WORD registers and reconfigure the MCU M4F processor accordingly.

## Reset Sequence

The RESET\_REQz reset sequence is described below.

RESET\_REQz Sequence shows the timing between the RESET\_REQz reset signal and the internal RESETz (MAIN domain warm reset) signal. Refer to the datasheet for timing and pulse width requirements.

## Additional Reset Details

## RESETSTATz:

The RESETSTATz pin indicates the MAIN domain internal reset status (active LOW). This is a reflection of the reset status after the RESET\_REQz reset signal (RESET\_REQz HW Pin) is asserted.

When LOW, it indicates that the MAIN domain is in internal reset state.

When HIGH, it indicates that the MAIN domain is out of internal reset state.

RESETSTATz Timing shows the timing between the RESET\_REQz reset signal and the RESETSTATz output. Refer to the datasheet for timing and pulse width requirements.

## MAIN WARM RESET (RESET\_REQz Pin)

a0

<!-- image -->

Figure 6-24. RESET\_REQz Sequence

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

<!-- image -->

## 6.3.5.2.3 SW\_MAIN\_WARMRSTz Reset

## Reset Overview

This reset is software controlled MAIN domain warm reset defined in WKUP\_CTRL\_MMR\_CFG0\_RST\_CTRL and MCU\_CTRL\_MMR\_CFG0\_RST\_CTRL .

The M4FSS can issue a warm reset to the MAIN domain, by writing to the MCU domain CTRLMMR register.

The MAIN domain processors can issue a warm reset the WKUP domain, by writing to the MAIN domain CTRLMMR register.

## Note

When M4FSS is configured as safety processor it must be reset isolated from this MAIN domain warm reset.

A reset isolation sequence for MCU domain has to be complete prior to this reset propagation.

WKUP domain CTRLMMR and MCU domain CTRLMMR registers define a 4-bit field, SW\_MAIN\_WARMRST[3:0] for generating a software controlled warm reset for the MAIN domain (SW\_MAIN\_WARMRSTz).

When SW\_MAIN\_WARMRST[3:0] field is set to '0110', a MAIN domain warm reset is active (SW\_MAIN\_WARMRSTz = LOW).

When SW\_MAIN\_WARMRST[3:0] is set to any other value, the MAIN domain warm reset is inactive (SW\_MAIN\_WARMRSTz = HIGH).

This bit field is reset to '1111' (Inactive State) by default.

## Note

This software reset is equivalent to RESET\_REQz reset signal (RESET\_REQz HW Pin) functionality.

## MCU Domain Effect

When MCU domain is configured to operate independently, MCU domain reset isolation sequence is completed before propagating the RESETz to main domain.

MCU IOs are not affected.

When MCU domain is not configured as independent then, this reset will also warm reset MCU domain.

## MAIN Domain Effect

This is a MAIN domain reset request. First, the reset isolation sequence is applied and then the reset is propagated.

All modules in MAIN domain are reset except for reset isolated modules and MAIN domain CTRLMMR register bits which are reset only on MAIN\_PORz.

IOs are not affected.

All processor cores are reset (A53SS, SMS, and R5FSS).

Reason for this reset is captured in MAIN domain CTRLMMR reset status register

WKUP\_CTRL\_MMR\_CFG0\_RST\_STAT . After reset is de-asserted, device will boot-up. During device boot-up, R5FSS (secondary boot loader) will read the reset status and MCU ACTIVE MAGIC WORD registers and reconfigure the MCU domain/M4FSS processor accordingly.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 6.3.5.2.4 MCU\_RESETz Reset

## Reset Overview

The MCU\_RESETz signal is the warm reset input (active low) to the entire device, controlled by the MCU\_RESETz HW Pin.

When active, it resets all modules in the MCU and MAIN domains.

MCU\_RESETz will not reset selected WKUP\_CTRL\_MMR\_CFG0\_RST\_CTRL and MCU\_CTRL\_MMR\_CFG0\_RST\_CTRL register bits. These bits are only reset by PORz.

## MCU Domain Effect

All modules in MCU domain are reset except for MCU\_CTRL\_MMR\_CFG0\_RST\_CTRL bits which are reset only on MCU\_PORz.

IOs are not affected.

M4FSS is reset.

When MCU\_RESETz is de-asserted, the MCU domain needs to be reconfigured by R5FSS (secondary boot loader) in the MAIN domain.

## MAIN Domain Effect

All modules in the MAIN domain are reset except for CTRLMMR bits which are reset only by PORz.

IOs are not affected.

All processor cores are reset (A53SS, SMS, and R5FSS).

When MCU\_RESETz is de-asserted, the device goes through full boot. The reason for this reset is captured in the CTRLMMR reset source register MCU\_CTRL\_MMR\_CFG0\_RST\_SRC .

During device boot-up, the R5FSS (secondary boot loader) will read the CTRLMMR reset status and MCU ACTIVE MAGIC WORD registers and reconfigure the MCU domain/M4FSS processor accordingly.

## Additional Details

MCU\_RESETSTATz:

This pin indicates internal MCU\_RESETz reset status (active LOW).

When LOW, it indicates that the device, both MCU and MAIN domains, are in internal reset state.

When HIGH, it indicates that the device MAIN domains, are is out of internal reset state.

## Note

In order for the MAIN domain to come out of reset, RESETz\_REQ (RESET\_REQz HW Pin) must also be de-asserted.

Note

For more details see MCU\_RESETSTATz Status Pin.

## 6.3.5.2.5 SW\_MCU\_WARMRSTz Reset

## Reset Overview

This is a software MCU domain warm reset defined in MCU domain CTRLMMR.

MCU CTRLMMR defines a 4-bit field, SW\_MCU\_WARMRST[11:8] for generating a software warm reset in the MCU domain (SW\_MCU\_WARMRSTz).

When SW\_MCU\_WARMRST[11:8] field is set to '0110', MCU warm reset is active (SW\_MCU\_WARMRSTz = LOW).

When SW\_MCU\_WARMRST[11:8] is set to any other value, MCU warm reset is inactive (SW\_MCU\_WARMRSTz = HIGH).

This bit field is reset to '1111' (Inactive State) by default.

## Note

This software reset is equivalent to MCU\_RESETz warm reset signal (MCU\_RESETz HW Pin) functionality.

## MCU Domain Effect

All modules in the MCU domain are reset except for MCU domain CTRLMMR bits which are reset only on MCU\_PORz.

IOs are not affected.

M4FSS processor is reset.

When MCU\_RESETz is de-asserted, the MCU domain needs to be reconfigured by the R5FSS (secondary boot loader) in the MAIN domain.

## MAIN Domain Effect

All modules in the MAIN domain are reset except for CTRLMMR bits which are reset only on PORz.

IOs are not affected.

All processor cores are reset (A53SS, SMS, and R5FSS).

When MCU\_RESETz is de-asserted, the device goes through full boot. The reason for this reset is captured in CTRLMMR reset source register WKUP\_CTRL\_MMR\_CFG0\_RST\_SRC .

During device boot-up, the R5FSS (secondary boot loader) will read the CTRLMMR reset status and MCU ACTIVE MAGIC WORD and reconfigure the MCU domain/M4FSS processor accordingly.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

6.3.5.3 SMS Resets

6.3.5.3.1 SMS\_WARM\_OUT\_RST\_n Reset (MAIN Domain)

## Reset Overview

The SMS will issue this reset upon a security error.

When this reset is enabled in MAIN domain, it causes a MAIN domain warm reset.

This is a synchronous reset type (needs to complete reset isolation sequence).

## Note

This reset behavior is same as the RESETz\_REQ reset signal (RESET\_REQz HW Pin).

## MCU Domain Effect

When MCU domain is configured to operate independently, MCU domain reset isolation sequence is completed before propagating the RESETz to main domain.

MCU IOs are not affected.

When MCU domain is not configured as independent then, this reset will also warm reset MCU domain.

## MAIN Domain Effect

This is a MAIN domain warm reset request. First, the reset isolation sequence is applied and then the reset is propagated.

All modules in MAIN domain are reset except for CTRLMMR register bits which are reset only on PORz.

IOs are not affected.

All processor cores are reset (A53SS, SMS, and R5FSS).

Reason for this reset is captured in CTRLMMR reset source status register

WKUP\_CTRL\_MMR\_CFG0\_RST\_SRC . After reset is de-asserted, device will boot-up. During device boot-up, R5FSS (secondary boot loader) will read the reset status and MCU ACTIVE MAGIC WORD registers and reconfigure the MCU domain/M4FSS processor accordingly.

6.3.5.3.2 SMS\_COLD\_OUT\_RST\_n Reset (MAIN Domain)

## Reset Overview

This reset is a MAIN domain warm reset that is executed from the SMS. This is an asynchronous reset type (takes effect immediately). This SMS reset of the Main domain is enabled only when the SMS\_COLD\_RESET\_EN\_z bit in WKUP domain CTRLMMR is '0'.

## Note

This reset behavior is same as the RESETz\_REQ reset signal (RESET\_REQz HW Pin) with the exception that it takes effect immediately without need for any reset isolation sequence.

## MCU Domain Effect

When MCU domain is configured to operate independently, MCU domain reset isolation sequence is completed before propagating the RESETz to main domain.

MCU IOs are not affected.

When MCU domain is not configured as independent then, this reset will also warm reset MCU domain.

## MAIN Domain Effect

This is a MAIN domain asynchronous warm reset. Propagates immediately wihout any reset isolation sequence.

All modules in MAIN domain are reset except CTRLMMR register bits which are reset only on PORz.

IOs are not affected.

All processor cores are reset (A53SS, SMS, and R5FSS).

Reason for this reset is captured in CTRLMMR reset status register. After reset is de-asserted, device will boot-up. During device boot-up, R5FSS (secondary boot loader) will read the reset status and MCU ACTIVE MAGIC WORD registers and reconfigure the MCU domain/M4FSS processor accordingly.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 6.3.5.3.3 SMS\_COLD\_OUT\_RST\_n Reset (MCU Domain)

## Reset Overview

The device SMS will issue this reset upon a security error.

When this reset is enabled in MCU domain, it causes a whole device warm reset.

This SMS reset of the MCU domain is enabled only when the SMS\_COLD\_RESET\_ENz bit in MCU domain CTRLMMR is '0'.

When the M4FSS is configured as a safety processor, it can block this reset from resetting the MCU domain.

This is an asynchronous reset type (takes effect immediately)

## Note

This reset behavior is same as MCU\_RESETz reset signal (MCU\_RESETz HW Pin).

## MCU Domain Effect

All modules in MCU domain are reset except for CTRLMMR bits which are reset only on MCU\_PORz.

IOs are not affected.

M4FSS is reset.

When MCU\_RESETz is de-asserted, the MCU domain will be reconfigured by R5FSS (secondary boot loader) in the MAIN domain.

## MAIN Domain Effect

All modules in the MAIN domain are reset except for CTRLMMR bits which are reset only on PORz.

IOs are not affected.

All processor cores are reset (A53SS, SMS, and R5FSS).

When MCU\_RESETz is de-asserted, the device goes through full boot. The reason for this reset is captured in the CTRLMMR reset source register WKUP\_CTRL\_MMR\_CFG0\_RST\_SRC .

During device boot-up, the R5FSS (secondary boot loader) will read the CTRLMMR reset status and MCU ACTIVE MAGIC WORD and reconfigure the MCU domain/M4FSS processor accordingly.

## 6.3.5.4 VTM Thermal Alert Reset

## Reset Overview

The VTM has a hardware alert signal that indicates a fault when any of the sensors listed in Voltage and Thermal Manager Locations detect that the device is nearing the maximum temperature allowed.

This alert can be used to reset the device or part of the device to reduce the temperature. This alert is not a standard interrupt and so it does not include the usual set, clear and enable features. It does include an overall enable MMR bit, VTM\_CFG2\_MISC\_CTRL, along with enables per sensor from VTM\_CFG1 Registers.

The VTM module outputs an alert signal (THERM\_MAXTEMP\_OUTRANGE\_ALERT), when the device temperature goes beyond a maximum threshold.

This reset signal creates a MCU domain warm reset.

VTM alert will be active as long as the error condition (Device Temperature &gt; Maximum Temperature Threshold) is still TRUE.

When the error goes away, VTM alert will be de-asserted and device will come out of warm reset.

## Note

This signal, when asserted HIGH, will cause a device warm reset similar to MCU\_RESETz.

## MCU Domain Effect

All modules in MCU domain are reset except for MCU domain CTRLMMR bits which are reset only on MCU\_PORz.

IOs are not affected.

This reset is active as long as the VTM alert is active.

When THERM\_MAXTEMP\_OUTRANGE\_ALERT is de-asserted, the MCU domain needs to be reconfigured by R5FSS (secondary boot loader) in the MAIN domain.

## MAIN Domain Effect

All modules in the MAIN domain are reset except for CTRLMMR bits which are reset only on MAIN\_PORz. IOs are not affected.

All processor cores are reset (A53SS and R5FSS).

When THERM\_MAXTEMP\_OUTRANGE\_ALERT is de-asserted, the device goes through full initialization procedure. The reason for this reset is captured in the CTRLMMR reset source register WKUP\_CTRL\_MMR\_CFG0\_RST\_SRC .

## Additional Reset Details

VTM alert use-case example:

VTM sends out a warning signal before generating the Max Temp Alert.

There are 2 different threshold settings for max temperature limits.

The first one has a lower threshold which will generate an interrupt to the processor for taking action to reduce frequency, turn-off power domains, etc. This should eventually lower the temperature and avoid the Max Temp Alert.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

If the interrupt does not fix the rising temperature, then VTM will issue a Max Temp Alert. This will cause a device warm reset. The VTM Max Temp Alert will be active as long as die temperature is above the programmed threshold.

Device warm reset will default certain power domains to off mode (default at power-up). This should eventually lower the die temperature further.

Software can read the reset status register to poll on the cause of the warm reset. If it is from VTM, then it can wait for additional time before turning on the power domains.

## 6.3.5.5 MAIN ESM\_ERRORz Reset

## Reset Overview

This reset is issued when a MAIN domain processor (A53SS, SMS, or R5FSS) detects a catastrophic software error or a MAIN domain WDT timeout event occurs.

Errors in the MAIN domain cause the MAIN ESM module to trigger ESM\_ERRORz.

This is routed as internal MAIN domain warm reset when enabled by the WKUP domain CTRLMMR reset control bit (MAIN\_ESM\_ERROR\_RST\_ENz).

This is an asynchronous reset type (takes effect immediately).

## Reset MCU Domain Effect

When MCU domain is configured to operate independently, MCU domain reset isolation sequence is completed before propagating the RESETz to main domain.

MCU IOs are not affected.

When MCU domain is not configured as independent then, this reset will also warm reset MCU domain.

## Reset MAIN Domain Effect

All modules in MAIN domain are reset except for MAIN domain CTRLMMR bits which are reset only on PORz.

IOs are not affected.

The device will re-boot. During boot-up, the R5FSS (secondary boot loader) will poll the CTRLMMR reset registers and reconfigure the MCU domain/M4FSS processor accordingly.

## Note

If the device boot fails, and the MCU\_ERRORn level is still LOW, then an external safety device should issue the MCU\_PORz Reset to allow the device to recover from this error.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 6.3.5.6 MCU ESM\_ERRORz Reset

## Reset Overview

This reset is issued when the M4FSS detects a catastrophic safety error or a MCU WDT timeout occurs.

Errors in the MCU domain cause the MCU ESM module to trigger error output.

This is routed as a device warm reset when enabled by the MCU domain CTRLMMR bit (MCU\_ESM\_ERROR\_RST\_ENz).

This is an asynchronous reset type (takes effect immediately).

## MCU Domain Effect

All modules in MCU domain are reset except for MCU domain CTRLMMR bits which are reset only on PORz.

IOs are not affected.

Error is reported on MCU\_ERRORn pin.

When SAFETY\_ERROR\_RST\_n is de-asserted, the MCU domain needs to be reconfigured by the R5FSS (secondary boot loader) in the MAIN domain.

External hardware (PMIC or secondary MCU safety channel) must issue MCU\_PORz to recover from this error.

## MAIN Domain Effect

All modules in MAIN domain are reset except for reset isolated modules and MAIN domain CTRLMMR bits which are reset only on PORz.

IOs are not affected.

Device will re-boot. During boot-up, the R5FSS (secondary boot loader) will poll the CTRLMMR reset source register and configure the MCU domain/M4FSS processor accordingly.

If the device boot fails, and MCU\_ERRORn level is still LOW, then an external safety device should issue the MCU\_PORz reset to allow the device to recover from the error.

6.3.5.7 DM\_WDT\_RST\_n Reset

## Reset Overview

During Deeplseep resume sequence if the Device Manager is unable to respond due to a software bug, the WKUP domain WDT timer will issue this reset signal.

When this reset is enabled in MCU domain, it causes a whole device warm reset.

This WKUP WDT reset is enabled only when the DM\_WDT\_RST\_EN\_z bit in MCU domain CTRLMMR is '0'.

When the M4FSS is configured as a safety processor, it can block this reset from resetting the MCU domain. This is an asynchronous reset type (takes effect immediately)

## Note

This reset behavior is same as MCU\_RESETz reset signal (MCU\_RESETz HW Pin).

## MCU Domain Effect

All modules in MCU domain are reset except for MCU domain CTRLMMR bits which are reset only on MCU\_PORz.

IOs are not affected. M4FSS is reset.

<!-- image -->

When this reset is de-asserted, the MCU domain will be reconfigured by R5FSS (secondary boot loader) in the MAIN domain.

## MAIN Domain Effect

All modules in the MAIN domain are reset except for CTRLMMR bits which are reset only on PORz.

IOs are not affected.

All processor cores are reset (A53SS, SMS, and R5FSS).

When this reset is de-asserted, the device goes through full boot. The reason for this reset is captured inthe CTRLMMR reset source register.

During device boot-up, the R5FSS (secondary boot loader) will read the CTRLMMR reset status and MCU ACTIVE MAGIC WORD and reconfigure the MCU domain/M4FSS processor accordingly.

<!-- image -->

## 6.3.5.8 HHV

IOs support HHV mode during power up. HHV is active when PORz signal is driven LOW.

HHV allows IO cells to be tri-stated and is an IO feature. All IO cells have HHV which is asserted (driven) by HHV generated during PORz assertion. There are default pull values during this HHV/PORz assertion specified in the device Datasheet for each pin. All HHV logic controlling the buffer output enable and associated default internal pull for each IO will be applied.

HHV Timing Diagram demonstrates the timing sequence for the device HHV signals.

Figure 6-26. HHV Timing Diagram

<!-- image -->

## 6.3.5.9 BOOTMODE Pin Latching

This device requires several Boot Mode controls to enable device boot. The BOOTMODE inputs are not implemented on dedicated pins. They are multiplexed with other signal functions, where pins associated with the BOOTMODE inputs are defined in the Pin Attributes table. The logic state of the BOOTMODE inputs are latched on the rising edge of PORz\_OUT. Valid logic states must be maintain as long as PORz\_OUT is held low. The latched values are reflected in WKUP CTRL MMRs for read/write access.

## 6.3.5.10 Power-on-Reset Sequence

Figure 6-28 and Figure 6-29 give a high-level overview of the device power-up sequence.

<!-- image -->

[www.ti.com www.ti.com www.ti.com](https://www.ti.com/)

Figure 6-27. BOOTMODE Pin Latching

<!-- image -->

<!-- image -->

Figure 6-28. Power-up/Boot Flow Chart

<!-- image -->

<!-- image -->

VDDSHV\_3P3

VDDA\_1P8 (Analog)

VDDSHV\_1P8

VDDS\_DDR (1.1v/1.2v)

HVPORz\_1p8

(Internal to POR Module)

RC Oscillator Power-

up

✁

me

CLKOUT\_RCOSC\_12M

VDD\_CORE (0.75v)

VDDAR\_CORE (0.85v)

Supply Ramp Time

System dependent

BandGap OK

HFOSC0

(Power-up Time)

main\_hhv

mcu\_hhv

mcu\_porz

main\_porz

MAIN\_PORz\_OUT

OSC0 Start-up Time (depends on XTAL characteris

a0

cs)

Boot con

✂

g pin

latching

Boot Con

✄

g Pins Latched

Reset Value

TIFS (M4F) Internal Reset

TIFS Secure Boot ROM

Main Module Resets Released

DM R5F Public BOOT PROCESS BEGINS

(R5F Public Boot ROM)

chain\_efuse\_en[n:0]

chain\_efuse\_ready[n:2]

TIFS releases DM R5F Reset

through PSC

TIFS Secure Boot Time (RBL) - con

☎

gs PLLs, Firewalls, WDT, IPC

MAIN and MCU RESETSTATz

DM R5F Public ROM Fetches Mul

✆

binary

Code from External Boot Media

DMR5F requests TIFS to Authen

✝

cate

downloaded code

DM R5F R5F Public Boot ROM

Time

efuse chains[n:2]

scan

✞

me

Mul

✟

-Binary Code Fetch Time

PSC Init + 16SYSCLK Delay + SYSCLK align

MAIN and MCU PLLCTRL De-asserts:

por\_po\_n

Chip\_0\_rst\_po\_n

Chip\_1\_rst\_po\_n

TIFS Completes Code

Authen

✠

ca

✡

on/Decryp

☛

on

DM R5F Boot Loader (SBL) Starts

Code Execu

☞

on

MCU M4F AutoSAR Code Ready

(CAN Response Ready)

MCUSS M4F Code (AutoSAR) Ready

HSM Ready

DMR5F Fetches HSM code &amp;

TIFS Authen

✌

cates

Device Boot-up Timing Chart

MCU\_PORz

TIFS SecMgr Reset

Device Type already available when this

Reset is released.

chain\_efuse\_ready[1:0]

efuse chains[1:0] scan

✍

me

MCU\_ERRORn

TIFS Founda

✎

onal Security Firmware Ready

DM R5F Boot Loader (SBL) Ready

DDR Con

✏

gured, DM R5F/A53 Relocates to DDR

HSM Stack download and authen

✑

ca

✒

on

✓

me

TIFS Secure M4F out of Reset

DM R5F R5F out of Reset

SBL Triggers MCU BIST if

Enabled

DM R5F (SBL) Triggers MCU BIST

DM R5F Con

✔

gures EMIF, Relocated to

DDR

MCU BIST DONE

HSM Starts Code execu

✕

on

(HHV to Analog Macros using Trims is released at this

✖

me)

DM R5F Fetches A53 Code

A53 Ready

A53 Code Authen

✗

ca

✘

on

A53 Code Fetch

A53 Ready

Figure 6-29. Power-up/Boot Timing Chart

<!-- image -->

## 6.3.5.11 Low Power Mode Reset Handling

This device supports Low Power &amp; Deepsleep modes where parts of the device are switched-off through internal Power-Domain switches. To support these low power modes the device is partitioned so that only a small region is kept active (Wake-up) and the rest can be powered off through power-down switches. During deepsleep mode, several power-domains in Main domain are powered off and its PORz will be asserted.

Figure 6-30 shows the high-level overview of Power domain partitions.

<!-- image -->

www.ti.com www.ti.com Figure 6-32 depicts a high-level deep-sleep sequence. For more details please refer to Low Power Management Chapter.

<!-- image -->

<!-- image -->

Figure 6-30. Power Domain Partitions

<!-- image -->

<!-- image -->

Figure 6-31. High-level Power Domain Partitions

<!-- image -->

<!-- image -->

## SMS-DM/WAKE-UP Handshaking during Deep-sleep Resume Sequence

Figure 6-32. Deepsleep Reset Handling

<!-- image -->

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 6.4 Clocking

This chapter describes the clock architecture of the device.

## 6.4.1 Overview

To satisfy the various subsystems requirements, the device features multiple clock sources and clock generators:

- External Crystal Driver
- Internal Oscillator
- Phase-Locked Loop circuits (PLLs)
- Dividers

Figure 6-33 shows the device top-level clock diagram. The clocking is divided into two clocking domains - MCU and MAIN.

## AM62x HIGH LEVEL CLOCK PARTITION

Figure 6-33. Top-Level Clock Diagram

<!-- image -->

## 6.4.2 Clock Inputs

## 6.4.2.1 Overview

Various external clock inputs are needed to drive the device. Summary of these input clock signals is as follows:

- High frequency oscillators
- -MCU\_OSC0\_XO/MCU\_OSC0\_XI - external main crystal interface pins of the internal oscillator which sources a reference clock. Provides reference clock to PLLs within MCU and MAIN domain.
- Low frequency oscillators
- -LSOSC0\_IN/LFOSC0\_OUT - external 32.768KHz crystal interface pins of the internal oscillator which sources a reference clock. Provides reference clock to RTC and Timers within MCU and MAIN domain.
- General purpose clock inputs
- -MCU\_EXT\_REFCLK0 - optional external system clock input (MCU domain).
- -EXT\_REFCLK1- optional external system clock input (MAIN domain).
- External CPTS reference clock inputs
- -CP\_GEMAC\_CPTS0\_RFT\_CLK - CPTS reference clock input for CPSW and Timers in MAIN.
- External audio reference clock inputs/outputs
- -AUDIO\_EXT\_REFCLK[1:0] - optional McASP high-frequency input clocks when configured to operate as an input.

## Note

Other clock inputs that are routed directly to the subsystems are described in the respective subsystem chapters.

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 6.4.3 Clock Outputs

The device provides several system clock outputs. Summary of these output clock signals is as follows:

- MCU\_SYSCLKOUT0
- MCU\_OBSCLK0
- SYSCLKOUT0
- OBSCLK0
- WKUP\_CLKOUT0
- CLKOUT0
- AUDIO\_EXT\_REFCLK[1:0]

Other clock outputs, that are routed directly from subsystems to device pins, are described in the respective module chapter.

Observation clock pins - MCU\_OBSCLK0 and OBSCLK0 serve the following purposes:

- During testing, PLLs on the device are configured to output all operating frequencies desired by each module to characterize PLL performance.
- System debug: during debug, clocks from various PLLs can be inspected for possible clues. Example clock glitches, lock loss etc.

## Note

Maximum frequency supported on both MCU\_OBSCLK0 and OBSCLK0 pins is 200 MHz. Hence the divider at the output of each OBSCLK mux must be programmed to meet this limitation.

Unlike the OBSCLK pins which can select several different clocks for output, system clock pins (MCU\_SYSCLKOUT0 and SYSCLKOUT0) are hardwired to dedicated clock resources (see Section 6.4.3.2)

## 6.4.3.1 Observation Clock Pins

## 6.4.3.1.1 MCU\_OBSCLK0 Pin

MCU\_OBSCLK0 output is controlled by MCU\_CTRL\_MMR\_CFG0\_MCU\_OBSCLK\_CTRL register in the MCU\_CTRL\_MMR0 module; for more information about control registers, refer to Control Module (CTRL\_MMR) . Two muxes are connected in series - MCU\_OBSCLK0\_MUX0 and MCU\_OBSCLK0\_MUX1, see Figure 6-34.

Figure 6-34. MCU\_OBSCLK Muxes Diagram

<!-- image -->

How to select the output of MCU\_OBSCLK0\_MUX1 is described in Table 6-31.

Table 6-31. MCU\_OBSCLK0\_MUX1 Output Clock Selection

| MCU_CTRL_MMR_CFG0_MCU_OBSCLK_CTRL (2) [3-0] CLK_SEL   | MCU_OBSCLK0_MUX1 Output Clock Selection (1)   |
|-------------------------------------------------------|-----------------------------------------------|
| 0x0                                                   | CLK_12M_RC                                    |
| 0x1                                                   | 0 (GND) (3)                                   |
| 0x2                                                   | MCU_PLL0_HSDIV0_CLKOUT                        |

<!-- image -->

## Table 6-31. MCU\_OBSCLK0\_MUX1 Output Clock Selection (continued)

| MCU_CTRL_MMR_CFG0_MCU_OBSCLK_CTRL (2) [3-0] CLK_SEL   | MCU_OBSCLK0_MUX1 Output Clock Selection (1)   |
|-------------------------------------------------------|-----------------------------------------------|
| 0x3                                                   | MCU_PLL0_HSDIV4_CLKOUT                        |
| 0x4                                                   | MCU_PLLCTRL0_PLL_CTRL_OBSCLK_CLK              |
| 0x5                                                   | CLK_32K_RC                                    |
| 0x6                                                   | HFOSC0_CLKOUT                                 |
| 0x7                                                   | HFOSC0_CLKOUT_32K                             |
| 0x8                                                   | MCU_SYSCLK0                                   |
| 0x9                                                   | DEVICE_CLKOUT_32K                             |
| 0xA-0xF                                               | RESERVED (3)                                  |

- (1) Software-controlled 4-bit divider is used to obtain the divided versions of the clocks passed to MCU\_OBSCLK1 mux
- (2) For more information about control registers, refer to Control Module (CTRL\_MMR) .
- (3) GND - ground

The value of the software-controlled 4-bit divider is determined by the MCU\_CTRL\_MMR\_CFG0\_MCU\_OBSCLK\_CTRL[11-8] CLK \_DIV field; for more information about control registers, see Control Module (CTRL\_MMR) .

## Note

MCU\_OBSCLK1\_MUX0 is provided as a low jitter output for HFOSC0\_CLK. In this configuration, MCU\_CTRL\_MMR\_CFG0\_MCU\_OBSCLK\_CTRL[3-0] should be configured as 0x1 (1, selecting a logical low signal) and MCU\_CTRL\_MMR\_CFG0\_MCU\_OBSCLK\_CTRL[24] should be configured as 0x1.

## 6.4.3.1.2 OBSCLK0 Pin

The OBSCLK0 output pin is controlled by MAIN\_CTRL\_MMR\_CFG0\_OBSCLK0\_CTRL register in the CTRL\_MMR0 module; for more information about control registers, refer to Control Module (CTRL\_MMR) . Figure 6-35 shows a block diagram of internal OBSCLK0 mux connections.

Figure 6-35. OBSCLK0 Muxes Diagram

<!-- image -->

Table 6-32. OBSCLK0 Clock Selection

| MAIN_CTRL_MMR_CFG0_OBSCLK0_CTRL (2) [4-0] CLK_SEL   | OBSCLK0 Selection (1)        |
|-----------------------------------------------------|------------------------------|
| 0x0                                                 | MAIN_PLL0_HSDIV0_CLKOUT      |
| 0x1                                                 | MAIN_PLL1_HSDIV0_CLKOUT      |
| 0x2                                                 | MAIN_PLL2_HSDIV0_CLKOUT      |
| 0x3                                                 | MAIN_PLL8_HSDIV0_CLKOUT      |
| 0x4                                                 | MAIN_PLL12_HSDIV0_CLKOUT     |
| 0x5                                                 | CLK_12M_RC                   |
| 0x6                                                 | HFOSC0_CLKOUT_32K            |
| 0x7                                                 | PLLCTRL0_PLL_CTRL_OBSCLK_CLK |
| 0x8                                                 | HFOSC0_CLKOUT                |
| 0x9                                                 | CLK_32K_RC                   |
| 0xA                                                 | CPSW0_CPTS_GENF0             |
| 0xB                                                 | CPSW0_CPTS_GENF1             |
| 0xC                                                 | MCU_PLL0_HSDIV0_CLKOUT       |

<!-- image -->

[www.ti.com](https://www.ti.com/)

| MAIN_CTRL_MMR_CFG0_OBSCLK0_CTRL (2) [4-0] CLK_SEL   | OBSCLK0 Selection (1)    |
|-----------------------------------------------------|--------------------------|
| 0xD                                                 | MAIN_PLL15_HSDIV0_CLKOUT |
| 0xE                                                 | MAIN_PLL16_HSDIV0_CLKOUT |
| 0xF                                                 | MAIN_PLL17_HSDIV0_CLKOUT |
| 0x10                                                | MAIN_SYSCLK0             |
| 0x11                                                | DEVICE_CLKOUT_32K        |
| 0x12-0xFF                                           | RESERVED (3)             |

## Table 6-32. OBSCLK0 Clock Selection (continued)

(1) Software-controlled 8-bit divider is used to obtain the divided versions of the clocks passed to output pins

- (2) For more information about control registers, refer to Control Module (CTRL\_MMR) .

(3) GND - ground

The value of the software-controlled 8-bit divider is determined by register

MAIN\_CTRL\_MMR\_CFG0\_OBSCLK0\_CTRL[15-8] CLK\_DIV; for more information about control registers, refer to Control Module (CTRL\_MMR) .

## 6.4.3.1.3 AUDIO\_EXT\_REFCLK

AUDIO\_EXT\_REFCLK gives an option of sourcing one of six McASP high-frequency audio reference clocks, MAIN\_PLL1\_HSDIV6\_CLKOUT, or MAIN\_PLL2\_HSDIV8\_CLKOUT when configured to operate as an output.

## 6.4.3.2 System Clock Pins

## 6.4.3.2.1 MCU\_SYSCLKOUT0

MCU\_SYSCLK0 is divided by 4 and then send out of the device as a LVCMOS clock signal (MCU\_SYSCLKOUT0). This signal can be used to test if the specific device clock is functioning or not.

## Note

MCU\_SYSCLKOUT0 cannot be used as a clock source for external devices on the board.

## 6.4.3.2.2 SYSCLKOUT0

SYSCLK0 is divided by 4 and then send out of the device as a LVCMOS clock signal (SYSCLKOUT0). This signal can be used to test if the specific device clock is functioning or not.

## Note

SYSCLKOUT0 cannot be used as a clock source for external devices on the board.

## 6.4.3.2.3 WKUP\_CLKOUT0

The WKUP\_CLKOUT0 output pin is controlled by the WKUP\_CTRL\_MMR\_CFG0\_CLKOUT\_CTRL register in the WKUP\_CTRL\_MMR0 module; for more information about control registers, refer Control Module (CTRL\_MMR). Figure 6-36 shows a block diagram of internal WKUP\_CLKOUT0 mux connections.

Figure 6-36. WKUP\_CLKOUT0 Mux Diagram

<!-- image -->

Table 6-33. WKUP\_CLKOUT0\_MUX Output Clock Selection

| WKUP_CTRL_MMR_CFG0_CLKOUT_CTRL (1) [2-0] WKUP_CLKOUT_SEL   | WKUP_CLKOUT0_MUX Output Clock Selection   |
|------------------------------------------------------------|-------------------------------------------|
| 0x0                                                        | HFOSC0_CLK                                |
| 0x1                                                        | LFOSC0_CLKOUT                             |
| 0x2                                                        | MAIN_PLL0_HSDIV2_CLKOUT                   |

<!-- image -->

## Table 6-33. WKUP\_CLKOUT0\_MUX Output Clock Selection (continued)

| WKUP_CTRL_MMR_CFG0_CLKOUT_CTRL (1) [2-0] WKUP_CLKOUT_SEL   | WKUP_CLKOUT0_MUX Output Clock Selection   |
|------------------------------------------------------------|-------------------------------------------|
| 0x3                                                        | MAIN_PLL1_HSDIV2_CLKOUT                   |
| 0x4                                                        | MAIN_PLL2_HSDIV9_CLKOUT                   |
| 0x5                                                        | DEVICE_CLKOUT_32K                         |
| 0x6                                                        | CLK_12M_RC                                |
| 0x7                                                        | HFOSC0_CLKOUT                             |

- (1) For more information about control registers, refer Control Module (CTRL\_MMR).

## 6.4.4 Device Oscillators

The device has the possibility to source clocks of an external high-frequency oscillator - HFOSC0 and external 32.768KHz oscillator - LFOSC0. The device has also one internal RC oscillator - CLK\_12M\_RC.

## 6.4.4.1 Device Oscillators Integration

## 6.4.4.1.1 High-Frequency Oscillator with External Crystal

By default, HFOSC0 is enabled after PORz. It supports a bypass mode. In this mode, an external clock can be driven on the XI Pin.

Figure 6-37. HFOSC0 Integration Diagram

<!-- image -->

## 6.4.4.1.2 Low-Frequency Oscillator with External Crystal

By default, LFOSC0 is disabled after PORz. It supports a bypass mode. In this mode, an external clock can be driven on the XI Pin.

Figure 6-38. LFOSC0 Integration Diagram

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 6.4.4.1.3 Internal RC Oscillator

CLK\_12M\_RC in always oscillate mode.

The 12.5-MHz RC clock output (CLK\_12M\_RC) is used by the on-chip Reset Glue logic, Power Reset Generator (PRG) circuits, HFOSC0 Loss Circuits, Dual Clock Comparator (DCC) and Timer Modules.

## Note

An output clock of CLK\_12M\_RC is further divided down to generate a 32-kHz clock (CLK\_32K\_RC). This clock is used by SMS and Timer Modules.

The actual value of the derived CLK\_32K\_RC will vary with PVT variations.

## 6.4.4.2 Oscillator Clock Loss Detection

The device supports HFOSC0 clock loss circuitry to detect when HFOSC0\_CLK stops toggling. Dedicated hardware logic monitors HFOSC0 clock using CLK\_12M\_RC clock. When HFOSC0\_CLK stops toggling for 9 CLK\_12M\_RC clock periods, a HFOSC0 clock stop loss condition is detected. If CTRLMMR\_MCU\_PLL\_CLKSEL[8] CLKLOSS\_SWTCH\_EN is set , the reference clock is switched from HFOSC0\_CLKOUT to CLK\_12M\_RC to allow the device to operate with a slower clock. The HFOSC0\_CLK clock loss condition is reported as an error to MCU\_ESM0 regardless of the value of MCU\_CTRL\_MMR\_CFG0\_MCU\_PLL\_CLKSEL[8] CLKLOSS\_SWTCH\_EN. Integration diagram of HFOSC0 clock loss detection is presented in Figure 6-39.

Figure 6-39. HFOSC0 Clock Loss Detection Integration Diagram

<!-- image -->

MCU\_ESM0 can optionally generate an interrupt to MCU\_M4FSS0 and DM\_R5FSS0 so they can save some critical contents such as error logging to scratch pad memory or external flash. ESM must also be configured to report this error on the MCU\_ERRORn pin.

HFOSC0 clock loss is a catastrophic failure since this clock is the most critical system clock. During the clock loss condition an external system intervention is required.

The clock loss mux is not a glitch free mux. The mux control is synchronized to the CLK\_12M\_RC clock. Since HFOSC0\_CLK has stopped switching the mux should transition to RC Clock without producing glitches.

clocking-011

<!-- image -->

During clock-loss condition, the device reports the error to the external device through MCU\_ERRORn pin - the pin is driven Low. The recovery mechanism is up to the external system (such as a PMIC to take action). For example, it can try a full system power cycle to see if the system recovers. If the system does not recover then, it has to take some other action such as to check system clocks, external crystal or supply rails.

Device PLLs will lose lock when clock loss is detected. During this time 12.5-MHz RC clock is output through the bypass muxes. The PLL will relock to a new frequency based on 12.5 MHz RC clock.

In an event of clock glitch which may potentially hang the device, then the SMS watchdog timer will expire and will generate an internal reset for the whole device.

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 6.4.5 PLLs

Phase-Locked Loop circuits (PLLs) in the device are clock generator PLLs, which multiply the lower-frequency reference clock up to the operating frequency of the respective subsystem(s).

## WARNING

PLL register descriptions are provided for debug purposes only. These registers should not be manipulated directly from software. PLL programming and configuration should only be performed using the appropriate APIs provided by TISCI services in TI's Processor Software Development Kits (SDKs). TISCI: Power Management (PM)

## 6.4.5.1 MCU Domain PLL Overview

MCU\_PLL0 (MCU PLL) with MCU\_PLLCTRL0 are present in the device in MCU domain. An overview is shown on Figure 6-40. For more specific information about PLLs see Section 6.4.5.5, PLLs Device-Specific Information .

<!-- image -->

Figure 6-40. MCU Domain PLLs Integration

<!-- image -->

## 6.4.5.2 MAIN Domain PLLs Overview

The following are the PLLs in the device in MAIN domain:

- PLL0 (MAIN PLL) with PLLCTRL0
- PLL1 (PER0 PLL)
- PLL2 (PER1 PLL)
- PLL8 (ARM0 PLL)
- PLL12 (DDR PLL)
- PLL15 (SMS PLL)
- PLL16 (DSS0 PLL)

clocking-006

<!-- image -->

[www.ti.com](https://www.ti.com/)

## · PLL17 (DSS1 PLL)

Overview of the device PLLs with their reference clock options in MAIN domain is shown on Figure 6-41. For more specific information about PLLs see Section 6.4.5.5, PLLs Device-Specific Information .

Note

The external muxes of choosing the reference clocks are glitch-free muxes.

<!-- image -->

Figure 6-41. MAIN Domain PLLs Integration

<!-- image -->

clocking-007

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 6.4.5.3 PLL Reference Clocks

## 6.4.5.3.1 PLLs in MCU Domain

The reference clock MCU\_PLL0\_REF\_CLK for the PLL in MCU domain is chosen between the internal highfrequency (HF) oscillator with external crystal (HFOSC0) and 12.5-MHz free-running RC oscillator. The selection is made through MCU\_CTRL\_MMR\_CFG0\_MCU\_PLL\_CLKSEL[8] CLKLOSS\_SWTCH\_EN, see Table 6-34.

Table 6-34. PLL MCU Domain Reference Clock Selection - HFOSC0\_CLKOUT Selection

| MCU_CTRL_MMR_CFG0_MCU_PLL_CLKSEL (1) [8] CLKLOSS_SWTCH_EN   | MCU_PLL0_REF_CLK                                                                 |
|-------------------------------------------------------------|----------------------------------------------------------------------------------|
| 0 (default)                                                 | HFOSC0_CLK                                                                       |
| 1                                                           | CLK_12M_RC if clock loss is detected or HFOSC0_CLK if clock loss is not detected |

## 6.4.5.3.2 PLLs in MAIN Domain

Each PLL in MAIN domain has a dedicated register ( MAIN\_CTRL\_MMR\_CFG0\_MAIN\_PLLn\_CLKSEL , n = 0 to 2, 8, 12,15, 16, 17) in CTRL\_MMR0 that contains associated control bits.

## 6.4.5.4 Generic PLL Overview

To generate high-frequency clocks, the device supports multiple on-chip PLLs controlled directly by the Top-level Clocking. Their type is Fractional PLL with Calibration (PLLTS16FFCLAFRACF2).

## Note

This chapter discusses only the PLLs that are directly controlled by the Top-level Clocking. The other PLLs embedded in and managed by other subsystems are described in their respective subsystems.

## 6.4.5.4.1 PLLs Output Clocks Parameters

Figure 6-42 shows the functional architecture of a generic PLL for PLLTS16FFCLAFRACF2 type.

<!-- image -->

Figure 6-42. Generic PLL Functional Diagram for PLLTS16FFCLAFRACF2 Type

<!-- image -->

## 6.4.5.4.1.1 PLLs Input Clocks

As shown in Figure 6-42 the reference clock (FREF) input is used to generate the synthesized clock, but can also be used as the bypass clock for some outputs of the PLL whenever the PLL enters bypass mode. It is mandatory for the PLL clock synthesis.

## 6.4.5.4.1.2 PLL Output Clocks

## 6.4.5.4.1.2.1 PLLTS16FFCLAFRACF2 Type Output Clocks

Table 6-35 describes the output clocks of PLLTS16FFCLAFRACF2.

## Table 6-35. PLLTS16FFCLAFRACF2 Output Clocks

| Output      | Description                                 | Frequency                                 |
|-------------|---------------------------------------------|-------------------------------------------|
| FOUTP       | Positive phase VCO output (no post divider) | (FREF / REF_DIV) * (FB_DIV + FB_DIV_FRAC) |
| FOUTN       | Negative phase VCO output (no post divider) | (FREF / REF_DIV) * (FB_DIV + FB_DIV_FRAC) |
| FOUTPOSTDIV | VCO-divided clock output.                   | FOUTP / (POST_DIV1*POST_DIV2)             |
| CLKSSCG     | Clock to SSMOD                              | (FREF / REF_DIV)                          |

## Where:

- REF\_DIV is the software-configured division ratio binary value.
- FB\_DIV is the software-configured division ratio binary value.
- FB\_DIV\_FRAC is the software-configured fractional division.
- POST\_DIV1 is the software-configured division ratio binary value.
- POST\_DIV2 is the software-configured division ratio binary value.

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Note

POST\_DIV1 and POST\_DIV2 valid values are from 1 to 7. To ensure correct operation, POST\_DIV1 must always be programmed to a value equal to or greater than POST\_DIV2.

## Note

For device-specific information about clock output parameters and synthesized clocks, see Table 6-40 and Table 6-41.

## 6.4.5.4.1.2.2 PLL Lock

PLL module outputs a lock status signal to indicate that the PLL has achieved frequency lock. When the PLL detects no cycle slips between the feedback clock (FFB) and reference clock FPFD (FREF/ REF\_DIV[5-0]) for 128 consecutive cycles, it asserts the lock signal high. When the PLL detects any cycle slip, lock signal will go low and stays low until it detects no cycle slip for 128 consecutive cycles. This lock signal is captured in &lt;PLL\_name&gt;\_STAT[0] LOCK bit. Software can read this bit to determine if the PLL has achieved frequency lock before selecting the PLL clock through external bypass mux.

When PLL losses lock, there is a hardware mechanism to automatically bypass the PLL clock to the reference clock (FREF) using the external glitch free mux. BYP\_ON\_LOCKLOSS bit in &lt;PLL\_name&gt;\_CTRL register enables this automatic bypass mode on PLL lock loss. When the PLL re-locks, the glitch free mux switches to PLL clock out.

The PLL Lock signal is also routed to ESM module for error reporting. ESM can be configured to generate interrupts to MCU\_M4FSS0 and R5FSS0/1 and assert Low on MCU\_ERRORn pin on PLL Lock loss for further action.

## 6.4.5.4.1.2.3 HSDIVIDER

A PLL may contain up to 10 HSDIVIDER modules to produce more clocks with divided ratio based on the PLL synthesized clock frequency. HSDIVIDER provides only one output. The HSDIVIDER output clock frequency is given by the equations in Table 6-36.

Table 6-36. HSDIV\_CLKOUT Frequency With PLL State

| Equation                           | PLL Mode                     |
|------------------------------------|------------------------------|
| HSDIV_CLKOUT = FOUTP / (HSDIV + 1) | Locked                       |
| HSDIV_CLKOUT = FREF                | Before lock or during relock |

## Where:

- FOUTP is the PLL lock frequency.
- HSDIV is the software-configured division ratio binary value.

Figure 6-43 describes the connection between a HSDIV and a specific type of PLL. Signals related only to this connections are shown in both figures.

(1) i = 0 to 4; j = 5 to 9

## 6.4.5.4.1.2.4 ICG Module

ICG module ensures that when a particular HSDIV is not enabled the HSDIV clock output is gated off. This is a hardware module with no software control.

## 6.4.5.4.1.2.5 PLL Power Down

PLLTS16FFCLAFRACF2 is disabled with MCU\_PLL\_MMR\_CFG\_PLL0\_CTRL[15] PLL\_EN or MAIN\_PLL\_MMR\_CFG\_PLLn\_CTRL[15] PLL\_EN.

## 6.4.5.4.1.2.6 PLL Calibration

PLLTS16FFCLAFRACF2 has calibration feature. The calibration settings are done via &lt;PLL\_Name&gt;\_CAL\_CTRL register. The calibration status can be monitored by reading www.ti.com www.ti.com

<!-- image -->

Figure 6-43. PLLTS16FFCLAFRACF2 and HSDIV Connection

<!-- image -->

<!-- image -->

&lt;PLL\_Name&gt;\_CAL\_STAT register. For more information about device-specific information about calibration feature, see Table 6-42.

## 6.4.5.4.2 PLL Spread Spectrum Modulation Module

Spread Spectrum Modulation (SSMOD) modules on the device reduces Electro Magnetic Interference (EMI). It is a fully-digital circuit, used to modulate the frequency of the selected fractional PLLs. Programming options include selection of center spread or down spread, modulation depth, and modulation shape. The default modulation profile is triangular.

See Spread Spectrum PLLs for a list of PLLs that support Spread Spectrum.

SSMOD in the PLL is performed by changing the feedback divider (FRAC and FB\_DIV) in a triangular pattern. This varies the frequency of the output clock in a triangular pattern. The frequency of this pattern is the modulation frequency (fm). It is programmed as a ratio of the CLKIN/4.

Figure 6-44 shows a diagram of the spreading generation block.

<!-- image -->

Figure 6-44. Spreading Generation Block Diagram

## Note

Δf is the deviation from the center frequency. The total spreading deviation is equal to twice Δf. The peak (ΔM) or the amplitude of the triangular/square pattern as a percent of M would be equal to the percent of the frequency spread (Δf), ΔM/M = Δf/f c .

f c is the original output clock frequency.

f m is the spreading frequency.

This additional block generates the required waveform used to reduce EMI. This waveform is then modulated with the initial signal to add some controlled deviation to the clock signal frequency, which spreads the energy of the clock and its harmonics into a band of frequencies, and then reduces EMI. SSMOD\_DOWNSPREAD can control the position of the generated signal. It is controlled by the &lt;PLL\_name&gt;\_CTRL[4] DOWNSPREAD\_EN

<!-- image -->

bit of the corresponding registers. If the DOWNSPREAD\_EN bit is set to 1, the frequency spread on the lower side is twice the programmed value. The frequency spread on the higher side is 0.

The value of SSMOD\_FREQ controls the rate of the generated signal. It can be programmed as a ratio of the reference clock: f ref  / 4. The value that must be programmed is calculated as follows:

ModFreqDivider = fref / (4 × f m), where f m &lt; f ref / 70, f ref = f inp / (1+N), and f inp is the input clock for the PLL.

## 6.4.5.4.2.1 Definition of SSMOD

The aim of the SSMOD is to add a variation to the frequency of an original clock, which spreads the generated interference over a larger band of frequencies.

In theory, SSMOD means that the clock signal is varied around the desired frequency. For example, for a 1 GHz clock, the frequency might be 999.5 MHz at one time and 1.0005 GHz at another. Doing this constantly causes the power of the tone to be spread out more over a broader band of tight frequencies (centered at the desired tone). To realize this constant variation on the original signal, a modulation with an additional signal (called spreading waveform) is realized.

Creating an SSMOD by spreading the initial clock frequency is done by defining the following parameters:

- The spreading frequency (deviation), which is the ratio of the range of spreading frequency over the original clock frequency.

## 6.4.5.4.2.2 SSMOD Configuration

Table 6-37 describes the PLL SSMOD control bitfields. Figure 6-45 describes the connection between a SSMOD and a PLL.

Table 6-37. SSMOD related bitfields

| Parameter                  | Register                                                                                                       | Description                                                                                                                                                                    |
|----------------------------|----------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SSMOD enable control       | <PLL_name>n_SS_CTRL[31] (1) BYPASS_EN (For example, MCU_PLL0 - MCU_PLL0_SS_CTRL[31] BYPASS_EN)                 | Enable/disable the PLL SSMOD feature.                                                                                                                                          |
| Wave table maximum address | <PLL_name>n_SS_CTRL[25-18] (1) WV_TBL_MAXADDR (For example, MCU_PLL0 - MCU_PLL0_SS_CTRL[25-18] WV_TBL_MAXADDR) | Wave table maximum address. Indicates the maximum number of address bits used to access the externalwave table. These bits are not used if <PLL_name>n_SS_CTRL[0] WAVE_SEL = 0 |
| Type of spread             | <PLL_name>n_SS_CTRL[4] (1) DOWNSPREAD_EN (For example, MCU_PLL0 - MCU_PLL0_SS_CTRL[4] DOWNSPREAD_EN)           | Selects center spread or down spread clock variance                                                                                                                            |
| Wave table selection       | <PLL_name>n_SS_CTRL[0] (1) WAVE_SEL (For example, MCU_PLL0 - MCU_PLL0_SS_CTRL[0] WAVE_SEL)                     | Wave pattern select External wave table should only be selected                                                                                                                |
| Modulation dvider          | <PLL_name>n_SS_SPREAD[19-16] (1) MOD_DIV (For example, MCU_PLL0 - MCU_PLL0_SS_SPREAD[19-16] MOD_DIV)           | Input clock divider. This divider sets the modulation frequency.                                                                                                               |
| Spread Depth               | <PLL_name>n_SS_SPREAD[4-0] (1) SPREAD (For example, MCU_PLL0 - MCU_PLL0_SS_SPREAD[4-0] SPREAD)                 | Sets the spread modulation depth.                                                                                                                                              |

<!-- image -->

[www.ti.com](https://www.ti.com/)

Figure 6-45. PLL and SSMOD Connection

<!-- image -->

## 6.4.5.5 PLLs Device-Specific Information

Table 6-38 lists the basic information of the MCU PLL.

Table 6-38. Basic Information of MCU\_PLL0

| PLL name   | Type               | SSMOD Available                                                          | HSDIV Available                        | Input clock   | Comments                |
|------------|--------------------|--------------------------------------------------------------------------|----------------------------------------|---------------|-------------------------|
| MCU_PLL0   | PLLTS16FFCLAFRACF2 | Yes, see Table 6-37 for more information on SSMOD related bitfields/bits | HSDIV0, HSDIV1, HSDIV2, HSDIV3, HSDIV4 | HFOSC0_CLKOUT | See (1) , (2) , and (3) |

Table 6-39 lists the basic information of each of the MAIN PLLs.

Table 6-39. Basic Information of MAIN Domain PLLs

| PLL name   | Type               | SSMOD Available                                                          | HSDIV Available                                                                | Input clock        | Comments                |
|------------|--------------------|--------------------------------------------------------------------------|--------------------------------------------------------------------------------|--------------------|-------------------------|
| PLL0       | PLLTS16FFCLAFRACF2 | Yes, see Table 6-37 for more information on SSMOD related bitfields/bits | HSDIV0, HSDIV1, HSDIV2, HSDIV3, HSDIV4, HSDIV5, HSDIV6, HSDIV7, HSDIV8, HSDIV9 | MAIN_PLL0_REF_CLK  | See (1) , (2) , and (3) |
| PLL1       | PLLTS16FFCLAFRACF2 | Yes, see Table 6-37 for more information on SSMOD related bitfields/bits | HSDIV0, HSDIV1, HSDIV2, HSDIV3, HSDIV4, HSDIV5, HSDIV6                         | MAIN_PLL1_REF_CLK  | See (1) , (2) , and (3) |
| PLL2       | PLLTS16FFCLAFRACF2 | Yes, see Table 6-37 for more information on SSMOD related bitfields/bits | HSDIV0, HSDIV1, HSDIV2, HSDIV3, HSDIV4, HSDIV5, HSDIV6, HSDIV7, HSDIV8, HSDIV9 | MAIN_PLL2_REF_CLK  | See (1) , (2) , and (3) |
| PLL8       | PLLTS16FFCLAFRACF2 | Yes, see Table 6-37 for more information on SSMOD related bitfields/bits | HSDIV0                                                                         | MAIN_PLL8_REF_CLK  | See (1) , (2) , and (3) |
| PLL12      | PLLTS16FFCLAFRACF2 | Yes, see Table 6-37 for more information on SSMOD related bitfields/bits | HSDIV0                                                                         | MAIN_PLL12_REF_CLK | See (1) , (2) , and (3) |
| PLL15      | PLLTS16FFCLAFRACF2 | Yes, see Table 6-37 for more information on SSMOD related bitfields/bits | HSDIV0, HSDIV1                                                                 | MAIN_PLL15_REF_CLK | See (1) , (2) , and (3) |
| PLL16      | PLLTS16FFCLAFRACF2 | Yes, see Table 6-37 for more information on SSMOD related bitfields/bits | HSDIV0                                                                         | MAIN_PLL16_REF_CLK | See (1) , (2) , and (3) |
| PLL17      | PLLTS16FFCLAFRACF2 | Yes, see Table 6-37 for more information on SSMOD related bitfields/bits | HSDIV0                                                                         | MAIN_PLL17_REF_CLK | See (1) , (2) , and (3) |

<!-- image -->

<!-- image -->

## 6.4.5.5.1 SSMOD Related Bitfields Table

Table 6-37 lists SSMOD related bitfields for all types of PLLs.

## 6.4.5.5.2 Clock Synthesis Inputs to the PLLs

Table 6-40 lists the clock synthesis parameters for PLLTS16FFCLAFRACF2 type.

Table 6-40. Clock synthesis Parameters for PLLTS16FFCLAFRACF2 Type

| Parameter Name   | Register                                                                                                |
|------------------|---------------------------------------------------------------------------------------------------------|
| FB_DIV           | <PLL_name>_FREQ_CTRL0[11-0] FB_DIV_INT (For example, MCU_PLL0 - MCU_PLL0_FREQ_CTRL0[11-0] FB_DIV_INT)   |
| FB_DIV_FRAC      | <PLL_name>_FREQ_CTRL1[23-0] FB_DIV_FRAC (For example, MCU_PLL0 - MCU_PLL0_FREQ_CTRL1[23-0] FB_DIV_FRAC) |
| POST_DIV2        | <PLL_name>_DIV_CTRL[26-24] POST_DIV2 (For example, MCU_PLL0 - MCU_PLL0_DIV_CTRL[26-24] POST_DIV2)       |
| POST_DIV1        | <PLL_name>_DIV_CTRL[18-16] POST_DIV1 (For example, MCU_PLL0 - MCU_PLL0_DIV_CTRL[18-16] POST_DIV1)       |
| REF_DIV          | <PLL_name>_DIV_CTRL[5-0] REF_DIV (For example, MCU_PLL0 - MCU_PLL0_DIV_CTRL[5-0] REF_DIV)               |

## Note

For PLLTS16FFCLAFRACF2 type - POST\_DIV1 and POST\_DIV2 values are from 1 to 7. To ensure correct operation, POST\_DIV1 must always be programmed to a value equal to or greater that POST\_DIV2.

## 6.4.5.5.3 Clock Output Parameter

Table 6-41 lists the control/status bit fields for output clocks.

Table 6-41. Clock Output Parameter for PLLTS16FFCLAFRACF2 Type

| Clock Output/Divider                            | Parameter Name   | Control/Status Bit Field                                                                                                                 |
|-------------------------------------------------|------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| <PLL_name>_CLKOUT, <PLL_name>_HSDIVj_CLKOUT (1) | Control          | <PLL_name>_CTRL[31] BYPASS_EN (For example, MCU_PLL0 - MCU_PLL0_CTRL[31] BYPASS_EN)                                                      |
| <PLL_name>_HSDIVj_CLKOUT (1)                    | Control          | <PLL_name>_HSDIV_CTRLj[15] CLKOUT_EN (For example, MCU_PLL0 - MCU_PLL0_HSDIV_CTRL0[15] CLKOUT_EN and MCU_PLL0_HSDIV_CTRL1[15] CLKOUT_EN) |
| <PLL_name>_HSDIVj_CLKOUT (1)                    | Divider control  | <PLL_name>_HSDIV_CTRLj[6-0] HSDIV (For example, MCU_PLL0 - MCU_PLL0_HSDIV_CTRL0[6-0] HSDIV and MCU_PLL0_HSDIV_CTRL1[6-0] HSDIV)          |
| PLL bypass mux                                  | Control          | <PLL_name>_CTRL[16] BYP_ON_LOCKLOSS (For example, MCU_PLL0 - MCU_PLL0_CTRL[16] BYP_ON_LOCKLOSS)                                          |
| Enable 4-phase clock generator                  | Control          | <PLL_name>_CTRL[5] CLK_4PH_EN (ignored if <PLL_name>_CTRL[4] CLK_POSTDIV_EN = 0) (For example, MCU_PLL0 - MCU_PLL0_CTRL[5] CLK_4PH_EN)   |
| Post divide CLK enable                          | Control          | <PLL_name>_CTRL[4] CLK_POSTDIV_EN (For example, MCU_PLL0 - MCU_PLL0_CTRL[4] CLK_POSTDIV_EN)                                              |
| Delta-Sigma modulator enable                    | Control          | <PLL_name>_CTRL[1] DSM_EN (For example, MCU_PLL0 - MCU_PLL0_CTRL[1] DSM_EN)                                                              |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 6-41. Clock Output Parameter for PLLTS16FFCLAFRACF2 Type (continued)

| Clock Output/Divider                  | Parameter Name   | Control/Status Bit Field                                                    |
|---------------------------------------|------------------|-----------------------------------------------------------------------------|
| Enable fractional noise canceling DAC | Control          | <PLL_name>_CTRL[0] DAC_EN (For example, MCU_PLL0 - MCU_PLL0_CTRL[0] DAC_EN) |

## 6.4.5.5.4 Calibration Related Bitfields

Table 6-42 lists the calibration related bitfields/bits.

## Table 6-42. Recalibration Feature Parameters

| Recalibration feture                                 | Parameter Name   | Control/Status Bit Field                                                                |
|------------------------------------------------------|------------------|-----------------------------------------------------------------------------------------|
| Calibration enable to actively adjust for input skew | Control          | <PLL_name>_CAL_CTRL[31] CAL_EN (For example, PLL12 - PLL12_CAL_CTRL[31] CAL_EN)         |
| Fast calibration enabled                             | Control          | <PLL_name>_CAL_CTRL[20] FAST_CAL (For example, PLL12 - PLL12_CAL_CTRL[20] FAST_CAL)     |
| Calibration loop programmable counter                | Control          | <PLL_name>_CAL_CTRL[18-16] CAL_CNT (For example, PLL12 - PLL12_CAL_CTRL[18-16] CAL_CNT) |
| Calibration bypass                                   | Control          | <PLL_name>_CAL_CTRL[15] CAL_BYP (For example, PLL12 - PLL12_CAL_CTRL[15] CAL_BYP)       |
| Calibration input                                    | Control          | <PLL_name>_CAL_CTRL[11-0] CAL_IN (For example, PLL12 - PLL12_CAL_CTRL[11-0] CAL_IN)     |
| Output of the calibration block                      | Status           | <PLL_name>_CAL_STAT[11-0] CAL_OUT (For example, PLL12 - PLL12_CAL_STAT[11-0] CAL_OUT)   |

## 6.4.5.6 PLL Controller (PLLCTRL)

The PLLCTRL manages clock alignment of CBASS clocks to the peripherals in Main and MCU domains. In addition PLLCTRL is also responsible for controlling reset propagation through the chip and providing DFT hooks for testability. Two PLL Controllers are implemented in the device - PLLCTRL0 and MCU\_PLLCTRL0. They are respectively related to PLL0 and MCU\_PLL0.

Figure 6-46. PLL Controller

<!-- image -->

## Note

PLLCTRL\_POSTDIV is not supported in this family of devices.

## Note

The PLL Controllers registers can be accessed by any controller in the device.

A SYSCLK0 clock out of a PLLCTRL is the only synchronous clock in that domain. That means - MCU\_SYSCLK0 out of MCU\_PLLCTRL is the synchronous CBASS clock in MCU domain and SYSCLK0 out of Main PLLCTRL is the synchronous CBASS clock in Main domain.

## 6.4.5.7 PLL, PLLCTRL, and HSDIV Controllers Programming Guide

## WARNING

PLL register descriptions are provided for debug purposes only. These registers should not be manipulated directly from software. PLL programming and configuration should only be performed using the appropriate APIs provided by TISCI services in TI's Processor Software Development Kits (SDKs). TISCI: Power Management (PM)

## 6.4.5.7.1 PLL Initialization

## 6.4.5.7.1.1 Kick Protection Mechanism

## Note

PLL configuration registers are write-protected at power-up. Software must first un-lock the PLLn\_LOCKKEY0 and PLLn\_LOCKKEY1 registers prior to writing to any chip-level registers.

The un-lock process shall follow the steps:

1. Write value 0x68EF3490 to PLLn\_LOCKKEY0 register.
2. Write value 0xD172BC5A to PLLn\_LOCKKEY1 register.

After these two steps a write access to the PLL registers is allowed. Writing any other data value to either of these two registers locks the kicker mechanism and blocks any writes to the PLL registers.

## Note

In order to ensure that all PLL registers are write protected, software must always re-lock the kicker mechanism after completing the register writes.

## 6.4.5.7.1.2 PLLCTRL Initialization

## Note

For validated set of parameters that can be programmed to PLLs, please refer to the device-specific Datasheet.

Initially, the device powers up in PLL bypass mode. The bypass mux is a glitch free mux and is located outside the PLL module. BYPASS\_EN bit controls the bypass mux section. During Power-up, the bypass mux defaults to select FREF clock (PLL clock bypass mode).

The following shows the PLL initialization sequence.

1. Wait until supplies are stable and PORz is de-asserted. By this time the reference clock source must be up and running.
2. Default controls settings:

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

- By default PLL\_EN signal is Low provided by &lt;PLL\_name&gt;\_CTRL register default state. This signal behaves like a reset control to the PLL.
- By default INTL\_BYP\_EN signal is low provided by &lt;PLL\_name&gt;\_CTRL register default state.
- By default BYPASS\_EN signal is high provided by PLL MMR CTRL default state. PLL clock will be bypassed externally by a glitch free mux. The output of the mux will be the reference clock FREF.
- LOCK output of PLL will be Low.
3. Program the PLL to a valid setting that runs the VCO within the specified range. The following bits/bitfields must be programmed appropriately by software: DSM\_EN, DAC\_EN, CLK\_POSTDIV\_EN, CLK\_4PH\_EN, REF\_DIV[5-0], FB\_DIV[11-0], FB\_DIV\_FRAC[23-0], POST\_DIV1[2-0], POST\_DIV2[2-0].
4. Wait for 1 µs to allow the PLL internal reset to complete (PLL powerdown switch pulls the loop filter voltage from rail-to-rail, which ensures the PLL will be completely powered down from any state).
5. Assert PLL\_EN to a High (by writing a '1' into PLL\_EN bit in &lt;PLL\_name&gt;\_CTRL register).
6. Wait for PLL Lock output to go high. Software can read the LOCK bit in &lt;PLL\_name&gt;\_STATS register to check if PLL has locked.
7. De-assert BYPASS\_EN signal to a Low by writing 0 into BYPASS\_EN bit in &lt;PLL\_name&gt;\_CTRL register.
8. Glitch free mux safely switches to the PLL clock output.

## Note

In the case of brown out (supply dips below datasheet minimum) or loss of the reference clock, the state of the PLL will be undetermined. A full reset sequence should be initiated.

Changing PLL setting: During normal operation, before changing PLL settings, the PLL clock must be bypassed by setting BYPASS\_EN control to a high. Then follow steps 2 to 8 from the above sequence.

## 6.4.5.7.1.3 PLL Programming Requirements

- A PLL VCO frequency must be set to &gt; 1500 MHz
- -For best PLL performance, maximize VCO frequency where possible.
- A PLL must always operate in Fractional Mode (DAC\_EN and DSM\_EN set to '1'). This is true even when the FB\_DIV is a integer.
- A PLL Reference clock frequency must be &gt; 10 MHz.
- REF\_DIV[5:0] must be set to '000001'.
- Calibration procedures for FRACF PLLs in integer mode or fractional mode:
- -Programming FRACF in Integer Mode with calibration (Static or Auto Calibration)
- Set all the common PLL settings (PREDIV, FBDIV, …)
- DACEN: 0
- DSMEN = 0 (INT MODE)
- FASTCAL=1
- CALBYPASS=0
- CALCNT[2:0]=2
- CALIN[11:0]=0
- CAL\_EN=1
- SET PLL\_EN = 1
- WAIT FOR PLL\_LOCK AND CAL\_LOCK GO HI
- CAPTURE AND STORE CALCODE WHEN CAL\_LOCK GOES HI IF IT WILL BE USED LATER
- IF CAL\_LOCK times out ( &gt; 2 ms ) then continue
- CAL\_EN=0 (OPTIONAL, THIS WILL FREEZE CALIBRATION &amp; INTERNAL CALCODE)
- -Programming FRACF in Fractional Mode (with Static Calcode)
- Set all common PLL settings to nearest integer (PREDIV, FBDIV,...)
- Run calibration as outlined in integer mode
- CAPTURE AND STORE CALCODE WHEN CAL\_LOCK GOES HI IF IT WILL BE USED LATER
- IF CAL\_LOCK times out ( &gt; 2 ms ) then continue
- CAL\_EN=0 (THIS WILL FREEZE CALIBRATION &amp; INTERNAL CALCODE)
- IF CAL\_LOCK timed out, keep CALBYPASS=0

<!-- image -->

- IF CAL\_LOCK IS ASSERTED AND CALCODE IS CAPTURED APPLY CALCODE TO CALIN
- CALBYPASS=1 CALCODE IS SET BY CALIN
- ENABLE FRACTIONAL MODE
- -Programming FRACF in Fractional Mode (Auto-Calibration Not Allowed)
- Set all the common PLL settings (PREDIV, FBDIV, …)
- DACEN=1
- DSMEN=1 (FRAC MODE)
- FASTCAL =X
- CALBYPASS=1 CALCODE IS SET BY CALIN
- CALCNT[2:0]=XX
- CALIN[11:0] = 0 (OR DESIRED CALCODE)
- CAL\_EN = 0
- SET PLL\_EN = 1
- WAIT FOR PLL\_LOCK

PLL Integer mode with Calibration enabled is recommended for applications sensitive to phase noise or jitter: Examples include Refclk for SerDes, PHY, DDR etc. See individual product datasheets for specific SoC requirements. Calibration can be bypassed for digital clocks like ARM. If Calibration is bypassed, CALIN needs to be set to 0.

When Calibration is enabled, PLL Lock time will be longer since SOC needs to wait for CAL\_LOCK. Applications sensitive to phase noise must wait for CAL\_LOCK to go high.

## 6.4.5.7.2 HSDIV PLL Programming

&lt;PLL\_Name&gt;\_HSDIV\_CTRLk[15] CLKOUT\_EN = 0 cleanly disables the HSDIV output clock

&lt;PLL\_Name&gt;\_HSDIV\_CTRLk[6-0] HSDIV = &lt;value&gt; for divider

&lt;PLL\_Name&gt;\_HSDIV\_CTRLk[8] SYNC\_DIS = 0 insures that the divider changes occur synchronously to the internal divider of the HSDIV block.

when the clock is required,

&lt;PLL\_Name&gt;\_HSDIV\_CTRLk[15] CLKOUT\_EN = 1 cleanly enables the HSDIV output clock

## 6.4.5.7.3 PLL Controllers Programming - Dividers PLLDIVn and GO Operation

The GO operation is required to change the divider ratios of the PLLDIVn registers. Section 6.4.5.7.3.1, GO Operation , discusses the GO operation. Section 6.4.5.7.3.2, Software Steps to Modify PLLDIVn Ratios , provides the software steps required to change the divider ratios.

## 6.4.5.7.3.1 GO Operation

The GO operation writes to the RATIO field in the PLLDIVn. Registers do not change the dividers' divide ratios immediately. The PLLDIV dividers change to the new RATIO rates only during a GO operation. This section discusses the GO operation and alignment of the SYSCLKs.

The PLL Controller clock align control register (ALNCTL) determines which SYSCLKs must be aligned. Before a GO operation, program ALNCTL so that the appropriate clocks are aligned during the GO operation.

A GO operation is initiated by setting the GOSET bit in PLLCMD to 1. During a GO operation:

- Any SYSCLK n with the corresponding ALN n bit in ALNCTL and SYS n bit in DCHANGE set to 1 is paused at the low edge. Then the PLL Controller restarts all these SYSCLKs simultaneously, aligned at the rising edge. When the SYSCLKs are restarted, SYSCLK n toggles at the rate programmed in the RATIO field in PLLDIVn.
- Any SYSCLK n with the corresponding ALN n bit in ALNCTL cleared and the SYS n bit in DCHANGE set immediately changes to the new rate programmed in the RATIO field.
- The GOSTAT bit in PLLSTAT is set throughout the duration of a GO operation.

<!-- image -->

[www.ti.com](https://www.ti.com/)

## CAUTION

To help prevent errors, all device operation must be stopped before the GO operation.

## 6.4.5.7.3.2 Software Steps to Modify PLLDIV Ratios

Perform the following steps to modify PLLDIV.

1. Check that the GOSTAT bit in PLLSTAT is cleared to show that no GO operation is currently in progress.
2. Program the RATIO field in PLLDIVn to the desired new divide-down rate. If the RATIO field changed, the PLL Controller will flag the change in the corresponding bit of DCHANGE.
3. Set the respective ALN n bits in ALNCTL to align any SYSCLKs after the GO operation.
4. Set the GOSET bit in PLLCMD to initiate the GO operation to change the divide values and align the SYSCLKs as programmed.
5. Read the GOSTAT bit in PLLSTAT to make sure the bit returns to 0 to indicate that the GO operation has completed.

## 6.4.5.7.4 Entire Sequence for Programming PLLCTRL, HSDIV, and PLL

Table 6-43 shows the entire sequence of programming PLLCTRL, HSDIV, and PLL from an unknown state to a defined non-spread-spectrum state.

Table 6-43. Programming Sequence of PLLCTRL, HSDIV, and PLL

| Step                                                            | Description                                                                                                                           |
|-----------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| Unlock PLL registers                                            | <PLL_Name>_LOCKKEY0 (= 0x68EF3490)                                                                                                    |
| Unlock PLL registers                                            | <PLL_Name>_LOCKKEY1 (= 0xD172BC5A)                                                                                                    |
| If PLL0                                                         | Configure PLLCTRL block into bypass mode                                                                                              |
| If PLL0                                                         | PLLCTL[0 ]PLLEN = 0                                                                                                                   |
| If PLL0                                                         | PLLCTL[5] PLLENSRC = 0                                                                                                                |
| Configure external bypass so that no transient clock propagates | <PLL_Name>_CTRL[31] BYPASS_EN = 1                                                                                                     |
| Delay                                                           |                                                                                                                                       |
| Disable HSDIV(s)                                                | <PLL_Name>_HSDIV_CTRLk[15] CLKOUT_EN =0                                                                                               |
| Delay                                                           |                                                                                                                                       |
| Disable PLL                                                     | <PLL_Name>_CTRL[15] PLL_EN =0                                                                                                         |
| Delay                                                           |                                                                                                                                       |
| Reset HSDIV(s)                                                  | <PLL_Name>_HSDIV_CTRLk[31] RESET = 1                                                                                                  |
| If PLL0                                                         | Check PLLSTAT[0] GOSTAT to make sure that divider change is not currently in-progress GOSTAT should equal 0.                          |
| If PLL0                                                         | Clear GOSET bit PLLCMD[0] GOSET = 0                                                                                                   |
| If PLL0                                                         | Configure divider in PLLCTRL to /1 PLLDIV1 = 0x8000 (enable divider and divide by 1) PLLDIV2 = 0x00 (disable divider and divide by 1) |
| If PLL0                                                         | Set alignment control bits ALNCTL = 3                                                                                                 |
| If PLL0                                                         | Set GOSET bit to initiate the divider change PLLCMD[0] GOSET = 1                                                                      |
| If PLL0                                                         | Check PLLSTAT[0] GOSTAT to make sure that divider change has completed GOSTAT should equal 0.                                         |
| Configure HSDIV(s) divider value                                | <PLL_Name>_HSDIV_CTRLk[6-0] HSDIV (=val)                                                                                              |
| Clear HSDIV(s) SYNC_DIS                                         | <PLL_Name>_HSDIV_CTRLk[8] SYNC_DIS = 0                                                                                                |
| Delay                                                           |                                                                                                                                       |

<!-- image -->

Table 6-43. Programming Sequence of PLLCTRL, HSDIV, and PLL (continued)

| Step                                  | Description                                                                                                                    |
|---------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| Clear Reset HSDIV(s)                  | <PLL_Name>_HSDIV_CTRLk[31] RESET = 0                                                                                           |
| Configure PLL multiplier              | Integer portion of divider <PLL_Name>_FREQ_CTRL0[11-0] (=val) Fractional portion of divider <PLL_Name>_FREQ_CTRL1[23-0] (=val) |
| Configure PLL dividers                | Reference clock divider <PLL_Name>_DIV_CTRL[5-0] REF_DIV = 1                                                                   |
| Configure PLL dividers                | Post divider 1 <PLL_Name>_DIV_CTRL[18-16] POST_DIV1 = 1                                                                        |
| Configure PLL dividers                | Post divider 2 <PLL_Name>_DIV_CTRL[26-24] POST_DIV2 = 1                                                                        |
| Configure 'random' PLL controls       | <PLL_Name>_CTRL[8] INTL_BYP_EN = 0                                                                                             |
|                                       | <PLL_Name>_CTRL[5] CLK_4PH_EN = 0                                                                                              |
|                                       | <PLL_Name>_DIV_CTRL[26-24] POST_DIV2 = 1                                                                                       |
|                                       | <PLL_Name>_DIV_CTRL[18-16] POST_DIV1 = 1                                                                                       |
|                                       | <PLL_Name>_DIV_CTRL[5-0] REF_DIV = 1                                                                                           |
|                                       | <PLL_Name>_CTRL[1] DSM_EN = 1                                                                                                  |
|                                       | <PLL_Name>_CTRL[0] DAC_EN = 1                                                                                                  |
|                                       | <PLL_Name>_SS_CTRL[31] BYPASS_EN (SSMOD) = 1                                                                                   |
|                                       | <PLL_Name>_CTRL[4] CLK_POSTDIV_EN - if PLL has more than 5 HSDIV blocks, 1; else 0.                                            |
|                                       | <PLL_Name>_CTRL[16] BYP_ON_LOCKLOSS (= {0, 1})                                                                                 |
| Delay                                 |                                                                                                                                |
| Enable PLL                            | <PLL_Name>_CTRL[15] PLL_EN = 1                                                                                                 |
| Wait for Lock                         | Wait for MCU_PLL0_STAT[0] LOCK = 1                                                                                             |
| Enable HSDIV(s)                       | <PLL_Name>_HSDIV_CTRLk[15] CLKOUT_EN = 1                                                                                       |
| Delay                                 |                                                                                                                                |
| Configure external bypass to pass PLL | <PLL_Name>_CTRL[31] BYPASS_EN = 0                                                                                              |
| Delay                                 |                                                                                                                                |
| If PLL0                               | Configure PLLCTRL block into PLL mode PLLCTL[0] PLLEN = 0                                                                      |
| Lock PLL registers                    | <PLL_Name>_LOCKKEY0 (= any value)                                                                                              |
| Lock PLL registers                    | <PLL_Name>_LOCKKEY1 (= any value)                                                                                              |

## 6.4.5.7.5 Dual Clock Comparator (DCC)

The Dual Clock Comparator (DCC) is used to determine the accuracy of a clock signal during the time execution of an application. Specifically, the DCC is designed to detect drifts from the expected clock frequency. The desired accuracy can be programed based on calculation for each application. The DCC measures the frequency of a selectable clock source using another input clock as a reference. Internal 12.5 MHz RC oscillator clock is used to validate HFOSC0\_CLKOUT. Then HFOSC0\_CLKOUT (most accurate clock) is used to validate/ track all other clocks in the device. An additional use of this module is to measure the frequency of a selectable clock source, using an external input clock source of known frequency (MCU\_EXT\_REFCLK0, EXT\_REFCLK1 pins). There is one instance of DCC module in MCU domain and seven instances of DCC modules in Main domain to monitor critical clocks. Refer to DCC chapter for details.

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 6.4.5.7.6 DeepSleep Clock Gating

This device supports deepsleep mode where the HFOSC0\_CLK is synchronously gated during deep-sleep entry sequence. HFOSC0 Clock loss detection mux control must be disabled during Deepsleep entry mode. (CLKLOSS\_SWITCH\_EN must be '0').

In addition, HFOSC0 can be put into Power-down mode. When exiting deep-sleep mode, HFOSC0 is poweredup, wait until clock is stabilized and disable the clock gating so clock can propagate to PLL and Wake-up domain. This function is handled by Deep-sleep Hardware logic in Wake-up Domain.

## 6.4.5.7.6.1 Software responsibility of clock settings during deeplseep mode

- Before going into deepsleep mode, software must ensure to configure the clock mux controls of modules in MCU domain such that when it resumes from sleep mode these modules will have a functional clock when MCU domain reset is de-asserted. Examples of such modules are: TIMER, WDT/RTI, SPI, MCAN and UART. This is a very important requirement to ensure a proper reset of MCU domain modules coming out of deeplseep mode.
- For modules in Wake-up domain, during deepsleep resume, DM/Pulsar must ensure to first enable the functional clocks before accessing the modules in wake-up domain. This requirement is also applicable during normal mode of operation.