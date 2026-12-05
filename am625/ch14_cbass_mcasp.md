<!-- image -->

14.1.9 cbass\_mcasp

cbass\_mcasp

14.1.9.1 cbass\_mcasp Summaries

cbass\_mcasp Summaries

Table 14-3371. CBASS\_MCASP\_ERR Registers, Base Address=0024 0000h, Length=1024

| Offset   |   Length | Register Name                              | CBASS_MCASP0 Physical Address   |
|----------|----------|--------------------------------------------|---------------------------------|
| 0h       |       32 | CBASS_MCASP_ERR_PID                        | 0024 0000h                      |
| 4h       |       32 | CBASS_MCASP_ERR_DESTINATION_ID             | 0024 0004h                      |
| 24h      |       32 | CBASS_MCASP_ERR_EXCEPTION_LOGGING_HEADER 0 | 0024 0024h                      |
| 28h      |       32 | CBASS_MCASP_ERR_EXCEPTION_LOGGING_HEADER 1 | 0024 0028h                      |
| 2Ch      |       32 | CBASS_MCASP_ERR_EXCEPTION_LOGGING_DATA0    | 0024 002Ch                      |
| 30h      |       32 | CBASS_MCASP_ERR_EXCEPTION_LOGGING_DATA1    | 0024 0030h                      |
| 34h      |       32 | CBASS_MCASP_ERR_EXCEPTION_LOGGING_DATA2    | 0024 0034h                      |
| 38h      |       32 | CBASS_MCASP_ERR_EXCEPTION_LOGGING_DATA3    | 0024 0038h                      |
| 50h      |       32 | CBASS_MCASP_ERR_ERR_INTR_RAW_STAT          | 0024 0050h                      |
| 54h      |       32 | CBASS_MCASP_ERR_ERR_INTR_ENABLED_STAT      | 0024 0054h                      |
| 58h      |       32 | CBASS_MCASP_ERR_ERR_INTR_ENABLE_SET        | 0024 0058h                      |
| 5Ch      |       32 | CBASS_MCASP_ERR_ERR_INTR_ENABLE_CLR        | 0024 005Ch                      |
| 60h      |       32 | CBASS_MCASP_ERR_EOI                        | 0024 0060h                      |

14.1.9.2 cbass\_mcasp Registers

cbass\_mcasp Registers

## 14.1.9.2.1 CBASS\_MCASP\_ERR\_PID Register

## 14.1.9.2.1.1 CBASS\_MCASP\_ERR\_PID Register (Offset = 0h) [reset = 66000102h]

The Revision Register contains the major and minor revisions for the module.

Return to Summary Table

Table 14-3372. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_MCASP0    | 0024 0000h         |

## Figure 14-1674. CBASS\_MCASP\_ERR\_PID Name Register

| 31     | 30     | 29    | 28    | 27    | 26    | 25    | 24    |
|--------|--------|-------|-------|-------|-------|-------|-------|
| SCHEME | SCHEME | BU    | BU    | FUNC  | FUNC  | FUNC  | FUNC  |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 1h     | 1h     | 2h    | 2h    | 600h  | 600h  | 600h  | 600h  |
| 23     | 22     | 21    | 20    | 19    | 18    | 17    | 16    |
| FUNC   | FUNC   | FUNC  | FUNC  | FUNC  | FUNC  | FUNC  | FUNC  |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 600h   | 600h   | 600h  | 600h  | 600h  | 600h  | 600h  | 600h  |
| 15     | 14     | 13    | 12    | 11    | 10    | 9     | 8     |
|        |        | RTL   |       |       |       | MAJOR |       |
|        |        | R     |       |       |       | R     |       |
|        |        | 0h    |       |       |       | 1h    |       |
| 7      | 6      | 5     | 4     | 3     | 2     | 1     | 0     |
| CUSTOM | CUSTOM | MINOR | MINOR | MINOR | MINOR | MINOR | MINOR |
| R      | R      | R     | R     | R     | R     | R     | R     |
| 0h     | 0h     | 2h    | 2h    | 2h    | 2h    | 2h    | 2h    |

