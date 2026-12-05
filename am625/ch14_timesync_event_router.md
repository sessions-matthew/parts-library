<!-- image -->

[www.ti.com](https://www.ti.com/)

14.6.5 timesync\_event\_router

timesync\_event\_router 14.6.5.1 timesync\_event\_router Summaries

timesync\_event\_router Summaries

## Table 14-14837. TIMESYNC\_EVENT\_ROUTER\_INTR\_ROUTER\_CFG Registers, Base Address=00A4 0000h, Length=1024

| Offset   |   Length | Register Name                                    | TIMESYNC_EVENT_ROUTER0 Physical Address   |
|----------|----------|--------------------------------------------------|-------------------------------------------|
| 0h       |       32 | TIMESYNC_EVENT_ROUTER_INTR_ROUTER_CFG_PID        | 00A4 0000h                                |
| 4h       |       32 | TIMESYNC_EVENT_ROUTER_INTR_ROUTER_CFG_MU XCNTL_J | 00A4 0004h + formula                      |

14.6.5.2 timesync\_event\_router Registers

timesync\_event\_router Registers

## 14.6.5.2.1 TIMESYNC\_EVENT\_ROUTER\_INTR\_ROUTER\_CFG\_PID Register

## 14.6.5.2.1.1 TIMESYNC\_EVENT\_ROUTER\_INTR\_ROUTER\_CFG\_PID Register (Offset = 0h) [reset = 66948100h]

Identification register

Return to Summary Table

Table 14-14838. Instance Table

| Instance Name          | Physical Address   |
|------------------------|--------------------|
| TIMESYNC_EVENT_ROUTER0 | 00A4 0000h         |

## Figure 14-7360. TIMESYNC\_EVENT\_ROUTER\_INTR\_ROUTER\_CFG\_PID Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| SCHEME   | SCHEME   | BU       | BU       | FUNCTION | FUNCTION | FUNCTION | FUNCTION |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 1h       | 1h       | 2h       | 2h       | 694h     | 694h     | 694h     | 694h     |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| FUNCTION | FUNCTION | FUNCTION | FUNCTION | FUNCTION | FUNCTION | FUNCTION | FUNCTION |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 694h     | 694h     | 694h     | 694h     | 694h     | 694h     | 694h     | 694h     |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RTLVER   | RTLVER   | RTLVER   | RTLVER   | RTLVER   | MAJREV   | MAJREV   | MAJREV   |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 10h      | 10h      | 10h      | 10h      | 10h      | 1h       | 1h       | 1h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| CUSTOM   | CUSTOM   | MINREV   | MINREV   | MINREV   | MINREV   | MINREV   | MINREV   |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-14839. TIMESYNC\_EVENT\_ROUTER\_INTR\_ROUTER\_CFG\_PID Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                            |
|-------|----------|--------|---------|----------------------------------------|
| 31:30 | SCHEME   | R      | 1h      | scheme Reset Source: intr_rst_n        |
| 29:28 | BU       | R      | 2h      | bu Reset Source: intr_rst_n            |
| 27:16 | FUNCTION | R      | 694h    | function Reset Source: intr_rst_n      |
| 15:11 | RTLVER   | R      | 10h     | rtl version Reset Source: intr_rst_n   |
| 10:8  | MAJREV   | R      | 1h      | major version Reset Source: intr_rst_n |
| 7:6   | CUSTOM   | R      | 0h      | custom id Reset Source: intr_rst_n     |
| 5:0   | MINREV   | R      | 0h      | minor version Reset Source: intr_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.6.5.2.2 TIMESYNC\_EVENT\_ROUTER\_INTR\_ROUTER\_CFG\_MUXCNTL\_j Register

## 14.6.5.2.2.1 TIMESYNC\_EVENT\_ROUTER\_INTR\_ROUTER\_CFG\_MUXCNTL\_j Register (Offset = 4h) [reset = 0h]

Interrupt mux control register

Return to Summary Table

## Table 14-14840. Instance Table

| Instance Name          | Physical Address     |
|------------------------|----------------------|
| TIMESYNC_EVENT_ROUTER0 | 00A4 0004h + formula |

## Figure 14-7361. TIMESYNC\_EVENT\_ROUTER\_INTR\_ROUTER\_CFG\_MUXCNTL\_j Name Register

| 31       | 30       | 29          | 28       | 27         | 26       | 25        | 24       |
|----------|----------|-------------|----------|------------|----------|-----------|----------|
| RESERVED | RESERVED | RESERVED    | RESERVED | RESERVED   | RESERVED | RESERVED  | RESERVED |
| 22       | 22       | 22          | 22       | 22         | 22       | 22        | 22       |
| 21       | 21       | 21          | 21       | 21         | 21       | 21        | 21       |
| 23 20    | 19       | 18          | 17       | 16         |          |           |          |
| RESERVED |          |             |          | INT_ENABLE |          |           |          |
| NONE     |          |             |          |            |          |           |          |
| 0h 15    |          | 14          |          |            | 10       |           | 13       |
| 12       | 11       |             | 9        | 8          | RESERVED | NONE 0h 6 | 5        |
| 4        | 4        | 4           | 4        | 4          | 4        | 4         | 4        |
| 3        | 3        | 3           | 3        | 3          | 3        | 3         | 3        |
| 2        | 2        | 2           | 2        | 2          | 2        | 2         | 2        |
| 7 1      | 0        | RESERVED 0h | R/W      | MUX_CNTL   | NONE     |           | 0h       |

## Table 14-14841. TIMESYNC\_EVENT\_ROUTER\_INTR\_ROUTER\_CFG\_MUXCNTL\_j Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                      |
|-------|------------|--------|---------|------------------------------------------------------------------|
| 31:17 | RESERVED   | NONE   | 0h      | Reserved                                                         |
| 16    | INT_ENABLE | R/W    | 0h      | interrupt output enable for interrupt N Reset Source: intr_rst_n |
| 15:5  | RESERVED   | NONE   | 0h      | Reserved                                                         |
| 4:0   | MUX_CNTL   | R/W    | 0h      | Mux control for interrupt N Reset Source: intr_rst_n             |

## 14.7 DMA Controller Registers