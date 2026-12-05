## 14.3.2.3.2.19 RAT\_REGION\_TRANS\_U\_j Register

## 14.3.2.3.2.19.1 RAT\_REGION\_TRANS\_U\_j Register (Offset = Ch) [reset = 0h]

The Translated Upper Address Bits for Region a

Return to Summary Table

Table 14-9035. Instance Table

| Instance Name    | Physical Address     |
|------------------|----------------------|
| MCU_M4FSS0_RAT_0 | 05FF 000Ch + formula |

## Figure 14-4478. RAT\_REGION\_TRANS\_U\_j Name Register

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

## Table 14-9036. RAT\_REGION\_TRANS\_U\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                            |
|-------|----------|--------|---------|------------------------------------------------------------------------|
| 31:4  | RESERVED | NONE   | 0h      | Reserved                                                               |
| 3:0   | UPPER    | R/W    | 0h      | Translated Upper Address Bits for the Region Reset Source: mod_g_rst_n |

## 14.3.3 R5FSS Registers

<!-- image -->

<!-- image -->

## 14.3.3.1 R5FSS\_COMMON0

## R5FSS\_COMMON0

14.3.3.1.1 R5FSS\_COMMON0 Summaries

## R5FSS\_COMMON0 Summaries

Table 14-9037. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS Registers, Base Address=3C01 8000h, Length=256

| Offset   |   Length | Register Name                                                             | WKUP_R5FSS0_COMMON0 Physical Address   |
|----------|----------|---------------------------------------------------------------------------|----------------------------------------|
| 0h       |       32 | R5FSS_COMMON0_EVNT_BUS_VBUSP_MMRS_DISABL E_CR                             | 3C01 8000h                             |
| 4h       |       32 | R5FSS_COMMON0_EVNT_BUS_VBUSP_MMRS_PULSA R_CPU0_EVNT_BUS_SB_ERR_CNT_STATUS | 3C01 8004h                             |
| 8h       |       32 | R5FSS_COMMON0_EVNT_BUS_VBUSP_MMRS_PULSA R_CPU1_EVNT_BUS_SB_ERR_CNT_STATUS | 3C01 8008h                             |
| Ch       |       32 | R5FSS_COMMON0_EVNT_BUS_VBUSP_MMRS_PULSA R_CPU0_EVNT_BUS_MB_ERR_CNT_STATUS | 3C01 800Ch                             |
| 10h      |       32 | R5FSS_COMMON0_EVNT_BUS_VBUSP_MMRS_PULSA R_CPU1_EVNT_BUS_MB_ERR_CNT_STATUS | 3C01 8010h                             |
| 14h      |       32 | R5FSS_COMMON0_EVNT_BUS_VBUSP_MMRS_PULSA R_EVNT_BUS_ESM_STATUS             | 3C01 8014h                             |
| 18h      |       32 | R5FSS_COMMON0_EVNT_BUS_VBUSP_MMRS_PULSA R_EVNT_BUS_ESM_SET                | 3C01 8018h                             |
| 1Ch      |       32 | R5FSS_COMMON0_EVNT_BUS_VBUSP_MMRS_PULSA R_EVNT_BUS_ESM_CLR                | 3C01 801Ch                             |
| 20h      |       32 | R5FSS_COMMON0_EVNT_BUS_VBUSP_MMRS_PULSA R_EVNT_BUS_MASK_ESM_SET           | 3C01 8020h                             |
| 24h      |       32 | R5FSS_COMMON0_EVNT_BUS_VBUSP_MMRS_PULSA R_EVNT_BUS_MASK_ESM_CLR           | 3C01 8024h                             |
| 40h      |       32 | R5FSS_COMMON0_EVNT_BUS_VBUSP_MMRS_PULSA R_EVT_BUS_REVID                   | 3C01 8040h                             |

Table 14-9038. ECC\_AGGR Registers, Base Address=3F00 D000h, Length=1024

| Offset   |   Length | Register Name                | WKUP_R5FSS0_COMMON0 Physical Address   |
|----------|----------|------------------------------|----------------------------------------|
| 0h       |       32 | ECC_AGGR_REV                 | 3F00 D000h                             |
| 8h       |       32 | ECC_AGGR_VECTOR              | 3F00 D008h                             |
| Ch       |       32 | ECC_AGGR_STAT                | 3F00 D00Ch                             |
| 10h      |       32 | ECC_AGGR_RESERVED_SVBUS_J    | 3F00 D010h + formula                   |
| 3Ch      |       32 | ECC_AGGR_SEC_EOI_REG         | 3F00 D03Ch                             |
| 40h      |       32 | ECC_AGGR_SEC_STATUS_REG0     | 3F00 D040h                             |
| 80h      |       32 | ECC_AGGR_SEC_ENABLE_SET_REG0 | 3F00 D080h                             |
| C0h      |       32 | ECC_AGGR_SEC_ENABLE_CLR_REG0 | 3F00 D0C0h                             |
| 13Ch     |       32 | ECC_AGGR_DED_EOI_REG         | 3F00 D13Ch                             |
| 140h     |       32 | ECC_AGGR_DED_STATUS_REG0     | 3F00 D140h                             |
| 180h     |       32 | ECC_AGGR_DED_ENABLE_SET_REG0 | 3F00 D180h                             |
| 1C0h     |       32 | ECC_AGGR_DED_ENABLE_CLR_REG0 | 3F00 D1C0h                             |
| 200h     |       32 | ECC_AGGR_AGGR_ENABLE_SET     | 3F00 D200h                             |
| 204h     |       32 | ECC_AGGR_AGGR_ENABLE_CLR     | 3F00 D204h                             |

<!-- image -->

## Table 14-9038. ECC\_AGGR Registers, Base Address=3F00 D000h, Length=1024 (continued)

| Offset   |   Length | Register Name            | WKUP_R5FSS0_COMMON0 Physical Address   |
|----------|----------|--------------------------|----------------------------------------|
| 208h     |       32 | ECC_AGGR_AGGR_STATUS_SET | 3F00 D208h                             |
| 20Ch     |       32 | ECC_AGGR_AGGR_STATUS_CLR | 3F00 D20Ch                             |

14.3.3.1.2 R5FSS\_COMMON0 Registers

R5FSS\_COMMON0 Registers

<!-- image -->

## 14.3.3.1.2.1 R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_DISABLE\_CR Register

## 14.3.3.1.2.1.1 R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_DISABLE\_CR Register (Offset = 0h) [reset = 0h]

This register contains config bits to enable or disable change requests added to the IP

Return to Summary Table

Table 14-9039. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3C01 8000h         |

## Figure 14-4479. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_DISABLE\_CR Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24                          |
|----------|----------|----------|----------|----------|----------|----------|-----------------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                          |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16                          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                          |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8                           |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                          |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0                           |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | COMBINE_TC M_LOCKSTEP _MODE |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W                         |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                          |

## Table 14-9040. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_DISABLE\_CR Register Field Descriptions

| Bit   | Field                      | Type   | Reset   | Description                                                                              |
|-------|----------------------------|--------|---------|------------------------------------------------------------------------------------------|
| 31:1  | RESERVED                   | NONE   | 0h      | Reserved                                                                                 |
| 0     | COMBINE_TCM_LOCKS TEP_MODE | R/W    | 0h      | this bit disables the CR logic to combine TCM in lockstep mode Reset Source: mod_g_rst_n |

Table 14-9041. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3C01 8004h         |

## R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_CPU0\_EVNT\_BUS\_SB\_ERR\_CNT\_STATUS

Figure 14-4480. Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  |
| NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | EVNT_BUS8 | EVNT_BUS8 |
| NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
| EVNT_BUS7 | EVNT_BUS7 | EVNT_BUS6 | EVNT_BUS6 | EVNT_BUS5 | EVNT_BUS5 | EVNT_BUS4 | EVNT_BUS4 |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| EVNT_BUS3 | EVNT_BUS3 | EVNT_BUS2 | EVNT_BUS2 | EVNT_BUS1 | EVNT_BUS1 | EVNT_BUS0 | EVNT_BUS0 |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

Table 14-9042. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_CPU0\_EVNT\_BUS\_SB\_ERR\_CNT\_STATUS Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                    |
|-------|-----------|--------|---------|------------------------------------------------------------------------------------------------|
| 31:18 | RESERVED  | NONE   | 0h      | Reserved                                                                                       |
| 17:16 | EVNT_BUS8 | R      | 0h      | Status bits showing the PULSAR CPU0 EVNT 8 single bit error counter. Reset Source: mod_g_rst_n |
| 15:14 | EVNT_BUS7 | R      | 0h      | Status bits showing the PULSAR CPU0 EVNT 7 single bit error counter. Reset Source: mod_g_rst_n |
| 13:12 | EVNT_BUS6 | R      | 0h      | Status bits showing the PULSAR CPU0 EVNT 6 single bit error counter. Reset Source: mod_g_rst_n |
| 11:10 | EVNT_BUS5 | R      | 0h      | Status bits showing the PULSAR CPU0 EVNT 5 single bit error counter. Reset Source: mod_g_rst_n |

<!-- image -->

14.3.3.1.2.2 R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_CPU0\_EVNT\_BUS\_SB\_ERR\_CNT\_STATUS Register

14.3.3.1.2.2.1

## R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_CPU0\_EVNT\_BUS\_SB\_ERR\_CNT\_STATUS Register (Offset = 4h) [reset = 0h]

Status bits showing the PULSAR CPU0 EVNT\_BUS single bit error counters

Return to Summary Table

<!-- image -->

## R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_CPU0\_EVNT\_BUS\_SB\_ERR\_CNT\_STATUS

## Table 14-9042. Register Field Descriptions (continued)

| Bit   | Field     | Type   | Reset   | Description                                                                                    |
|-------|-----------|--------|---------|------------------------------------------------------------------------------------------------|
| 9:8   | EVNT_BUS4 | R      | 0h      | Status bits showing the PULSAR CPU0 EVNT 4 single bit error counter. Reset Source: mod_g_rst_n |
| 7:6   | EVNT_BUS3 | R      | 0h      | Status bits showing the PULSAR CPU0 EVNT 3 single bit error counter. Reset Source: mod_g_rst_n |
| 5:4   | EVNT_BUS2 | R      | 0h      | Status bits showing the PULSAR CPU0 EVNT 2 single bit error counter. Reset Source: mod_g_rst_n |
| 3:2   | EVNT_BUS1 | R      | 0h      | Status bits showing the PULSAR CPU0 EVNT 1 single bit error counter. Reset Source: mod_g_rst_n |
| 1:0   | EVNT_BUS0 | R      | 0h      | Status bits showing the PULSAR CPU0 EVNT 0 single bit error counter. Reset Source: mod_g_rst_n |

## Table 14-9043. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3C01 8008h         |

Figure 14-4481. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_CPU1\_EVNT\_BUS\_SB\_ERR\_CNT\_STATUS Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  |
| NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | EVNT_BUS8 | EVNT_BUS8 |
| NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
| EVNT_BUS7 | EVNT_BUS7 | EVNT_BUS6 | EVNT_BUS6 | EVNT_BUS5 | EVNT_BUS5 | EVNT_BUS4 | EVNT_BUS4 |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| EVNT_BUS3 | EVNT_BUS3 | EVNT_BUS2 | EVNT_BUS2 | EVNT_BUS1 | EVNT_BUS1 | EVNT_BUS0 | EVNT_BUS0 |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

Table 14-9044. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_CPU1\_EVNT\_BUS\_SB\_ERR\_CNT\_STATUS Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                    |
|-------|-----------|--------|---------|------------------------------------------------------------------------------------------------|
| 31:18 | RESERVED  | NONE   | 0h      | Reserved                                                                                       |
| 17:16 | EVNT_BUS8 | R      | 0h      | Status bits showing the PULSAR CPU1 EVNT 8 single bit error counter. Reset Source: mod_g_rst_n |
| 15:14 | EVNT_BUS7 | R      | 0h      | Status bits showing the PULSAR CPU1 EVNT 7 single bit error counter. Reset Source: mod_g_rst_n |
| 13:12 | EVNT_BUS6 | R      | 0h      | Status bits showing the PULSAR CPU1 EVNT 6 single bit error counter. Reset Source: mod_g_rst_n |
| 11:10 | EVNT_BUS5 | R      | 0h      | Status bits showing the PULSAR CPU1 EVNT 5 single bit error counter. Reset Source: mod_g_rst_n |

<!-- image -->

14.3.3.1.2.3 R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_CPU1\_EVNT\_BUS\_SB\_ERR\_CNT\_STATUS Register

14.3.3.1.2.3.1

## R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_CPU1\_EVNT\_BUS\_SB\_ERR\_CNT\_STATUS Register (Offset = 8h) [reset = 0h]

Status bits showing the PULSAR CPU1 EVNT\_BUS single bit error counters

Return to Summary Table

<!-- image -->

## R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_CPU1\_EVNT\_BUS\_SB\_ERR\_CNT\_STATUS

## Table 14-9044. Register Field Descriptions (continued)

