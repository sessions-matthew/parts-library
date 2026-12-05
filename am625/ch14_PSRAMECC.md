<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.5.2 PSRAMECC

PSRAMECC

14.5.2.1 PSRAMECC Summaries

## PSRAMECC Summaries

## Table 14-10281. PSRAMECC\_RAM Registers, Base Address=0000 0000h, Length=1024

| Offset   |   Length | Register Name          | PSRAMECC0 Physical Address   |
|----------|----------|------------------------|------------------------------|
| 0h       |       32 | PSRAMECC_RAM_RAM_REG_J | 0000 0000h + formula         |

## Table 14-10282. ECC\_AGGR Registers, Base Address=0070 0000h, Length=1024

| Offset   |   Length | Register Name                | PSRAMECC0 Physical Address   |
|----------|----------|------------------------------|------------------------------|
| 0h       |       32 | ECC_AGGR_REV                 | 0070 0000h                   |
| 8h       |       32 | ECC_AGGR_VECTOR              | 0070 0008h                   |
| Ch       |       32 | ECC_AGGR_STAT                | 0070 000Ch                   |
| 10h      |       32 | ECC_AGGR_RESERVED_SVBUS_J    | 0070 0010h + formula         |
| 3Ch      |       32 | ECC_AGGR_SEC_EOI_REG         | 0070 003Ch                   |
| 40h      |       32 | ECC_AGGR_SEC_STATUS_REG0     | 0070 0040h                   |
| 80h      |       32 | ECC_AGGR_SEC_ENABLE_SET_REG0 | 0070 0080h                   |
| C0h      |       32 | ECC_AGGR_SEC_ENABLE_CLR_REG0 | 0070 00C0h                   |
| 13Ch     |       32 | ECC_AGGR_DED_EOI_REG         | 0070 013Ch                   |
| 140h     |       32 | ECC_AGGR_DED_STATUS_REG0     | 0070 0140h                   |
| 180h     |       32 | ECC_AGGR_DED_ENABLE_SET_REG0 | 0070 0180h                   |
| 1C0h     |       32 | ECC_AGGR_DED_ENABLE_CLR_REG0 | 0070 01C0h                   |
| 200h     |       32 | ECC_AGGR_AGGR_ENABLE_SET     | 0070 0200h                   |
| 204h     |       32 | ECC_AGGR_AGGR_ENABLE_CLR     | 0070 0204h                   |
| 208h     |       32 | ECC_AGGR_AGGR_STATUS_SET     | 0070 0208h                   |
| 20Ch     |       32 | ECC_AGGR_AGGR_STATUS_CLR     | 0070 020Ch                   |

14.5.2.2 PSRAMECC Registers

PSRAMECC Registers

## 14.5.2.2.1 PSRAMECC\_RAM\_RAM\_REG\_j Register

## 14.5.2.2.1.1 PSRAMECC\_RAM\_RAM\_REG\_j Register (Offset = 0h) [reset = 0h]

The RAM memory words provide memory mapped random access data storage.

Return to Summary Table

Table 14-10283. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| PSRAMECC0       | 0000 0000h + formula |

## Figure 14-5088. PSRAMECC\_RAM\_RAM\_REG\_j Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| BYTE3 | BYTE3 | BYTE3 | BYTE3 | BYTE3 | BYTE3 | BYTE3 | BYTE3 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| BYTE2 | BYTE2 | BYTE2 | BYTE2 | BYTE2 | BYTE2 | BYTE2 | BYTE2 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| BYTE1 | BYTE1 | BYTE1 | BYTE1 | BYTE1 | BYTE1 | BYTE1 | BYTE1 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| BYTE0 | BYTE0 | BYTE0 | BYTE0 | BYTE0 | BYTE0 | BYTE0 | BYTE0 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-10284. PSRAMECC\_RAM\_RAM\_REG\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                       |
|-------|---------|--------|---------|---------------------------------------------------|
| 31:24 | BYTE3   | R/W    | 0h      | This is the MS byte Reset Source: rst_mod_g_rst_n |
| 23:16 | BYTE2   | R/W    | 0h      | This is the UM byte Reset Source: rst_mod_g_rst_n |
| 15:8  | BYTE1   | R/W    | 0h      | This is the LM byte Reset Source: rst_mod_g_rst_n |
| 7:0   | BYTE0   | R/W    | 0h      | This is the LS byte Reset Source: rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.5.2.2.2 ECC\_AGGR\_REV Register

