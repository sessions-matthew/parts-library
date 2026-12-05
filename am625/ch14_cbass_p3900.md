## 14.1.3 cbass

## cbass

## 14.1.3.1 cbass Summaries

## cbass Summaries

Table 14-2600. CBASS\_ERR Registers, Base Address=0472 0000h, Length=1024

| Offset   |   Length | Register Name                       | MCU_CBASS0 Physical Address   |
|----------|----------|-------------------------------------|-------------------------------|
| 0h       |       32 | CBASS_ERR_PID                       | 0472 0000h                    |
| 4h       |       32 | CBASS_ERR_DESTINATION_ID            | 0472 0004h                    |
| 24h      |       32 | CBASS_ERR_EXCEPTION_LOGGING_HEADER0 | 0472 0024h                    |
| 28h      |       32 | CBASS_ERR_EXCEPTION_LOGGING_HEADER1 | 0472 0028h                    |
| 2Ch      |       32 | CBASS_ERR_EXCEPTION_LOGGING_DATA0   | 0472 002Ch                    |
| 30h      |       32 | CBASS_ERR_EXCEPTION_LOGGING_DATA1   | 0472 0030h                    |
| 34h      |       32 | CBASS_ERR_EXCEPTION_LOGGING_DATA2   | 0472 0034h                    |
| 38h      |       32 | CBASS_ERR_EXCEPTION_LOGGING_DATA3   | 0472 0038h                    |
| 50h      |       32 | CBASS_ERR_ERR_INTR_RAW_STAT         | 0472 0050h                    |
| 54h      |       32 | CBASS_ERR_ERR_INTR_ENABLED_STAT     | 0472 0054h                    |
| 58h      |       32 | CBASS_ERR_ERR_INTR_ENABLE_SET       | 0472 0058h                    |
| 5Ch      |       32 | CBASS_ERR_ERR_INTR_ENABLE_CLR       | 0472 005Ch                    |
| 60h      |       32 | CBASS_ERR_EOI                       | 0472 0060h                    |

## Table 14-2601. CBASS\_ISC Registers, Base Address=4581 8000h, Length=1024

| Offset   |   Length | Register Name                                                 | MCU_CBASS0 Physical Address   |
|----------|----------|---------------------------------------------------------------|-------------------------------|
| 0h       |       32 | CBASS_ISC_IBLAZAR_MCU_0_VBUSP_M_ISC_REGION _0_CONTROL         | 4581 8000h                    |
| 10h      |       32 | CBASS_ISC_IBLAZAR_MCU_0_VBUSP_M_ISC_REGION _0_START_ADDRESS_L | 4581 8010h                    |
| 14h      |       32 | CBASS_ISC_IBLAZAR_MCU_0_VBUSP_M_ISC_REGION _0_START_ADDRESS_H | 4581 8014h                    |
| 18h      |       32 | CBASS_ISC_IBLAZAR_MCU_0_VBUSP_M_ISC_REGION _0_END_ADDRESS_L   | 4581 8018h                    |
| 1Ch      |       32 | CBASS_ISC_IBLAZAR_MCU_0_VBUSP_M_ISC_REGION _0_END_ADDRESS_H   | 4581 801Ch                    |
| 20h      |       32 | CBASS_ISC_IBLAZAR_MCU_0_VBUSP_M_ISC_REGION _DEF_CONTROL       | 4581 8020h                    |

## Table 14-2602. CBASS\_GLB Registers, Base Address=45B0 2000h, Length=1024

| Offset   |   Length | Register Name   | MCU_CBASS0 Physical Address   | WKUP_CBASS0 Physical Address   |
|----------|----------|-----------------|-------------------------------|--------------------------------|
| 0h       |       32 | CBASS_GLB_PID   | 45B0 2000h                    | 45B0 3000h                     |

## Table 14-2603. CBASS\_QOS Registers, Base Address=45D1 8000h, Length=1024

| Offset   |   Length | Register Name                         | MCU_CBASS0 Physical Address   | WKUP_CBASS0 Physical Address   |
|----------|----------|---------------------------------------|-------------------------------|--------------------------------|
| 100h     |       32 | CBASS_QOS_IBLAZAR_MCU_0_VBUSP_ M_MAP0 | 45D1 8100h                    | 45D1 4100h                     |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.3.2 cbass Registers

cbass Registers

## 14.1.3.2.1 CBASS\_ERR\_PID Register

## 14.1.3.2.1.1 CBASS\_ERR\_PID Register (Offset = 0h) [reset = 66000102h]

The Revision Register contains the major and minor revisions for the module.

Return to Summary Table

Table 14-2604. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_CBASS0      | 0472 0000h         |

