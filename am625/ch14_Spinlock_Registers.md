<!-- image -->

## Table 14-10268. MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_ENABLE\_CLR\_j Register Field Descriptions (continued)

|   Bit | Field            | Type   | Reset   | Description                                                                                                                      |
|-------|------------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------|
|    11 | NOTFULLENABLEMB5 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    10 | NEWMSGENABLEMB5  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|     9 | NOTFULLENABLEMB4 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|     8 | NEWMSGENABLEMB4  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|     7 | NOTFULLENABLEMB3 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|     6 | NEWMSGENABLEMB3  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|     5 | NOTFULLENABLEMB2 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|     4 | NEWMSGENABLEMB2  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|     3 | NOTFULLENABLEMB1 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|     2 | NEWMSGENABLEMB1  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|     1 | NOTFULLENABLEMB0 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|     0 | NEWMSGENABLEMB0  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |

## 14.4.2 Spinlock Registers

<!-- image -->

## 14.4.2.1 SPINLOCK

## SPINLOCK

14.4.2.1.1 SPINLOCK Summaries

## SPINLOCK Summaries

## Table 14-10269. SPINLOCK Registers, Base Address=2A00 0000h, Length=32768

| Offset   |   Length | Register Name       | SPINLOCK0 Physical Address   |
|----------|----------|---------------------|------------------------------|
| 0h       |       32 | SPINLOCK_REVISION   | 2A00 0000h                   |
| 10h      |       32 | SPINLOCK_SYSCONFIG  | 2A00 0010h                   |
| 14h      |       32 | SPINLOCK_SYSTATUS   | 2A00 0014h                   |
| 800h     |       32 | SPINLOCK_LOCK_REG_J | 2A00 0800h + formula         |

14.4.2.1.2 SPINLOCK Registers

SPINLOCK Registers

## 14.4.2.1.2.1 SPINLOCK\_REVISION Register

## 14.4.2.1.2.1.1 SPINLOCK\_REVISION Register (Offset = 0h) [reset = 66FA6900h]

This is the standard TI peripheral ID register that exists at address 0 in the peripheral space

Return to Summary Table

Table 14-10270. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SPINLOCK0       | 2A00 0000h         |

## Figure 14-5083. SPINLOCK\_REVISION Name Register

| 31       | 30       | 29        | 28        | 27        | 26        | 25        | 24        |
|----------|----------|-----------|-----------|-----------|-----------|-----------|-----------|
| SCHEME   | SCHEME   | BU        | BU        | FUNCTION  | FUNCTION  | FUNCTION  | FUNCTION  |
| R        | R        | R         | R         | R         | R         | R         | R         |
| 1h       | 1h       | 2h        | 2h        | 6FAh      | 6FAh      | 6FAh      | 6FAh      |
| 23       | 22       | 21        | 20        | 19        | 18        | 17        | 16        |
| FUNCTION | FUNCTION | FUNCTION  | FUNCTION  | FUNCTION  | FUNCTION  | FUNCTION  | FUNCTION  |
| R        | R        | R         | R         | R         | R         | R         | R         |
| 6FAh     | 6FAh     | 6FAh      | 6FAh      | 6FAh      | 6FAh      | 6FAh      | 6FAh      |
| 15       | 14       | 13        | 12        | 11        | 10        | 9         | 8         |
| RTL_VER  | RTL_VER  | RTL_VER   | RTL_VER   | RTL_VER   | MAJOR_REV | MAJOR_REV | MAJOR_REV |
| R        | R        | R         | R         | R         | R         | R         | R         |
| Dh       | Dh       | Dh        | Dh        | Dh        | 1h        | 1h        | 1h        |
| 7        | 6        | 5         | 4         | 3         | 2         | 1         | 0         |
| CUSTOM   | CUSTOM   | MINOR_REV | MINOR_REV | MINOR_REV | MINOR_REV | MINOR_REV | MINOR_REV |
| R        | R        | R         | R         | R         | R         | R         | R         |
| 0h       | 0h       | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-10271. SPINLOCK\_REVISION Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                      |
|-------|-----------|--------|---------|----------------------------------------------------------------------------------|
| 31:30 | SCHEME    | R      | 1h      | Used to distinguish which ID numbering scheme is used. Reset Source: core_srst_n |
| 29:28 | BU        | R      | 2h      | BU identifier Reset Source: core_srst_n                                          |
| 27:16 | FUNCTION  | R      | 6FAh    | Module family. Reset Source: core_srst_n                                         |
| 15:11 | RTL_VER   | R      | Dh      | RTL version. R of X.Y.R.Z Reset Source: core_srst_n                              |
| 10:8  | MAJOR_REV | R      | 1h      | Major revision. X of X.Y.R.Z Reset Source: core_srst_n                           |
| 7:6   | CUSTOM    | R      | 0h      | Special version number Reset Source: core_srst_n                                 |
| 5:0   | MINOR_REV | R      | 0h      | Minor revision. Y of X.Y.R.Z Reset Source: core_srst_n                           |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.4.2.1.2.2 SPINLOCK\_SYSCONFIG Register

