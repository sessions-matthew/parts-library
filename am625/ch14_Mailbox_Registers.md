<!-- image -->

[www.ti.com](https://www.ti.com/)

14.3.7.3.2.23 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_MAX Register

## 14.3.7.3.2.23.1 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_MAX Register (Offset = 43Ch) [reset = 0h]

Write Transaction Statistics - Max Observed Outstanding Write Transactions

Return to Summary Table

Table 14-10246. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 043Ch         |

Figure 14-5072. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_MAX Name Register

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
| VAL      | VAL      | VAL      | VAL      | VAL      | VAL      | VAL      | VAL      |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| VAL      | VAL      | VAL      | VAL      | VAL      | VAL      | VAL      | VAL      |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-10247. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_MAX Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                       |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                                                                          |
| 15:0  | VAL      | R      | 0h      | The maximum outstanding write transactions at any point in time, regardless of the programmed limit Reset Source: rst_mod_g_rst_n |

## 14.4 Interprocessor Communication Registers

14.4.1 Mailbox Registers

## 14.4.1.1 MAILBOX\_CLUSTER\_0

MAILBOX\_CLUSTER\_0 14.4.1.1.1 MAILBOX\_CLUSTER\_0 Summaries

## MAILBOX\_CLUSTER\_0 Summaries

## Table 14-10248. MAILBOX\_CLUSTER\_0\_REGS0 Registers, Base Address=2900 0000h, Length=512

| Offset   |   Length | Register Name                                   | MAILBOX0_CLUSTER_0 Physical Address   |
|----------|----------|-------------------------------------------------|---------------------------------------|
| 0h       |       32 | MAILBOX_CLUSTER_0_REGS0_REVISION                | 2900 0000h                            |
| 10h      |       32 | MAILBOX_CLUSTER_0_REGS0_SYSCONFIG               | 2900 0010h                            |
| 40h      |       32 | MAILBOX_CLUSTER_0_REGS0_MESSAGE_J               | 2900 0040h + formula                  |
| 80h      |       32 | MAILBOX_CLUSTER_0_REGS0_FIFO_STATUS_J           | 2900 0080h + formula                  |
| C0h      |       32 | MAILBOX_CLUSTER_0_REGS0_MSG_STATUS_J            | 2900 00C0h + formula                  |
| 140h     |       32 | MAILBOX_CLUSTER_0_REGS0_IRQ_EOI                 | 2900 0140h                            |
| 0h       |       32 | MAILBOX_CLUSTER_0_REGS0_USERS_IRQ_STATUS_ RAW_J | 2900 0000h + formula                  |
| 4h       |       32 | MAILBOX_CLUSTER_0_REGS0_USERS_IRQ_STATUS_ CLR_J | 2900 0004h + formula                  |
| 8h       |       32 | MAILBOX_CLUSTER_0_REGS0_USERS_IRQ_ENABLE_ SET_J | 2900 0008h + formula                  |
| Ch       |       32 | MAILBOX_CLUSTER_0_REGS0_USERS_IRQ_ENABLE_ CLR_J | 2900 000Ch + formula                  |

14.4.1.1.2 MAILBOX\_CLUSTER\_0 Registers

MAILBOX\_CLUSTER\_0 Registers

<!-- image -->

<!-- image -->

## 14.4.1.1.2.1 MAILBOX\_CLUSTER\_0\_REGS0\_REVISION Register

## 14.4.1.1.2.1.1 MAILBOX\_CLUSTER\_0\_REGS0\_REVISION Register (Offset = 0h) [reset = 66FC9100h]

This is the standard TI peripheral ID register that exists at address 0 in the peripheral space

Return to Summary Table

Table 14-10249. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| MAILBOX0_CLUSTER_0 | 2900 0000h         |

## Figure 14-5073. MAILBOX\_CLUSTER\_0\_REGS0\_REVISION Name Register

| 31       | 30       | 29        | 28        | 27        | 26        | 25        | 24        |
|----------|----------|-----------|-----------|-----------|-----------|-----------|-----------|
| SCHEME   | SCHEME   | BU        | BU        | FUNCTION  | FUNCTION  | FUNCTION  | FUNCTION  |
| R        | R        | R         | R         | R         | R         | R         | R         |
| 1h       | 1h       | 2h        | 2h        | 6FCh      | 6FCh      | 6FCh      | 6FCh      |
| 23       | 22       | 21        | 20        | 19        | 18        | 17        | 16        |
| FUNCTION | FUNCTION | FUNCTION  | FUNCTION  | FUNCTION  | FUNCTION  | FUNCTION  | FUNCTION  |
| R        | R        | R         | R         | R         | R         | R         | R         |
| 6FCh     | 6FCh     | 6FCh      | 6FCh      | 6FCh      | 6FCh      | 6FCh      | 6FCh      |
| 15       | 14       | 13        | 12        | 11        | 10        | 9         | 8         |
| RTL_VER  | RTL_VER  | RTL_VER   | RTL_VER   | RTL_VER   | MAJOR_REV | MAJOR_REV | MAJOR_REV |
| R        | R        | R         | R         | R         | R         | R         | R         |
| 12h      | 12h      | 12h       | 12h       | 12h       | 1h        | 1h        | 1h        |
| 7        | 6        | 5         | 4         | 3         | 2         | 1         | 0         |
| CUSTOM   | CUSTOM   | MINOR_REV | MINOR_REV | MINOR_REV | MINOR_REV | MINOR_REV | MINOR_REV |
| R        | R        | R         | R         | R         | R         | R         | R         |
| 0h       | 0h       | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-10250. MAILBOX\_CLUSTER\_0\_REGS0\_REVISION Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                |
|-------|-----------|--------|---------|----------------------------------------------------------------------------|
| 31:30 | SCHEME    | R      | 1h      | Used to distinguish which ID numbering scheme is used. Reset Source: rst_n |
| 29:28 | BU        | R      | 2h      | BU identifier Reset Source: rst_n                                          |
| 27:16 | FUNCTION  | R      | 6FCh    | Module family. Reset Source: rst_n                                         |
| 15:11 | RTL_VER   | R      | 12h     | RTL version. R of X.Y.R.Z Reset Source: rst_n                              |
| 10:8  | MAJOR_REV | R      | 1h      | Major revision. X of X.Y.R.Z Reset Source: rst_n                           |
| 7:6   | CUSTOM    | R      | 0h      | Special version number Reset Source: rst_n                                 |
| 5:0   | MINOR_REV | R      | 0h      | Minor revision. Y of X.Y.R.Z Reset Source: rst_n                           |

## 14.4.1.1.2.2 MAILBOX\_CLUSTER\_0\_REGS0\_SYSCONFIG Register

## 14.4.1.1.2.2.1 MAILBOX\_CLUSTER\_0\_REGS0\_SYSCONFIG Register (Offset = 10h) [reset = 0h]

This register contains parameters to control the whole Mailbox system. Provided for backwards compatibility with OMAP Mailbox. Only contains the soft reset.

Return to Summary Table

Table 14-10251. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| MAILBOX0_CLUSTER_0 | 2900 0010h         |

## Figure 14-5074. MAILBOX\_CLUSTER\_0\_REGS0\_SYSCONFIG Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24         |
|----------|----------|----------|----------|----------|----------|----------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SOFT_RESET |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         |

## Table 14-10252. MAILBOX\_CLUSTER\_0\_REGS0\_SYSCONFIG Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                    |
|-------|------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:1  | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                       |
| 0     | SOFT_RESET | R/W    | 0h      | Module Software Reset The bit is automatically reset by the hardware. During reads, it always returns 0. It has the same effect as the hardware reset. Writing a 0 has no effect. Writing a 1 will start a soft reset sequence and empty all the mailboxes Reset Source: rst_n |

<!-- image -->

<!-- image -->

## 14.4.1.1.2.3 MAILBOX\_CLUSTER\_0\_REGS0\_MESSAGE\_j Register

## 14.4.1.1.2.3.1 MAILBOX\_CLUSTER\_0\_REGS0\_MESSAGE\_j Register (Offset = 40h) [reset = 0h]

The message register stores the next to-be-read message of the mailbox. Read: Reads the next available message. Write: Add a message to this mailbox queue.

Return to Summary Table

Table 14-10253. Instance Table

| Instance Name      | Physical Address     |
|--------------------|----------------------|
| MAILBOX0_CLUSTER_0 | 2900 0040h + formula |

## Figure 14-5075. MAILBOX\_CLUSTER\_0\_REGS0\_MESSAGE\_j Name Register

| 31            | 30            | 29            | 28            | 27            | 26            | 25            | 24            |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|
| MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE |
| R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 23            | 22            | 21            | 20            | 19            | 18            | 17            | 16            |
| MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE |
| R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 15            | 14            | 13            | 12            | 11            | 10            | 9             | 8             |
| MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE |
| R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 7             | 6             | 5             | 4             | 3             | 2             | 1             | 0             |
| MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE | MESSAGE_VALUE |
| R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |

## Table 14-10254. MAILBOX\_CLUSTER\_0\_REGS0\_MESSAGE\_j Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                |
|-------|---------------|--------|---------|--------------------------------------------|
| 31:0  | MESSAGE_VALUE | R/W    | 0h      | Message in Mailbox [a] Reset Source: rst_n |

## 14.4.1.1.2.4 MAILBOX\_CLUSTER\_0\_REGS0\_FIFO\_STATUS\_j Register

## 14.4.1.1.2.4.1 MAILBOX\_CLUSTER\_0\_REGS0\_FIFO\_STATUS\_j Register (Offset = 80h) [reset = 0h]

The FIFO status register has the status of the Mailbox[a] FIFO

Return to Summary Table

Table 14-10255. Instance Table

| Instance Name      | Physical Address     |
|--------------------|----------------------|
| MAILBOX0_CLUSTER_0 | 2900 0080h + formula |

Figure 14-5076. MAILBOX\_CLUSTER\_0\_REGS0\_FIFO\_STATUS\_j Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24        |
|----------|----------|----------|----------|----------|----------|----------|-----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED  |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h        |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED  |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h        |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED  |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h        |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | FIFO_FULL |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R         |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h        |

## Table 14-10256. MAILBOX\_CLUSTER\_0\_REGS0\_FIFO\_STATUS\_j Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                 |
|-------|-----------|--------|---------|---------------------------------------------|
| 31:1  | RESERVED  | NONE   | 0h      | Reserved                                    |
| 0     | FIFO_FULL | R      | 0h      | Full flag for Mailbox m Reset Source: rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.4.1.1.2.5 MAILBOX\_CLUSTER\_0\_REGS0\_MSG\_STATUS\_j Register

## 14.4.1.1.2.5.1 MAILBOX\_CLUSTER\_0\_REGS0\_MSG\_STATUS\_j Register (Offset = C0h) [reset = 0h]

The message status register has the status of the messages in Mailbox[a]

Return to Summary Table

Table 14-10257. Instance Table

| Instance Name      | Physical Address     |
|--------------------|----------------------|
| MAILBOX0_CLUSTER_0 | 2900 00C0h + formula |

Figure 14-5077. MAILBOX\_CLUSTER\_0\_REGS0\_MSG\_STATUS\_j Name Register

| 31       | 30       | 29               | 28       | 27       | 26       | 25       | 24       |
|----------|----------|------------------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| 22       | 22       | 22               | 22       | 22       | 22       | 22       | 22       |
| 21       | 21       | 21               | 21       | 21       | 21       | 21       | 21       |
| 23 20 15 | 19       | 18 NONE 0h       | 17       | 16       | RESERVED | 14       | 13       |
| 12       | 12       | 12               | 12       | 12       | 12       | 12       | 12       |
| 11       | 11       | 11               | 11       | 11       | 11       | 11       | 11       |
| 10       | 10       | 10               | 10       | 10       | 10       | 10       | 10       |
| 9 7      | 8        | RESERVED NONE 0h | 6        | 5        | 4        | 3        | 2        |
| 1        | 1        | 1                | 1        | 1        | 1        | 1        | 1        |
| 0        | 0        | 0                | 0        | 0        | 0        | 0        | 0        |
| RESERVED | RESERVED | RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| 0h 0h    |          |                  |          |          |          |          |          |

## Table 14-10258. MAILBOX\_CLUSTER\_0\_REGS0\_MSG\_STATUS\_j Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                          |
|-------|--------------|--------|---------|------------------------------------------------------|
| 31:3  | RESERVED     | NONE   | 0h      | Reserved                                             |
| 2:0   | NUM_MESSAGES | R      | 0h      | Number of messages in Mailbox[a] Reset Source: rst_n |

## 14.4.1.1.2.6 MAILBOX\_CLUSTER\_0\_REGS0\_IRQ\_EOI Register

## 14.4.1.1.2.6.1 MAILBOX\_CLUSTER\_0\_REGS0\_IRQ\_EOI Register (Offset = 140h) [reset = 0h]

This is the EOI register with which the software is enabled to do the interrupt clearance.

Return to Summary Table

Table 14-10259. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| MAILBOX0_CLUSTER_0 | 2900 0140h         |

## Figure 14-5078. MAILBOX\_CLUSTER\_0\_REGS0\_IRQ\_EOI Name Register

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
|          | RESERVED |          |          | EOI3     | EOI2     | EOI1     | EOI0     |
|          | NONE     |          |          | W        | W        | W        | W        |
|          | 0h       |          |          | 0h       | 0h       | 0h       | 0h       |

## Table 14-10260. MAILBOX\_CLUSTER\_0\_REGS0\_IRQ\_EOI Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                      |
|-------|----------|--------|---------|------------------------------------------------------------------|
| 31:4  | RESERVED | NONE   | 0h      | Reserved                                                         |
| 3     | EOI3     | W      | 0h      | Software EOI signal for the user 3 interrupt Reset Source: rst_n |
| 2     | EOI2     | W      | 0h      | Software EOI signal for the user 2 interrupt Reset Source: rst_n |
| 1     | EOI1     | W      | 0h      | Software EOI signal for the user 1 interrupt Reset Source: rst_n |
| 0     | EOI0     | W      | 0h      | Software EOI signal for the user 0 interrupt Reset Source: rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.4.1.1.2.7 MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_STATUS\_RAW\_j Register

## 14.4.1.1.2.7.1 MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_STATUS\_RAW\_j Register (Offset = 0h) [reset = AAAAAAAAh]

The interrupt status register has the status for each event that may be responsible for the generation of an interrupt to the corresponding user . Software may also write 1 to a given bit to set this bit to test interrupt generation. It will activate the status bit for two cycles. This may still be masked, however. Write 0 has no effect.

Return to Summary Table

Table 14-10261. Instance Table

| Instance Name      | Physical Address     |
|--------------------|----------------------|
| MAILBOX0_CLUSTER_0 | 2900 0000h + formula |

Figure 14-5079. MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_STATUS\_RAW\_j Name Register

| 31                 | 30                | 29                 | 28                | 27                 | 26                | 25                 | 24                |
|--------------------|-------------------|--------------------|-------------------|--------------------|-------------------|--------------------|-------------------|
| NOTFULLSTAT USMB15 | NEWMSGSTAT USMB15 | NOTFULLSTAT USMB14 | NEWMSGSTAT USMB14 | NOTFULLSTAT USMB13 | NEWMSGSTAT USMB13 | NOTFULLSTAT USMB12 | NEWMSGSTAT USMB12 |
| R/W                | R/W               | R/W                | R/W               | R/W                | R/W               | R/W                | R/W               |
| 1h                 | 0h                | 1h                 | 0h                | 1h                 | 0h                | 1h                 | 0h                |
| 23                 | 22                | 21                 | 20                | 19                 | 18                | 17                 | 16                |
| NOTFULLSTAT USMB11 | NEWMSGSTAT USMB11 | NOTFULLSTAT USMB10 | NEWMSGSTAT USMB10 | NOTFULLSTAT USMB9  | NEWMSGSTAT USMB9  | NOTFULLSTAT USMB8  | NEWMSGSTAT USMB8  |
| R/W                | R/W               | R/W                | R/W               | R/W                | R/W               | R/W                | R/W               |
| 1h                 | 0h                | 1h                 | 0h                | 1h                 | 0h                | 1h                 | 0h                |
| 15                 | 14                | 13                 | 12                | 11                 | 10                | 9                  | 8                 |
| NOTFULLSTAT USMB7  | NEWMSGSTAT USMB7  | NOTFULLSTAT USMB6  | NEWMSGSTAT USMB6  | NOTFULLSTAT USMB5  | NEWMSGSTAT USMB5  | NOTFULLSTAT USMB4  | NEWMSGSTAT USMB4  |
| R/W                | R/W               | R/W                | R/W               | R/W                | R/W               | R/W                | R/W               |
| 1h                 | 0h                | 1h                 | 0h                | 1h                 | 0h                | 1h                 | 0h                |
| 7                  | 6                 | 5                  | 4                 | 3                  | 2                 | 1                  | 0                 |
| NOTFULLSTAT USMB3  | NEWMSGSTAT USMB3  | NOTFULLSTAT USMB2  | NEWMSGSTAT USMB2  | NOTFULLSTAT USMB1  | NEWMSGSTAT USMB1  | NOTFULLSTAT USMB0  | NEWMSGSTAT USMB0  |
| R/W                | R/W               | R/W                | R/W               | R/W                | R/W               | R/W                | R/W               |
| 1h                 | 0h                | 1h                 | 0h                | 1h                 | 0h                | 1h                 | 0h                |

## Table 14-10262. MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_STATUS\_RAW\_j Register Field

Descriptions

|   Bit | Field             | Type   | Reset   | Description                                                       |
|-------|-------------------|--------|---------|-------------------------------------------------------------------|
|    31 | NOTFULLSTATUSMB15 | R/W    | 1h      | 1 if Mailbox 15 is not full Reset Source: rst_n                   |
|    30 | NEWMSGSTATUSMB15  | R/W    | 0h      | 1 if there are messages present in Mailbox 15 Reset Source: rst_n |
|    29 | NOTFULLSTATUSMB14 | R/W    | 1h      | 1 if Mailbox 14 is not full Reset Source: rst_n                   |
|    28 | NEWMSGSTATUSMB14  | R/W    | 0h      | 1 if there are messages present in Mailbox 14 Reset Source: rst_n |
|    27 | NOTFULLSTATUSMB13 | R/W    | 1h      | 1 if Mailbox 13 is not full Reset Source: rst_n                   |
|    26 | NEWMSGSTATUSMB13  | R/W    | 0h      | 1 if there are messages present in Mailbox 13 Reset Source: rst_n |

<!-- image -->

## Table 14-10262. MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_STATUS\_RAW\_j Register Field Descriptions (continued)

|   Bit | Field             | Type   | Reset   | Description                                                       |
|-------|-------------------|--------|---------|-------------------------------------------------------------------|
|    25 | NOTFULLSTATUSMB12 | R/W    | 1h      | 1 if Mailbox 12 is not full Reset Source: rst_n                   |
|    24 | NEWMSGSTATUSMB12  | R/W    | 0h      | 1 if there are messages present in Mailbox 12 Reset Source: rst_n |
|    23 | NOTFULLSTATUSMB11 | R/W    | 1h      | 1 if Mailbox 11 is not full Reset Source: rst_n                   |
|    22 | NEWMSGSTATUSMB11  | R/W    | 0h      | 1 if there are messages present in Mailbox 11 Reset Source: rst_n |
|    21 | NOTFULLSTATUSMB10 | R/W    | 1h      | 1 if Mailbox 10 is not full Reset Source: rst_n                   |
|    20 | NEWMSGSTATUSMB10  | R/W    | 0h      | 1 if there are messages present in Mailbox 10 Reset Source: rst_n |
|    19 | NOTFULLSTATUSMB9  | R/W    | 1h      | 1 if Mailbox 9 is not full Reset Source: rst_n                    |
|    18 | NEWMSGSTATUSMB9   | R/W    | 0h      | 1 if there are messages present in Mailbox 9 Reset Source: rst_n  |
|    17 | NOTFULLSTATUSMB8  | R/W    | 1h      | 1 if Mailbox 8 is not full Reset Source: rst_n                    |
|    16 | NEWMSGSTATUSMB8   | R/W    | 0h      | 1 if there are messages present in Mailbox 8 Reset Source: rst_n  |
|    15 | NOTFULLSTATUSMB7  | R/W    | 1h      | 1 if Mailbox 7 is not full Reset Source: rst_n                    |
|    14 | NEWMSGSTATUSMB7   | R/W    | 0h      | 1 if there are messages present in Mailbox 7 Reset Source: rst_n  |
|    13 | NOTFULLSTATUSMB6  | R/W    | 1h      | 1 if Mailbox 6 is not full Reset Source: rst_n                    |
|    12 | NEWMSGSTATUSMB6   | R/W    | 0h      | 1 if there are messages present in Mailbox 6 Reset Source: rst_n  |
|    11 | NOTFULLSTATUSMB5  | R/W    | 1h      | 1 if Mailbox 5 is not full Reset Source: rst_n                    |
|    10 | NEWMSGSTATUSMB5   | R/W    | 0h      | 1 if there are messages present in Mailbox 5 Reset Source: rst_n  |
|     9 | NOTFULLSTATUSMB4  | R/W    | 1h      | 1 if Mailbox 4 is not full Reset Source: rst_n                    |
|     8 | NEWMSGSTATUSMB4   | R/W    | 0h      | 1 if there are messages present in Mailbox 4 Reset Source: rst_n  |
|     7 | NOTFULLSTATUSMB3  | R/W    | 1h      | 1 if Mailbox 3 is not full Reset Source: rst_n                    |
|     6 | NEWMSGSTATUSMB3   | R/W    | 0h      | 1 if there are messages present in Mailbox 3 Reset Source: rst_n  |
|     5 | NOTFULLSTATUSMB2  | R/W    | 1h      | 1 if Mailbox 2 is not full Reset Source: rst_n                    |

<!-- image -->

## Table 14-10262. MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_STATUS\_RAW\_j Register Field Descriptions (continued)

|   Bit | Field            | Type   | Reset   | Description                                                      |
|-------|------------------|--------|---------|------------------------------------------------------------------|
|     4 | NEWMSGSTATUSMB2  | R/W    | 0h      | 1 if there are messages present in Mailbox 2 Reset Source: rst_n |
|     3 | NOTFULLSTATUSMB1 | R/W    | 1h      | 1 if Mailbox 1 is not full Reset Source: rst_n                   |
|     2 | NEWMSGSTATUSMB1  | R/W    | 0h      | 1 if there are messages present in Mailbox 1 Reset Source: rst_n |
|     1 | NOTFULLSTATUSMB0 | R/W    | 1h      | 1 if Mailbox 0 is not full Reset Source: rst_n                   |
|     0 | NEWMSGSTATUSMB0  | R/W    | 0h      | 1 if there are messages present in Mailbox 0 Reset Source: rst_n |

## 14.4.1.1.2.8 MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_STATUS\_CLR\_j Register

## 14.4.1.1.2.8.1 MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_STATUS\_CLR\_j Register (Offset = 4h) [reset = 0h]

The interrupt status register has the status for each event that may be responsible for the generation of an interrupt to the corresponding user combined with the corresponding MASK information. Software may also write 1 to a given bit to clear this bit. However, if the hardware still has pending, enabled events, the interrupt will fire again in two cycles. Write 0 has no effect.

Return to Summary Table

Table 14-10263. Instance Table

| Instance Name      | Physical Address     |
|--------------------|----------------------|
| MAILBOX0_CLUSTER_0 | 2900 0004h + formula |

## Figure 14-5080. MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_STATUS\_CLR\_j Name Register

| 31                 | 30                | 29                 | 28                | 27                 | 26                | 25                 | 24                |
|--------------------|-------------------|--------------------|-------------------|--------------------|-------------------|--------------------|-------------------|
| NOTFULLSTAT USMB15 | NEWMSGSTAT USMB15 | NOTFULLSTAT USMB14 | NEWMSGSTAT USMB14 | NOTFULLSTAT USMB13 | NEWMSGSTAT USMB13 | NOTFULLSTAT USMB12 | NEWMSGSTAT USMB12 |
| R/W                | R/W               | R/W                | R/W               | R/W                | R/W               | R/W                | R/W               |
| 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                |
| 23                 | 22                | 21                 | 20                | 19                 | 18                | 17                 | 16                |
| NOTFULLSTAT USMB11 | NEWMSGSTAT USMB11 | NOTFULLSTAT USMB10 | NEWMSGSTAT USMB10 | NOTFULLSTAT USMB9  | NEWMSGSTAT USMB9  | NOTFULLSTAT USMB8  | NEWMSGSTAT USMB8  |
| R/W                | R/W               | R/W                | R/W               | R/W                | R/W               | R/W                | R/W               |
| 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                |
| 15                 | 14                | 13                 | 12                | 11                 | 10                | 9                  | 8                 |
| NOTFULLSTAT USMB7  | NEWMSGSTAT USMB7  | NOTFULLSTAT USMB6  | NEWMSGSTAT USMB6  | NOTFULLSTAT USMB5  | NEWMSGSTAT USMB5  | NOTFULLSTAT USMB4  | NEWMSGSTAT USMB4  |
| R/W                | R/W               | R/W                | R/W               | R/W                | R/W               | R/W                | R/W               |
| 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                |
| 7                  | 6                 | 5                  | 4                 | 3                  | 2                 | 1                  | 0                 |
| NOTFULLSTAT USMB3  | NEWMSGSTAT USMB3  | NOTFULLSTAT USMB2  | NEWMSGSTAT USMB2  | NOTFULLSTAT USMB1  | NEWMSGSTAT USMB1  | NOTFULLSTAT USMB0  | NEWMSGSTAT USMB0  |
| R/W                | R/W               | R/W                | R/W               | R/W                | R/W               | R/W                | R/W               |
| 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                |

Table 14-10264. MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_STATUS\_CLR\_j Register Field Descriptions

|   Bit | Field             | Type   | Reset   | Description                                                                                         |
|-------|-------------------|--------|---------|-----------------------------------------------------------------------------------------------------|
|    31 | NOTFULLSTATUSMB15 | R/W    | 0h      | 1 if Mailbox 15 is not full and this interrupt bit is enabled Reset Source: rst_n                   |
|    30 | NEWMSGSTATUSMB15  | R/W    | 0h      | 1 if there are messages present in Mailbox 15 and this interrupt bit is enabled Reset Source: rst_n |
|    29 | NOTFULLSTATUSMB14 | R/W    | 0h      | 1 if Mailbox 14 is not full and this interrupt bit is enabled Reset Source: rst_n                   |
|    28 | NEWMSGSTATUSMB14  | R/W    | 0h      | 1 if there are messages present in Mailbox 14 and this interrupt bit is enabled Reset Source: rst_n |

<!-- image -->

<!-- image -->

## Table 14-10264. MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_STATUS\_CLR\_j Register Field Descriptions (continued)

|   Bit | Field             | Type   | Reset   | Description                                                                                         |
|-------|-------------------|--------|---------|-----------------------------------------------------------------------------------------------------|
|    27 | NOTFULLSTATUSMB13 | R/W    | 0h      | 1 if Mailbox 13 is not full and this interrupt bit is enabled Reset Source: rst_n                   |
|    26 | NEWMSGSTATUSMB13  | R/W    | 0h      | 1 if there are messages present in Mailbox 13 and this interrupt bit is enabled Reset Source: rst_n |
|    25 | NOTFULLSTATUSMB12 | R/W    | 0h      | 1 if Mailbox 12 is not full and this interrupt bit is enabled Reset Source: rst_n                   |
|    24 | NEWMSGSTATUSMB12  | R/W    | 0h      | 1 if there are messages present in Mailbox 12 and this interrupt bit is enabled Reset Source: rst_n |
|    23 | NOTFULLSTATUSMB11 | R/W    | 0h      | 1 if Mailbox 11 is not full and this interrupt bit is enabled Reset Source: rst_n                   |
|    22 | NEWMSGSTATUSMB11  | R/W    | 0h      | 1 if there are messages present in Mailbox 11 and this interrupt bit is enabled Reset Source: rst_n |
|    21 | NOTFULLSTATUSMB10 | R/W    | 0h      | 1 if Mailbox 10 is not full and this interrupt bit is enabled Reset Source: rst_n                   |
|    20 | NEWMSGSTATUSMB10  | R/W    | 0h      | 1 if there are messages present in Mailbox 10 and this interrupt bit is enabled Reset Source: rst_n |
|    19 | NOTFULLSTATUSMB9  | R/W    | 0h      | 1 if Mailbox 9 is not full and this interrupt bit is enabled Reset Source: rst_n is                 |
|    18 | NEWMSGSTATUSMB9   | R/W    | 0h      | 1 if there are messages present in Mailbox 9 and this interrupt bit enabled Reset Source: rst_n     |
|    17 | NOTFULLSTATUSMB8  | R/W    | 0h      | 1 if Mailbox 8 is not full and this interrupt bit is enabled Reset Source: rst_n                    |
|    16 | NEWMSGSTATUSMB8   | R/W    | 0h      | 1 if there are messages present in Mailbox 8 and this interrupt bit is enabled Reset Source: rst_n  |
|    15 | NOTFULLSTATUSMB7  | R/W    | 0h      | 1 if Mailbox 7 is not full and this interrupt bit is enabled Reset Source: rst_n                    |
|    14 | NEWMSGSTATUSMB7   | R/W    | 0h      | 1 if there are messages present in Mailbox 7 and this interrupt bit is enabled Reset Source: rst_n  |
|    13 | NOTFULLSTATUSMB6  | R/W    | 0h      | 1 if Mailbox 6 is not full and this interrupt bit is enabled Reset Source: rst_n                    |
|    12 | NEWMSGSTATUSMB6   | R/W    | 0h      | 1 if there are messages present in Mailbox 6 and this interrupt bit is enabled Reset Source: rst_n  |
|    11 | NOTFULLSTATUSMB5  | R/W    | 0h      | 1 if Mailbox 5 is not full and this interrupt bit is enabled Reset Source: rst_n                    |
|    10 | NEWMSGSTATUSMB5   | R/W    | 0h      | 1 if there are messages present in Mailbox 5 and this interrupt bit is enabled Reset Source: rst_n  |

<!-- image -->

## Table 14-10264. MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_STATUS\_CLR\_j Register Field Descriptions (continued)

|   Bit | Field            | Type   | Reset   | Description                                                                                        |
|-------|------------------|--------|---------|----------------------------------------------------------------------------------------------------|
|     9 | NOTFULLSTATUSMB4 | R/W    | 0h      | 1 if Mailbox 4 is not full and this interrupt bit is enabled Reset Source: rst_n                   |
|     8 | NEWMSGSTATUSMB4  | R/W    | 0h      | 1 if there are messages present in Mailbox 4 and this interrupt bit is enabled Reset Source: rst_n |
|     7 | NOTFULLSTATUSMB3 | R/W    | 0h      | 1 if Mailbox 3 is not full and this interrupt bit is enabled Reset Source: rst_n                   |
|     6 | NEWMSGSTATUSMB3  | R/W    | 0h      | 1 if there are messages present in Mailbox 3 and this interrupt bit is enabled Reset Source: rst_n |
|     5 | NOTFULLSTATUSMB2 | R/W    | 0h      | 1 if Mailbox 2 is not full and this interrupt bit is enabled Reset Source: rst_n                   |
|     4 | NEWMSGSTATUSMB2  | R/W    | 0h      | 1 if there are messages present in Mailbox 2 and this interrupt bit is enabled Reset Source: rst_n |
|     3 | NOTFULLSTATUSMB1 | R/W    | 0h      | 1 if Mailbox 1 is not full and this interrupt bit is enabled Reset Source: rst_n                   |
|     2 | NEWMSGSTATUSMB1  | R/W    | 0h      | 1 if there are messages present in Mailbox 1 and this interrupt bit is enabled Reset Source: rst_n |
|     1 | NOTFULLSTATUSMB0 | R/W    | 0h      | 1 if Mailbox 0 is not full and this interrupt bit is enabled Reset Source: rst_n                   |
|     0 | NEWMSGSTATUSMB0  | R/W    | 0h      | 1 if there are messages present in Mailbox 0 and this interrupt bit is enabled Reset Source: rst_n |

<!-- image -->

## 14.4.1.1.2.9 MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_ENABLE\_SET\_j Register

## 14.4.1.1.2.9.1 MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_ENABLE\_SET\_j Register (Offset = 8h) [reset = 0h]

The interrupt enable register allows software to mask/unmask the module internal source of interrupt for the user [a]. Read value is the current enable bits for each interrupt source. Write 1 to a bit enables an interrupt source. Write 0 has no effect.

Return to Summary Table

Table 14-10265. Instance Table

| Instance Name      | Physical Address     |
|--------------------|----------------------|
| MAILBOX0_CLUSTER_0 | 2900 0008h + formula |

Figure 14-5081. MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_ENABLE\_SET\_j Name Register

| 31                 | 30                | 29                 | 28                | 27                 | 26                | 25                 | 24                |
|--------------------|-------------------|--------------------|-------------------|--------------------|-------------------|--------------------|-------------------|
| NOTFULLENA BLEMB15 | NEWMSGENA BLEMB15 | NOTFULLENA BLEMB14 | NEWMSGENA BLEMB14 | NOTFULLENA BLEMB13 | NEWMSGENA BLEMB13 | NOTFULLENA BLEMB12 | NEWMSGENA BLEMB12 |
| R/W                | R/W               | R/W                | R/W               | R/W                | R/W               | R/W                | R/W               |
| 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                |
| 23                 | 22                | 21                 | 20                | 19                 | 18                | 17                 | 16                |
| NOTFULLENA BLEMB11 | NEWMSGENA BLEMB11 | NOTFULLENA BLEMB10 | NEWMSGENA BLEMB10 | NOTFULLENA BLEMB9  | NEWMSGENA BLEMB9  | NOTFULLENA BLEMB8  | NEWMSGENA BLEMB8  |
| R/W                | R/W               | R/W                | R/W               | R/W                | R/W               | R/W                | R/W               |
| 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                |
| 15                 | 14                | 13                 | 12                | 11                 | 10                | 9                  | 8                 |
| NOTFULLENA BLEMB7  | NEWMSGENA BLEMB7  | NOTFULLENA BLEMB6  | NEWMSGENA BLEMB6  | NOTFULLENA BLEMB5  | NEWMSGENA BLEMB5  | NOTFULLENA BLEMB4  | NEWMSGENA BLEMB4  |
| R/W                | R/W               | R/W                | R/W               | R/W                | R/W               | R/W                | R/W               |
| 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                |
| 7                  | 6                 | 5                  | 4                 | 3                  | 2                 | 1                  | 0                 |
| NOTFULLENA BLEMB3  | NEWMSGENA BLEMB3  | NOTFULLENA BLEMB2  | NEWMSGENA BLEMB2  | NOTFULLENA BLEMB1  | NEWMSGENA BLEMB1  | NOTFULLENA BLEMB0  | NEWMSGENA BLEMB0  |
| R/W                | R/W               | R/W                | R/W               | R/W                | R/W               | R/W                | R/W               |
| 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                |

Table 14-10266. MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_ENABLE\_SET\_j Register Field Descriptions

|   Bit | Field             | Type   | Reset   | Description                                                                                                                     |
|-------|-------------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------|
|    31 | NOTFULLENABLEMB15 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    30 | NEWMSGENABLEMB15  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    29 | NOTFULLENABLEMB14 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    28 | NEWMSGENABLEMB14  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |

<!-- image -->

## Table 14-10266. MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_ENABLE\_SET\_j Register Field Descriptions (continued)

|   Bit | Field             | Type   | Reset   | Description                                                                                                                     |
|-------|-------------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------|
|    27 | NOTFULLENABLEMB13 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    26 | NEWMSGENABLEMB13  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    25 | NOTFULLENABLEMB12 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    24 | NEWMSGENABLEMB12  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    23 | NOTFULLENABLEMB11 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    22 | NEWMSGENABLEMB11  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    21 | NOTFULLENABLEMB10 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    20 | NEWMSGENABLEMB10  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    19 | NOTFULLENABLEMB9  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    18 | NEWMSGENABLEMB9   | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    17 | NOTFULLENABLEMB8  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    16 | NEWMSGENABLEMB8   | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    15 | NOTFULLENABLEMB7  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    14 | NEWMSGENABLEMB7   | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    13 | NOTFULLENABLEMB6  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    12 | NEWMSGENABLEMB6   | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-10266. MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_ENABLE\_SET\_j Register Field Descriptions (continued)

|   Bit | Field            | Type   | Reset   | Description                                                                                                                     |
|-------|------------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------|
|    11 | NOTFULLENABLEMB5 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    10 | NEWMSGENABLEMB5  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|     9 | NOTFULLENABLEMB4 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|     8 | NEWMSGENABLEMB4  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|     7 | NOTFULLENABLEMB3 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|     6 | NEWMSGENABLEMB3  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|     5 | NOTFULLENABLEMB2 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|     4 | NEWMSGENABLEMB2  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|     3 | NOTFULLENABLEMB1 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|     2 | NEWMSGENABLEMB1  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|     1 | NOTFULLENABLEMB0 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|     0 | NEWMSGENABLEMB0  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 enables the interrupt. Write 0 does nothing. Reset Source: rst_n |

## 14.4.1.1.2.10 MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_ENABLE\_CLR\_j Register

## 14.4.1.1.2.10.1 MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_ENABLE\_CLR\_j Register (Offset = Ch) [reset = 0h]

The interrupt enable register allows software to mask/unmask the module internal source of interrupt for the user [a]. Read value is the current enable bits for each interrupt sourc. Write 1 to a bit disables an interrupt source. Write 0 has no effect.

Return to Summary Table www.ti.com

Table 14-10267. Instance Table

| Instance Name      | Physical Address     |
|--------------------|----------------------|
| MAILBOX0_CLUSTER_0 | 2900 000Ch + formula |

Figure 14-5082. MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_ENABLE\_CLR\_j Name Register

| 31                 | 30                | 29                 | 28                | 27                 | 26                | 25                 | 24                |
|--------------------|-------------------|--------------------|-------------------|--------------------|-------------------|--------------------|-------------------|
| NOTFULLENA BLEMB15 | NEWMSGENA BLEMB15 | NOTFULLENA BLEMB14 | NEWMSGENA BLEMB14 | NOTFULLENA BLEMB13 | NEWMSGENA BLEMB13 | NOTFULLENA BLEMB12 | NEWMSGENA BLEMB12 |
| R/W                | R/W               | R/W                | R/W               | R/W                | R/W               | R/W                | R/W               |
| 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                |
| 23                 | 22                | 21                 | 20                | 19                 | 18                | 17                 | 16                |
| NOTFULLENA BLEMB11 | NEWMSGENA BLEMB11 | NOTFULLENA BLEMB10 | NEWMSGENA BLEMB10 | NOTFULLENA BLEMB9  | NEWMSGENA BLEMB9  | NOTFULLENA BLEMB8  | NEWMSGENA BLEMB8  |
| R/W                | R/W               | R/W                | R/W               | R/W                | R/W               | R/W                | R/W               |
| 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                |
| 15                 | 14                | 13                 | 12                | 11                 | 10                | 9                  | 8                 |
| NOTFULLENA BLEMB7  | NEWMSGENA BLEMB7  | NOTFULLENA BLEMB6  | NEWMSGENA BLEMB6  | NOTFULLENA BLEMB5  | NEWMSGENA BLEMB5  | NOTFULLENA BLEMB4  | NEWMSGENA BLEMB4  |
| R/W                | R/W               | R/W                | R/W               | R/W                | R/W               | R/W                | R/W               |
| 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                |
| 7                  | 6                 | 5                  | 4                 | 3                  | 2                 | 1                  | 0                 |
| NOTFULLENA BLEMB3  | NEWMSGENA BLEMB3  | NOTFULLENA BLEMB2  | NEWMSGENA BLEMB2  | NOTFULLENA BLEMB1  | NEWMSGENA BLEMB1  | NOTFULLENA BLEMB0  | NEWMSGENA BLEMB0  |
| R/W                | R/W               | R/W                | R/W               | R/W                | R/W               | R/W                | R/W               |
| 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                | 0h                 | 0h                |

Table 14-10268. MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_ENABLE\_CLR\_j Register Field Descriptions

|   Bit | Field             | Type   | Reset   | Description                                                                                                                      |
|-------|-------------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------|
|    31 | NOTFULLENABLEMB15 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    30 | NEWMSGENABLEMB15  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    29 | NOTFULLENABLEMB14 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    28 | NEWMSGENABLEMB14  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |

<!-- image -->

<!-- image -->

## Table 14-10268. MAILBOX\_CLUSTER\_0\_REGS0\_USERS\_IRQ\_ENABLE\_CLR\_j Register Field Descriptions (continued)

|   Bit | Field             | Type   | Reset   | Description                                                                                                                      |
|-------|-------------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------|
|    27 | NOTFULLENABLEMB13 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    26 | NEWMSGENABLEMB13  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    25 | NOTFULLENABLEMB12 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    24 | NEWMSGENABLEMB12  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    23 | NOTFULLENABLEMB11 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    22 | NEWMSGENABLEMB11  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    21 | NOTFULLENABLEMB10 | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    20 | NEWMSGENABLEMB10  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    19 | NOTFULLENABLEMB9  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    18 | NEWMSGENABLEMB9   | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    17 | NOTFULLENABLEMB8  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    16 | NEWMSGENABLEMB8   | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    15 | NOTFULLENABLEMB7  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    14 | NEWMSGENABLEMB7   | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    13 | NOTFULLENABLEMB6  | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |
|    12 | NEWMSGENABLEMB6   | R/W    | 0h      | Read value is current enable state for this interrupt. Write 1 disables the interrupt. Write 0 does nothing. Reset Source: rst_n |