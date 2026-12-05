<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.6.1.2.481 ICSSM\_ECC\_AGGR\_AGGR\_STATUS\_CLR Register

## 14.3.6.1.2.481.1 ICSSM\_ECC\_AGGR\_AGGR\_STATUS\_CLR Register (Offset = 20Ch) [reset = 0h]

AGGR interrupt status clear Register

Return to Summary Table

## Table 14-10152. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| ICSSM0          | 3F00 C20Ch         |

## Figure 14-5026. ICSSM\_ECC\_AGGR\_AGGR\_STATUS\_CLR Name Register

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

## Table 14-10153. ICSSM\_ECC\_AGGR\_AGGR\_STATUS\_CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                     |
|-------|----------|--------|---------|-------------------------------------------------|
| 31:4  | RESERVED | NONE   | 0h      | Reserved                                        |
| 3:2   | TIMEOUT  | R/WD   | 0h      | interrupt status clear for svbus timeout errors |
| 1:0   | PARITY   | R/WD   | 0h      | interrupt status clear for parity errors        |

## 14.3.7 GPU Registers

14.3.7.1 Graphics Processing Unit (GPU)

14.3.7.1.1 GPU Registers Description

A description of the GPU registers can be found at GPU Registers Description

14.3.7.2 gpu\_rs\_bw\_limiter

gpu\_rs\_bw\_limiter 14.3.7.2.1 gpu\_rs\_bw\_limiter Summaries

## gpu\_rs\_bw\_limiter Summaries

Table 14-10154. GPU\_RS\_BW\_LIMITER\_REGS Registers, Base Address=3040 1000h, Length=4096

| Offset   |   Length | Register Name                                  | GPU_RS_BW_LIMITER2 Physical Address   |
|----------|----------|------------------------------------------------|---------------------------------------|
| 0h       |       32 | GPU_RS_BW_LIMITER_REGS_PID                     | 3040 1000h                            |
| 4h       |       32 | GPU_RS_BW_LIMITER_REGS_CTRL                    | 3040 1004h                            |
| 100h     |       32 | GPU_RS_BW_LIMITER_REGS_RD_BW_CIR               | 3040 1100h                            |
| 104h     |       32 | GPU_RS_BW_LIMITER_REGS_RD_BW_PIR               | 3040 1104h                            |
| 108h     |       32 | GPU_RS_BW_LIMITER_REGS_RD_BW_BURST_OFFSE T     | 3040 1108h                            |
| 10Ch     |       32 | GPU_RS_BW_LIMITER_REGS_RD_BW_INFO              | 3040 110Ch                            |
| 120h     |       32 | GPU_RS_BW_LIMITER_REGS_RD_BW_STATS             | 3040 1120h                            |
| 124h     |       32 | GPU_RS_BW_LIMITER_REGS_RD_BW_STATS_THRSHL D    | 3040 1124h                            |
| 128h     |       32 | GPU_RS_BW_LIMITER_REGS_RD_BW_WINDOWS_CNT       | 3040 1128h                            |
| 12Ch     |       32 | GPU_RS_BW_LIMITER_REGS_RD_BW_STATS_CIR         | 3040 112Ch                            |
| 130h     |       32 | GPU_RS_BW_LIMITER_REGS_RD_BW_STATS_PIR         | 3040 1130h                            |
| 134h     |       32 | GPU_RS_BW_LIMITER_REGS_RD_BW_THRSHLD_CNT       | 3040 1134h                            |
| 138h     |       32 | GPU_RS_BW_LIMITER_REGS_RD_BYTES_MAX            | 3040 1138h                            |
| 300h     |       32 | GPU_RS_BW_LIMITER_REGS_RD_TXN                  | 3040 1300h                            |
| 30Ch     |       32 | GPU_RS_BW_LIMITER_REGS_RD_TXN_INFO             | 3040 130Ch                            |
| 320h     |       32 | GPU_RS_BW_LIMITER_REGS_RD_TXN_STATS            | 3040 1320h                            |
| 324h     |       32 | GPU_RS_BW_LIMITER_REGS_RD_TXN_STATS_THRSH LD   | 3040 1324h                            |
| 328h     |       32 | GPU_RS_BW_LIMITER_REGS_RD_TXN_WINDOWS_CN T     | 3040 1328h                            |
| 32Ch     |       32 | GPU_RS_BW_LIMITER_REGS_RD_TXN_LIMIT_CNT        | 3040 132Ch                            |
| 330h     |       32 | GPU_RS_BW_LIMITER_REGS_RD_TXN_THRESHOLD_ CNT   | 3040 1330h                            |
| 334h     |       32 | GPU_RS_BW_LIMITER_REGS_RD_TXN_LIMIT_TOTAL      | 3040 1334h                            |
| 338h     |       32 | GPU_RS_BW_LIMITER_REGS_RD_TXN_THRESHOLD_ TOTAL | 3040 1338h                            |
| 33Ch     |       32 | GPU_RS_BW_LIMITER_REGS_RD_TXN_MAX              | 3040 133Ch                            |

14.3.7.2.2 gpu\_rs\_bw\_limiter Registers

gpu\_rs\_bw\_limiter Registers www.ti.com

<!-- image -->

<!-- image -->

14.3.7.2.2.1 GPU\_RS\_BW\_LIMITER\_REGS\_PID Register

## 14.3.7.2.2.1.1 GPU\_RS\_BW\_LIMITER\_REGS\_PID Register (Offset = 0h) [reset = 66602900h]

This is the standard TI peripheral ID register that exists at address 0 in the peripheral space

Return to Summary Table

Table 14-10155. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 1000h         |

## Figure 14-5027. GPU\_RS\_BW\_LIMITER\_REGS\_PID Name Register