| Bit   | Field     | Type   | Reset   | Description                                                                                    |
|-------|-----------|--------|---------|------------------------------------------------------------------------------------------------|
| 9:8   | EVNT_BUS4 | R      | 0h      | Status bits showing the PULSAR CPU1 EVNT 4 single bit error counter. Reset Source: mod_g_rst_n |
| 7:6   | EVNT_BUS3 | R      | 0h      | Status bits showing the PULSAR CPU1 EVNT 3 single bit error counter. Reset Source: mod_g_rst_n |
| 5:4   | EVNT_BUS2 | R      | 0h      | Status bits showing the PULSAR CPU1 EVNT 2 single bit error counter. Reset Source: mod_g_rst_n |
| 3:2   | EVNT_BUS1 | R      | 0h      | Status bits showing the PULSAR CPU1 EVNT 1 single bit error counter. Reset Source: mod_g_rst_n |
| 1:0   | EVNT_BUS0 | R      | 0h      | Status bits showing the PULSAR CPU1 EVNT 0 single bit error counter. Reset Source: mod_g_rst_n |

Table 14-9045. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3C01 800Ch         |

Figure 14-4482. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_CPU0\_EVNT\_BUS\_MB\_ERR\_CNT\_STATUS Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  |
| NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  |
| NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
| RESERVED  | RESERVED  | EVNT_BUS6 | EVNT_BUS6 | EVNT_BUS5 | EVNT_BUS5 | EVNT_BUS4 | EVNT_BUS4 |
| NONE      | NONE      | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| EVNT_BUS3 | EVNT_BUS3 | EVNT_BUS2 | EVNT_BUS2 | EVNT_BUS1 | EVNT_BUS1 | EVNT_BUS0 | EVNT_BUS0 |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

Table 14-9046. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_CPU0\_EVNT\_BUS\_MB\_ERR\_CNT\_STATUS Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                   |
|-------|-----------|--------|---------|-----------------------------------------------------------------------------------------------|
| 31:14 | RESERVED  | NONE   | 0h      | Reserved                                                                                      |
| 13:12 | EVNT_BUS6 | R      | 0h      | Status bits showing the PULSAR CPU0 EVNT 6 multi bit error counter. Reset Source: mod_g_rst_n |
| 11:10 | EVNT_BUS5 | R      | 0h      | Status bits showing the PULSAR CPU0 EVNT 5 multi bit error counter. Reset Source: mod_g_rst_n |
| 9:8   | EVNT_BUS4 | R      | 0h      | Status bits showing the PULSAR CPU0 EVNT 4 multi bit error counter. Reset Source: mod_g_rst_n |
| 7:6   | EVNT_BUS3 | R      | 0h      | Status bits showing the PULSAR CPU0 EVNT 3 multi bit error counter. Reset Source: mod_g_rst_n |

<!-- image -->

14.3.3.1.2.4 R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_CPU0\_EVNT\_BUS\_MB\_ERR\_CNT\_STATUS Register

14.3.3.1.2.4.1

## R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_CPU0\_EVNT\_BUS\_MB\_ERR\_CNT\_STATUS Register (Offset = Ch) [reset = 0h]

Status bits showing the PULSAR CPU0 EVNT\_BUS multi bit error counters

Return to Summary Table

<!-- image -->

## R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_CPU0\_EVNT\_BUS\_MB\_ERR\_CNT\_STATUS

## Table 14-9046. Register Field Descriptions (continued)

| Bit   | Field     | Type   | Reset   | Description                                                                                   |
|-------|-----------|--------|---------|-----------------------------------------------------------------------------------------------|
| 5:4   | EVNT_BUS2 | R      | 0h      | Status bits showing the PULSAR CPU0 EVNT 2 multi bit error counter. Reset Source: mod_g_rst_n |
| 3:2   | EVNT_BUS1 | R      | 0h      | Status bits showing the PULSAR CPU0 EVNT 1 multi bit error counter. Reset Source: mod_g_rst_n |
| 1:0   | EVNT_BUS0 | R      | 0h      | Status bits showing the PULSAR CPU0 EVNT 0 multi bit error counter. Reset Source: mod_g_rst_n |

Table 14-9047. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3C01 8010h         |

Figure 14-4483.

## R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_CPU1\_EVNT\_BUS\_MB\_ERR\_CNT\_STATUS Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  |
| NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  |
| NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
| RESERVED  | RESERVED  | EVNT_BUS6 | EVNT_BUS6 | EVNT_BUS5 | EVNT_BUS5 | EVNT_BUS4 | EVNT_BUS4 |
| NONE      | NONE      | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| EVNT_BUS3 | EVNT_BUS3 | EVNT_BUS2 | EVNT_BUS2 | EVNT_BUS1 | EVNT_BUS1 | EVNT_BUS0 | EVNT_BUS0 |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

Table 14-9048. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_CPU1\_EVNT\_BUS\_MB\_ERR\_CNT\_STATUS Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                   |
|-------|-----------|--------|---------|-----------------------------------------------------------------------------------------------|
| 31:14 | RESERVED  | NONE   | 0h      | Reserved                                                                                      |
| 13:12 | EVNT_BUS6 | R      | 0h      | Status bits showing the PULSAR CPU1 EVNT 6 multi bit error counter. Reset Source: mod_g_rst_n |
| 11:10 | EVNT_BUS5 | R      | 0h      | Status bits showing the PULSAR CPU1 EVNT 5 multi bit error counter. Reset Source: mod_g_rst_n |
| 9:8   | EVNT_BUS4 | R      | 0h      | Status bits showing the PULSAR CPU1 EVNT 4 multi bit error counter. Reset Source: mod_g_rst_n |
| 7:6   | EVNT_BUS3 | R      | 0h      | Status bits showing the PULSAR CPU1 EVNT 3 multi bit error counter. Reset Source: mod_g_rst_n |

<!-- image -->

14.3.3.1.2.5 R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_CPU1\_EVNT\_BUS\_MB\_ERR\_CNT\_STATUS Register

14.3.3.1.2.5.1

## R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_CPU1\_EVNT\_BUS\_MB\_ERR\_CNT\_STATUS Register (Offset = 10h) [reset = 0h]

Status bits showing the PULSAR CPU1 EVNT\_BUS multi bit error counters

Return to Summary Table

<!-- image -->

## R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_CPU1\_EVNT\_BUS\_MB\_ERR\_CNT\_STATUS

## Table 14-9048. Register Field Descriptions (continued)

| Bit   | Field     | Type   | Reset   | Description                                                                                   |
|-------|-----------|--------|---------|-----------------------------------------------------------------------------------------------|
| 5:4   | EVNT_BUS2 | R      | 0h      | Status bits showing the PULSAR CPU1 EVNT 2 multi bit error counter. Reset Source: mod_g_rst_n |
| 3:2   | EVNT_BUS1 | R      | 0h      | Status bits showing the PULSAR CPU1 EVNT 1 multi bit error counter. Reset Source: mod_g_rst_n |
| 1:0   | EVNT_BUS0 | R      | 0h      | Status bits showing the PULSAR CPU1 EVNT 0 multi bit error counter. Reset Source: mod_g_rst_n |

<!-- image -->

14.3.3.1.2.6 R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVNT\_BUS\_ESM\_STATUS Register

## 14.3.3.1.2.6.1 R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVNT\_BUS\_ESM\_STATUS Register (Offset = 14h) [reset = 0h]

ESM status bits for the PULSAR EVNT BUS

Return to Summary Table

Table 14-9049. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3C01 8014h         |

Figure 14-4484. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVNT\_BUS\_ESM\_STATUS Name Register

| 31       | 30       | 29       | 28       | 27                        | 26                     | 25                        | 24                     |
|----------|----------|----------|----------|---------------------------|------------------------|---------------------------|------------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED               | RESERVED                  | RESERVED               |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                   | NONE                      | NONE                   |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                     | 0h                        | 0h                     |
| 23       | 22       | 21       | 20       | 19                        | 18                     | 17                        | 16                     |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED               | RESERVED                  | RESERVED               |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                   | NONE                      | NONE                   |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                     | 0h                        | 0h                     |
| 15       | 14       | 13       | 12       | 11                        | 10                     | 9                         | 8                      |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED               | RESERVED                  | RESERVED               |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                   | NONE                      | NONE                   |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                     | 0h                        | 0h                     |
| 7        | 6        | 5        | 4        | 3                         | 2                      | 1                         | 0                      |
|          | RESERVED |          |          | CPU1_MULTIP LE_BIT_ERRO R | CPU1_SINGLE _BIT_ERROR | CPU0_MULTIP LE_BIT_ERRO R | CPU0_SINGLE _BIT_ERROR |
|          | NONE     |          |          | R                         | R                      | R                         | R                      |
|          | 0h       |          |          | 0h                        | 0h                     | 0h                        | 0h                     |

## Table 14-9050. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVNT\_BUS\_ESM\_STATUS Register Field Descriptions

| Bit   | Field                    | Type   | Reset   | Description                                                                  |
|-------|--------------------------|--------|---------|------------------------------------------------------------------------------|
| 31:4  | RESERVED                 | NONE   | 0h      | Reserved                                                                     |
| 3     | CPU1_MULTIPLE_BIT_E RROR | R      | 0h      | ESM status of CPU1 multiple bit errors on EVNT BUS Reset Source: mod_g_rst_n |
| 2     | CPU1_SINGLE_BIT_ERR OR   | R      | 0h      | ESM status of CPU1 single bit errors on EVNT BUS Reset Source: mod_g_rst_n   |
| 1     | CPU0_MULTIPLE_BIT_E RROR | R      | 0h      | ESM status of CPU0 multiple bit errors on EVNT BUS Reset Source: mod_g_rst_n |
| 0     | CPU0_SINGLE_BIT_ERR OR   | R      | 0h      | ESM status of CPU0 single bit errors on EVNT BUS Reset Source: mod_g_rst_n   |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.3.3.1.2.7 R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVNT\_BUS\_ESM\_SET Register

## 14.3.3.1.2.7.1 R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVNT\_BUS\_ESM\_SET Register (Offset = 18h) [reset = 0h]

SET the PULSAR EVNT BUS ESM events

Return to Summary Table

Table 14-9051. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3C01 8018h         |

## Figure 14-4485. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVNT\_BUS\_ESM\_SET Name Register

| 31       | 30       | 29       | 28       | 27                        | 26                     | 25                        | 24                     |
|----------|----------|----------|----------|---------------------------|------------------------|---------------------------|------------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED               | RESERVED                  | RESERVED               |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                   | NONE                      | NONE                   |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                     | 0h                        | 0h                     |
| 23       | 22       | 21       | 20       | 19                        | 18                     | 17                        | 16                     |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED               | RESERVED                  | RESERVED               |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                   | NONE                      | NONE                   |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                     | 0h                        | 0h                     |
| 15       | 14       | 13       | 12       | 11                        | 10                     | 9                         | 8                      |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED               | RESERVED                  | RESERVED               |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                   | NONE                      | NONE                   |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                     | 0h                        | 0h                     |
| 7        | 6        | 5        | 4        | 3                         | 2                      | 1                         | 0                      |
|          | RESERVED |          |          | CPU1_MULTIP LE_BIT_ERRO R | CPU1_SINGLE _BIT_ERROR | CPU0_MULTIP LE_BIT_ERRO R | CPU0_SINGLE _BIT_ERROR |
|          | NONE     |          |          | R/W1TS                    | R/W1TS                 | R/W1TS                    | R/W1TS                 |
|          | 0h       |          |          | 0h                        | 0h                     | 0h                        | 0h                     |

## Table 14-9052. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVNT\_BUS\_ESM\_SET Register Field Descriptions

| Bit   | Field                    | Type   | Reset   | Description                                                      |
|-------|--------------------------|--------|---------|------------------------------------------------------------------|
| 31:4  | RESERVED                 | NONE   | 0h      | Reserved                                                         |
| 3     | CPU1_MULTIPLE_BIT_E RROR | R/W1TS | 0h      | SET CPU1 multiple bit errors ESM event Reset Source: mod_g_rst_n |
| 2     | CPU1_SINGLE_BIT_ERR OR   | R/W1TS | 0h      | SET CPU1 single bit errors ESM event Reset Source: mod_g_rst_n   |
| 1     | CPU0_MULTIPLE_BIT_E RROR | R/W1TS | 0h      | SET CPU0 multiple bit error ESM event Reset Source: mod_g_rst_n  |
| 0     | CPU0_SINGLE_BIT_ERR OR   | R/W1TS | 0h      | SET CPU0 single bit error ESM event Reset Source: mod_g_rst_n    |

<!-- image -->

14.3.3.1.2.8 R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVNT\_BUS\_ESM\_CLR Register

## 14.3.3.1.2.8.1 R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVNT\_BUS\_ESM\_CLR Register (Offset = 1Ch) [reset = 0h]

RESET the PULSAR EVNT BUS ESM events

Return to Summary Table

Table 14-9053. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3C01 801Ch         |

## Figure 14-4486. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVNT\_BUS\_ESM\_CLR Name

Register

