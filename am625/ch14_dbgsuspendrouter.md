## 14.10.3 dbgsuspendrouter

## dbgsuspendrouter

14.10.3.1 dbgsuspendrouter Summaries

## dbgsuspendrouter Summaries

## Table 14-24262. DBGSUSPENDROUTER\_INTR\_ROUTER\_CFG Registers, Base Address=0007 3D30 0000h, Length=2048

| Offset   |   Length | Register Name                               | DBGSUSPENDROUTER0 Physical Address   |
|----------|----------|---------------------------------------------|--------------------------------------|
| 0h       |       32 | DBGSUSPENDROUTER_INTR_ROUTER_CFG_PID        | 0007 3D30 0000h                      |
| 4h       |       32 | DBGSUSPENDROUTER_INTR_ROUTER_CFG_MUXCNT L_J | 0007 3D30 0004h + formula            |

14.10.3.2 dbgsuspendrouter Registers

dbgsuspendrouter Registers

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.10.3.2.1 DBGSUSPENDROUTER\_INTR\_ROUTER\_CFG\_PID Register

## 14.10.3.2.1.1 DBGSUSPENDROUTER\_INTR\_ROUTER\_CFG\_PID Register (Offset = 0h) [reset = 66948100h]

Identification register

Return to Summary Table

Table 14-24263. Instance Table

| Instance Name     | Physical Address   |
|-------------------|--------------------|
| DBGSUSPENDROUTER0 | 0007 3D30 0000h    |

## Figure 14-11978. DBGSUSPENDROUTER\_INTR\_ROUTER\_CFG\_PID Name Register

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

## Table 14-24264. DBGSUSPENDROUTER\_INTR\_ROUTER\_CFG\_PID Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                            |
|-------|----------|--------|---------|----------------------------------------|
| 31:30 | SCHEME   | R      | 1h      | scheme Reset Source: intr_rst_n        |
| 29:28 | BU       | R      | 2h      | bu Reset Source: intr_rst_n            |
| 27:16 | FUNCTION | R      | 694h    | function Reset Source: intr_rst_n      |
| 15:11 | RTLVER   | R      | 10h     | rtl version Reset Source: intr_rst_n   |
| 10:8  | MAJREV   | R      | 1h      | major version Reset Source: intr_rst_n |
| 7:6   | CUSTOM   | R      | 0h      | custom id Reset Source: intr_rst_n     |
| 5:0   | MINREV   | R      | 0h      | minor version Reset Source: intr_rst_n |

## 14.10.3.2.2 DBGSUSPENDROUTER\_INTR\_ROUTER\_CFG\_MUXCNTL\_j Register

## 14.10.3.2.2.1 DBGSUSPENDROUTER\_INTR\_ROUTER\_CFG\_MUXCNTL\_j Register (Offset = 4h) [reset = 0h]

Interrupt mux control register

Return to Summary Table

## Table 14-24265. Instance Table

| Instance Name     | Physical Address          |
|-------------------|---------------------------|
| DBGSUSPENDROUTER0 | 0007 3D30 0004h + formula |

## Figure 14-11979. DBGSUSPENDROUTER\_INTR\_ROUTER\_CFG\_MUXCNTL\_j Name Register

| 31       | 30       | 29               | 28              | 27         | 26       | 25        | 24       |
|----------|----------|------------------|-----------------|------------|----------|-----------|----------|
| RESERVED | RESERVED | RESERVED         | RESERVED        | RESERVED   | RESERVED | RESERVED  | RESERVED |
| 22       | 22       | 22               | 22              | 22         | 22       | 22        | 22       |
| 21       | 21       | 21               | 21              | 21         | 21       | 21        | 21       |
| 23 20    | 19       | 18               | 17              | 16         |          |           |          |
| RESERVED |          |                  |                 | INT_ENABLE |          |           |          |
| NONE     |          |                  |                 | R/W        |          |           |          |
| 0h 15    |          | 14               |                 | 0h         |          |           | 13       |
| 12       | 11       | 10               | 9               | 8          | RESERVED | NONE 0h 6 | 5        |
| 4        | 4        | 4                | 4               | 4          | 4        | 4         | 4        |
| 3        | 3        | 3                | 3               | 3          | 3        | 3         | 3        |
| 2        | 2        | 2                | 2               | 2          | 2        | 2         | 2        |
| 7 1      | 0        | RESERVED NONE 0h | MUX_CNTL R/W 0h |            |          |           |          |

## Table 14-24266. DBGSUSPENDROUTER\_INTR\_ROUTER\_CFG\_MUXCNTL\_j Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                      |
|-------|------------|--------|---------|------------------------------------------------------------------|
| 31:17 | RESERVED   | NONE   | 0h      | Reserved                                                         |
| 16    | INT_ENABLE | R/W    | 0h      | interrupt output enable for interrupt N Reset Source: intr_rst_n |
| 15:5  | RESERVED   | NONE   | 0h      | Reserved                                                         |
| 4:0   | MUX_CNTL   | R/W    | 0h      | Mux control for interrupt N Reset Source: intr_rst_n             |

<!-- image -->