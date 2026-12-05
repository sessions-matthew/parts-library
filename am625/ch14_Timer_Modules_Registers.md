<!-- image -->

## Table 14-19358. K3\_DPHY\_WRAP\_REGS\_LANE Register Field Descriptions (continued)

14.8.7 Timer Modules Registers

|   Bit | Field                 | Type   | Reset   | Description                                                                                                                            |
|-------|-----------------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------|
|     2 | DATA_SWAPDPDN_DL_L _1 | R/W    | 0h      | Swap DP and DN: When enabled, the rx_p and rx_m differential pins will be swapped. 1'b0: Not swapped 1'b1: Swapped Reset Source: rst_n |
|     1 | DATA_SWAPDPDN_DL_L _0 | R/W    | 0h      | Swap DP and DN: When enabled, the rx_p and rx_m differential pins will be swapped. 1'b0: Not swapped 1'b1: Swapped Reset Source: rst_n |
|     0 | CLK_SWAPDPDN_CL_L     | R/W    | 0h      | Swap DP and DN: When enabled, the rx_p and rx_m differential pins will be swapped. 1'b0: Not swapped 1'b1: Swapped Reset Source: rst_n |

## 14.8.7.1 GTC

GTC

14.8.7.1.1 GTC Summaries

## GTC Summaries

## Table 14-19359. GTC\_CFG0 Registers, Base Address=00A8 0000h, Length=1024

| Offset   |   Length | Register Name    | WKUP_GTC0 Physical Address   |
|----------|----------|------------------|------------------------------|
| 0h       |       32 | GTC_CFG0_PID     | 00A8 0000h                   |
| 4h       |       32 | GTC_CFG0_GTC_PID | 00A8 0004h                   |
| 8h       |       32 | GTC_CFG0_PUSHEVT | 00A8 0008h                   |

## Table 14-19360. GTC\_CFG1 Registers, Base Address=00A9 0000h, Length=16384

| Offset   |   Length | Register Name     | WKUP_GTC0 Physical Address   |
|----------|----------|-------------------|------------------------------|
| 0h       |       32 | GTC_CFG1_CNTCR    | 00A9 0000h                   |
| 4h       |       32 | GTC_CFG1_CNTSR    | 00A9 0004h                   |
| 8h       |       32 | GTC_CFG1_CNTCV_LO | 00A9 0008h                   |
| Ch       |       32 | GTC_CFG1_CNTCV_HI | 00A9 000Ch                   |
| 20h      |       32 | GTC_CFG1_CNTFID0  | 00A9 0020h                   |
| 24h      |       32 | GTC_CFG1_CNTFID1  | 00A9 0024h                   |

## Table 14-19361. GTC\_CFG2 Registers, Base Address=00AA 0000h, Length=16384

| Offset   |   Length | Register Name      | WKUP_GTC0 Physical Address   |
|----------|----------|--------------------|------------------------------|
| 0h       |       32 | GTC_CFG2_CNTCVS_LO | 00AA 0000h                   |
| 4h       |       32 | GTC_CFG2_CNTCVS_HI | 00AA 0004h                   |

## Table 14-19362. GTC\_CFG3 Registers, Base Address=00AB 0000h, Length=16384

| Offset   |   Length | Register Name    | WKUP_GTC0 Physical Address   |
|----------|----------|------------------|------------------------------|
| 8h       |       32 | GTC_CFG3_CNTTIDR | 00AB 0008h                   |

14.8.7.1.2 GTC Registers

GTC Registers

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.7.1.2.1 GTC\_CFG0\_PID Register

## 14.8.7.1.2.1.1 GTC\_CFG0\_PID Register (Offset = 0h) [reset = 61800209h]

PID register

Return to Summary Table

## Table 14-19363. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_GTC0       | 00A8 0000h         |

## Figure 14-9571. GTC\_CFG0\_PID Name Register

| 31        | 30        | 29        | 28        | 27        | 26                | 25        | 24        |
|-----------|-----------|-----------|-----------|-----------|-------------------|-----------|-----------|
| PID_MSB16 | PID_MSB16 | PID_MSB16 | PID_MSB16 | PID_MSB16 | PID_MSB16         | PID_MSB16 | PID_MSB16 |
| 22        | 22        | 22        | 22        | 22        | 22                | 22        | 22        |
| 21        | 21        | 21        | 21        | 21        | 21                | 21        | 21        |
| 23 20     | 19        | 18        | 17        | 16        | PID_MSB16 R 6180h | 14        | 13        |
| 12        | 12        | 12        | 12        | 12        | 12                | 12        | 12        |
| 11        | 11        | 11        | 11        | 11        | 11                | 11        | 11        |
| 10        | 10        | 10        | 10        | 10        | 10                | 10        | 10        |
| 15 9      | 8         | PID_MISC  | PID_MAJOR |           | R                 | R         |           |
| 0h        | 0h        | 0h        | 0h        | 0h        |                   | 2h        |           |
| 7 6 5     | 3         |           |           | 1         | 2                 | 4         |           |
|           |           |           |           |           |                   | 0         | PID_MINOR |
| 0h 9h     |           |           |           |           |                   |           |           |

## Table 14-19364. GTC\_CFG0\_PID Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description               |
|-------|------------|--------|---------|---------------------------|
| 31:16 | PID_MSB16  | R      | 6180h   | Reset Source: mod_g_rst_n |
| 15:11 | PID_MISC   | R      | 0h      | Reset Source: mod_g_rst_n |
| 10:8  | PID_MAJOR  | R      | 2h      | Reset Source: mod_g_rst_n |
| 7:6   | PID_CUSTOM | R      | 0h      | Reset Source: mod_g_rst_n |
| 5:0   | PID_MINOR  | R      | 9h      | Reset Source: mod_g_rst_n |

## 14.8.7.1.2.2 GTC\_CFG0\_GTC\_PID Register

## 14.8.7.1.2.2.1 GTC\_CFG0\_GTC\_PID Register (Offset = 4h) [reset = 661A0000h]

Return to Summary Table

Table 14-19365. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_GTC0       | 00A8 0004h         |

## Figure 14-9572. GTC\_CFG0\_GTC\_PID Name Register

| 31             | 30             | 29              | 28              | 27              | 26              | 25              | 24              |
|----------------|----------------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|
| GTC_PID_SCHEME | GTC_PID_SCHEME | GTC_PID_BU      | GTC_PID_BU      | GTC_PID_FUNC    | GTC_PID_FUNC    | GTC_PID_FUNC    | GTC_PID_FUNC    |
| R              | R              | R               | R               | R               | R               | R               | R               |
| 1h             | 1h             | 2h              | 2h              | 61Ah            | 61Ah            | 61Ah            | 61Ah            |
| 23             | 22             | 21              | 20              | 19              | 18              | 17              | 16              |
| GTC_PID_FUNC   | GTC_PID_FUNC   | GTC_PID_FUNC    | GTC_PID_FUNC    | GTC_PID_FUNC    | GTC_PID_FUNC    | GTC_PID_FUNC    | GTC_PID_FUNC    |
| R              | R              | R               | R               | R               | R               | R               | R               |
| 61Ah           | 61Ah           | 61Ah            | 61Ah            | 61Ah            | 61Ah            | 61Ah            | 61Ah            |
| 15             | 14             | 13              | 12              | 11              | 10              | 9               | 8               |
| GTC_PID_R_RTL  | GTC_PID_R_RTL  | GTC_PID_R_RTL   | GTC_PID_R_RTL   | GTC_PID_R_RTL   | GTC_PID_X_MAJOR | GTC_PID_X_MAJOR | GTC_PID_X_MAJOR |
| R              | R              | R               | R               | R               | R               | R               | R               |
| X              | X              | X               | X               | X               | X               | X               | X               |
| 7              | 6              | 5               | 4               | 3               | 2               | 1               | 0               |
| GTC_PID_CUSTOM | GTC_PID_CUSTOM | GTC_PID_Y_MINOR | GTC_PID_Y_MINOR | GTC_PID_Y_MINOR | GTC_PID_Y_MINOR | GTC_PID_Y_MINOR | GTC_PID_Y_MINOR |
| R              | R              | R               | R               | R               | R               | R               | R               |
| X              | X              | X               | X               | X               | X               | X               | X               |

## Table 14-19366. GTC\_CFG0\_GTC\_PID Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                         |
|-------|-----------------|--------|---------|-------------------------------------------------------------------------------------|
| 31:30 | GTC_PID_SCHEME  | R      | 1h      | PID follows new scheme Reset Source: mod_por_rst_n                                  |
| 29:28 | GTC_PID_BU      | R      | 2h      | Business unit - Processors Reset Source: mod_por_rst_n                              |
| 27:16 | GTC_PID_FUNC    | R      | 61Ah    | Module functional identifier - GTC module Reset Source: mod_por_rst_n               |
| 15:11 | GTC_PID_R_RTL   | R      | X       | RTL revision number - actual value determined by RTL Reset Source: mod_por_rst_n    |
| 10:8  | GTC_PID_X_MAJOR | R      | X       | Major revision number - actual value determined by RTL Reset Source: mod_por_rst_n  |
| 7:6   | GTC_PID_CUSTOM  | R      | X       | Custom revision number - actual value determined by RTL Reset Source: mod_por_rst_n |
| 5:0   | GTC_PID_Y_MINOR | R      | X       | Minor revision number - actual value determined by RTL Reset Source: mod_por_rst_n  |

<!-- image -->

<!-- image -->

## 14.8.7.1.2.3 GTC\_CFG0\_PUSHEVT Register

## 14.8.7.1.2.3.1 GTC\_CFG0\_PUSHEVT Register (Offset = 8h) [reset = 0h]

Return to Summary Table

Table 14-19367. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_GTC0       | 00A8 0008h         |

## Figure 14-9573. GTC\_CFG0\_PUSHEVT Name Register

| 31       | 30       | 29                 | 28                 | 27                 | 26                 | 25                 | 24                 |
|----------|----------|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|
| RESERVED | RESERVED | RESERVED           | RESERVED           | RESERVED           | RESERVED           | RESERVED           | RESERVED           |
| NONE     | NONE     | NONE               | NONE               | NONE               | NONE               | NONE               | NONE               |
| 0h       | 0h       | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 |
| 23       | 22       | 21                 | 20                 | 19                 | 18                 | 17                 | 16                 |
| RESERVED | RESERVED | RESERVED           | RESERVED           | RESERVED           | RESERVED           | RESERVED           | RESERVED           |
| NONE     | NONE     | NONE               | NONE               | NONE               | NONE               | NONE               | NONE               |
| 0h       | 0h       | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 |
| 15       | 14       | 13                 | 12                 | 11                 | 10                 | 9                  | 8                  |
| RESERVED | RESERVED | RESERVED           | RESERVED           | RESERVED           | RESERVED           | RESERVED           | RESERVED           |
| NONE     | NONE     | NONE               | NONE               | NONE               | NONE               | NONE               | NONE               |
| 0h       | 0h       | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 |
| 7        | 6        | 5                  | 4                  | 3                  | 2                  | 1                  | 0                  |
| RESERVED | RESERVED | PUSHEVT_EXPBIT_SEL | PUSHEVT_EXPBIT_SEL | PUSHEVT_EXPBIT_SEL | PUSHEVT_EXPBIT_SEL | PUSHEVT_EXPBIT_SEL | PUSHEVT_EXPBIT_SEL |
| NONE     | NONE     | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                |
| 0h       | 0h       | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 |

## Table 14-19368. GTC\_CFG0\_PUSHEVT Register Field Descriptions

| Bit   | Field              | Type   | Reset   | Description                                                                                                                                                                            |
|-------|--------------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED           | NONE   | 0h      | Reserved                                                                                                                                                                               |
| 5:0   | PUSHEVT_EXPBIT_SEL | R/W    | 0h      | Selects which bit [63:0] of the System Counter value is exported on the push_evt output. This field controls the 64:1 mux that drives the push_evt output. Reset Source: mod_por_rst_n |

## 14.8.7.1.2.4 GTC\_CFG1\_CNTCR Register

## 14.8.7.1.2.4.1 GTC\_CFG1\_CNTCR Register (Offset = 0h) [reset = 0h]

Return to Summary Table

Table 14-19369. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_GTC0       | 00A9 0000h         |

## Figure 14-9574. GTC\_CFG1\_CNTCR Name Register

| 31            | 30          | 29          | 28          | 27            | 26          | 25          | 24          |
|---------------|-------------|-------------|-------------|---------------|-------------|-------------|-------------|
| CNTCR_FCREQ   | CNTCR_FCREQ | CNTCR_FCREQ | CNTCR_FCREQ | CNTCR_FCREQ   | CNTCR_FCREQ | CNTCR_FCREQ | CNTCR_FCREQ |
| 22            | 22          | 22          | 22          | 22            | 22          | 22          | 22          |
| 21            | 21          | 21          | 21          | 21            | 21          | 21          | 21          |
| 23 20 R 0h 15 | 19          | 18          | 17          | 16            | CNTCR_FCREQ | 14          | 13          |
| 12            | 12          | 12          | 12          | 12            | 12          | 12          | 12          |
| 11            | 11          | 11          | 11          | 11            | 11          | 11          | 11          |
| 10            | 10          | 10          | 10          | 10            | 10          | 10          | 10          |
| 9 R 0h 7      | 8           | CNTCR_FCREQ | 6           | 5             | 4           | 3           | 2           |
| 1             | 1           | 1           | 1           | 1             | 1           | 1           | 1           |
| 0             | 0           | 0           | 0           | 0             | 0           | 0           | 0           |
| RESERVED      | RESERVED    | RESERVED    | RESERVED    | RESERVED      | RESERVED    | RESERVED    | RESERVED    |
| CNTCR_EN      | NONE        | R/W         | R/W         | CNTCR_HDBG 0h | 0h          | 0h          |             |

## Table 14-19370. GTC\_CFG1\_CNTCR Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                          |
|-------|-------------|--------|---------|------------------------------------------------------|
| 31:8  | CNTCR_FCREQ | R      | 0h      | Frequency Change Request Reset Source: mod_por_rst_n |
| 7:2   | RESERVED    | NONE   | 0h      | Reserved                                             |
| 1     | CNTCR_HDBG  | R/W    | 0h      | Halt on Debug Reset Source: mod_por_rst_n            |
| 0     | CNTCR_EN    | R/W    | 0h      | Enable System Counter Reset Source: mod_por_rst_n    |

<!-- image -->

<!-- image -->

## 14.8.7.1.2.5 GTC\_CFG1\_CNTSR Register

## 14.8.7.1.2.5.1 GTC\_CFG1\_CNTSR Register (Offset = 4h) [reset = 0h]

Return to Summary Table

Table 14-19371. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_GTC0       | 00A9 0004h         |

## Figure 14-9575. GTC\_CFG1\_CNTSR Name Register

| 31          | 30          | 29          | 28          | 27          | 26            | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|---------------|-------------|-------------|
| CNTSR_FCACK | CNTSR_FCACK | CNTSR_FCACK | CNTSR_FCACK | CNTSR_FCACK | CNTSR_FCACK   | CNTSR_FCACK | CNTSR_FCACK |
| 22          | 22          | 22          | 22          | 22          | 22            | 22          | 22          |
| 21          | 21          | 21          | 21          | 21          | 21            | 21          | 21          |
| 23 20 15    | 19          | 18          | 17          | 16          | CNTSR_FCACK   | R 0h 14     | 13          |
| 12          | 12          | 12          | 12          | 12          | 12            | 12          | 12          |
| 11          | 11          | 11          | 11          | 11          | 11            | 11          | 11          |
| 10          | 10          | 10          | 10          | 10          | 10            | 10          | 10          |
| 9 7         | 8           | CNTSR_FCACK | 6           | 5           | 4             | R 0h 3      | 2           |
| 1           | 1           | 1           | 1           | 1           | 1             | 1           | 1           |
| 0           | 0           | 0           | 0           | 0           | 0             | 0           | 0           |
| RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED    | RESERVED      | RESERVED    | RESERVED    |
| RESERVED    | NONE        | R           | NONE        | X           | CNTSR_DBGH 0h | 0h          |             |

## Table 14-19372. GTC\_CFG1\_CNTSR Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                             |
|-------|-------------|--------|---------|---------------------------------------------------------|
| 31:8  | CNTSR_FCACK | R      | 0h      | Frequency Change Ackowledge Reset Source: mod_por_rst_n |
| 7:2   | RESERVED    | NONE   | 0h      | Reserved                                                |
| 1     | CNTSR_DBGH  | R      | X       | Debug Halt Reset Source: mod_por_rst_n                  |
| 0     | RESERVED    | NONE   | 0h      | Reserved                                                |

## 14.8.7.1.2.6 GTC\_CFG1\_CNTCV\_LO Register

## 14.8.7.1.2.6.1 GTC\_CFG1\_CNTCV\_LO Register (Offset = 8h) [reset = 0h]

Return to Summary Table

Table 14-19373. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_GTC0       | 00A9 0008h         |

## Figure 14-9576. GTC\_CFG1\_CNTCV\_LO Name Register

| 31                  | 30                  | 29                  | 28                  | 27                  | 26                  | 25                  | 24                  |
|---------------------|---------------------|---------------------|---------------------|---------------------|---------------------|---------------------|---------------------|
| CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE |
| R                   | R                   | R                   | R                   | R                   | R                   | R                   | R                   |
| X                   | X                   | X                   | X                   | X                   | X                   | X                   | X                   |
| 23                  | 22                  | 21                  | 20                  | 19                  | 18                  | 17                  | 16                  |
| CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE |
| R                   | R                   | R                   | R                   | R                   | R                   | R                   | R                   |
| X                   | X                   | X                   | X                   | X                   | X                   | X                   | X                   |
| 15                  | 14                  | 13                  | 12                  | 11                  | 10                  | 9                   | 8                   |
| CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE |
| R                   | R                   | R                   | R                   | R                   | R                   | R                   | R                   |
| X                   | X                   | X                   | X                   | X                   | X                   | X                   | X                   |
| 7                   | 6                   | 5                   | 4                   | 3                   | 2                   | 1                   | 0                   |
| CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE | CNTCV_LO_COUNTVALUE |
| R                   | R                   | R                   | R                   | R                   | R                   | R                   | R                   |
| X                   | X                   | X                   | X                   | X                   | X                   | X                   | X                   |

## Table 14-19374. GTC\_CFG1\_CNTCV\_LO Register Field Descriptions

| Bit   | Field                | Type   | Reset   | Description                                                                    |
|-------|----------------------|--------|---------|--------------------------------------------------------------------------------|
| 31:0  | CNTCV_LO_COUNTVAL UE | R      | X       | Indicates bits [31:0] of the System Counter value. Reset Source: mod_por_rst_n |

<!-- image -->

<!-- image -->

## 14.8.7.1.2.7 GTC\_CFG1\_CNTCV\_HI Register

## 14.8.7.1.2.7.1 GTC\_CFG1\_CNTCV\_HI Register (Offset = Ch) [reset = 0h]

Return to Summary Table

Table 14-19375. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_GTC0       | 00A9 000Ch         |

## Figure 14-9577. GTC\_CFG1\_CNTCV\_HI Name Register

| 31                  | 30                  | 29                  | 28                  | 27                  | 26                  | 25                  | 24                  |
|---------------------|---------------------|---------------------|---------------------|---------------------|---------------------|---------------------|---------------------|
| CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE |
| R                   | R                   | R                   | R                   | R                   | R                   | R                   | R                   |
| X                   | X                   | X                   | X                   | X                   | X                   | X                   | X                   |
| 23                  | 22                  | 21                  | 20                  | 19                  | 18                  | 17                  | 16                  |
| CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE |
| R                   | R                   | R                   | R                   | R                   | R                   | R                   | R                   |
| X                   | X                   | X                   | X                   | X                   | X                   | X                   | X                   |
| 15                  | 14                  | 13                  | 12                  | 11                  | 10                  | 9                   | 8                   |
| CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE |
| R                   | R                   | R                   | R                   | R                   | R                   | R                   | R                   |
| X                   | X                   | X                   | X                   | X                   | X                   | X                   | X                   |
| 7                   | 6                   | 5                   | 4                   | 3                   | 2                   | 1                   | 0                   |
| CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE | CNTCV_HI_COUNTVALUE |
| R                   | R                   | R                   | R                   | R                   | R                   | R                   | R                   |
| X                   | X                   | X                   | X                   | X                   | X                   | X                   | X                   |

## Table 14-19376. GTC\_CFG1\_CNTCV\_HI Register Field Descriptions

| Bit   | Field                | Type   | Reset   | Description                                                                     |
|-------|----------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:0  | CNTCV_HI_COUNTVALU E | R      | X       | Indicates bits [63:32] of the System Counter value. Reset Source: mod_por_rst_n |

## 14.8.7.1.2.8 GTC\_CFG1\_CNTFID0 Register

## 14.8.7.1.2.8.1 GTC\_CFG1\_CNTFID0 Register (Offset = 20h) [reset = 0h]

Return to Summary Table

Table 14-19377. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_GTC0       | 00A9 0020h         |

## Figure 14-9578. GTC\_CFG1\_CNTFID0 Name Register

| 31                | 30                | 29                | 28                | 27                | 26                | 25                | 24                |
|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|
| CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 23                | 22                | 21                | 20                | 19                | 18                | 17                | 16                |
| CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 15                | 14                | 13                | 12                | 11                | 10                | 9                 | 8                 |
| CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 7                 | 6                 | 5                 | 4                 | 3                 | 2                 | 1                 | 0                 |
| CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE | CNTFID0_FREQVALUE |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |

## Table 14-19378. GTC\_CFG1\_CNTFID0 Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                  |
|-------|-------------------|--------|---------|----------------------------------------------------------------------------------------------|
| 31:0  | CNTFID0_FREQVALUE | R/W    | 0h      | Indicates the base update frequency of the System Counter in Hz. Reset Source: mod_por_rst_n |

<!-- image -->

<!-- image -->

## 14.8.7.1.2.9 GTC\_CFG1\_CNTFID1 Register

## 14.8.7.1.2.9.1 GTC\_CFG1\_CNTFID1 Register (Offset = 24h) [reset = 0h]

Return to Summary Table

Table 14-19379. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_GTC0       | 00A9 0024h         |

## Figure 14-9579. GTC\_CFG1\_CNTFID1 Name Register

| 31                | 30                | 29                | 28                | 27                | 26                | 25                | 24                |
|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|
| CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE |
| R                 | R                 | R                 | R                 | R                 | R                 | R                 | R                 |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 23                | 22                | 21                | 20                | 19                | 18                | 17                | 16                |
| CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE |
| R                 | R                 | R                 | R                 | R                 | R                 | R                 | R                 |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 15                | 14                | 13                | 12                | 11                | 10                | 9                 | 8                 |
| CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE |
| R                 | R                 | R                 | R                 | R                 | R                 | R                 | R                 |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 7                 | 6                 | 5                 | 4                 | 3                 | 2                 | 1                 | 0                 |
| CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE | CNTFID1_FREQVALUE |
| R                 | R                 | R                 | R                 | R                 | R                 | R                 | R                 |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |

## Table 14-19380. GTC\_CFG1\_CNTFID1 Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                               |
|-------|-------------------|--------|---------|-----------------------------------------------------------|
| 31:0  | CNTFID1_FREQVALUE | R      | 0h      | Frequency table end indicator Reset Source: mod_por_rst_n |

## 14.8.7.1.2.10 GTC\_CFG2\_CNTCVS\_LO Register

## 14.8.7.1.2.10.1 GTC\_CFG2\_CNTCVS\_LO Register (Offset = 0h) [reset = 0h]

## Return to Summary Table

Table 14-19381. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_GTC0       | 00AA 0000h         |

## Figure 14-9580. GTC\_CFG2\_CNTCVS\_LO Name Register

| 31                   | 30                   | 29                   | 28                   | 27                   | 26                   | 25                   | 24                   |
|----------------------|----------------------|----------------------|----------------------|----------------------|----------------------|----------------------|----------------------|
| CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE |
| R                    | R                    | R                    | R                    | R                    | R                    | R                    | R                    |
| X                    | X                    | X                    | X                    | X                    | X                    | X                    | X                    |
| 23                   | 22                   | 21                   | 20                   | 19                   | 18                   | 17                   | 16                   |
| CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE |
| R                    | R                    | R                    | R                    | R                    | R                    | R                    | R                    |
| X                    | X                    | X                    | X                    | X                    | X                    | X                    | X                    |
| 15                   | 14                   | 13                   | 12                   | 11                   | 10                   | 9                    | 8                    |
| CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE |
| R                    | R                    | R                    | R                    | R                    | R                    | R                    | R                    |
| X                    | X                    | X                    | X                    | X                    | X                    | X                    | X                    |
| 7                    | 6                    | 5                    | 4                    | 3                    | 2                    | 1                    | 0                    |
| CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE | CNTCVS_LO_COUNTVALUE |
| R                    | R                    | R                    | R                    | R                    | R                    | R                    | R                    |
| X                    | X                    | X                    | X                    | X                    | X                    | X                    | X                    |

## Table 14-19382. GTC\_CFG2\_CNTCVS\_LO Register Field Descriptions

| Bit   | Field                 | Type   | Reset   | Description                                                                    |
|-------|-----------------------|--------|---------|--------------------------------------------------------------------------------|
| 31:0  | CNTCVS_LO_COUNTVA LUE | R      | X       | Indicates bits [31:0] of the System Counter value. Reset Source: mod_por_rst_n |

<!-- image -->

<!-- image -->

## 14.8.7.1.2.11 GTC\_CFG2\_CNTCVS\_HI Register

## 14.8.7.1.2.11.1 GTC\_CFG2\_CNTCVS\_HI Register (Offset = 4h) [reset = 0h]

Return to Summary Table

Table 14-19383. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_GTC0       | 00AA 0004h         |

## Figure 14-9581. GTC\_CFG2\_CNTCVS\_HI Name Register

| 31                   | 30                   | 29                   | 28                   | 27                   | 26                   | 25                   | 24                   |
|----------------------|----------------------|----------------------|----------------------|----------------------|----------------------|----------------------|----------------------|
| CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE |
| R                    | R                    | R                    | R                    | R                    | R                    | R                    | R                    |
| X                    | X                    | X                    | X                    | X                    | X                    | X                    | X                    |
| 23                   | 22                   | 21                   | 20                   | 19                   | 18                   | 17                   | 16                   |
| CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE |
| R                    | R                    | R                    | R                    | R                    | R                    | R                    | R                    |
| X                    | X                    | X                    | X                    | X                    | X                    | X                    | X                    |
| 15                   | 14                   | 13                   | 12                   | 11                   | 10                   | 9                    | 8                    |
| CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE |
| R                    | R                    | R                    | R                    | R                    | R                    | R                    | R                    |
| X                    | X                    | X                    | X                    | X                    | X                    | X                    | X                    |
| 7                    | 6                    | 5                    | 4                    | 3                    | 2                    | 1                    | 0                    |
| CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE | CNTCVS_HI_COUNTVALUE |
| R                    | R                    | R                    | R                    | R                    | R                    | R                    | R                    |
| X                    | X                    | X                    | X                    | X                    | X                    | X                    | X                    |

## Table 14-19384. GTC\_CFG2\_CNTCVS\_HI Register Field Descriptions

| Bit   | Field                 | Type   | Reset   | Description                                                                     |
|-------|-----------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:0  | CNTCVS_HI_COUNTVAL UE | R      | X       | Indicates bits [63:32] of the System Counter value. Reset Source: mod_por_rst_n |

## 14.8.7.1.2.12 GTC\_CFG3\_CNTTIDR Register

## 14.8.7.1.2.12.1 GTC\_CFG3\_CNTTIDR Register (Offset = 8h) [reset = 0h]

Return to Summary Table

Table 14-19385. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_GTC0       | 00AB 0008h         |

## Figure 14-9582. GTC\_CFG3\_CNTTIDR Name Register

|   31 | 30             | 29             | 28             | 27             | 26             | 25             | 24             |
|------|----------------|----------------|----------------|----------------|----------------|----------------|----------------|
|      | CNTTIDR_FRAME7 | CNTTIDR_FRAME7 | CNTTIDR_FRAME7 | CNTTIDR_FRAME6 | CNTTIDR_FRAME6 | CNTTIDR_FRAME6 | CNTTIDR_FRAME6 |
|      | R              | R              | R              | R              | R              | R              | R              |
|      | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             |
|   23 | 22             | 21             | 20             | 19             | 18             | 17             | 16             |
|      | CNTTIDR_FRAME5 | CNTTIDR_FRAME5 | CNTTIDR_FRAME5 | CNTTIDR_FRAME4 | CNTTIDR_FRAME4 | CNTTIDR_FRAME4 | CNTTIDR_FRAME4 |
|      | R              | R              | R              | R              | R              | R              | R              |
|      | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             |
|   15 | 14             | 13             | 12             | 11             | 10             | 9              | 8              |
|      | CNTTIDR_FRAME3 | CNTTIDR_FRAME3 | CNTTIDR_FRAME3 | CNTTIDR_FRAME2 | CNTTIDR_FRAME2 | CNTTIDR_FRAME2 | CNTTIDR_FRAME2 |
|      | R              | R              | R              | R              | R              | R              | R              |
|      | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             |
|    7 | 6              | 5              | 4              | 3              | 2              | 1              | 0              |
|      | CNTTIDR_FRAME1 | CNTTIDR_FRAME1 | CNTTIDR_FRAME1 | CNTTIDR_FRAME0 | CNTTIDR_FRAME0 | CNTTIDR_FRAME0 | CNTTIDR_FRAME0 |
|      | R              | R              | R              | R              | R              | R              | R              |
|      | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             |

## Table 14-19386. GTC\_CFG3\_CNTTIDR Register Field Descriptions

