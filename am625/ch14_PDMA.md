## 14.7.8 PDMA

## PDMA

14.7.8.1 PDMA Summaries

## PDMA Summaries

Table 14-15369. ECC\_AGGR Registers, Base Address=00C0 0000h, Length=1024

| Offset   |   Length | Register Name                | PDMA0 Physical Address   | PDMA1 Physical Address   |
|----------|----------|------------------------------|--------------------------|--------------------------|
| 0h       |       32 | ECC_AGGR_REV                 | 00C0 0000h               | 00C0 1000h               |
| 8h       |       32 | ECC_AGGR_VECTOR              | 00C0 0008h               | 00C0 1008h               |
| Ch       |       32 | ECC_AGGR_STAT                | 00C0 000Ch               | 00C0 100Ch               |
| 10h      |       32 | ECC_AGGR_RESERVED_SVBUS_J    | 00C0 0010h + formula     | 00C0 1010h + formula     |
| 3Ch      |       32 | ECC_AGGR_SEC_EOI_REG         | 00C0 003Ch               | 00C0 103Ch               |
| 40h      |       32 | ECC_AGGR_SEC_STATUS_REG0     | 00C0 0040h               | 00C0 1040h               |
| 80h      |       32 | ECC_AGGR_SEC_ENABLE_SET_REG0 | 00C0 0080h               | 00C0 1080h               |
| C0h      |       32 | ECC_AGGR_SEC_ENABLE_CLR_REG0 | 00C0 00C0h               | 00C0 10C0h               |
| 13Ch     |       32 | ECC_AGGR_DED_EOI_REG         | 00C0 013Ch               | 00C0 113Ch               |
| 140h     |       32 | ECC_AGGR_DED_STATUS_REG0     | 00C0 0140h               | 00C0 1140h               |
| 180h     |       32 | ECC_AGGR_DED_ENABLE_SET_REG0 | 00C0 0180h               | 00C0 1180h               |
| 1C0h     |       32 | ECC_AGGR_DED_ENABLE_CLR_REG0 | 00C0 01C0h               | 00C0 11C0h               |
| 200h     |       32 | ECC_AGGR_AGGR_ENABLE_SET     | 00C0 0200h               | 00C0 1200h               |
| 204h     |       32 | ECC_AGGR_AGGR_ENABLE_CLR     | 00C0 0204h               | 00C0 1204h               |
| 208h     |       32 | ECC_AGGR_AGGR_STATUS_SET     | 00C0 0208h               | 00C0 1208h               |
| 20Ch     |       32 | ECC_AGGR_AGGR_STATUS_CLR     | 00C0 020Ch               | 00C0 120Ch               |

14.7.8.2 PDMA Registers

PDMA Registers

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.7.8.2.1 ECC\_AGGR\_REV Register

## 14.7.8.2.1.1 ECC\_AGGR\_REV Register (Offset = 0h) [reset = 66A02A01h]

Revision parameters

Return to Summary Table

## Table 14-15370. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PDMA0           | 00C0 0000h         |
| PDMA1           | 00C0 1000h         |

## Figure 14-7607. ECC\_AGGR\_REV Name Register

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

## Table 14-15371. ECC\_AGGR\_REV Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description    |
|-------|-----------|--------|---------|----------------|
| 31:30 | SCHEME    | R      | 1h      | Scheme         |
| 29:28 | BU        | R      | 2h      | bu             |
| 27:16 | MODULE_ID | R      | 6A0h    | Module ID      |
| 15:11 | REVRTL    | R      | 5h      | RTL version    |
| 10:8  | REVMAJ    | R      | 2h      | Major version  |
| 7:6   | CUSTOM    | R      | 0h      | Custom version |
| 5:0   | REVMIN    | R      | 1h      | Minor version  |

## 14.7.8.2.2 ECC\_AGGR\_VECTOR Register

## 14.7.8.2.2.1 ECC\_AGGR\_VECTOR Register (Offset = 8h) [reset = 0h]

ECC Vector Register

Return to Summary Table

## Table 14-15372. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PDMA0           | 00C0 0008h         |
| PDMA1           | 00C0 1008h         |

## Figure 14-7608. ECC\_AGGR\_VECTOR Name Register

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