## Figure 14-1296. CBASS\_ERR\_PID Name Register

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

## Table 14-2605. CBASS\_ERR\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                               |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | PID register scheme Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n                           |
| 29:28 | BU      | R      | 2h      | Business Unit: 10 = Processors Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n                |
| 27:16 | FUNC    | R      | 600h    | Module ID Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n                                     |
| 15:11 | RTL     | R      | 0h      | RTL revision. Will vary depending on release. Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n |
| 10:8  | MAJOR   | R      | 1h      | Major revision Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n                                |
| 7:6   | CUSTOM  | R      | 0h      | Custom Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n                                        |
| 5:0   | MINOR   | R      | 2h      | Minor revision Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n                                |

<!-- image -->

<!-- image -->

## 14.1.3.2.2 CBASS\_ERR\_DESTINATION\_ID Register

## 14.1.3.2.2.1 CBASS\_ERR\_DESTINATION\_ID Register (Offset = 4h) [reset = 0h]

The Destination ID Register defines the destination ID value for error messages.

Return to Summary Table

## Table 14-2606. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_CBASS0      | 0472 0004h         |

## Figure 14-1297. CBASS\_ERR\_DESTINATION\_ID Name Register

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

## Table 14-2607. CBASS\_ERR\_DESTINATION\_ID Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                     |
|-------|----------|--------|---------|-----------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                        |
| 7:0   | DEST_ID  | R/W    | 0h      | The destination ID. Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n |

## 14.1.3.2.3 CBASS\_ERR\_EXCEPTION\_LOGGING\_HEADER0 Register

## 14.1.3.2.3.1 CBASS\_ERR\_EXCEPTION\_LOGGING\_HEADER0 Register (Offset = 24h) [reset = 0h]

The Exception Logging Header 0 Register contains the first word of the header.

Return to Summary Table

Table 14-2608. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_CBASS0      | 0472 0024h         |

Figure 14-1298. CBASS\_ERR\_EXCEPTION\_LOGGING\_HEADER0 Name Register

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

## Table 14-2609. CBASS\_ERR\_EXCEPTION\_LOGGING\_HEADER0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                      |
|-------|---------|--------|---------|------------------------------------------------------------------|
| 31:24 | TYPE_F  | R      | 0h      | Type. 7 = CBASS. Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n     |
| 23:8  | SRC_ID  | R      | 0h      | Source ID. Always 0. Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n |
| 7:0   | DEST_ID | R      | 0h      | Destination ID. Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n      |

<!-- image -->

<!-- image -->

## 14.1.3.2.4 CBASS\_ERR\_EXCEPTION\_LOGGING\_HEADER1 Register

## 14.1.3.2.4.1 CBASS\_ERR\_EXCEPTION\_LOGGING\_HEADER1 Register (Offset = 28h) [reset = 0h]

The Exception Logging Header 1 Register contains the second word of the header.

Return to Summary Table

## Table 14-2610. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_CBASS0      | 0472 0028h         |

Figure 14-1299. CBASS\_ERR\_EXCEPTION\_LOGGING\_HEADER1 Name Register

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

## Table 14-2611. CBASS\_ERR\_EXCEPTION\_LOGGING\_HEADER1 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                               |
|-------|----------|--------|---------|---------------------------------------------------------------------------|
| 31:24 | GROUP    | R      | 0h      | Group. Always 0. Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n              |
| 23:16 | CODE     | R      | 0h      | Code. 0 = CBASS decode error. Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n |
| 15:0  | RESERVED | NONE   | 0h      | Reserved                                                                  |

## 14.1.3.2.5 CBASS\_ERR\_EXCEPTION\_LOGGING\_DATA0 Register

## 14.1.3.2.5.1 CBASS\_ERR\_EXCEPTION\_LOGGING\_DATA0 Register (Offset = 2Ch) [reset = 0h]

The Exception Logging Data 0 Register contains the first word of the data.

Return to Summary Table

Table 14-2612. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_CBASS0      | 0472 002Ch         |

Figure 14-1300. CBASS\_ERR\_EXCEPTION\_LOGGING\_DATA0 Name Register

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

## Table 14-2613. CBASS\_ERR\_EXCEPTION\_LOGGING\_DATA0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                        |
|-------|---------|--------|---------|--------------------------------------------------------------------|
| 31:0  | ADDR_L  | R      | 0h      | Address lower 32 bits. Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.1.3.2.6 CBASS\_ERR\_EXCEPTION\_LOGGING\_DATA1 Register

## 14.1.3.2.6.1 CBASS\_ERR\_EXCEPTION\_LOGGING\_DATA1 Register (Offset = 30h) [reset = 0h]

The Exception Logging Data 1 Register contains the second word of the data.

Return to Summary Table

