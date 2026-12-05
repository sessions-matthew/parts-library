<!-- image -->

[www.ti.com](https://www.ti.com/)

14.5.3 PSRAMECC\_16k

PSRAMECC\_16k 14.5.3.1 PSRAMECC\_16k Summaries

PSRAMECC\_16k Summaries

## Table 14-10317. PSRAMECC\_16K\_ECC\_AGGR Registers, Base Address=3F00 1000h, Length=1024

| Offset   |   Length | Register Name                              | PSRAMECC_16K0 Physical Address   |
|----------|----------|--------------------------------------------|----------------------------------|
| 0h       |       32 | PSRAMECC_16K_ECC_AGGR_REV                  | 3F00 1000h                       |
| 8h       |       32 | PSRAMECC_16K_ECC_AGGR_VECTOR               | 3F00 1008h                       |
| Ch       |       32 | PSRAMECC_16K_ECC_AGGR_STAT                 | 3F00 100Ch                       |
| 10h      |       32 | PSRAMECC_16K_ECC_AGGR_RESERVED_SVBUS_J     | 3F00 1010h + formula             |
| 3Ch      |       32 | PSRAMECC_16K_ECC_AGGR_SEC_EOI_REG          | 3F00 103Ch                       |
| 40h      |       32 | PSRAMECC_16K_ECC_AGGR_SEC_STATUS_REG0      | 3F00 1040h                       |
| 80h      |       32 | PSRAMECC_16K_ECC_AGGR_SEC_ENABLE_SET_REG 0 | 3F00 1080h                       |
| C0h      |       32 | PSRAMECC_16K_ECC_AGGR_SEC_ENABLE_CLR_REG 0 | 3F00 10C0h                       |
| 13Ch     |       32 | PSRAMECC_16K_ECC_AGGR_DED_EOI_REG          | 3F00 113Ch                       |
| 140h     |       32 | PSRAMECC_16K_ECC_AGGR_DED_STATUS_REG0      | 3F00 1140h                       |
| 180h     |       32 | PSRAMECC_16K_ECC_AGGR_DED_ENABLE_SET_REG 0 | 3F00 1180h                       |
| 1C0h     |       32 | PSRAMECC_16K_ECC_AGGR_DED_ENABLE_CLR_RE G0 | 3F00 11C0h                       |
| 200h     |       32 | PSRAMECC_16K_ECC_AGGR_AGGR_ENABLE_SET      | 3F00 1200h                       |
| 204h     |       32 | PSRAMECC_16K_ECC_AGGR_AGGR_ENABLE_CLR      | 3F00 1204h                       |
| 208h     |       32 | PSRAMECC_16K_ECC_AGGR_AGGR_STATUS_SET      | 3F00 1208h                       |
| 20Ch     |       32 | PSRAMECC_16K_ECC_AGGR_AGGR_STATUS_CLR      | 3F00 120Ch                       |

## Table 14-10318. PSRAMECC\_16K\_RAM Registers, Base Address=7000 0000h, Length=65536

| Offset   |   Length | Register Name              | PSRAMECC_16K0 Physical Address   |
|----------|----------|----------------------------|----------------------------------|
| 0h       |       32 | PSRAMECC_16K_RAM_RAM_REG_J | 7000 0000h + formula             |

14.5.3.2 PSRAMECC\_16k Registers

PSRAMECC\_16k Registers

## 14.5.3.2.1 PSRAMECC\_16K\_ECC\_AGGR\_REV Register

## 14.5.3.2.1.1 PSRAMECC\_16K\_ECC\_AGGR\_REV Register (Offset = 0h) [reset = 66A03A01h]

Revision parameters

Return to Summary Table

## Table 14-10319. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC_16K0   | 3F00 1000h         |

## Figure 14-5105. PSRAMECC\_16K\_ECC\_AGGR\_REV Name Register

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
| 7h        | 7h        | 7h        | 7h        | 7h        | 2h        | 2h        | 2h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| CUSTOM    | CUSTOM    | REVMIN    | REVMIN    | REVMIN    | REVMIN    | REVMIN    | REVMIN    |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 1h        | 1h        | 1h        | 1h        | 1h        | 1h        |

## Table 14-10320. PSRAMECC\_16K\_ECC\_AGGR\_REV Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description    |
|-------|-----------|--------|---------|----------------|
| 31:30 | SCHEME    | R      | 1h      | Scheme         |
| 29:28 | BU        | R      | 2h      | bu             |
| 27:16 | MODULE_ID | R      | 6A0h    | Module ID      |
| 15:11 | REVRTL    | R      | 7h      | RTL version    |
| 10:8  | REVMAJ    | R      | 2h      | Major version  |
| 7:6   | CUSTOM    | R      | 0h      | Custom version |
| 5:0   | REVMIN    | R      | 1h      | Minor version  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.5.3.2.2 PSRAMECC\_16K\_ECC\_AGGR\_VECTOR Register

## 14.5.3.2.2.1 PSRAMECC\_16K\_ECC\_AGGR\_VECTOR Register (Offset = 8h) [reset = 0h]

ECC Vector Register

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC_16K0   | 3F00 1008h         |

## Table 14-10321. Instance Table

## Figure 14-5106. PSRAMECC\_16K\_ECC\_AGGR\_VECTOR Name Register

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

## Table 14-10322. PSRAMECC\_16K\_ECC\_AGGR\_VECTOR Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                                                                    |
|-------|------------------|--------|---------|------------------------------------------------------------------------------------------------|
| 31:25 | RESERVED         | NONE   | 0h      | Reserved                                                                                       |
| 24    | RD_SVBUS_DONE    | R/W1TC | 0h      | Status to indicate if read on serial VBUS is complete, write of any value will clear this bit. |
| 23:16 | RD_SVBUS_ADDRESS | R/W    | 0h      | Read address                                                                                   |
| 15    | RD_SVBUS         | R/W1TS | 0h      | Write 1 to trigger a read on the serial VBUS                                                   |
| 14:11 | RESERVED         | NONE   | 0h      | Reserved                                                                                       |
| 10:0  | ECC_VECTOR       | R/W    | 0h      | Value written to select the corresponding ECC RAM for control or status                        |

## 14.5.3.2.3 PSRAMECC\_16K\_ECC\_AGGR\_STAT Register

## 14.5.3.2.3.1 PSRAMECC\_16K\_ECC\_AGGR\_STAT Register (Offset = Ch) [reset = 1h]

Misc Status

Return to Summary Table

Table 14-10323. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC_16K0   | 3F00 100Ch         |

## Figure 14-5107. PSRAMECC\_16K\_ECC\_AGGR\_STAT Name Register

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
| NONE     | NONE     | NONE     | NONE     | NONE     | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 1h       | 1h       | 1h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 1h       | 1h       | 1h       | 1h       | 1h       | 1h       | 1h       | 1h       |

## Table 14-10324. PSRAMECC\_16K\_ECC\_AGGR\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                 |
|-------|----------|--------|---------|-------------------------------------------------------------|
| 31:11 | RESERVED | NONE   | 0h      | Reserved                                                    |
| 10:0  | NUM_RAMS | R      | 1h      | Indicates the number of RAMS serviced by the ECC aggregator |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.5.3.2.4 PSRAMECC\_16K\_ECC\_AGGR\_RESERVED\_SVBUS\_j Register

## 14.5.3.2.4.1 PSRAMECC\_16K\_ECC\_AGGR\_RESERVED\_SVBUS\_j Register (Offset = 10h) [reset = 0h]

Reference other documents that contain the ECC RAM wrapper and EDC controller serial vbus register sets.

Return to Summary Table

Table 14-10325. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| PSRAMECC_16K0   | 3F00 1010h + formula |

## Figure 14-5108. PSRAMECC\_16K\_ECC\_AGGR\_RESERVED\_SVBUS\_j Name Register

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

## Table 14-10326. PSRAMECC\_16K\_ECC\_AGGR\_RESERVED\_SVBUS\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description               |
|-------|---------|--------|---------|---------------------------|
| 31:0  | DATA    | R/W    | 0h      | Serial VBUS register data |

## 14.5.3.2.5 PSRAMECC\_16K\_ECC\_AGGR\_SEC\_EOI\_REG Register

## 14.5.3.2.5.1 PSRAMECC\_16K\_ECC\_AGGR\_SEC\_EOI\_REG Register (Offset = 3Ch) [reset = 0h]

EOI Register

Return to Summary Table

## Table 14-10327. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC_16K0   | 3F00 103Ch         |

## Figure 14-5109. PSRAMECC\_16K\_ECC\_AGGR\_SEC\_EOI\_REG Name Register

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

## Table 14-10328. PSRAMECC\_16K\_ECC\_AGGR\_SEC\_EOI\_REG Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved      |
| 0     | EOI_WR   | R/W1TS | 0h      | EOI Register  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.5.3.2.6 PSRAMECC\_16K\_ECC\_AGGR\_SEC\_STATUS\_REG0 Register

## 14.5.3.2.6.1 PSRAMECC\_16K\_ECC\_AGGR\_SEC\_STATUS\_REG0 Register (Offset = 40h) [reset = 0h]

Interrupt Status Register 0

Return to Summary Table

## Table 14-10329. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC_16K0   | 3F00 1040h         |

## Figure 14-5110. PSRAMECC\_16K\_ECC\_AGGR\_SEC\_STATUS\_REG0 Name Register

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

## Table 14-10330. PSRAMECC\_16K\_ECC\_AGGR\_SEC\_STATUS\_REG0 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                            |
|-------|-----------|--------|---------|----------------------------------------|
| 31:1  | RESERVED  | NONE   | 0h      | Reserved                               |
| 0     | SRAM_PEND | R/W1TS | 0h      | Interrupt Pending Status for sram_pend |

## 14.5.3.2.7 PSRAMECC\_16K\_ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register

## 14.5.3.2.7.1 PSRAMECC\_16K\_ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register (Offset = 80h) [reset = 0h]

Interrupt Enable Set Register 0

Return to Summary Table

## Table 14-10331. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC_16K0   | 3F00 1080h         |

Figure 14-5111. PSRAMECC\_16K\_ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Name Register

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

## Table 14-10332. PSRAMECC\_16K\_ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                 |
|-------|-----------------|--------|---------|---------------------------------------------|
| 31:1  | RESERVED        | NONE   | 0h      | Reserved                                    |
| 0     | SRAM_ENABLE_SET | R/W1TS | 0h      | Interrupt Enable Set Register for sram_pend |

<!-- image -->

<!-- image -->

14.5.3.2.8 PSRAMECC\_16K\_ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register

## 14.5.3.2.8.1 PSRAMECC\_16K\_ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register (Offset = C0h) [reset = 0h]

Interrupt Enable Clear Register 0

Return to Summary Table

## Table 14-10333. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC_16K0   | 3F00 10C0h         |

Figure 14-5112. PSRAMECC\_16K\_ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Name Register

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

## Table 14-10334. PSRAMECC\_16K\_ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                   |
|-------|-----------------|--------|---------|-----------------------------------------------|
| 31:1  | RESERVED        | NONE   | 0h      | Reserved                                      |
| 0     | SRAM_ENABLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for sram_pend |

## 14.5.3.2.9 PSRAMECC\_16K\_ECC\_AGGR\_DED\_EOI\_REG Register

## 14.5.3.2.9.1 PSRAMECC\_16K\_ECC\_AGGR\_DED\_EOI\_REG Register (Offset = 13Ch) [reset = 0h]

EOI Register

Return to Summary Table

## Table 14-10335. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC_16K0   | 3F00 113Ch         |

## Figure 14-5113. PSRAMECC\_16K\_ECC\_AGGR\_DED\_EOI\_REG Name Register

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

## Table 14-10336. PSRAMECC\_16K\_ECC\_AGGR\_DED\_EOI\_REG Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved      |
| 0     | EOI_WR   | R/W1TS | 0h      | EOI Register  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.5.3.2.10 PSRAMECC\_16K\_ECC\_AGGR\_DED\_STATUS\_REG0 Register

## 14.5.3.2.10.1 PSRAMECC\_16K\_ECC\_AGGR\_DED\_STATUS\_REG0 Register (Offset = 140h) [reset = 0h]

Interrupt Status Register 0

Return to Summary Table

## Table 14-10337. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC_16K0   | 3F00 1140h         |

## Figure 14-5114. PSRAMECC\_16K\_ECC\_AGGR\_DED\_STATUS\_REG0 Name Register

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

## Table 14-10338. PSRAMECC\_16K\_ECC\_AGGR\_DED\_STATUS\_REG0 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                            |
|-------|-----------|--------|---------|----------------------------------------|
| 31:1  | RESERVED  | NONE   | 0h      | Reserved                               |
| 0     | SRAM_PEND | R/W1TS | 0h      | Interrupt Pending Status for sram_pend |

## 14.5.3.2.11 PSRAMECC\_16K\_ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register

## 14.5.3.2.11.1 PSRAMECC\_16K\_ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register (Offset = 180h) [reset = 0h]

Interrupt Enable Set Register 0

Return to Summary Table

Table 14-10339. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC_16K0   | 3F00 1180h         |

## Figure 14-5115. PSRAMECC\_16K\_ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Name Register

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

## Table 14-10340. PSRAMECC\_16K\_ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                 |
|-------|-----------------|--------|---------|---------------------------------------------|
| 31:1  | RESERVED        | NONE   | 0h      | Reserved                                    |
| 0     | SRAM_ENABLE_SET | R/W1TS | 0h      | Interrupt Enable Set Register for sram_pend |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.5.3.2.12 PSRAMECC\_16K\_ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register

## 14.5.3.2.12.1 PSRAMECC\_16K\_ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register (Offset = 1C0h) [reset = 0h]

Interrupt Enable Clear Register 0

Return to Summary Table

## Table 14-10341. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC_16K0   | 3F00 11C0h         |

## Figure 14-5116. PSRAMECC\_16K\_ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Name Register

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

## Table 14-10342. PSRAMECC\_16K\_ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                   |
|-------|-----------------|--------|---------|-----------------------------------------------|
| 31:1  | RESERVED        | NONE   | 0h      | Reserved                                      |
| 0     | SRAM_ENABLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for sram_pend |

## 14.5.3.2.13 PSRAMECC\_16K\_ECC\_AGGR\_AGGR\_ENABLE\_SET Register

## 14.5.3.2.13.1 PSRAMECC\_16K\_ECC\_AGGR\_AGGR\_ENABLE\_SET Register (Offset = 200h) [reset = 0h]

AGGR interrupt enable set Register

Return to Summary Table

## Table 14-10343. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC_16K0   | 3F00 1200h         |

## Figure 14-5117. PSRAMECC\_16K\_ECC\_AGGR\_AGGR\_ENABLE\_SET Name Register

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

## Table 14-10344. PSRAMECC\_16K\_ECC\_AGGR\_AGGR\_ENABLE\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                   |
|-------|----------|--------|---------|-----------------------------------------------|
| 31:2  | RESERVED | NONE   | 0h      | Reserved                                      |
| 1     | TIMEOUT  | R/W1TS | 0h      | interrupt enable set for svbus timeout errors |
| 0     | PARITY   | R/W1TS | 0h      | interrupt enable set for parity errors        |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.5.3.2.14 PSRAMECC\_16K\_ECC\_AGGR\_AGGR\_ENABLE\_CLR Register

## 14.5.3.2.14.1 PSRAMECC\_16K\_ECC\_AGGR\_AGGR\_ENABLE\_CLR Register (Offset = 204h) [reset = 0h]

AGGR interrupt enable clear Register

Return to Summary Table

## Table 14-10345. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC_16K0   | 3F00 1204h         |

Figure 14-5118. PSRAMECC\_16K\_ECC\_AGGR\_AGGR\_ENABLE\_CLR Name Register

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

## Table 14-10346. PSRAMECC\_16K\_ECC\_AGGR\_AGGR\_ENABLE\_CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                     |
|-------|----------|--------|---------|-------------------------------------------------|
| 31:2  | RESERVED | NONE   | 0h      | Reserved                                        |
| 1     | TIMEOUT  | R/W1TC | 0h      | interrupt enable clear for svbus timeout errors |
| 0     | PARITY   | R/W1TC | 0h      | interrupt enable clear for parity errors        |

## 14.5.3.2.15 PSRAMECC\_16K\_ECC\_AGGR\_AGGR\_STATUS\_SET Register

## 14.5.3.2.15.1 PSRAMECC\_16K\_ECC\_AGGR\_AGGR\_STATUS\_SET Register (Offset = 208h) [reset = 0h]

AGGR interrupt status set Register

Return to Summary Table

Table 14-10347. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC_16K0   | 3F00 1208h         |

Figure 14-5119. PSRAMECC\_16K\_ECC\_AGGR\_AGGR\_STATUS\_SET Name Register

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

## Table 14-10348. PSRAMECC\_16K\_ECC\_AGGR\_AGGR\_STATUS\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                   |
|-------|----------|--------|---------|-----------------------------------------------|
| 31:4  | RESERVED | NONE   | 0h      | Reserved                                      |
| 3:2   | TIMEOUT  | R/WI   | 0h      | interrupt status set for svbus timeout errors |
| 1:0   | PARITY   | R/WI   | 0h      | interrupt status set for parity errors        |

<!-- image -->

<!-- image -->

## 14.5.3.2.16 PSRAMECC\_16K\_ECC\_AGGR\_AGGR\_STATUS\_CLR Register

## 14.5.3.2.16.1 PSRAMECC\_16K\_ECC\_AGGR\_AGGR\_STATUS\_CLR Register (Offset = 20Ch) [reset = 0h]

AGGR interrupt status clear Register

Return to Summary Table

Table 14-10349. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| PSRAMECC_16K0   | 3F00 120Ch         |

Figure 14-5120. PSRAMECC\_16K\_ECC\_AGGR\_AGGR\_STATUS\_CLR Name Register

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

## Table 14-10350. PSRAMECC\_16K\_ECC\_AGGR\_AGGR\_STATUS\_CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                     |
|-------|----------|--------|---------|-------------------------------------------------|
| 31:4  | RESERVED | NONE   | 0h      | Reserved                                        |
| 3:2   | TIMEOUT  | R/WD   | 0h      | interrupt status clear for svbus timeout errors |
| 1:0   | PARITY   | R/WD   | 0h      | interrupt status clear for parity errors        |

## 14.5.3.2.17 PSRAMECC\_16K\_RAM\_RAM\_REG\_j Register

## 14.5.3.2.17.1 PSRAMECC\_16K\_RAM\_RAM\_REG\_j Register (Offset = 0h) [reset = 0h]

The RAM memory words provide memory mapped random access data storage.

Return to Summary Table

Table 14-10351. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| PSRAMECC_16K0   | 7000 0000h + formula |

## Figure 14-5121. PSRAMECC\_16K\_RAM\_RAM\_REG\_j Name Register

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

## Table 14-10352. PSRAMECC\_16K\_RAM\_RAM\_REG\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                       |
|-------|---------|--------|---------|---------------------------------------------------|
| 31:24 | BYTE3   | R/W    | 0h      | This is the MS byte Reset Source: rst_mod_g_rst_n |
| 23:16 | BYTE2   | R/W    | 0h      | This is the UM byte Reset Source: rst_mod_g_rst_n |
| 15:8  | BYTE1   | R/W    | 0h      | This is the LM byte Reset Source: rst_mod_g_rst_n |
| 7:0   | BYTE0   | R/W    | 0h      | This is the LS byte Reset Source: rst_mod_g_rst_n |

<!-- image -->