## Table 14-15373. ECC\_AGGR\_VECTOR Register Field Descriptions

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

## 14.7.8.2.3 ECC\_AGGR\_STAT Register

## 14.7.8.2.3.1 ECC\_AGGR\_STAT Register (Offset = Ch) [reset = 4h]

Misc Status

Return to Summary Table

## Table 14-15374. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PDMA0           | 00C0 000Ch         |
| PDMA1           | 00C0 100Ch         |

## Figure 14-7609. ECC\_AGGR\_STAT Name Register

| 31                | 30                | 29                | 28                | 27                | 26                | 25                | 24                |
|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|
| RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED          |
| NONE              | NONE              | NONE              | NONE              | NONE              | NONE              | NONE              | NONE              |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 23                | 22                | 21                | 20                | 19                | 18                | 17                | 16                |
| RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED          |
| NONE              | NONE              | NONE              | NONE              | NONE              | NONE              | NONE              | NONE              |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 15                | 14                | 13                | 12                | 11                | 10                | 9                 | 8                 |
| RESERVED NUM_RAMS | RESERVED NUM_RAMS | RESERVED NUM_RAMS | RESERVED NUM_RAMS | RESERVED NUM_RAMS | RESERVED NUM_RAMS | RESERVED NUM_RAMS | RESERVED NUM_RAMS |
|                   |                   | NONE              |                   |                   |                   | R                 |                   |
|                   |                   | 0h                |                   |                   |                   | 4h                |                   |
| 7                 | 6                 | 5                 | 4                 | 3                 | 2                 | 1                 | 0                 |
| NUM_RAMS          | NUM_RAMS          | NUM_RAMS          | NUM_RAMS          | NUM_RAMS          | NUM_RAMS          | NUM_RAMS          | NUM_RAMS          |
| R                 | R                 | R                 | R                 | R                 | R                 | R                 | R                 |
| 4h                | 4h                | 4h                | 4h                | 4h                | 4h                | 4h                | 4h                |

## Table 14-15375. ECC\_AGGR\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                 |
|-------|----------|--------|---------|-------------------------------------------------------------|
| 31:11 | RESERVED | NONE   | 0h      | Reserved                                                    |
| 10:0  | NUM_RAMS | R      | 4h      | Indicates the number of RAMS serviced by the ECC aggregator |

## 14.7.8.2.4 ECC\_AGGR\_RESERVED\_SVBUS\_j Register

## 14.7.8.2.4.1 ECC\_AGGR\_RESERVED\_SVBUS\_j Register (Offset = 10h) [reset = 0h]

Reference other documents that contain the ECC RAM wrapper and EDC controller serial vbus register sets.

Return to Summary Table

## Table 14-15376. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| PDMA0           | 00C0 0010h + formula |
| PDMA1           | 00C0 1010h + formula |

## Figure 14-7610. ECC\_AGGR\_RESERVED\_SVBUS\_j Name Register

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

## Table 14-15377. ECC\_AGGR\_RESERVED\_SVBUS\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description               |
|-------|---------|--------|---------|---------------------------|
| 31:0  | DATA    | R/W    | 0h      | Serial VBUS register data |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.7.8.2.5 ECC\_AGGR\_SEC\_EOI\_REG Register

## 14.7.8.2.5.1 ECC\_AGGR\_SEC\_EOI\_REG Register (Offset = 3Ch) [reset = 0h]

EOI Register

Return to Summary Table

## Table 14-15378. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PDMA0           | 00C0 003Ch         |
| PDMA1           | 00C0 103Ch         |

## Figure 14-7611. ECC\_AGGR\_SEC\_EOI\_REG Name Register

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

## Table 14-15379. ECC\_AGGR\_SEC\_EOI\_REG Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved      |
| 0     | EOI_WR   | R/W1TS | 0h      | EOI Register  |

## 14.7.8.2.6 ECC\_AGGR\_SEC\_STATUS\_REG0 Register

## 14.7.8.2.6.1 ECC\_AGGR\_SEC\_STATUS\_REG0 Register (Offset = 40h) [reset = 0h]

Interrupt Status Register 0

Return to Summary Table

## Table 14-15380. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PDMA0           | 00C0 0040h         |
| PDMA1           | 00C0 1040h         |