## Table 14-2614. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_CBASS0      | 0472 0030h         |

## Figure 14-1301. CBASS\_ERR\_EXCEPTION\_LOGGING\_DATA1 Name Register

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

## Table 14-2615. CBASS\_ERR\_EXCEPTION\_LOGGING\_DATA1 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                        |
|-------|----------|--------|---------|--------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                           |
| 15:0  | ADDR_H   | R      | 0h      | Address upper 16 bits. Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n |

## 14.1.3.2.7 CBASS\_ERR\_EXCEPTION\_LOGGING\_DATA2 Register

## 14.1.3.2.7.1 CBASS\_ERR\_EXCEPTION\_LOGGING\_DATA2 Register (Offset = 34h) [reset = 0h]

The Exception Logging Data 2 Register contains the third word of the data.

Return to Summary Table

Table 14-2616. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_CBASS0      | 0472 0034h         |

Figure 14-1302. CBASS\_ERR\_EXCEPTION\_LOGGING\_DATA2 Name Register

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

## Table 14-2617. CBASS\_ERR\_EXCEPTION\_LOGGING\_DATA2 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                            |
|-------|-----------|--------|---------|--------------------------------------------------------|
| 31:28 | RESERVED  | NONE   | 0h      | Reserved                                               |
| 27:16 | ROUTEID   | R      | 0h      | Route ID. Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n  |
| 15:14 | RESERVED  | NONE   | 0h      | Reserved                                               |
| 13    | WRITE     | R      | 0h      | Write. Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n     |
| 12    | READ      | R      | 0h      | Read. Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n      |
| 11    | DEBUG     | R      | 0h      | Debug. Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n     |
| 10    | CACHEABLE | R      | 0h      | Cacheable. Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n |
| 9     | PRIV      | R      | 0h      | Priv. Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n      |
| 8     | SECURE    | R      | 0h      | Secure. Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n    |

<!-- image -->

<!-- image -->

## Table 14-2617. CBASS\_ERR\_EXCEPTION\_LOGGING\_DATA2 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                          |
|-------|---------|--------|---------|------------------------------------------------------|
| 7:0   | PRIV_ID | R      | 0h      | Priv ID. Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n |

## 14.1.3.2.8 CBASS\_ERR\_EXCEPTION\_LOGGING\_DATA3 Register

## 14.1.3.2.8.1 CBASS\_ERR\_EXCEPTION\_LOGGING\_DATA3 Register (Offset = 38h) [reset = 0h]

The Exception Logging Data 3 Register contains the fourth word of the data.

Return to Summary Table

Table 14-2618. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_CBASS0      | 0472 0038h         |

Figure 14-1303. CBASS\_ERR\_EXCEPTION\_LOGGING\_DATA3 Name Register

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

## Table 14-2619. CBASS\_ERR\_EXCEPTION\_LOGGING\_DATA3 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                             |
|-------|----------|--------|---------|---------------------------------------------------------|
| 31:10 | RESERVED | NONE   | 0h      | Reserved                                                |
| 9:0   | BYTECNT  | R      | 0h      | Byte count. Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.3.2.9 CBASS\_ERR\_ERR\_INTR\_RAW\_STAT Register

## 14.1.3.2.9.1 CBASS\_ERR\_ERR\_INTR\_RAW\_STAT Register (Offset = 50h) [reset = 0h]

Global Interrupt Raw Status Register

Return to Summary Table

## Table 14-2620. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_CBASS0      | 0472 0050h         |

## Figure 14-1304. CBASS\_ERR\_ERR\_INTR\_RAW\_STAT Name Register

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

## Table 14-2621. CBASS\_ERR\_ERR\_INTR\_RAW\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                        |
|-------|----------|--------|---------|--------------------------------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                                           |
| 0     | INTR     | R/W1TS | 0h      | Level Interrupt status Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n |

## 14.1.3.2.10 CBASS\_ERR\_ERR\_INTR\_ENABLED\_STAT Register

## 14.1.3.2.10.1 CBASS\_ERR\_ERR\_INTR\_ENABLED\_STAT Register (Offset = 54h) [reset = 0h]

Global Interrupt Enabled Status Register

Return to Summary Table

## Table 14-2622. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_CBASS0      | 0472 0054h         |

## Figure 14-1305. CBASS\_ERR\_ERR\_INTR\_ENABLED\_STAT Name Register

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

## Table 14-2623. CBASS\_ERR\_ERR\_INTR\_ENABLED\_STAT Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                |
|-------|--------------|--------|---------|----------------------------------------------------------------------------|
| 31:1  | RESERVED     | NONE   | 0h      | Reserved                                                                   |
| 0     | ENABLED_INTR | R/W1TC | 0h      | Level Enabled Interrupt status Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.3.2.11 CBASS\_ERR\_ERR\_INTR\_ENABLE\_SET Register