| Bit   | Field          | Type   | Reset   | Description                                                                                                     |
|-------|----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------|
| 31:28 | CNTTIDR_FRAME7 | R      | 0h      | Indicates the features of timer frame7. Each 4 bit field has the following meaning: Reset Source: mod_por_rst_n |
| 27:24 | CNTTIDR_FRAME6 | R      | 0h      | Indicates the features of timer frame6. Each 4 bit field has the following meaning: Reset Source: mod_por_rst_n |
| 23:20 | CNTTIDR_FRAME5 | R      | 0h      | Indicates the features of timer frame5. Each 4 bit field has the following meaning: Reset Source: mod_por_rst_n |
| 19:16 | CNTTIDR_FRAME4 | R      | 0h      | Indicates the features of timer frame4. Each 4 bit field has the following meaning: Reset Source: mod_por_rst_n |
| 15:12 | CNTTIDR_FRAME3 | R      | 0h      | Indicates the features of timer frame3. Each 4 bit field has the following meaning: Reset Source: mod_por_rst_n |
| 11:8  | CNTTIDR_FRAME2 | R      | 0h      | Indicates the features of timer frame2. Each 4 bit field has the following meaning: Reset Source: mod_por_rst_n |
| 7:4   | CNTTIDR_FRAME1 | R      | 0h      | Indicates the features of timer frame1. Each 4 bit field has the following meaning: Reset Source: mod_por_rst_n |

<!-- image -->

<!-- image -->

## Table 14-19386. GTC\_CFG3\_CNTTIDR Register Field Descriptions (continued)

| Bit   | Field          | Type   | Reset   | Description                                                                                                     |
|-------|----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------|
| 3:0   | CNTTIDR_FRAME0 | R      | 0h      | Indicates the features of timer frame0. Each 4 bit field has the following meaning: Reset Source: mod_por_rst_n |

## 14.8.7.2 RTI

## RTI

14.8.7.2.1 RTI Summaries

## RTI Summaries

Table 14-19387. SMS\_TIFS\_WDT\_RTI Registers, Base Address=4413 5000h, Length=256

| Offset   |   Length | Register Name                 | SMS0_RTI_0 Physical Address   |
|----------|----------|-------------------------------|-------------------------------|
| 0h       |       32 | SMS_TIFS_WDT_RTI_GCTRL        | 4413 5000h                    |
| 4h       |       32 | SMS_TIFS_WDT_RTI_TBCTRL       | 4413 5004h                    |
| 8h       |       32 | SMS_TIFS_WDT_RTI_CAPCTRL      | 4413 5008h                    |
| Ch       |       32 | SMS_TIFS_WDT_RTI_COMPCTRL     | 4413 500Ch                    |
| 10h      |       32 | SMS_TIFS_WDT_RTI_FRC0         | 4413 5010h                    |
| 14h      |       32 | SMS_TIFS_WDT_RTI_UC0          | 4413 5014h                    |
| 18h      |       32 | SMS_TIFS_WDT_RTI_CPUC0        | 4413 5018h                    |
| 20h      |       32 | SMS_TIFS_WDT_RTI_CAFRC0       | 4413 5020h                    |
| 24h      |       32 | SMS_TIFS_WDT_RTI_CAUC0        | 4413 5024h                    |
| 30h      |       32 | SMS_TIFS_WDT_RTI_FRC1         | 4413 5030h                    |
| 34h      |       32 | SMS_TIFS_WDT_RTI_UC1          | 4413 5034h                    |
| 38h      |       32 | SMS_TIFS_WDT_RTI_CPUC1        | 4413 5038h                    |
| 40h      |       32 | SMS_TIFS_WDT_RTI_CAFRC1       | 4413 5040h                    |
| 44h      |       32 | SMS_TIFS_WDT_RTI_CAUC1        | 4413 5044h                    |
| 50h      |       32 | SMS_TIFS_WDT_RTI_COMP0        | 4413 5050h                    |
| 54h      |       32 | SMS_TIFS_WDT_RTI_UDCP0        | 4413 5054h                    |
| 58h      |       32 | SMS_TIFS_WDT_RTI_COMP1        | 4413 5058h                    |
| 5Ch      |       32 | SMS_TIFS_WDT_RTI_UDCP1        | 4413 505Ch                    |
| 60h      |       32 | SMS_TIFS_WDT_RTI_COMP2        | 4413 5060h                    |
| 64h      |       32 | SMS_TIFS_WDT_RTI_UDCP2        | 4413 5064h                    |
| 68h      |       32 | SMS_TIFS_WDT_RTI_COMP3        | 4413 5068h                    |
| 6Ch      |       32 | SMS_TIFS_WDT_RTI_UDCP3        | 4413 506Ch                    |
| 70h      |       32 | SMS_TIFS_WDT_RTI_TBLCOMP      | 4413 5070h                    |
| 74h      |       32 | SMS_TIFS_WDT_RTI_TBHCOMP      | 4413 5074h                    |
| 80h      |       32 | SMS_TIFS_WDT_RTI_SETINT       | 4413 5080h                    |
| 84h      |       32 | SMS_TIFS_WDT_RTI_CLEARINT     | 4413 5084h                    |
| 88h      |       32 | SMS_TIFS_WDT_RTI_INTFLAG      | 4413 5088h                    |
| 90h      |       32 | SMS_TIFS_WDT_RTI_DWDCTRL      | 4413 5090h                    |
| 94h      |       32 | SMS_TIFS_WDT_RTI_DWDPRLD      | 4413 5094h                    |
| 98h      |       32 | SMS_TIFS_WDT_RTI_WDSTATUS     | 4413 5098h                    |
| 9Ch      |       32 | SMS_TIFS_WDT_RTI_WDKEY        | 4413 509Ch                    |
| A0h      |       32 | SMS_TIFS_WDT_RTI_DWDCNTR      | 4413 50A0h                    |
| A4h      |       32 | SMS_TIFS_WDT_RTI_WWDRXNCTRL   | 4413 50A4h                    |
| A8h      |       32 | SMS_TIFS_WDT_RTI_WWDSIZECTRL  | 4413 50A8h                    |
| ACh      |       32 | SMS_TIFS_WDT_RTI_INTCLRENABLE | 4413 50ACh                    |
| B0h      |       32 | SMS_TIFS_WDT_RTI_COMP0CLR     | 4413 50B0h                    |
| B4h      |       32 | SMS_TIFS_WDT_RTI_COMP1CLR     | 4413 50B4h                    |
| B8h      |       32 | SMS_TIFS_WDT_RTI_COMP2CLR     | 4413 50B8h                    |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19387. SMS\_TIFS\_WDT\_RTI Registers, Base Address=4413 5000h, Length=256 (continued)

| Offset   |   Length | Register Name             | SMS0_RTI_0 Physical Address   |
|----------|----------|---------------------------|-------------------------------|
| BCh      |       32 | SMS_TIFS_WDT_RTI_COMP3CLR | 4413 50BCh                    |

14.8.7.2.2 RTI Registers

RTI Registers

## 14.8.7.2.2.1 SMS\_TIFS\_WDT\_RTI\_GCTRL Register

## 14.8.7.2.2.1.1 SMS\_TIFS\_WDT\_RTI\_GCTRL Register (Offset = 0h) [reset = 0h]

RTI Global Control Register

Return to Summary Table

## Table 14-19388. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5000h         |

## Figure 14-9583. SMS\_TIFS\_WDT\_RTI\_GCTRL Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | NTUSEL   | NTUSEL   | NTUSEL   | NTUSEL   |
| NONE     | NONE     | NONE     | NONE     |          | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       |          | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| COS      |          |          |          | RESERVED |          |          |          |
| R/W      |          |          |          | NONE     |          |          |          |
| 0h       |          |          |          | 0h       |          |          |          |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | CNT1EN   | CNT0EN   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19389. SMS\_TIFS\_WDT\_RTI\_GCTRL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| 19:16 | NTUSEL   | R/W    | 0h      | These bits determine which NTU input signal is used as external timebase. There are up to four inputs supported with four valid selection combinations. Any invalid selection value written to the NTUSEL bit-field will result in a TIED LOW being used as the NTU signal. The NTU signal will also be TIED LOW in case of a single-bit flip as it will result in an invalid combination of NTUSEL. User and privilege mode (read): 0000 = NTU0 0101 = NTU1 1010 = NTU2 1111 = NTU3 other = tied to '0' Privilege mode (write): 0000 = NTU0 0101 = NTU1 1010 = NTU2 1111 = NTU3 other = tied to '0' Reset Source: sms_custom_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19389. SMS\_TIFS\_WDT\_RTI\_GCTRL Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                        |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15    | COS      | R/W    | 0h      | This bit determines if both counters are stopped when the device goes into debug mode or if they continue counting. User and privilege mode (read): 0 = counters are stopped while in debug mode 1 = counters are running while in debug mode Privilege mode (write): 0 = stop counters in debug mode 1 = continue counting in debug mode Reset Source: sms_custom_rst_mod_g_rst_n |
| 14:2  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                           |
| 1     | CNT1EN   | R/W    | 0h      | The CNT1EN bit starts and stops the operation of counter block 1 (UC1 and FRC1). User and privilege mode (read): 0 = counters are stopped 1 = counters are running Privilege mode (write): 0 = stop counters 1 = start counters Reset Source: sms_custom_rst_mod_g_rst_n                                                                                                           |
| 0     | CNT0EN   | R/W    | 0h      | The CNT0EN bit starts and stops the operation of counter block 0 (UC0 and FRC0). User and privilege mode (read): 0 = counters are stopped 1 = counters are running Privilege mode (write): 0 = stop counters 1 = start counters Reset Source: sms_custom_rst_mod_g_rst_n                                                                                                           |

## 14.8.7.2.2.2 SMS\_TIFS\_WDT\_RTI\_TBCTRL Register

## 14.8.7.2.2.2.1 SMS\_TIFS\_WDT\_RTI\_TBCTRL Register (Offset = 4h) [reset = 0h]

RTI Timebase Control Register

Return to Summary Table

## Table 14-19390. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5004h         |

## Figure 14-9584. SMS\_TIFS\_WDT\_RTI\_TBCTRL Name Register

| 31               | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|------------------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| 22               | 22       | 22       | 22       | 22       | 22       | 22       | 22       |
| 21               | 21       | 21       | 21       | 21       | 21       | 21       | 21       |
| 23 20 NONE 0h 15 | 19       | 18       | 17       | 16       | RESERVED | 14       | 13       |
| 12               | 12       | 12       | 12       | 12       | 12       | 12       | 12       |
| 11               | 11       | 11       | 11       | 11       | 11       | 11       | 11       |
| 10               | 10       | 10       | 10       | 10       | 10       | 10       | 10       |
| 9 NONE 0h 7      | 8        | RESERVED | 6        | 5        | 4        | 3        | 2        |
| 1                | 1        | 1        | 1        | 1        | 1        | 1        | 1        |
| 0                | 0        | 0        | 0        | 0        | 0        | 0        | 0        |
| RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| TBEXT            | NONE     | R/W      | R/W      | INC 0h   | 0h       | 0h       |          |

## Table 14-19391. SMS\_TIFS\_WDT\_RTI\_TBCTRL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                           |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:2  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                              |
| 1     | INC      | R/W    | 0h      | This bit determines wether the Free Running Counter 0 is automatically incremented if a failing clock on the NTUx signal is detected. User and privilege mode (read): 0 = FRC0 will not be incremented 1 = FRC0 will be incremented Privilege mode (write): 0 = Do not increment FRC0 on failing external clock 1 = Increment FRC0 on failing external clock Reset Source: sms_custom_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19391. SMS\_TIFS\_WDT\_RTI\_TBCTRL Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     0 | TBEXT   | R/W    | 0h      | The Timebase External bit selects whether the Free Running Counter 0 is clocked by the internal Up Counter 0 or from the external signal NTUx. Since setting the TBEXT bit to 1 resets Up Counter 0, Free Running Counter 0 will not be incremented in this occurence. The only source which is able to increment Free Running Counter 0 is NTUx. When the Timebase Supervisor circuit detects a missing clockedge, then the TBEXT bit is reset. The selection if the external signal should be used, can only be done by software. User and privilege mode (read): 0 = UC0 clocks FRC0 1 = NTUx clocks FRC0 Privilege mode (write): 0 = MUX is switched to internal UC0 clocking scheme 1 = MUX is switched to external NTUx clocking scheme Reset Source: sms_custom_rst_mod_g_rst_n |

## 14.8.7.2.2.3 SMS\_TIFS\_WDT\_RTI\_CAPCTRL Register

## 14.8.7.2.2.3.1 SMS\_TIFS\_WDT\_RTI\_CAPCTRL Register (Offset = 8h) [reset = 0h]

RTI Capture Control Register

Return to Summary Table

Table 14-19392. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5008h         |

## Figure 14-9585. SMS\_TIFS\_WDT\_RTI\_CAPCTRL Name Register

| 31               | 30       | 29       | 28       | 27          | 26       | 25       | 24       |
|------------------|----------|----------|----------|-------------|----------|----------|----------|
| RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED    | RESERVED | RESERVED | RESERVED |
| 22               | 22       | 22       | 22       | 22          | 22       | 22       | 22       |
| 21               | 21       | 21       | 21       | 21          | 21       | 21       | 21       |
| 23 20 NONE 0h 15 | 19       | 18       | 17       | 16          | RESERVED | 14       | 13       |
| 12               | 12       | 12       | 12       | 12          | 12       | 12       | 12       |
| 11               | 11       | 11       | 11       | 11          | 11       | 11       | 11       |
| 10               | 10       | 10       | 10       | 10          | 10       | 10       | 10       |
| 9 NONE 0h 7      | 8        | RESERVED | 6        | 5           | 4        | 3        | 2        |
| 1                | 1        | 1        | 1        | 1           | 1        | 1        | 1        |
| 0                | 0        | 0        | 0        | 0           | 0        | 0        | 0        |
| RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED    | RESERVED | RESERVED | RESERVED |
| CAPCNTR0         | NONE     | R/W      | R/W      | CAPCNTR1 0h | 0h       | 0h       |          |

## Table 14-19393. SMS\_TIFS\_WDT\_RTI\_CAPCTRL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:2  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| 1     | CAPCNTR1 | R/W    | 0h      | This bit determines, which external interrupt source triggers a capture event of both UC1 and FRC1. User and privilege mode (read): 0 = capture event is triggered by Capture Event Source 0 1 = capture event is triggered by Capture Event Source 1 Privilege mode (write): 0 = enable capture event triggered by Capture Event Source 0 1 = enable capture event triggered by Capture Event Source 1 Reset Source: sms_custom_rst_mod_g_rst_n |
| 0     | CAPCNTR0 | R/W    | 0h      | This bit determines, which external interrupt source triggers a capture event of both UC0 and FRC0. User and privilege mode (read): 0 = capture event is triggered by Capture Event Source 0 1 = capture event is triggered by Capture Event Source 1 Privilege mode (write): 0 = enable capture event triggered by Capture Event Source 0 1 = enable capture event triggered by Capture Event Source 1 Reset Source: sms_custom_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.7.2.2.4 SMS\_TIFS\_WDT\_RTI\_COMPCTRL Register

## 14.8.7.2.2.4.1 SMS\_TIFS\_WDT\_RTI\_COMPCTRL Register (Offset = Ch) [reset = 0h]

RTI Compare Control Register

Return to Summary Table

Table 14-19394. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 500Ch         |

## Figure 14-9586. SMS\_TIFS\_WDT\_RTI\_COMPCTRL Name Register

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
|          | RESERVED |          | COMPSEL3 |          | RESERVED |          | COMPSEL2 |
|          | NONE     |          | R/W      |          | NONE     |          | R/W      |
|          | 0h       |          | 0h       |          | 0h       |          | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
|          | RESERVED |          | COMPSEL1 |          | RESERVED |          | COMPSEL0 |
|          | NONE     |          | R/W      |          | NONE     |          | R/W      |
|          | 0h       |          | 0h       |          | 0h       |          | 0h       |

## Table 14-19395. SMS\_TIFS\_WDT\_RTI\_COMPCTRL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                   |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:13 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                      |
| 12    | COMPSEL3 | R/W    | 0h      | This bit determines the counter with which the compare value hold in compare register 3 is compared. User and privilege mode (read): 0 = value will be compared with FRC 0 1 = value will be compared with FRC 1 Privilege mode (write): 0 = enable compare with FRC 0 1 = enable compare with FRC 1 Reset Source: sms_custom_rst_mod_g_rst_n |
| 11:9  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                      |
| 8     | COMPSEL2 | R/W    | 0h      | This bit determines the counter with which the compare value hold in compare register 2 is compared. User and privilege mode (read): 0 = value will be compared with FRC 0 1 = value will be compared with FRC 1 Privilege mode (write): 0 = enable compare with FRC 0 1 = enable compare with FRC 1 Reset Source: sms_custom_rst_mod_g_rst_n |
| 7:5   | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                      |

<!-- image -->

## Table 14-19395. SMS\_TIFS\_WDT\_RTI\_COMPCTRL Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                   |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4     | COMPSEL1 | R/W    | 0h      | This bit determines the counter with which the compare value hold in compare register 1 is compared. User and privilege mode (read): 0 = value will be compared with FRC 0 1 = value will be compared with FRC 1 Privilege mode (write): 0 = enable compare with FRC 0 1 = enable compare with FRC 1 Reset Source: sms_custom_rst_mod_g_rst_n |
| 3:1   | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                      |
| 0     | COMPSEL0 | R/W    | 0h      | This bit determines the counter with which the compare value hold in compare register 0 is compared. User and privilege mode (read): 0 = value will be compared with FRC 0 1 = value will be compared with FRC 1 Privilege mode (write): 0 = enable compare with FRC 0 1 = enable compare with FRC 1 Reset Source: sms_custom_rst_mod_g_rst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.8.7.2.2.5 SMS\_TIFS\_WDT\_RTI\_FRC0 Register

## 14.8.7.2.2.5.1 SMS\_TIFS\_WDT\_RTI\_FRC0 Register (Offset = 10h) [reset = 0h]

RTI Free Running Counter 0 Register

Return to Summary Table

Table 14-19396. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5010h         |

## Figure 14-9587. SMS\_TIFS\_WDT\_RTI\_FRC0 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| FRC0 | FRC0 | FRC0 | FRC0 | FRC0 | FRC0 | FRC0 | FRC0 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| FRC0 | FRC0 | FRC0 | FRC0 | FRC0 | FRC0 | FRC0 | FRC0 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| FRC0 | FRC0 | FRC0 | FRC0 | FRC0 | FRC0 | FRC0 | FRC0 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| FRC0 | FRC0 | FRC0 | FRC0 | FRC0 | FRC0 | FRC0 | FRC0 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-19397. SMS\_TIFS\_WDT\_RTI\_FRC0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | FRC0    | R/W    | 0h      | This registers holds the current value of the Free Running Counter 0 and will be updated continuously. User and privilege mode (read): current value of the counter Privilege mode (write): The counter can be preset by Writing to this register. The counter increments then from this written value upwards. Note: Presetting counters If counters have to be preset, they have to be stopped from counting in the RTIGCTRL register in order to ensure consistency between RTIUC0 and RTIFRC0. Reset Source: sms_custom_rst_mod_g_rst_n |

## 14.8.7.2.2.6 SMS\_TIFS\_WDT\_RTI\_UC0 Register

## 14.8.7.2.2.6.1 SMS\_TIFS\_WDT\_RTI\_UC0 Register (Offset = 14h) [reset = 0h]

RTI Up Counter 0 Register

Return to Summary Table

## Table 14-19398. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5014h         |

## Figure 14-9588. SMS\_TIFS\_WDT\_RTI\_UC0 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| UC0  | UC0  | UC0  | UC0  | UC0  | UC0  | UC0  | UC0  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| UC0  | UC0  | UC0  | UC0  | UC0  | UC0  | UC0  | UC0  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| UC0  | UC0  | UC0  | UC0  | UC0  | UC0  | UC0  | UC0  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| UC0  | UC0  | UC0  | UC0  | UC0  | UC0  | UC0  | UC0  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19399. SMS\_TIFS\_WDT\_RTI\_UC0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | UC0     | R/W    | 0h      | This registers holds the current value of the Up Counter 0 and prescales the RTI clock. It will be only updated by a previous read of Free Running Counter 0. This gives effectively a 64 bit read of both counters, without having the problem of a counter being updated between two consecutive reads on Up Counter 0 and Free Running Counter 0. User and privilege mode (read): value of the counter when the Free Running Counter 0 was read Privilege mode (write): the counter can be preset by Writing to this register. The counter increments then from this written value upwards. Note: Presetting counters If counters have to be preset, they have to be stopped from counting in the RTIGCTRL register in order to ensure consistency between RTIUC0 and RTIFRC0. Note: Preset value concern If the preset value is bigger than the compare value stored in register RTICPUC0 then it can take a long time until a compare matches, since RTIUC0 has to count up until it overflows. Reset Source: sms_custom_rst_mod_g_rst_n |

## 14.8.7.2.2.7 SMS\_TIFS\_WDT\_RTI\_CPUC0 Register

## 14.8.7.2.2.7.1 SMS\_TIFS\_WDT\_RTI\_CPUC0 Register (Offset = 18h) [reset = 0h]

RTI Compare Up Counter 0 Register

Return to Summary Table

Table 14-19400. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5018h         |

## Figure 14-9589. SMS\_TIFS\_WDT\_RTI\_CPUC0 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| CPUC0 | CPUC0 | CPUC0 | CPUC0 | CPUC0 | CPUC0 | CPUC0 | CPUC0 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| CPUC0 | CPUC0 | CPUC0 | CPUC0 | CPUC0 | CPUC0 | CPUC0 | CPUC0 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| CPUC0 | CPUC0 | CPUC0 | CPUC0 | CPUC0 | CPUC0 | CPUC0 | CPUC0 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| CPUC0 | CPUC0 | CPUC0 | CPUC0 | CPUC0 | CPUC0 | CPUC0 | CPUC0 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-19401. SMS\_TIFS\_WDT\_RTI\_CPUC0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | CPUC0   | R/W    | 0h      | This registers holds the compare value, which is compared with the Up Counter 0. When the compare matches, Free Running counter 0 is incremented. The Up Counter is set to zero when the counter value matches the CPUC0 value. The value set in this prescales the RTI clock. If CPUC0 = 0: fFRC0 = R-----T---I---C----L----K-- 232 If CPUC0 0: fFRC0 = ----R----T----I--C-----L---K------- CPUC0 + 1 User and privilege mode (read): current compare value Privilege mode (write when TBEXT = 0): the compare value is updated Privilege mode (write when TBEXT = 1): the compare value is not changed Reset Source: sms_custom_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

14.8.7.2.2.8 SMS\_TIFS\_WDT\_RTI\_CAFRC0 Register

## 14.8.7.2.2.8.1 SMS\_TIFS\_WDT\_RTI\_CAFRC0 Register (Offset = 20h) [reset = 0h]

RTI Capture Free Running Counter 0 Register

Return to Summary Table

## Table 14-19402. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5020h         |

## Figure 14-9590. SMS\_TIFS\_WDT\_RTI\_CAFRC0 Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| CAFRC0 | CAFRC0 | CAFRC0 | CAFRC0 | CAFRC0 | CAFRC0 | CAFRC0 | CAFRC0 |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| CAFRC0 | CAFRC0 | CAFRC0 | CAFRC0 | CAFRC0 | CAFRC0 | CAFRC0 | CAFRC0 |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| CAFRC0 | CAFRC0 | CAFRC0 | CAFRC0 | CAFRC0 | CAFRC0 | CAFRC0 | CAFRC0 |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| CAFRC0 | CAFRC0 | CAFRC0 | CAFRC0 | CAFRC0 | CAFRC0 | CAFRC0 | CAFRC0 |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-19403. SMS\_TIFS\_WDT\_RTI\_CAFRC0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | CAFRC0  | R      | 0h      | This registers captures the current value of the Free Running Counter 0 when a event occurs, controlled by the external capture control block. User and privilege mode (read): value of Free Running Counter 0 on a capture event Reset Source: sms_custom_rst_mod_g_rst_n |

## 14.8.7.2.2.9 SMS\_TIFS\_WDT\_RTI\_CAUC0 Register

## 14.8.7.2.2.9.1 SMS\_TIFS\_WDT\_RTI\_CAUC0 Register (Offset = 24h) [reset = 0h]

RTI Capture Up Counter 0 Register

Return to Summary Table

Table 14-19404. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5024h         |

## Figure 14-9591. SMS\_TIFS\_WDT\_RTI\_CAUC0 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| CAUC0 | CAUC0 | CAUC0 | CAUC0 | CAUC0 | CAUC0 | CAUC0 | CAUC0 |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| CAUC0 | CAUC0 | CAUC0 | CAUC0 | CAUC0 | CAUC0 | CAUC0 | CAUC0 |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| CAUC0 | CAUC0 | CAUC0 | CAUC0 | CAUC0 | CAUC0 | CAUC0 | CAUC0 |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| CAUC0 | CAUC0 | CAUC0 | CAUC0 | CAUC0 | CAUC0 | CAUC0 | CAUC0 |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-19405. SMS\_TIFS\_WDT\_RTI\_CAUC0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | CAUC0   | R      | 0h      | This registers captures the current value of the Up Counter 0 when a event occurs, controlled by the external capture control block. The read sequence has to be the same as with Up Counter 0 and Free Running Counter 0. So the RTICAFRC0 register has to be read first, before the RTICAUC0 register is read. This sequence ensures that the value of the RTICAUC0 register is the corresponding value to the RTICAFRC0 register, even if another capture event happens in between the two reads. User and privilege mode (read): value of Up Counter 0 on a capture event Reset Source: sms_custom_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

14.8.7.2.2.10 SMS\_TIFS\_WDT\_RTI\_FRC1 Register

## 14.8.7.2.2.10.1 SMS\_TIFS\_WDT\_RTI\_FRC1 Register (Offset = 30h) [reset = 0h]

RTI Free Running Counter 1 Register

Return to Summary Table

Table 14-19406. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5030h         |

## Figure 14-9592. SMS\_TIFS\_WDT\_RTI\_FRC1 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| FRC1 | FRC1 | FRC1 | FRC1 | FRC1 | FRC1 | FRC1 | FRC1 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| FRC1 | FRC1 | FRC1 | FRC1 | FRC1 | FRC1 | FRC1 | FRC1 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| FRC1 | FRC1 | FRC1 | FRC1 | FRC1 | FRC1 | FRC1 | FRC1 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| FRC1 | FRC1 | FRC1 | FRC1 | FRC1 | FRC1 | FRC1 | FRC1 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-19407. SMS\_TIFS\_WDT\_RTI\_FRC1 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | FRC1    | R/W    | 0h      | This registers holds the current value of the Free Running Counter 1 and will be updated continuously. User and privilege mode (read): current value of the counter Privilege mode (write): the counter can be preset by Writing to this register. The counter increments then from this written value upwards. Note: Presetting counters If counters have to be preset, they have to be stopped from counting in the RTIGCTRL register in order to ensure consistency between UC1 and FRC1. Reset Source: sms_custom_rst_mod_g_rst_n |

## 14.8.7.2.2.11 SMS\_TIFS\_WDT\_RTI\_UC1 Register

## 14.8.7.2.2.11.1 SMS\_TIFS\_WDT\_RTI\_UC1 Register (Offset = 34h) [reset = 0h]

RTI Up Counter 1 Register

Return to Summary Table

## Table 14-19408. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5034h         |

## Figure 14-9593. SMS\_TIFS\_WDT\_RTI\_UC1 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| UC1  | UC1  | UC1  | UC1  | UC1  | UC1  | UC1  | UC1  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| UC1  | UC1  | UC1  | UC1  | UC1  | UC1  | UC1  | UC1  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| UC1  | UC1  | UC1  | UC1  | UC1  | UC1  | UC1  | UC1  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| UC1  | UC1  | UC1  | UC1  | UC1  | UC1  | UC1  | UC1  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19409. SMS\_TIFS\_WDT\_RTI\_UC1 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | UC1     | R/W    | 0h      | This registers holds the current value of the Up Counter 1 and prescales the RTI clock. It will be only updated by a previous read of Free Running Counter 1. This gives effectively a 64 bit read of both counters, without having the problem of a counter being updated between two consecutive reads on Up Counter 1 and Free Running Counter 1. User and privilege mode (read): value of the counter when the Free Running Counter 1 was read Privilege mode (write): the counter can be preset by Writing to this register. The counter increments then from this written value upwards. Note: Presetting counters If counters have to be preset, they have to be disabled in the RTIGCTRL register in order to ensure consistency between UC1 and FRC1. Note: Preset value concern If the preset value is bigger than the compare value stored in register RTICPUC1 then it can take a long time until a compare matches, since UC1 has to count up until it overflows. Reset Source: sms_custom_rst_mod_g_rst_n |

## 14.8.7.2.2.12 SMS\_TIFS\_WDT\_RTI\_CPUC1 Register

## 14.8.7.2.2.12.1 SMS\_TIFS\_WDT\_RTI\_CPUC1 Register (Offset = 38h) [reset = 0h]

RTI Compare Up Counter 1 Register

Return to Summary Table

Table 14-19410. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5038h         |

## Figure 14-9594. SMS\_TIFS\_WDT\_RTI\_CPUC1 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| CPUC1 | CPUC1 | CPUC1 | CPUC1 | CPUC1 | CPUC1 | CPUC1 | CPUC1 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| CPUC1 | CPUC1 | CPUC1 | CPUC1 | CPUC1 | CPUC1 | CPUC1 | CPUC1 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| CPUC1 | CPUC1 | CPUC1 | CPUC1 | CPUC1 | CPUC1 | CPUC1 | CPUC1 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| CPUC1 | CPUC1 | CPUC1 | CPUC1 | CPUC1 | CPUC1 | CPUC1 | CPUC1 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-19411. SMS\_TIFS\_WDT\_RTI\_CPUC1 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | CPUC1   | R/W    | 0h      | This registers holds the compare value, which is compared with the Up Counter 1. When the compare matches, Free Running Counter 1 is incremented. The Up Counter is set to zero when the counter value matches the CPUC1 value. The value set in this prescales the RTI clock. If CPUC1 = 0: fFRC1 = R-----T---I---C----L----K-- 232 If CPUC1 0: fFRC1 = ----R----T----I--C-----L---K------- CPUC1 + 1 User and privilege mode (read): current compare value Privilege mode (write): the compare value is updated Reset Source: sms_custom_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.8.7.2.2.13 SMS\_TIFS\_WDT\_RTI\_CAFRC1 Register