| 31                            | 30                            | 29                            | 28                            | 27                            | 26                            | 25                            | 24                          |
|-------------------------------|-------------------------------|-------------------------------|-------------------------------|-------------------------------|-------------------------------|-------------------------------|-----------------------------|
| CPU1_EB6_MU LTIPLE_BIT_E RROR | CPU1_EB5_MU LTIPLE_BIT_E RROR | CPU1_EB4_MU LTIPLE_BIT_E RROR | CPU1_EB3_MU LTIPLE_BIT_E RROR | CPU1_EB2_MU LTIPLE_BIT_E RROR | CPU1_EB1_MU LTIPLE_BIT_E RROR | CPU1_EB0_MU LTIPLE_BIT_E RROR | CPU1_EB8_SI NGLE_BIT_ER ROR |
| R/W1TD                        | R/W1TD                        | R/W1TD                        | R/W1TD                        | R/W1TD                        | R/W1TD                        | R/W1TD                        | R/W1TD                      |
| 0h                            | 0h                            | 0h                            | 0h                            | 0h                            | 0h                            | 0h                            | 0h                          |
| 23                            | 22                            | 21                            | 20                            | 19                            | 18                            | 17                            | 16                          |
| CPU1_EB7_SI NGLE_BIT_ER ROR   | CPU1_EB6_SI NGLE_BIT_ER ROR   | CPU1_EB5_SI NGLE_BIT_ER ROR   | CPU1_EB4_SI NGLE_BIT_ER ROR   | CPU1_EB3_SI NGLE_BIT_ER ROR   | CPU1_EB2_SI NGLE_BIT_ER ROR   | CPU1_EB1_SI NGLE_BIT_ER ROR   | CPU1_EB0_SI NGLE_BIT_ER ROR |
| R/W1TD                        | R/W1TD                        | R/W1TD                        | R/W1TD                        | R/W1TD                        | R/W1TD                        | R/W1TD                        | R/W1TD                      |
| 0h                            | 0h                            | 0h                            | 0h                            | 0h                            | 0h                            | 0h                            | 0h                          |
| 15                            | 14                            | 13                            | 12                            | 11                            | 10                            | 9                             | 8                           |
| CPU0_EB6_MU LTIPLE_BIT_E RROR | CPU0_EB5_MU LTIPLE_BIT_E RROR | CPU0_EB4_MU LTIPLE_BIT_E RROR | CPU0_EB3_MU LTIPLE_BIT_E RROR | CPU0_EB2_MU LTIPLE_BIT_E RROR | CPU0_EB1_MU LTIPLE_BIT_E RROR | CPU0_EB0_MU LTIPLE_BIT_E RROR | CPU0_EB8_SI NGLE_BIT_ER ROR |
| R/W1TD                        | R/W1TD                        | R/W1TD                        | R/W1TD                        | R/W1TD                        | R/W1TD                        | R/W1TD                        | R/W1TD                      |
| 0h                            | 0h                            | 0h                            | 0h                            | 0h                            | 0h                            | 0h                            | 0h                          |
| 7                             | 6                             | 5                             | 4                             | 3                             | 2                             | 1                             | 0                           |
| CPU0_EB7_SI NGLE_BIT_ER ROR   | CPU0_EB6_SI NGLE_BIT_ER ROR   | CPU0_EB5_SI NGLE_BIT_ER ROR   | CPU0_EB4_SI NGLE_BIT_ER ROR   | CPU0_EB3_SI NGLE_BIT_ER ROR   | CPU0_EB2_SI NGLE_BIT_ER ROR   | CPU0_EB1_SI NGLE_BIT_ER ROR   | CPU0_EB0_SI NGLE_BIT_ER ROR |
| R/W1TD                        | R/W1TD                        | R/W1TD                        | R/W1TD                        | R/W1TD                        | R/W1TD                        | R/W1TD                        | R/W1TD                      |
| 0h                            | 0h                            | 0h                            | 0h                            | 0h                            | 0h                            | 0h                            | 0h                          |

## Table 14-9054. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVNT\_BUS\_ESM\_CLR Register Field Descriptions

|   Bit | Field                        | Type   | Reset   | Description                                                                      |
|-------|------------------------------|--------|---------|----------------------------------------------------------------------------------|
|    31 | CPU1_EB6_MULTIPLE_B IT_ERROR | R/W1TD | 0h      | Decrement CPU1 Event Bus 31 MULTIPLE BIT Error Counter Reset Source: mod_g_rst_n |
|    30 | CPU1_EB5_MULTIPLE_B IT_ERROR | R/W1TD | 0h      | Decrement CPU1 Event Bus 30 MULTIPLE BIT Error Counter Reset Source: mod_g_rst_n |
|    29 | CPU1_EB4_MULTIPLE_B IT_ERROR | R/W1TD | 0h      | Decrement CPU1 Event Bus 29 MULTIPLE BIT Error Counter Reset Source: mod_g_rst_n |
|    28 | CPU1_EB3_MULTIPLE_B IT_ERROR | R/W1TD | 0h      | Decrement CPU1 Event Bus 28 MULTIPLE BIT Error Counter Reset Source: mod_g_rst_n |
|    27 | CPU1_EB2_MULTIPLE_B IT_ERROR | R/W1TD | 0h      | Decrement CPU1 Event Bus 27 MULTIPLE BIT Error Counter Reset Source: mod_g_rst_n |

<!-- image -->

## Table 14-9054. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVNT\_BUS\_ESM\_CLR Register Field Descriptions (continued)

|   Bit | Field                        | Type   | Reset   | Description                                                                      |
|-------|------------------------------|--------|---------|----------------------------------------------------------------------------------|
|    26 | CPU1_EB1_MULTIPLE_B IT_ERROR | R/W1TD | 0h      | Decrement CPU1 Event Bus 26 MULTIPLE BIT Error Counter Reset Source: mod_g_rst_n |
|    25 | CPU1_EB0_MULTIPLE_B IT_ERROR | R/W1TD | 0h      | Decrement CPU1 Event Bus 25 MULTIPLE BIT Error Counter Reset Source: mod_g_rst_n |
|    24 | CPU1_EB8_SINGLE_BIT _ERROR   | R/W1TD | 0h      | Decrement CPU1 Event Bus 24 SINGLE BIT Error Counter Reset Source: mod_g_rst_n   |
|    23 | CPU1_EB7_SINGLE_BIT _ERROR   | R/W1TD | 0h      | Decrement CPU1 Event Bus 23 SINGLE BIT Error Counter Reset Source: mod_g_rst_n   |
|    22 | CPU1_EB6_SINGLE_BIT _ERROR   | R/W1TD | 0h      | Decrement CPU1 Event Bus 22 SINGLE BIT Error Counter Reset Source: mod_g_rst_n   |
|    21 | CPU1_EB5_SINGLE_BIT _ERROR   | R/W1TD | 0h      | Decrement CPU1 Event Bus 21 SINGLE BIT Error Counter Reset Source: mod_g_rst_n   |
|    20 | CPU1_EB4_SINGLE_BIT _ERROR   | R/W1TD | 0h      | Decrement CPU1 Event Bus 20 SINGLE BIT Error Counter Reset Source: mod_g_rst_n   |
|    19 | CPU1_EB3_SINGLE_BIT _ERROR   | R/W1TD | 0h      | Decrement CPU1 Event Bus 19 SINGLE BIT Error Counter Reset Source: mod_g_rst_n   |
|    18 | CPU1_EB2_SINGLE_BIT _ERROR   | R/W1TD | 0h      | Decrement CPU1 Event Bus 18 SINGLE BIT Error Counter Reset Source: mod_g_rst_n   |
|    17 | CPU1_EB1_SINGLE_BIT _ERROR   | R/W1TD | 0h      | Decrement CPU1 Event Bus 17 SINGLE BIT Error Counter Reset Source: mod_g_rst_n   |
|    16 | CPU1_EB0_SINGLE_BIT _ERROR   | R/W1TD | 0h      | Decrement CPU1 Event Bus 16 SINGLE BIT Error Counter Reset Source: mod_g_rst_n   |
|    15 | CPU0_EB6_MULTIPLE_B IT_ERROR | R/W1TD | 0h      | Decrement CPU0 Event Bus 15 MULTIPLE BIT Error Counter Reset Source: mod_g_rst_n |
|    14 | CPU0_EB5_MULTIPLE_B IT_ERROR | R/W1TD | 0h      | Decrement CPU0 Event Bus 14 MULTIPLE BIT Error Counter Reset Source: mod_g_rst_n |
|    13 | CPU0_EB4_MULTIPLE_B IT_ERROR | R/W1TD | 0h      | Decrement CPU0 Event Bus 13 MULTIPLE BIT Error Counter Reset Source: mod_g_rst_n |
|    12 | CPU0_EB3_MULTIPLE_B IT_ERROR | R/W1TD | 0h      | Decrement CPU0 Event Bus 12 MULTIPLE BIT Error Counter Reset Source: mod_g_rst_n |
|    11 | CPU0_EB2_MULTIPLE_B IT_ERROR | R/W1TD | 0h      | Decrement CPU0 Event Bus 11 MULTIPLE BIT Error Counter Reset Source: mod_g_rst_n |
|    10 | CPU0_EB1_MULTIPLE_B IT_ERROR | R/W1TD | 0h      | Decrement CPU0 Event Bus 10 MULTIPLE BIT Error Counter Reset Source: mod_g_rst_n |
|     9 | CPU0_EB0_MULTIPLE_B IT_ERROR | R/W1TD | 0h      | Decrement CPU0 Event Bus 9 MULTIPLE BIT Error Counter Reset Source: mod_g_rst_n  |
|     8 | CPU0_EB8_SINGLE_BIT _ERROR   | R/W1TD | 0h      | Decrement CPU0 Event Bus 8 SINGLE BIT Error Counter Reset Source: mod_g_rst_n    |
|     7 | CPU0_EB7_SINGLE_BIT _ERROR   | R/W1TD | 0h      | Decrement CPU0 Event Bus 7 SINGLE BIT Error Counter Reset Source: mod_g_rst_n    |
|     6 | CPU0_EB6_SINGLE_BIT _ERROR   | R/W1TD | 0h      | Decrement CPU0 Event Bus 6 SINGLE BIT Error Counter Reset Source: mod_g_rst_n    |

<!-- image -->

## Table 14-9054. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVNT\_BUS\_ESM\_CLR Register Field Descriptions (continued)

|   Bit | Field                      | Type   | Reset   | Description                                                                   |
|-------|----------------------------|--------|---------|-------------------------------------------------------------------------------|
|     5 | CPU0_EB5_SINGLE_BIT _ERROR | R/W1TD | 0h      | Decrement CPU0 Event Bus 5 SINGLE BIT Error Counter Reset Source: mod_g_rst_n |
|     4 | CPU0_EB4_SINGLE_BIT _ERROR | R/W1TD | 0h      | Decrement CPU0 Event Bus 4 SINGLE BIT Error Counter Reset Source: mod_g_rst_n |
|     3 | CPU0_EB3_SINGLE_BIT _ERROR | R/W1TD | 0h      | Decrement CPU0 Event Bus 3 SINGLE BIT Error Counter Reset Source: mod_g_rst_n |
|     2 | CPU0_EB2_SINGLE_BIT _ERROR | R/W1TD | 0h      | Decrement CPU0 Event Bus 2 SINGLE BIT Error Counter Reset Source: mod_g_rst_n |
|     1 | CPU0_EB1_SINGLE_BIT _ERROR | R/W1TD | 0h      | Decrement CPU0 Event Bus 1 SINGLE BIT Error Counter Reset Source: mod_g_rst_n |
|     0 | CPU0_EB0_SINGLE_BIT _ERROR | R/W1TD | 0h      | Decrement CPU0 Event Bus 0 SINGLE BIT Error Counter Reset Source: mod_g_rst_n |

<!-- image -->

14.3.3.1.2.9 R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVNT\_BUS\_MASK\_ESM\_SET Register

## 14.3.3.1.2.9.1 R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVNT\_BUS\_MASK\_ESM\_SET Register (Offset = 20h) [reset = 0h]

MASK the PULSAR EVNT BUS ESM events

Return to Summary Table

Table 14-9055. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3C01 8020h         |

Figure 14-4487. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVNT\_BUS\_MASK\_ESM\_SET Name Register

| 31       | 30       | 29       | 28       | 27                        | 26                     | 25                        | 24                     |
|----------|----------|----------|----------|---------------------------|------------------------|---------------------------|------------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED               | RESERVED                  | RESERVED               |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                   | NONE                      | NONE                   |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                     | 0h                        | 0h                     |
| 23       | 22       | 21       | 20       | 19                        | 18                     | 17                        | 16                     |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED               | RESERVED                  | RESERVED               |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                   | NONE                      | NONE                   |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                     | 0h                        | 0h                     |
| 15       | 14       | 13       | 12       | 11                        | 10                     | 9                         | 8                      |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED               | RESERVED                  | RESERVED               |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                   | NONE                      | NONE                   |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                     | 0h                        | 0h                     |
| 7        | 6        | 5        | 4        | 3                         | 2                      | 1                         | 0                      |
|          | RESERVED |          |          | CPU1_MULTIP LE_BIT_ERRO R | CPU1_SINGLE _BIT_ERROR | CPU0_MULTIP LE_BIT_ERRO R | CPU0_SINGLE _BIT_ERROR |
|          | NONE     |          |          | R/W1TS                    | R/W1TS                 | R/W1TS                    | R/W1TS                 |
|          | 0h       |          |          | 0h                        | 0h                     | 0h                        | 0h                     |

Table 14-9056. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVNT\_BUS\_MASK\_ESM\_SET Register Field Descriptions

| Bit   | Field                    | Type   | Reset   | Description                                                       |
|-------|--------------------------|--------|---------|-------------------------------------------------------------------|
| 31:4  | RESERVED                 | NONE   | 0h      | Reserved                                                          |
| 3     | CPU1_MULTIPLE_BIT_E RROR | R/W1TS | 0h      | MASK CPU1 multiple bit errors ESM event Reset Source: mod_g_rst_n |
| 2     | CPU1_SINGLE_BIT_ERR OR   | R/W1TS | 0h      | MASK CPU1 single bit errors ESM event Reset Source: mod_g_rst_n   |
| 1     | CPU0_MULTIPLE_BIT_E RROR | R/W1TS | 0h      | MASK CPU0 multiple bit error ESM event Reset Source: mod_g_rst_n  |
| 0     | CPU0_SINGLE_BIT_ERR OR   | R/W1TS | 0h      | MASK CPU0 single bit error ESM event Reset Source: mod_g_rst_n    |