| 31      | 30      | 29        | 28        | 27        | 26        | 25        | 24        |
|---------|---------|-----------|-----------|-----------|-----------|-----------|-----------|
| SCHEME  | SCHEME  | BU        | BU        | FUNC      | FUNC      | FUNC      | FUNC      |
| R       | R       | R         | R         | R         | R         | R         | R         |
| 1h      | 1h      | 2h        | 2h        | 660h      | 660h      | 660h      | 660h      |
| 23      | 22      | 21        | 20        | 19        | 18        | 17        | 16        |
| FUNC    | FUNC    | FUNC      | FUNC      | FUNC      | FUNC      | FUNC      | FUNC      |
| R       | R       | R         | R         | R         | R         | R         | R         |
| 660h    | 660h    | 660h      | 660h      | 660h      | 660h      | 660h      | 660h      |
| 15      | 14      | 13        | 12        | 11        | 10        | 9         | 8         |
| RTL_VER | RTL_VER | RTL_VER   | RTL_VER   | RTL_VER   | MAJOR_REV | MAJOR_REV | MAJOR_REV |
| R       | R       | R         | R         | R         | R         | R         | R         |
| 5h      | 5h      | 5h        | 5h        | 5h        | 1h        | 1h        | 1h        |
| 7       | 6       | 5         | 4         | 3         | 2         | 1         | 0         |
| CUSTOM  | CUSTOM  | MINOR_REV | MINOR_REV | MINOR_REV | MINOR_REV | MINOR_REV | MINOR_REV |
| R       | R       | R         | R         | R         | R         | R         | R         |
| 0h      | 0h      | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-10156. GPU\_RS\_BW\_LIMITER\_REGS\_PID Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                             |
|-------|-----------|--------|---------|---------------------------------------------------------|
| 31:30 | SCHEME    | R      | 1h      | PID scheme Reset Source: rst_mod_g_rst_n                |
| 29:28 | BU        | R      | 2h      | PID bu identifier Reset Source: rst_mod_g_rst_n         |
| 27:16 | FUNC      | R      | 660h    | PID function identifier Reset Source: rst_mod_g_rst_n   |
| 15:11 | RTL_VER   | R      | 5h      | PID RTL version number Reset Source: rst_mod_g_rst_n    |
| 10:8  | MAJOR_REV | R      | 1h      | PID Major revision number Reset Source: rst_mod_g_rst_n |
| 7:6   | CUSTOM    | R      | 0h      | PID custom Reset Source: rst_mod_g_rst_n                |
| 5:0   | MINOR_REV | R      | 0h      | PID Minor revision number Reset Source: rst_mod_g_rst_n |

## 14.3.7.2.2.2 GPU\_RS\_BW\_LIMITER\_REGS\_CTRL Register

## 14.3.7.2.2.2.1 GPU\_RS\_BW\_LIMITER\_REGS\_CTRL Register (Offset = 4h) [reset = 0h]

This register controls the overall behavior of the rate limiter module

Return to Summary Table

Table 14-10157. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 1004h         |

## Figure 14-5028. GPU\_RS\_BW\_LIMITER\_REGS\_CTRL Name Register

| 31       | 30       | 29       | 28                | 27             | 26             | 25            | 24            |
|----------|----------|----------|-------------------|----------------|----------------|---------------|---------------|
| RESERVED | RESERVED | RESERVED | RESERVED          | RESERVED       | RESERVED       | RESERVED      | RESERVED      |
| NONE     | NONE     | NONE     | NONE              | NONE           | NONE           | NONE          | NONE          |
| 0h       | 0h       | 0h       | 0h                | 0h             | 0h             | 0h            | 0h            |
| 23       | 22       | 21       | 20                | 19             | 18             | 17            | 16            |
| RESERVED | RESERVED | RESERVED | RESERVED          | RESERVED       | RESERVED       | RESERVED      | RESERVED      |
| NONE     | NONE     | NONE     | NONE              | NONE           | NONE           | NONE          | NONE          |
| 0h       | 0h       | 0h       | 0h                | 0h             | 0h             | 0h            | 0h            |
| 15       | 14       | 13       | 12                | 11             | 10             | 9             | 8             |
| RESERVED | RESERVED | RESERVED | RESERVED          | RESERVED       | RESERVED       | RESERVED      | RESERVED      |
| NONE     | NONE     | NONE     | NONE              | NONE           | NONE           | NONE          | NONE          |
| 0h       | 0h       | 0h       | 0h                | 0h             | 0h             | 0h            | 0h            |
| 7        | 6        | 5        | 4                 | 3              | 2              | 1             | 0             |
|          | RESERVED |          | REGION_FILTE R_EN | WR_TXN_ENA BLE | RD_TXN_ENA BLE | WR_BW_ENAB LE | RD_BW_ENAB LE |
|          | NONE     |          | R/W               | R/W            | R/W            | R/W           | R/W           |
|          | 0h       |          | 0h                | 0h             | 0h             | 0h            | 0h            |

## Table 14-10158. GPU\_RS\_BW\_LIMITER\_REGS\_CTRL Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                                                                                                                         |
|-------|------------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:5  | RESERVED         | NONE   | 0h      | Reserved                                                                                                                                            |
| 4     | REGION_FILTER_EN | R/W    | 0h      | Enable the region filter, which will only apply the bandwith and transaction limits to the configured address regions Reset Source: rst_mod_g_rst_n |
| 3     | WR_TXN_ENABLE    | R/W    | 0h      | Enable limiting maximum outstanding write transactions Reset Source: rst_mod_g_rst_n                                                                |
| 2     | RD_TXN_ENABLE    | R/W    | 0h      | Enable limiting maximum outstanding read transactions Reset Source: rst_mod_g_rst_n                                                                 |
| 1     | WR_BW_ENABLE     | R/W    | 0h      | Enable write bandwidth limiting Reset Source: rst_mod_g_rst_n                                                                                       |
| 0     | RD_BW_ENABLE     | R/W    | 0h      | Enable read bandwidth limiting Reset Source: rst_mod_g_rst_n                                                                                        |

<!-- image -->

<!-- image -->

14.3.7.2.2.3 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_CIR Register

## 14.3.7.2.2.3.1 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_CIR Register (Offset = 100h) [reset = 0h]

Read Bandwidth Committed Information Rate

Return to Summary Table

Table 14-10159. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 1100h         |

## Figure 14-5029. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_CIR Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| CIR  | CIR  | CIR  | CIR  | CIR  | CIR  | CIR  | CIR  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| CIR  | CIR  | CIR  | CIR  | CIR  | CIR  | CIR  | CIR  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| CIR  | CIR  | CIR  | CIR  | CIR  | CIR  | CIR  | CIR  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| CIR  | CIR  | CIR  | CIR  | CIR  | CIR  | CIR  | CIR  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10160. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_CIR Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                |
|-------|---------|--------|---------|----------------------------|
| 31:0  | CIR     | R/W    | 0h      | Committed Information Rate |

## 14.3.7.2.2.4 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_PIR Register

## 14.3.7.2.2.4.1 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_PIR Register (Offset = 104h) [reset = 0h]

Read Bandwidth Peak Information Rate

Return to Summary Table

Table 14-10161. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 1104h         |

## Figure 14-5030. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_PIR Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| PIR  | PIR  | PIR  | PIR  | PIR  | PIR  | PIR  | PIR  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| PIR  | PIR  | PIR  | PIR  | PIR  | PIR  | PIR  | PIR  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| PIR  | PIR  | PIR  | PIR  | PIR  | PIR  | PIR  | PIR  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| PIR  | PIR  | PIR  | PIR  | PIR  | PIR  | PIR  | PIR  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10162. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_PIR Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description           |
|-------|---------|--------|---------|-----------------------|
| 31:0  | PIR     | R/W    | 0h      | Peak Information Rate |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.3.7.2.2.5 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_BURST\_OFFSET Register

## 14.3.7.2.2.5.1 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_BURST\_OFFSET Register (Offset = 108h) [reset = 0h]

Read Bandwidth Burst Offset

Return to Summary Table

Table 14-10163. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 1108h         |