## 14.8.7.2.2.13.1 SMS\_TIFS\_WDT\_RTI\_CAFRC1 Register (Offset = 40h) [reset = 0h]

RTI Capture Free Running Counter 1 Register

Return to Summary Table

## Table 14-19412. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5040h         |

## Figure 14-9595. SMS\_TIFS\_WDT\_RTI\_CAFRC1 Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| CAFRC1 | CAFRC1 | CAFRC1 | CAFRC1 | CAFRC1 | CAFRC1 | CAFRC1 | CAFRC1 |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| CAFRC1 | CAFRC1 | CAFRC1 | CAFRC1 | CAFRC1 | CAFRC1 | CAFRC1 | CAFRC1 |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| CAFRC1 | CAFRC1 | CAFRC1 | CAFRC1 | CAFRC1 | CAFRC1 | CAFRC1 | CAFRC1 |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| CAFRC1 | CAFRC1 | CAFRC1 | CAFRC1 | CAFRC1 | CAFRC1 | CAFRC1 | CAFRC1 |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-19413. SMS\_TIFS\_WDT\_RTI\_CAFRC1 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | CAFRC1  | R      | 0h      | This registers captures the current value of the Free Running Counter 1 when a event occurs, controlled by the external capture control block. User and privilege mode (read): value of Free Running Counter 1 on a capture event Reset Source: sms_custom_rst_mod_g_rst_n |

## 14.8.7.2.2.14 SMS\_TIFS\_WDT\_RTI\_CAUC1 Register

## 14.8.7.2.2.14.1 SMS\_TIFS\_WDT\_RTI\_CAUC1 Register (Offset = 44h) [reset = 0h]

RTI Capture Up Counter 1 Register

Return to Summary Table

## Table 14-19414. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5044h         |

## Figure 14-9596. SMS\_TIFS\_WDT\_RTI\_CAUC1 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| CAUC1 | CAUC1 | CAUC1 | CAUC1 | CAUC1 | CAUC1 | CAUC1 | CAUC1 |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| CAUC1 | CAUC1 | CAUC1 | CAUC1 | CAUC1 | CAUC1 | CAUC1 | CAUC1 |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| CAUC1 | CAUC1 | CAUC1 | CAUC1 | CAUC1 | CAUC1 | CAUC1 | CAUC1 |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| CAUC1 | CAUC1 | CAUC1 | CAUC1 | CAUC1 | CAUC1 | CAUC1 | CAUC1 |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-19415. SMS\_TIFS\_WDT\_RTI\_CAUC1 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | CAUC1   | R      | 0h      | This registers captures the current value of the Up Counter 1 when a event occurs, controlled by the external capture control block. The read sequence has to be the same as with Up Counter 1 and Free Running Counter 1. So the RTICAFRC1 register has to be read first, before the RTICAUC1 register is read. This sequence ensures that the value of the RTICAUC0 register is the corresponding value to the RTICAFRC0 register, even if another capture event happens in between the two reads. User and privilege mode (read): value of Up Counter 1 on a capture event Reset Source: sms_custom_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

14.8.7.2.2.15 SMS\_TIFS\_WDT\_RTI\_COMP0 Register

## 14.8.7.2.2.15.1 SMS\_TIFS\_WDT\_RTI\_COMP0 Register (Offset = 50h) [reset = 0h]

RTI Compare 0 Register

Return to Summary Table

## Table 14-19416. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5050h         |

## Figure 14-9597. SMS\_TIFS\_WDT\_RTI\_COMP0 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| COMP0 | COMP0 | COMP0 | COMP0 | COMP0 | COMP0 | COMP0 | COMP0 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| COMP0 | COMP0 | COMP0 | COMP0 | COMP0 | COMP0 | COMP0 | COMP0 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| COMP0 | COMP0 | COMP0 | COMP0 | COMP0 | COMP0 | COMP0 | COMP0 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| COMP0 | COMP0 | COMP0 | COMP0 | COMP0 | COMP0 | COMP0 | COMP0 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-19417. SMS\_TIFS\_WDT\_RTI\_COMP0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | COMP0   | R/W    | 0h      | This registers holds a compare value, which is compared with the counter selected in the compare control logic. If the Free Running Counter matches the compare value, an interrupt is flagged. With this register it is also possible to initiate a DMA request. User and privilege mode (read): current compare value Privilege mode (write): update of the compare register with a new compare value Note: Reset behavior A reset does not generate a compare match, since the compare logic will only be active, when the associated counter block is enabled. Reset Source: sms_custom_rst_mod_g_rst_n |

## 14.8.7.2.2.16 SMS\_TIFS\_WDT\_RTI\_UDCP0 Register

## 14.8.7.2.2.16.1 SMS\_TIFS\_WDT\_RTI\_UDCP0 Register (Offset = 54h) [reset = 0h]

RTI Update Compare 0 Register

Return to Summary Table

Table 14-19418. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5054h         |

## Figure 14-9598. SMS\_TIFS\_WDT\_RTI\_UDCP0 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| UDCP0 | UDCP0 | UDCP0 | UDCP0 | UDCP0 | UDCP0 | UDCP0 | UDCP0 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| UDCP0 | UDCP0 | UDCP0 | UDCP0 | UDCP0 | UDCP0 | UDCP0 | UDCP0 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| UDCP0 | UDCP0 | UDCP0 | UDCP0 | UDCP0 | UDCP0 | UDCP0 | UDCP0 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| UDCP0 | UDCP0 | UDCP0 | UDCP0 | UDCP0 | UDCP0 | UDCP0 | UDCP0 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-19419. SMS\_TIFS\_WDT\_RTI\_UDCP0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                        |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | UDCP0   | R/W    | 0h      | This registers holds a value, which is added to the value in the compare 0 register each time a compare matches. This gives the possibility to generate periodic interrupts without software intervention. User and privilege mode (read): value to be added to the compare 0 register on the next compare match Privilege mode (write): new update value Reset Source: sms_custom_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.8.7.2.2.17 SMS\_TIFS\_WDT\_RTI\_COMP1 Register

## 14.8.7.2.2.17.1 SMS\_TIFS\_WDT\_RTI\_COMP1 Register (Offset = 58h) [reset = 0h]

RTI Compare 1 Register

Return to Summary Table

## Table 14-19420. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5058h         |

## Figure 14-9599. SMS\_TIFS\_WDT\_RTI\_COMP1 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| COMP1 | COMP1 | COMP1 | COMP1 | COMP1 | COMP1 | COMP1 | COMP1 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| COMP1 | COMP1 | COMP1 | COMP1 | COMP1 | COMP1 | COMP1 | COMP1 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| COMP1 | COMP1 | COMP1 | COMP1 | COMP1 | COMP1 | COMP1 | COMP1 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| COMP1 | COMP1 | COMP1 | COMP1 | COMP1 | COMP1 | COMP1 | COMP1 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-19421. SMS\_TIFS\_WDT\_RTI\_COMP1 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | COMP1   | R/W    | 0h      | This registers holds a compare value, which is compared with the counter selected in the compare control logic. If the Free Running Counter matches the compare value, an interrupt is flagged. With this register it is also possible to initiate a DMA request. User and privilege mode (read): current compare value Privilege mode (write): update of the compare register with a new compare value Note: Reset behavior A reset does not generate a compare match, since the compare logic will only be active, when the associated counter block is enabled. Reset Source: sms_custom_rst_mod_g_rst_n |

## 14.8.7.2.2.18 SMS\_TIFS\_WDT\_RTI\_UDCP1 Register

## 14.8.7.2.2.18.1 SMS\_TIFS\_WDT\_RTI\_UDCP1 Register (Offset = 5Ch) [reset = 0h]

RTI Update Compare 1 Register

Return to Summary Table

Table 14-19422. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 505Ch         |

## Figure 14-9600. SMS\_TIFS\_WDT\_RTI\_UDCP1 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| UDCP1 | UDCP1 | UDCP1 | UDCP1 | UDCP1 | UDCP1 | UDCP1 | UDCP1 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| UDCP1 | UDCP1 | UDCP1 | UDCP1 | UDCP1 | UDCP1 | UDCP1 | UDCP1 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| UDCP1 | UDCP1 | UDCP1 | UDCP1 | UDCP1 | UDCP1 | UDCP1 | UDCP1 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| UDCP1 | UDCP1 | UDCP1 | UDCP1 | UDCP1 | UDCP1 | UDCP1 | UDCP1 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-19423. SMS\_TIFS\_WDT\_RTI\_UDCP1 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                        |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | UDCP1   | R/W    | 0h      | This registers holds a value, which is added to the value in the compare 1 register each time a compare matches. This gives the possibility to generate periodic interrupts without software intervention. User and privilege mode (read): value to be added to the compare 1 register on the next compare match Privilege mode (write): new update value Reset Source: sms_custom_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.8.7.2.2.19 SMS\_TIFS\_WDT\_RTI\_COMP2 Register

## 14.8.7.2.2.19.1 SMS\_TIFS\_WDT\_RTI\_COMP2 Register (Offset = 60h) [reset = 0h]

RTI Compare 2 Register

Return to Summary Table

## Table 14-19424. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5060h         |

## Figure 14-9601. SMS\_TIFS\_WDT\_RTI\_COMP2 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| COMP2 | COMP2 | COMP2 | COMP2 | COMP2 | COMP2 | COMP2 | COMP2 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| COMP2 | COMP2 | COMP2 | COMP2 | COMP2 | COMP2 | COMP2 | COMP2 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| COMP2 | COMP2 | COMP2 | COMP2 | COMP2 | COMP2 | COMP2 | COMP2 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| COMP2 | COMP2 | COMP2 | COMP2 | COMP2 | COMP2 | COMP2 | COMP2 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-19425. SMS\_TIFS\_WDT\_RTI\_COMP2 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | COMP2   | R/W    | 0h      | This registers holds a compare value, which is compared with the counter selected in the compare control logic. If the Free Running Counter matches the compare value, an interrupt is flagged. With this register it is also possible to initiate a DMA request. User and privilege mode (read): current compare value Privilege mode (write): update of the compare register with a new compare value Note: Reset behavior A reset does not generate a compare match, since the compare logic will only be active, when the associated counter block is enabled. Reset Source: sms_custom_rst_mod_g_rst_n |

## 14.8.7.2.2.20 SMS\_TIFS\_WDT\_RTI\_UDCP2 Register

## 14.8.7.2.2.20.1 SMS\_TIFS\_WDT\_RTI\_UDCP2 Register (Offset = 64h) [reset = 0h]

RTI Update Compare 2 Register

Return to Summary Table

Table 14-19426. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5064h         |

## Figure 14-9602. SMS\_TIFS\_WDT\_RTI\_UDCP2 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| UDCP2 | UDCP2 | UDCP2 | UDCP2 | UDCP2 | UDCP2 | UDCP2 | UDCP2 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| UDCP2 | UDCP2 | UDCP2 | UDCP2 | UDCP2 | UDCP2 | UDCP2 | UDCP2 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| UDCP2 | UDCP2 | UDCP2 | UDCP2 | UDCP2 | UDCP2 | UDCP2 | UDCP2 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| UDCP2 | UDCP2 | UDCP2 | UDCP2 | UDCP2 | UDCP2 | UDCP2 | UDCP2 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-19427. SMS\_TIFS\_WDT\_RTI\_UDCP2 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                        |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | UDCP2   | R/W    | 0h      | This registers holds a value, which is added to the value in the compare 2 register each time a compare matches. This gives the possibility to generate periodic interrupts without software intervention. User and privilege mode (read): value to be added to the compare 2 register on the next compare match Privilege mode (write): new update value Reset Source: sms_custom_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.8.7.2.2.21 SMS\_TIFS\_WDT\_RTI\_COMP3 Register

## 14.8.7.2.2.21.1 SMS\_TIFS\_WDT\_RTI\_COMP3 Register (Offset = 68h) [reset = 0h]

RTI Compare 3 Register

Return to Summary Table

## Table 14-19428. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5068h         |

## Figure 14-9603. SMS\_TIFS\_WDT\_RTI\_COMP3 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| COMP3 | COMP3 | COMP3 | COMP3 | COMP3 | COMP3 | COMP3 | COMP3 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| COMP3 | COMP3 | COMP3 | COMP3 | COMP3 | COMP3 | COMP3 | COMP3 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| COMP3 | COMP3 | COMP3 | COMP3 | COMP3 | COMP3 | COMP3 | COMP3 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| COMP3 | COMP3 | COMP3 | COMP3 | COMP3 | COMP3 | COMP3 | COMP3 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-19429. SMS\_TIFS\_WDT\_RTI\_COMP3 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | COMP3   | R/W    | 0h      | This registers holds a compare value, which is compared with the counter selected in the compare control logic. If the Free Running Counter matches the compare value, an interrupt is flagged. With this register it is also possible to initiate a DMA request. User and privilege mode (read): current compare value Privilege mode (write): update of the compare register with a new compare value Note: Reset behavior A reset does not generate a compare match, since the compare logic will only be active, when the associated counter block is enabled. Reset Source: sms_custom_rst_mod_g_rst_n |

## 14.8.7.2.2.22 SMS\_TIFS\_WDT\_RTI\_UDCP3 Register

## 14.8.7.2.2.22.1 SMS\_TIFS\_WDT\_RTI\_UDCP3 Register (Offset = 6Ch) [reset = 0h]

RTI Update Compare 3 Register

Return to Summary Table

Table 14-19430. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 506Ch         |

## Figure 14-9604. SMS\_TIFS\_WDT\_RTI\_UDCP3 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| UDCP3 | UDCP3 | UDCP3 | UDCP3 | UDCP3 | UDCP3 | UDCP3 | UDCP3 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| UDCP3 | UDCP3 | UDCP3 | UDCP3 | UDCP3 | UDCP3 | UDCP3 | UDCP3 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| UDCP3 | UDCP3 | UDCP3 | UDCP3 | UDCP3 | UDCP3 | UDCP3 | UDCP3 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| UDCP3 | UDCP3 | UDCP3 | UDCP3 | UDCP3 | UDCP3 | UDCP3 | UDCP3 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-19431. SMS\_TIFS\_WDT\_RTI\_UDCP3 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                        |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | UDCP3   | R/W    | 0h      | This registers holds a value, which is added to the value in the compare 3 register each time a compare matches. This gives the possibility to generate periodic interrupts without software intervention. User and privilege mode (read): value to be added to the compare 3 register on the next compare match Privilege mode (write): new update value Reset Source: sms_custom_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.8.7.2.2.23 SMS\_TIFS\_WDT\_RTI\_TBLCOMP Register

## 14.8.7.2.2.23.1 SMS\_TIFS\_WDT\_RTI\_TBLCOMP Register (Offset = 70h) [reset = 0h]

RTI External Clock Timebase Low Compare Register

Return to Summary Table

## Table 14-19432. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5070h         |

## Figure 14-9605. SMS\_TIFS\_WDT\_RTI\_TBLCOMP Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| TBLCOMP | TBLCOMP | TBLCOMP | TBLCOMP | TBLCOMP | TBLCOMP | TBLCOMP | TBLCOMP |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| TBLCOMP | TBLCOMP | TBLCOMP | TBLCOMP | TBLCOMP | TBLCOMP | TBLCOMP | TBLCOMP |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| TBLCOMP | TBLCOMP | TBLCOMP | TBLCOMP | TBLCOMP | TBLCOMP | TBLCOMP | TBLCOMP |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| TBLCOMP | TBLCOMP | TBLCOMP | TBLCOMP | TBLCOMP | TBLCOMP | TBLCOMP | TBLCOMP |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-19433. SMS\_TIFS\_WDT\_RTI\_TBLCOMP Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | TBLCOMP | R/W    | 0h      | This value determines when the edge detection circuit starts monitoring the NTUx signal. It will be compared with Up Counter 0. User and privilege mode (read): current compare value Privilege mode (write when TBEXT = 0): the compare value is updated Privilege mode (write when TBEXT = 1): the compare value is not changed Note: Reset behavior A reset does not generate a compare match. Reset Source: sms_custom_rst_mod_g_rst_n |

## 14.8.7.2.2.24 SMS\_TIFS\_WDT\_RTI\_TBHCOMP Register

## 14.8.7.2.2.24.1 SMS\_TIFS\_WDT\_RTI\_TBHCOMP Register (Offset = 74h) [reset = 0h]

RTI External Clock Timebase High Compare Register

Return to Summary Table

Table 14-19434. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5074h         |

## Figure 14-9606. SMS\_TIFS\_WDT\_RTI\_TBHCOMP Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| TBHCOMP | TBHCOMP | TBHCOMP | TBHCOMP | TBHCOMP | TBHCOMP | TBHCOMP | TBHCOMP |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| TBHCOMP | TBHCOMP | TBHCOMP | TBHCOMP | TBHCOMP | TBHCOMP | TBHCOMP | TBHCOMP |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| TBHCOMP | TBHCOMP | TBHCOMP | TBHCOMP | TBHCOMP | TBHCOMP | TBHCOMP | TBHCOMP |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| TBHCOMP | TBHCOMP | TBHCOMP | TBHCOMP | TBHCOMP | TBHCOMP | TBHCOMP | TBHCOMP |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-19435. SMS\_TIFS\_WDT\_RTI\_TBHCOMP Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | TBHCOMP | R/W    | 0h      | This value determines when the edge detection circuit will stop monitoring the NTUx signal. It will be compared with Up Counter 0. RTITBHCOMP has to be less than RTICPUC0, since RTIUC0 will be reset when RTICPUC0 is reached. Example: The NTUx edge detection circuit should be active +/- 10 RTICLK cycles around RTICPUC0. RTICPUC0 = 0x00000050 RTITBLCOMP = 0x000046 RTITBHCOMP = 0x00000009 User and privilege mode (read): current compare value Privilege mode (write when TBEXT = 0): the compare value is updated Privilege mode (write when TBEXT = 1): the compare value is not changed Note: Reset behavior A reset does not generate a compare match. Reset Source: sms_custom_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.7.2.2.25 SMS\_TIFS\_WDT\_RTI\_SETINT Register

## 14.8.7.2.2.25.1 SMS\_TIFS\_WDT\_RTI\_SETINT Register (Offset = 80h) [reset = 0h]

RTI Set/Status Interrupt Register

Return to Summary Table

## Table 14-19436. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5080h         |

## Figure 14-9607. SMS\_TIFS\_WDT\_RTI\_SETINT Name Register

| 31       | 30       | 29       | 28       | 27       | 26         | 25         | 24       |
|----------|----------|----------|----------|----------|------------|------------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18         | 17         | 16       |
|          |          | RESERVED |          |          | SETOVL1INT | SETOVL0INT | SETTBINT |
|          |          | NONE     |          |          | R/W1TS     | R/W1TS     | R/W1TS   |
|          |          | 0h       |          |          | 0h         | 0h         | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10         | 9          | 8        |
|          | RESERVED |          |          | SETDMA3  | SETDMA2    | SETDMA1    | SETDMA0  |
|          | NONE     |          |          | R/W1TS   | R/W1TS     | R/W1TS     | R/W1TS   |
|          | 0h       |          |          | 0h       | 0h         | 0h         | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2          | 1          | 0        |
|          | RESERVED |          |          | SETINT3  | SETINT2    | SETINT1    | SETINT0  |
|          | NONE     |          |          | R/W1TS   | R/W1TS     | R/W1TS     | R/W1TS   |
|          |          |          |          | 0h       | 0h         | 0h         | 0h       |

## Table 14-19437. SMS\_TIFS\_WDT\_RTI\_SETINT Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                         |
|-------|------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:19 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                            |
| 18    | SETOVL1INT | R/W1TS | 0h      | User and privilege mode (read): 0 = interrupt is disabled 1 = interrupt is enabled Privilege mode (write): 0 = leaves the corresponding bit unchanged 1 = enable interrupt Reset Source: sms_custom_rst_mod_g_rst_n |
| 17    | SETOVL0INT | R/W1TS | 0h      | User and privilege mode (read): 0 = interrupt is disabled 1 = interrupt is enabled Privilege mode (write): 0 = leaves the corresponding bit unchanged 1 = enable interrupt Reset Source: sms_custom_rst_mod_g_rst_n |
| 16    | SETTBINT   | R/W1TS | 0h      | User and privilege mode (read): 0 = interrupt is disabled 1 = interrupt is enabled Privilege mode (write): 0 = leaves the corresponding bit unchanged 1 = enable interrupt Reset Source: sms_custom_rst_mod_g_rst_n |
| 15:12 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                            |

<!-- image -->

## Table 14-19437. SMS\_TIFS\_WDT\_RTI\_SETINT Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                         |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 11    | SETDMA3  | R/W1TS | 0h      | User and privilege mode (read): 0 = DMA request is disabled 1 = DMA request is enabled Privilege mode (write): 0 = leaves the corresponding bit unchanged 1 = enable DMA request                                    |
| 10    | SETDMA2  | R/W1TS | 0h      | User and privilege mode (read): 0 = DMA request is disabled 1 = DMA request is enabled Privilege mode (write): 0 = leaves the corresponding bit unchanged 1 = enable DMA request                                    |
| 9     | SETDMA1  | R/W1TS | 0h      | User and privilege mode (read): 0 = DMA request is disabled 1 = DMA request is enabled Privilege mode (write): 0 = leaves the corresponding bit unchanged 1 = enable DMA request                                    |
| 8     | SETDMA0  | R/W1TS | 0h      | User and privilege mode (read): 0 = DMA request is disabled 1 = DMA request is enabled Privilege mode (write): 0 = leaves the corresponding bit unchanged 1 = enable DMA request                                    |
| 7:4   | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                            |
| 3     | SETINT3  | R/W1TS | 0h      | User and privilege mode (read): 0 = interrupt is disabled 1 = interrupt is enabled Privilege mode (write): 0 = leaves the corresponding bit unchanged 1 = enable interrupt Reset Source: sms_custom_rst_mod_g_rst_n |
| 2     | SETINT2  | R/W1TS | 0h      | User and privilege mode (read): 0 = interrupt is disabled 1 = interrupt is enabled Privilege mode (write): 0 = leaves the corresponding bit unchanged 1 = enable interrupt                                          |
| 1     | SETINT1  | R/W1TS | 0h      | User and privilege mode (read): 0 = interrupt is disabled 1 = interrupt is enabled Privilege mode (write): 0 = leaves the corresponding bit unchanged 1 = enable interrupt                                          |
| 0     | SETINT0  | R/W1TS | 0h      | User and privilege mode (read): 0 = interrupt is disabled 1 = interrupt is enabled Privilege mode (write): 0 = leaves the corresponding bit unchanged 1 = enable interrupt                                          |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.7.2.2.26 SMS\_TIFS\_WDT\_RTI\_CLEARINT Register

## 14.8.7.2.2.26.1 SMS\_TIFS\_WDT\_RTI\_CLEARINT Register (Offset = 84h) [reset = 0h]

RTI Clear/Status Interrupt Register

Return to Summary Table

Table 14-19438. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5084h         |

## Figure 14-9608. SMS\_TIFS\_WDT\_RTI\_CLEARINT Name Register

| 31       | 30       | 29       | 28       | 27        | 26            | 25            | 24         |
|----------|----------|----------|----------|-----------|---------------|---------------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED  | RESERVED      | RESERVED      | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE      | NONE          | NONE          | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h        | 0h            | 0h            | 0h         |
| 23       | 22       | 21       | 20       | 19        | 18            | 17            | 16         |
|          |          | RESERVED |          |           | CLEAROVL1IN T | CLEAROVL0IN T | CLEARTBINT |
|          |          | NONE     |          |           | R/W1TC        | R/W1TC        | R/W1TC     |
|          |          | 0h       |          |           | 0h            | 0h            | 0h         |
| 15       | 14       | 13       | 12       | 11        | 10            | 9             | 8          |
|          |          | RESERVED |          | CLEARDMA3 | CLEARDMA2     | CLEARDMA1     | CLEARDMA0  |
|          |          | NONE     |          | R/W1TC    | R/W1TC        | R/W1TC        | R/W1TC     |
|          |          |          |          | 0h        | 0h            | 0h            | 0h         |
| 7        | 6        | 5        | 4        | 3         | 2             | 1             | 0          |
|          |          | RESERVED |          | CLEARINT3 | CLEARINT2     | CLEARINT1     | CLEARINT0  |
|          |          | NONE     |          | R/W1TC    | R/W1TC        | R/W1TC        | R/W1TC     |
|          |          |          |          | 0h        | 0h            | 0h            | 0h         |

## Table 14-19439. SMS\_TIFS\_WDT\_RTI\_CLEARINT Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                                                                                                                                                          |
|-------|--------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:19 | RESERVED     | NONE   | 0h      | Reserved                                                                                                                                                                                                             |
| 18    | CLEAROVL1INT | R/W1TC | 0h      | User and privilege mode (read): 0 = interrupt is disabled 1 = interrupt is enabled Privilege mode (write): 0 = leaves the corresponding bit unchanged 1 = disable interrupt Reset Source: sms_custom_rst_mod_g_rst_n |
| 17    | CLEAROVL0INT | R/W1TC | 0h      | User and privilege mode (read): 0 = interrupt is disabled 1 = interrupt is enabled Privilege mode (write): 0 = leaves the corresponding bit unchanged 1 = disable interrupt Reset Source: sms_custom_rst_mod_g_rst_n |
| 16    | CLEARTBINT   | R/W1TC | 0h      | User and privilege mode (read): 0 = interrupt is disabled 1 = interrupt is enabled Privilege mode (write): 0 = leaves the corresponding bit unchanged 1 = disable interrupt Reset Source: sms_custom_rst_mod_g_rst_n |

<!-- image -->

## Table 14-19439. SMS\_TIFS\_WDT\_RTI\_CLEARINT Register Field Descriptions (continued)

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                          |
|-------|-----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:12 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                             |
| 11    | CLEARDMA3 | R/W1TC | 0h      | User and privilege mode (read): 0 = DMA request is disabled 1 = DMA request is enabled Privilege mode (write): 0 = leaves the corresponding bit unchanged 1 = disable DMA request                                    |
| 10    | CLEARDMA2 | R/W1TC | 0h      | User and privilege mode (read): 0 = DMA request is disabled 1 = DMA request is enabled Privilege mode (write): 0 = leaves the corresponding bit unchanged 1 = disable DMA request                                    |
| 9     | CLEARDMA1 | R/W1TC | 0h      | User and privilege mode (read): 0 = DMA request is disabled 1 = DMA request is enabled Privilege mode (write): 0 = leaves the corresponding bit unchanged 1 = disable DMA request                                    |
| 8     | CLEARDMA0 | R/W1TC | 0h      | User and privilege mode (read): 0 = DMA request is disabled 1 = DMA request is enabled Privilege mode (write): 0 = leaves the corresponding bit unchanged 1 = disable DMA request                                    |
| 7:4   | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                             |
| 3     | CLEARINT3 | R/W1TC | 0h      | User and privilege mode (read): 0 = interrupt is disabled 1 = interrupt is enabled Privilege mode (write): 0 = leaves the corresponding bit unchanged 1 = disable interrupt                                          |
| 2     | CLEARINT2 | R/W1TC | 0h      | User and privilege mode (read): 0 = interrupt is disabled 1 = interrupt is enabled Privilege mode (write): 0 = leaves the corresponding bit unchanged 1 = disable interrupt Reset Source: sms_custom_rst_mod_g_rst_n |
| 1     | CLEARINT1 | R/W1TC | 0h      | User and privilege mode (read): 0 = interrupt is disabled 1 = interrupt is enabled Privilege mode (write): 0 = leaves the corresponding bit unchanged 1 = disable interrupt Reset Source: sms_custom_rst_mod_g_rst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19439. SMS\_TIFS\_WDT\_RTI\_CLEARINT Register Field Descriptions (continued)

|   Bit | Field     | Type   | Reset   | Description                                                                                                                                                                                                          |
|-------|-----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     0 | CLEARINT0 | R/W1TC | 0h      | User and privilege mode (read): 0 = interrupt is disabled 1 = interrupt is enabled Privilege mode (write): 0 = leaves the corresponding bit unchanged 1 = disable interrupt Reset Source: sms_custom_rst_mod_g_rst_n |

## 14.8.7.2.2.27 SMS\_TIFS\_WDT\_RTI\_INTFLAG Register

## 14.8.7.2.2.27.1 SMS\_TIFS\_WDT\_RTI\_INTFLAG Register (Offset = 88h) [reset = 0h]

RTI Interrupt Flag Register

Return to Summary Table

## Table 14-19440. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5088h         |

## Figure 14-9609. SMS\_TIFS\_WDT\_RTI\_INTFLAG Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
|          |          | RESERVED |          |          | OVL1INT  | OVL0INT  | TBINT    |
|          |          | NONE     |          |          | R/W1TC   | R/W1TC   | R/W1TC   |
|          |          | 0h       |          |          | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
|          | RESERVED |          |          | INT3     | INT2     | INT1     | INT0     |
|          | NONE     |          |          | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   |
|          | 0h       |          |          | 0h       | 0h       | 0h       | 0h       |