## 14.1.3.2.11.1 CBASS\_ERR\_ERR\_INTR\_ENABLE\_SET Register (Offset = 58h) [reset = 0h]

Interrupt Enable Set Register

Return to Summary Table

## Table 14-2624. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_CBASS0      | 0472 0058h         |

## Figure 14-1306. CBASS\_ERR\_ERR\_INTR\_ENABLE\_SET Name Register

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

## Table 14-2625. CBASS\_ERR\_ERR\_INTR\_ENABLE\_SET Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                               |
|-------|-----------------|--------|---------|---------------------------------------------------------------------------|
| 31:1  | RESERVED        | NONE   | 0h      | Reserved                                                                  |
| 0     | INTR_ENABLE_SET | R/W1TS | 0h      | Interrupt Enable Set Register Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n |

## 14.1.3.2.12 CBASS\_ERR\_ERR\_INTR\_ENABLE\_CLR Register

## 14.1.3.2.12.1 CBASS\_ERR\_ERR\_INTR\_ENABLE\_CLR Register (Offset = 5Ch) [reset = 0h]

Interrupt Enable Clear Register

Return to Summary Table

## Table 14-2626. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_CBASS0      | 0472 005Ch         |

## Figure 14-1307. CBASS\_ERR\_ERR\_INTR\_ENABLE\_CLR Name Register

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

## Table 14-2627. CBASS\_ERR\_ERR\_INTR\_ENABLE\_CLR Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                 |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------|
| 31:1  | RESERVED        | NONE   | 0h      | Reserved                                                                    |
| 0     | INTR_ENABLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.1.3.2.13 CBASS\_ERR\_EOI Register

## 14.1.3.2.13.1 CBASS\_ERR\_EOI Register (Offset = 60h) [reset = 0h]

EOI Register

Return to Summary Table

## Table 14-2628. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_CBASS0      | 0472 0060h         |

## Figure 14-1308. CBASS\_ERR\_EOI Name Register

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

## Table 14-2629. CBASS\_ERR\_EOI Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                              |
|-------|----------|--------|---------|----------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                 |
| 15:0  | EOI_WR   | R/W    | 0h      | EOI Register Reset Source: SCRP_32b_clk2_rst_mod_g_rst_n |

## 14.1.3.2.14 CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_0\_CONTROL Register

## 14.1.3.2.14.1 CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_0\_CONTROL Register (Offset = 0h) [reset = 6400h]

The ISC Region 0 Control Register defines the control fields for the initiator Iblazar\_mcu\_0.vbusp\_m region 0 ISC.

Return to Summary Table

Table 14-2630. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_CBASS0      | 4581 8000h         |

Figure 14-1309. CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_0\_CONTROL Name Register

| 31       | 30       | 29       | 28       | 27      | 26      | 25      | 24      |
|----------|----------|----------|----------|---------|---------|---------|---------|
| RESERVED | RESERVED | RESERVED | RESERVED | NOPRIV  | NOPRIV  | PRIV    | PRIV    |
| NONE     | NONE     | NONE     | NONE     | R/W     | R/W     | R/W     | R/W     |
| 0h       | 0h       | 0h       | 0h       | 0h      | 0h      | 0h      | 0h      |
| 23       | 22       | 21       | 20       | 19      | 18      | 17      | 16      |
| RESERVED | RESERVED | PASS     | NONSEC   | SEC     | SEC     | SEC     | SEC     |
| NONE     | NONE     | R/W      | R/W      | R/W     | R/W     | R/W     | R/W     |
| 0h       | 0h       | 0h       | 0h       | 0h      | 0h      | 0h      | 0h      |
| 15       | 14       | 13       | 12       | 11      | 10      | 9       | 8       |
| PRIV_ID  | PRIV_ID  | PRIV_ID  | PRIV_ID  | PRIV_ID | PRIV_ID | PRIV_ID | PRIV_ID |
| R/W      | R/W      | R/W      | R/W      | R/W     | R/W     | R/W     | R/W     |
| 64h      | 64h      | 64h      | 64h      | 64h     | 64h     | 64h     | 64h     |
| 7        | 6        | 5        | 4        | 3       | 2       | 1       | 0       |
| RESERVED | DEF      | CH_MODE  | LOCK     | ENABLE  | ENABLE  | ENABLE  | ENABLE  |
| NONE     | R        | R/W      | R/W1TS   | R/W     | R/W     | R/W     | R/W     |
| 0h       | 0h       | 0h       | 0h       | 0h      | 0h      | 0h      | 0h      |