## Figure 14-5031. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_BURST\_OFFSET Name Register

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
| OFFSET   | OFFSET   | OFFSET   | OFFSET   | OFFSET   | OFFSET   | OFFSET   | OFFSET   |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| OFFSET   | OFFSET   | OFFSET   | OFFSET   | OFFSET   | OFFSET   | OFFSET   | OFFSET   |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-10164. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_BURST\_OFFSET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                          |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                             |
| 15:0  | OFFSET   | R/W    | 0h      | Burst Offset - the number of bytes before the Committed Information Rate is applied at startup or after a period of inactivity. Peak Information Rate will still apply Reset Source: rst_mod_g_rst_n |

## 14.3.7.2.2.6 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_INFO Register

## 14.3.7.2.2.6.1 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_INFO Register (Offset = 10Ch) [reset = 0h]

Read Bandwidth State machine information. Primarly for verification purposes

Return to Summary Table

Table 14-10165. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 110Ch         |

Figure 14-5032. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_INFO Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | COLOR    | COLOR    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-10166. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_INFO Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                   |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------|
| 31:2  | RESERVED | NONE   | 0h      | Reserved                                                                                      |
| 1:0   | COLOR    | R      | 0h      | Read Bandwidth three-color marker output from rategen submodule Reset Source: rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

14.3.7.2.2.7 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_STATS Register

## 14.3.7.2.2.7.1 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_STATS Register (Offset = 120h) [reset = 4000000h]

Read Bandwidth Statistics Control Register

Return to Summary Table

Table 14-10167. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 1120h         |

Figure 14-5033. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_STATS Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24     |
|----------|----------|----------|----------|----------|----------|----------|--------|
| WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W    |
| 400h     | 400h     | 400h     | 400h     | 400h     | 400h     | 400h     | 400h   |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16     |
| WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W    |
| 400h     | 400h     | 400h     | 400h     | 400h     | 400h     | 400h     | 400h   |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8      |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | OVERFLOW | CLR    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R        | W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h     |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0      |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | EN     |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W    |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h     |

## Table 14-10168. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_STATS Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                       |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | WINDOW   | R/W    | 400h    | Statistics window size. This cannot be set to 0. If 16'd0 is written, it will be set to the reset value of 16'd1024 Reset Source: rst_mod_g_rst_n |
| 15:10 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                          |
| 9     | OVERFLOW | R      | 0h      | Statistics overflow error Reset Source: rst_mod_g_rst_n                                                                                           |
| 8     | CLR      | W      | 0h      | Clear statistics data. Resets statistics counters at 0 Reset Source: rst_mod_g_rst_n                                                              |
| 7:1   | RESERVED | NONE   | 0h      | Reserved                                                                                                                                          |
| 0     | EN       | R/W    | 0h      | Enable read bandwidth statistics Reset Source: rst_mod_g_rst_n                                                                                    |

## 14.3.7.2.2.8 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_STATS\_THRSHLD Register

## 14.3.7.2.2.8.1 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_STATS\_THRSHLD Register (Offset = 124h) [reset = 0h]

A statistics threshold separate from the CIR and PIR

Return to Summary Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 1124h         |

## Table 14-10169. Instance Table

## Figure 14-5034. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_STATS\_THRSHLD Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
| THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
| THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-10170. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_STATS\_THRSHLD Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|-------|-----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | THRESHOLD | R/W    | 0h      | Read bandwidth stats threshold in bytes. Note that this is total bytes, unlike CIR and PIR. CIR and PIR are based on a rolling window, and the statistics threshold is based on a fixed window. This will still take into account DDR bytes used, so can be compared to CIR and PIR directly if the bandwidths are converted via the equations for CIR and PIR. The threshold bandwidth is programmed here as bytes per window Reset Source: rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

14.3.7.2.2.9 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_WINDOWS\_CNT Register

## 14.3.7.2.2.9.1 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_WINDOWS\_CNT Register (Offset = 128h) [reset = 0h]

Read Bandwidth Statistics - Window Count

Return to Summary Table

Table 14-10171. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 1128h         |

## Figure 14-5035. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_WINDOWS\_CNT Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10172. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_WINDOWS\_CNT Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                 |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------|
| 31:0  | VAL     | R      | 0h      | Read bandwidth window count - the number of windows elapsed since statistics collection began Reset Source: rst_mod_g_rst_n |

14.3.7.2.2.10 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_STATS\_CIR Register

## 14.3.7.2.2.10.1 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_STATS\_CIR Register (Offset = 12Ch) [reset = 0h]

Read Bandwidth Statistics - CIR Count

Return to Summary Table

Table 14-10173. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 112Ch         |

Figure 14-5036. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_STATS\_CIR Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10174. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_STATS\_CIR Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | VAL     | R      | 0h      | The total number of statistics windows in which Read Commit Information Rate occurred. Note that if PIR is set to a lower value than CIR or if the burst offset feature is used, this will also count times that PIR is reached. Reset Source: rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

14.3.7.2.2.11 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_STATS\_PIR Register

## 14.3.7.2.2.11.1 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_STATS\_PIR Register (Offset = 130h) [reset = 0h]

Read Bandwidth Statistics - PIR Count

Return to Summary Table

Table 14-10175. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 1130h         |

Figure 14-5037. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_STATS\_PIR Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10176. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_STATS\_PIR Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                       |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------|
| 31:0  | VAL     | R      | 0h      | The total number of statistics windows in which Read Peak Information Rate occurred Reset Source: rst_mod_g_rst_n |

## 14.3.7.2.2.12 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_THRSHLD\_CNT Register

## 14.3.7.2.2.12.1 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_THRSHLD\_CNT Register (Offset = 134h) [reset = 0h]

Read Bandwidth Statistics - Threshold Count

Return to Summary Table

Table 14-10177. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 1134h         |

## Figure 14-5038. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_THRSHLD\_CNT Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10178. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BW\_THRSHLD\_CNT Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                            |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | VAL     | R      | 0h      | The total number of statistics windows in which Read bytes transferred exceeded the statistics threshold Reset Source: rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.3.7.2.2.13 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BYTES\_MAX Register

## 14.3.7.2.2.13.1 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BYTES\_MAX Register (Offset = 138h) [reset = 0h]

The maximum number of bytes seen in a single statitsics window. This can be compared with the window size to calculate the maximum bandwidth seen

Return to Summary Table

Table 14-10179. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 1138h         |

## Figure 14-5039. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BYTES\_MAX Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10180. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_BYTES\_MAX Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | VAL     | R      | 0h      | Max number of bytes in a single window. This number accounts for DDR bandwidth consumed, not simply the accumulation of the packet bytecnt values across a window. The max bandwidth calculation is the total bytes value in this MMR divided by the windows size in RD_BW_STATS.window and multiplied with the interface frequency: RD_BYTES_MAX * FREQ / RD_BW_STATS.window Reset Source: rst_mod_g_rst_n |

## 14.3.7.2.2.14 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN Register

## 14.3.7.2.2.14.1 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN Register (Offset = 300h) [reset = 40h]

The maximum number of outstanding read transactions the rate limiter will allow

Return to Summary Table

