<!-- image -->

[www.ti.com](https://www.ti.com/)

14.6.3 mcu\_gpiomux\_introuter

## mcu\_gpiomux\_introuter

14.6.3.1 mcu\_gpiomux\_introuter Summaries

mcu\_gpiomux\_introuter Summaries

Table 14-14827. MCU\_GPIOMUX\_INTROUTER\_INTR\_ROUTER\_CFG Registers, Base Address=0421 0000h, Length=512

| Offset   |   Length | Register Name                                    | WKUP_MCU_GPIOMUX_INTROUTER0 Physical Address   |
|----------|----------|--------------------------------------------------|------------------------------------------------|
| 0h       |       32 | MCU_GPIOMUX_INTROUTER_INTR_ROUTER_CFG_PID        | 0421 0000h                                     |
| 4h       |       32 | MCU_GPIOMUX_INTROUTER_INTR_ROUTER_CFG_MU XCNTL_J | 0421 0004h + formula                           |

14.6.3.2 mcu\_gpiomux\_introuter Registers

mcu\_gpiomux\_introuter Registers

## 14.6.3.2.1 MCU\_GPIOMUX\_INTROUTER\_INTR\_ROUTER\_CFG\_PID Register

## 14.6.3.2.1.1 MCU\_GPIOMUX\_INTROUTER\_INTR\_ROUTER\_CFG\_PID Register (Offset = 0h) [reset = 66948100h]

Identification register

Return to Summary Table

Table 14-14828. Instance Table

| Instance Name                | Physical Address   |
|------------------------------|--------------------|
| WKUP_MCU_GPIOMUX_INTRO UTER0 | 0421 0000h         |

Figure 14-7356. MCU\_GPIOMUX\_INTROUTER\_INTR\_ROUTER\_CFG\_PID Name Register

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

## Table 14-14829. MCU\_GPIOMUX\_INTROUTER\_INTR\_ROUTER\_CFG\_PID Register Field Descriptions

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

## 14.6.3.2.2 MCU\_GPIOMUX\_INTROUTER\_INTR\_ROUTER\_CFG\_MUXCNTL\_j Register

## 14.6.3.2.2.1 MCU\_GPIOMUX\_INTROUTER\_INTR\_ROUTER\_CFG\_MUXCNTL\_j Register (Offset = 4h) [reset = 0h]

Interrupt mux control register

Return to Summary Table

## Table 14-14830. Instance Table

| Instance Name                | Physical Address     |
|------------------------------|----------------------|
| WKUP_MCU_GPIOMUX_INTRO UTER0 | 0421 0004h + formula |

## Figure 14-7357. MCU\_GPIOMUX\_INTROUTER\_INTR\_ROUTER\_CFG\_MUXCNTL\_j Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24         |
|----------|----------|----------|----------|----------|----------|----------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16         |
|          |          |          | RESERVED |          |          |          | INT_ENABLE |
|          |          |          | NONE     |          |          |          | R/W        |
|          |          |          | 0h       |          |          |          | 0h         |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0          |
|          | RESERVED |          |          |          | MUX_CNTL |          |            |
|          | NONE     |          |          |          | R/W      |          |            |
|          | 0h       |          |          |          | 0h       |          |            |

## Table 14-14831. MCU\_GPIOMUX\_INTROUTER\_INTR\_ROUTER\_CFG\_MUXCNTL\_j Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                      |
|-------|------------|--------|---------|------------------------------------------------------------------|
| 31:17 | RESERVED   | NONE   | 0h      | Reserved                                                         |
| 16    | INT_ENABLE | R/W    | 0h      | interrupt output enable for interrupt N Reset Source: intr_rst_n |
| 15:5  | RESERVED   | NONE   | 0h      | Reserved                                                         |
| 4:0   | MUX_CNTL   | R/W    | 0h      | Mux control for interrupt N Reset Source: intr_rst_n             |