Table 14-2631. CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_0\_CONTROL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                         |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------|
| 31:28 | RESERVED | NONE   | 0h      | Reserved                                                                                                                            |
| 27:26 | NOPRIV   | R/W    | 0h      | Clear output priv attribute. If each bit is set then the outgoing priv bit is cleared. Reset Source: domain_default_rst_mod_g_rst_n |
| 25:24 | PRIV     | R/W    | 0h      | Set outgoing priv attribute. If each bit is set then the outgoing priv bit is set. Reset Source: domain_default_rst_mod_g_rst_n     |
| 23:22 | RESERVED | NONE   | 0h      | Reserved                                                                                                                            |
| 21    | PASS     | R/W    | 0h      | No privID replacement, pass through value. Reset Source: domain_default_rst_mod_g_rst_n                                             |
| 20    | NONSEC   | R/W    | 0h      | Make outgoing non-secure. Reset Source: domain_default_rst_mod_g_rst_n                                                              |
| 19:16 | SEC      | R/W    | 0h      | Make outgoing secure. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                          |
| 15:8  | PRIV_ID  | R/W    | 64h     | Priv ID. Reset Source: domain_default_rst_mod_g_rst_n                                                                               |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-2631. CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_0\_CONTROL Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                         |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 7     | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                            |
| 6     | DEF      | R      | 0h      | Default region indication. The default region is used when all other regions do not match. Reset Source: domain_default_rst_mod_g_rst_n                             |
| 5     | CH_MODE  | R/W    | 0h      | Enable channel mode to match region to a chanid value. Otherwise use address mode to match region to an address range. Reset Source: domain_default_rst_mod_g_rst_n |
| 4     | LOCK     | R/W1TS | 0h      | Lock region. Once set the region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                            |
| 3:0   | ENABLE   | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                 |

Table 14-2632. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_CBASS0      | 4581 8010h         |

Figure 14-1310. CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_0\_START\_ADDRESS\_L Name Register

| 31              | 30              | 29                     | 28                       | 27              | 26              | 25              | 24              |
|-----------------|-----------------|------------------------|--------------------------|-----------------|-----------------|-----------------|-----------------|
| START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L        | START_ADDRESS_L          | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L |
| 22              | 22              | 22                     | 22                       | 22              | 22              | 22              | 22              |
| 21              | 21              | 21                     | 21                       | 21              | 21              | 21              | 21              |
| 23 20 15        | 19              | 18                     | 17                       | 16              | START_ADDRESS_L | R/W 0h 14       | 13              |
| 12              | 12              | 12                     | 12                       | 12              | 12              | 12              | 12              |
| 11              | 11              | 11                     | 11                       | 11              | 11              | 11              | 11              |
| 10              | 10              | 10                     | 10                       | 10              | 10              | 10              | 10              |
| 9               | 8 3             | START_ADDRESS_L R/W 0h | START_ADDRESS_LSB R/W 0h | 7               | 6               | 5               | 4 0             |
|                 |                 |                        |                          | 2               | 2               | 2               | 2               |
|                 |                 |                        |                          | 1               | 1               | 1               | 1               |
|                 |                 |                        |                          | 0h              | 0h              | 0h              | 0h              |

Table 14-2633. CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_0\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                                                                   |
|-------|-------------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 11:0  | START_ADDRESS_LSB | R/W    | 0h      | Start address bits 11 to 0 must be 0 as address must be 4KB aligned in address mode. Can also be channel number in channel mode. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

14.1.3.2.15 CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_0\_START\_ADDRESS\_L Register

## 14.1.3.2.15.1 CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_0\_START\_ADDRESS\_L Register (Offset = 10h) [reset = 0h]

The ISC Region 0 Start Address Low Register defines the start address bits 31 to 0 for the initiator Iblazar\_mcu\_0.vbusp\_m region 0 ISC.

Return to Summary Table

<!-- image -->

14.1.3.2.16 CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_0\_START\_ADDRESS\_H Register

## 14.1.3.2.16.1 CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_0\_START\_ADDRESS\_H Register (Offset = 14h) [reset = 0h]

The ISC Region 0 Start Address High Register defines the start address bits 47 to 32 for the initiator Iblazar\_mcu\_0.vbusp\_m region 0 ISC.

Return to Summary Table

Table 14-2634. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_CBASS0      | 4581 8014h         |

## Figure 14-1311. CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_0\_START\_ADDRESS\_H Name Register