Table 14-10181. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 1300h         |

## Figure 14-5040. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN Name Register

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
| LIMIT    | LIMIT    | LIMIT    | LIMIT    | LIMIT    | LIMIT    | LIMIT    | LIMIT    |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 40h      | 40h      | 40h      | 40h      | 40h      | 40h      | 40h      | 40h      |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| LIMIT    | LIMIT    | LIMIT    | LIMIT    | LIMIT    | LIMIT    | LIMIT    | LIMIT    |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 40h      | 40h      | 40h      | 40h      | 40h      | 40h      | 40h      | 40h      |

## Table 14-10182. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                     |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                        |
| 15:0  | LIMIT    | R/W    | 40h     | The maximum number of outstanding read transactions allowed. NOTE: This cannot be programmed to a zero. If a zero is written, it will default to the reset value of 16'd64, as a limit of zero outstanding transactions would hang the interface. Reset Source: rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

14.3.7.2.2.15 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_INFO Register

## 14.3.7.2.2.15.1 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_INFO Register (Offset = 30Ch) [reset = 0h]

Read Transaction State machine information. Primarly for verification purposes

Return to Summary Table

Table 14-10183. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 130Ch         |

## Figure 14-5041. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_INFO Name Register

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
| RESERVED |          |          |          | OCC      |          |          |          |
| NONE     |          |          |          | R        |          |          |          |
| 0h       |          |          |          | 0h       |          |          |          |

## Table 14-10184. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_INFO Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                         |
|-------|----------|--------|---------|---------------------------------------------------------------------|
| 31:7  | RESERVED | NONE   | 0h      | Reserved                                                            |
| 6:0   | OCC      | R      | 0h      | Read transaction scoreboard occupancy Reset Source: rst_mod_g_rst_n |

## 14.3.7.2.2.16 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_STATS Register

## 14.3.7.2.2.16.1 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_STATS Register (Offset = 320h) [reset =

## 4000000h]

Read Transaction Stats Control Register

Return to Summary Table

Table 14-10185. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 1320h         |

## Figure 14-5042. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_STATS Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24     |
|----------|----------|----------|----------|----------|----------|----------|--------|
| WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W    |
| 400h     | 400h     | 400h     | 400h     | 400h     | 400h     | 400h     | 400h   |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16     |
| WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W    |
| 400h     | 400h     | 400h     | 400h     | 400h     | 400h     | 400h     | 400h   |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8      |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | OVERFLOW | CLR    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R        | W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h     |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0      |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | EN     |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W    |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h     |

## Table 14-10186. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_STATS Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                       |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | WINDOW   | R/W    | 400h    | Statistics window size. This cannot be set to 0. If 16'd0 is written, it will be set to the reset value of 16'd1024 Reset Source: rst_mod_g_rst_n |
| 15:10 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                          |
| 9     | OVERFLOW | R      | 0h      | Statistics overflow error Reset Source: rst_mod_g_rst_n                                                                                           |
| 8     | CLR      | W      | 0h      | Clear statistics data. Resets statistics counters at 0 Reset Source: rst_mod_g_rst_n                                                              |
| 7:1   | RESERVED | NONE   | 0h      | Reserved                                                                                                                                          |
| 0     | EN       | R/W    | 0h      | Enable read transaction statistics Reset Source: rst_mod_g_rst_n                                                                                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.3.7.2.2.17 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_STATS\_THRSHLD Register

## 14.3.7.2.2.17.1 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_STATS\_THRSHLD Register (Offset = 324h) [reset = 0h]

A statistics threshold separate from the read transaction limit

Return to Summary Table

Table 14-10187. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 1324h         |

## Figure 14-5043. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_STATS\_THRSHLD Name Register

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
| THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-10188. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_STATS\_THRSHLD Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                     |
|-------|-----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                        |
| 15:0  | THRESHOLD | R/W    | 0h      | Read transaction statistics threshold. The threshold can be set to any value, though it will saturate at the outstanding transaction limit if it is set to a value greater than the programmed outstanding read transaction limit Reset Source: rst_mod_g_rst_n |

## 14.3.7.2.2.18 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_WINDOWS\_CNT Register

## 14.3.7.2.2.18.1 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_WINDOWS\_CNT Register (Offset = 328h) [reset = 0h]

Read Transaction Statistics - Window Count

Return to Summary Table

Table 14-10189. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 1328h         |

## Figure 14-5044. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_WINDOWS\_CNT Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10190. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_WINDOWS\_CNT Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                   |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | VAL     | R      | 0h      | Read transaction window count - the number of windows elapsed since statistics collection began Reset Source: rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

14.3.7.2.2.19 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_LIMIT\_CNT Register

## 14.3.7.2.2.19.1 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_LIMIT\_CNT Register (Offset = 32Ch) [reset = 0h]

Read Transaction Statistics - number of windows in which the outstanding transaction limit was reached Return to Summary Table

Table 14-10191. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 132Ch         |

Figure 14-5045. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_LIMIT\_CNT Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10192. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_LIMIT\_CNT Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------|
| 31:0  | VAL     | R      | 0h      | The number of statistics windows in which the outstanding read transaction limit was reached Reset Source: rst_mod_g_rst_n |

## 14.3.7.2.2.20 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_THRESHOLD\_CNT Register

## 14.3.7.2.2.20.1 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_THRESHOLD\_CNT Register (Offset = 330h) [reset = 0h]

Read Transaction Statistics - number of windows in which the statistics threshold was reached

Return to Summary Table

Table 14-10193. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 1330h         |

## Figure 14-5046. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_THRESHOLD\_CNT Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10194. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_THRESHOLD\_CNT Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                            |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | VAL     | R      | 0h      | The number of statistics windows in which the number of outstanding read transactions was greater than or equal to the threshold in RD_TXN_STATS_THRSHLD Reset Source: rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

14.3.7.2.2.21 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_LIMIT\_TOTAL Register

## 14.3.7.2.2.21.1 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_LIMIT\_TOTAL Register (Offset = 334h) [reset = 0h]

Read Transaction Statistics - Cycles at Outstanding Read Transactions Limit

Return to Summary Table

Table 14-10195. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 1334h         |

## Figure 14-5047. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_LIMIT\_TOTAL Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10196. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_LIMIT\_TOTAL Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                               |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | VAL     | R      | 0h      | The total number of cycles with the read transactions outstanding at the programmed limit since statistics collection began Reset Source: rst_mod_g_rst_n |

## 14.3.7.2.2.22 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_THRESHOLD\_TOTAL Register

## 14.3.7.2.2.22.1 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_THRESHOLD\_TOTAL Register (Offset = 338h) [reset = 0h]

Read Transaction Statistics - Cycles at the Statistics Threshold

Return to Summary Table

Table 14-10197. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 1338h         |

## Figure 14-5048. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_THRESHOLD\_TOTAL Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10198. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_THRESHOLD\_TOTAL Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                             |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | VAL     | R      | 0h      | The total number of cycles with read transactions outstanding greater than or equal to the statistics threshold in RD_TXN_STATS_THRSHLD since statistics collection began Reset Source: rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