Table 14-9057. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3C01 8024h         |

## Figure 14-4488. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVNT\_BUS\_MASK\_ESM\_CLR Name Register

| 31       | 30       | 29       | 28       | 27                        | 26                     | 25                        | 24                     |
|----------|----------|----------|----------|---------------------------|------------------------|---------------------------|------------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED               | RESERVED                  | RESERVED               |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                   | NONE                      | NONE                   |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                     | 0h                        | 0h                     |
| 23       | 22       | 21       | 20       | 19                        | 18                     | 17                        | 16                     |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED               | RESERVED                  | RESERVED               |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                   | NONE                      | NONE                   |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                     | 0h                        | 0h                     |
| 15       | 14       | 13       | 12       | 11                        | 10                     | 9                         | 8                      |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED               | RESERVED                  | RESERVED               |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                   | NONE                      | NONE                   |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                     | 0h                        | 0h                     |
| 7        | 6        | 5        | 4        | 3                         | 2                      | 1                         | 0                      |
|          | RESERVED |          |          | CPU1_MULTIP LE_BIT_ERRO R | CPU1_SINGLE _BIT_ERROR | CPU0_MULTIP LE_BIT_ERRO R | CPU0_SINGLE _BIT_ERROR |
|          | NONE     |          |          | R/W1TC                    | R/W1TC                 | R/W1TC                    | R/W1TC                 |
|          | 0h       |          |          | 0h                        | 0h                     | 0h                        | 0h                     |

## Table 14-9058. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVNT\_BUS\_MASK\_ESM\_CLR Register Field Descriptions

| Bit   | Field                    | Type   | Reset   | Description                                                         |
|-------|--------------------------|--------|---------|---------------------------------------------------------------------|
| 31:4  | RESERVED                 | NONE   | 0h      | Reserved                                                            |
| 3     | CPU1_MULTIPLE_BIT_E RROR | R/W1TC | 0h      | UNMASK CPU1 multiple bit errors ESM event Reset Source: mod_g_rst_n |
| 2     | CPU1_SINGLE_BIT_ERR OR   | R/W1TC | 0h      | UNMASK CPU1 single bit errors ESM event Reset Source: mod_g_rst_n   |
| 1     | CPU0_MULTIPLE_BIT_E RROR | R/W1TC | 0h      | UNMASK CPU0 multiple bit error ESM event Reset Source: mod_g_rst_n  |
| 0     | CPU0_SINGLE_BIT_ERR OR   | R/W1TC | 0h      | UNMASK CPU0 single bit error ESM event Reset Source: mod_g_rst_n    |

<!-- image -->

14.3.3.1.2.10 R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVNT\_BUS\_MASK\_ESM\_CLR Register

## 14.3.3.1.2.10.1 R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVNT\_BUS\_MASK\_ESM\_CLR Register (Offset = 24h) [reset = 0h]

UNMASK the PULSAR EVNT BUS ESM events

Return to Summary Table

<!-- image -->

14.3.3.1.2.11 R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVT\_BUS\_REVID Register

## 14.3.3.1.2.11.1 R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVT\_BUS\_REVID Register (Offset = 40h) [reset = 60800200h]

Module ID register

Return to Summary Table

Table 14-9059. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3C01 8040h         |

Figure 14-4489. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVT\_BUS\_REVID Name Register

| 31        | 30    | 29     | 28     | 27    | 26            | 25    | 24     |
|-----------|-------|--------|--------|-------|---------------|-------|--------|
| MODID     | MODID | MODID  | MODID  | MODID | MODID         | MODID | MODID  |
| 22        | 22    | 22     | 22     | 22    | 22            | 22    | 22     |
| 21        | 21    | 21     | 21     | 21    | 21            | 21    | 21     |
| 23 20     | 19    | 18     | 17     | 16    | MODID R 6080h | 14    | 13     |
| 12        | 12    | 12     | 12     | 12    | 12            | 12    | 12     |
| 11        | 11    | 11     | 11     | 11    | 11            | 11    | 11     |
| 10        | 10    | 10     | 10     | 10    | 10            | 10    | 10     |
| 15 9      | 8     | REVRTL | REVMAJ |       | R             | R     |        |
| 2h        | 2h    | 2h     | 2h     | 2h    |               |       |        |
| 7 6 5     | 3     |        |        | 1     |               | 4     |        |
| 2         | 2     | 2      | 2      | 2     |               | 0     | REVMIN |
| R R 0h 0h |       |        |        |       |               |       |        |

## Table 14-9060. R5FSS\_COMMON0\_EVNT\_BUS\_VBUSP\_MMRS\_PULSAR\_EVT\_BUS\_REVID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                            |
|-------|---------|--------|---------|------------------------------------------------------------------------|
| 31:16 | MODID   | R      | 6080h   | Module ID field Reset Source: mod_g_rst_n                              |
| 15:11 | REVRTL  | R      | 0h      | RTL revision. Will vary depending on release Reset Source: mod_g_rst_n |
| 10:8  | REVMAJ  | R      | 2h      | Major revision Reset Source: mod_g_rst_n                               |
| 7:6   | CUSTOM  | R      | 0h      | Custom Reset Source: mod_g_rst_n                                       |
| 5:0   | REVMIN  | R      | 0h      | Minor revision Reset Source: mod_g_rst_n                               |

## 14.3.3.1.2.12 ECC\_AGGR\_REV Register

## 14.3.3.1.2.12.1 ECC\_AGGR\_REV Register (Offset = 0h) [reset = 66A02A01h]

Revision parameters

Return to Summary Table

## Table 14-9061. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3F00 D000h         |

## Figure 14-4490. ECC\_AGGR\_REV Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| SCHEME    | SCHEME    | BU        | BU        | MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 1h        | 1h        | 2h        | 2h        | 6A0h      | 6A0h      | 6A0h      | 6A0h      |
| 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
| MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 6A0h      | 6A0h      | 6A0h      | 6A0h      | 6A0h      | 6A0h      | 6A0h      | 6A0h      |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
| REVRTL    | REVRTL    | REVRTL    | REVRTL    | REVRTL    | REVMAJ    | REVMAJ    | REVMAJ    |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 5h        | 5h        | 5h        | 5h        | 5h        | 2h        | 2h        | 2h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| CUSTOM    | CUSTOM    | REVMIN    | REVMIN    | REVMIN    | REVMIN    | REVMIN    | REVMIN    |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 1h        | 1h        | 1h        | 1h        | 1h        | 1h        |

## Table 14-9062. ECC\_AGGR\_REV Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description    |
|-------|-----------|--------|---------|----------------|
| 31:30 | SCHEME    | R      | 1h      | Scheme         |
| 29:28 | BU        | R      | 2h      | bu             |
| 27:16 | MODULE_ID | R      | 6A0h    | Module ID      |
| 15:11 | REVRTL    | R      | 5h      | RTL version    |
| 10:8  | REVMAJ    | R      | 2h      | Major version  |
| 7:6   | CUSTOM    | R      | 0h      | Custom version |
| 5:0   | REVMIN    | R      | 1h      | Minor version  |

<!-- image -->

<!-- image -->

## 14.3.3.1.2.13 ECC\_AGGR\_VECTOR Register

## 14.3.3.1.2.13.1 ECC\_AGGR\_VECTOR Register (Offset = 8h) [reset = 0h]

ECC Vector Register

Return to Summary Table

## Table 14-9063. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3F00 D008h         |

## Figure 14-4491. ECC\_AGGR\_VECTOR Name Register

| 31               | 30               | 29               | 28               | 27               | 26               | 25               | 24               |
|------------------|------------------|------------------|------------------|------------------|------------------|------------------|------------------|
| RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | RD_SVBUS_D ONE   |
| NONE             | NONE             | NONE             | NONE             | NONE             | NONE             | NONE             | R/W1TC           |
| 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 23               | 22               | 21               | 20               | 19               | 18               | 17               | 16               |
| RD_SVBUS_ADDRESS | RD_SVBUS_ADDRESS | RD_SVBUS_ADDRESS | RD_SVBUS_ADDRESS | RD_SVBUS_ADDRESS | RD_SVBUS_ADDRESS | RD_SVBUS_ADDRESS | RD_SVBUS_ADDRESS |
| R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 15               | 14               | 13               | 12               | 11               | 10               | 9                | 8                |
| RD_SVBUS         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | ECC_VECTOR       | ECC_VECTOR       | ECC_VECTOR       |
| R/W1TS           | NONE             | NONE             | NONE             | NONE             | R/W              | R/W              | R/W              |
| 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 7                | 6                | 5                | 4                | 3                | 2                | 1                | 0                |
| ECC_VECTOR       | ECC_VECTOR       | ECC_VECTOR       | ECC_VECTOR       | ECC_VECTOR       | ECC_VECTOR       | ECC_VECTOR       | ECC_VECTOR       |
| R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |

## Table 14-9064. ECC\_AGGR\_VECTOR Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                                                                    |
|-------|------------------|--------|---------|------------------------------------------------------------------------------------------------|
| 31:25 | RESERVED         | NONE   | 0h      | Reserved                                                                                       |
| 24    | RD_SVBUS_DONE    | R/W1TC | 0h      | Status to indicate if read on serial VBUS is complete, write of any value will clear this bit. |
| 23:16 | RD_SVBUS_ADDRESS | R/W    | 0h      | Read address                                                                                   |
| 15    | RD_SVBUS         | R/W1TS | 0h      | Write 1 to trigger a read on the serial VBUS                                                   |
| 14:11 | RESERVED         | NONE   | 0h      | Reserved                                                                                       |
| 10:0  | ECC_VECTOR       | R/W    | 0h      | Value written to select the corresponding ECC RAM for control or status                        |

## 14.3.3.1.2.14 ECC\_AGGR\_STAT Register

## 14.3.3.1.2.14.1 ECC\_AGGR\_STAT Register (Offset = Ch) [reset = 1Dh]

Misc Status

Return to Summary Table

## Table 14-9065. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3F00 D00Ch         |

## Figure 14-4492. ECC\_AGGR\_STAT Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | NUM_RAMS | NUM_RAMS | NUM_RAMS |
|          |          | NONE     |          |          |          | R        |          |
|          |          | 0h       |          |          |          | 1Dh      |          |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 1Dh      | 1Dh      | 1Dh      | 1Dh      | 1Dh      | 1Dh      | 1Dh      | 1Dh      |

## Table 14-9066. ECC\_AGGR\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                 |
|-------|----------|--------|---------|-------------------------------------------------------------|
| 31:11 | RESERVED | NONE   | 0h      | Reserved                                                    |
| 10:0  | NUM_RAMS | R      | 1Dh     | Indicates the number of RAMS serviced by the ECC aggregator |

<!-- image -->

<!-- image -->

## 14.3.3.1.2.15 ECC\_AGGR\_RESERVED\_SVBUS\_J Register

## 14.3.3.1.2.15.1 ECC\_AGGR\_RESERVED\_SVBUS\_J Register (Offset = 10h) [reset = 0h]

Reference other documents that contain the ECC RAM wrapper and EDC controller serial vbus register sets.

Return to Summary Table

## Table 14-9067. Instance Table

| Instance Name       | Physical Address     |
|---------------------|----------------------|
| WKUP_R5FSS0_COMMON0 | 3F00 D010h + formula |

## Figure 14-4493. ECC\_AGGR\_RESERVED\_SVBUS\_j Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| DATA | DATA | DATA | DATA | DATA | DATA | DATA | DATA |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| DATA | DATA | DATA | DATA | DATA | DATA | DATA | DATA |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| DATA | DATA | DATA | DATA | DATA | DATA | DATA | DATA |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| DATA | DATA | DATA | DATA | DATA | DATA | DATA | DATA |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-9068. ECC\_AGGR\_RESERVED\_SVBUS\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description               |
|-------|---------|--------|---------|---------------------------|
| 31:0  | DATA    | R/W    | 0h      | Serial VBUS register data |

## 14.3.3.1.2.16 ECC\_AGGR\_SEC\_EOI\_REG Register

## 14.3.3.1.2.16.1 ECC\_AGGR\_SEC\_EOI\_REG Register (Offset = 3Ch) [reset = 0h]

EOI Register

Return to Summary Table

## Table 14-9069. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3F00 D03Ch         |

## Figure 14-4494. ECC\_AGGR\_SEC\_EOI\_REG Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | EOI_WR   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TS   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-9070. ECC\_AGGR\_SEC\_EOI\_REG Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved      |
| 0     | EOI_WR   | R/W1TS | 0h      | EOI Register  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.3.1.2.17 ECC\_AGGR\_SEC\_STATUS\_REG0 Register

## 14.3.3.1.2.17.1 ECC\_AGGR\_SEC\_STATUS\_REG0 Register (Offset = 40h) [reset = 0h]

Interrupt Status Register 0

Return to Summary Table

Table 14-9071. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3F00 D040h         |

## Figure 14-4495. ECC\_AGGR\_SEC\_STATUS\_REG0 Name Register