## Figure 14-7612. ECC\_AGGR\_SEC\_STATUS\_REG0 Name Register

| 31       | 30       | 29       | 28       | 27                 | 26                 | 25                 | 24                 |
|----------|----------|----------|----------|--------------------|--------------------|--------------------|--------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED           | RESERVED           | RESERVED           | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE               | NONE               | NONE               | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h                 | 0h                 | 0h                 | 0h                 |
| 23       | 22       | 21       | 20       | 19                 | 18                 | 17                 | 16                 |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED           | RESERVED           | RESERVED           | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE               | NONE               | NONE               | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h                 | 0h                 | 0h                 | 0h                 |
| 15       | 14       | 13       | 12       | 11                 | 10                 | 9                  | 8                  |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED           | RESERVED           | RESERVED           | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE               | NONE               | NONE               | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h                 | 0h                 | 0h                 | 0h                 |
| 7        | 6        | 5        | 4        | 3                  | 2                  | 1                  | 0                  |
|          | RESERVED |          |          | RPCF1_RAME CC_PEND | RPCF0_RAME CC_PEND | TPCF1_RAME CC_PEND | TPCF0_RAME CC_PEND |
|          | NONE     |          |          | R/W1TS             | R/W1TS             | R/W1TS             | R/W1TS             |
|          | 0h       |          |          | 0h                 | 0h                 | 0h                 | 0h                 |

## Table 14-15381. ECC\_AGGR\_SEC\_STATUS\_REG0 Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                    |
|-------|-------------------|--------|---------|------------------------------------------------|
| 31:4  | RESERVED          | NONE   | 0h      | Reserved                                       |
| 3     | RPCF1_RAMECC_PEND | R/W1TS | 0h      | Interrupt Pending Status for rpcf1_ramecc_pend |
| 2     | RPCF0_RAMECC_PEND | R/W1TS | 0h      | Interrupt Pending Status for rpcf0_ramecc_pend |
| 1     | TPCF1_RAMECC_PEND | R/W1TS | 0h      | Interrupt Pending Status for tpcf1_ramecc_pend |
| 0     | TPCF0_RAMECC_PEND | R/W1TS | 0h      | Interrupt Pending Status for tpcf0_ramecc_pend |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.7.8.2.7 ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register

## 14.7.8.2.7.1 ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register (Offset = 80h) [reset = 0h]

Interrupt Enable Set Register 0

Return to Summary Table

## Table 14-15382. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PDMA0           | 00C0 0080h         |
| PDMA1           | 00C0 1080h         |

## Figure 14-7613. ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Name Register

| 31       | 30       | 29       | 28       | 27                        | 26                        | 25                        | 24                        |
|----------|----------|----------|----------|---------------------------|---------------------------|---------------------------|---------------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED                  | RESERVED                  | RESERVED                  |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                      | NONE                      | NONE                      |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                        | 0h                        | 0h                        |
| 23       | 22       | 21       | 20       | 19                        | 18                        | 17                        | 16                        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED                  | RESERVED                  | RESERVED                  |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                      | NONE                      | NONE                      |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                        | 0h                        | 0h                        |
| 15       | 14       | 13       | 12       | 11                        | 10                        | 9                         | 8                         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED                  | RESERVED                  | RESERVED                  |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                      | NONE                      | NONE                      |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                        | 0h                        | 0h                        |
| 7        | 6        | 5        | 4        | 3                         | 2                         | 1                         | 0                         |
|          | RESERVED |          |          | RPCF1_RAME CC_ENABLE_S ET | RPCF0_RAME CC_ENABLE_S ET | TPCF1_RAME CC_ENABLE_S ET | TPCF0_RAME CC_ENABLE_S ET |
|          | NONE     |          |          | R/W1TS                    | R/W1TS                    | R/W1TS                    | R/W1TS                    |
|          | 0h       |          |          | 0h                        | 0h                        | 0h                        | 0h                        |

## Table 14-15383. ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register Field Descriptions