## Table 14-3373. CBASS\_MCASP\_ERR\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                               |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | PID register scheme Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n                           |
| 29:28 | BU      | R      | 2h      | Business Unit: 10 = Processors Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n                |
| 27:16 | FUNC    | R      | 600h    | Module ID Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n                                     |
| 15:11 | RTL     | R      | 0h      | RTL revision. Will vary depending on release. Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n |
| 10:8  | MAJOR   | R      | 1h      | Major revision Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n                                |
| 7:6   | CUSTOM  | R      | 0h      | Custom Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n                                        |
| 5:0   | MINOR   | R      | 2h      | Minor revision Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n                                |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.9.2.2 CBASS\_MCASP\_ERR\_DESTINATION\_ID Register

## 14.1.9.2.2.1 CBASS\_MCASP\_ERR\_DESTINATION\_ID Register (Offset = 4h) [reset = 0h]

The Destination ID Register defines the destination ID value for error messages.

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_MCASP0    | 0024 0004h         |

## Table 14-3374. Instance Table

## Figure 14-1675. CBASS\_MCASP\_ERR\_DESTINATION\_ID Name Register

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
| DEST_ID  | DEST_ID  | DEST_ID  | DEST_ID  | DEST_ID  | DEST_ID  | DEST_ID  | DEST_ID  |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-3375. CBASS\_MCASP\_ERR\_DESTINATION\_ID Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                     |
|-------|----------|--------|---------|-----------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                        |
| 7:0   | DEST_ID  | R/W    | 0h      | The destination ID. Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n |

## 14.1.9.2.3 CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_HEADER0 Register

## 14.1.9.2.3.1 CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_HEADER0 Register (Offset = 24h) [reset = 0h]

The Exception Logging Header 0 Register contains the first word of the header.

Return to Summary Table

Table 14-3376. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_MCASP0    | 0024 0024h         |

Figure 14-1676. CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_HEADER0 Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| TYPE_F  | TYPE_F  | TYPE_F  | TYPE_F  | TYPE_F  | TYPE_F  | TYPE_F  | TYPE_F  |
| R       | R       | R       | R       | R       | R       | R       | R       |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| SRC_ID  | SRC_ID  | SRC_ID  | SRC_ID  | SRC_ID  | SRC_ID  | SRC_ID  | SRC_ID  |
| R       | R       | R       | R       | R       | R       | R       | R       |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| SRC_ID  | SRC_ID  | SRC_ID  | SRC_ID  | SRC_ID  | SRC_ID  | SRC_ID  | SRC_ID  |
| R       | R       | R       | R       | R       | R       | R       | R       |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| DEST_ID | DEST_ID | DEST_ID | DEST_ID | DEST_ID | DEST_ID | DEST_ID | DEST_ID |
| R       | R       | R       | R       | R       | R       | R       | R       |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-3377. CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_HEADER0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                      |
|-------|---------|--------|---------|------------------------------------------------------------------|
| 31:24 | TYPE_F  | R      | 0h      | Type. 7 = CBASS. Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n     |
| 23:8  | SRC_ID  | R      | 0h      | Source ID. Always 0. Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n |
| 7:0   | DEST_ID | R      | 0h      | Destination ID. Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n      |

<!-- image -->

<!-- image -->

## 14.1.9.2.4 CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_HEADER1 Register

## 14.1.9.2.4.1 CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_HEADER1 Register (Offset = 28h) [reset = 0h]

The Exception Logging Header 1 Register contains the second word of the header.

Return to Summary Table

## Table 14-3378. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_MCASP0    | 0024 0028h         |