| 31                     | 30                     | 29                     | 28                                    | 27                        | 26                    | 25                    | 24                    |
|------------------------|------------------------|------------------------|---------------------------------------|---------------------------|-----------------------|-----------------------|-----------------------|
|                        | RESERVED               |                        | CPU0_AXI2VB USM_MEM_MS T_RAMECC_P END | CPU0_KS_VIM _RAMECC_PE ND | B1TCM0_BANK 1_PEND    | B1TCM0_BANK 0_PEND    | B0TCM0_BANK 1_PEND    |
| NONE                   | NONE                   | NONE                   | R/W1TS                                | R/W1TS                    | R/W1TS                | R/W1TS                | R/W1TS                |
| 0h                     | 0h                     | 0h                     | 0h                                    | 0h                        | 0h                    | 0h                    | 0h                    |
| 23                     | 22                     | 21                     | 20                                    | 19                        | 18                    | 17                    | 16                    |
| B0TCM0_BANK 0_PEND     | ATCM0_BANK1 _PEND      | ATCM0_BANK0 _PEND      | CPU0_DDATA_ RAM7_PEND                 | CPU0_DDATA_ RAM6_PEND     | CPU0_DDATA_ RAM5_PEND | CPU0_DDATA_ RAM4_PEND | CPU0_DDATA_ RAM3_PEND |
| R/W1TS                 | R/W1TS                 | R/W1TS                 | R/W1TS                                | R/W1TS                    | R/W1TS                | R/W1TS                | R/W1TS                |
| 0h                     | 0h                     | 0h                     | 0h                                    | 0h                        | 0h                    | 0h                    | 0h                    |
| 15                     | 14                     | 13                     | 12                                    | 11                        | 10                    | 9                     | 8                     |
| CPU0_DDATA_ RAM2_PEND  | CPU0_DDATA_ RAM1_PEND  | CPU0_DDATA_ RAM0_PEND  | CPU0_DDIRTY _RAM_PEND                 | CPU0_DTAG_R AM3_PEND      | CPU0_DTAG_R AM2_PEND  | CPU0_DTAG_R AM1_PEND  | CPU0_DTAG_R AM0_PEND  |
| R/W1TS                 | R/W1TS                 | R/W1TS                 | R/W1TS                                | R/W1TS                    | R/W1TS                | R/W1TS                | R/W1TS                |
| 0h                     | 0h                     | 0h                     | 0h                                    | 0h                        | 0h                    | 0h                    | 0h                    |
| 7                      | 6                      | 5                      | 4                                     | 3                         | 2                     | 1                     | 0                     |
| CPU0_IDATA_B ANK3_PEND | CPU0_IDATA_B ANK2_PEND | CPU0_IDATA_B ANK1_PEND | CPU0_IDATA_B ANK0_PEND                | CPU0_ITAG_R AM3_PEND      | CPU0_ITAG_R AM2_PEND  | CPU0_ITAG_R AM1_PEND  | CPU0_ITAG_R AM0_PEND  |
| R/W1TS                 | R/W1TS                 | R/W1TS                 | R/W1TS                                | R/W1TS                    | R/W1TS                | R/W1TS                | R/W1TS                |
| 0h                     | 0h                     | 0h                     | 0h                                    | 0h                        | 0h                    | 0h                    | 0h                    |

## Table 14-9072. ECC\_AGGR\_SEC\_STATUS\_REG0 Register Field Descriptions

| Bit   | Field                               | Type   | Reset   | Description                                                     |
|-------|-------------------------------------|--------|---------|-----------------------------------------------------------------|
| 31:29 | RESERVED                            | NONE   | 0h      | Reserved                                                        |
| 28    | CPU0_AXI2VBUSM_MEM _MST_RAMECC_PEND | R/W1TS | 0h      | Interrupt Pending Status for cpu0_axi2vbusm_mem_mst_ramecc_pend |
| 27    | CPU0_KS_VIM_RAMECC _PEND            | R/W1TS | 0h      | Interrupt Pending Status for cpu0_ks_vim_ramecc_pend            |
| 26    | B1TCM0_BANK1_PEND                   | R/W1TS | 0h      | Interrupt Pending Status for b1tcm0_bank1_pend                  |
| 25    | B1TCM0_BANK0_PEND                   | R/W1TS | 0h      | Interrupt Pending Status for b1tcm0_bank0_pend                  |
| 24    | B0TCM0_BANK1_PEND                   | R/W1TS | 0h      | Interrupt Pending Status for b0tcm0_bank1_pend                  |
| 23    | B0TCM0_BANK0_PEND                   | R/W1TS | 0h      | Interrupt Pending Status for b0tcm0_bank0_pend                  |
| 22    | ATCM0_BANK1_PEND                    | R/W1TS | 0h      | Interrupt Pending Status for atcm0_bank1_pend                   |
| 21    | ATCM0_BANK0_PEND                    | R/W1TS | 0h      | Interrupt Pending Status for atcm0_bank0_pend                   |
| 20    | CPU0_DDATA_RAM7_PE ND               | R/W1TS | 0h      | Interrupt Pending Status for cpu0_ddata_ram7_pend               |
| 19    | CPU0_DDATA_RAM6_PE ND               | R/W1TS | 0h      | Interrupt Pending Status for cpu0_ddata_ram6_pend               |

<!-- image -->

## Table 14-9072. ECC\_AGGR\_SEC\_STATUS\_REG0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                        |
|-------|------------------------|--------|---------|----------------------------------------------------|
|    18 | CPU0_DDATA_RAM5_PE ND  | R/W1TS | 0h      | Interrupt Pending Status for cpu0_ddata_ram5_pend  |
|    17 | CPU0_DDATA_RAM4_PE ND  | R/W1TS | 0h      | Interrupt Pending Status for cpu0_ddata_ram4_pend  |
|    16 | CPU0_DDATA_RAM3_PE ND  | R/W1TS | 0h      | Interrupt Pending Status for cpu0_ddata_ram3_pend  |
|    15 | CPU0_DDATA_RAM2_PE ND  | R/W1TS | 0h      | Interrupt Pending Status for cpu0_ddata_ram2_pend  |
|    14 | CPU0_DDATA_RAM1_PE ND  | R/W1TS | 0h      | Interrupt Pending Status for cpu0_ddata_ram1_pend  |
|    13 | CPU0_DDATA_RAM0_PE ND  | R/W1TS | 0h      | Interrupt Pending Status for cpu0_ddata_ram0_pend  |
|    12 | CPU0_DDIRTY_RAM_PE ND  | R/W1TS | 0h      | Interrupt Pending Status for cpu0_ddirty_ram_pend  |
|    11 | CPU0_DTAG_RAM3_PEN D   | R/W1TS | 0h      | Interrupt Pending Status for cpu0_dtag_ram3_pend   |
|    10 | CPU0_DTAG_RAM2_PEN D   | R/W1TS | 0h      | Interrupt Pending Status for cpu0_dtag_ram2_pend   |
|     9 | CPU0_DTAG_RAM1_PEN D   | R/W1TS | 0h      | Interrupt Pending Status for cpu0_dtag_ram1_pend   |
|     8 | CPU0_DTAG_RAM0_PEN D   | R/W1TS | 0h      | Interrupt Pending Status for cpu0_dtag_ram0_pend   |
|     7 | CPU0_IDATA_BANK3_PE ND | R/W1TS | 0h      | Interrupt Pending Status for cpu0_idata_bank3_pend |
|     6 | CPU0_IDATA_BANK2_PE ND | R/W1TS | 0h      | Interrupt Pending Status for cpu0_idata_bank2_pend |
|     5 | CPU0_IDATA_BANK1_PE ND | R/W1TS | 0h      | Interrupt Pending Status for cpu0_idata_bank1_pend |
|     4 | CPU0_IDATA_BANK0_PE ND | R/W1TS | 0h      | Interrupt Pending Status for cpu0_idata_bank0_pend |
|     3 | CPU0_ITAG_RAM3_PEN D   | R/W1TS | 0h      | Interrupt Pending Status for cpu0_itag_ram3_pend   |
|     2 | CPU0_ITAG_RAM2_PEN D   | R/W1TS | 0h      | Interrupt Pending Status for cpu0_itag_ram2_pend   |
|     1 | CPU0_ITAG_RAM1_PEN D   | R/W1TS | 0h      | Interrupt Pending Status for cpu0_itag_ram1_pend   |
|     0 | CPU0_ITAG_RAM0_PEN D   | R/W1TS | 0h      | Interrupt Pending Status for cpu0_itag_ram0_pend   |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.3.1.2.18 ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register

## 14.3.3.1.2.18.1 ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register (Offset = 80h) [reset = 0h]

Interrupt Enable Set Register 0

Return to Summary Table

Table 14-9073. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3F00 D080h         |

## Figure 14-4496. ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Name Register

| 31                            | 30                            | 29                            | 28                                          | 27                              | 26                           | 25                           | 24                           |
|-------------------------------|-------------------------------|-------------------------------|---------------------------------------------|---------------------------------|------------------------------|------------------------------|------------------------------|
|                               | RESERVED                      |                               | CPU0_AXI2VB USM_MEM_MS T_RAMECC_E NABLE_SET | CPU0_KS_VIM _RAMECC_EN ABLE_SET | B1TCM0_BANK 1_ENABLE_SE T    | B1TCM0_BANK 0_ENABLE_SE T    | B0TCM0_BANK 1_ENABLE_SE T    |
|                               | NONE                          |                               | R/W1TS                                      | R/W1TS                          | R/W1TS                       | R/W1TS                       | R/W1TS                       |
|                               | 0h                            |                               | 0h                                          | 0h                              | 0h                           | 0h                           | 0h                           |
| 23                            | 22                            | 21                            | 20                                          | 19                              | 18                           | 17                           | 16                           |
| B0TCM0_BANK 0_ENABLE_SE T     | ATCM0_BANK1 _ENABLE_SET       | ATCM0_BANK0 _ENABLE_SET       | CPU0_DDATA_ RAM7_ENABL E_SET                | CPU0_DDATA_ RAM6_ENABL E_SET    | CPU0_DDATA_ RAM5_ENABL E_SET | CPU0_DDATA_ RAM4_ENABL E_SET | CPU0_DDATA_ RAM3_ENABL E_SET |
| R/W1TS                        | R/W1TS                        | R/W1TS                        | R/W1TS                                      | R/W1TS                          | R/W1TS                       | R/W1TS                       | R/W1TS                       |
| 0h                            | 0h                            | 0h                            | 0h                                          | 0h                              | 0h                           | 0h                           | 0h                           |
| 15                            | 14                            | 13                            | 12                                          | 11                              | 10                           | 9                            | 8                            |
| CPU0_DDATA_ RAM2_ENABL E_SET  | CPU0_DDATA_ RAM1_ENABL E_SET  | CPU0_DDATA_ RAM0_ENABL E_SET  | CPU0_DDIRTY _RAM_ENABL E_SET                | CPU0_DTAG_R AM3_ENABLE_ SET     | CPU0_DTAG_R AM2_ENABLE_ SET  | CPU0_DTAG_R AM1_ENABLE_ SET  | CPU0_DTAG_R AM0_ENABLE_ SET  |
| R/W1TS                        | R/W1TS                        | R/W1TS                        | R/W1TS                                      | R/W1TS                          | R/W1TS                       | R/W1TS                       | R/W1TS                       |
| 0h                            | 0h                            | 0h                            | 0h                                          | 0h                              | 0h                           | 0h                           | 0h                           |
| 7                             | 6                             | 5                             | 4                                           | 3                               | 2                            | 1                            | 0                            |
| CPU0_IDATA_B ANK3_ENABLE _SET | CPU0_IDATA_B ANK2_ENABLE _SET | CPU0_IDATA_B ANK1_ENABLE _SET | CPU0_IDATA_B ANK0_ENABLE _SET               | CPU0_ITAG_R AM3_ENABLE_ SET     | CPU0_ITAG_R AM2_ENABLE_ SET  | CPU0_ITAG_R AM1_ENABLE_ SET  | CPU0_ITAG_R AM0_ENABLE_ SET  |
| R/W1TS                        | R/W1TS                        | R/W1TS                        | R/W1TS                                      | R/W1TS                          | R/W1TS                       | R/W1TS                       | R/W1TS                       |
| 0h                            | 0h                            | 0h                            | 0h                                          | 0h                              | 0h                           | 0h                           | 0h                           |

## Table 14-9074. ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register Field Descriptions

| Bit   | Field                                      | Type   | Reset   | Description                                                          |
|-------|--------------------------------------------|--------|---------|----------------------------------------------------------------------|
| 31:29 | RESERVED                                   | NONE   | 0h      | Reserved                                                             |
| 28    | CPU0_AXI2VBUSM_MEM _MST_RAMECC_ENABL E_SET | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_axi2vbusm_mem_mst_ramecc_pend |
| 27    | CPU0_KS_VIM_RAMECC _ENABLE_SET             | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_ks_vim_ramecc_pend            |
| 26    | B1TCM0_BANK1_ENABL E_SET                   | R/W1TS | 0h      | Interrupt Enable Set Register for b1tcm0_bank1_pend                  |
| 25    | B1TCM0_BANK0_ENABL E_SET                   | R/W1TS | 0h      | Interrupt Enable Set Register for b1tcm0_bank0_pend                  |
| 24    | B0TCM0_BANK1_ENABL E_SET                   | R/W1TS | 0h      | Interrupt Enable Set Register for b0tcm0_bank1_pend                  |
| 23    | B0TCM0_BANK0_ENABL E_SET                   | R/W1TS | 0h      | Interrupt Enable Set Register for b0tcm0_bank0_pend                  |