14.3.7.2.2.23 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_MAX Register

## 14.3.7.2.2.23.1 GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_MAX Register (Offset = 33Ch) [reset = 0h]

Read Transaction Statistics - Max Observed Outstanding Read Transactions

Return to Summary Table

Table 14-10199. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_RS_BW_LIMITER2 | 3040 133Ch         |

## Figure 14-5049. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_MAX Name Register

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

## Table 14-10200. GPU\_RS\_BW\_LIMITER\_REGS\_RD\_TXN\_MAX Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                      |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                                                                         |
| 15:0  | VAL      | R      | 0h      | The maximum outstanding read transactions at any point in time, regardless of the programmed limit Reset Source: rst_mod_g_rst_n |

## 14.3.7.3 gpu\_ws\_bw\_limiter

gpu\_ws\_bw\_limiter 14.3.7.3.1 gpu\_ws\_bw\_limiter Summaries

## gpu\_ws\_bw\_limiter Summaries

Table 14-10201. GPU\_WS\_BW\_LIMITER\_REGS Registers, Base Address=3040 0000h, Length=4096

| Offset   |   Length | Register Name                                  | GPU_WS_BW_LIMITER3 Physical Address   |
|----------|----------|------------------------------------------------|---------------------------------------|
| 0h       |       32 | GPU_WS_BW_LIMITER_REGS_PID                     | 3040 0000h                            |
| 4h       |       32 | GPU_WS_BW_LIMITER_REGS_CTRL                    | 3040 0004h                            |
| 200h     |       32 | GPU_WS_BW_LIMITER_REGS_WR_BW_CIR               | 3040 0200h                            |
| 204h     |       32 | GPU_WS_BW_LIMITER_REGS_WR_BW_PIR               | 3040 0204h                            |
| 208h     |       32 | GPU_WS_BW_LIMITER_REGS_WR_BW_BURST_OFFS ET     | 3040 0208h                            |
| 20Ch     |       32 | GPU_WS_BW_LIMITER_REGS_WR_BW_INFO              | 3040 020Ch                            |
| 220h     |       32 | GPU_WS_BW_LIMITER_REGS_WR_BW_STATS             | 3040 0220h                            |
| 224h     |       32 | GPU_WS_BW_LIMITER_REGS_WR_BW_STATS_THRSH LD    | 3040 0224h                            |
| 228h     |       32 | GPU_WS_BW_LIMITER_REGS_WR_BW_WINDOWS_CN T      | 3040 0228h                            |
| 22Ch     |       32 | GPU_WS_BW_LIMITER_REGS_WR_BW_STATS_CIR         | 3040 022Ch                            |
| 230h     |       32 | GPU_WS_BW_LIMITER_REGS_WR_BW_STATS_PIR         | 3040 0230h                            |
| 234h     |       32 | GPU_WS_BW_LIMITER_REGS_WR_BW_THRSHLD_CN T      | 3040 0234h                            |
| 238h     |       32 | GPU_WS_BW_LIMITER_REGS_WR_BYTES_MAX            | 3040 0238h                            |
| 400h     |       32 | GPU_WS_BW_LIMITER_REGS_WR_TXN                  | 3040 0400h                            |
| 40Ch     |       32 | GPU_WS_BW_LIMITER_REGS_WR_TXN_INFO             | 3040 040Ch                            |
| 420h     |       32 | GPU_WS_BW_LIMITER_REGS_WR_TXN_STATS            | 3040 0420h                            |
| 424h     |       32 | GPU_WS_BW_LIMITER_REGS_WR_TXN_STATS_THRS HLD   | 3040 0424h                            |
| 428h     |       32 | GPU_WS_BW_LIMITER_REGS_WR_TXN_WINDOWS_C NT     | 3040 0428h                            |
| 42Ch     |       32 | GPU_WS_BW_LIMITER_REGS_WR_TXN_LIMIT_CNT        | 3040 042Ch                            |
| 430h     |       32 | GPU_WS_BW_LIMITER_REGS_WR_TXN_THRESHOLD_ CNT   | 3040 0430h                            |
| 434h     |       32 | GPU_WS_BW_LIMITER_REGS_WR_TXN_LIMIT_TOTAL      | 3040 0434h                            |
| 438h     |       32 | GPU_WS_BW_LIMITER_REGS_WR_TXN_THRESHOLD_ TOTAL | 3040 0438h                            |
| 43Ch     |       32 | GPU_WS_BW_LIMITER_REGS_WR_TXN_MAX              | 3040 043Ch                            |

14.3.7.3.2 gpu\_ws\_bw\_limiter Registers

gpu\_ws\_bw\_limiter Registers www.ti.com

<!-- image -->

<!-- image -->

14.3.7.3.2.1 GPU\_WS\_BW\_LIMITER\_REGS\_PID Register

## 14.3.7.3.2.1.1 GPU\_WS\_BW\_LIMITER\_REGS\_PID Register (Offset = 0h) [reset = 66602900h]

This is the standard TI peripheral ID register that exists at address 0 in the peripheral space

Return to Summary Table

Table 14-10202. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 0000h         |

## Figure 14-5050. GPU\_WS\_BW\_LIMITER\_REGS\_PID Name Register

| 31      | 30      | 29        | 28        | 27        | 26        | 25        | 24        |
|---------|---------|-----------|-----------|-----------|-----------|-----------|-----------|
| SCHEME  | SCHEME  | BU        | BU        | FUNC      | FUNC      | FUNC      | FUNC      |
| R       | R       | R         | R         | R         | R         | R         | R         |
| 1h      | 1h      | 2h        | 2h        | 660h      | 660h      | 660h      | 660h      |
| 23      | 22      | 21        | 20        | 19        | 18        | 17        | 16        |
| FUNC    | FUNC    | FUNC      | FUNC      | FUNC      | FUNC      | FUNC      | FUNC      |
| R       | R       | R         | R         | R         | R         | R         | R         |
| 660h    | 660h    | 660h      | 660h      | 660h      | 660h      | 660h      | 660h      |
| 15      | 14      | 13        | 12        | 11        | 10        | 9         | 8         |
| RTL_VER | RTL_VER | RTL_VER   | RTL_VER   | RTL_VER   | MAJOR_REV | MAJOR_REV | MAJOR_REV |
| R       | R       | R         | R         | R         | R         | R         | R         |
| 5h      | 5h      | 5h        | 5h        | 5h        | 1h        | 1h        | 1h        |
| 7       | 6       | 5         | 4         | 3         | 2         | 1         | 0         |
| CUSTOM  | CUSTOM  | MINOR_REV | MINOR_REV | MINOR_REV | MINOR_REV | MINOR_REV | MINOR_REV |
| R       | R       | R         | R         | R         | R         | R         | R         |
| 0h      | 0h      | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-10203. GPU\_WS\_BW\_LIMITER\_REGS\_PID Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                             |
|-------|-----------|--------|---------|---------------------------------------------------------|
| 31:30 | SCHEME    | R      | 1h      | PID scheme Reset Source: rst_mod_g_rst_n                |
| 29:28 | BU        | R      | 2h      | PID bu identifier Reset Source: rst_mod_g_rst_n         |
| 27:16 | FUNC      | R      | 660h    | PID function identifier Reset Source: rst_mod_g_rst_n   |
| 15:11 | RTL_VER   | R      | 5h      | PID RTL version number Reset Source: rst_mod_g_rst_n    |
| 10:8  | MAJOR_REV | R      | 1h      | PID Major revision number Reset Source: rst_mod_g_rst_n |
| 7:6   | CUSTOM    | R      | 0h      | PID custom Reset Source: rst_mod_g_rst_n                |
| 5:0   | MINOR_REV | R      | 0h      | PID Minor revision number Reset Source: rst_mod_g_rst_n |