| Bit   | Field                    | Type   | Reset   | Description                                         |
|-------|--------------------------|--------|---------|-----------------------------------------------------|
| 31:4  | RESERVED                 | NONE   | 0h      | Reserved                                            |
| 3     | RPCF1_RAMECC_ENAB LE_SET | R/W1TS | 0h      | Interrupt Enable Set Register for rpcf1_ramecc_pend |
| 2     | RPCF0_RAMECC_ENAB LE_SET | R/W1TS | 0h      | Interrupt Enable Set Register for rpcf0_ramecc_pend |
| 1     | TPCF1_RAMECC_ENABL E_SET | R/W1TS | 0h      | Interrupt Enable Set Register for tpcf1_ramecc_pend |
| 0     | TPCF0_RAMECC_ENABL E_SET | R/W1TS | 0h      | Interrupt Enable Set Register for tpcf0_ramecc_pend |

## 14.7.8.2.8 ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register

## 14.7.8.2.8.1 ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register (Offset = C0h) [reset = 0h]

Interrupt Enable Clear Register 0

Return to Summary Table

## Table 14-15384. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PDMA0           | 00C0 00C0h         |
| PDMA1           | 00C0 10C0h         |

## Figure 14-7614. ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Name Register

| 31       | 30       | 29       | 28       | 27                        | 26                        | 25                        | 24                        |
|----------|----------|----------|----------|---------------------------|---------------------------|---------------------------|---------------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED                  | RESERVED                  | RESERVED                  |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                      | NONE                      | NONE                      |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                        | 0h                        | 0h                        |
| 23       | 22       | 21       | 20       | 19                        | 18                        | 17                        | 16                        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED                  | RESERVED                  | RESERVED                  |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                      | NONE                      | NONE                      |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                        | 0h                        | 0h                        |
| 15       | 14       | 13       | 12       | 11                        | 10                        | 9                         | 8                         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED                  | RESERVED                  | RESERVED                  |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                      | NONE                      | NONE                      |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                        | 0h                        | 0h                        |
| 7        | 6        | 5        | 4        | 3                         | 2                         | 1                         | 0                         |
|          | RESERVED |          |          | RPCF1_RAME CC_ENABLE_C LR | RPCF0_RAME CC_ENABLE_C LR | TPCF1_RAME CC_ENABLE_C LR | TPCF0_RAME CC_ENABLE_C LR |
|          | NONE     |          |          | R/W1TC                    | R/W1TC                    | R/W1TC                    | R/W1TC                    |
|          | 0h       |          |          | 0h                        | 0h                        | 0h                        | 0h                        |

## Table 14-15385. ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register Field Descriptions

| Bit   | Field                    | Type   | Reset   | Description                                           |
|-------|--------------------------|--------|---------|-------------------------------------------------------|
| 31:4  | RESERVED                 | NONE   | 0h      | Reserved                                              |
| 3     | RPCF1_RAMECC_ENAB LE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for rpcf1_ramecc_pend |
| 2     | RPCF0_RAMECC_ENAB LE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for rpcf0_ramecc_pend |
| 1     | TPCF1_RAMECC_ENABL E_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for tpcf1_ramecc_pend |
| 0     | TPCF0_RAMECC_ENABL E_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for tpcf0_ramecc_pend |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.7.8.2.9 ECC\_AGGR\_DED\_EOI\_REG Register

## 14.7.8.2.9.1 ECC\_AGGR\_DED\_EOI\_REG Register (Offset = 13Ch) [reset = 0h]

EOI Register

Return to Summary Table

## Table 14-15386. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PDMA0           | 00C0 013Ch         |
| PDMA1           | 00C0 113Ch         |

## Figure 14-7615. ECC\_AGGR\_DED\_EOI\_REG Name Register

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

## Table 14-15387. ECC\_AGGR\_DED\_EOI\_REG Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved      |
| 0     | EOI_WR   | R/W1TS | 0h      | EOI Register  |

## 14.7.8.2.10 ECC\_AGGR\_DED\_STATUS\_REG0 Register

## 14.7.8.2.10.1 ECC\_AGGR\_DED\_STATUS\_REG0 Register (Offset = 140h) [reset = 0h]

Interrupt Status Register 0

Return to Summary Table

## Table 14-15388. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PDMA0           | 00C0 0140h         |
| PDMA1           | 00C0 1140h         |