## 14.4.2.1.2.2.1 SPINLOCK\_SYSCONFIG Register (Offset = 10h) [reset = 0h]

Provides the SOFTRESET register for backwards compatibility with OMAP Spinlock

Return to Summary Table

## Table 14-10272. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SPINLOCK0       | 2A00 0010h         |

## Figure 14-5084. SPINLOCK\_SYSCONFIG Name Register

| 31       | 30       | 29       | 28       | 27       | 26            | 25         | 24       |
|----------|----------|----------|----------|----------|---------------|------------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED   | RESERVED |
| 22       | 22       | 22       | 22       | 22       | 22            | 22         | 22       |
| 21       | 21       | 21       | 21       | 21       | 21            | 21         | 21       |
| 23 20 15 | 19       | 18       | 17       | 16       | RESERVED      | NONE 0h 14 | 13       |
| 12       | 12       | 12       | 12       | 12       | 12            | 12         | 12       |
| 11       | 11       | 11       | 11       | 11       | 11            | 11         | 11       |
| 10       | 10       | 10       | 10       | 10       | 10            | 10         | 10       |
| 9 7      | 8        | RESERVED | 6        | 5        | 4             | NONE 0h 3  | 2        |
| 1        | 1        | 1        | 1        | 1        | 1             | 1          | 1        |
| 0        | 0        | 0        | 0        | 0        | 0             | 0          | 0        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED   | RESERVED |
| RESERVED | NONE     | R/W      | NONE     | 0h       | SOFT_RESET 0h | 0h         |          |

## Table 14-10273. SPINLOCK\_SYSCONFIG Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                      |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:2  | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                         |
| 1     | SOFT_RESET | R/W    | 0h      | Module Software Reset The bit is automatically reset by the hardware. During reads, it always returns 0 It has the same effect as the hardware reset Writing a 0 has no effect. Writing a 1 will start a soft reset sequence and free all of the locks Reset Source: core_srst_n |
| 0     | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                         |

## 14.4.2.1.2.3 SPINLOCK\_SYSTATUS Register

## 14.4.2.1.2.3.1 SPINLOCK\_SYSTATUS Register (Offset = 14h) [reset = 8000000h]

Provides information about the Spinlock module

Return to Summary Table

Table 14-10274. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SPINLOCK0       | 2A00 0014h         |