| 31              | 30              | 29              | 28              | 27              | 26              | 25              | 24              |
|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|
| RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        |
| NONE            | NONE            | NONE            | NONE            | NONE            | NONE            | NONE            | NONE            |
| 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 23              | 22              | 21              | 20              | 19              | 18              | 17              | 16              |
| RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        | RESERVED        |
| NONE            | NONE            | NONE            | NONE            | NONE            | NONE            | NONE            | NONE            |
| 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 15              | 14              | 13              | 12              | 11              | 10              | 9               | 8               |
| START_ADDRESS_H | START_ADDRESS_H | START_ADDRESS_H | START_ADDRESS_H | START_ADDRESS_H | START_ADDRESS_H | START_ADDRESS_H | START_ADDRESS_H |
| R/W             | R/W             | R/W             | R/W             | R/W             | R/W             | R/W             | R/W             |
| 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 7               | 6               | 5               | 4               | 3               | 2               | 1               | 0               |
| START_ADDRESS_H | START_ADDRESS_H | START_ADDRESS_H | START_ADDRESS_H | START_ADDRESS_H | START_ADDRESS_H | START_ADDRESS_H | START_ADDRESS_H |
| R/W             | R/W             | R/W             | R/W             | R/W             | R/W             | R/W             | R/W             |
| 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |

## Table 14-2635. CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_0\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                               |
|-------|-----------------|--------|---------|---------------------------------------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                                                  |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32. Reset Source: domain_default_rst_mod_g_rst_n |

Table 14-2636. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_CBASS0      | 4581 8018h         |

## Figure 14-1312. CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_0\_END\_ADDRESS\_L Name Register

| 31            | 30            | 29            | 28                     | 27            | 26            | 25            | 24            |
|---------------|---------------|---------------|------------------------|---------------|---------------|---------------|---------------|
| END_ADDRESS_L | END_ADDRESS_L | END_ADDRESS_L | END_ADDRESS_L          | END_ADDRESS_L | END_ADDRESS_L | END_ADDRESS_L | END_ADDRESS_L |
| 22            | 22            | 22            | 22                     | 22            | 22            | 22            | 22            |
| 21            | 21            | 21            | 21                     | 21            | 21            | 21            | 21            |
| 23 20 15      | 19            | 18            | 17                     | 16            | END_ADDRESS_L | R/W 0h 14     | 13            |
| 12            | 12            | 12            | 12                     | 12            | 12            | 12            | 12            |
| 11            | 11            | 11            | 11                     | 11            | 11            | 11            | 11            |
| 10            | 10            | 10            | 10                     | 10            | 10            | 10            | 10            |
| 9 R/W 0h      | 8 3           | END_ADDRESS_L | END_ADDRESS_LSB R FFFh | 7             | 6             | 5             | 4 0           |
|               |               |               |                        | 2             | 2             | 2             | 2             |
|               |               |               |                        | 1             | 1             | 1             | 1             |
|               |               |               |                        | FFFh          | FFFh          | FFFh          | FFFh          |

Table 14-2637. CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_0\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                            |
|-------|-----------------|--------|---------|------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Reset Source: domain_default_rst_mod_g_rst_n                        |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to Fs as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

14.1.3.2.17 CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_0\_END\_ADDRESS\_L Register

## 14.1.3.2.17.1 CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_0\_END\_ADDRESS\_L Register (Offset = 18h) [reset = FFFh]

The ISC Region 0 End Address Low Register defines the end included address bits 31 to 0 for the initiator Iblazar\_mcu\_0.vbusp\_m region 0 ISC.

Return to Summary Table

<!-- image -->

14.1.3.2.18 CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_0\_END\_ADDRESS\_H Register

## 14.1.3.2.18.1 CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_0\_END\_ADDRESS\_H Register (Offset = 1Ch) [reset = 0h]

The ISC Region 0 End Address High Register defines the end address bits 47 to 32 for the initiator Iblazar\_mcu\_0.vbusp\_m region 0 ISC.

Return to Summary Table

Table 14-2638. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_CBASS0      | 4581 801Ch         |

## Figure 14-1313. CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_0\_END\_ADDRESS\_H Name Register

| 31            | 30            | 29            | 28            | 27            | 26            | 25            | 24            |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|
| RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      |
| NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 23            | 22            | 21            | 20            | 19            | 18            | 17            | 16            |
| RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      |
| NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 15            | 14            | 13            | 12            | 11            | 10            | 9             | 8             |
| END_ADDRESS_H | END_ADDRESS_H | END_ADDRESS_H | END_ADDRESS_H | END_ADDRESS_H | END_ADDRESS_H | END_ADDRESS_H | END_ADDRESS_H |
| R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 7             | 6             | 5             | 4             | 3             | 2             | 1             | 0             |
| END_ADDRESS_H | END_ADDRESS_H | END_ADDRESS_H | END_ADDRESS_H | END_ADDRESS_H | END_ADDRESS_H | END_ADDRESS_H | END_ADDRESS_H |
| R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           | R/W           |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |

## Table 14-2639. CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_0\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                                             |
|-------|---------------|--------|---------|-------------------------------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                                                |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32. Reset Source: domain_default_rst_mod_g_rst_n |

14.1.3.2.19 CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_DEF\_CONTROL Register

## 14.1.3.2.19.1 CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_DEF\_CONTROL Register (Offset = 20h) [reset = 644Ah]

The ISC Default Region Control Register defines the control fields for the initiator Iblazar\_mcu\_0.vbusp\_m region 1 ISC.

Return to Summary Table

Table 14-2640. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_CBASS0      | 4581 8020h         |

Figure 14-1314. CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_DEF\_CONTROL Name Register

| 31       | 30       | 29       | 28       | 27      | 26      | 25      | 24      |
|----------|----------|----------|----------|---------|---------|---------|---------|
| RESERVED | RESERVED | RESERVED | RESERVED | NOPRIV  | NOPRIV  | PRIV    | PRIV    |
| NONE     | NONE     | NONE     | NONE     | R/W     | R/W     | R/W     | R/W     |
| 0h       | 0h       | 0h       | 0h       | 0h      | 0h      | 0h      | 0h      |
| 23       | 22       | 21       | 20       | 19      | 18      | 17      | 16      |
| RESERVED | RESERVED | PASS     | NONSEC   | SEC     | SEC     | SEC     | SEC     |
| NONE     | NONE     | R/W      | R/W      | R/W     | R/W     | R/W     | R/W     |
| 0h       | 0h       | 0h       | 0h       | 0h      | 0h      | 0h      | 0h      |
| 15       | 14       | 13       | 12       | 11      | 10      | 9       | 8       |
| PRIV_ID  | PRIV_ID  | PRIV_ID  | PRIV_ID  | PRIV_ID | PRIV_ID | PRIV_ID | PRIV_ID |
| R/W      | R/W      | R/W      | R/W      | R/W     | R/W     | R/W     | R/W     |
| 64h      | 64h      | 64h      | 64h      | 64h     | 64h     | 64h     | 64h     |
| 7        | 6        | 5        | 4        | 3       | 2       | 1       | 0       |
| RESERVED | DEF      | CH_MODE  | LOCK     | ENABLE  | ENABLE  | ENABLE  | ENABLE  |
| NONE     | R        | R        | R/W1TS   | R       | R       | R       | R       |
| 0h       | 1h       | 0h       | 0h       | Ah      | Ah      | Ah      | Ah      |

Table 14-2641. CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_DEF\_CONTROL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                      |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:28 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                         |
| 27:26 | NOPRIV   | R/W    | 0h      | Clear output priv attribute. If each bit is set then the outgoing priv bit is cleared, else the bit is unchanged. Do not set both priv and nopriv for the same bit. Reset Source: domain_default_rst_mod_g_rst_n |
| 25:24 | PRIV     | R/W    | 0h      | Set outgoing priv attribute. If each bit is set then the outgoing priv bit is set, else the bit is unchanged. Do not set both priv and nopriv for the same bit. Reset Source: domain_default_rst_mod_g_rst_n     |
| 23:22 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                         |
| 21    | PASS     | R/W    | 0h      | No privID replacement. A value of 1 will pass through privid value. A value of 0 will replace privid with priv_id field value. Reset Source: domain_default_rst_mod_g_rst_n                                      |
| 20    | NONSEC   | R/W    | 0h      | Make outgoing non-secure. A value of 1 forces secure clear, others do nothing. Do not set both sec and nonsec. Reset Source: domain_default_rst_mod_g_rst_n                                                      |

<!-- image -->

<!-- image -->

## Table 14-2641. CBASS\_ISC\_IBLAZAR\_MCU\_0\_VBUSP\_M\_ISC\_REGION\_DEF\_CONTROL Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                         |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 19:16 | SEC      | R/W    | 0h      | Make outgoing secure. A value of 0xA forces secure set, others do nothing. Do not set both sec and nonsec. Reset Source: domain_default_rst_mod_g_rst_n             |
| 15:8  | PRIV_ID  | R/W    | 64h     | Priv ID value to use if pass is 0. Reset Source: domain_default_rst_mod_g_rst_n                                                                                     |
| 7     | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                            |
| 6     | DEF      | R      | 1h      | Default region indication. The default region is used when all other regions do not match. Reset Source: domain_default_rst_mod_g_rst_n                             |
| 5     | CH_MODE  | R      | 0h      | Enable channel mode to match region to a chanid value. Otherwise use address mode to match region to an address range. Reset Source: domain_default_rst_mod_g_rst_n |
| 4     | LOCK     | R/W1TS | 0h      | Lock region. Once set, the region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 3:0   | ENABLE   | R      | Ah      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                 |