Figure 14-1677. CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_HEADER1 Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| GROUP    | GROUP    | GROUP    | GROUP    | GROUP    | GROUP    | GROUP    | GROUP    |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| CODE     | CODE     | CODE     | CODE     | CODE     | CODE     | CODE     | CODE     |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-3379. CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_HEADER1 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                               |
|-------|----------|--------|---------|---------------------------------------------------------------------------|
| 31:24 | GROUP    | R      | 0h      | Group. Always 0. Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n              |
| 23:16 | CODE     | R      | 0h      | Code. 0 = CBASS decode error. Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n |
| 15:0  | RESERVED | NONE   | 0h      | Reserved                                                                  |

## 14.1.9.2.5 CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_DATA0 Register

## 14.1.9.2.5.1 CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_DATA0 Register (Offset = 2Ch) [reset = 0h]

The Exception Logging Data 0 Register contains the first word of the data.

Return to Summary Table

Table 14-3380. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_MCASP0    | 0024 002Ch         |

Figure 14-1678. CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_DATA0 Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| ADDR_L | ADDR_L | ADDR_L | ADDR_L | ADDR_L | ADDR_L | ADDR_L | ADDR_L |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| ADDR_L | ADDR_L | ADDR_L | ADDR_L | ADDR_L | ADDR_L | ADDR_L | ADDR_L |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| ADDR_L | ADDR_L | ADDR_L | ADDR_L | ADDR_L | ADDR_L | ADDR_L | ADDR_L |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| ADDR_L | ADDR_L | ADDR_L | ADDR_L | ADDR_L | ADDR_L | ADDR_L | ADDR_L |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-3381. CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_DATA0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                        |
|-------|---------|--------|---------|--------------------------------------------------------------------|
| 31:0  | ADDR_L  | R      | 0h      | Address lower 32 bits. Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.1.9.2.6 CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_DATA1 Register

## 14.1.9.2.6.1 CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_DATA1 Register (Offset = 30h) [reset = 0h]

The Exception Logging Data 1 Register contains the second word of the data.

Return to Summary Table

## Table 14-3382. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_MCASP0    | 0024 0030h         |

Figure 14-1679. CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_DATA1 Name Register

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
| ADDR_H   | ADDR_H   | ADDR_H   | ADDR_H   | ADDR_H   | ADDR_H   | ADDR_H   | ADDR_H   |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| ADDR_H   | ADDR_H   | ADDR_H   | ADDR_H   | ADDR_H   | ADDR_H   | ADDR_H   | ADDR_H   |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-3383. CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_DATA1 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                        |
|-------|----------|--------|---------|--------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                           |
| 15:0  | ADDR_H   | R      | 0h      | Address upper 16 bits. Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n |

## 14.1.9.2.7 CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_DATA2 Register

## 14.1.9.2.7.1 CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_DATA2 Register (Offset = 34h) [reset = 0h]

The Exception Logging Data 2 Register contains the third word of the data.

Return to Summary Table

Table 14-3384. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_MCASP0    | 0024 0034h         |

Figure 14-1680. CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_DATA2 Name Register

| 31       | 30       | 29       | 28       | 27      | 26        | 25      | 24      |
|----------|----------|----------|----------|---------|-----------|---------|---------|
| RESERVED | RESERVED | RESERVED | RESERVED | ROUTEID | ROUTEID   | ROUTEID | ROUTEID |
| NONE     | NONE     | NONE     | NONE     | R       | R         | R       | R       |
| 0h       | 0h       | 0h       | 0h       | 0h      | 0h        | 0h      | 0h      |
| 23       | 22       | 21       | 20       | 19      | 18        | 17      | 16      |
| ROUTEID  | ROUTEID  | ROUTEID  | ROUTEID  | ROUTEID | ROUTEID   | ROUTEID | ROUTEID |
| R        | R        | R        | R        | R       | R         | R       | R       |
| 0h       | 0h       | 0h       | 0h       | 0h      | 0h        | 0h      | 0h      |
| 15       | 14       | 13       | 12       | 11      | 10        | 9       | 8       |
| RESERVED | RESERVED | WRITE    | READ     | DEBUG   | CACHEABLE | PRIV    | SECURE  |
| NONE     | NONE     | R        | R        | R       | R         | R       | R       |
| 0h       | 0h       | 0h       | 0h       | 0h      | 0h        | 0h      | 0h      |
| 7        | 6        | 5        | 4        | 3       | 2         | 1       | 0       |
| PRIV_ID  | PRIV_ID  | PRIV_ID  | PRIV_ID  | PRIV_ID | PRIV_ID   | PRIV_ID | PRIV_ID |
| R        | R        | R        | R        | R       | R         | R       | R       |
| 0h       | 0h       | 0h       | 0h       | 0h      | 0h        | 0h      | 0h      |