## Figure 14-7616. ECC\_AGGR\_DED\_STATUS\_REG0 Name Register

| 31       | 30       | 29       | 28       | 27                 | 26                 | 25                 | 24                 |
|----------|----------|----------|----------|--------------------|--------------------|--------------------|--------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED           | RESERVED           | RESERVED           | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE               | NONE               | NONE               | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h                 | 0h                 | 0h                 | 0h                 |
| 23       | 22       | 21       | 20       | 19                 | 18                 | 17                 | 16                 |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED           | RESERVED           | RESERVED           | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE               | NONE               | NONE               | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h                 | 0h                 | 0h                 | 0h                 |
| 15       | 14       | 13       | 12       | 11                 | 10                 | 9                  | 8                  |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED           | RESERVED           | RESERVED           | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE               | NONE               | NONE               | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h                 | 0h                 | 0h                 | 0h                 |
| 7        | 6        | 5        | 4        | 3                  | 2                  | 1                  | 0                  |
|          | RESERVED |          |          | RPCF1_RAME CC_PEND | RPCF0_RAME CC_PEND | TPCF1_RAME CC_PEND | TPCF0_RAME CC_PEND |
|          | NONE     |          |          | R/W1TS             | R/W1TS             | R/W1TS             | R/W1TS             |
|          | 0h       |          |          | 0h                 | 0h                 | 0h                 | 0h                 |

## Table 14-15389. ECC\_AGGR\_DED\_STATUS\_REG0 Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                    |
|-------|-------------------|--------|---------|------------------------------------------------|
| 31:4  | RESERVED          | NONE   | 0h      | Reserved                                       |
| 3     | RPCF1_RAMECC_PEND | R/W1TS | 0h      | Interrupt Pending Status for rpcf1_ramecc_pend |
| 2     | RPCF0_RAMECC_PEND | R/W1TS | 0h      | Interrupt Pending Status for rpcf0_ramecc_pend |
| 1     | TPCF1_RAMECC_PEND | R/W1TS | 0h      | Interrupt Pending Status for tpcf1_ramecc_pend |
| 0     | TPCF0_RAMECC_PEND | R/W1TS | 0h      | Interrupt Pending Status for tpcf0_ramecc_pend |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.7.8.2.11 ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register

## 14.7.8.2.11.1 ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register (Offset = 180h) [reset = 0h]

Interrupt Enable Set Register 0

Return to Summary Table

## Table 14-15390. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PDMA0           | 00C0 0180h         |
| PDMA1           | 00C0 1180h         |

## Figure 14-7617. ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Name Register

| 31       | 30       | 29       | 28       | 27                        | 26                        | 25                        | 24                        |
|----------|----------|----------|----------|---------------------------|---------------------------|---------------------------|---------------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED                  | RESERVED                  | RESERVED                  |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                      | NONE                      | NONE                      |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                        | 0h                        | 0h                        |
| 23       | 22       | 21       | 20       | 19                        | 18                        | 17                        | 16                        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED                  | RESERVED                  | RESERVED                  |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                      | NONE                      | NONE                      |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                        | 0h                        | 0h                        |
| 15       | 14       | 13       | 12       | 11                        | 10                        | 9                         | 8                         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED                  | RESERVED                  | RESERVED                  |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                      | NONE                      | NONE                      |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                        | 0h                        | 0h                        |
| 7        | 6        | 5        | 4        | 3                         | 2                         | 1                         | 0                         |
|          | RESERVED |          |          | RPCF1_RAME CC_ENABLE_S ET | RPCF0_RAME CC_ENABLE_S ET | TPCF1_RAME CC_ENABLE_S ET | TPCF0_RAME CC_ENABLE_S ET |
|          | NONE     |          |          | R/W1TS                    | R/W1TS                    | R/W1TS                    | R/W1TS                    |
|          | 0h       |          |          | 0h                        | 0h                        | 0h                        | 0h                        |

## Table 14-15391. ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register Field Descriptions