## 14.3.7.3.2.2 GPU\_WS\_BW\_LIMITER\_REGS\_CTRL Register

## 14.3.7.3.2.2.1 GPU\_WS\_BW\_LIMITER\_REGS\_CTRL Register (Offset = 4h) [reset = 0h]

This register controls the overall behavior of the rate limiter module

Return to Summary Table

Table 14-10204. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 0004h         |

## Figure 14-5051. GPU\_WS\_BW\_LIMITER\_REGS\_CTRL Name Register

| 31       | 30       | 29       | 28                | 27             | 26             | 25            | 24            |
|----------|----------|----------|-------------------|----------------|----------------|---------------|---------------|
| RESERVED | RESERVED | RESERVED | RESERVED          | RESERVED       | RESERVED       | RESERVED      | RESERVED      |
| NONE     | NONE     | NONE     | NONE              | NONE           | NONE           | NONE          | NONE          |
| 0h       | 0h       | 0h       | 0h                | 0h             | 0h             | 0h            | 0h            |
| 23       | 22       | 21       | 20                | 19             | 18             | 17            | 16            |
| RESERVED | RESERVED | RESERVED | RESERVED          | RESERVED       | RESERVED       | RESERVED      | RESERVED      |
| NONE     | NONE     | NONE     | NONE              | NONE           | NONE           | NONE          | NONE          |
| 0h       | 0h       | 0h       | 0h                | 0h             | 0h             | 0h            | 0h            |
| 15       | 14       | 13       | 12                | 11             | 10             | 9             | 8             |
| RESERVED | RESERVED | RESERVED | RESERVED          | RESERVED       | RESERVED       | RESERVED      | RESERVED      |
| NONE     | NONE     | NONE     | NONE              | NONE           | NONE           | NONE          | NONE          |
| 0h       | 0h       | 0h       | 0h                | 0h             | 0h             | 0h            | 0h            |
| 7        | 6        | 5        | 4                 | 3              | 2              | 1             | 0             |
|          | RESERVED |          | REGION_FILTE R_EN | WR_TXN_ENA BLE | RD_TXN_ENA BLE | WR_BW_ENAB LE | RD_BW_ENAB LE |
|          | NONE     |          | R/W               | R/W            | R/W            | R/W           | R/W           |
|          | 0h       |          | 0h                | 0h             | 0h             | 0h            | 0h            |

## Table 14-10205. GPU\_WS\_BW\_LIMITER\_REGS\_CTRL Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                                                                                                                         |
|-------|------------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:5  | RESERVED         | NONE   | 0h      | Reserved                                                                                                                                            |
| 4     | REGION_FILTER_EN | R/W    | 0h      | Enable the region filter, which will only apply the bandwith and transaction limits to the configured address regions Reset Source: rst_mod_g_rst_n |
| 3     | WR_TXN_ENABLE    | R/W    | 0h      | Enable limiting maximum outstanding write transactions Reset Source: rst_mod_g_rst_n                                                                |
| 2     | RD_TXN_ENABLE    | R/W    | 0h      | Enable limiting maximum outstanding read transactions Reset Source: rst_mod_g_rst_n                                                                 |
| 1     | WR_BW_ENABLE     | R/W    | 0h      | Enable write bandwidth limiting Reset Source: rst_mod_g_rst_n                                                                                       |
| 0     | RD_BW_ENABLE     | R/W    | 0h      | Enable read bandwidth limiting Reset Source: rst_mod_g_rst_n                                                                                        |

<!-- image -->

<!-- image -->

14.3.7.3.2.3 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_CIR Register

## 14.3.7.3.2.3.1 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_CIR Register (Offset = 200h) [reset = 0h]

Write Bandwidth Committed Information Rate

Return to Summary Table

Table 14-10206. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 0200h         |

Figure 14-5052. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_CIR Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| CIR  | CIR  | CIR  | CIR  | CIR  | CIR  | CIR  | CIR  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| CIR  | CIR  | CIR  | CIR  | CIR  | CIR  | CIR  | CIR  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| CIR  | CIR  | CIR  | CIR  | CIR  | CIR  | CIR  | CIR  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| CIR  | CIR  | CIR  | CIR  | CIR  | CIR  | CIR  | CIR  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10207. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_CIR Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                |
|-------|---------|--------|---------|----------------------------|
| 31:0  | CIR     | R/W    | 0h      | Committed Information Rate |

## 14.3.7.3.2.4 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_PIR Register

## 14.3.7.3.2.4.1 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_PIR Register (Offset = 204h) [reset = 0h]

Write Bandwidth Peak Information Rate

Return to Summary Table

Table 14-10208. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 0204h         |

Figure 14-5053. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_PIR Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| PIR  | PIR  | PIR  | PIR  | PIR  | PIR  | PIR  | PIR  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| PIR  | PIR  | PIR  | PIR  | PIR  | PIR  | PIR  | PIR  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| PIR  | PIR  | PIR  | PIR  | PIR  | PIR  | PIR  | PIR  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| PIR  | PIR  | PIR  | PIR  | PIR  | PIR  | PIR  | PIR  |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10209. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_PIR Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description           |
|-------|---------|--------|---------|-----------------------|
| 31:0  | PIR     | R/W    | 0h      | Peak Information Rate |

<!-- image -->

<!-- image -->

## 14.3.7.3.2.5 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_BURST\_OFFSET Register

## 14.3.7.3.2.5.1 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_BURST\_OFFSET Register (Offset = 208h) [reset = 0h]

Write Bandwidth Burst Offset

Return to Summary Table

Table 14-10210. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 0208h         |

## Figure 14-5054. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_BURST\_OFFSET Name Register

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
| OFFSET   | OFFSET   | OFFSET   | OFFSET   | OFFSET   | OFFSET   | OFFSET   | OFFSET   |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| OFFSET   | OFFSET   | OFFSET   | OFFSET   | OFFSET   | OFFSET   | OFFSET   | OFFSET   |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-10211. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_BURST\_OFFSET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                          |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                             |
| 15:0  | OFFSET   | R/W    | 0h      | Burst Offset - the number of bytes before the Committed Information Rate is applied at startup or after a period of inactivity. Peak Information Rate will still apply Reset Source: rst_mod_g_rst_n |