## 14.1.3.2.20 CBASS\_GLB\_PID Register

## 14.1.3.2.20.1 CBASS\_GLB\_PID Register (Offset = 0h) [reset = 66000102h]

The Revision Register contains the major and minor revisions for the module.

Return to Summary Table

Table 14-2642. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_CBASS0      | 45B0 2000h         |
| WKUP_CBASS0     | 45B0 3000h         |

## Figure 14-1315. CBASS\_GLB\_PID Name Register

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

## Table 14-2643. CBASS\_GLB\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | PID register scheme Reset Source: domain_default_rst_mod_g_rst_n                           |
| 29:28 | BU      | R      | 2h      | Business Unit: 10 = Processors Reset Source: domain_default_rst_mod_g_rst_n                |
| 27:16 | FUNC    | R      | 600h    | Module ID Reset Source: domain_default_rst_mod_g_rst_n                                     |
| 15:11 | RTL     | R      | 0h      | RTL revision. Will vary depending on release. Reset Source: domain_default_rst_mod_g_rst_n |
| 10:8  | MAJOR   | R      | 1h      | Major revision Reset Source: domain_default_rst_mod_g_rst_n                                |
| 7:6   | CUSTOM  | R      | 0h      | Custom Reset Source: domain_default_rst_mod_g_rst_n                                        |
| 5:0   | MINOR   | R      | 2h      | Minor revision Reset Source: domain_default_rst_mod_g_rst_n                                |

<!-- image -->

<!-- image -->

## 14.1.3.2.21 CBASS\_QOS\_IBLAZAR\_MCU\_0\_VBUSP\_M\_MAP0 Register

## 14.1.3.2.21.1 CBASS\_QOS\_IBLAZAR\_MCU\_0\_VBUSP\_M\_MAP0 Register (Offset = 100h) [reset = 7000h]

The Map Register defines the fields for the initiator Iblazar\_mcu\_0.vbusp\_m per channel.

Return to Summary Table

## Table 14-2644. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCU_CBASS0      | 45D1 8100h         |
| WKUP_CBASS0     | 45D1 4100h         |

## Figure 14-1316. CBASS\_QOS\_IBLAZAR\_MCU\_0\_VBUSP\_M\_MAP0 Name Register

| 31       | 30        | 29        | 28        | 27       | 26       | 25       | 24       |
|----------|-----------|-----------|-----------|----------|----------|----------|----------|
| RESERVED | RESERVED  | RESERVED  | RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE      | NONE      | NONE      | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h        | 0h        | 0h        | 0h       | 0h       | 0h       | 0h       |
| 23       | 22        | 21        | 20        | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED  | RESERVED  | RESERVED  | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE      | NONE      | NONE      | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h        | 0h        | 0h        | 0h       | 0h       | 0h       | 0h       |
| 15       | 14        | 13        | 12        | 11       | 10       | 9        | 8        |
| RESERVED | EPRIORITY | EPRIORITY | EPRIORITY | ASEL     | ASEL     | ASEL     | ASEL     |
| NONE     | R/W       | R/W       | R/W       | R/W      | R/W      | R/W      | R/W      |
| 0h       | 7h        | 7h        | 7h        | 0h       | 0h       | 0h       | 0h       |
| 7        | 6         | 5         | 4         | 3        | 2        | 1        | 0        |
| RESERVED | RESERVED  | RESERVED  | RESERVED  |          |          |          |          |
| NONE     | NONE      | NONE      | NONE      |          |          |          |          |
| 0h       | 0h        | 0h        | 0h        | 0h       | 0h       | 0h       | 0h       |

## Table 14-2645. CBASS\_QOS\_IBLAZAR\_MCU\_0\_VBUSP\_M\_MAP0 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|-------|-----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:15 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| 14:12 | EPRIORITY | R/W    | 7h      | epriority signal for channel N. This is the strict priority arbitration priority at the destination Reset Source: domain_default_rst_mod_g_rst_n                                                                                                                                                                                                                                                                                                                                       |
| 11:8  | ASEL      | R/W    | 0h      | Only used for PCIe, and cache coherency with A53 ACP. So traffic to MSRAM or DDR with asel set to below values will be routed via A53 cache controller. ASEL=0 &#124; normal ASEL=1 &#124; PCIe address space for the entire address ASEL=14 &#124; W &#124; cause L2 cache allocation: for cache warming feature ASEL=14 &#124; R &#124; does not cause L2 cache allocation ASEL=15 &#124; R/W &#124; does not cause L2 cache allocation Reset Source: domain_default_rst_mod_g_rst_n |
| 7:3   | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |