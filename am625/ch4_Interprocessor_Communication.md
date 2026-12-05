<!-- image -->

## 4.4 Interprocessor Communication

## 4.4.1 Mailbox

This section contains the integration details for the Mailbox module on this device. For Further information, see the Mailbox section of the Interprocessor Communications chapter.

## 4.4.1.1 Mailbox Unsupported Features

The following features are not supported on this family of devices:

- 'User' protection of mailbox in hardware - Must be implemented by software if required

## 4.4.1.2 Mailbox Additional Integration

## Table 4-89. Mailbox Details

## Table 4-90. MAILBOX Module Allocations

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| MAILBOX0   | ✓      |       |        |

## 4.4.1.4 MAILBOX\_CLUSTER\_0 Integration

## Table 4-91. MAILBOX\_CLUSTER\_0 Module Allocations

| Instance           | MAIN   | MCU   | WKUP   |
|--------------------|--------|-------|--------|
| MAILBOX0_CLUSTER_0 | ✓      |       |        |

## Table 4-92. Integration Attributes for MAILBOX\_CLUSTER\_0

| Module Instance     | Power Sleep Controller   | Power Domain   | Module Domain    |   Index | Default   | Controlla ble   | Dependencies        |
|---------------------|--------------------------|----------------|------------------|---------|-----------|-----------------|---------------------|
| MAILBOX0_CLUSTE R_0 | PSC0                     | GP_Core_CTL    | LPSC_SMS_commo n |      27 | ON        | YES             | LPSC_main_alwayso n |

## Table 4-93. Clock Integration for MAILBOX\_CLUSTER\_0

| Module Instance     | Module Clock Input   | Source Clock                | Source Control Register   | Description   |
|---------------------|----------------------|-----------------------------|---------------------------|---------------|
| MAILBOX0_CLUSTER _0 | VCLK_CLK             | MAIN_PLL15_HSDIV0 _CLKOUT/2 |                           | None          |

## Table 4-94. Reset Integration for MAILBOX\_CLUSTER\_0

| Module Instance    | Source   | Description              |
|--------------------|----------|--------------------------|
| MAILBOX0_CLUSTER_0 | PSC0     | MAILBOX0_CLUSTER_0 reset |

## Table 4-95. Hardware Requests for MAILBOX\_CLUSTER\_0

| Module Instance     | Module Interrupt Signal                     | Destination Interrupt Input   | Destination   | Description                          | Type   |
|---------------------|---------------------------------------------|-------------------------------|---------------|--------------------------------------|--------|
| MAILBOX0_CLUSTE R_0 | MAILBOX0_CLUSTE R_0_mailbox_cluster_ pend_0 | GICSS0_spi_108                | GICSS0        | MAILBOX0_CLUSTER_0 interrupt request | level  |
| MAILBOX0_CLUSTE R_0 | MAILBOX0_CLUSTE R_0_mailbox_cluster_ pend_1 | GICSS0_spi_109                | GICSS0        | MAILBOX0_CLUSTER_0 interrupt request | level  |

|                                           | Amount               |
|-------------------------------------------|----------------------|
| Mailbox Instances                         | 1                    |
| Mailbox Clusters                          | 1                    |
| Mailbox Users                             | 4                    |
| Number of Mailbox Message Queues          | 16 FIFOs per cluster |
| Number of Messages for each message queue | 4                    |

## 4.4.1.3 mailbox Integration

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 4-95. Hardware Requests for MAILBOX\_CLUSTER\_0 (continued)

| Module Instance     | Module Interrupt Signal                     | Destination Interrupt Input   | Destination        | Description                          | Type   |
|---------------------|---------------------------------------------|-------------------------------|--------------------|--------------------------------------|--------|
| MAILBOX0_CLUSTE R_0 | MAILBOX0_CLUSTE R_0_mailbox_cluster_ pend_1 | WKUP_R5FSS0_COR E0_intr_254   | WKUP_R5FSS0_COR E0 | MAILBOX0_CLUSTER_0 interrupt request | level  |
| MAILBOX0_CLUSTE R_0 | MAILBOX0_CLUSTE R_0_mailbox_cluster_ pend_2 | MCU_M4FSS0_CORE 0_nvic_50     | MCU_M4FSS0_CORE 0  | MAILBOX0_CLUSTER_0 interrupt request | level  |
| MAILBOX0_CLUSTE R_0 | MAILBOX0_CLUSTE R_0_mailbox_cluster_ pend_3 | WKUP_R5FSS0_COR E0_intr_255   | WKUP_R5FSS0_COR E0 | MAILBOX0_CLUSTER_0 interrupt request | level  |

## 4.4.2 Spinlock

This section contains the integration details for the Spinlock module on this device. For Further information, see the Spinlock section of the Peripherals chapter

## 4.4.2.1 SPINLOCK Unsupported Features

The following features are not supported on this family of devices:

- ARM Architectural Spinlock Instructions (LDREX,STREX)
- Any use model other than binary mutex (ex. counting semaphore, lockless programming) - Spinlock MMR is a single binary 0,1 implemented by a state machine
- 64 bit accesses - Spinlock MMRs are aligned on 32-bit boundaries meaning a 64 bit access affects the state of 2 spinlocks

## 4.4.2.2 SPINLOCK Integration

| Instance   | MAIN   | MCU   | WKUP   |
|------------|--------|-------|--------|
| SPINLOCK0  | ✓      |       |        |

## Table 4-96. SPINLOCK Module Allocations

## Table 4-97. Integration Attributes for SPINLOCK

| Module Instance   | Power Sleep Controller   | Power Domain   | Module Domain    |   Index | Default   | Controlla ble   | Dependencies        |
|-------------------|--------------------------|----------------|------------------|---------|-----------|-----------------|---------------------|
| SPINLOCK0         | PSC0                     | GP_Core_CTL    | LPSC_SMS_commo n |      27 | ON        | YES             | LPSC_main_alwayso n |

## Table 4-98. Clock Integration for SPINLOCK

| Module Instance   | Module Clock Input   | Source Clock                | Source Control Register   | Description                    |
|-------------------|----------------------|-----------------------------|---------------------------|--------------------------------|
| SPINLOCK0         | FICLK                | MAIN_PLL15_HSDIV0 _CLKOUT/2 |                           | functional and interface clock |

## Table 4-99. Reset Integration for SPINLOCK

| Module Instance   | Source   | Description     |
|-------------------|----------|-----------------|
| SPINLOCK0         | PSC0     | SPINLOCK0 reset |

<!-- image -->