## 14.3.7.3.2.6 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_INFO Register

## 14.3.7.3.2.6.1 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_INFO Register (Offset = 20Ch) [reset = 0h]

Write Bandwidth State machine information. Primarly for verification purposes

Return to Summary Table

Table 14-10212. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 020Ch         |

## Figure 14-5055. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_INFO Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | COLOR    | COLOR    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-10213. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_INFO Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                    |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------|
| 31:2  | RESERVED | NONE   | 0h      | Reserved                                                                                       |
| 1:0   | COLOR    | R      | 0h      | Write Bandwidth three-color marker output from rategen submodule Reset Source: rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

14.3.7.3.2.7 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_STATS Register

## 14.3.7.3.2.7.1 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_STATS Register (Offset = 220h) [reset = 4000000h]

Write Bandwidth Statistics Control Register

Return to Summary Table

Table 14-10214. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 0220h         |

Figure 14-5056. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_STATS Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24     |
|----------|----------|----------|----------|----------|----------|----------|--------|
| WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W    |
| 400h     | 400h     | 400h     | 400h     | 400h     | 400h     | 400h     | 400h   |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16     |
| WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W    |
| 400h     | 400h     | 400h     | 400h     | 400h     | 400h     | 400h     | 400h   |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8      |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | OVERFLOW | CLR    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R        | W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h     |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0      |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | EN     |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W    |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h     |

## Table 14-10215. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_STATS Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                       |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | WINDOW   | R/W    | 400h    | Statistics window size. This cannot be set to 0. If 16'd0 is written, it will be set to the reset value of 16'd1024 Reset Source: rst_mod_g_rst_n |
| 15:10 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                          |
| 9     | OVERFLOW | R      | 0h      | Statistics overflow error Reset Source: rst_mod_g_rst_n                                                                                           |
| 8     | CLR      | W      | 0h      | Clear statistics data. Resets statistics counters at 0 Reset Source: rst_mod_g_rst_n                                                              |
| 7:1   | RESERVED | NONE   | 0h      | Reserved                                                                                                                                          |
| 0     | EN       | R/W    | 0h      | Enable write bandwidth statistics Reset Source: rst_mod_g_rst_n                                                                                   |

## 14.3.7.3.2.8 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_STATS\_THRSHLD Register

## 14.3.7.3.2.8.1 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_STATS\_THRSHLD Register (Offset = 224h) [reset = 0h]

A statistics threshold separate from the CIR and PIR

Return to Summary Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 0224h         |

## Table 14-10216. Instance Table

## Figure 14-5057. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_STATS\_THRSHLD Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
| THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
| THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-10217. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_STATS\_THRSHLD Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | THRESHOLD | R/W    | 0h      | Write bandwidth stats threshold in bytes. Note that this is total bytes, unlike CIR and PIR. CIR and PIR are based on a rolling window, and the statistics threshold is based on a fixed window. This will still take into account DDR bytes used, so can be compared to CIR and PIR directly if the bandwidths are converted via the equations for CIR and PIR. The threshold bandwidth is programmed here as bytes per window Reset Source: rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.3.7.3.2.9 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_WINDOWS\_CNT Register

## 14.3.7.3.2.9.1 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_WINDOWS\_CNT Register (Offset = 228h) [reset = 0h]

Write Bandwidth Statistics - Window Count

Return to Summary Table

Table 14-10218. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 0228h         |

## Figure 14-5058. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_WINDOWS\_CNT Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10219. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_WINDOWS\_CNT Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                  |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | VAL     | R      | 0h      | Write bandwidth window count - the number of windows elapsed since statistics collection began Reset Source: rst_mod_g_rst_n |

14.3.7.3.2.10 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_STATS\_CIR Register

## 14.3.7.3.2.10.1 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_STATS\_CIR Register (Offset = 22Ch) [reset = 0h]

Write Bandwidth Statistics - CIR Count

Return to Summary Table

Table 14-10220. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 022Ch         |

## Figure 14-5059. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_STATS\_CIR Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10221. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_STATS\_CIR Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                     |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | VAL     | R      | 0h      | The total number of statistics windows in which Write Commit Information Rate occurred. Note that if PIR is set to a lower value than CIR or if the burst offset feature is used, this will also count times that PIR is reached. Reset Source: rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

14.3.7.3.2.11 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_STATS\_PIR Register

## 14.3.7.3.2.11.1 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_STATS\_PIR Register (Offset = 230h) [reset = 0h]

Write Bandwidth Statistics - PIR Count

Return to Summary Table

## Table 14-10222. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 0230h         |

## Figure 14-5060. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_STATS\_PIR Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10223. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_STATS\_PIR Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                        |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------|
| 31:0  | VAL     | R      | 0h      | The total number of statistics windows in which Write Peak Information Rate occurred Reset Source: rst_mod_g_rst_n |

## 14.3.7.3.2.12 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_THRSHLD\_CNT Register

## 14.3.7.3.2.12.1 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_THRSHLD\_CNT Register (Offset = 234h) [reset = 0h]

Write Bandwidth Statistics - Threshold Count

Return to Summary Table

Table 14-10224. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 0234h         |

## Figure 14-5061. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_THRSHLD\_CNT Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10225. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BW\_THRSHLD\_CNT Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                             |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | VAL     | R      | 0h      | The total number of statistics windows in which Write bytes transferred exceeded the statistics threshold Reset Source: rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.3.7.3.2.13 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BYTES\_MAX Register

## 14.3.7.3.2.13.1 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BYTES\_MAX Register (Offset = 238h) [reset = 0h]

The maximum number of bytes seen in a single statitsics window. This can be compared with the window size to calculate the maximum bandwidth seen

Return to Summary Table

Table 14-10226. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 0238h         |

## Figure 14-5062. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BYTES\_MAX Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10227. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_BYTES\_MAX Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | VAL     | R      | 0h      | Max number of bytes in a single window. This number accounts for DDR bandwidth consumed, not simply the accumulation of the packet bytecnt values across a window. The max bandwidth calculation is the total bytes value in this MMR divided by the windows size in WR_BW_STATS.window and multiplied with the interface frequency: WR_BYTES_MAX * FREQ / WR_BW_STATS.window Reset Source: rst_mod_g_rst_n |

## 14.3.7.3.2.14 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN Register

## 14.3.7.3.2.14.1 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN Register (Offset = 400h) [reset = 40h]

The maximum number of outstanding write transactions the rate limiter will allow

Return to Summary Table

Table 14-10228. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 0400h         |

## Figure 14-5063. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN Name Register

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
| LIMIT    | LIMIT    | LIMIT    | LIMIT    | LIMIT    | LIMIT    | LIMIT    | LIMIT    |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 40h      | 40h      | 40h      | 40h      | 40h      | 40h      | 40h      | 40h      |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| LIMIT    | LIMIT    | LIMIT    | LIMIT    | LIMIT    | LIMIT    | LIMIT    | LIMIT    |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 40h      | 40h      | 40h      | 40h      | 40h      | 40h      | 40h      | 40h      |