## 14.5.2.2.2.1 ECC\_AGGR\_REV Register (Offset = 0h) [reset = 66A02A01h]

Revision parameters

Return to Summary Table

## Table 14-10285. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC0       | 0070 0000h         |

## Figure 14-5089. ECC\_AGGR\_REV Name Register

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

## Table 14-10286. ECC\_AGGR\_REV Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description    |
|-------|-----------|--------|---------|----------------|
| 31:30 | SCHEME    | R      | 1h      | Scheme         |
| 29:28 | BU        | R      | 2h      | bu             |
| 27:16 | MODULE_ID | R      | 6A0h    | Module ID      |
| 15:11 | REVRTL    | R      | 5h      | RTL version    |
| 10:8  | REVMAJ    | R      | 2h      | Major version  |
| 7:6   | CUSTOM    | R      | 0h      | Custom version |
| 5:0   | REVMIN    | R      | 1h      | Minor version  |

## 14.5.2.2.3 ECC\_AGGR\_VECTOR Register

## 14.5.2.2.3.1 ECC\_AGGR\_VECTOR Register (Offset = 8h) [reset = 0h]

ECC Vector Register

Return to Summary Table

## Table 14-10287. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC0       | 0070 0008h         |

## Figure 14-5090. ECC\_AGGR\_VECTOR Name Register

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

## Table 14-10288. ECC\_AGGR\_VECTOR Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                                                                    |
|-------|------------------|--------|---------|------------------------------------------------------------------------------------------------|
| 31:25 | RESERVED         | NONE   | 0h      | Reserved                                                                                       |
| 24    | RD_SVBUS_DONE    | R/W1TC | 0h      | Status to indicate if read on serial VBUS is complete, write of any value will clear this bit. |
| 23:16 | RD_SVBUS_ADDRESS | R/W    | 0h      | Read address                                                                                   |
| 15    | RD_SVBUS         | R/W1TS | 0h      | Write 1 to trigger a read on the serial VBUS                                                   |
| 14:11 | RESERVED         | NONE   | 0h      | Reserved                                                                                       |
| 10:0  | ECC_VECTOR       | R/W    | 0h      | Value written to select the corresponding ECC RAM for control or status                        |

<!-- image -->

<!-- image -->

## 14.5.2.2.4 ECC\_AGGR\_STAT Register

## 14.5.2.2.4.1 ECC\_AGGR\_STAT Register (Offset = Ch) [reset = 1h]

Misc Status

Return to Summary Table

## Table 14-10289. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC0       | 0070 000Ch         |

## Figure 14-5091. ECC\_AGGR\_STAT Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |          | NUM_RAMS |          |
|          |          | NONE     |          |          |          | R        |          |
|          |          | 0h       |          |          |          | 1h       |          |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 1h       | 1h       | 1h       | 1h       | 1h       | 1h       | 1h       | 1h       |

## Table 14-10290. ECC\_AGGR\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                 |
|-------|----------|--------|---------|-------------------------------------------------------------|
| 31:11 | RESERVED | NONE   | 0h      | Reserved                                                    |
| 10:0  | NUM_RAMS | R      | 1h      | Indicates the number of RAMS serviced by the ECC aggregator |

## 14.5.2.2.5 ECC\_AGGR\_RESERVED\_SVBUS\_j Register

## 14.5.2.2.5.1 ECC\_AGGR\_RESERVED\_SVBUS\_j Register (Offset = 10h) [reset = 0h]

Reference other documents that contain the ECC RAM wrapper and EDC controller serial vbus register sets.

Return to Summary Table

## Table 14-10291. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| PSRAMECC0       | 0070 0010h + formula |

## Figure 14-5092. ECC\_AGGR\_RESERVED\_SVBUS\_j Name Register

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

## Table 14-10292. ECC\_AGGR\_RESERVED\_SVBUS\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description               |
|-------|---------|--------|---------|---------------------------|
| 31:0  | DATA    | R/W    | 0h      | Serial VBUS register data |

<!-- image -->

<!-- image -->

## 14.5.2.2.6 ECC\_AGGR\_SEC\_EOI\_REG Register

## 14.5.2.2.6.1 ECC\_AGGR\_SEC\_EOI\_REG Register (Offset = 3Ch) [reset = 0h]

EOI Register

Return to Summary Table

## Table 14-10293. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC0       | 0070 003Ch         |

## Figure 14-5093. ECC\_AGGR\_SEC\_EOI\_REG Name Register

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

## Table 14-10294. ECC\_AGGR\_SEC\_EOI\_REG Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved      |
| 0     | EOI_WR   | R/W1TS | 0h      | EOI Register  |

## 14.5.2.2.7 ECC\_AGGR\_SEC\_STATUS\_REG0 Register

## 14.5.2.2.7.1 ECC\_AGGR\_SEC\_STATUS\_REG0 Register (Offset = 40h) [reset = 0h]

Interrupt Status Register 0

Return to Summary Table

Table 14-10295. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC0       | 0070 0040h         |

## Figure 14-5094. ECC\_AGGR\_SEC\_STATUS\_REG0 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SRAM_PEND |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TS    |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h        |

## Table 14-10296. ECC\_AGGR\_SEC\_STATUS\_REG0 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                            |
|-------|-----------|--------|---------|----------------------------------------|
| 31:1  | RESERVED  | NONE   | 0h      | Reserved                               |
| 0     | SRAM_PEND | R/W1TS | 0h      | Interrupt Pending Status for sram_pend |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.5.2.2.8 ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register

## 14.5.2.2.8.1 ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register (Offset = 80h) [reset = 0h]

Interrupt Enable Set Register 0

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC0       | 0070 0080h         |

## Table 14-10297. Instance Table

## Figure 14-5095. ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SRAM_ENABL E_SET |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TS           |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h               |

## Table 14-10298. ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                 |
|-------|-----------------|--------|---------|---------------------------------------------|
| 31:1  | RESERVED        | NONE   | 0h      | Reserved                                    |
| 0     | SRAM_ENABLE_SET | R/W1TS | 0h      | Interrupt Enable Set Register for sram_pend |

## 14.5.2.2.9 ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register

## 14.5.2.2.9.1 ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register (Offset = C0h) [reset = 0h]

Interrupt Enable Clear Register 0

Return to Summary Table

Table 14-10299. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC0       | 0070 00C0h         |

## Figure 14-5096. ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SRAM_ENABL E_CLR |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TC           |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h               |

## Table 14-10300. ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                   |
|-------|-----------------|--------|---------|-----------------------------------------------|
| 31:1  | RESERVED        | NONE   | 0h      | Reserved                                      |
| 0     | SRAM_ENABLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for sram_pend |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.5.2.2.10 ECC\_AGGR\_DED\_EOI\_REG Register

## 14.5.2.2.10.1 ECC\_AGGR\_DED\_EOI\_REG Register (Offset = 13Ch) [reset = 0h]

EOI Register

Return to Summary Table

## Table 14-10301. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC0       | 0070 013Ch         |

## Figure 14-5097. ECC\_AGGR\_DED\_EOI\_REG Name Register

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

## Table 14-10302. ECC\_AGGR\_DED\_EOI\_REG Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved      |
| 0     | EOI_WR   | R/W1TS | 0h      | EOI Register  |

## 14.5.2.2.11 ECC\_AGGR\_DED\_STATUS\_REG0 Register

## 14.5.2.2.11.1 ECC\_AGGR\_DED\_STATUS\_REG0 Register (Offset = 140h) [reset = 0h]

Interrupt Status Register 0

Return to Summary Table

## Table 14-10303. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC0       | 0070 0140h         |

## Figure 14-5098. ECC\_AGGR\_DED\_STATUS\_REG0 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SRAM_PEND |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TS    |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h        |

## Table 14-10304. ECC\_AGGR\_DED\_STATUS\_REG0 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                            |
|-------|-----------|--------|---------|----------------------------------------|
| 31:1  | RESERVED  | NONE   | 0h      | Reserved                               |
| 0     | SRAM_PEND | R/W1TS | 0h      | Interrupt Pending Status for sram_pend |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.5.2.2.12 ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register

## 14.5.2.2.12.1 ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register (Offset = 180h) [reset = 0h]

Interrupt Enable Set Register 0

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC0       | 0070 0180h         |

## Table 14-10305. Instance Table

## Figure 14-5099. ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SRAM_ENABL E_SET |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TS           |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h               |

## Table 14-10306. ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                 |
|-------|-----------------|--------|---------|---------------------------------------------|
| 31:1  | RESERVED        | NONE   | 0h      | Reserved                                    |
| 0     | SRAM_ENABLE_SET | R/W1TS | 0h      | Interrupt Enable Set Register for sram_pend |

## 14.5.2.2.13 ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register

## 14.5.2.2.13.1 ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register (Offset = 1C0h) [reset = 0h]

Interrupt Enable Clear Register 0

Return to Summary Table

## Table 14-10307. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC0       | 0070 01C0h         |

## Figure 14-5100. ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | SRAM_ENABL E_CLR |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TC           |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h               |

## Table 14-10308. ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                   |
|-------|-----------------|--------|---------|-----------------------------------------------|
| 31:1  | RESERVED        | NONE   | 0h      | Reserved                                      |
| 0     | SRAM_ENABLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for sram_pend |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.5.2.2.14 ECC\_AGGR\_AGGR\_ENABLE\_SET Register

## 14.5.2.2.14.1 ECC\_AGGR\_AGGR\_ENABLE\_SET Register (Offset = 200h) [reset = 0h]

AGGR interrupt enable set Register

Return to Summary Table

## Table 14-10309. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC0       | 0070 0200h         |

## Figure 14-5101. ECC\_AGGR\_AGGR\_ENABLE\_SET Name Register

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

## Table 14-10310. ECC\_AGGR\_AGGR\_ENABLE\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                   |
|-------|----------|--------|---------|-----------------------------------------------|
| 31:2  | RESERVED | NONE   | 0h      | Reserved                                      |
| 1     | TIMEOUT  | R/W1TS | 0h      | interrupt enable set for svbus timeout errors |
| 0     | PARITY   | R/W1TS | 0h      | interrupt enable set for parity errors        |

## 14.5.2.2.15 ECC\_AGGR\_AGGR\_ENABLE\_CLR Register

## 14.5.2.2.15.1 ECC\_AGGR\_AGGR\_ENABLE\_CLR Register (Offset = 204h) [reset = 0h]

AGGR interrupt enable clear Register

Return to Summary Table

## Table 14-10311. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC0       | 0070 0204h         |

## Figure 14-5102. ECC\_AGGR\_AGGR\_ENABLE\_CLR Name Register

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

## Table 14-10312. ECC\_AGGR\_AGGR\_ENABLE\_CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                     |
|-------|----------|--------|---------|-------------------------------------------------|
| 31:2  | RESERVED | NONE   | 0h      | Reserved                                        |
| 1     | TIMEOUT  | R/W1TC | 0h      | interrupt enable clear for svbus timeout errors |
| 0     | PARITY   | R/W1TC | 0h      | interrupt enable clear for parity errors        |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.5.2.2.16 ECC\_AGGR\_AGGR\_STATUS\_SET Register

## 14.5.2.2.16.1 ECC\_AGGR\_AGGR\_STATUS\_SET Register (Offset = 208h) [reset = 0h]

AGGR interrupt status set Register

Return to Summary Table

## Table 14-10313. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC0       | 0070 0208h         |

## Figure 14-5103. ECC\_AGGR\_AGGR\_STATUS\_SET Name Register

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

## Table 14-10314. ECC\_AGGR\_AGGR\_STATUS\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                   |
|-------|----------|--------|---------|-----------------------------------------------|
| 31:4  | RESERVED | NONE   | 0h      | Reserved                                      |
| 3:2   | TIMEOUT  | R/WI   | 0h      | interrupt status set for svbus timeout errors |
| 1:0   | PARITY   | R/WI   | 0h      | interrupt status set for parity errors        |

## 14.5.2.2.17 ECC\_AGGR\_AGGR\_STATUS\_CLR Register

## 14.5.2.2.17.1 ECC\_AGGR\_AGGR\_STATUS\_CLR Register (Offset = 20Ch) [reset = 0h]

AGGR interrupt status clear Register

Return to Summary Table

## Table 14-10315. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC0       | 0070 020Ch         |

## Figure 14-5104. ECC\_AGGR\_AGGR\_STATUS\_CLR Name Register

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

## Table 14-10316. ECC\_AGGR\_AGGR\_STATUS\_CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                     |
|-------|----------|--------|---------|-------------------------------------------------|
| 31:4  | RESERVED | NONE   | 0h      | Reserved                                        |
| 3:2   | TIMEOUT  | R/WD   | 0h      | interrupt status clear for svbus timeout errors |
| 1:0   | PARITY   | R/WD   | 0h      | interrupt status clear for parity errors        |

<!-- image -->