| Bit   | Field                    | Type   | Reset   | Description                                         |
|-------|--------------------------|--------|---------|-----------------------------------------------------|
| 31:4  | RESERVED                 | NONE   | 0h      | Reserved                                            |
| 3     | RPCF1_RAMECC_ENAB LE_SET | R/W1TS | 0h      | Interrupt Enable Set Register for rpcf1_ramecc_pend |
| 2     | RPCF0_RAMECC_ENAB LE_SET | R/W1TS | 0h      | Interrupt Enable Set Register for rpcf0_ramecc_pend |
| 1     | TPCF1_RAMECC_ENABL E_SET | R/W1TS | 0h      | Interrupt Enable Set Register for tpcf1_ramecc_pend |
| 0     | TPCF0_RAMECC_ENABL E_SET | R/W1TS | 0h      | Interrupt Enable Set Register for tpcf0_ramecc_pend |

## 14.7.8.2.12 ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register

## 14.7.8.2.12.1 ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register (Offset = 1C0h) [reset = 0h]

Interrupt Enable Clear Register 0

Return to Summary Table

## Table 14-15392. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PDMA0           | 00C0 01C0h         |
| PDMA1           | 00C0 11C0h         |

## Figure 14-7618. ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Name Register

| 31       | 30       | 29       | 28       | 27                        | 26                        | 25                        | 24                        |
|----------|----------|----------|----------|---------------------------|---------------------------|---------------------------|---------------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED                  | RESERVED                  | RESERVED                  |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                      | NONE                      | NONE                      |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                        | 0h                        | 0h                        |
| 23       | 22       | 21       | 20       | 19                        | 18                        | 17                        | 16                        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED                  | RESERVED                  | RESERVED                  |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                      | NONE                      | NONE                      |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                        | 0h                        | 0h                        |
| 15       | 14       | 13       | 12       | 11                        | 10                        | 9                         | 8                         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                  | RESERVED                  | RESERVED                  | RESERVED                  |
| NONE     | NONE     | NONE     | NONE     | NONE                      | NONE                      | NONE                      | NONE                      |
| 0h       | 0h       | 0h       | 0h       | 0h                        | 0h                        | 0h                        | 0h                        |
| 7        | 6        | 5        | 4        | 3                         | 2                         | 1                         | 0                         |
|          | RESERVED |          |          | RPCF1_RAME CC_ENABLE_C LR | RPCF0_RAME CC_ENABLE_C LR | TPCF1_RAME CC_ENABLE_C LR | TPCF0_RAME CC_ENABLE_C LR |
|          | NONE     |          |          | R/W1TC                    | R/W1TC                    | R/W1TC                    | R/W1TC                    |
|          | 0h       |          |          | 0h                        | 0h                        | 0h                        | 0h                        |

## Table 14-15393. ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register Field Descriptions

| Bit   | Field                    | Type   | Reset   | Description                                           |
|-------|--------------------------|--------|---------|-------------------------------------------------------|
| 31:4  | RESERVED                 | NONE   | 0h      | Reserved                                              |
| 3     | RPCF1_RAMECC_ENAB LE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for rpcf1_ramecc_pend |
| 2     | RPCF0_RAMECC_ENAB LE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for rpcf0_ramecc_pend |
| 1     | TPCF1_RAMECC_ENABL E_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for tpcf1_ramecc_pend |
| 0     | TPCF0_RAMECC_ENABL E_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for tpcf0_ramecc_pend |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.7.8.2.13 ECC\_AGGR\_AGGR\_ENABLE\_SET Register

## 14.7.8.2.13.1 ECC\_AGGR\_AGGR\_ENABLE\_SET Register (Offset = 200h) [reset = 0h]

AGGR interrupt enable set Register

Return to Summary Table

## Table 14-15394. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PDMA0           | 00C0 0200h         |
| PDMA1           | 00C0 1200h         |

## Figure 14-7619. ECC\_AGGR\_AGGR\_ENABLE\_SET Name Register