## Table 14-3385. CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_DATA2 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                            |
|-------|-----------|--------|---------|--------------------------------------------------------|
| 31:28 | RESERVED  | NONE   | 0h      | Reserved                                               |
| 27:16 | ROUTEID   | R      | 0h      | Route ID. Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n  |
| 15:14 | RESERVED  | NONE   | 0h      | Reserved                                               |
| 13    | WRITE     | R      | 0h      | Write. Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n     |
| 12    | READ      | R      | 0h      | Read. Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n      |
| 11    | DEBUG     | R      | 0h      | Debug. Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n     |
| 10    | CACHEABLE | R      | 0h      | Cacheable. Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n |
| 9     | PRIV      | R      | 0h      | Priv. Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n      |
| 8     | SECURE    | R      | 0h      | Secure. Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n    |

<!-- image -->

<!-- image -->

## Table 14-3385. CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_DATA2 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                          |
|-------|---------|--------|---------|------------------------------------------------------|
| 7:0   | PRIV_ID | R      | 0h      | Priv ID. Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n |

## 14.1.9.2.8 CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_DATA3 Register

## 14.1.9.2.8.1 CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_DATA3 Register (Offset = 38h) [reset = 0h]

The Exception Logging Data 3 Register contains the fourth word of the data.

Return to Summary Table

Table 14-3386. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_MCASP0    | 0024 0038h         |

Figure 14-1681. CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_DATA3 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | BYTECNT  | BYTECNT  |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R        | R        |
|          |          |          |          |          |          | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| BYTECNT  | BYTECNT  | BYTECNT  | BYTECNT  | BYTECNT  | BYTECNT  | BYTECNT  | BYTECNT  |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-3387. CBASS\_MCASP\_ERR\_EXCEPTION\_LOGGING\_DATA3 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                             |
|-------|----------|--------|---------|---------------------------------------------------------|
| 31:10 | RESERVED | NONE   | 0h      | Reserved                                                |
| 9:0   | BYTECNT  | R      | 0h      | Byte count. Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.9.2.9 CBASS\_MCASP\_ERR\_ERR\_INTR\_RAW\_STAT Register

## 14.1.9.2.9.1 CBASS\_MCASP\_ERR\_ERR\_INTR\_RAW\_STAT Register (Offset = 50h) [reset = 0h]

Global Interrupt Raw Status Register

Return to Summary Table

## Table 14-3388. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_MCASP0    | 0024 0050h         |

## Figure 14-1682. CBASS\_MCASP\_ERR\_ERR\_INTR\_RAW\_STAT Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | INTR     |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TS   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-3389. CBASS\_MCASP\_ERR\_ERR\_INTR\_RAW\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                        |
|-------|----------|--------|---------|--------------------------------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                                           |
| 0     | INTR     | R/W1TS | 0h      | Level Interrupt status Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n |

## 14.1.9.2.10 CBASS\_MCASP\_ERR\_ERR\_INTR\_ENABLED\_STAT Register

## 14.1.9.2.10.1 CBASS\_MCASP\_ERR\_ERR\_INTR\_ENABLED\_STAT Register (Offset = 54h) [reset = 0h]

Global Interrupt Enabled Status Register

Return to Summary Table

## Table 14-3390. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_MCASP0    | 0024 0054h         |

Figure 14-1683. CBASS\_MCASP\_ERR\_ERR\_INTR\_ENABLED\_STAT Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24            |
|----------|----------|----------|----------|----------|----------|----------|---------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE          |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h            |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16            |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE          |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h            |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8             |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE          |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h            |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0             |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | ENABLED_INT R |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TC        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h            |

## Table 14-3391. CBASS\_MCASP\_ERR\_ERR\_INTR\_ENABLED\_STAT Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                |
|-------|--------------|--------|---------|----------------------------------------------------------------------------|
| 31:1  | RESERVED     | NONE   | 0h      | Reserved                                                                   |
| 0     | ENABLED_INTR | R/W1TC | 0h      | Level Enabled Interrupt status Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.9.2.11 CBASS\_MCASP\_ERR\_ERR\_INTR\_ENABLE\_SET Register

## 14.1.9.2.11.1 CBASS\_MCASP\_ERR\_ERR\_INTR\_ENABLE\_SET Register (Offset = 58h) [reset = 0h]

Interrupt Enable Set Register

Return to Summary Table

## Table 14-3392. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_MCASP0    | 0024 0058h         |

Figure 14-1684. CBASS\_MCASP\_ERR\_ERR\_INTR\_ENABLE\_SET Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24               |
|----------|----------|----------|----------|----------|----------|----------|------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED         |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE             |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h               |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16               |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED         |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE             |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h               |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8                |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED         |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE             |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h               |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0                |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | INTR_ENABLE _SET |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TS           |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h               |

## Table 14-3393. CBASS\_MCASP\_ERR\_ERR\_INTR\_ENABLE\_SET Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                               |
|-------|-----------------|--------|---------|---------------------------------------------------------------------------|
| 31:1  | RESERVED        | NONE   | 0h      | Reserved                                                                  |
| 0     | INTR_ENABLE_SET | R/W1TS | 0h      | Interrupt Enable Set Register Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n |

## 14.1.9.2.12 CBASS\_MCASP\_ERR\_ERR\_INTR\_ENABLE\_CLR Register

## 14.1.9.2.12.1 CBASS\_MCASP\_ERR\_ERR\_INTR\_ENABLE\_CLR Register (Offset = 5Ch) [reset = 0h]

Interrupt Enable Clear Register

Return to Summary Table

## Table 14-3394. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_MCASP0    | 0024 005Ch         |

Figure 14-1685. CBASS\_MCASP\_ERR\_ERR\_INTR\_ENABLE\_CLR Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24               |
|----------|----------|----------|----------|----------|----------|----------|------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED         |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE             |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h               |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16               |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED         |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE             |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h               |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8                |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED         |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE             |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h               |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0                |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | INTR_ENABLE _CLR |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TC           |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h               |

## Table 14-3395. CBASS\_MCASP\_ERR\_ERR\_INTR\_ENABLE\_CLR Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                 |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------|
| 31:1  | RESERVED        | NONE   | 0h      | Reserved                                                                    |
| 0     | INTR_ENABLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.9.2.13 CBASS\_MCASP\_ERR\_EOI Register

## 14.1.9.2.13.1 CBASS\_MCASP\_ERR\_EOI Register (Offset = 60h) [reset = 0h]

EOI Register

Return to Summary Table

## Table 14-3396. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_MCASP0    | 0024 0060h         |

## Figure 14-1686. CBASS\_MCASP\_ERR\_EOI Name Register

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
| EOI_WR   | EOI_WR   | EOI_WR   | EOI_WR   | EOI_WR   | EOI_WR   | EOI_WR   | EOI_WR   |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| EOI_WR   | EOI_WR   | EOI_WR   | EOI_WR   | EOI_WR   | EOI_WR   | EOI_WR   | EOI_WR   |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-3397. CBASS\_MCASP\_ERR\_EOI Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                              |
|-------|----------|--------|---------|----------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                 |
| 15:0  | EOI_WR   | R/W    | 0h      | EOI Register Reset Source: SCRP_clk2_32b_rst_mod_g_rst_n |