## Table 14-19441. SMS\_TIFS\_WDT\_RTI\_INTFLAG Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                             |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:19 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                |
| 18    | OVL1INT  | R/W1TC | 0h      | User and privilege mode (read): determines if an interrupt is pending 0 = no interrupt pending 1 = interrupt pending Privilege mode (write): 0 = leaves the bit unchanged 1 = set the bit to 0 Reset Source: sms_custom_rst_mod_g_rst_n |
| 17    | OVL0INT  | R/W1TC | 0h      | User and privilege mode (read): determines if an interrupt is pending 0 = no interrupt pending 1 = interrupt pending Privilege mode (write): 0 = leaves the bit unchanged 1 = set the bit to 0 Reset Source: sms_custom_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19441. SMS\_TIFS\_WDT\_RTI\_INTFLAG Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                   |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 16    | TBINT    | R/W1TC | 0h      | User and privilege mode (read): this flag is set when the TBEXT bit is cleared by detection of a missing external clockedge. It will not be set by clearing TBEXT by software. determines if an interrupt is pending 0 = no interrupt pending 1 = interrupt pending Privilege mode (write): 0 = leaves the bit unchanged 1 = set the bit to 0 |
| 15:4  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                      |
| 3     | INT3     | R/W1TC | 0h      | User and privilege mode (read): determines if a interrupt is pending 0 = no interrupt pending 1 = interrupt pending Privilege mode (write): 0 = leaves the bit unchanged 1 = set the bit to 0                                                                                                                                                 |
| 2     | INT2     | R/W1TC | 0h      | User and privilege mode (read): determines if a interrupt is pending 0 = no interrupt pending 1 = interrupt pending Privilege mode (write): 0 = leaves the bit unchanged 1 = set the bit to 0                                                                                                                                                 |
| 1     | INT1     | R/W1TC | 0h      | User and privilege mode (read): determines if a interrupt is pending 0 = no interrupt pending 1 = interrupt pending Privilege mode (write): 0 = leaves the bit unchanged 1 = set the bit to 0                                                                                                                                                 |
| 0     | INT0     | R/W1TC | 0h      | User and privilege mode (read): determines if a interrupt is pending 0 = no interrupt pending 1 = interrupt pending Privilege mode (write): 0 = leaves the bit unchanged 1 = set the bit to 0 Reset Source: sms_custom_rst_mod_g_rst_n                                                                                                        |

## 14.8.7.2.2.28 SMS\_TIFS\_WDT\_RTI\_DWDCTRL Register

## 14.8.7.2.2.28.1 SMS\_TIFS\_WDT\_RTI\_DWDCTRL Register (Offset = 90h) [reset = 5312ACEDh]

Digital Watchdog Control Register

Return to Summary Table

## Table 14-19442. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5090h         |

## Figure 14-9610. SMS\_TIFS\_WDT\_RTI\_DWDCTRL Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| DWDCTRL   | DWDCTRL   | DWDCTRL   | DWDCTRL   | DWDCTRL   | DWDCTRL   | DWDCTRL   | DWDCTRL   |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 5312ACEDh | 5312ACEDh | 5312ACEDh | 5312ACEDh | 5312ACEDh | 5312ACEDh | 5312ACEDh | 5312ACEDh |
| 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
| DWDCTRL   | DWDCTRL   | DWDCTRL   | DWDCTRL   | DWDCTRL   | DWDCTRL   | DWDCTRL   | DWDCTRL   |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 5312ACEDh | 5312ACEDh | 5312ACEDh | 5312ACEDh | 5312ACEDh | 5312ACEDh | 5312ACEDh | 5312ACEDh |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
| DWDCTRL   | DWDCTRL   | DWDCTRL   | DWDCTRL   | DWDCTRL   | DWDCTRL   | DWDCTRL   | DWDCTRL   |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 5312ACEDh | 5312ACEDh | 5312ACEDh | 5312ACEDh | 5312ACEDh | 5312ACEDh | 5312ACEDh | 5312ACEDh |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| DWDCTRL   | DWDCTRL   | DWDCTRL   | DWDCTRL   | DWDCTRL   | DWDCTRL   | DWDCTRL   | DWDCTRL   |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 5312ACEDh | 5312ACEDh | 5312ACEDh | 5312ACEDh | 5312ACEDh | 5312ACEDh | 5312ACEDh | 5312ACEDh |

## Table 14-19443. SMS\_TIFS\_WDT\_RTI\_DWDCTRL Register Field Descriptions

| Bit   | Field   | Type   | Reset     | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|-------|---------|--------|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | DWDCTRL | R/W    | 5312ACEDh | User and priviledge mode (read): 0x5312ACED = DWD counter is disabled. This is the default value. 0xA98559DA = DWD counter is enabled Any other value = DWD counter state is unchanged (enabled or disabled) Priviledge mode (write): 0xA98559DA = DWD counter is enabled Any other value = State of DWD counter is unchanged (stays enabled or disabled) Note: One-Write Functionality of DWDCTRL Register The RTIDWDCTRL register implements a one-write functionality, such that the application cannot write to this registermore than once. Writing the default value will not enable the watchdog as described above. Writing the enable value will start the watchdog counters. A write to RTIDWDCTRL will only be enabled after a system reset again. Reset Source: sms_custom_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.7.2.2.29 SMS\_TIFS\_WDT\_RTI\_DWDPRLD Register

## 14.8.7.2.2.29.1 SMS\_TIFS\_WDT\_RTI\_DWDPRLD Register (Offset = 94h) [reset = FFFh]

Digital Watchdog Preload Register

Return to Summary Table

## Table 14-19444. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5094h         |

## Figure 14-9611. SMS\_TIFS\_WDT\_RTI\_DWDPRLD Name Register

| 31        | 30       | 29               | 28       | 27       | 26       | 25         | 24       |
|-----------|----------|------------------|----------|----------|----------|------------|----------|
| RESERVED  | RESERVED | RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED |
| 22        | 22       | 22               | 22       | 22       | 22       | 22         | 22       |
| 21        | 21       | 21               | 21       | 21       | 21       | 21         | 21       |
| 23 20 15  | 19       | 18               | 17       | 16       | RESERVED | NONE 0h 14 | 13       |
| 12        | 12       | 12               | 12       | 12       | 12       | 12         | 12       |
| 11        | 11       | 11               | 11       | 11       | 11       | 11         | 11       |
| 10        | 10       | 10               | 10       | 10       | 10       | 10         | 10       |
| 9 NONE 0h | 8        | RESERVED DWDPRLD | R/W FFFh | 7        | 6        | 5          | 4 0      |
| 3         | 3        | 3                | 3        | 3        | 3        | 3          | 3        |
|           |          |                  |          | 2        | 2        | 2          | 2        |
|           |          |                  |          | 1        | 1        | 1          | 1        |
| FFFh      |          |                  |          |          |          |            |          |

## Table 14-19445. SMS\_TIFS\_WDT\_RTI\_DWDPRLD Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:12 | RESERVED | NONE   | 0h      | Reserved      |

<!-- image -->

## Table 14-19445. SMS\_TIFS\_WDT\_RTI\_DWDPRLD Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 11:0  | DWDPRLD | R/W    | FFFh    | User and priviledge mode (read): A read from this register in any CPU mode returns the current preload value. Priviledge mode (write): If the DWD is always enabled after reset is released: The DWD starts counting down from the reset value of the counter, that is, 0x002DFFFF. The application can configure the DWD preload register any time before this down counter expires. When the application services the DWD, the preload register contents are copied left- justified into the DWD down counter and it starts counting down from that value. If the DWD is implemented such that the down counter is enabled by software: The DWD preload register can be configured only when the DWD is disabled. Therefore, the application can only configure the DWD preload register before it enables the DWD down counter. The expiration time of the DWD Down Counter can be determined with following equation: texp = (RTIDWDPRLD+1) x 213 / RTICLK1 where: RTIDWDPRLD = 0...4095 Reset Source: sms_custom_rst_mod_g_rst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.7.2.2.30 SMS\_TIFS\_WDT\_RTI\_WDSTATUS Register

## 14.8.7.2.2.30.1 SMS\_TIFS\_WDT\_RTI\_WDSTATUS Register (Offset = 98h) [reset = 0h]

Watchdog Status Register

Return to Summary Table

## Table 14-19446. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 5098h         |

## Figure 14-9612. SMS\_TIFS\_WDT\_RTI\_WDSTATUS Name Register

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
| RESERVED | RESERVED | DWWD     | END      | START    | KEYST    | DWDST    | AWDST    |
| NONE     | NONE     | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   | R/W1TC   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19447. SMS\_TIFS\_WDT\_RTI\_WDSTATUS Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| 5     | DWWD     | R/W1TC | 0h      | This bit denotes whether the time-window defined by the windowed watchdog configuration has been violated, or if a wrong key or key sequence was written to service the watchdog. User and priviledge mode (read): 0 = no time-window violation has occurred. 1 = a time-window violation has occurred. The watchdog will generate either a system reset or a non-maskable interrupt to the CPU in this case. Priviledge mode (write): 0 = leaves the current value unchanged. 1 = clears the bit to 0. This will also clear all other status flags in the RTIWDSTATUS reg- ister except for the AWD ST flag. Clearing of the status flags will deassert the non- maskable interrupt generated due to violation of the DWWD. Reset Source: sms_custom_rst_mod_g_rst_n |

<!-- image -->

## Table 14-19447. SMS\_TIFS\_WDT\_RTI\_WDSTATUS Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     4 | END     | R/W1TC | 0h      | This bit denotes whether the end-time defined by the windowed watchdog configuration has been violated. This bit is effectively a copy of the DWD ST status flag. User and priviledge mode (read): 0 = no end-time window violation has occurred. 1 = the end-time defined by the windowed watchdog configuration has been violated. Priviledge mode (write): 0 = leaves the current value unchanged. 1 = clears the bit to 0.                            |
|     3 | START   | R/W1TC | 0h      | This bit denotes whether the start-time defined by the windowed watchdog configuration has been violated. This indicates that the WWD was serviced before the service window was opened. User and priviledge mode (read): 0 = no start-time window violation has occurred. 1 = the start-time defined by the windowed watchdog configuration has been violated. Priviledge mode (write): 0 = leaves the current value unchanged. 1 = clears the bit to 0. |
|     2 | KEYST   | R/W1TC | 0h      | This bit denotes a reset generated by a wrong key or a wrong key- sequence written to the RTIWDKEY register. User and priviledge mode (read): 0 = no wrong key or key-sequence written 1 = wrong key or key-sequence written to RTIWDKEY register Priviledge mode (write): 0 = leaves the current value unchanged 1 = clears the bit to 0                                                                                                                 |
|     1 | DWDST   | R/W1TC | 0h      | Reset Source: sms_custom_rst_mod_g_rst_n status flag and is maintained for compatibility reasons. User and priviledge mode (read): 0 = DWD timeout period not expired 1 = DWD timeout period has expired Priviledge mode (write): 0 = leaves the current value unchanged 1 = clears the bit to 0                                                                                                                                                          |
|     0 | AWDST   | R/W1TC | 0h      | User and priviledge mode (read): 0 = AWD pin 0 > 1 threshold not exceeded 1 = AWD pin 0 > 1 threshold exceeded Priviledge mode (write): 0 = leaves the current value unchanged 1 = clears the bit to 0 Reset Source: sms_custom_rst_mod_g_rst_n                                                                                                                                                                                                           |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.7.2.2.31 SMS\_TIFS\_WDT\_RTI\_WDKEY Register

## 14.8.7.2.2.31.1 SMS\_TIFS\_WDT\_RTI\_WDKEY Register (Offset = 9Ch) [reset = A35Ch]

Watchdog Key Register

Return to Summary Table

## Table 14-19448. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 509Ch         |

## Figure 14-9613. SMS\_TIFS\_WDT\_RTI\_WDKEY Name Register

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
| WDKEY    | WDKEY    | WDKEY    | WDKEY    | WDKEY    | WDKEY    | WDKEY    | WDKEY    |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| A35Ch    | A35Ch    | A35Ch    | A35Ch    | A35Ch    | A35Ch    | A35Ch    | A35Ch    |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| WDKEY    | WDKEY    | WDKEY    | WDKEY    | WDKEY    | WDKEY    | WDKEY    | WDKEY    |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| A35Ch    | A35Ch    | A35Ch    | A35Ch    | A35Ch    | A35Ch    | A35Ch    | A35Ch    |

## Table 14-19449. SMS\_TIFS\_WDT\_RTI\_WDKEY Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved      |

<!-- image -->

## Table 14-19449. SMS\_TIFS\_WDT\_RTI\_WDKEY Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:0  | WDKEY   | R/W    | A35Ch   | User and privilege mode reads are indeterminate. Privilege mode (write): A write of 0xE51A followed by 0xA35C in two separate write operations defines the Key Sequence and discharges the watchdog capacitor. This also causes the upper 12 bits of the DWD down counter to be reloaded with the contents of the DWD preload register and the lower 13 bits to become all 1's. Writing any other value causes a digital watchdog reset, as shown in Table 1-3. Note: Register write access time precaution The user has to take into account that the write to the register takes 3 VCLK cycle. This needs to be considered for the AWD/DWD expiration calculation. Table 2. Example of a WDKEY sequence Value written to Step WDKEY Result 1 0x0A35C No Action 2 0x0A35C No Action 3 0x0E51A WDKEY is enabled for reset by next 0x0A35C 4 0x0E51A WDKEY is enabled for reset by next 0x0A35C 5 0x0E51A WDKEY is enabled for reset by next 0x0A35C 6 0x0A35C Watchdog is reset 7 0x0A35C No Action 8 0x0E51A WDKEY is enabled for reset by next 0x0A35C 9 0x0A35C Watchdog is reset 10 0x0E51A WDKEY is enabled for reset by next 0x0A35C 11 0x02345 System reset; incorrect value written to WDKEY Reset Source: sms_custom_rst_mod_g_rst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.7.2.2.32 SMS\_TIFS\_WDT\_RTI\_DWDCNTR Register

## 14.8.7.2.2.32.1 SMS\_TIFS\_WDT\_RTI\_DWDCNTR Register (Offset = A0h) [reset = 3FFh]

Digital Watchdog Down Counter

Return to Summary Table

## Table 14-19450. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 50A0h         |

## Figure 14-9614. SMS\_TIFS\_WDT\_RTI\_DWDCNTR Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24      |
|----------|----------|----------|----------|----------|----------|----------|---------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | DWDCNTR |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 3FFh    |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16      |
| DWDCNTR  | DWDCNTR  | DWDCNTR  | DWDCNTR  | DWDCNTR  | DWDCNTR  | DWDCNTR  | DWDCNTR |
| R        | R        | R        | R        | R        | R        | R        | R       |
| 3FFh     | 3FFh     | 3FFh     | 3FFh     | 3FFh     | 3FFh     | 3FFh     | 3FFh    |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8       |
| DWDCNTR  | DWDCNTR  | DWDCNTR  | DWDCNTR  | DWDCNTR  | DWDCNTR  | DWDCNTR  | DWDCNTR |
| R        | R        | R        | R        | R        | R        | R        | R       |
| 3FFh     | 3FFh     | 3FFh     | 3FFh     | 3FFh     | 3FFh     | 3FFh     | 3FFh    |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0       |
| DWDCNTR  | DWDCNTR  | DWDCNTR  | DWDCNTR  | DWDCNTR  | DWDCNTR  | DWDCNTR  | DWDCNTR |
| R        | R        | R        | R        | R        | R        | R        | R       |
| 3FFh     | 3FFh     | 3FFh     | 3FFh     | 3FFh     | 3FFh     | 3FFh     | 3FFh    |

## Table 14-19451. SMS\_TIFS\_WDT\_RTI\_DWDCNTR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                             |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:25 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                |
| 24:0  | DWDCNTR  | R      | 3FFh    | The value of the DWDCNTR after a system reset is 0x002D_FFFF. When the DWD is enabled and the DWD counter starts counting down from this value with an RTICLK1 time base of 3MHz, a watchdog reset will be generated in 1 second. User and privilege mode (read): Reads return the current counter value. Privilege mode (write): Writes don't have an effect. Reset Source: sms_custom_rst_mod_g_rst_n |

## 14.8.7.2.2.33 SMS\_TIFS\_WDT\_RTI\_WWDRXNCTRL Register

## 14.8.7.2.2.33.1 SMS\_TIFS\_WDT\_RTI\_WWDRXNCTRL Register (Offset = A4h) [reset = 5h]

Digital Windowed Watchdog Reaction Control

Return to Summary Table

## Table 14-19452. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 50A4h         |

## Figure 14-9615. SMS\_TIFS\_WDT\_RTI\_WWDRXNCTRL Name Register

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
| 0h 5h    |          |                  |          |          |          |          |          |

## Table 14-19453. SMS\_TIFS\_WDT\_RTI\_WWDRXNCTRL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:4  | RESERVED | NONE   | 0h      | Reserved      |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19453. SMS\_TIFS\_WDT\_RTI\_WWDRXNCTRL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 3:0   | WWDRXN  | R/W    | 5h      | User and privilege mode (read), privileged mode (write): 0x5 = This is the default value. The windowed watchdog will cause a reset if the watchdog is serviced outside the time window defined by the configuration, or if the watchdog is not serviced at all. 0xA = The windowed watchdog will generate a non-maskable interrupt to the CPU if the watchdog is serviced outside the time window defined by the configuration, or if the watchdog is not serviced at all. Writing any other value will cause a system reset if the watchdog is serviced outside the time window defined by the configuration, or if the watchdog is not serviced at all. Note: Configuration of DWWD Reaction The DWWD reaction can be selected by the application even when the DWWD counter is already enabled. If a change to the WWDRXN is made before the watchdog service window is opened, then the change in the configuration takes effect immediately. If a change to the WWDRXN is made when the watchdog service window is already open, then the change in configuration takes effect only after the watchdog is serviced. Reset Source: sms_custom_rst_mod_g_rst_n |

## 14.8.7.2.2.34 SMS\_TIFS\_WDT\_RTI\_WWDSIZECTRL Register

## 14.8.7.2.2.34.1 SMS\_TIFS\_WDT\_RTI\_WWDSIZECTRL Register (Offset = A8h) [reset = 5h]

Digital Windowed Watchdog Window Size Control

Return to Summary Table

## Table 14-19454. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 50A8h         |

## Figure 14-9616. SMS\_TIFS\_WDT\_RTI\_WWDSIZECTRL Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| WWDSIZE | WWDSIZE | WWDSIZE | WWDSIZE | WWDSIZE | WWDSIZE | WWDSIZE | WWDSIZE |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 5h      | 5h      | 5h      | 5h      | 5h      | 5h      | 5h      | 5h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| WWDSIZE | WWDSIZE | WWDSIZE | WWDSIZE | WWDSIZE | WWDSIZE | WWDSIZE | WWDSIZE |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 5h      | 5h      | 5h      | 5h      | 5h      | 5h      | 5h      | 5h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| WWDSIZE | WWDSIZE | WWDSIZE | WWDSIZE | WWDSIZE | WWDSIZE | WWDSIZE | WWDSIZE |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 5h      | 5h      | 5h      | 5h      | 5h      | 5h      | 5h      | 5h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| WWDSIZE | WWDSIZE | WWDSIZE | WWDSIZE | WWDSIZE | WWDSIZE | WWDSIZE | WWDSIZE |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 5h      | 5h      | 5h      | 5h      | 5h      | 5h      | 5h      | 5h      |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19455. SMS\_TIFS\_WDT\_RTI\_WWDSIZECTRL Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | WWDSIZE | R/W    | 5h      | User and privilege mode (read), privileged mode (write): Table 3. Windowed Watchdog Window Size Configuration Value written to WWDSIZE Window Size 0x00000005 100% (The functionality is the same as the standard time-out digital watchdog.) 0x00000050 50% 0x00000500 25% 0x00005000 12.5% 0x00050000 6.25% 0x00500000 3.125% Any other 3.125% value Note: Incorrect value being written to watchdog window size control register If an incorerct value is written to the WWDSIZE field, or if a system disturbance causes the WWDSIZE field to have a value other than 0x5, 0x50, 0x500, 0x5000, 0x50000, or 0x500000, then the window size will be configured to be 3.125%. This increases the chances of getting a reset due to the windowed watchdog, which enables the system to handle the cause for the incorrect configuration. Note: Configuration of DWWD Window Size The DWWD window size can be selected by the application even when the DWWD counter is already enabled. If a change to the WWDSIZE is made before the watchdog service window is opened, then the change in the configuration takes effect immediately. If a change to the WWDSIZE is made when the watchdog service window is already open, then the change in configuration takes effect only after the watchdog is serviced. Reset Source: sms_custom_rst_mod_g_rst_n |

## 14.8.7.2.2.35 SMS\_TIFS\_WDT\_RTI\_INTCLRENABLE Register

## 14.8.7.2.2.35.1 SMS\_TIFS\_WDT\_RTI\_INTCLRENABLE Register (Offset = ACh) [reset = 5050505h]

RTI Compare Interrupt Clear Enable Register

Return to Summary Table

Table 14-19456. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 50ACh         |

## Figure 14-9617. SMS\_TIFS\_WDT\_RTI\_INTCLRENABLE Name Register

| 31       | 30       | 29       | 28       | 27            | 26            | 25            | 24            |
|----------|----------|----------|----------|---------------|---------------|---------------|---------------|
| RESERVED | RESERVED | RESERVED | RESERVED | INTCLRENABLE3 | INTCLRENABLE3 | INTCLRENABLE3 | INTCLRENABLE3 |
| NONE     | NONE     | NONE     | NONE     | R/W           | R/W           | R/W           | R/W           |
| 0h       | 0h       | 0h       | 0h       | 5h            | 5h            | 5h            | 5h            |
| 23       | 22       | 21       | 20       | 19            | 18            | 17            | 16            |
| RESERVED | RESERVED | RESERVED | RESERVED | INTCLRENABLE2 | INTCLRENABLE2 | INTCLRENABLE2 | INTCLRENABLE2 |
| NONE     | NONE     | NONE     | NONE     | R/W           | R/W           | R/W           | R/W           |
| 0h       | 0h       | 0h       | 0h       | 5h            | 5h            | 5h            | 5h            |
| 15       | 14       | 13       | 12       | 11            | 10            | 9             | 8             |
| RESERVED | RESERVED | RESERVED | RESERVED | INTCLRENABLE1 | INTCLRENABLE1 | INTCLRENABLE1 | INTCLRENABLE1 |
| NONE     | NONE     | NONE     | NONE     | R/W           | R/W           | R/W           | R/W           |
| 0h       | 0h       | 0h       | 0h       | 5h            | 5h            | 5h            | 5h            |
| 7        | 6        | 5        | 4        | 3             | 2             | 1             | 0             |
| RESERVED | RESERVED | RESERVED | RESERVED | INTCLRENABLE0 | INTCLRENABLE0 | INTCLRENABLE0 | INTCLRENABLE0 |
| NONE     | NONE     | NONE     | NONE     | R/W           | R/W           | R/W           | R/W           |
| 0h       | 0h       | 0h       | 0h       | 5h            | 5h            | 5h            | 5h            |

## Table 14-19457. SMS\_TIFS\_WDT\_RTI\_INTCLRENABLE Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|-------|---------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:28 | RESERVED      | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| 27:24 | INTCLRENABLE3 | R/W    | 5h      | Enables the auto-clear functionality on the compare 3 interrupt. User and Privileged mode (read): 0x5 = Auto-clear for compare 3 interrupt is disabled. Any other value = Auto-clear for compare 3 interrupt is enabled. Privileged mode (write): 0x5 = Disables the auto-clear functionality on the compare 3 interrupt. Any other value = Enables the auto-clear functionality on the compare 3 interrupt. Reset Source: sms_custom_rst_mod_g_rst_n |
| 23:20 | RESERVED      | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| 19:16 | INTCLRENABLE2 | R/W    | 5h      | Enables the auto-clear functionality on the compare 2 interrupt. User and Privileged mode (read): 0x5 = Auto-clear for compare 2 interrupt is disabled. Any other value = Auto-clear for compare 2 interrupt is enabled. Privileged mode (write): 0x5 = Disables the auto-clear functionality on the compare 2 interrupt. Any other value = Enables the auto-clear functionality on the compare 2 interrupt. Reset Source: sms_custom_rst_mod_g_rst_n |
| 15:12 | RESERVED      | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                              |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19457. SMS\_TIFS\_WDT\_RTI\_INTCLRENABLE Register Field Descriptions (continued)

| Bit   | Field         | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|-------|---------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 11:8  | INTCLRENABLE1 | R/W    | 5h      | Enables the auto-clear functionality on the compare 1 interrupt. User and Privileged mode (read): 0x5 = Auto-clear for compare 1 interrupt is disabled. Any other value = Auto-clear for compare 1 interrupt is enabled. Privileged mode (write): 0x5 = Disables the auto-clear functionality on the compare 1 interrupt. Any other value = Enables the auto-clear functionality on the compare 1 interrupt. Reset Source: sms_custom_rst_mod_g_rst_n                                                                                                                                                                                                                                                                                                                                 |
| 7:4   | RESERVED      | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| 3:0   | INTCLRENABLE0 | R/W    | 5h      | Enables the auto-clear functionality on the compare 0 interrupt. User and Privileged mode (read): 0x5 = Auto-clear for compare 0 interrupt is disabled. Any other value = Auto-clear for compare 0 interrupt is enabled. Privileged mode (write): 0x5 = Disables the auto-clear functionality on the compare 0 interrupt. Any other value = Enables the auto-clear functionality on the compare 0 interrupt. Note: Hook-up of Compare Interrupt to a device pin The RTI module generates up to 4 compare interrupts. The connection between one or more of these compare interrupt(s) to a device pin is completely device-dependent. Refer to the device datasheet to identify the actual pin(s) that connects to the compare interrupt(s). Reset Source: sms_custom_rst_mod_g_rst_n |

## 14.8.7.2.2.36 SMS\_TIFS\_WDT\_RTI\_COMP0CLR Register

## 14.8.7.2.2.36.1 SMS\_TIFS\_WDT\_RTI\_COMP0CLR Register (Offset = B0h) [reset = 0h]

RTI Compare 0 Clear Register

Return to Summary Table

Table 14-19458. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 50B0h         |

## Figure 14-9618. SMS\_TIFS\_WDT\_RTI\_COMP0CLR Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| COMP0CLR | COMP0CLR | COMP0CLR | COMP0CLR | COMP0CLR | COMP0CLR | COMP0CLR | COMP0CLR |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| COMP0CLR | COMP0CLR | COMP0CLR | COMP0CLR | COMP0CLR | COMP0CLR | COMP0CLR | COMP0CLR |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| COMP0CLR | COMP0CLR | COMP0CLR | COMP0CLR | COMP0CLR | COMP0CLR | COMP0CLR | COMP0CLR |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| COMP0CLR | COMP0CLR | COMP0CLR | COMP0CLR | COMP0CLR | COMP0CLR | COMP0CLR | COMP0CLR |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19459. SMS\_TIFS\_WDT\_RTI\_COMP0CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | COMP0CLR | R/W    | 0h      | This registers holds a compare value, which is compared with the counter selected in the compare control logic. If the Free Running Counter matches the compare value, the compare 0 interrupt or DMA request line is cleared. User and privilege mode (read): current compare value Privilege mode (write): update of the compare register with a new compare value Note: Reset behavior A reset does not generate a compare match, since the compare logic will only be active, when the associated counter block is enabled. Reset Source: sms_custom_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.7.2.2.37 SMS\_TIFS\_WDT\_RTI\_COMP1CLR Register

## 14.8.7.2.2.37.1 SMS\_TIFS\_WDT\_RTI\_COMP1CLR Register (Offset = B4h) [reset = 0h]

RTI Compare 1 Clear Register

Return to Summary Table

Table 14-19460. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 50B4h         |

## Figure 14-9619. SMS\_TIFS\_WDT\_RTI\_COMP1CLR Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| COMP1CLR | COMP1CLR | COMP1CLR | COMP1CLR | COMP1CLR | COMP1CLR | COMP1CLR | COMP1CLR |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| COMP1CLR | COMP1CLR | COMP1CLR | COMP1CLR | COMP1CLR | COMP1CLR | COMP1CLR | COMP1CLR |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| COMP1CLR | COMP1CLR | COMP1CLR | COMP1CLR | COMP1CLR | COMP1CLR | COMP1CLR | COMP1CLR |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| COMP1CLR | COMP1CLR | COMP1CLR | COMP1CLR | COMP1CLR | COMP1CLR | COMP1CLR | COMP1CLR |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19461. SMS\_TIFS\_WDT\_RTI\_COMP1CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | COMP1CLR | R/W    | 0h      | This registers holds a compare value, which is compared with the counter selected in the compare control logic. If the Free Running Counter matches the compare value, the compare 1 interrupt or DMA request line is cleared. User and privilege mode (read): current compare value Privilege mode (write): update of the compare register with a new compare value Note: Reset behavior A reset does not generate a compare match, since the compare logic will only be active, when the associated counter block is enabled. Reset Source: sms_custom_rst_mod_g_rst_n |

## 14.8.7.2.2.38 SMS\_TIFS\_WDT\_RTI\_COMP2CLR Register

## 14.8.7.2.2.38.1 SMS\_TIFS\_WDT\_RTI\_COMP2CLR Register (Offset = B8h) [reset = 0h]

RTI Compare 2 Clear Register

Return to Summary Table

Table 14-19462. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 50B8h         |

## Figure 14-9620. SMS\_TIFS\_WDT\_RTI\_COMP2CLR Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| COMP2CLR | COMP2CLR | COMP2CLR | COMP2CLR | COMP2CLR | COMP2CLR | COMP2CLR | COMP2CLR |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| COMP2CLR | COMP2CLR | COMP2CLR | COMP2CLR | COMP2CLR | COMP2CLR | COMP2CLR | COMP2CLR |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| COMP2CLR | COMP2CLR | COMP2CLR | COMP2CLR | COMP2CLR | COMP2CLR | COMP2CLR | COMP2CLR |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| COMP2CLR | COMP2CLR | COMP2CLR | COMP2CLR | COMP2CLR | COMP2CLR | COMP2CLR | COMP2CLR |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19463. SMS\_TIFS\_WDT\_RTI\_COMP2CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | COMP2CLR | R/W    | 0h      | This registers holds a compare value, which is compared with the counter selected in the compare control logic. If the Free Running Counter matches the compare value, the compare 2 interrupt or DMA request line is cleared. User and privilege mode (read): current compare value Privilege mode (write): update of the compare register with a new compare value Note: Reset behavior A reset does not generate a compare match, since the compare logic will only be active, when the associated counter block is enabled. Reset Source: sms_custom_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.7.2.2.39 SMS\_TIFS\_WDT\_RTI\_COMP3CLR Register