## Table 14-10229. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                      |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                         |
| 15:0  | LIMIT    | R/W    | 40h     | The maximum number of outstanding write transactions allowed. NOTE: This cannot be programmed to a zero. If a zero is written, it will default to the reset value of 16'd64, as a limit of zero outstanding transactions would hang the interface. Reset Source: rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

14.3.7.3.2.15 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_INFO Register

## 14.3.7.3.2.15.1 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_INFO Register (Offset = 40Ch) [reset = 0h]

Write Transaction State machine information. Primarly for verification purposes

Return to Summary Table

Table 14-10230. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 040Ch         |

## Figure 14-5064. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_INFO Name Register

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
| RESERVED |          |          |          | OCC      |          |          |          |
| NONE     |          |          |          | R        |          |          |          |
| 0h       |          |          |          | 0h       |          |          |          |

## Table 14-10231. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_INFO Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                          |
|-------|----------|--------|---------|----------------------------------------------------------------------|
| 31:7  | RESERVED | NONE   | 0h      | Reserved                                                             |
| 6:0   | OCC      | R      | 0h      | Write transaction scoreboard occupancy Reset Source: rst_mod_g_rst_n |

## 14.3.7.3.2.16 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_STATS Register

## 14.3.7.3.2.16.1 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_STATS Register (Offset = 420h) [reset = 4000000h]

Write Transaction Stats Control Register

Return to Summary Table

Table 14-10232. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 0420h         |

## Figure 14-5065. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_STATS Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24     |
|----------|----------|----------|----------|----------|----------|----------|--------|
| WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W    |
| 400h     | 400h     | 400h     | 400h     | 400h     | 400h     | 400h     | 400h   |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16     |
| WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW   | WINDOW |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W    |
| 400h     | 400h     | 400h     | 400h     | 400h     | 400h     | 400h     | 400h   |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8      |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | OVERFLOW | CLR    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R        | W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h     |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0      |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | EN     |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W    |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h     |

## Table 14-10233. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_STATS Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                       |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | WINDOW   | R/W    | 400h    | Statistics window size. This cannot be set to 0. If 16'd0 is written, it will be set to the reset value of 16'd1024 Reset Source: rst_mod_g_rst_n |
| 15:10 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                          |
| 9     | OVERFLOW | R      | 0h      | Statistics overflow error Reset Source: rst_mod_g_rst_n                                                                                           |
| 8     | CLR      | W      | 0h      | Clear statistics data. Resets statistics counters at 0 Reset Source: rst_mod_g_rst_n                                                              |
| 7:1   | RESERVED | NONE   | 0h      | Reserved                                                                                                                                          |
| 0     | EN       | R/W    | 0h      | Enable write transaction statistics Reset Source: rst_mod_g_rst_n                                                                                 |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.3.7.3.2.17 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_STATS\_THRSHLD Register

## 14.3.7.3.2.17.1 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_STATS\_THRSHLD Register (Offset = 424h) [reset = 0h]

A statistics threshold separate from the write transaction limit

Return to Summary Table

Table 14-10234. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 0424h         |

## Figure 14-5066. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_STATS\_THRSHLD Name Register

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
| THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD | THRESHOLD |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-10235. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_STATS\_THRSHLD Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                       |
|-------|-----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                          |
| 15:0  | THRESHOLD | R/W    | 0h      | Write transaction statistics threshold. The threshold can be set to any value, though it will saturate at the outstanding transaction limit if it is set to a value greater than the programmed outstanding write transaction limit Reset Source: rst_mod_g_rst_n |

## 14.3.7.3.2.18 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_WINDOWS\_CNT Register

## 14.3.7.3.2.18.1 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_WINDOWS\_CNT Register (Offset = 428h) [reset = 0h]

Write Transaction Statistics - Window Count

Return to Summary Table

Table 14-10236. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 0428h         |

## Figure 14-5067. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_WINDOWS\_CNT Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10237. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_WINDOWS\_CNT Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                    |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | VAL     | R      | 0h      | Write transaction window count - the number of windows elapsed since statistics collection began Reset Source: rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

14.3.7.3.2.19 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_LIMIT\_CNT Register

## 14.3.7.3.2.19.1 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_LIMIT\_CNT Register (Offset = 42Ch) [reset = 0h]

Write Transaction Statistics - number of windows in which the outstanding transaction limit was reached Return to Summary Table

Table 14-10238. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 042Ch         |

Figure 14-5068. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_LIMIT\_CNT Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10239. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_LIMIT\_CNT Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                 |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------|
| 31:0  | VAL     | R      | 0h      | The number of statistics windows in which the outstanding write transaction limit was reached Reset Source: rst_mod_g_rst_n |

## 14.3.7.3.2.20 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_THRESHOLD\_CNT Register

## 14.3.7.3.2.20.1 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_THRESHOLD\_CNT Register (Offset = 430h) [reset = 0h]

Write Transaction Statistics - number of windows in which the statistics threshold was reached

Return to Summary Table

Table 14-10240. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 0430h         |

## Figure 14-5069. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_THRESHOLD\_CNT Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10241. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_THRESHOLD\_CNT Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                             |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | VAL     | R      | 0h      | The number of statistics windows in which the number of outstanding write transactions was greater than or equal to the threshold in WR_TXN_STATS_THRSHLD Reset Source: rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

14.3.7.3.2.21 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_LIMIT\_TOTAL Register

## 14.3.7.3.2.21.1 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_LIMIT\_TOTAL Register (Offset = 434h) [reset = 0h]

Write Transaction Statistics - Cycles at Outstanding Write Transactions Limit

Return to Summary Table

Table 14-10242. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 0434h         |

## Figure 14-5070. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_LIMIT\_TOTAL Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10243. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_LIMIT\_TOTAL Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | VAL     | R      | 0h      | The total number of cycles with the write transactions outstanding at the programmed limit since statistics collection began Reset Source: rst_mod_g_rst_n |

## 14.3.7.3.2.22 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_THRESHOLD\_TOTAL Register

## 14.3.7.3.2.22.1 GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_THRESHOLD\_TOTAL Register (Offset = 438h) [reset = 0h]

Write Transaction Statistics - Cycles at the Statistics Threshold

Return to Summary Table

Table 14-10244. Instance Table

| Instance Name      | Physical Address   |
|--------------------|--------------------|
| GPU_WS_BW_LIMITER3 | 3040 0438h         |

## Figure 14-5071. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_THRESHOLD\_TOTAL Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  | VAL  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-10245. GPU\_WS\_BW\_LIMITER\_REGS\_WR\_TXN\_THRESHOLD\_TOTAL Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | VAL     | R      | 0h      | The total number of cycles with write transactions outstanding greater than or equal to the statistics threshold in WR_TXN_STATS_THRSHLD since statistics collection began Reset Source: rst_mod_g_rst_n |

<!-- image -->