## Figure 14-5085. SPINLOCK\_SYSTATUS Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| NUM_LOCKS | NUM_LOCKS | NUM_LOCKS | NUM_LOCKS | NUM_LOCKS | NUM_LOCKS | NUM_LOCKS | NUM_LOCKS |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 8h        | 8h        | 8h        | 8h        | 8h        | 8h        | 8h        | 8h        |
| 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  |
| NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  |
| NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| IN_USE7   | IN_USE6   | IN_USE5   | IN_USE4   | IN_USE3   | IN_USE2   | IN_USE1   | IN_USE0   |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-10275. SPINLOCK\_SYSTATUS Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:24 | NUM_LOCKS | R      | 8h      | Module configuration parameter n, the total number of spinlocks divided by 32. e.g. For 256 spin locks, this will return the number 0x08 Reset Source: core_srst_n                                                                                                                                            |
| 23:8  | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                      |
| 7     | IN_USE7   | R      | 0h      | In-Use flag 7 covering lock registers 224 - 255. If no lock registers are implemented in this range, then this flag always reads as 0 Read 0 : All lock registers 224 - 255 are in the Not Taken state Read 1 : At least one of the lock registers 224 - 255 are in the Taken state Reset Source: core_srst_n |
| 6     | IN_USE6   | R      | 0h      | In-Use flag 6 covering lock registers 192 - 223. If no lock registers are implemented in this range, then this flag always reads as 0 Read 0 : All lock registers 192 - 223 are in the Not Taken state Read 1 : At least one of the lock registers 192 - 223 are in the Taken state Reset Source: core_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-10275. SPINLOCK\_SYSTATUS Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                   |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     5 | IN_USE5 | R      | 0h      | In-Use flag 5 covering lock registers 160 - 191. If no lock registers are implemented in this range, then this flag always reads as 0 Read 0 : All lock registers 160 - 191 are in the Not Taken state Read 1 : At least one of the lock registers 160 - 191 are in the Taken state Reset Source: core_srst_n |
|     4 | IN_USE4 | R      | 0h      | In-Use flag 4 covering lock registers 128 - 159. If no lock registers are implemented in this range, then this flag always reads as 0 Read 0 : All lock registers 128 - 159 are in the Not Taken state Read 1 : At least one of the lock registers 128 - 159 are in the Taken state Reset Source: core_srst_n |
|     3 | IN_USE3 | R      | 0h      | In-Use flag 3 covering lock registers 96 - 127. If no lock registers are implemented in this range, then this flag always reads as 0 Read 0 : All lock registers 96 - 127 are in the Not Taken state Read 1 : At least one of the lock registers 96 - 127 are in the Taken state Reset Source: core_srst_n    |
|     2 | IN_USE2 | R      | 0h      | In-Use flag 2 covering lock registers 64 - 95. If no lock registers are implemented in this range, then this flag always reads as 0 Read 0 : All lock registers 64 - 95 are in the Not Taken state Read 1 : At least one of the lock registers 64 - 95 are in the Taken state Reset Source: core_srst_n       |
|     1 | IN_USE1 | R      | 0h      | In-Use flag 1 covering lock registers 32 - 63. If no lock registers are implemented in this range, then this flag always reads as 0 Read 0 : All lock registers 32 - 63 are in the Not Taken state Read 1 : At least one of the lock registers 32 - 63 are in the Taken state Reset Source: core_srst_n       |
|     0 | IN_USE0 | R      | 0h      | In-Use flag 0 covering lock registers 0 - 31. If no lock registers are implemented in this range, then this flag always reads as 0 Read 0 : All lock registers 0 - 31 are in the Not Taken state Read 1 : At least one of the lock registers 0 - 31 are in the Taken state Reset Source: core_srst_n          |

## 14.4.2.1.2.4 SPINLOCK\_LOCK\_REG\_j Register

## 14.4.2.1.2.4.1 SPINLOCK\_LOCK\_REG\_j Register (Offset = 800h) [reset = 0h]

The Lock[a] register is read and written to perform lock and unlock operations on lock 'a'

Return to Summary Table

## Table 14-10276. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| SPINLOCK0       | 2A00 0800h + formula |

## Figure 14-5086. SPINLOCK\_LOCK\_REG\_j Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | TAKEN    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-10277. SPINLOCK\_LOCK\_REG\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                           |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                              |
| 0     | TAKEN    | R/W    | 0h      | Lock Status Read 0 : Lock was previously free. The reader now has been granted the lock. Read 1 : Lock was previously taken. The reader has not been granted the lock and must retry. Write 0 : Free the lock by setting TAKEN to zero. Write 1 : No effect Reset Source: core_srst_n |

## 14.5 Memory Controller Registers

<!-- image -->