<!-- image -->

## Table 14-9074. ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register Field Descriptions (continued)

|   Bit | Field                        | Type   | Reset   | Description                                             |
|-------|------------------------------|--------|---------|---------------------------------------------------------|
|    22 | ATCM0_BANK1_ENABLE _SET      | R/W1TS | 0h      | Interrupt Enable Set Register for atcm0_bank1_pend      |
|    21 | ATCM0_BANK0_ENABLE _SET      | R/W1TS | 0h      | Interrupt Enable Set Register for atcm0_bank0_pend      |
|    20 | CPU0_DDATA_RAM7_EN ABLE_SET  | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_ddata_ram7_pend  |
|    19 | CPU0_DDATA_RAM6_EN ABLE_SET  | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_ddata_ram6_pend  |
|    18 | CPU0_DDATA_RAM5_EN ABLE_SET  | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_ddata_ram5_pend  |
|    17 | CPU0_DDATA_RAM4_EN ABLE_SET  | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_ddata_ram4_pend  |
|    16 | CPU0_DDATA_RAM3_EN ABLE_SET  | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_ddata_ram3_pend  |
|    15 | CPU0_DDATA_RAM2_EN ABLE_SET  | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_ddata_ram2_pend  |
|    14 | CPU0_DDATA_RAM1_EN ABLE_SET  | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_ddata_ram1_pend  |
|    13 | CPU0_DDATA_RAM0_EN ABLE_SET  | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_ddata_ram0_pend  |
|    12 | CPU0_DDIRTY_RAM_EN ABLE_SET  | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_ddirty_ram_pend  |
|    11 | CPU0_DTAG_RAM3_ENA BLE_SET   | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_dtag_ram3_pend   |
|    10 | CPU0_DTAG_RAM2_ENA BLE_SET   | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_dtag_ram2_pend   |
|     9 | CPU0_DTAG_RAM1_ENA BLE_SET   | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_dtag_ram1_pend   |
|     8 | CPU0_DTAG_RAM0_ENA BLE_SET   | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_dtag_ram0_pend   |
|     7 | CPU0_IDATA_BANK3_EN ABLE_SET | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_idata_bank3_pend |
|     6 | CPU0_IDATA_BANK2_EN ABLE_SET | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_idata_bank2_pend |
|     5 | CPU0_IDATA_BANK1_EN ABLE_SET | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_idata_bank1_pend |
|     4 | CPU0_IDATA_BANK0_EN ABLE_SET | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_idata_bank0_pend |
|     3 | CPU0_ITAG_RAM3_ENA BLE_SET   | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_itag_ram3_pend   |
|     2 | CPU0_ITAG_RAM2_ENA BLE_SET   | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_itag_ram2_pend   |
|     1 | CPU0_ITAG_RAM1_ENA BLE_SET   | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_itag_ram1_pend   |
|     0 | CPU0_ITAG_RAM0_ENA BLE_SET   | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_itag_ram0_pend   |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.3.1.2.19 ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register

## 14.3.3.1.2.19.1 ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register (Offset = C0h) [reset = 0h]

Interrupt Enable Clear Register 0

Return to Summary Table

## Table 14-9075. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3F00 D0C0h         |

## Figure 14-4497. ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Name Register

| 31                            | 30                            | 29                            | 28                                          | 27                              | 26                           | 25                           | 24                           |
|-------------------------------|-------------------------------|-------------------------------|---------------------------------------------|---------------------------------|------------------------------|------------------------------|------------------------------|
|                               | RESERVED                      |                               | CPU0_AXI2VB USM_MEM_MS T_RAMECC_E NABLE_CLR | CPU0_KS_VIM _RAMECC_EN ABLE_CLR | B1TCM0_BANK 1_ENABLE_CL R    | B1TCM0_BANK 0_ENABLE_CL R    | B0TCM0_BANK 1_ENABLE_CL R    |
|                               | NONE                          |                               | R/W1TC                                      | R/W1TC                          | R/W1TC                       | R/W1TC                       | R/W1TC                       |
|                               | 0h                            |                               | 0h                                          | 0h                              | 0h                           | 0h                           | 0h                           |
| 23                            | 22                            | 21                            | 20                                          | 19                              | 18                           | 17                           | 16                           |
| B0TCM0_BANK 0_ENABLE_CL R     | ATCM0_BANK1 _ENABLE_CLR       | ATCM0_BANK0 _ENABLE_CLR       | CPU0_DDATA_ RAM7_ENABL E_CLR                | CPU0_DDATA_ RAM6_ENABL E_CLR    | CPU0_DDATA_ RAM5_ENABL E_CLR | CPU0_DDATA_ RAM4_ENABL E_CLR | CPU0_DDATA_ RAM3_ENABL E_CLR |
| R/W1TC                        | R/W1TC                        | R/W1TC                        | R/W1TC                                      | R/W1TC                          | R/W1TC                       | R/W1TC                       | R/W1TC                       |
| 0h                            | 0h                            | 0h                            | 0h                                          | 0h                              | 0h                           | 0h                           | 0h                           |
| 15                            | 14                            | 13                            | 12                                          | 11                              | 10                           | 9                            | 8                            |
| CPU0_DDATA_ RAM2_ENABL E_CLR  | CPU0_DDATA_ RAM1_ENABL E_CLR  | CPU0_DDATA_ RAM0_ENABL E_CLR  | CPU0_DDIRTY _RAM_ENABL E_CLR                | CPU0_DTAG_R AM3_ENABLE_ CLR     | CPU0_DTAG_R AM2_ENABLE_ CLR  | CPU0_DTAG_R AM1_ENABLE_ CLR  | CPU0_DTAG_R AM0_ENABLE_ CLR  |
| R/W1TC                        | R/W1TC                        | R/W1TC                        | R/W1TC                                      | R/W1TC                          | R/W1TC                       | R/W1TC                       | R/W1TC                       |
| 0h                            | 0h                            | 0h                            | 0h                                          | 0h                              | 0h                           | 0h                           | 0h                           |
| 7                             | 6                             | 5                             | 4                                           | 3                               | 2                            | 1                            | 0                            |
| CPU0_IDATA_B ANK3_ENABLE _CLR | CPU0_IDATA_B ANK2_ENABLE _CLR | CPU0_IDATA_B ANK1_ENABLE _CLR | CPU0_IDATA_B ANK0_ENABLE _CLR               | CPU0_ITAG_R AM3_ENABLE_ CLR     | CPU0_ITAG_R AM2_ENABLE_ CLR  | CPU0_ITAG_R AM1_ENABLE_ CLR  | CPU0_ITAG_R AM0_ENABLE_ CLR  |
| R/W1TC                        | R/W1TC                        | R/W1TC                        | R/W1TC                                      | R/W1TC                          | R/W1TC                       | R/W1TC                       | R/W1TC                       |
| 0h                            | 0h                            | 0h                            | 0h                                          | 0h                              | 0h                           | 0h                           | 0h                           |

## Table 14-9076. ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register Field Descriptions

| Bit   | Field                                      | Type   | Reset   | Description                                                            |
|-------|--------------------------------------------|--------|---------|------------------------------------------------------------------------|
| 31:29 | RESERVED                                   | NONE   | 0h      | Reserved                                                               |
| 28    | CPU0_AXI2VBUSM_MEM _MST_RAMECC_ENABL E_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_axi2vbusm_mem_mst_ramecc_pend |
| 27    | CPU0_KS_VIM_RAMECC _ENABLE_CLR             | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_ks_vim_ramecc_pend            |
| 26    | B1TCM0_BANK1_ENABL E_CLR                   | R/W1TC | 0h      | Interrupt Enable Clear Register for b1tcm0_bank1_pend                  |
| 25    | B1TCM0_BANK0_ENABL E_CLR                   | R/W1TC | 0h      | Interrupt Enable Clear Register for b1tcm0_bank0_pend                  |
| 24    | B0TCM0_BANK1_ENABL E_CLR                   | R/W1TC | 0h      | Interrupt Enable Clear Register for b0tcm0_bank1_pend                  |
| 23    | B0TCM0_BANK0_ENABL E_CLR                   | R/W1TC | 0h      | Interrupt Enable Clear Register for b0tcm0_bank0_pend                  |

<!-- image -->

## Table 14-9076. ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register Field Descriptions (continued)

|   Bit | Field                        | Type   | Reset   | Description                                               |
|-------|------------------------------|--------|---------|-----------------------------------------------------------|
|    22 | ATCM0_BANK1_ENABLE _CLR      | R/W1TC | 0h      | Interrupt Enable Clear Register for atcm0_bank1_pend      |
|    21 | ATCM0_BANK0_ENABLE _CLR      | R/W1TC | 0h      | Interrupt Enable Clear Register for atcm0_bank0_pend      |
|    20 | CPU0_DDATA_RAM7_EN ABLE_CLR  | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_ddata_ram7_pend  |
|    19 | CPU0_DDATA_RAM6_EN ABLE_CLR  | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_ddata_ram6_pend  |
|    18 | CPU0_DDATA_RAM5_EN ABLE_CLR  | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_ddata_ram5_pend  |
|    17 | CPU0_DDATA_RAM4_EN ABLE_CLR  | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_ddata_ram4_pend  |
|    16 | CPU0_DDATA_RAM3_EN ABLE_CLR  | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_ddata_ram3_pend  |
|    15 | CPU0_DDATA_RAM2_EN ABLE_CLR  | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_ddata_ram2_pend  |
|    14 | CPU0_DDATA_RAM1_EN ABLE_CLR  | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_ddata_ram1_pend  |
|    13 | CPU0_DDATA_RAM0_EN ABLE_CLR  | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_ddata_ram0_pend  |
|    12 | CPU0_DDIRTY_RAM_EN ABLE_CLR  | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_ddirty_ram_pend  |
|    11 | CPU0_DTAG_RAM3_ENA BLE_CLR   | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_dtag_ram3_pend   |
|    10 | CPU0_DTAG_RAM2_ENA BLE_CLR   | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_dtag_ram2_pend   |
|     9 | CPU0_DTAG_RAM1_ENA BLE_CLR   | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_dtag_ram1_pend   |
|     8 | CPU0_DTAG_RAM0_ENA BLE_CLR   | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_dtag_ram0_pend   |
|     7 | CPU0_IDATA_BANK3_EN ABLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_idata_bank3_pend |
|     6 | CPU0_IDATA_BANK2_EN ABLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_idata_bank2_pend |
|     5 | CPU0_IDATA_BANK1_EN ABLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_idata_bank1_pend |
|     4 | CPU0_IDATA_BANK0_EN ABLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_idata_bank0_pend |
|     3 | CPU0_ITAG_RAM3_ENA BLE_CLR   | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_itag_ram3_pend   |
|     2 | CPU0_ITAG_RAM2_ENA BLE_CLR   | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_itag_ram2_pend   |
|     1 | CPU0_ITAG_RAM1_ENA BLE_CLR   | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_itag_ram1_pend   |
|     0 | CPU0_ITAG_RAM0_ENA BLE_CLR   | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_itag_ram0_pend   |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.3.1.2.20 ECC\_AGGR\_DED\_EOI\_REG Register

## 14.3.3.1.2.20.1 ECC\_AGGR\_DED\_EOI\_REG Register (Offset = 13Ch) [reset = 0h]

EOI Register

Return to Summary Table

## Table 14-9077. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3F00 D13Ch         |

## Figure 14-4498. ECC\_AGGR\_DED\_EOI\_REG Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | EOI_WR   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TS   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-9078. ECC\_AGGR\_DED\_EOI\_REG Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved      |
| 0     | EOI_WR   | R/W1TS | 0h      | EOI Register  |

## 14.3.3.1.2.21 ECC\_AGGR\_DED\_STATUS\_REG0 Register

## 14.3.3.1.2.21.1 ECC\_AGGR\_DED\_STATUS\_REG0 Register (Offset = 140h) [reset = 0h]

Interrupt Status Register 0

Return to Summary Table

Table 14-9079. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3F00 D140h         |

Figure 14-4499. ECC\_AGGR\_DED\_STATUS\_REG0 Name Register