## 14.8.7.2.2.39.1 SMS\_TIFS\_WDT\_RTI\_COMP3CLR Register (Offset = BCh) [reset = 0h]

RTI Compare 3 Clear Register

Return to Summary Table

## Table 14-19464. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| SMS0_RTI_0      | 4413 50BCh         |

## Figure 14-9621. SMS\_TIFS\_WDT\_RTI\_COMP3CLR Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| COMP3CLR | COMP3CLR | COMP3CLR | COMP3CLR | COMP3CLR | COMP3CLR | COMP3CLR | COMP3CLR |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| COMP3CLR | COMP3CLR | COMP3CLR | COMP3CLR | COMP3CLR | COMP3CLR | COMP3CLR | COMP3CLR |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| COMP3CLR | COMP3CLR | COMP3CLR | COMP3CLR | COMP3CLR | COMP3CLR | COMP3CLR | COMP3CLR |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| COMP3CLR | COMP3CLR | COMP3CLR | COMP3CLR | COMP3CLR | COMP3CLR | COMP3CLR | COMP3CLR |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19465. SMS\_TIFS\_WDT\_RTI\_COMP3CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | COMP3CLR | R/W    | 0h      | This registers holds a compare value, which is compared with the counter selected in the compare control logic. If the Free Running Counter matches the compare value, the compare 3 interrupt or DMA request line is cleared. User and privilege mode (read): current compare value Privilege mode (write): update of the compare register with a new compare value Note: Reset behavior A reset does not generate a compare match, since the compare logic will only be active, when the associated counter block is enabled. Reset Source: sms_custom_rst_mod_g_rst_n |

## 14.8.7.3 rtcss

## rtcss

14.8.7.3.1 rtcss Summaries

## rtcss Summaries

Table 14-19466. RTC Registers, Base Address=2B1F 0000h, Length=128

| Offset   |   Length | Register Name         | WKUP_rtcss0 Physical Address   |
|----------|----------|-----------------------|--------------------------------|
| 0h       |       32 | RTC_MOD_VER           | 2B1F 0000h                     |
| 4h       |       32 | RTC_SUB_S_CNT         | 2B1F 0004h                     |
| 8h       |       32 | RTC_S_CNT_LSW         | 2B1F 0008h                     |
| Ch       |       32 | RTC_S_CNT_MSW         | 2B1F 000Ch                     |
| 10h      |       32 | RTC_COMP              | 2B1F 0010h                     |
| 18h      |       32 | RTC_OFF_ON_S_CNT_LSW  | 2B1F 0018h                     |
| 1Ch      |       32 | RTC_OFF_ON_S_CNT_MSW  | 2B1F 001Ch                     |
| 20h      |       32 | RTC_ON_OFF_S_CNT_LSW  | 2B1F 0020h                     |
| 24h      |       32 | RTC_ON_OFF_S_CNT_MSW  | 2B1F 0024h                     |
| 28h      |       32 | RTC_DEBOUNCE          | 2B1F 0028h                     |
| 2Ch      |       32 | RTC_ANALOG            | 2B1F 002Ch                     |
| 30h      |       32 | RTC_SCRATCH0_J        | 2B1F 0030h + formula           |
| 50h      |       32 | RTC_GENRAL_CTL        | 2B1F 0050h                     |
| 54h      |       32 | RTC_IRQSTATUS_RAW_SYS | 2B1F 0054h                     |
| 58h      |       32 | RTC_IRQSTATUS_SYS     | 2B1F 0058h                     |
| 5Ch      |       32 | RTC_IRQENABLE_SET_SYS | 2B1F 005Ch                     |
| 60h      |       32 | RTC_IRQENABLE_CLR_SYS | 2B1F 0060h                     |
| 68h      |       32 | RTC_SYNCPEND          | 2B1F 0068h                     |
| 70h      |       32 | RTC_KICK0             | 2B1F 0070h                     |
| 74h      |       32 | RTC_KICK1             | 2B1F 0074h                     |

14.8.7.3.2 rtcss Registers

rtcss Registers

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.8.7.3.2.1 RTC\_MOD\_VER Register

## 14.8.7.3.2.1.1 RTC\_MOD\_VER Register (Offset = 0h) [reset = 68C00100h]

The Module and Version Register identifies the module identifier and revision of the RTC module.

Return to Summary Table

## Table 14-19467. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_RTCSS0     | 2B1F 0000h         |

## Figure 14-9622. RTC\_MOD\_VER Name Register

| 31        | 30        | 29          | 28        | 27                      | 26        | 25         | 24        |
|-----------|-----------|-------------|-----------|-------------------------|-----------|------------|-----------|
| MODULE_ID | MODULE_ID | MODULE_ID   | MODULE_ID | MODULE_ID               | MODULE_ID | MODULE_ID  | MODULE_ID |
| 22        | 22        | 22          | 22        | 22                      | 22        | 22         | 22        |
| 21        | 21        | 21          | 21        | 21                      | 21        | 21         | 21        |
| 23 20 15  | 19        | 18          | 17        | 16                      | MODULE_ID | R 68C0h 14 | 13        |
| 12        | 12        | 12          | 12        | 12                      | 12        | 12         | 12        |
| 11        | 11        | 11          | 11        | 11                      | 11        | 11         | 11        |
| 10        | 10        | 10          | 10        | 10                      | 10        | 10         | 10        |
| 9 R 0h 7  | 8         | RTL_VERSION | 6         | MAJOR_REVISION R 1h 5 1 | 4         | 3          | 2         |
|           |           |             |           |                         | 0         | 0          | 0         |
|           |           |             |           |                         | 0h        | 0h         | 0h        |

## Table 14-19468. RTC\_MOD\_VER Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description      |
|-------|-----------------|--------|---------|------------------|
| 31:16 | MODULE_ID       | R      | 68C0h   | RTC module ID.   |
| 15:11 | RTL_VERSION     | R      | 0h      | RTL Version.     |
| 10:8  | MAJOR_REVISION  | R      | 1h      | Major Revision.  |
| 7:6   | CUSTOM_REVISION | R      | 0h      | Custom Revision. |
| 5:0   | MINOR_REVISION  | R      | 0h      | Minor Revision.  |

## 14.8.7.3.2.2 RTC\_SUB\_S\_CNT Register

## 14.8.7.3.2.2.1 RTC\_SUB\_S\_CNT Register (Offset = 4h) [reset = 0h]

This register counts the 32768 Hz clock events

Return to Summary Table

## Table 14-19469. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_RTCSS0     | 2B1F 0004h         |

## Figure 14-9623. RTC\_SUB\_S\_CNT Name Register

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
| RESERVED  | SUB_S_CNT | SUB_S_CNT | SUB_S_CNT | SUB_S_CNT | SUB_S_CNT | SUB_S_CNT | SUB_S_CNT |
| NONE      | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | X         | X         | X         | X         | X         | X         | X         |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| SUB_S_CNT | SUB_S_CNT | SUB_S_CNT | SUB_S_CNT | SUB_S_CNT | SUB_S_CNT | SUB_S_CNT | SUB_S_CNT |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| X         | X         | X         | X         | X         | X         | X         | X         |

## Table 14-19470. RTC\_SUB\_S\_CNT Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                        |
|-------|-----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------|
| 31:15 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                           |
| 14:0  | SUB_S_CNT | R/W    | X       | This counts the 32768 Hz clock events to achive 1 sec event for the sec counter, rollvers after 0x7fff or 1 Sec running on 32768Hz |

<!-- image -->

<!-- image -->

## 14.8.7.3.2.3 RTC\_S\_CNT\_LSW Register

## 14.8.7.3.2.3.1 RTC\_S\_CNT\_LSW Register (Offset = 8h) [reset = 0h]

The lower word of the seconds counter

Return to Summary Table

## Table 14-19471. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_RTCSS0     | 2B1F 0008h         |

## Figure 14-9624. RTC\_S\_CNT\_LSW Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| S_CNT_LSW | S_CNT_LSW | S_CNT_LSW | S_CNT_LSW | S_CNT_LSW | S_CNT_LSW | S_CNT_LSW | S_CNT_LSW |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| X         | X         | X         | X         | X         | X         | X         | X         |
| 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
| S_CNT_LSW | S_CNT_LSW | S_CNT_LSW | S_CNT_LSW | S_CNT_LSW | S_CNT_LSW | S_CNT_LSW | S_CNT_LSW |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| X         | X         | X         | X         | X         | X         | X         | X         |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
| S_CNT_LSW | S_CNT_LSW | S_CNT_LSW | S_CNT_LSW | S_CNT_LSW | S_CNT_LSW | S_CNT_LSW | S_CNT_LSW |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| X         | X         | X         | X         | X         | X         | X         | X         |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| S_CNT_LSW | S_CNT_LSW | S_CNT_LSW | S_CNT_LSW | S_CNT_LSW | S_CNT_LSW | S_CNT_LSW | S_CNT_LSW |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| X         | X         | X         | X         | X         | X         | X         | X         |

## Table 14-19472. RTC\_S\_CNT\_LSW Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                              |
|-------|-----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------|
| 31:0  | S_CNT_LSW | R/W    | X       | This counts the 1 sec events, it is the lower 32 bits of the 48 bit counter, 1 = 1 Seconds, 2 = 2 Seconds, N = N Seconds |

## 14.8.7.3.2.4 RTC\_S\_CNT\_MSW Register

## 14.8.7.3.2.4.1 RTC\_S\_CNT\_MSW Register (Offset = Ch) [reset = 0h]

The upper word of the seconds counter

Return to Summary Table

## Table 14-19473. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_RTCSS0     | 2B1F 000Ch         |

## Figure 14-9625. RTC\_S\_CNT\_MSW Name Register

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
| S_CNT_MSW | S_CNT_MSW | S_CNT_MSW | S_CNT_MSW | S_CNT_MSW | S_CNT_MSW | S_CNT_MSW | S_CNT_MSW |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| X         | X         | X         | X         | X         | X         | X         | X         |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| S_CNT_MSW | S_CNT_MSW | S_CNT_MSW | S_CNT_MSW | S_CNT_MSW | S_CNT_MSW | S_CNT_MSW | S_CNT_MSW |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| X         | X         | X         | X         | X         | X         | X         | X         |

## Table 14-19474. RTC\_S\_CNT\_MSW Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                 |
|-------|-----------|--------|---------|-----------------------------------------------------------------------------|
| 31:16 | RESERVED  | NONE   | 0h      | Reserved                                                                    |
| 15:0  | S_CNT_MSW | R/W    | X       | This counts the 1 sec events, it is the upper 16 bits of the 48 bit counter |

<!-- image -->

<!-- image -->

## 14.8.7.3.2.5 RTC\_COMP Register

## 14.8.7.3.2.5.1 RTC\_COMP Register (Offset = 10h) [reset = 0h]

This register used to program the value of the 32768 periods to be added to the 32768 counter every 4096 Secs. This is used to compensate the oscillator drift.

Return to Summary Table

Table 14-19475. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_RTCSS0     | 2B1F 0010h         |

## Figure 14-9626. RTC\_COMP Name Register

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
| MSB_COMP | MSB_COMP | MSB_COMP | MSB_COMP | MSB_COMP | MSB_COMP | MSB_COMP | MSB_COMP |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| X        | X        | X        | X        | X        | X        | X        | X        |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| LSB_COMP | LSB_COMP | LSB_COMP | LSB_COMP | LSB_COMP | LSB_COMP | LSB_COMP | LSB_COMP |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| X        | X        | X        | X        | X        | X        | X        | X        |

## Table 14-19476. RTC\_COMP Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                           |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                              |
| 15:8  | MSB_COMP | R/W    | X       | Indicates number of 32-kHz periods to be added into the 32-kHz counter every 4096 Secs, twos complement That means that to add one 32-kHz oscillator period every hour, the SW must write FFFF into COMP_MSB and COMP_LSB. To remove one 32-kHz oscillator period every hour, the SW must write 0001 into RTC_COMP_MSB and RTC_COMP_LSB. The 7FFF value is forbidden. |
| 7:0   | LSB_COMP | R/W    | X       | Indicates number of 32-kHz periods to be added into the 32-kHz counter every 4096 Secs, twos complement That means that to add one 32-kHz oscillator period every hour, the SW must write FFFF into COMP_MSB and COMP_LSB. To remove one 32-kHz oscillator period every hour, the SW must write 0001 into RTC_COMP_MSB and RTC_COMP_LSB. The 7FFF value is forbidden. |

## 14.8.7.3.2.6 RTC\_OFF\_ON\_S\_CNT\_LSW Register

## 14.8.7.3.2.6.1 RTC\_OFF\_ON\_S\_CNT\_LSW Register (Offset = 18h) [reset = 0h]

This register defines the OFF to ON time event

Return to Summary Table

## Table 14-19477. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_RTCSS0     | 2B1F 0018h         |

## Figure 14-9627. RTC\_OFF\_ON\_S\_CNT\_LSW Name Register

| 31               | 30               | 29               | 28               | 27               | 26               | 25               | 24               |
|------------------|------------------|------------------|------------------|------------------|------------------|------------------|------------------|
| OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW |
| R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| X                | X                | X                | X                | X                | X                | X                | X                |
| 23               | 22               | 21               | 20               | 19               | 18               | 17               | 16               |
| OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW |
| R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| X                | X                | X                | X                | X                | X                | X                | X                |
| 15               | 14               | 13               | 12               | 11               | 10               | 9                | 8                |
| OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW |
| R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| X                | X                | X                | X                | X                | X                | X                | X                |
| 7                | 6                | 5                | 4                | 3                | 2                | 1                | 0                |
| OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW | OFF_ON_S_CNT_LSW |
| R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| X                | X                | X                | X                | X                | X                | X                | X                |

## Table 14-19478. RTC\_OFF\_ON\_S\_CNT\_LSW Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                          |
|-------|------------------|--------|---------|--------------------------------------|
| 31:0  | OFF_ON_S_CNT_LSW | R/W    | X       | The lower word of the OFF to ON time |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.8.7.3.2.7 RTC\_OFF\_ON\_S\_CNT\_MSW Register

## 14.8.7.3.2.7.1 RTC\_OFF\_ON\_S\_CNT\_MSW Register (Offset = 1Ch) [reset = 0h]

This register defines the OFF to ON time event

Return to Summary Table

## Table 14-19479. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_RTCSS0     | 2B1F 001Ch         |

## Figure 14-9628. RTC\_OFF\_ON\_S\_CNT\_MSW Name Register

| 31               | 30               | 29               | 28               | 27               | 26               | 25               | 24               |
|------------------|------------------|------------------|------------------|------------------|------------------|------------------|------------------|
| RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         |
| NONE             | NONE             | NONE             | NONE             | NONE             | NONE             | NONE             | NONE             |
| 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 23               | 22               | 21               | 20               | 19               | 18               | 17               | 16               |
| RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         |
| NONE             | NONE             | NONE             | NONE             | NONE             | NONE             | NONE             | NONE             |
| 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 15               | 14               | 13               | 12               | 11               | 10               | 9                | 8                |
| OFF_ON_S_CNT_MSW | OFF_ON_S_CNT_MSW | OFF_ON_S_CNT_MSW | OFF_ON_S_CNT_MSW | OFF_ON_S_CNT_MSW | OFF_ON_S_CNT_MSW | OFF_ON_S_CNT_MSW | OFF_ON_S_CNT_MSW |
| R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| X                | X                | X                | X                | X                | X                | X                | X                |
| 7                | 6                | 5                | 4                | 3                | 2                | 1                | 0                |
| OFF_ON_S_CNT_MSW | OFF_ON_S_CNT_MSW | OFF_ON_S_CNT_MSW | OFF_ON_S_CNT_MSW | OFF_ON_S_CNT_MSW | OFF_ON_S_CNT_MSW | OFF_ON_S_CNT_MSW | OFF_ON_S_CNT_MSW |
| R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| X                | X                | X                | X                | X                | X                | X                | X                |

## Table 14-19480. RTC\_OFF\_ON\_S\_CNT\_MSW Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description   |
|-------|------------------|--------|---------|---------------|
| 31:16 | RESERVED         | NONE   | 0h      | Reserved      |
| 15:0  | OFF_ON_S_CNT_MSW | R/W    | X       | The           |

## 14.8.7.3.2.8 RTC\_ON\_OFF\_S\_CNT\_LSW Register

## 14.8.7.3.2.8.1 RTC\_ON\_OFF\_S\_CNT\_LSW Register (Offset = 20h) [reset = 0h]

This register defines the ON to OFF time event

Return to Summary Table

## Table 14-19481. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_RTCSS0     | 2B1F 0020h         |

## Figure 14-9629. RTC\_ON\_OFF\_S\_CNT\_LSW Name Register

| 31               | 30               | 29               | 28               | 27               | 26               | 25               | 24               |
|------------------|------------------|------------------|------------------|------------------|------------------|------------------|------------------|
| ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW |
| R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| X                | X                | X                | X                | X                | X                | X                | X                |
| 23               | 22               | 21               | 20               | 19               | 18               | 17               | 16               |
| ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW |
| R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| X                | X                | X                | X                | X                | X                | X                | X                |
| 15               | 14               | 13               | 12               | 11               | 10               | 9                | 8                |
| ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW |
| R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| X                | X                | X                | X                | X                | X                | X                | X                |
| 7                | 6                | 5                | 4                | 3                | 2                | 1                | 0                |
| ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW | ON_OFF_S_CNT_LSW |
| R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| X                | X                | X                | X                | X                | X                | X                | X                |

## Table 14-19482. RTC\_ON\_OFF\_S\_CNT\_LSW Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description   |
|-------|------------------|--------|---------|---------------|
| 31:0  | ON_OFF_S_CNT_LSW | R/W    | X       | The           |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.8.7.3.2.9 RTC\_ON\_OFF\_S\_CNT\_MSW Register

## 14.8.7.3.2.9.1 RTC\_ON\_OFF\_S\_CNT\_MSW Register (Offset = 24h) [reset = 0h]

This register defines the ON to OFF time event

Return to Summary Table

## Table 14-19483. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_RTCSS0     | 2B1F 0024h         |

## Figure 14-9630. RTC\_ON\_OFF\_S\_CNT\_MSW Name Register

| 31               | 30               | 29               | 28               | 27               | 26               | 25               | 24               |
|------------------|------------------|------------------|------------------|------------------|------------------|------------------|------------------|
| RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         |
| NONE             | NONE             | NONE             | NONE             | NONE             | NONE             | NONE             | NONE             |
| 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 23               | 22               | 21               | 20               | 19               | 18               | 17               | 16               |
| RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         | RESERVED         |
| NONE             | NONE             | NONE             | NONE             | NONE             | NONE             | NONE             | NONE             |
| 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 15               | 14               | 13               | 12               | 11               | 10               | 9                | 8                |
| ON_OFF_S_CNT_MSW | ON_OFF_S_CNT_MSW | ON_OFF_S_CNT_MSW | ON_OFF_S_CNT_MSW | ON_OFF_S_CNT_MSW | ON_OFF_S_CNT_MSW | ON_OFF_S_CNT_MSW | ON_OFF_S_CNT_MSW |
| R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| X                | X                | X                | X                | X                | X                | X                | X                |
| 7                | 6                | 5                | 4                | 3                | 2                | 1                | 0                |
| ON_OFF_S_CNT_MSW | ON_OFF_S_CNT_MSW | ON_OFF_S_CNT_MSW | ON_OFF_S_CNT_MSW | ON_OFF_S_CNT_MSW | ON_OFF_S_CNT_MSW | ON_OFF_S_CNT_MSW | ON_OFF_S_CNT_MSW |
| R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| X                | X                | X                | X                | X                | X                | X                | X                |

## Table 14-19484. RTC\_ON\_OFF\_S\_CNT\_MSW Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description   |
|-------|------------------|--------|---------|---------------|
| 31:16 | RESERVED         | NONE   | 0h      | Reserved      |
| 15:0  | ON_OFF_S_CNT_MSW | R/W    | X       | The           |

## 14.8.7.3.2.10 RTC\_DEBOUNCE Register

## 14.8.7.3.2.10.1 RTC\_DEBOUNCE Register (Offset = 28h) [reset = 0h]

The Debounce register defines the debounce timer useing the 32768 Hz clock. It allows choosing the timing or the accuracy of

Return to Summary Table

Table 14-19485. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_RTCSS0     | 2B1F 0028h         |

## Figure 14-9631. RTC\_DEBOUNCE Name Register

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
| DEBOUNCE | DEBOUNCE | DEBOUNCE | DEBOUNCE | DEBOUNCE | DEBOUNCE | DEBOUNCE | DEBOUNCE |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| X        | X        | X        | X        | X        | X        | X        | X        |

## Table 14-19486. RTC\_DEBOUNCE Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                |
|-------|----------|--------|---------|----------------------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                                   |
| 7:0   | DEBOUNCE | R/W    | X       | Debounce time 0 debounce time is 30.52 uS N debounce time is 30.52us*(N+1) |

<!-- image -->

<!-- image -->

## 14.8.7.3.2.11 RTC\_ANALOG Register

## 14.8.7.3.2.11.1 RTC\_ANALOG Register (Offset = 2Ch) [reset = 0h]

This register goes to the Analog Block

Return to Summary Table

## Table 14-19487. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_RTCSS0     | 2B1F 002Ch         |

## Figure 14-9632. RTC\_ANALOG Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| ANALOG | ANALOG | ANALOG | ANALOG | ANALOG | ANALOG | ANALOG | ANALOG |
| R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| ANALOG | ANALOG | ANALOG | ANALOG | ANALOG | ANALOG | ANALOG | ANALOG |
| R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| ANALOG | ANALOG | ANALOG | ANALOG | ANALOG | ANALOG | ANALOG | ANALOG |
| R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| ANALOG | ANALOG | ANALOG | ANALOG | ANALOG | ANALOG | ANALOG | ANALOG |
| R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-19488. RTC\_ANALOG Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description              |
|-------|---------|--------|---------|--------------------------|
| 31:0  | ANALOG  | R/W    | 0h      | Analog Configuration MMR |

## 14.8.7.3.2.12 RTC\_SCRATCH0\_j Register

## 14.8.7.3.2.12.1 RTC\_SCRATCH0\_j Register (Offset = 30h) [reset = 0h]

The Scratch Storage Registers can be used to hold information in the battery backuped domain while the device is powered down.

Return to Summary Table

Table 14-19489. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| WKUP_RTCSS0     | 2B1F 0030h + formula |

## Figure 14-9633. RTC\_SCRATCH0\_j Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| SCRATCH0 | SCRATCH0 | SCRATCH0 | SCRATCH0 | SCRATCH0 | SCRATCH0 | SCRATCH0 | SCRATCH0 |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| X        | X        | X        | X        | X        | X        | X        | X        |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| SCRATCH0 | SCRATCH0 | SCRATCH0 | SCRATCH0 | SCRATCH0 | SCRATCH0 | SCRATCH0 | SCRATCH0 |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| X        | X        | X        | X        | X        | X        | X        | X        |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| SCRATCH0 | SCRATCH0 | SCRATCH0 | SCRATCH0 | SCRATCH0 | SCRATCH0 | SCRATCH0 | SCRATCH0 |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| X        | X        | X        | X        | X        | X        | X        | X        |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| SCRATCH0 | SCRATCH0 | SCRATCH0 | SCRATCH0 | SCRATCH0 | SCRATCH0 | SCRATCH0 | SCRATCH0 |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| X        | X        | X        | X        | X        | X        | X        | X        |

## Table 14-19490. RTC\_SCRATCH0\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                    |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | SCRATCH0 | R/W    | X       | The scratch0 holds data in the battery backed domain for use by the device when powered on. This would typically be used to store signatures other information of similar ilk. |

<!-- image -->

<!-- image -->

## 14.8.7.3.2.13 RTC\_GENRAL\_CTL Register

## 14.8.7.3.2.13.1 RTC\_GENRAL\_CTL Register (Offset = 50h) [reset = 0h]

This is the main RTC control register

Return to Summary Table

## Table 14-19491. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_RTCSS0     | 2B1F 0050h         |

## Figure 14-9634. RTC\_GENRAL\_CTL Name Register

| 31       | 30       | 29               | 28       | 27         | 26         | 25         | 24         |
|----------|----------|------------------|----------|------------|------------|------------|------------|
| RESERVED | RESERVED | RESERVED         | RESERVED | RESERVED   | RESERVED   | CNT_FMODE  | CNT_FMODE  |
| NONE     | NONE     | NONE             | NONE     | NONE       | NONE       | R/W        | R/W        |
| 0h       | 0h       | 0h               | 0h       | 0h         | 0h         | 0h         | 0h         |
| 23       | 22       | 21               | 20       | 19         | 18         | 17         | 16         |
| UNLOCK   | RESERVED | O32K_OSC_DE P_EN |          | RESERVED   |            | SW_OFF     | PWR_OFF_EN |
| R        | NONE     | R/W              |          | NONE       |            | W          | R/W        |
| 0h       | 0h       | 0h               |          | 0h         |            | X          | 0h         |
| 15       | 14       | 13               | 12       | 11         | 10         | 9          | 8          |
| RESERVED | RESERVED | RESERVED         | RESERVED | WKUP_DB_EN | WKUP_DB_EN | WKUP_DB_EN | WKUP_DB_EN |
| NONE     | NONE     | NONE             | NONE     | R/W        | R/W        | R/W        | R/W        |
| 0h       | 0h       | 0h               | 0h       | 0h         | 0h         | 0h         | 0h         |
| 7        | 6        | 5                | 4        | 3          | 2          | 1          | 0          |
| WKUP_POL | WKUP_POL | WKUP_POL         | WKUP_POL | WKUP_EN    | WKUP_EN    | WKUP_EN    | WKUP_EN    |
| R/W      | R/W      | R/W              | R/W      | R/W        | R/W        | R/W        | R/W        |
| 0h       | 0h       | 0h               | 0h       | 0h         | 0h         | 0h         | 0h         |

## Table 14-19492. RTC\_GENRAL\_CTL Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                                                            |
|-------|-----------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:26 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                               |
| 25:24 | CNT_FMODE       | R/W    | 0h      | This defines which read freeze mode is enabled, 10 = S_CNT_LSW When SW reads S_CNT_LSW it will snap S_CNT_MSW 01 = SUB_S_CNT When SW reads SUB_S_CNT it will snap S_CNT_MSW and S_CNT_LSW 00 = Disable |
| 23    | UNLOCK          | R      | 0h      | The status of the UNLOCKED state, 1 = UnLocked 0 = Locked                                                                                                                                              |
| 22    | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                               |
| 21    | O32K_OSC_DEP_EN | R/W    | 0h      | This controls if a high to low transition dependence is required before the CORE domain can read or write the ON domain, 1 = Enable 0 = Disable                                                        |
| 20:18 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                               |
| 17    | SW_OFF          | W      | X       | The SW can issue a ON_OFF event, Wrt 1 for OFF event Wrt 0 has no effect, The OFF event will occur within 31uS and relock the core                                                                     |
| 16    | PWR_OFF_EN      | R/W    | 0h      | This allows the PMIC_ENABLE to go from a ON to OFF state by SW or ON_OFF event                                                                                                                         |
| 15:12 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                               |
| 11:8  | WKUP_DB_EN      | R/W    | 0h      | External Wakeup Debounce Enable 1 = Enable 0 = Disable                                                                                                                                                 |

<!-- image -->

## Table 14-19492. RTC\_GENRAL\_CTL Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                           |
|-------|----------|--------|---------|-------------------------------------------------------|
| 7:4   | WKUP_POL | R/W    | 0h      | External Wakeup Polarity 1 = Active High = Active Low |
| 3:0   | WKUP_EN  | R/W    | 0h      | External Wakeup Enable 1 = Enable 0 = Disable         |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.7.3.2.14 RTC\_IRQSTATUS\_RAW\_SYS Register

## 14.8.7.3.2.14.1 RTC\_IRQSTATUS\_RAW\_SYS Register (Offset = 54h) [reset = 0h]

Interrupt Raw Status Register

Return to Summary Table

## Table 14-19493. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_RTCSS0     | 2B1F 0054h         |

## Figure 14-9635. RTC\_IRQSTATUS\_RAW\_SYS Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25            | 24            |
|----------|----------|----------|----------|----------|----------|---------------|---------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED      |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE          |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h            |
| 23       | 22       | 21       | 20       | 19       | 18       | 17            | 16            |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED      |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE          |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h            |
| 15       | 14       | 13       | 12       | 11       | 10       | 9             | 8             |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED      |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE          |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h            |
| 7        | 6        | 5        | 4        | 3        | 2        | 1             | 0             |
|          |          | RESERVED |          |          |          | EVENT_OFF_O N | EVENT_ON_O FF |
|          |          | NONE     |          |          |          | R/W1TS        | R/W1TS        |
|          |          | 0h       |          |          |          | 0h            | 0h            |

## Table 14-19494. RTC\_IRQSTATUS\_RAW\_SYS Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                                                                    |
|-------|--------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------|
| 31:2  | RESERVED     | NONE   | 0h      | Reserved                                                                                                                       |
| 1     | EVENT_OFF_ON | R/W1TS | 0h      | Raw status of OFF_ON interrupt for event_off_on. Write 1 to set the (raw) status, mostly for debug. Writing a 0 has no effect. |
| 0     | EVENT_ON_OFF | R/W1TS | 0h      | Raw status of ON_OFF interrupt for event_on_off. Write 1 to set the (raw) status, mostly for debug. Writing a 0 has no effect. |

## 14.8.7.3.2.15 RTC\_IRQSTATUS\_SYS Register

## 14.8.7.3.2.15.1 RTC\_IRQSTATUS\_SYS Register (Offset = 58h) [reset = 0h]

The EXT\_WAKEUP events are level-sensitive and not edge-sensitive. When debounce is enabled, clearing an EXT\_WAKEUP event may have no effect because the interrupt triggers again immediately. See the Interrupt Service Routine section of the Programming Usage Guide.