| 31               | 30       | 29       | 28       | 27         | 26       | 25       | 24       |
|------------------|----------|----------|----------|------------|----------|----------|----------|
| RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED | RESERVED | RESERVED |
| 22               | 22       | 22       | 22       | 22         | 22       | 22       | 22       |
| 21               | 21       | 21       | 21       | 21         | 21       | 21       | 21       |
| 23 20 NONE 0h 15 | 19       | 18       | 17       | 16         | RESERVED | 14       | 13       |
| 12               | 12       | 12       | 12       | 12         | 12       | 12       | 12       |
| 11               | 11       | 11       | 11       | 11         | 11       | 11       | 11       |
| 10               | 10       | 10       | 10       | 10         | 10       | 10       | 10       |
| 9 NONE 0h 7      | 8        | RESERVED | 6        | 5          | 4        | 3        | 2        |
| 1                | 1        | 1        | 1        | 1          | 1        | 1        | 1        |
| 0                | 0        | 0        | 0        | 0          | 0        | 0        | 0        |
| RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED | RESERVED | RESERVED |
| PARITY           | NONE     | R/W1TS   | R/W1TS   | TIMEOUT 0h | 0h       | 0h       |          |

## Table 14-15395. ECC\_AGGR\_AGGR\_ENABLE\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                   |
|-------|----------|--------|---------|-----------------------------------------------|
| 31:2  | RESERVED | NONE   | 0h      | Reserved                                      |
| 1     | TIMEOUT  | R/W1TS | 0h      | interrupt enable set for svbus timeout errors |
| 0     | PARITY   | R/W1TS | 0h      | interrupt enable set for parity errors        |

## 14.7.8.2.14 ECC\_AGGR\_AGGR\_ENABLE\_CLR Register

## 14.7.8.2.14.1 ECC\_AGGR\_AGGR\_ENABLE\_CLR Register (Offset = 204h) [reset = 0h]

AGGR interrupt enable clear Register

Return to Summary Table

## Table 14-15396. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PDMA0           | 00C0 0204h         |
| PDMA1           | 00C0 1204h         |

## Figure 14-7620. ECC\_AGGR\_AGGR\_ENABLE\_CLR Name Register

| 31       | 30       | 29       | 28       | 27       | 26         | 25         | 24       |
|----------|----------|----------|----------|----------|------------|------------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   | RESERVED |
| 22       | 22       | 22       | 22       | 22       | 22         | 22         | 22       |
| 21       | 21       | 21       | 21       | 21       | 21         | 21         | 21       |
| 23 20 15 | 19       | 18       | 17       | 16       | RESERVED   | NONE 0h 14 | 13       |
| 12       | 12       | 12       | 12       | 12       | 12         | 12         | 12       |
| 11       | 11       | 11       | 11       | 11       | 11         | 11         | 11       |
| 10       | 10       | 10       | 10       | 10       | 10         | 10         | 10       |
| 9 7      | 8        | RESERVED | 6        | 5        | 4          | NONE 0h 3  | 2        |
| 1        | 1        | 1        | 1        | 1        | 1          | 1          | 1        |
| 0        | 0        | 0        | 0        | 0        | 0          | 0          | 0        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   | RESERVED |
| PARITY   | NONE     | R/W1TC   | R/W1TC   | 0h       | TIMEOUT 0h | 0h         |          |

## Table 14-15397. ECC\_AGGR\_AGGR\_ENABLE\_CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                     |
|-------|----------|--------|---------|-------------------------------------------------|
| 31:2  | RESERVED | NONE   | 0h      | Reserved                                        |
| 1     | TIMEOUT  | R/W1TC | 0h      | interrupt enable clear for svbus timeout errors |
| 0     | PARITY   | R/W1TC | 0h      | interrupt enable clear for parity errors        |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.7.8.2.15 ECC\_AGGR\_AGGR\_STATUS\_SET Register

## 14.7.8.2.15.1 ECC\_AGGR\_AGGR\_STATUS\_SET Register (Offset = 208h) [reset = 0h]

AGGR interrupt status set Register

Return to Summary Table

## Table 14-15398. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PDMA0           | 00C0 0208h         |
| PDMA1           | 00C0 1208h         |

## Figure 14-7621. ECC\_AGGR\_AGGR\_STATUS\_SET Name Register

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

## Table 14-15399. ECC\_AGGR\_AGGR\_STATUS\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                   |
|-------|----------|--------|---------|-----------------------------------------------|
| 31:4  | RESERVED | NONE   | 0h      | Reserved                                      |
| 3:2   | TIMEOUT  | R/WI   | 0h      | interrupt status set for svbus timeout errors |
| 1:0   | PARITY   | R/WI   | 0h      | interrupt status set for parity errors        |