| 31                     | 30                     | 29                     | 28                                    | 27                        | 26                    | 25                    | 24                    |
|------------------------|------------------------|------------------------|---------------------------------------|---------------------------|-----------------------|-----------------------|-----------------------|
|                        | RESERVED               |                        | CPU0_AXI2VB USM_MEM_MS T_RAMECC_P END | CPU0_KS_VIM _RAMECC_PE ND | B1TCM0_BANK 1_PEND    | B1TCM0_BANK 0_PEND    | B0TCM0_BANK 1_PEND    |
| NONE                   | NONE                   | NONE                   | R/W1TS                                | R/W1TS                    | R/W1TS                | R/W1TS                | R/W1TS                |
| 0h                     | 0h                     | 0h                     | 0h                                    | 0h                        | 0h                    | 0h                    | 0h                    |
| 23                     | 22                     | 21                     | 20                                    | 19                        | 18                    | 17                    | 16                    |
| B0TCM0_BANK 0_PEND     | ATCM0_BANK1 _PEND      | ATCM0_BANK0 _PEND      | CPU0_DDATA_ RAM7_PEND                 | CPU0_DDATA_ RAM6_PEND     | CPU0_DDATA_ RAM5_PEND | CPU0_DDATA_ RAM4_PEND | CPU0_DDATA_ RAM3_PEND |
| R/W1TS                 | R/W1TS                 | R/W1TS                 | R/W1TS                                | R/W1TS                    | R/W1TS                | R/W1TS                | R/W1TS                |
| 0h                     | 0h                     | 0h                     | 0h                                    | 0h                        | 0h                    | 0h                    | 0h                    |
| 15                     | 14                     | 13                     | 12                                    | 11                        | 10                    | 9                     | 8                     |
| CPU0_DDATA_ RAM2_PEND  | CPU0_DDATA_ RAM1_PEND  | CPU0_DDATA_ RAM0_PEND  | CPU0_DDIRTY _RAM_PEND                 | CPU0_DTAG_R AM3_PEND      | CPU0_DTAG_R AM2_PEND  | CPU0_DTAG_R AM1_PEND  | CPU0_DTAG_R AM0_PEND  |
| R/W1TS                 | R/W1TS                 | R/W1TS                 | R/W1TS                                | R/W1TS                    | R/W1TS                | R/W1TS                | R/W1TS                |
| 0h                     | 0h                     | 0h                     | 0h                                    | 0h                        | 0h                    | 0h                    | 0h                    |
| 7                      | 6                      | 5                      | 4                                     | 3                         | 2                     | 1                     | 0                     |
| CPU0_IDATA_B ANK3_PEND | CPU0_IDATA_B ANK2_PEND | CPU0_IDATA_B ANK1_PEND | CPU0_IDATA_B ANK0_PEND                | CPU0_ITAG_R AM3_PEND      | CPU0_ITAG_R AM2_PEND  | CPU0_ITAG_R AM1_PEND  | CPU0_ITAG_R AM0_PEND  |
| R/W1TS                 | R/W1TS                 | R/W1TS                 | R/W1TS                                | R/W1TS                    | R/W1TS                | R/W1TS                | R/W1TS                |
| 0h                     | 0h                     | 0h                     | 0h                                    | 0h                        | 0h                    | 0h                    | 0h                    |

Table 14-9080. ECC\_AGGR\_DED\_STATUS\_REG0 Register Field Descriptions

| Bit   | Field                               | Type   | Reset   | Description                                                     |
|-------|-------------------------------------|--------|---------|-----------------------------------------------------------------|
| 31:29 | RESERVED                            | NONE   | 0h      | Reserved                                                        |
| 28    | CPU0_AXI2VBUSM_MEM _MST_RAMECC_PEND | R/W1TS | 0h      | Interrupt Pending Status for cpu0_axi2vbusm_mem_mst_ramecc_pend |
| 27    | CPU0_KS_VIM_RAMECC _PEND            | R/W1TS | 0h      | Interrupt Pending Status for cpu0_ks_vim_ramecc_pend            |
| 26    | B1TCM0_BANK1_PEND                   | R/W1TS | 0h      | Interrupt Pending Status for b1tcm0_bank1_pend                  |
| 25    | B1TCM0_BANK0_PEND                   | R/W1TS | 0h      | Interrupt Pending Status for b1tcm0_bank0_pend                  |
| 24    | B0TCM0_BANK1_PEND                   | R/W1TS | 0h      | Interrupt Pending Status for b0tcm0_bank1_pend                  |
| 23    | B0TCM0_BANK0_PEND                   | R/W1TS | 0h      | Interrupt Pending Status for b0tcm0_bank0_pend                  |
| 22    | ATCM0_BANK1_PEND                    | R/W1TS | 0h      | Interrupt Pending Status for atcm0_bank1_pend                   |
| 21    | ATCM0_BANK0_PEND                    | R/W1TS | 0h      | Interrupt Pending Status for atcm0_bank0_pend                   |
| 20    | CPU0_DDATA_RAM7_PE ND               | R/W1TS | 0h      | Interrupt Pending Status for cpu0_ddata_ram7_pend               |
| 19    | CPU0_DDATA_RAM6_PE ND               | R/W1TS | 0h      | Interrupt Pending Status for cpu0_ddata_ram6_pend               |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-9080. ECC\_AGGR\_DED\_STATUS\_REG0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                        |
|-------|------------------------|--------|---------|----------------------------------------------------|
|    18 | CPU0_DDATA_RAM5_PE ND  | R/W1TS | 0h      | Interrupt Pending Status for cpu0_ddata_ram5_pend  |
|    17 | CPU0_DDATA_RAM4_PE ND  | R/W1TS | 0h      | Interrupt Pending Status for cpu0_ddata_ram4_pend  |
|    16 | CPU0_DDATA_RAM3_PE ND  | R/W1TS | 0h      | Interrupt Pending Status for cpu0_ddata_ram3_pend  |
|    15 | CPU0_DDATA_RAM2_PE ND  | R/W1TS | 0h      | Interrupt Pending Status for cpu0_ddata_ram2_pend  |
|    14 | CPU0_DDATA_RAM1_PE ND  | R/W1TS | 0h      | Interrupt Pending Status for cpu0_ddata_ram1_pend  |
|    13 | CPU0_DDATA_RAM0_PE ND  | R/W1TS | 0h      | Interrupt Pending Status for cpu0_ddata_ram0_pend  |
|    12 | CPU0_DDIRTY_RAM_PE ND  | R/W1TS | 0h      | Interrupt Pending Status for cpu0_ddirty_ram_pend  |
|    11 | CPU0_DTAG_RAM3_PEN D   | R/W1TS | 0h      | Interrupt Pending Status for cpu0_dtag_ram3_pend   |
|    10 | CPU0_DTAG_RAM2_PEN D   | R/W1TS | 0h      | Interrupt Pending Status for cpu0_dtag_ram2_pend   |
|     9 | CPU0_DTAG_RAM1_PEN D   | R/W1TS | 0h      | Interrupt Pending Status for cpu0_dtag_ram1_pend   |
|     8 | CPU0_DTAG_RAM0_PEN D   | R/W1TS | 0h      | Interrupt Pending Status for cpu0_dtag_ram0_pend   |
|     7 | CPU0_IDATA_BANK3_PE ND | R/W1TS | 0h      | Interrupt Pending Status for cpu0_idata_bank3_pend |
|     6 | CPU0_IDATA_BANK2_PE ND | R/W1TS | 0h      | Interrupt Pending Status for cpu0_idata_bank2_pend |
|     5 | CPU0_IDATA_BANK1_PE ND | R/W1TS | 0h      | Interrupt Pending Status for cpu0_idata_bank1_pend |
|     4 | CPU0_IDATA_BANK0_PE ND | R/W1TS | 0h      | Interrupt Pending Status for cpu0_idata_bank0_pend |
|     3 | CPU0_ITAG_RAM3_PEN D   | R/W1TS | 0h      | Interrupt Pending Status for cpu0_itag_ram3_pend   |
|     2 | CPU0_ITAG_RAM2_PEN D   | R/W1TS | 0h      | Interrupt Pending Status for cpu0_itag_ram2_pend   |
|     1 | CPU0_ITAG_RAM1_PEN D   | R/W1TS | 0h      | Interrupt Pending Status for cpu0_itag_ram1_pend   |
|     0 | CPU0_ITAG_RAM0_PEN D   | R/W1TS | 0h      | Interrupt Pending Status for cpu0_itag_ram0_pend   |

## 14.3.3.1.2.22 ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register

## 14.3.3.1.2.22.1 ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register (Offset = 180h) [reset = 0h]

Interrupt Enable Set Register 0

Return to Summary Table

Table 14-9081. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3F00 D180h         |

## Figure 14-4500. ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Name Register

| 31                            | 30                            | 29                            | 28                                          | 27                              | 26                           | 25                           | 24                           |
|-------------------------------|-------------------------------|-------------------------------|---------------------------------------------|---------------------------------|------------------------------|------------------------------|------------------------------|
|                               | RESERVED                      |                               | CPU0_AXI2VB USM_MEM_MS T_RAMECC_E NABLE_SET | CPU0_KS_VIM _RAMECC_EN ABLE_SET | B1TCM0_BANK 1_ENABLE_SE T    | B1TCM0_BANK 0_ENABLE_SE T    | B0TCM0_BANK 1_ENABLE_SE T    |
|                               | NONE                          |                               | R/W1TS                                      | R/W1TS                          | R/W1TS                       | R/W1TS                       | R/W1TS                       |
|                               | 0h                            |                               | 0h                                          | 0h                              | 0h                           | 0h                           | 0h                           |
| 23                            | 22                            | 21                            | 20                                          | 19                              | 18                           | 17                           | 16                           |
| B0TCM0_BANK 0_ENABLE_SE T     | ATCM0_BANK1 _ENABLE_SET       | ATCM0_BANK0 _ENABLE_SET       | CPU0_DDATA_ RAM7_ENABL E_SET                | CPU0_DDATA_ RAM6_ENABL E_SET    | CPU0_DDATA_ RAM5_ENABL E_SET | CPU0_DDATA_ RAM4_ENABL E_SET | CPU0_DDATA_ RAM3_ENABL E_SET |
| R/W1TS                        | R/W1TS                        | R/W1TS                        | R/W1TS                                      | R/W1TS                          | R/W1TS                       | R/W1TS                       | R/W1TS                       |
| 0h                            | 0h                            | 0h                            | 0h                                          | 0h                              | 0h                           | 0h                           | 0h                           |
| 15                            | 14                            | 13                            | 12                                          | 11                              | 10                           | 9                            | 8                            |
| CPU0_DDATA_ RAM2_ENABL E_SET  | CPU0_DDATA_ RAM1_ENABL E_SET  | CPU0_DDATA_ RAM0_ENABL E_SET  | CPU0_DDIRTY _RAM_ENABL E_SET                | CPU0_DTAG_R AM3_ENABLE_ SET     | CPU0_DTAG_R AM2_ENABLE_ SET  | CPU0_DTAG_R AM1_ENABLE_ SET  | CPU0_DTAG_R AM0_ENABLE_ SET  |
| R/W1TS                        | R/W1TS                        | R/W1TS                        | R/W1TS                                      | R/W1TS                          | R/W1TS                       | R/W1TS                       | R/W1TS                       |
| 0h                            | 0h                            | 0h                            | 0h                                          | 0h                              | 0h                           | 0h                           | 0h                           |
| 7                             | 6                             | 5                             | 4                                           | 3                               | 2                            | 1                            | 0                            |
| CPU0_IDATA_B ANK3_ENABLE _SET | CPU0_IDATA_B ANK2_ENABLE _SET | CPU0_IDATA_B ANK1_ENABLE _SET | CPU0_IDATA_B ANK0_ENABLE _SET               | CPU0_ITAG_R AM3_ENABLE_ SET     | CPU0_ITAG_R AM2_ENABLE_ SET  | CPU0_ITAG_R AM1_ENABLE_ SET  | CPU0_ITAG_R AM0_ENABLE_ SET  |
| R/W1TS                        | R/W1TS                        | R/W1TS                        | R/W1TS                                      | R/W1TS                          | R/W1TS                       | R/W1TS                       | R/W1TS                       |
| 0h                            | 0h                            | 0h                            | 0h                                          | 0h                              | 0h                           | 0h                           | 0h                           |

## Table 14-9082. ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register Field Descriptions

| Bit   | Field                                      | Type   | Reset   | Description                                                          |
|-------|--------------------------------------------|--------|---------|----------------------------------------------------------------------|
| 31:29 | RESERVED                                   | NONE   | 0h      | Reserved                                                             |
| 28    | CPU0_AXI2VBUSM_MEM _MST_RAMECC_ENABL E_SET | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_axi2vbusm_mem_mst_ramecc_pend |
| 27    | CPU0_KS_VIM_RAMECC _ENABLE_SET             | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_ks_vim_ramecc_pend            |
| 26    | B1TCM0_BANK1_ENABL E_SET                   | R/W1TS | 0h      | Interrupt Enable Set Register for b1tcm0_bank1_pend                  |
| 25    | B1TCM0_BANK0_ENABL E_SET                   | R/W1TS | 0h      | Interrupt Enable Set Register for b1tcm0_bank0_pend                  |
| 24    | B0TCM0_BANK1_ENABL E_SET                   | R/W1TS | 0h      | Interrupt Enable Set Register for b0tcm0_bank1_pend                  |
| 23    | B0TCM0_BANK0_ENABL E_SET                   | R/W1TS | 0h      | Interrupt Enable Set Register for b0tcm0_bank0_pend                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-9082. ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register Field Descriptions (continued)