Return to Summary Table

Table 14-19495. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_RTCSS0     | 2B1F 0058h         |

## Figure 14-9636. RTC\_IRQSTATUS\_SYS Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25            | 24            |
|----------|----------|----------|----------|----------|----------|---------------|---------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED      |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE          |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h            |
| 23       | 22       | 21       | 20       | 19       | 18       | 17            | 16            |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED      |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE          |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h            |
| 15       | 14       | 13       | 12       | 11       | 10       | 9             | 8             |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED      |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE          |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h            |
| 7        | 6        | 5        | 4        | 3        | 2        | 1             | 0             |
|          |          | RESERVED |          |          |          | EVENT_OFF_O N | EVENT_ON_O FF |
|          |          | NONE     |          |          |          | R/W1TC        | R/W1TC        |
|          |          | 0h       |          |          |          | 0h            | 0h            |

## Table 14-19496. RTC\_IRQSTATUS\_SYS Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                                                                                                                                        |
|-------|--------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:2  | RESERVED     | NONE   | 0h      | Reserved                                                                                                                                                                                           |
| 1     | EVENT_OFF_ON | R/W1TC | 0h      | Enabled status of OFF_ON interrupt for event_off_on. Write 1 to clear the status after interrupt has been serviced (raw status gets cleared, i.e. even if not enabled). Writing a 0 has no effect. |
| 0     | EVENT_ON_OFF | R/W1TC | 0h      | Enabled status of ON_OFF interrupt for event_on_off. Write 1 to clear the status after interrupt has been serviced (raw status gets cleared, i.e. even if not enabled). Writing a 0 has no effect. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.7.3.2.16 RTC\_IRQENABLE\_SET\_SYS Register

## 14.8.7.3.2.16.1 RTC\_IRQENABLE\_SET\_SYS Register (Offset = 5Ch) [reset = 0h]

Interrupt Enable Set Register

Return to Summary Table

## Table 14-19497. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_RTCSS0     | 2B1F 005Ch         |

## Figure 14-9637. RTC\_IRQENABLE\_SET\_SYS Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25               | 24               |
|----------|----------|----------|----------|----------|----------|------------------|------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED         | RESERVED         |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE             | NONE             |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h               | 0h               |
| 23       | 22       | 21       | 20       | 19       | 18       | 17               | 16               |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED         | RESERVED         |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE             | NONE             |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h               | 0h               |
| 15       | 14       | 13       | 12       | 11       | 10       | 9                | 8                |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED         | RESERVED         |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE             | NONE             |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h               | 0h               |
| 7        | 6        | 5        | 4        | 3        | 2        | 1                | 0                |
|          |          | RESERVED |          |          |          | EN_EVENT_OF F_ON | EN_EVENT_O N_OFF |
|          |          | NONE     |          |          |          | R/W1TS           | R/W1TS           |
|          |          | 0h       |          |          |          | 0h               | 0h               |

## Table 14-19498. RTC\_IRQENABLE\_SET\_SYS Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                                                        |
|-------|-----------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:2  | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                           |
| 1     | EN_EVENT_OFF_ON | R/W1TS | 0h      | Enable set for OFF_ON interrupt for event_off_on. Writing a 1 will enable the interrupt, and set this bit as well as the corresponding Interrupt Enable Clear Register. Writing a 0 has no effect. |
| 0     | EN_EVENT_ON_OFF | R/W1TS | 0h      | Enable set for ON_OFF interrupt for event_on_off. Writing a 1 will enable the interrupt, and set this bit as well as the corresponding Interrupt Enable Clear Register. Writing a 0 has no effect. |

## 14.8.7.3.2.17 RTC\_IRQENABLE\_CLR\_SYS Register

## 14.8.7.3.2.17.1 RTC\_IRQENABLE\_CLR\_SYS Register (Offset = 60h) [reset = 0h]

Interrupt Enable Clear Register

Return to Summary Table

## Table 14-19499. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_RTCSS0     | 2B1F 0060h         |

## Figure 14-9638. RTC\_IRQENABLE\_CLR\_SYS Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25               | 24               |
|----------|----------|----------|----------|----------|----------|------------------|------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED         | RESERVED         |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE             | NONE             |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h               | 0h               |
| 23       | 22       | 21       | 20       | 19       | 18       | 17               | 16               |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED         | RESERVED         |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE             | NONE             |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h               | 0h               |
| 15       | 14       | 13       | 12       | 11       | 10       | 9                | 8                |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED         | RESERVED         |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE             | NONE             |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h               | 0h               |
| 7        | 6        | 5        | 4        | 3        | 2        | 1                | 0                |
|          |          | RESERVED |          |          |          | EN_EVENT_OF F_ON | EN_EVENT_O N_OFF |
|          |          | NONE     |          |          |          | R/W1TC           | R/W1TC           |
|          |          | 0h       |          |          |          | 0h               | 0h               |

## Table 14-19500. RTC\_IRQENABLE\_CLR\_SYS Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                                                           |
|-------|-----------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:2  | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                              |
| 1     | EN_EVENT_OFF_ON | R/W1TC | 0h      | Enable clear for OFF_ON interrupt for event_off_on. Writing a 1 will disable the interrupt, and clear this bit as well as the corresponding Interrupt Enable Set Register. Writing a 0 has no effect. |
| 0     | EN_EVENT_ON_OFF | R/W1TC | 0h      | Enable clear for ON_OFF interrupt for event_on_off. Writing a 1 will disable the interrupt, and clear this bit as well as the corresponding Interrupt Enable Set Register. Writing a 0 has no effect. |

<!-- image -->

<!-- image -->

## 14.8.7.3.2.18 RTC\_SYNCPEND Register

## 14.8.7.3.2.18.1 RTC\_SYNCPEND Register (Offset = 68h) [reset = 0h]

The SW can determine status of wrt and rd access along with other status from the ON domain This register is located in the CORE domain and provides the control and status of the MMR Sync state machine. The RELOAD\_FROM\_BBD bit directly controls the the MMR Sync state machine in the DIG\_CORE domain and ignores the Functional Protection state machine. The RELOAD\_FROM\_BBD bit can be written with 1 regardless of if RTC is locked or unlocked. RTC will ignore a write of 1 to the RELOAD\_FROM\_BBD bit if RTC\_SYNCPEND.RD\_PEND is 1, or if RTC\_SYNCPEND.WR\_PEND is 1, or if any interrupt status bit in the RTC\_IRQSTATUS\_RAW\_SYS register is 1.

Return to Summary Table

Table 14-19501. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_RTCSS0     | 2B1F 0068h         |

## Figure 14-9639. RTC\_SYNCPEND Name Register

| 31               | 30         | 29         | 28         | 27       | 26            | 25       | 24             |
|------------------|------------|------------|------------|----------|---------------|----------|----------------|
| RELOAD_FRO M_BBD | RESERVED   | RESERVED   | RESERVED   | RESERVED | RESERVED      | RESERVED | RESERVED       |
| R/W              | NONE       | NONE       | NONE       | NONE     | NONE          | NONE     | NONE           |
| 0h               | 0h         | 0h         | 0h         | 0h       | 0h            | 0h       | 0h             |
| 23               | 22         | 21         | 20         | 19       | 18            | 17       | 16             |
| RESERVED         | RESERVED   | RESERVED   | RESERVED   | RESERVED | RESERVED      | RESERVED | RESERVED       |
| NONE             | NONE       | NONE       | NONE       | NONE     | NONE          | NONE     | NONE           |
| 0h               | 0h         | 0h         | 0h         | 0h       | 0h            | 0h       | 0h             |
| 15               | 14         | 13         | 12         | 11       | 10            | 9        | 8              |
| RESERVED         | RESERVED   | RESERVED   | RESERVED   | RESERVED | RESERVED      | RESERVED | PWR_ENABLE _ST |
| NONE             | NONE       | NONE       | NONE       | NONE     | NONE          | NONE     | R              |
| 0h               | 0h         | 0h         | 0h         | 0h       | 0h            | 0h       | X              |
| 7                | 6          | 5          | 4          | 3        | 2             | 1        | 0              |
| WKUP_DB_ST       | WKUP_DB_ST | WKUP_DB_ST | WKUP_DB_ST | WRT_ERR  | O32K_CLK_OB S | RD_PEND  | WR_PEND        |
| R                | R          | R          | R          | R/W1TC   | R             | R/W      | R/W            |
| X                | X          | X          | X          | 0h       | X             | X        | 0h             |

## Table 14-19502. RTC\_SYNCPEND Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                             |
|-------|-----------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RELOAD_FROM_BBD | R/W    | 0h      | The reload_from_bbd allows the registers to be reloaded from the battery backed domain. This is only allowed when the battery backed domain interface state machine is idle. Writing 1 triggers the MMR Sync to read the registers from the battery backed domain. This requires RD_PEND, WR_PEND, and all interrupts' raw status to be 0 when this is written. This operation affects the RD_PEND bit. |
| 30:9  | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                |
| 8     | PWR_ENABLE_ST   | R      | X       | The SW can read the state of PIMIC_ENABLE pin, this is raw state                                                                                                                                                                                                                                                                                                                                        |
| 7:4   | WKUP_DB_ST      | R      | X       | The SW can read the state of EXT_WAKEUP pins, this is raw state                                                                                                                                                                                                                                                                                                                                         |

<!-- image -->

## Table 14-19502. RTC\_SYNCPEND Register Field Descriptions (continued)

|   Bit | Field        | Type   | Reset   | Description                                                                                                                         |
|-------|--------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------|
|     3 | WRT_ERR      | R/W1TC | 0h      | Write Error Condition Wrt 1 to Clr Set when SW tries to Wrt when RTL is LOCKED or Wrt when RD_PEND is set 0 Not Occurred 1 Occurred |
|     2 | O32K_CLK_OBS | R      | X       | The SW can read the state of the main 32k clock                                                                                     |
|     1 | RD_PEND      | R/W    | X       | Status of synchronization from ON Domain after CORE reset or RELOAD_FROM_BBD 0 Completed 1 Pending or active                        |
|     0 | WR_PEND      | R/W    | 0h      | Status of synchronization to ON Domain after writing to CORE Domain over VBUS 0 Completed 1 Pending or active                       |

<!-- image -->

## 14.8.7.3.2.19 RTC\_KICK0 Register

## 14.8.7.3.2.19.1 RTC\_KICK0 Register (Offset = 70h) [reset = 0h]

The written data must be 0x83e70b13 to unlock this register. It must be written before the Kick1 register. The normal procedure to re-lock the functional protection mechanism is to write 0 to this register.

Return to Summary Table

## Table 14-19503. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_RTCSS0     | 2B1F 0070h         |

## Figure 14-9640. RTC\_KICK0 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| KICK0 | KICK0 | KICK0 | KICK0 | KICK0 | KICK0 | KICK0 | KICK0 |
| W     | W     | W     | W     | W     | W     | W     | W     |
| X     | X     | X     | X     | X     | X     | X     | X     |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| KICK0 | KICK0 | KICK0 | KICK0 | KICK0 | KICK0 | KICK0 | KICK0 |
| W     | W     | W     | W     | W     | W     | W     | W     |
| X     | X     | X     | X     | X     | X     | X     | X     |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| KICK0 | KICK0 | KICK0 | KICK0 | KICK0 | KICK0 | KICK0 | KICK0 |
| W     | W     | W     | W     | W     | W     | W     | W     |
| X     | X     | X     | X     | X     | X     | X     | X     |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| KICK0 | KICK0 | KICK0 | KICK0 | KICK0 | KICK0 | KICK0 | KICK0 |
| W     | W     | W     | W     | W     | W     | W     | W     |
| X     | X     | X     | X     | X     | X     | X     | X     |

## Table 14-19504. RTC\_KICK0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                              |
|-------|---------|--------|---------|----------------------------------------------------------|
| 31:0  | KICK0   | W      | X       | Kick0 MMR, must write 0x83e70b13 to unlock this register |

## 14.8.7.3.2.20 RTC\_KICK1 Register

## 14.8.7.3.2.20.1 RTC\_KICK1 Register (Offset = 74h) [reset = 0h]

The Kick1 register allows writing to unlock the kick1 data and the kicker mechanism to write to other MMRs. The written data must be 0x95a4f1e0 to unlock this register. If this is unlocked after the kick0 register is unlocked then the kicker mechanism is unlocked

The HOST must ensure that there is at least 60 microseconds of delay between a "new" lock state to a "new" unlock state. This should be implemented by ensuring that RTC\_SYNCPEND.WR\_PEND is 0 before performing the unlock writes. This is a consequence of the limitation that the functional unlock sequence must not be written while the mechanism is unlocked; if the unlock sequence is written at the wrong time, then the core domain and battery domain will not agree about their unlocked status. This will not be diagnosable in software and there is no recommended error recovery sequence for this condition.

For No Analog support, leave it unlocked.

## Return to Summary Table

Table 14-19505. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| WKUP_RTCSS0     | 2B1F 0074h         |

## Figure 14-9641. RTC\_KICK1 Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| KICK1 | KICK1 | KICK1 | KICK1 | KICK1 | KICK1 | KICK1 | KICK1 |
| W     | W     | W     | W     | W     | W     | W     | W     |
| X     | X     | X     | X     | X     | X     | X     | X     |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| KICK1 | KICK1 | KICK1 | KICK1 | KICK1 | KICK1 | KICK1 | KICK1 |
| W     | W     | W     | W     | W     | W     | W     | W     |
| X     | X     | X     | X     | X     | X     | X     | X     |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| KICK1 | KICK1 | KICK1 | KICK1 | KICK1 | KICK1 | KICK1 | KICK1 |
| W     | W     | W     | W     | W     | W     | W     | W     |
| X     | X     | X     | X     | X     | X     | X     | X     |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| KICK1 | KICK1 | KICK1 | KICK1 | KICK1 | KICK1 | KICK1 | KICK1 |
| W     | W     | W     | W     | W     | W     | W     | W     |
| X     | X     | X     | X     | X     | X     | X     | X     |

## Table 14-19506. RTC\_KICK1 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                 |
|-------|---------|--------|---------|-----------------------------------------------------------------------------|
| 31:0  | KICK1   | W      | X       | Kick1 MMR, must write 0x95a4f1e0 to unlock this register and the other MMRs |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.7.4 TIMER

## TIMER

14.8.7.4.1 TIMER Summaries

## TIMER Summaries

Table 14-19507. DMTIMER1MS Registers, Base Address=0240 0000h, Length=1024

| Offset   |   Length | Register Name            | TIMER0 Physical Address   | TIMER1 Physical Address   | TIMER2 Physical Address   |
|----------|----------|--------------------------|---------------------------|---------------------------|---------------------------|
| 0h       |       32 | DMTIMER1MS_TIDR          | 0480 0000h                | 0481 0000h                | 0482 0000h                |
| 10h      |       32 | DMTIMER1MS_TIOCP_CFG     | 0480 0010h                | 0481 0010h                | 0482 0010h                |
| 20h      |       32 | DMTIMER1MS_IRQ_EOI       | 0480 0020h                | 0481 0020h                | 0482 0020h                |
| 24h      |       32 | DMTIMER1MS_IRQSTATUS_RAW | 0480 0024h                | 0481 0024h                | 0482 0024h                |
| 28h      |       32 | DMTIMER1MS_IRQSTATUS     | 0480 0028h                | 0481 0028h                | 0482 0028h                |
| 2Ch      |       32 | DMTIMER1MS_IRQSTATUS_SET | 0480 002Ch                | 0481 002Ch                | 0482 002Ch                |
| 30h      |       32 | DMTIMER1MS_IRQSTATUS_CLR | 0480 0030h                | 0481 0030h                | 0482 0030h                |
| 34h      |       32 | DMTIMER1MS_IRQWAKEEN     | 0480 0034h                | 0481 0034h                | 0482 0034h                |
| 38h      |       32 | DMTIMER1MS_TCLR          | 0480 0038h                | 0481 0038h                | 0482 0038h                |
| 3Ch      |       32 | DMTIMER1MS_TCRR          | 0480 003Ch                | 0481 003Ch                | 0482 003Ch                |
| 40h      |       32 | DMTIMER1MS_TLDR          | 0480 0040h                | 0481 0040h                | 0482 0040h                |
| 44h      |       32 | DMTIMER1MS_TTGR          | 0480 0044h                | 0481 0044h                | 0482 0044h                |
| 48h      |       32 | DMTIMER1MS_TWPS          | 0480 0048h                | 0481 0048h                | 0482 0048h                |
| 4Ch      |       32 | DMTIMER1MS_TMAR          | 0480 004Ch                | 0481 004Ch                | 0482 004Ch                |
| 50h      |       32 | DMTIMER1MS_TCAR1         | 0480 0050h                | 0481 0050h                | 0482 0050h                |
| 54h      |       32 | DMTIMER1MS_TSICR         | 0480 0054h                | 0481 0054h                | 0482 0054h                |
| 58h      |       32 | DMTIMER1MS_TCAR2         | 0480 0058h                | 0481 0058h                | 0482 0058h                |
| 5Ch      |       32 | DMTIMER1MS_TPIR          | 0480 005Ch                | 0481 005Ch                | 0482 005Ch                |
| 60h      |       32 | DMTIMER1MS_TNIR          | 0480 0060h                | 0481 0060h                | 0482 0060h                |
| 64h      |       32 | DMTIMER1MS_TCVR          | 0480 0064h                | 0481 0064h                | 0482 0064h                |
| 68h      |       32 | DMTIMER1MS_TOCR          | 0480 0068h                | 0481 0068h                | 0482 0068h                |
| 6Ch      |       32 | DMTIMER1MS_TOWR          | 0480 006Ch                | 0481 006Ch                | 0482 006Ch                |

## Table 14-19508. DMTIMER1MS Registers, Base Address=0240 0000h, Length=1024

| Offset   |   Length | Register Name            | TIMER3 Physical Address   | TIMER4 Physical Address   | TIMER5 Physical Address   |
|----------|----------|--------------------------|---------------------------|---------------------------|---------------------------|
| 0h       |       32 | DMTIMER1MS_TIDR          | 0483 0000h                | 0240 0000h                | 0241 0000h                |
| 10h      |       32 | DMTIMER1MS_TIOCP_CFG     | 0483 0010h                | 0240 0010h                | 0241 0010h                |
| 20h      |       32 | DMTIMER1MS_IRQ_EOI       | 0483 0020h                | 0240 0020h                | 0241 0020h                |
| 24h      |       32 | DMTIMER1MS_IRQSTATUS_RAW | 0483 0024h                | 0240 0024h                | 0241 0024h                |
| 28h      |       32 | DMTIMER1MS_IRQSTATUS     | 0483 0028h                | 0240 0028h                | 0241 0028h                |
| 2Ch      |       32 | DMTIMER1MS_IRQSTATUS_SET | 0483 002Ch                | 0240 002Ch                | 0241 002Ch                |
| 30h      |       32 | DMTIMER1MS_IRQSTATUS_CLR | 0483 0030h                | 0240 0030h                | 0241 0030h                |
| 34h      |       32 | DMTIMER1MS_IRQWAKEEN     | 0483 0034h                | 0240 0034h                | 0241 0034h                |
| 38h      |       32 | DMTIMER1MS_TCLR          | 0483 0038h                | 0240 0038h                | 0241 0038h                |
| 3Ch      |       32 | DMTIMER1MS_TCRR          | 0483 003Ch                | 0240 003Ch                | 0241 003Ch                |
| 40h      |       32 | DMTIMER1MS_TLDR          | 0483 0040h                | 0240 0040h                | 0241 0040h                |

<!-- image -->

## Table 14-19508. DMTIMER1MS Registers, Base Address=0240 0000h, Length=1024 (continued)

| Offset   |   Length | Register Name    | TIMER3 Physical Address   | TIMER4 Physical Address   | TIMER5 Physical Address   |
|----------|----------|------------------|---------------------------|---------------------------|---------------------------|
| 44h      |       32 | DMTIMER1MS_TTGR  | 0483 0044h                | 0240 0044h                | 0241 0044h                |
| 48h      |       32 | DMTIMER1MS_TWPS  | 0483 0048h                | 0240 0048h                | 0241 0048h                |
| 4Ch      |       32 | DMTIMER1MS_TMAR  | 0483 004Ch                | 0240 004Ch                | 0241 004Ch                |
| 50h      |       32 | DMTIMER1MS_TCAR1 | 0483 0050h                | 0240 0050h                | 0241 0050h                |
| 54h      |       32 | DMTIMER1MS_TSICR | 0483 0054h                | 0240 0054h                | 0241 0054h                |
| 58h      |       32 | DMTIMER1MS_TCAR2 | 0483 0058h                | 0240 0058h                | 0241 0058h                |
| 5Ch      |       32 | DMTIMER1MS_TPIR  | 0483 005Ch                | 0240 005Ch                | 0241 005Ch                |
| 60h      |       32 | DMTIMER1MS_TNIR  | 0483 0060h                | 0240 0060h                | 0241 0060h                |
| 64h      |       32 | DMTIMER1MS_TCVR  | 0483 0064h                | 0240 0064h                | 0241 0064h                |
| 68h      |       32 | DMTIMER1MS_TOCR  | 0483 0068h                | 0240 0068h                | 0241 0068h                |
| 6Ch      |       32 | DMTIMER1MS_TOWR  | 0483 006Ch                | 0240 006Ch                | 0241 006Ch                |

## Table 14-19509. DMTIMER1MS Registers, Base Address=0240 0000h, Length=1024

| Offset   |   Length | Register Name            | TIMER6 Physical Address   | TIMER7 Physical Address   | MCU_TIMER0 Physical Address   |
|----------|----------|--------------------------|---------------------------|---------------------------|-------------------------------|
| 0h       |       32 | DMTIMER1MS_TIDR          | 0242 0000h                | 0243 0000h                | 0244 0000h                    |
| 10h      |       32 | DMTIMER1MS_TIOCP_CFG     | 0242 0010h                | 0243 0010h                | 0244 0010h                    |
| 20h      |       32 | DMTIMER1MS_IRQ_EOI       | 0242 0020h                | 0243 0020h                | 0244 0020h                    |
| 24h      |       32 | DMTIMER1MS_IRQSTATUS_RAW | 0242 0024h                | 0243 0024h                | 0244 0024h                    |
| 28h      |       32 | DMTIMER1MS_IRQSTATUS     | 0242 0028h                | 0243 0028h                | 0244 0028h                    |
| 2Ch      |       32 | DMTIMER1MS_IRQSTATUS_SET | 0242 002Ch                | 0243 002Ch                | 0244 002Ch                    |
| 30h      |       32 | DMTIMER1MS_IRQSTATUS_CLR | 0242 0030h                | 0243 0030h                | 0244 0030h                    |
| 34h      |       32 | DMTIMER1MS_IRQWAKEEN     | 0242 0034h                | 0243 0034h                | 0244 0034h                    |
| 38h      |       32 | DMTIMER1MS_TCLR          | 0242 0038h                | 0243 0038h                | 0244 0038h                    |
| 3Ch      |       32 | DMTIMER1MS_TCRR          | 0242 003Ch                | 0243 003Ch                | 0244 003Ch                    |
| 40h      |       32 | DMTIMER1MS_TLDR          | 0242 0040h                | 0243 0040h                | 0244 0040h                    |
| 44h      |       32 | DMTIMER1MS_TTGR          | 0242 0044h                | 0243 0044h                | 0244 0044h                    |
| 48h      |       32 | DMTIMER1MS_TWPS          | 0242 0048h                | 0243 0048h                | 0244 0048h                    |
| 4Ch      |       32 | DMTIMER1MS_TMAR          | 0242 004Ch                | 0243 004Ch                | 0244 004Ch                    |
| 50h      |       32 | DMTIMER1MS_TCAR1         | 0242 0050h                | 0243 0050h                | 0244 0050h                    |
| 54h      |       32 | DMTIMER1MS_TSICR         | 0242 0054h                | 0243 0054h                | 0244 0054h                    |
| 58h      |       32 | DMTIMER1MS_TCAR2         | 0242 0058h                | 0243 0058h                | 0244 0058h                    |
| 5Ch      |       32 | DMTIMER1MS_TPIR          | 0242 005Ch                | 0243 005Ch                | 0244 005Ch                    |
| 60h      |       32 | DMTIMER1MS_TNIR          | 0242 0060h                | 0243 0060h                | 0244 0060h                    |
| 64h      |       32 | DMTIMER1MS_TCVR          | 0242 0064h                | 0243 0064h                | 0244 0064h                    |
| 68h      |       32 | DMTIMER1MS_TOCR          | 0242 0068h                | 0243 0068h                | 0244 0068h                    |
| 6Ch      |       32 | DMTIMER1MS_TOWR          | 0242 006Ch                | 0243 006Ch                | 0244 006Ch                    |

Table 14-19510. DMTIMER1MS Registers, Base Address=0240 0000h, Length=1024

| Offset   |   Length | Register Name        | MCU_TIMER1 Physical Address   | MCU_TIMER2 Physical Address   | MCU_TIMER3 Physical Address   |
|----------|----------|----------------------|-------------------------------|-------------------------------|-------------------------------|
| 0h       |       32 | DMTIMER1MS_TIDR      | 0245 0000h                    | 0246 0000h                    | 0247 0000h                    |
| 10h      |       32 | DMTIMER1MS_TIOCP_CFG | 0245 0010h                    | 0246 0010h                    | 0247 0010h                    |
| 20h      |       32 | DMTIMER1MS_IRQ_EOI   | 0245 0020h                    | 0246 0020h                    | 0247 0020h                    |

<!-- image -->

## Table 14-19510. DMTIMER1MS Registers, Base Address=0240 0000h, Length=1024 (continued)

| Offset   |   Length | Register Name            | MCU_TIMER1 Physical Address   | MCU_TIMER2 Physical Address   | MCU_TIMER3 Physical Address   |
|----------|----------|--------------------------|-------------------------------|-------------------------------|-------------------------------|
| 24h      |       32 | DMTIMER1MS_IRQSTATUS_RAW | 0245 0024h                    | 0246 0024h                    | 0247 0024h                    |
| 28h      |       32 | DMTIMER1MS_IRQSTATUS     | 0245 0028h                    | 0246 0028h                    | 0247 0028h                    |
| 2Ch      |       32 | DMTIMER1MS_IRQSTATUS_SET | 0245 002Ch                    | 0246 002Ch                    | 0247 002Ch                    |
| 30h      |       32 | DMTIMER1MS_IRQSTATUS_CLR | 0245 0030h                    | 0246 0030h                    | 0247 0030h                    |
| 34h      |       32 | DMTIMER1MS_IRQWAKEEN     | 0245 0034h                    | 0246 0034h                    | 0247 0034h                    |
| 38h      |       32 | DMTIMER1MS_TCLR          | 0245 0038h                    | 0246 0038h                    | 0247 0038h                    |
| 3Ch      |       32 | DMTIMER1MS_TCRR          | 0245 003Ch                    | 0246 003Ch                    | 0247 003Ch                    |
| 40h      |       32 | DMTIMER1MS_TLDR          | 0245 0040h                    | 0246 0040h                    | 0247 0040h                    |
| 44h      |       32 | DMTIMER1MS_TTGR          | 0245 0044h                    | 0246 0044h                    | 0247 0044h                    |
| 48h      |       32 | DMTIMER1MS_TWPS          | 0245 0048h                    | 0246 0048h                    | 0247 0048h                    |
| 4Ch      |       32 | DMTIMER1MS_TMAR          | 0245 004Ch                    | 0246 004Ch                    | 0247 004Ch                    |
| 50h      |       32 | DMTIMER1MS_TCAR1         | 0245 0050h                    | 0246 0050h                    | 0247 0050h                    |
| 54h      |       32 | DMTIMER1MS_TSICR         | 0245 0054h                    | 0246 0054h                    | 0247 0054h                    |
| 58h      |       32 | DMTIMER1MS_TCAR2         | 0245 0058h                    | 0246 0058h                    | 0247 0058h                    |
| 5Ch      |       32 | DMTIMER1MS_TPIR          | 0245 005Ch                    | 0246 005Ch                    | 0247 005Ch                    |
| 60h      |       32 | DMTIMER1MS_TNIR          | 0245 0060h                    | 0246 0060h                    | 0247 0060h                    |
| 64h      |       32 | DMTIMER1MS_TCVR          | 0245 0064h                    | 0246 0064h                    | 0247 0064h                    |
| 68h      |       32 | DMTIMER1MS_TOCR          | 0245 0068h                    | 0246 0068h                    | 0247 0068h                    |
| 6Ch      |       32 | DMTIMER1MS_TOWR          | 0245 006Ch                    | 0246 006Ch                    | 0247 006Ch                    |

Table 14-19511. DMTIMER1MS Registers, Base Address=0240 0000h, Length=1024

| Offset   |   Length | Register Name            | WKUP_TIMER0 Physical Address   | WKUP_TIMER1 Physical Address   |
|----------|----------|--------------------------|--------------------------------|--------------------------------|
| 0h       |       32 | DMTIMER1MS_TIDR          | 2B10 0000h                     | 2B11 0000h                     |
| 10h      |       32 | DMTIMER1MS_TIOCP_CFG     | 2B10 0010h                     | 2B11 0010h                     |
| 20h      |       32 | DMTIMER1MS_IRQ_EOI       | 2B10 0020h                     | 2B11 0020h                     |
| 24h      |       32 | DMTIMER1MS_IRQSTATUS_RAW | 2B10 0024h                     | 2B11 0024h                     |
| 28h      |       32 | DMTIMER1MS_IRQSTATUS     | 2B10 0028h                     | 2B11 0028h                     |
| 2Ch      |       32 | DMTIMER1MS_IRQSTATUS_SET | 2B10 002Ch                     | 2B11 002Ch                     |
| 30h      |       32 | DMTIMER1MS_IRQSTATUS_CLR | 2B10 0030h                     | 2B11 0030h                     |
| 34h      |       32 | DMTIMER1MS_IRQWAKEEN     | 2B10 0034h                     | 2B11 0034h                     |
| 38h      |       32 | DMTIMER1MS_TCLR          | 2B10 0038h                     | 2B11 0038h                     |
| 3Ch      |       32 | DMTIMER1MS_TCRR          | 2B10 003Ch                     | 2B11 003Ch                     |
| 40h      |       32 | DMTIMER1MS_TLDR          | 2B10 0040h                     | 2B11 0040h                     |
| 44h      |       32 | DMTIMER1MS_TTGR          | 2B10 0044h                     | 2B11 0044h                     |
| 48h      |       32 | DMTIMER1MS_TWPS          | 2B10 0048h                     | 2B11 0048h                     |
| 4Ch      |       32 | DMTIMER1MS_TMAR          | 2B10 004Ch                     | 2B11 004Ch                     |
| 50h      |       32 | DMTIMER1MS_TCAR1         | 2B10 0050h                     | 2B11 0050h                     |
| 54h      |       32 | DMTIMER1MS_TSICR         | 2B10 0054h                     | 2B11 0054h                     |
| 58h      |       32 | DMTIMER1MS_TCAR2         | 2B10 0058h                     | 2B11 0058h                     |
| 5Ch      |       32 | DMTIMER1MS_TPIR          | 2B10 005Ch                     | 2B11 005Ch                     |
| 60h      |       32 | DMTIMER1MS_TNIR          | 2B10 0060h                     | 2B11 0060h                     |
| 64h      |       32 | DMTIMER1MS_TCVR          | 2B10 0064h                     | 2B11 0064h                     |
| 68h      |       32 | DMTIMER1MS_TOCR          | 2B10 0068h                     | 2B11 0068h                     |

<!-- image -->

## Table 14-19511. DMTIMER1MS Registers, Base Address=0240 0000h, Length=1024 (continued)

| Offset   |   Length | Register Name   | WKUP_TIMER0 Physical Address   | WKUP_TIMER1 Physical Address   |
|----------|----------|-----------------|--------------------------------|--------------------------------|
| 6Ch      |       32 | DMTIMER1MS_TOWR | 2B10 006Ch                     | 2B11 006Ch                     |

## 14.8.7.4.2 TIMER Registers

## TIMER Registers

<!-- image -->

## 14.8.7.4.2.1 DMTIMER1MS\_TIDR Register

## 14.8.7.4.2.1.1 DMTIMER1MS\_TIDR Register (Offset = 0h) [reset = 50003900h]

Peripheral ID

Return to Summary Table

## Table 14-19512. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_TIMER0      | 0480 0000h         |
| MCU_TIMER1      | 0481 0000h         |
| MCU_TIMER2      | 0482 0000h         |
| MCU_TIMER3      | 0483 0000h         |
| TIMER0          | 0240 0000h         |
| TIMER1          | 0241 0000h         |
| TIMER2          | 0242 0000h         |
| TIMER3          | 0243 0000h         |
| TIMER4          | 0244 0000h         |
| TIMER5          | 0245 0000h         |
| TIMER6          | 0246 0000h         |
| TIMER7          | 0247 0000h         |
| WKUP_TIMER0     | 2B10 0000h         |
| WKUP_TIMER1     | 2B11 0000h         |

## Figure 14-9642. DMTIMER1MS\_TIDR Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| SCHEME    | SCHEME    | BU        | BU        | MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 1h        | 1h        | 1h        | 1h        | 0h        | 0h        | 0h        | 0h        |
| 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
| MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
|           |           | RTL       |           |           |           | MAJOR     |           |
|           |           | R         |           |           |           | R         |           |
|           |           | 7h        |           |           |           | 1h        |           |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| CUSTOM    | CUSTOM    | MINOR     | MINOR     | MINOR     | MINOR     | MINOR     | MINOR     |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-19513. DMTIMER1MS\_TIDR Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description         |
|-------|---------|--------|---------|---------------------|
| 31:30 | SCHEME  | R      | 1h      | PID register scheme |

<!-- image -->

## Table 14-19513. DMTIMER1MS\_TIDR Register Field Descriptions (continued)

| Bit   | Field     | Type   | Reset   | Description                                                             |
|-------|-----------|--------|---------|-------------------------------------------------------------------------|
| 29:28 | BU        | R      | 1h      | Business Unit Reset Source: mod_g_rst_n 1 Wireless BU 2 Processors BU   |
| 27:16 | MODULE_ID | R      | 0h      | Module ID Reset Source: mod_g_rst_n                                     |
| 15:11 | RTL       | R      | 7h      | RTL revision. Will vary depending on release. Reset Source: mod_g_rst_n |
| 10:8  | MAJOR     | R      | 1h      | Major revision Reset Source: mod_g_rst_n                                |
| 7:6   | CUSTOM    | R      | 0h      | Custom Reset Source: mod_g_rst_n                                        |
| 5:0   | MINOR     | R      | 0h      | Minor revision Reset Source: mod_g_rst_n                                |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.7.4.2.2 DMTIMER1MS\_TIOCP\_CFG Register

## 14.8.7.4.2.2.1 DMTIMER1MS\_TIOCP\_CFG Register (Offset = 10h) [reset = 8h]

This register controls the various parameters of the OCP interface

Return to Summary Table

## Table 14-19514. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_TIMER0      | 0480 0010h         |
| MCU_TIMER1      | 0481 0010h         |
| MCU_TIMER2      | 0482 0010h         |
| MCU_TIMER3      | 0483 0010h         |
| TIMER0          | 0240 0010h         |
| TIMER1          | 0241 0010h         |
| TIMER2          | 0242 0010h         |
| TIMER3          | 0243 0010h         |
| TIMER4          | 0244 0010h         |
| TIMER5          | 0245 0010h         |
| TIMER6          | 0246 0010h         |
| TIMER7          | 0247 0010h         |
| WKUP_TIMER0     | 2B10 0010h         |
| WKUP_TIMER1     | 2B11 0010h         |

## Figure 14-9643. DMTIMER1MS\_TIOCP\_CFG Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | IDLEMODE | IDLEMODE | EMUFREE  | SOFTRESET |
| NONE     | NONE     | NONE     | NONE     | R/W      | R/W      | R/W      | R/W       |
| 0h       | 0h       | 0h       | 0h       | 2h       | 2h       | 0h       | 0h        |

## Table 14-19515. DMTIMER1MS\_TIOCP\_CFG Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:4  | RESERVED | NONE   | 0h      | Reserved      |

<!-- image -->

## Table 14-19515. DMTIMER1MS\_TIOCP\_CFG Register Field Descriptions (continued)

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|-------|-----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 3:2   | IDLEMODE  | R/W    | 2h      | Idle Mode Reset Source: mod_g_rst_n 0 local target's idle state follows (acknowledges) the system's idle reuquests unconditionaly, i.e. regardless of the IP module's internal requirments. Back mode, for debug only. 1 local target never enteres idle state. Back mode, for debug only. 2 local target's idle state eventually follows (acknowledges) the systems' idle requests, depending on the IP module's internal requirments. IP module shall not generate (IRQ- or DMA-request-releated) wakuep events. 3 local target's idle state eventually follows (acknowledges) the system's idle requests, depending on the IP module's internal requirents. IP module may generate (IRQ- or DMA-request-related) wakeup events when in idle state. Mode is only relevant if the appropriate IP module "swakeup" output(s) is (are) impolemented. |
| 1     | EMUFREE   | R/W    | 0h      | Emulation Mode Reset Source: mod_g_rst_n 0 The timer is frozen in emulation mode (PI_SUSPEND signal active) 1 The timer runs free, regardless of PI_SUSPEND value                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 0     | SOFTRESET | R/W    | 0h      | Software reset Reset Source: mod_g_rst_n 0 Read: Reset Done, no pending action Write: no action 1 Read: Reset ongoing Write: initiate software reset                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |

<!-- image -->

## 14.8.7.4.2.3 DMTIMER1MS\_IRQ\_EOI Register

## 14.8.7.4.2.3.1 DMTIMER1MS\_IRQ\_EOI Register (Offset = 20h) [reset = 0h]

Allows the generation of further pulses on the interrupt line, if an new interrupt event is pending, when using the pulsed output. Unused when using the level interrupt line

Return to Summary Table

Table 14-19516. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_TIMER0      | 0480 0020h         |
| MCU_TIMER1      | 0481 0020h         |
| MCU_TIMER2      | 0482 0020h         |
| MCU_TIMER3      | 0483 0020h         |
| TIMER0          | 0240 0020h         |
| TIMER1          | 0241 0020h         |
| TIMER2          | 0242 0020h         |
| TIMER3          | 0243 0020h         |
| TIMER4          | 0244 0020h         |
| TIMER5          | 0245 0020h         |
| TIMER6          | 0246 0020h         |
| TIMER7          | 0247 0020h         |
| WKUP_TIMER0     | 2B10 0020h         |
| WKUP_TIMER1     | 2B11 0020h         |

## Figure 14-9644. DMTIMER1MS\_IRQ\_EOI Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24          |
|----------|----------|----------|----------|----------|----------|----------|-------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h          |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h          |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8           |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h          |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0           |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | LINE_NUMBER |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W         |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h          |

## Table 14-19517. DMTIMER1MS\_IRQ\_EOI Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved      |

<!-- image -->

## Table 14-19517. DMTIMER1MS\_IRQ\_EOI Register Field Descriptions (continued)

|   Bit | Field       | Type   | Reset   | Description                                            |
|-------|-------------|--------|---------|--------------------------------------------------------|
|     0 | LINE_NUMBER | R/W    | 0h      | Idle Mode Reset Source: mod_g_rst_n 0 End of interrupt |

<!-- image -->

## 14.8.7.4.2.4 DMTIMER1MS\_IRQSTATUS\_RAW Register

## 14.8.7.4.2.4.1 DMTIMER1MS\_IRQSTATUS\_RAW Register (Offset = 24h) [reset = 0h]

Component interrupt request status. Check the corresponding secondary status register. Raw status is set even if event is not enabled. Write 1 to set the (raw) status, mostly for debug

Return to Summary Table

Table 14-19518. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_TIMER0      | 0480 0024h         |
| MCU_TIMER1      | 0481 0024h         |
| MCU_TIMER2      | 0482 0024h         |
| MCU_TIMER3      | 0483 0024h         |
| TIMER0          | 0240 0024h         |
| TIMER1          | 0241 0024h         |
| TIMER2          | 0242 0024h         |
| TIMER3          | 0243 0024h         |
| TIMER4          | 0244 0024h         |
| TIMER5          | 0245 0024h         |
| TIMER6          | 0246 0024h         |
| TIMER7          | 0247 0024h         |
| WKUP_TIMER0     | 2B10 0024h         |
| WKUP_TIMER1     | 2B11 0024h         |

## Figure 14-9645. DMTIMER1MS\_IRQSTATUS\_RAW Name Register

| 31       | 30       | 29       | 28       | 27       | 26            | 25          | 24          |
|----------|----------|----------|----------|----------|---------------|-------------|-------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED    | RESERVED    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE        | NONE        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h          | 0h          |
| 23       | 22       | 21       | 20       | 19       | 18            | 17          | 16          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED    | RESERVED    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE        | NONE        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h          | 0h          |
| 15       | 14       | 13       | 12       | 11       | 10            | 9           | 8           |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED    | RESERVED    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE        | NONE        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h          | 0h          |
| 7        | 6        | 5        | 4        | 3        | 2             | 1           | 0           |
|          |          | RESERVED |          |          | TCAR_IT_FLA G | OVF_IT_FLAG | MAT_IT_FLAG |
|          |          | NONE     |          |          | R/W1TS        | R/W1TS      | R/W1TS      |
|          |          | 0h       |          |          | 0h            | 0h          | 0h          |

## Table 14-19519. DMTIMER1MS\_IRQSTATUS\_RAW Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                 |
|-------|--------------|--------|---------|---------------------------------------------|
| 31:3  | RESERVED     | NONE   | 0h      | Reserved                                    |
| 2     | TCAR_IT_FLAG | R/W1TS | 0h      | Capture Interrupt Reset Source: mod_g_rst_n |

<!-- image -->

## Table 14-19519. DMTIMER1MS\_IRQSTATUS\_RAW Register Field Descriptions (continued)

|   Bit | Field       | Type   | Reset   | Description                                  |
|-------|-------------|--------|---------|----------------------------------------------|
|     1 | OVF_IT_FLAG | R/W1TS | 0h      | Overflow Interrupt Reset Source: mod_g_rst_n |
|     0 | MAT_IT_FLAG | R/W1TS | 0h      | Match Interrupt Reset Source: mod_g_rst_n    |

<!-- image -->

## 14.8.7.4.2.5 DMTIMER1MS\_IRQSTATUS Register

## 14.8.7.4.2.5.1 DMTIMER1MS\_IRQSTATUS Register (Offset = 28h) [reset = 0h]

Component interrupt request status. Check the corresponding secondary status register.Enabled status isn't set unless event is enabled.Write 1 to clear the status after interrupt has been serviced;raw status gets cleared, i.e. even if not enabled

Return to Summary Table

Table 14-19520. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_TIMER0      | 0480 0028h         |
| MCU_TIMER1      | 0481 0028h         |
| MCU_TIMER2      | 0482 0028h         |
| MCU_TIMER3      | 0483 0028h         |
| TIMER0          | 0240 0028h         |
| TIMER1          | 0241 0028h         |
| TIMER2          | 0242 0028h         |
| TIMER3          | 0243 0028h         |
| TIMER4          | 0244 0028h         |
| TIMER5          | 0245 0028h         |
| TIMER6          | 0246 0028h         |
| TIMER7          | 0247 0028h         |
| WKUP_TIMER0     | 2B10 0028h         |
| WKUP_TIMER1     | 2B11 0028h         |

Figure 14-9646. DMTIMER1MS\_IRQSTATUS Name Register

| 31       | 30       | 29       | 28       | 27       | 26            | 25          | 24          |
|----------|----------|----------|----------|----------|---------------|-------------|-------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED    | RESERVED    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE        | NONE        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h          | 0h          |
| 23       | 22       | 21       | 20       | 19       | 18            | 17          | 16          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED    | RESERVED    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE        | NONE        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h          | 0h          |
| 15       | 14       | 13       | 12       | 11       | 10            | 9           | 8           |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED    | RESERVED    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE        | NONE        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h          | 0h          |
| 7        | 6        | 5        | 4        | 3        | 2             | 1           | 0           |
|          |          | RESERVED |          |          | TCAR_IT_FLA G | OVF_IT_FLAG | MAT_IT_FLAG |
|          |          | NONE     |          |          | R/W1TC        | R/W1TC      | R/W1TC      |
|          |          | 0h       |          |          | 0h            | 0h          | 0h          |

## Table 14-19521. DMTIMER1MS\_IRQSTATUS Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                 |
|-------|--------------|--------|---------|---------------------------------------------|
| 31:3  | RESERVED     | NONE   | 0h      | Reserved                                    |
| 2     | TCAR_IT_FLAG | R/W1TC | 0h      | Capture Interrupt Reset Source: mod_g_rst_n |

<!-- image -->

## Table 14-19521. DMTIMER1MS\_IRQSTATUS Register Field Descriptions (continued)

|   Bit | Field       | Type   | Reset   | Description                                  |
|-------|-------------|--------|---------|----------------------------------------------|
|     1 | OVF_IT_FLAG | R/W1TC | 0h      | Overflow Interrupt Reset Source: mod_g_rst_n |
|     0 | MAT_IT_FLAG | R/W1TC | 0h      | Match Interrupt Reset Source: mod_g_rst_n    |

<!-- image -->

## 14.8.7.4.2.6 DMTIMER1MS\_IRQSTATUS\_SET Register

## 14.8.7.4.2.6.1 DMTIMER1MS\_IRQSTATUS\_SET Register (Offset = 2Ch) [reset = 0h]

Component interrupt request enable Write 1 to set;enable interrupt. Readout equal to corresponding \_CLR register.

Return to Summary Table

Table 14-19522. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_TIMER0      | 0480 002Ch         |
| MCU_TIMER1      | 0481 002Ch         |
| MCU_TIMER2      | 0482 002Ch         |
| MCU_TIMER3      | 0483 002Ch         |
| TIMER0          | 0240 002Ch         |
| TIMER1          | 0241 002Ch         |
| TIMER2          | 0242 002Ch         |
| TIMER3          | 0243 002Ch         |
| TIMER4          | 0244 002Ch         |
| TIMER5          | 0245 002Ch         |
| TIMER6          | 0246 002Ch         |
| TIMER7          | 0247 002Ch         |
| WKUP_TIMER0     | 2B10 002Ch         |
| WKUP_TIMER1     | 2B11 002Ch         |

## Figure 14-9647. DMTIMER1MS\_IRQSTATUS\_SET Name Register

| 31       | 30       | 29       | 28       | 27       | 26            | 25          | 24          |
|----------|----------|----------|----------|----------|---------------|-------------|-------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED    | RESERVED    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE        | NONE        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h          | 0h          |
| 23       | 22       | 21       | 20       | 19       | 18            | 17          | 16          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED    | RESERVED    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE        | NONE        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h          | 0h          |
| 15       | 14       | 13       | 12       | 11       | 10            | 9           | 8           |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED    | RESERVED    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE        | NONE        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h          | 0h          |
| 7        | 6        | 5        | 4        | 3        | 2             | 1           | 0           |
|          |          | RESERVED |          |          | TCAR_IT_FLA G | OVF_IT_FLAG | MAT_IT_FLAG |
|          |          | NONE     |          |          | R/W1TS        | R/W1TS      | R/W1TS      |
|          |          | 0h       |          |          | 0h            | 0h          | 0h          |

## Table 14-19523. DMTIMER1MS\_IRQSTATUS\_SET Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                 |
|-------|--------------|--------|---------|---------------------------------------------|
| 31:3  | RESERVED     | NONE   | 0h      | Reserved                                    |
| 2     | TCAR_IT_FLAG | R/W1TS | 0h      | Capture Interrupt Reset Source: mod_g_rst_n |

<!-- image -->

## Table 14-19523. DMTIMER1MS\_IRQSTATUS\_SET Register Field Descriptions (continued)

|   Bit | Field       | Type   | Reset   | Description                                  |
|-------|-------------|--------|---------|----------------------------------------------|
|     1 | OVF_IT_FLAG | R/W1TS | 0h      | Overflow Interrupt Reset Source: mod_g_rst_n |
|     0 | MAT_IT_FLAG | R/W1TS | 0h      | Match Interrupt Reset Source: mod_g_rst_n    |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.7.4.2.7 DMTIMER1MS\_IRQSTATUS\_CLR Register

## 14.8.7.4.2.7.1 DMTIMER1MS\_IRQSTATUS\_CLR Register (Offset = 30h) [reset = 0h]

Component interrupt request enable. Write 1 to clear; disable interrupt. Readout equal to corresponding \_SET register

Return to Summary Table

Table 14-19524. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_TIMER0      | 0480 0030h         |
| MCU_TIMER1      | 0481 0030h         |
| MCU_TIMER2      | 0482 0030h         |
| MCU_TIMER3      | 0483 0030h         |
| TIMER0          | 0240 0030h         |
| TIMER1          | 0241 0030h         |
| TIMER2          | 0242 0030h         |
| TIMER3          | 0243 0030h         |
| TIMER4          | 0244 0030h         |
| TIMER5          | 0245 0030h         |
| TIMER6          | 0246 0030h         |
| TIMER7          | 0247 0030h         |
| WKUP_TIMER0     | 2B10 0030h         |
| WKUP_TIMER1     | 2B11 0030h         |

## Figure 14-9648. DMTIMER1MS\_IRQSTATUS\_CLR Name Register

| 31       | 30       | 29       | 28       | 27       | 26            | 25          | 24          |
|----------|----------|----------|----------|----------|---------------|-------------|-------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED    | RESERVED    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE        | NONE        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h          | 0h          |
| 23       | 22       | 21       | 20       | 19       | 18            | 17          | 16          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED    | RESERVED    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE        | NONE        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h          | 0h          |
| 15       | 14       | 13       | 12       | 11       | 10            | 9           | 8           |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED    | RESERVED    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE        | NONE        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h          | 0h          |
| 7        | 6        | 5        | 4        | 3        | 2             | 1           | 0           |
|          |          | RESERVED |          |          | TCAR_IT_FLA G | OVF_IT_FLAG | MAT_IT_FLAG |
|          |          | NONE     |          |          | R/W1TC        | R/W1TC      | R/W1TC      |
|          |          | 0h       |          |          | 0h            | 0h          | 0h          |

## Table 14-19525. DMTIMER1MS\_IRQSTATUS\_CLR Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description       |
|-------|--------------|--------|---------|-------------------|
| 31:3  | RESERVED     | NONE   | 0h      | Reserved          |
| 2     | TCAR_IT_FLAG | R/W1TC | 0h      | Capture Interrupt |

<!-- image -->

## Table 14-19525. DMTIMER1MS\_IRQSTATUS\_CLR Register Field Descriptions (continued)

|   Bit | Field       | Type   | Reset   | Description                                  |
|-------|-------------|--------|---------|----------------------------------------------|
|     1 | OVF_IT_FLAG | R/W1TC | 0h      | Overflow Interrupt Reset Source: mod_g_rst_n |
|     0 | MAT_IT_FLAG | R/W1TC | 0h      | Match Interrupt Reset Source: mod_g_rst_n    |

<!-- image -->

## 14.8.7.4.2.8 DMTIMER1MS\_IRQWAKEEN Register

## 14.8.7.4.2.8.1 DMTIMER1MS\_IRQWAKEEN Register (Offset = 34h) [reset = 0h]

Wakeup-enabled events taking place when module is idle shall generate an asynchronous wakeup

Return to Summary Table

## Table 14-19526. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_TIMER0      | 0480 0034h         |
| MCU_TIMER1      | 0481 0034h         |
| MCU_TIMER2      | 0482 0034h         |
| MCU_TIMER3      | 0483 0034h         |
| TIMER0          | 0240 0034h         |
| TIMER1          | 0241 0034h         |
| TIMER2          | 0242 0034h         |
| TIMER3          | 0243 0034h         |
| TIMER4          | 0244 0034h         |
| TIMER5          | 0245 0034h         |
| TIMER6          | 0246 0034h         |
| TIMER7          | 0247 0034h         |
| WKUP_TIMER0     | 2B10 0034h         |
| WKUP_TIMER1     | 2B11 0034h         |

## Figure 14-9649. DMTIMER1MS\_IRQWAKEEN Name Register

| 31       | 30       | 29       | 28       | 27       | 26           | 25           | 24            |
|----------|----------|----------|----------|----------|--------------|--------------|---------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED     | RESERVED     | RESERVED      |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE         | NONE         | NONE          |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h           | 0h           | 0h            |
| 23       | 22       | 21       | 20       | 19       | 18           | 17           | 16            |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED     | RESERVED     | RESERVED      |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE         | NONE         | NONE          |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h           | 0h           | 0h            |
| 15       | 14       | 13       | 12       | 11       | 10           | 9            | 8             |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED     | RESERVED     | RESERVED      |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE         | NONE         | NONE          |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h           | 0h           | 0h            |
| 7        | 6        | 5        | 4        | 3        | 2            | 1            | 0             |
|          |          | RESERVED |          |          | MAT_WUP_EN A | OVF_WUP_EN A | TCAR_WUP_E NA |
|          |          | NONE     |          |          | R/W          | R/W          | R/W           |
|          |          | 0h       |          |          | 0h           | 0h           | 0h            |

## Table 14-19527. DMTIMER1MS\_IRQWAKEEN Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                   |
|-------|-------------|--------|---------|-----------------------------------------------|
| 31:3  | RESERVED    | NONE   | 0h      | Reserved                                      |
| 2     | MAT_WUP_ENA | R/W    | 0h      | Match Wakeup Enable Reset Source: mod_g_rst_n |

<!-- image -->

## Table 14-19527. DMTIMER1MS\_IRQWAKEEN Register Field Descriptions (continued)

|   Bit | Field        | Type   | Reset   | Description                                      |
|-------|--------------|--------|---------|--------------------------------------------------|
|     1 | OVF_WUP_ENA  | R/W    | 0h      | Overflow Wakeup Enable Reset Source: mod_g_rst_n |
|     0 | TCAR_WUP_ENA | R/W    | 0h      | Capture Wakeup Enable Reset Source: mod_g_rst_n  |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.7.4.2.9 DMTIMER1MS\_TCLR Register

## 14.8.7.4.2.9.1 DMTIMER1MS\_TCLR Register (Offset = 38h) [reset = 0h]

This register controls optional features specific to the timer functionality

Return to Summary Table

## Table 14-19528. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_TIMER0      | 0480 0038h         |
| MCU_TIMER1      | 0481 0038h         |
| MCU_TIMER2      | 0482 0038h         |
| MCU_TIMER3      | 0483 0038h         |
| TIMER0          | 0240 0038h         |
| TIMER1          | 0241 0038h         |
| TIMER2          | 0242 0038h         |
| TIMER3          | 0243 0038h         |
| TIMER4          | 0244 0038h         |
| TIMER5          | 0245 0038h         |
| TIMER6          | 0246 0038h         |
| TIMER7          | 0247 0038h         |
| WKUP_TIMER0     | 2B10 0038h         |
| WKUP_TIMER1     | 2B11 0038h         |

## Figure 14-9650. DMTIMER1MS\_TCLR Name Register

| 31       | 30       | 29        | 28       | 27       | 26       | 25       | 24       |
|----------|----------|-----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE      | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21        | 20       | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE      | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h        | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13        | 12       | 11       | 10       | 9        | 8        |
| RESERVED | GPO_CFG  | CAPT_MODE | PT       | TRG      |          | TCM      | TCM      |
| NONE     | R/W      | R/W       | R/W      | R/W      |          | R/W      | R/W      |
| 0h       | 0h       | 0h        | 0h       | 0h       |          | 0h       | 0h       |
| 7        | 6        | 5         | 4        | 3        | 2        | 1        | 0        |
| SCPWM    | CE       | PRE       |          | PTV      |          | AR       | ST       |
| R/W      | R/W      | R/W       |          | R/W      |          | R/W      | R/W      |
| 0h       | 0h       | 0h        |          | 0h       |          | 0h       | 0h       |

## Table 14-19529. DMTIMER1MS\_TCLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                      |
|-------|----------|--------|---------|--------------------------------------------------|
| 31:15 | RESERVED | NONE   | 0h      | Reserved                                         |
| 14    | GPO_CFG  | R/W    | 0h      | This field drives directly the timer_gpocfg port |
|       |          |        |         | Reset Source: mod_g_rst_n                        |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19529. DMTIMER1MS\_TCLR Register Field Descriptions (continued)

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                  |
|-------|-----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 13    | CAPT_MODE | R/W    | 0h      | Capture mode select bit; First/second Reset Source: mod_g_rst_n 0 Capture first enabled capture event in TCAR1 1 Capture first enabled capture event in TCAR2                                |
| 12    | PT        | R/W    | 0h      | Pulse or Toggle select bit Reset Source: mod_g_rst_n 0 Pulse modulation 0 Toggle modulation                                                                                                  |
| 11:10 | TRG       | R/W    | 0h      | Trigger Output Mode Reset Source: mod_g_rst_n 0 No Trigger 1 Overflow Trigger 2 Overflow and match Trigger                                                                                   |
| 9:8   | TCM       | R/W    | 0h      | Transition Capture Mode Reset Source: mod_g_rst_n 0 No capture 1 Capture on rising edges of PI_EVNETCAPT 2 Capture on falling edges of PI_EVENTCAPT 3 Capture on both edges of PI_EVNENTCAPT |
| 7     | SCPWM     | R/W    | 0h      | Pulse Width Modulation output pin default value Reset Source: mod_g_rst_n                                                                                                                    |
| 6     | CE        | R/W    | 0h      | Compare Enable Reset Source: mod_g_rst_n 0 compare disabled 1 compare enabled                                                                                                                |
| 5     | PRE       | R/W    | 0h      | Prescaler Enable Reset Source: mod_g_rst_n 0 Prescaler disabeld 1 Prescaler Enabled                                                                                                          |
| 4:2   | PTV       | R/W    | 0h      | Trigger Output Mode. The timer counter is prescaled with the value: 2^PTV Reset Source: mod_g_rst_n                                                                                          |
| 1     | AR        | R/W    | 0h      | Auto-reload mode Reset Source: mod_g_rst_n 0 One shot mode overflow 1 Auto-reload mode overflow                                                                                              |
| 0     | ST        | R/W    | 0h      | Start/Stop timer control Reset Source: mod_g_rst_n 0 Stop the timer 1 Start the timer                                                                                                        |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.7.4.2.10 DMTIMER1MS\_TCRR Register

## 14.8.7.4.2.10.1 DMTIMER1MS\_TCRR Register (Offset = 3Ch) [reset = 0h]

This register holds the value of the internal counter

Return to Summary Table

## Table 14-19530. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_TIMER0      | 0480 003Ch         |
| MCU_TIMER1      | 0481 003Ch         |
| MCU_TIMER2      | 0482 003Ch         |
| MCU_TIMER3      | 0483 003Ch         |
| TIMER0          | 0240 003Ch         |
| TIMER1          | 0241 003Ch         |
| TIMER2          | 0242 003Ch         |
| TIMER3          | 0243 003Ch         |
| TIMER4          | 0244 003Ch         |
| TIMER5          | 0245 003Ch         |
| TIMER6          | 0246 003Ch         |
| TIMER7          | 0247 003Ch         |
| WKUP_TIMER0     | 2B10 003Ch         |
| WKUP_TIMER1     | 2B11 003Ch         |

## Figure 14-9651. DMTIMER1MS\_TCRR Name Register

| 31            | 30            | 29            | 28            | 27            | 26            | 25            | 24            |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|
| TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER |
| R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 23            | 22            | 21            | 20            | 19            | 18            | 17            | 16            |
| TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER |
| R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 15            | 14            | 13            | 12            | 11            | 10            | 9             | 8             |
| TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER |
| R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 7             | 6             | 5             | 4             | 3             | 2             | 1             | 0             |
| TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER | TIMER_COUNTER |
| R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |

## Table 14-19531. DMTIMER1MS\_TCRR Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description   |
|-------|---------------|--------|---------|---------------|
| 31:0  | TIMER_COUNTER | R/W    | 0h      | Timer Counter |

## 14.8.7.4.2.11 DMTIMER1MS\_TLDR Register

## 14.8.7.4.2.11.1 DMTIMER1MS\_TLDR Register (Offset = 40h) [reset = 0h]

This register holds the timer's load value

Return to Summary Table

## Table 14-19532. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_TIMER0      | 0480 0040h         |
| MCU_TIMER1      | 0481 0040h         |
| MCU_TIMER2      | 0482 0040h         |
| MCU_TIMER3      | 0483 0040h         |
| TIMER0          | 0240 0040h         |
| TIMER1          | 0241 0040h         |
| TIMER2          | 0242 0040h         |
| TIMER3          | 0243 0040h         |
| TIMER4          | 0244 0040h         |
| TIMER5          | 0245 0040h         |
| TIMER6          | 0246 0040h         |
| TIMER7          | 0247 0040h         |
| WKUP_TIMER0     | 2B10 0040h         |
| WKUP_TIMER1     | 2B11 0040h         |

## Figure 14-9652. DMTIMER1MS\_TLDR Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| LOAD_VALUE | LOAD_VALUE | LOAD_VALUE | LOAD_VALUE | LOAD_VALUE | LOAD_VALUE | LOAD_VALUE | LOAD_VALUE |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| LOAD_VALUE | LOAD_VALUE | LOAD_VALUE | LOAD_VALUE | LOAD_VALUE | LOAD_VALUE | LOAD_VALUE | LOAD_VALUE |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| LOAD_VALUE | LOAD_VALUE | LOAD_VALUE | LOAD_VALUE | LOAD_VALUE | LOAD_VALUE | LOAD_VALUE | LOAD_VALUE |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| LOAD_VALUE | LOAD_VALUE | LOAD_VALUE | LOAD_VALUE | LOAD_VALUE | LOAD_VALUE | LOAD_VALUE | LOAD_VALUE |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-19533. DMTIMER1MS\_TLDR Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description   |
|-------|------------|--------|---------|---------------|
| 31:0  | LOAD_VALUE | R/W    | 0h      | Timer Counter |

<!-- image -->

<!-- image -->

## 14.8.7.4.2.12 DMTIMER1MS\_TTGR Register

## 14.8.7.4.2.12.1 DMTIMER1MS\_TTGR Register (Offset = 44h) [reset = 0h]

This register triggers a counter reload of timer by writing any value in it

Return to Summary Table

## Table 14-19534. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_TIMER0      | 0480 0044h         |
| MCU_TIMER1      | 0481 0044h         |
| MCU_TIMER2      | 0482 0044h         |
| MCU_TIMER3      | 0483 0044h         |
| TIMER0          | 0240 0044h         |
| TIMER1          | 0241 0044h         |
| TIMER2          | 0242 0044h         |
| TIMER3          | 0243 0044h         |
| TIMER4          | 0244 0044h         |
| TIMER5          | 0245 0044h         |
| TIMER6          | 0246 0044h         |
| TIMER7          | 0247 0044h         |
| WKUP_TIMER0     | 2B10 0044h         |
| WKUP_TIMER1     | 2B11 0044h         |

## Figure 14-9653. DMTIMER1MS\_TTGR Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE | TTRG_VLAUE |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-19535. DMTIMER1MS\_TTGR Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                             |
|-------|------------|--------|---------|---------------------------------------------------------------------------------------------------------|
| 31:0  | TTRG_VLAUE | R/W    | 0h      | The value of the trigger register. During reads, it always return 0xFFFF_FFFF Reset Source: mod_g_rst_n |

## 14.8.7.4.2.13 DMTIMER1MS\_TWPS Register

## 14.8.7.4.2.13.1 DMTIMER1MS\_TWPS Register (Offset = 48h) [reset = 0h]

This register contains the write posting bits for all writ-able functional registers

Return to Summary Table

## Table 14-19536. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_TIMER0      | 0480 0048h         |
| MCU_TIMER1      | 0481 0048h         |
| MCU_TIMER2      | 0482 0048h         |
| MCU_TIMER3      | 0483 0048h         |
| TIMER0          | 0240 0048h         |
| TIMER1          | 0241 0048h         |
| TIMER2          | 0242 0048h         |
| TIMER3          | 0243 0048h         |
| TIMER4          | 0244 0048h         |
| TIMER5          | 0245 0048h         |
| TIMER6          | 0246 0048h         |
| TIMER7          | 0247 0048h         |
| WKUP_TIMER0     | 2B10 0048h         |
| WKUP_TIMER1     | 2B11 0048h         |

## Figure 14-9654. DMTIMER1MS\_TWPS Name Register

| 31           | 30          | 29          | 28           | 27           | 26           | 25           | 24           |
|--------------|-------------|-------------|--------------|--------------|--------------|--------------|--------------|
| RESERVED     | RESERVED    | RESERVED    | RESERVED     | RESERVED     | RESERVED     | RESERVED     | RESERVED     |
| NONE         | NONE        | NONE        | NONE         | NONE         | NONE         | NONE         | NONE         |
| 0h           | 0h          | 0h          | 0h           | 0h           | 0h           | 0h           | 0h           |
| 23           | 22          | 21          | 20           | 19           | 18           | 17           | 16           |
| RESERVED     | RESERVED    | RESERVED    | RESERVED     | RESERVED     | RESERVED     | RESERVED     | RESERVED     |
| NONE         | NONE        | NONE        | NONE         | NONE         | NONE         | NONE         | NONE         |
| 0h           | 0h          | 0h          | 0h           | 0h           | 0h           | 0h           | 0h           |
| 15           | 14          | 13          | 12           | 11           | 10           | 9            | 8            |
| RESERVED     | RESERVED    | RESERVED    | RESERVED     | RESERVED     | RESERVED     | W_PEND_TOW R | W_PEND_TOC R |
| NONE         | NONE        | NONE        | NONE         | NONE         | NONE         | R            | R            |
| 0h           | 0h          | 0h          | 0h           | 0h           | 0h           | 0h           | 0h           |
| 7            | 6           | 5           | 4            | 3            | 2            | 1            | 0            |
| W_PEND_TCV R | W_PEND_TNIR | W_PEND_TPIR | W_PEND_TMA R | W_PEND_TTG R | W_PEND_TLD R | W_PEND_TCR R | W_PEND_TCL R |
| R            | R           | R           | R            | R            | R            | R            | R            |
| 0h           | 0h          | 0h          | 0h           | 0h           | 0h           | 0h           | 0h           |

## Table 14-19537. DMTIMER1MS\_TWPS Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                     |
|-------|-------------|--------|---------|---------------------------------|
| 31:10 | RESERVED    | NONE   | 0h      | Reserved                        |
| 9     | W_PEND_TOWR | R      | 0h      | Write pending for register TOWR |
|       |             |        |         | Reset Source: mod_g_rst_n       |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19537. DMTIMER1MS\_TWPS Register Field Descriptions (continued)

|   Bit | Field       | Type   | Reset   | Description                                               |
|-------|-------------|--------|---------|-----------------------------------------------------------|
|     8 | W_PEND_TOCR | R      | 0h      | Write pending for register TOCR Reset Source: mod_g_rst_n |
|     7 | W_PEND_TCVR | R      | 0h      | Write pending for register TCVR Reset Source: mod_g_rst_n |
|     6 | W_PEND_TNIR | R      | 0h      | Write pending for register TNIR Reset Source: mod_g_rst_n |
|     5 | W_PEND_TPIR | R      | 0h      | Write pending for register TPIR Reset Source: mod_g_rst_n |
|     4 | W_PEND_TMAR | R      | 0h      | Write pending for register TMAR Reset Source: mod_g_rst_n |
|     3 | W_PEND_TTGR | R      | 0h      | Write pending for register TTGR Reset Source: mod_g_rst_n |
|     2 | W_PEND_TLDR | R      | 0h      | Write pending for register TLDR Reset Source: mod_g_rst_n |
|     1 | W_PEND_TCRR | R      | 0h      | Write pending for register TCRR Reset Source: mod_g_rst_n |
|     0 | W_PEND_TCLR | R      | 0h      | Write pending for register TCLR Reset Source: mod_g_rst_n |

## 14.8.7.4.2.14 DMTIMER1MS\_TMAR Register

## 14.8.7.4.2.14.1 DMTIMER1MS\_TMAR Register (Offset = 4Ch) [reset = 0h]

This register holds the match value to be compared with the counter's value

Return to Summary Table

## Table 14-19538. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_TIMER0      | 0480 004Ch         |
| MCU_TIMER1      | 0481 004Ch         |
| MCU_TIMER2      | 0482 004Ch         |
| MCU_TIMER3      | 0483 004Ch         |
| TIMER0          | 0240 004Ch         |
| TIMER1          | 0241 004Ch         |
| TIMER2          | 0242 004Ch         |
| TIMER3          | 0243 004Ch         |
| TIMER4          | 0244 004Ch         |
| TIMER5          | 0245 004Ch         |
| TIMER6          | 0246 004Ch         |
| TIMER7          | 0247 004Ch         |
| WKUP_TIMER0     | 2B10 004Ch         |
| WKUP_TIMER1     | 2B11 004Ch         |

## Figure 14-9655. DMTIMER1MS\_TMAR Name Register

| 31            | 30            | 29            | 28            | 27            | 26            | 25            | 24            |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|
| COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE |
| R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 23            | 22            | 21            | 20            | 19            | 18            | 17            | 16            |
| COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE |
| R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 15            | 14            | 13            | 12            | 11            | 10            | 9             | 8             |
| COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE |
| R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 7             | 6             | 5             | 4             | 3             | 2             | 1             | 0             |
| COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE | COMPARE_VLAUE |
| R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |

## Table 14-19539. DMTIMER1MS\_TMAR Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                     |
|-------|---------------|--------|---------|---------------------------------|
| 31:0  | COMPARE_VLAUE | R/W    | 0h      | The value of the match register |

<!-- image -->

<!-- image -->

## 14.8.7.4.2.15 DMTIMER1MS\_TCAR1 Register

## 14.8.7.4.2.15.1 DMTIMER1MS\_TCAR1 Register (Offset = 50h) [reset = 0h]

This register holds the value of the first counter register capture

Return to Summary Table

## Table 14-19540. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_TIMER0      | 0480 0050h         |
| MCU_TIMER1      | 0481 0050h         |
| MCU_TIMER2      | 0482 0050h         |
| MCU_TIMER3      | 0483 0050h         |
| TIMER0          | 0240 0050h         |
| TIMER1          | 0241 0050h         |
| TIMER2          | 0242 0050h         |
| TIMER3          | 0243 0050h         |
| TIMER4          | 0244 0050h         |
| TIMER5          | 0245 0050h         |
| TIMER6          | 0246 0050h         |
| TIMER7          | 0247 0050h         |
| WKUP_TIMER0     | 2B10 0050h         |
| WKUP_TIMER1     | 2B11 0050h         |

## Figure 14-9656. DMTIMER1MS\_TCAR1 Name Register

| 31             | 30             | 29             | 28             | 27             | 26             | 25             | 24             |
|----------------|----------------|----------------|----------------|----------------|----------------|----------------|----------------|
| CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 |
| R              | R              | R              | R              | R              | R              | R              | R              |
| 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             |
| 23             | 22             | 21             | 20             | 19             | 18             | 17             | 16             |
| CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 |
| R              | R              | R              | R              | R              | R              | R              | R              |
| 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             |
| 15             | 14             | 13             | 12             | 11             | 10             | 9              | 8              |
| CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 |
| R              | R              | R              | R              | R              | R              | R              | R              |
| 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             |
| 7              | 6              | 5              | 4              | 3              | 2              | 1              | 0              |
| CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 | CAPTURE_VALUE1 |
| R              | R              | R              | R              | R              | R              | R              | R              |
| 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             |

## Table 14-19541. DMTIMER1MS\_TCAR1 Register Field Descriptions

| Bit   | Field          | Type   | Reset   | Description                                  |
|-------|----------------|--------|---------|----------------------------------------------|
| 31:0  | CAPTURE_VALUE1 | R      | 0h      | The value of first captured counter register |

## 14.8.7.4.2.16 DMTIMER1MS\_TSICR Register

## 14.8.7.4.2.16.1 DMTIMER1MS\_TSICR Register (Offset = 54h) [reset = 0h]

Timer Synchronous Interface Control Register

Return to Summary Table

## Table 14-19542. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_TIMER0      | 0480 0054h         |
| MCU_TIMER1      | 0481 0054h         |
| MCU_TIMER2      | 0482 0054h         |
| MCU_TIMER3      | 0483 0054h         |
| TIMER0          | 0240 0054h         |
| TIMER1          | 0241 0054h         |
| TIMER2          | 0242 0054h         |
| TIMER3          | 0243 0054h         |
| TIMER4          | 0244 0054h         |
| TIMER5          | 0245 0054h         |
| TIMER6          | 0246 0054h         |
| TIMER7          | 0247 0054h         |
| WKUP_TIMER0     | 2B10 0054h         |
| WKUP_TIMER1     | 2B11 0054h         |

## Figure 14-9657. DMTIMER1MS\_TSICR Name Register

| 31       | 30       | 29       | 28               | 27        | 26       | 25       | 24       |
|----------|----------|----------|------------------|-----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED         | RESERVED  | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE             | NONE      | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h               | 0h        | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20               | 19        | 18       | 17       | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED         | RESERVED  | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE             | NONE      | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h               | 0h        | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12               | 11        | 10       | 9        | 8        |
| RESERVED | RESERVED | RESERVED | RESERVED         | RESERVED  | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE             | NONE      | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h               | 0h        | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4                | 3         | 2        | 1        | 0        |
|          | RESERVED |          | READ_AFTER_ IDLE | READ_MODE | POSTED   | SFT      | RESERVED |
|          | NONE     |          | W                | W         | R/W      | R/W      | NONE     |
|          | 0h       |          | 0h               | 0h        | X        | 0h       | 0h       |

## Table 14-19543. DMTIMER1MS\_TSICR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:5  | RESERVED | NONE   | 0h      | Reserved      |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19543. DMTIMER1MS\_TSICR Register Field Descriptions (continued)

|   Bit | Field           | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                              |
|-------|-----------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     4 | READ_AFTER_IDLE | W      | 0h      | Select if the synchronization mechanism used for first TCRR read operation after IDLE state is active Reset Source: mod_g_rst_n 0 The synchronization mechanism is enabled 1 The synchronization mechanism is disabled                                                                                                                   |
|     3 | READ_MODE       | W      | 0h      | Select posted/non-posted mode for read operation. This bit is not used when configured in posted mode Reset Source: mod_g_rst_n 0 When the module is configurated in non- posted mode the read operation is executed as posted read 1 When the module is configured in non-posted mode the read operation is executed as read non-posted |
|     2 | POSTED          | R/W    | X       | Reset value of POSTED depends on hardware integration module at design time. Software must read POSTED field to get the hardwar module configuration Reset Source: mod_g_rst_n 0 Posted mode inactive: will delay the command accept output signal 1 Posted mode active                                                                  |
|     1 | SFT             | R/W    | 0h      | This bit reset all the functional part of teh module Reset Source: mod_g_rst_n 0 Software reset is disabled 1 Software reset is enabled                                                                                                                                                                                                  |
|     0 | RESERVED        | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                 |

## 14.8.7.4.2.17 DMTIMER1MS\_TCAR2 Register

## 14.8.7.4.2.17.1 DMTIMER1MS\_TCAR2 Register (Offset = 58h) [reset = 0h]

This register holds the value of the second counter register capture

Return to Summary Table

## Table 14-19544. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_TIMER0      | 0480 0058h         |
| MCU_TIMER1      | 0481 0058h         |
| MCU_TIMER2      | 0482 0058h         |
| MCU_TIMER3      | 0483 0058h         |
| TIMER0          | 0240 0058h         |
| TIMER1          | 0241 0058h         |
| TIMER2          | 0242 0058h         |
| TIMER3          | 0243 0058h         |
| TIMER4          | 0244 0058h         |
| TIMER5          | 0245 0058h         |
| TIMER6          | 0246 0058h         |
| TIMER7          | 0247 0058h         |
| WKUP_TIMER0     | 2B10 0058h         |
| WKUP_TIMER1     | 2B11 0058h         |

## Figure 14-9658. DMTIMER1MS\_TCAR2 Name Register

| 31             | 30             | 29             | 28             | 27             | 26             | 25             | 24             |
|----------------|----------------|----------------|----------------|----------------|----------------|----------------|----------------|
| CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 |
| R              | R              | R              | R              | R              | R              | R              | R              |
| 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             |
| 23             | 22             | 21             | 20             | 19             | 18             | 17             | 16             |
| CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 |
| R              | R              | R              | R              | R              | R              | R              | R              |
| 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             |
| 15             | 14             | 13             | 12             | 11             | 10             | 9              | 8              |
| CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 |
| R              | R              | R              | R              | R              | R              | R              | R              |
| 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             |
| 7              | 6              | 5              | 4              | 3              | 2              | 1              | 0              |
| CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 | CAPTURE_VALUE2 |
| R              | R              | R              | R              | R              | R              | R              | R              |
| 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             |

## Table 14-19545. DMTIMER1MS\_TCAR2 Register Field Descriptions

| Bit   | Field          | Type   | Reset   | Description                                   |
|-------|----------------|--------|---------|-----------------------------------------------|
| 31:0  | CAPTURE_VALUE2 | R      | 0h      | The value of second captured counter register |

<!-- image -->

<!-- image -->

## 14.8.7.4.2.18 DMTIMER1MS\_TPIR Register

## 14.8.7.4.2.18.1 DMTIMER1MS\_TPIR Register (Offset = 5Ch) [reset = 0h]

This register is used for 1ms tick generation. The TPIR register holds the value of the positive increment. The value of this register is added with the value of the TCVR to define whether next value loaded in TCRR will be the sub-period value or the over-period value

Return to Summary Table

Table 14-19546. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_TIMER0      | 0480 005Ch         |
| MCU_TIMER1      | 0481 005Ch         |
| MCU_TIMER2      | 0482 005Ch         |
| MCU_TIMER3      | 0483 005Ch         |
| TIMER0          | 0240 005Ch         |
| TIMER1          | 0241 005Ch         |
| TIMER2          | 0242 005Ch         |
| TIMER3          | 0243 005Ch         |
| TIMER4          | 0244 005Ch         |
| TIMER5          | 0245 005Ch         |
| TIMER6          | 0246 005Ch         |
| TIMER7          | 0247 005Ch         |
| WKUP_TIMER0     | 2B10 005Ch         |
| WKUP_TIMER1     | 2B11 005Ch         |

## Figure 14-9659. DMTIMER1MS\_TPIR Name Register

| 31                 | 30                 | 29                 | 28                 | 27                 | 26                 | 25                 | 24                 |
|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|
| POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE |
| R/W                | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                |
| 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 |
| 23                 | 22                 | 21                 | 20                 | 19                 | 18                 | 17                 | 16                 |
| POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE |
| R/W                | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                |
| 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 |
| 15                 | 14                 | 13                 | 12                 | 11                 | 10                 | 9                  | 8                  |
| POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE |
| R/W                | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                |
| 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 |
| 7                  | 6                  | 5                  | 4                  | 3                  | 2                  | 1                  | 0                  |
| POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE | POSITIVE_INC_VALUE |
| R/W                | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                |
| 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 |

## Table 14-19547. DMTIMER1MS\_TPIR Register Field Descriptions

| Bit   | Field              | Type   | Reset   | Description                         |
|-------|--------------------|--------|---------|-------------------------------------|
| 31:0  | POSITIVE_INC_VALUE | R/W    | 0h      | The value of the positive increment |

## 14.8.7.4.2.19 DMTIMER1MS\_TNIR Register

## 14.8.7.4.2.19.1 DMTIMER1MS\_TNIR Register (Offset = 60h) [reset = 0h]

This register is used for 1ms tick generation. The TNIR register holds the value of the negative increment. The value of this register is added with the value of the TCVR to define whether next value loaded in TCRR will be the sub-period value or the over-period value

## Return to Summary Table

Table 14-19548. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_TIMER0      | 0480 0060h         |
| MCU_TIMER1      | 0481 0060h         |
| MCU_TIMER2      | 0482 0060h         |
| MCU_TIMER3      | 0483 0060h         |
| TIMER0          | 0240 0060h         |
| TIMER1          | 0241 0060h         |
| TIMER2          | 0242 0060h         |
| TIMER3          | 0243 0060h         |
| TIMER4          | 0244 0060h         |
| TIMER5          | 0245 0060h         |
| TIMER6          | 0246 0060h         |
| TIMER7          | 0247 0060h         |
| WKUP_TIMER0     | 2B10 0060h         |
| WKUP_TIMER1     | 2B11 0060h         |

Figure 14-9660. DMTIMER1MS\_TNIR Name Register

| 31                 | 30                 | 29                 | 28                 | 27                 | 26                 | 25                 | 24                 |
|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|
| NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE |
| R/W                | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                |
| 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 |
| 23                 | 22                 | 21                 | 20                 | 19                 | 18                 | 17                 | 16                 |
| NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE |
| R/W                | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                |
| 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 |
| 15                 | 14                 | 13                 | 12                 | 11                 | 10                 | 9                  | 8                  |
| NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE |
| R/W                | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                |
| 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 |
| 7                  | 6                  | 5                  | 4                  | 3                  | 2                  | 1                  | 0                  |
| NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE | NEGATIVE_INC_VALUE |
| R/W                | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                |
| 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 |

## Table 14-19549. DMTIMER1MS\_TNIR Register Field Descriptions

| Bit   | Field              | Type   | Reset   | Description                         |
|-------|--------------------|--------|---------|-------------------------------------|
| 31:0  | NEGATIVE_INC_VALUE | R/W    | 0h      | The value of the negative increment |

<!-- image -->

<!-- image -->

## 14.8.7.4.2.20 DMTIMER1MS\_TCVR Register

## 14.8.7.4.2.20.1 DMTIMER1MS\_TCVR Register (Offset = 64h) [reset = 0h]

This register is used for 1ms tick generation. The TCVR register defines whether next value loaded in TCRR will be the sub-period value or the over-period value

Return to Summary Table

Table 14-19550. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_TIMER0      | 0480 0064h         |
| MCU_TIMER1      | 0481 0064h         |
| MCU_TIMER2      | 0482 0064h         |
| MCU_TIMER3      | 0483 0064h         |
| TIMER0          | 0240 0064h         |
| TIMER1          | 0241 0064h         |
| TIMER2          | 0242 0064h         |
| TIMER3          | 0243 0064h         |
| TIMER4          | 0244 0064h         |
| TIMER5          | 0245 0064h         |
| TIMER6          | 0246 0064h         |
| TIMER7          | 0247 0064h         |
| WKUP_TIMER0     | 2B10 0064h         |
| WKUP_TIMER1     | 2B11 0064h         |

## Figure 14-9661. DMTIMER1MS\_TCVR Name Register

| 31            | 30            | 29            | 28            | 27            | 26            | 25            | 24            |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|
| COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE |
| R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 23            | 22            | 21            | 20            | 19            | 18            | 17            | 16            |
| COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE |
| R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 15            | 14            | 13            | 12            | 11            | 10            | 9             | 8             |
| COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE |
| R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 7             | 6             | 5             | 4             | 3             | 2             | 1             | 0             |
| COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE | COUNTER_VALUE |
| R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |

## Table 14-19551. DMTIMER1MS\_TCVR Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:0  | COUNTER_VALUE | R/W    | 0h      | The value of CVR counter Reset Source: mod_g_rst_n |

## 14.8.7.4.2.21 DMTIMER1MS\_TOCR Register

## 14.8.7.4.2.21.1 DMTIMER1MS\_TOCR Register (Offset = 68h) [reset = 0h]

This register is used to mask the tick interrupt for a selected number of ticks

Return to Summary Table

## Table 14-19552. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_TIMER0      | 0480 0068h         |
| MCU_TIMER1      | 0481 0068h         |
| MCU_TIMER2      | 0482 0068h         |
| MCU_TIMER3      | 0483 0068h         |
| TIMER0          | 0240 0068h         |
| TIMER1          | 0241 0068h         |
| TIMER2          | 0242 0068h         |
| TIMER3          | 0243 0068h         |
| TIMER4          | 0244 0068h         |
| TIMER5          | 0245 0068h         |
| TIMER6          | 0246 0068h         |
| TIMER7          | 0247 0068h         |
| WKUP_TIMER0     | 2B10 0068h         |
| WKUP_TIMER1     | 2B11 0068h         |

## Figure 14-9662. DMTIMER1MS\_TOCR Name Register

| 31                | 30                | 29                | 28                | 27                | 26                | 25                | 24                |
|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|
| RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED          |
| NONE              | NONE              | NONE              | NONE              | NONE              | NONE              | NONE              | NONE              |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 23                | 22                | 21                | 20                | 19                | 18                | 17                | 16                |
| OVF_COUNTER_VALUE | OVF_COUNTER_VALUE | OVF_COUNTER_VALUE | OVF_COUNTER_VALUE | OVF_COUNTER_VALUE | OVF_COUNTER_VALUE | OVF_COUNTER_VALUE | OVF_COUNTER_VALUE |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 15                | 14                | 13                | 12                | 11                | 10                | 9                 | 8                 |
| OVF_COUNTER_VALUE | OVF_COUNTER_VALUE | OVF_COUNTER_VALUE | OVF_COUNTER_VALUE | OVF_COUNTER_VALUE | OVF_COUNTER_VALUE | OVF_COUNTER_VALUE | OVF_COUNTER_VALUE |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 7                 | 6                 | 5                 | 4                 | 3                 | 2                 | 1                 | 0                 |
| OVF_COUNTER_VALUE | OVF_COUNTER_VALUE | OVF_COUNTER_VALUE | OVF_COUNTER_VALUE | OVF_COUNTER_VALUE | OVF_COUNTER_VALUE | OVF_COUNTER_VALUE | OVF_COUNTER_VALUE |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |

## Table 14-19553. DMTIMER1MS\_TOCR Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                   |
|-------|-------------------|--------|---------|-------------------------------|
| 31:24 | RESERVED          | NONE   | 0h      | Reserved                      |
| 23:0  | OVF_COUNTER_VALUE | R/W    | 0h      | The number of overflow events |
|       |                   |        |         | Reset Source: mod_g_rst_n     |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.7.4.2.22 DMTIMER1MS\_TOWR Register

## 14.8.7.4.2.22.1 DMTIMER1MS\_TOWR Register (Offset = 6Ch) [reset = 0h]

This register holds the number of masked overflow interrupts

Return to Summary Table

## Table 14-19554. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_TIMER0      | 0480 006Ch         |
| MCU_TIMER1      | 0481 006Ch         |
| MCU_TIMER2      | 0482 006Ch         |
| MCU_TIMER3      | 0483 006Ch         |
| TIMER0          | 0240 006Ch         |
| TIMER1          | 0241 006Ch         |
| TIMER2          | 0242 006Ch         |
| TIMER3          | 0243 006Ch         |
| TIMER4          | 0244 006Ch         |
| TIMER5          | 0245 006Ch         |
| TIMER6          | 0246 006Ch         |
| TIMER7          | 0247 006Ch         |
| WKUP_TIMER0     | 2B10 006Ch         |
| WKUP_TIMER1     | 2B11 006Ch         |

## Figure 14-9663. DMTIMER1MS\_TOWR Name Register

| 31                 | 30                 | 29                 | 28                 | 27                 | 26                 | 25                 | 24                 |
|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|--------------------|
| RESERVED           | RESERVED           | RESERVED           | RESERVED           | RESERVED           | RESERVED           | RESERVED           | RESERVED           |
| NONE               | NONE               | NONE               | NONE               | NONE               | NONE               | NONE               | NONE               |
| 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 |
| 23                 | 22                 | 21                 | 20                 | 19                 | 18                 | 17                 | 16                 |
| OVF_WRAPPING_VALUE | OVF_WRAPPING_VALUE | OVF_WRAPPING_VALUE | OVF_WRAPPING_VALUE | OVF_WRAPPING_VALUE | OVF_WRAPPING_VALUE | OVF_WRAPPING_VALUE | OVF_WRAPPING_VALUE |
| R/W                | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                |
| 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 |
| 15                 | 14                 | 13                 | 12                 | 11                 | 10                 | 9                  | 8                  |
| OVF_WRAPPING_VALUE | OVF_WRAPPING_VALUE | OVF_WRAPPING_VALUE | OVF_WRAPPING_VALUE | OVF_WRAPPING_VALUE | OVF_WRAPPING_VALUE | OVF_WRAPPING_VALUE | OVF_WRAPPING_VALUE |
| R/W                | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                |
| 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 |
| 7                  | 6                  | 5                  | 4                  | 3                  | 2                  | 1                  | 0                  |
| OVF_WRAPPING_VALUE | OVF_WRAPPING_VALUE | OVF_WRAPPING_VALUE | OVF_WRAPPING_VALUE | OVF_WRAPPING_VALUE | OVF_WRAPPING_VALUE | OVF_WRAPPING_VALUE | OVF_WRAPPING_VALUE |
| R/W                | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                | R/W                |
| 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 | 0h                 |

## Table 14-19555. DMTIMER1MS\_TOWR Register Field Descriptions

| Bit   | Field              | Type   | Reset   | Description                     |
|-------|--------------------|--------|---------|---------------------------------|
| 31:24 | RESERVED           | NONE   | 0h      | Reserved                        |
| 23:0  | OVF_WRAPPING_VALUE | R/W    | 0h      | The number of masked interrupts |
|       |                    |        |         | Reset Source: mod_g_rst_n       |