|   Bit | Field                        | Type   | Reset   | Description                                             |
|-------|------------------------------|--------|---------|---------------------------------------------------------|
|    22 | ATCM0_BANK1_ENABLE _SET      | R/W1TS | 0h      | Interrupt Enable Set Register for atcm0_bank1_pend      |
|    21 | ATCM0_BANK0_ENABLE _SET      | R/W1TS | 0h      | Interrupt Enable Set Register for atcm0_bank0_pend      |
|    20 | CPU0_DDATA_RAM7_EN ABLE_SET  | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_ddata_ram7_pend  |
|    19 | CPU0_DDATA_RAM6_EN ABLE_SET  | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_ddata_ram6_pend  |
|    18 | CPU0_DDATA_RAM5_EN ABLE_SET  | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_ddata_ram5_pend  |
|    17 | CPU0_DDATA_RAM4_EN ABLE_SET  | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_ddata_ram4_pend  |
|    16 | CPU0_DDATA_RAM3_EN ABLE_SET  | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_ddata_ram3_pend  |
|    15 | CPU0_DDATA_RAM2_EN ABLE_SET  | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_ddata_ram2_pend  |
|    14 | CPU0_DDATA_RAM1_EN ABLE_SET  | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_ddata_ram1_pend  |
|    13 | CPU0_DDATA_RAM0_EN ABLE_SET  | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_ddata_ram0_pend  |
|    12 | CPU0_DDIRTY_RAM_EN ABLE_SET  | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_ddirty_ram_pend  |
|    11 | CPU0_DTAG_RAM3_ENA BLE_SET   | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_dtag_ram3_pend   |
|    10 | CPU0_DTAG_RAM2_ENA BLE_SET   | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_dtag_ram2_pend   |
|     9 | CPU0_DTAG_RAM1_ENA BLE_SET   | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_dtag_ram1_pend   |
|     8 | CPU0_DTAG_RAM0_ENA BLE_SET   | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_dtag_ram0_pend   |
|     7 | CPU0_IDATA_BANK3_EN ABLE_SET | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_idata_bank3_pend |
|     6 | CPU0_IDATA_BANK2_EN ABLE_SET | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_idata_bank2_pend |
|     5 | CPU0_IDATA_BANK1_EN ABLE_SET | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_idata_bank1_pend |
|     4 | CPU0_IDATA_BANK0_EN ABLE_SET | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_idata_bank0_pend |
|     3 | CPU0_ITAG_RAM3_ENA BLE_SET   | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_itag_ram3_pend   |
|     2 | CPU0_ITAG_RAM2_ENA BLE_SET   | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_itag_ram2_pend   |
|     1 | CPU0_ITAG_RAM1_ENA BLE_SET   | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_itag_ram1_pend   |
|     0 | CPU0_ITAG_RAM0_ENA BLE_SET   | R/W1TS | 0h      | Interrupt Enable Set Register for cpu0_itag_ram0_pend   |

## 14.3.3.1.2.23 ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register

## 14.3.3.1.2.23.1 ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register (Offset = 1C0h) [reset = 0h]

Interrupt Enable Clear Register 0

Return to Summary Table

Table 14-9083. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3F00 D1C0h         |

## Figure 14-4501. ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Name Register

| 31                            | 30                            | 29                            | 28                                          | 27                              | 26                           | 25                           | 24                           |
|-------------------------------|-------------------------------|-------------------------------|---------------------------------------------|---------------------------------|------------------------------|------------------------------|------------------------------|
|                               | RESERVED                      |                               | CPU0_AXI2VB USM_MEM_MS T_RAMECC_E NABLE_CLR | CPU0_KS_VIM _RAMECC_EN ABLE_CLR | B1TCM0_BANK 1_ENABLE_CL R    | B1TCM0_BANK 0_ENABLE_CL R    | B0TCM0_BANK 1_ENABLE_CL R    |
|                               | NONE                          |                               | R/W1TC                                      | R/W1TC                          | R/W1TC                       | R/W1TC                       | R/W1TC                       |
|                               | 0h                            |                               | 0h                                          | 0h                              | 0h                           | 0h                           | 0h                           |
| 23                            | 22                            | 21                            | 20                                          | 19                              | 18                           | 17                           | 16                           |
| B0TCM0_BANK 0_ENABLE_CL R     | ATCM0_BANK1 _ENABLE_CLR       | ATCM0_BANK0 _ENABLE_CLR       | CPU0_DDATA_ RAM7_ENABL E_CLR                | CPU0_DDATA_ RAM6_ENABL E_CLR    | CPU0_DDATA_ RAM5_ENABL E_CLR | CPU0_DDATA_ RAM4_ENABL E_CLR | CPU0_DDATA_ RAM3_ENABL E_CLR |
| R/W1TC                        | R/W1TC                        | R/W1TC                        | R/W1TC                                      | R/W1TC                          | R/W1TC                       | R/W1TC                       | R/W1TC                       |
| 0h                            | 0h                            | 0h                            | 0h                                          | 0h                              | 0h                           | 0h                           | 0h                           |
| 15                            | 14                            | 13                            | 12                                          | 11                              | 10                           | 9                            | 8                            |
| CPU0_DDATA_ RAM2_ENABL E_CLR  | CPU0_DDATA_ RAM1_ENABL E_CLR  | CPU0_DDATA_ RAM0_ENABL E_CLR  | CPU0_DDIRTY _RAM_ENABL E_CLR                | CPU0_DTAG_R AM3_ENABLE_ CLR     | CPU0_DTAG_R AM2_ENABLE_ CLR  | CPU0_DTAG_R AM1_ENABLE_ CLR  | CPU0_DTAG_R AM0_ENABLE_ CLR  |
| R/W1TC                        | R/W1TC                        | R/W1TC                        | R/W1TC                                      | R/W1TC                          | R/W1TC                       | R/W1TC                       | R/W1TC                       |
| 0h                            | 0h                            | 0h                            | 0h                                          | 0h                              | 0h                           | 0h                           | 0h                           |
| 7                             | 6                             | 5                             | 4                                           | 3                               | 2                            | 1                            | 0                            |
| CPU0_IDATA_B ANK3_ENABLE _CLR | CPU0_IDATA_B ANK2_ENABLE _CLR | CPU0_IDATA_B ANK1_ENABLE _CLR | CPU0_IDATA_B ANK0_ENABLE _CLR               | CPU0_ITAG_R AM3_ENABLE_ CLR     | CPU0_ITAG_R AM2_ENABLE_ CLR  | CPU0_ITAG_R AM1_ENABLE_ CLR  | CPU0_ITAG_R AM0_ENABLE_ CLR  |
| R/W1TC                        | R/W1TC                        | R/W1TC                        | R/W1TC                                      | R/W1TC                          | R/W1TC                       | R/W1TC                       | R/W1TC                       |
| 0h                            | 0h                            | 0h                            | 0h                                          | 0h                              | 0h                           | 0h                           | 0h                           |

## Table 14-9084. ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register Field Descriptions

| Bit   | Field                                      | Type   | Reset   | Description                                                            |
|-------|--------------------------------------------|--------|---------|------------------------------------------------------------------------|
| 31:29 | RESERVED                                   | NONE   | 0h      | Reserved                                                               |
| 28    | CPU0_AXI2VBUSM_MEM _MST_RAMECC_ENABL E_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_axi2vbusm_mem_mst_ramecc_pend |
| 27    | CPU0_KS_VIM_RAMECC _ENABLE_CLR             | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_ks_vim_ramecc_pend            |
| 26    | B1TCM0_BANK1_ENABL E_CLR                   | R/W1TC | 0h      | Interrupt Enable Clear Register for b1tcm0_bank1_pend                  |
| 25    | B1TCM0_BANK0_ENABL E_CLR                   | R/W1TC | 0h      | Interrupt Enable Clear Register for b1tcm0_bank0_pend                  |
| 24    | B0TCM0_BANK1_ENABL E_CLR                   | R/W1TC | 0h      | Interrupt Enable Clear Register for b0tcm0_bank1_pend                  |
| 23    | B0TCM0_BANK0_ENABL E_CLR                   | R/W1TC | 0h      | Interrupt Enable Clear Register for b0tcm0_bank0_pend                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-9084. ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register Field Descriptions (continued)

|   Bit | Field                        | Type   | Reset   | Description                                               |
|-------|------------------------------|--------|---------|-----------------------------------------------------------|
|    22 | ATCM0_BANK1_ENABLE _CLR      | R/W1TC | 0h      | Interrupt Enable Clear Register for atcm0_bank1_pend      |
|    21 | ATCM0_BANK0_ENABLE _CLR      | R/W1TC | 0h      | Interrupt Enable Clear Register for atcm0_bank0_pend      |
|    20 | CPU0_DDATA_RAM7_EN ABLE_CLR  | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_ddata_ram7_pend  |
|    19 | CPU0_DDATA_RAM6_EN ABLE_CLR  | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_ddata_ram6_pend  |
|    18 | CPU0_DDATA_RAM5_EN ABLE_CLR  | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_ddata_ram5_pend  |
|    17 | CPU0_DDATA_RAM4_EN ABLE_CLR  | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_ddata_ram4_pend  |
|    16 | CPU0_DDATA_RAM3_EN ABLE_CLR  | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_ddata_ram3_pend  |
|    15 | CPU0_DDATA_RAM2_EN ABLE_CLR  | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_ddata_ram2_pend  |
|    14 | CPU0_DDATA_RAM1_EN ABLE_CLR  | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_ddata_ram1_pend  |
|    13 | CPU0_DDATA_RAM0_EN ABLE_CLR  | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_ddata_ram0_pend  |
|    12 | CPU0_DDIRTY_RAM_EN ABLE_CLR  | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_ddirty_ram_pend  |
|    11 | CPU0_DTAG_RAM3_ENA BLE_CLR   | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_dtag_ram3_pend   |
|    10 | CPU0_DTAG_RAM2_ENA BLE_CLR   | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_dtag_ram2_pend   |
|     9 | CPU0_DTAG_RAM1_ENA BLE_CLR   | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_dtag_ram1_pend   |
|     8 | CPU0_DTAG_RAM0_ENA BLE_CLR   | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_dtag_ram0_pend   |
|     7 | CPU0_IDATA_BANK3_EN ABLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_idata_bank3_pend |
|     6 | CPU0_IDATA_BANK2_EN ABLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_idata_bank2_pend |
|     5 | CPU0_IDATA_BANK1_EN ABLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_idata_bank1_pend |
|     4 | CPU0_IDATA_BANK0_EN ABLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_idata_bank0_pend |
|     3 | CPU0_ITAG_RAM3_ENA BLE_CLR   | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_itag_ram3_pend   |
|     2 | CPU0_ITAG_RAM2_ENA BLE_CLR   | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_itag_ram2_pend   |
|     1 | CPU0_ITAG_RAM1_ENA BLE_CLR   | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_itag_ram1_pend   |
|     0 | CPU0_ITAG_RAM0_ENA BLE_CLR   | R/W1TC | 0h      | Interrupt Enable Clear Register for cpu0_itag_ram0_pend   |

## 14.3.3.1.2.24 ECC\_AGGR\_AGGR\_ENABLE\_SET Register

## 14.3.3.1.2.24.1 ECC\_AGGR\_AGGR\_ENABLE\_SET Register (Offset = 200h) [reset = 0h]

AGGR interrupt enable set Register

Return to Summary Table

## Table 14-9085. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3F00 D200h         |

## Figure 14-4502. ECC\_AGGR\_AGGR\_ENABLE\_SET Name Register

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
|          |          | RESERVED |          |          |          | TIMEOUT  | PARITY   |
|          |          | NONE     |          |          |          | R/W1TS   | R/W1TS   |
|          |          | 0h       |          |          |          | 0h       | 0h       |

## Table 14-9086. ECC\_AGGR\_AGGR\_ENABLE\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                   |
|-------|----------|--------|---------|-----------------------------------------------|
| 31:2  | RESERVED | NONE   | 0h      | Reserved                                      |
| 1     | TIMEOUT  | R/W1TS | 0h      | interrupt enable set for svbus timeout errors |
| 0     | PARITY   | R/W1TS | 0h      | interrupt enable set for parity errors        |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.3.1.2.25 ECC\_AGGR\_AGGR\_ENABLE\_CLR Register

## 14.3.3.1.2.25.1 ECC\_AGGR\_AGGR\_ENABLE\_CLR Register (Offset = 204h) [reset = 0h]

AGGR interrupt enable clear Register

Return to Summary Table

## Table 14-9087. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3F00 D204h         |

## Figure 14-4503. ECC\_AGGR\_AGGR\_ENABLE\_CLR Name Register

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
|          |          | RESERVED |          |          |          | TIMEOUT  | PARITY   |
|          |          | NONE     |          |          |          | R/W1TC   | R/W1TC   |
|          |          | 0h       |          |          |          | 0h       | 0h       |

## Table 14-9088. ECC\_AGGR\_AGGR\_ENABLE\_CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                     |
|-------|----------|--------|---------|-------------------------------------------------|
| 31:2  | RESERVED | NONE   | 0h      | Reserved                                        |
| 1     | TIMEOUT  | R/W1TC | 0h      | interrupt enable clear for svbus timeout errors |
| 0     | PARITY   | R/W1TC | 0h      | interrupt enable clear for parity errors        |

## 14.3.3.1.2.26 ECC\_AGGR\_AGGR\_STATUS\_SET Register

## 14.3.3.1.2.26.1 ECC\_AGGR\_AGGR\_STATUS\_SET Register (Offset = 208h) [reset = 0h]

AGGR interrupt status set Register

Return to Summary Table

## Table 14-9089. Instance Table

| Instance Name       | Physical Address   |
|---------------------|--------------------|
| WKUP_R5FSS0_COMMON0 | 3F00 D208h         |

## Figure 14-4504. ECC\_AGGR\_AGGR\_STATUS\_SET Name Register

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
| 0h 0h    |          |                  |          |          |          |          | 0h       |

## Table 14-9090. ECC\_AGGR\_AGGR\_STATUS\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                   |
|-------|----------|--------|---------|-----------------------------------------------|
| 31:4  | RESERVED | NONE   | 0h      | Reserved                                      |
| 3:2   | TIMEOUT  | R/WI   | 0h      | interrupt status set for svbus timeout errors |
| 1:0   | PARITY   | R/WI   | 0h      | interrupt status set for parity errors        |

<!-- image -->