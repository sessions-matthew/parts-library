## 14.8.4.7.2.159 MMC\_SSCFG\_PHY\_STAT\_2\_REG Register

## 14.8.4.7.2.159.1 MMC\_SSCFG\_PHY\_STAT\_2\_REG Register (Offset = 134h) [reset = 0h]

The PHY Status 2 Register contains various fields to reflect the status of the eMMC/SD PHY ports. For detailed functionality of the eMMC/SD PHY status ports please refer to its specification listed in Section 1.2.

Return to Summary Table

Table 14-18776. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MMCSD1          | 0FA0 8134h         |
| MMCSD2          | 0FA2 8134h         |

## Figure 14-9286. MMC\_SSCFG\_PHY\_STAT\_2\_REG Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18777. MMC\_SSCFG\_PHY\_STAT\_2\_REG Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:0  | RESERVED | NONE   | 0h      | Reserved      |

## 14.8.5 Industrial and Control Interfaces Registers

<!-- image -->

<!-- image -->

## 14.8.5.1 MCAN

## MCAN

14.8.5.1.1 MCAN Summaries

## MCAN Summaries

Table 14-18778. MCAN Registers, Base Address=2070 0000h, Length=256

| Offset   |   Length | Register Name                     | MCAN0 Physical Address   | MCU_MCAN0 Physical Address   | MCU_MCAN1 Physical Address   |
|----------|----------|-----------------------------------|--------------------------|------------------------------|------------------------------|
| 0h       |       32 | MCAN_PID                          | 2070 0000h               | 04E0 9000h                   | 04E1 9000h                   |
| 4h       |       32 | MCAN_CTRL                         | 2070 0004h               | 04E0 9004h                   | 04E1 9004h                   |
| 8h       |       32 | MCAN_STAT                         | 2070 0008h               | 04E0 9008h                   | 04E1 9008h                   |
| Ch       |       32 | MCAN_ICS                          | 2070 000Ch               | 04E0 900Ch                   | 04E1 900Ch                   |
| 10h      |       32 | MCAN_IRS                          | 2070 0010h               | 04E0 9010h                   | 04E1 9010h                   |
| 14h      |       32 | MCAN_IECS                         | 2070 0014h               | 04E0 9014h                   | 04E1 9014h                   |
| 18h      |       32 | MCAN_IE                           | 2070 0018h               | 04E0 9018h                   | 04E1 9018h                   |
| 1Ch      |       32 | MCAN_IES                          | 2070 001Ch               | 04E0 901Ch                   | 04E1 901Ch                   |
| 20h      |       32 | MCAN_EOI                          | 2070 0020h               | 04E0 9020h                   | 04E1 9020h                   |
| 24h      |       32 | MCAN_EXT_TS_PRESCALER             | 2070 0024h               | 04E0 9024h                   | 04E1 9024h                   |
| 28h      |       32 | MCAN_EXT_TS_UNSERVICED_I NTR_CNTR | 2070 0028h               | 04E0 9028h                   | 04E1 9028h                   |

Table 14-18779. MCAN\_CORE Registers, Base Address=2070 1000h, Length=512

| Offset   |   Length | Register Name        | MCAN0 Physical Address   | MCU_MCAN0 Physical Address   | MCU_MCAN1 Physical Address   |
|----------|----------|----------------------|--------------------------|------------------------------|------------------------------|
| 0h       |       32 | MCAN_CORE_CREL       | 2070 1000h               | 04E0 8000h                   | 04E1 8000h                   |
| 4h       |       32 | MCAN_CORE_ENDN       | 2070 1004h               | 04E0 8004h                   | 04E1 8004h                   |
| 8h       |       32 | MCAN_CORE_CUST       | 2070 1008h               | 04E0 8008h                   | 04E1 8008h                   |
| Ch       |       32 | MCAN_CORE_DBTP       | 2070 100Ch               | 04E0 800Ch                   | 04E1 800Ch                   |
| 10h      |       32 | MCAN_CORE_TEST       | 2070 1010h               | 04E0 8010h                   | 04E1 8010h                   |
| 14h      |       32 | MCAN_CORE_RWD        | 2070 1014h               | 04E0 8014h                   | 04E1 8014h                   |
| 18h      |       32 | MCAN_CORE_CCCR       | 2070 1018h               | 04E0 8018h                   | 04E1 8018h                   |
| 1Ch      |       32 | MCAN_CORE_NBTP       | 2070 101Ch               | 04E0 801Ch                   | 04E1 801Ch                   |
| 20h      |       32 | MCAN_CORE_TSCC       | 2070 1020h               | 04E0 8020h                   | 04E1 8020h                   |
| 24h      |       32 | MCAN_CORE_TSCV       | 2070 1024h               | 04E0 8024h                   | 04E1 8024h                   |
| 28h      |       32 | MCAN_CORE_TOCC       | 2070 1028h               | 04E0 8028h                   | 04E1 8028h                   |
| 2Ch      |       32 | MCAN_CORE_TOCV       | 2070 102Ch               | 04E0 802Ch                   | 04E1 802Ch                   |
| 30h      |       32 | MCAN_CORE_RESERVED00 | 2070 1030h               | 04E0 8030h                   | 04E1 8030h                   |
| 34h      |       32 | MCAN_CORE_RESERVED11 | 2070 1034h               | 04E0 8034h                   | 04E1 8034h                   |
| 38h      |       32 | MCAN_CORE_RESERVED22 | 2070 1038h               | 04E0 8038h                   | 04E1 8038h                   |
| 3Ch      |       32 | MCAN_CORE_RESERVED33 | 2070 103Ch               | 04E0 803Ch                   | 04E1 803Ch                   |
| 40h      |       32 | MCAN_CORE_ECR        | 2070 1040h               | 04E0 8040h                   | 04E1 8040h                   |
| 44h      |       32 | MCAN_CORE_PSR        | 2070 1044h               | 04E0 8044h                   | 04E1 8044h                   |
| 48h      |       32 | MCAN_CORE_TDCR       | 2070 1048h               | 04E0 8048h                   | 04E1 8048h                   |
| 4Ch      |       32 | MCAN_CORE_RESERVED44 | 2070 104Ch               | 04E0 804Ch                   | 04E1 804Ch                   |
| 50h      |       32 | MCAN_CORE_IR         | 2070 1050h               | 04E0 8050h                   | 04E1 8050h                   |
| 54h      |       32 | MCAN_CORE_IE         | 2070 1054h               | 04E0 8054h                   | 04E1 8054h                   |

<!-- image -->

Table 14-18779. MCAN\_CORE Registers, Base Address=2070 1000h, Length=512 (continued)

| Offset   |   Length | Register Name   | Register Name           | MCAN0 Physical Address   | MCU_MCAN0 Physical Address   | MCU_MCAN1 Physical Address   |
|----------|----------|-----------------|-------------------------|--------------------------|------------------------------|------------------------------|
| 58h      |       32 | MCAN_CORE_ILS   |                         | 2070 1058h               | 04E0 8058h                   | 04E1 8058h                   |
| 5Ch      |       32 | MCAN_CORE_ILE   |                         | 2070 105Ch               | 04E0 805Ch                   | 04E1 805Ch                   |
| 60h      |       32 |                 | MCAN_CORE_RESERVED55    | 2070 1060h               | 04E0 8060h                   | 04E1 8060h                   |
| 64h      |       32 |                 | MCAN_CORE_RESERVED66    | 2070 1064h               | 04E0 8064h                   | 04E1 8064h                   |
| 68h      |       32 |                 | MCAN_CORE_RESERVED77    | 2070 1068h               | 04E0 8068h                   | 04E1 8068h                   |
| 6Ch      |       32 |                 | MCAN_CORE_RESERVED88    | 2070 106Ch               | 04E0 806Ch                   | 04E1 806Ch                   |
| 70h      |       32 |                 | MCAN_CORE_RESERVED99    | 2070 1070h               | 04E0 8070h                   | 04E1 8070h                   |
| 74h      |       32 |                 | MCAN_CORE_RESERVED1010  | 2070 1074h               | 04E0 8074h                   | 04E1 8074h                   |
| 78h      |       32 |                 | MCAN_CORE_RESERVED1111  | 2070 1078h               | 04E0 8078h                   | 04E1 8078h                   |
| 7Ch      |       32 |                 | MCAN_CORE_RESERVED1212  | 2070 107Ch               | 04E0 807Ch                   | 04E1 807Ch                   |
| 80h      |       32 | MCAN_CORE_GFC   |                         | 2070 1080h               | 04E0 8080h                   | 04E1 8080h                   |
| 84h      |       32 |                 | MCAN_CORE_SIDFC         | 2070 1084h               | 04E0 8084h                   | 04E1 8084h                   |
| 88h      |       32 |                 | MCAN_CORE_XIDFC         | 2070 1088h               | 04E0 8088h                   | 04E1 8088h                   |
| 8Ch      |       32 |                 | MCAN_CORE_RESERVED1313  | 2070 108Ch               | 04E0 808Ch                   | 04E1 808Ch                   |
| 90h      |       32 |                 | MCAN_CORE_XIDAM         | 2070 1090h               | 04E0 8090h                   | 04E1 8090h                   |
| 94h      |       32 | MCAN_CORE_HPMS  |                         | 2070 1094h               | 04E0 8094h                   | 04E1 8094h                   |
| 98h      |       32 |                 | MCAN_CORE_NDAT1         | 2070 1098h               | 04E0 8098h                   | 04E1 8098h                   |
| 9Ch      |       32 |                 | MCAN_CORE_NDAT2         | 2070 109Ch               | 04E0 809Ch                   | 04E1 809Ch                   |
| A0h      |       32 |                 | MCAN_CORE_RXF0C         | 2070 10A0h               | 04E0 80A0h                   | 04E1 80A0h                   |
| A4h      |       32 |                 | MCAN_CORE_RXF0S         | 2070 10A4h               | 04E0 80A4h                   | 04E1 80A4h                   |
| A8h      |       32 |                 | MCAN_CORE_RXF0A         | 2070 10A8h               | 04E0 80A8h                   | 04E1 80A8h                   |
| ACh      |       32 | MCAN_CORE_RXBC  |                         | 2070 10ACh               | 04E0 80ACh                   | 04E1 80ACh                   |
| B0h      |       32 |                 | MCAN_CORE_RXF1C         | 2070 10B0h               | 04E0 80B0h                   | 04E1 80B0h                   |
| B4h      |       32 |                 | MCAN_CORE_RXF1S         | 2070 10B4h               | 04E0 80B4h                   | 04E1 80B4h                   |
| B8h      |       32 |                 | MCAN_CORE_RXF1A         | 2070 10B8h               | 04E0 80B8h                   | 04E1 80B8h                   |
| BCh      |       32 |                 | MCAN_CORE_RXESC         | 2070 10BCh               | 04E0 80BCh                   | 04E1 80BCh                   |
| C0h      |       32 |                 | MCAN_CORE_TXBC          | 2070 10C0h               | 04E0 80C0h                   | 04E1 80C0h                   |
| C4h      |       32 |                 | MCAN_CORE_TXFQS         | 2070 10C4h               | 04E0 80C4h                   | 04E1 80C4h                   |
| C8h      |       32 |                 | MCAN_CORE_TXESC         | 2070 10C8h               | 04E0 80C8h                   | 04E1 80C8h                   |
| CCh      |       32 |                 | MCAN_CORE_TXBRP         | 2070 10CCh               | 04E0 80CCh                   | 04E1 80CCh                   |
| D0h      |       32 |                 | MCAN_CORE_TXBAR         | 2070 10D0h               | 04E0 80D0h                   | 04E1 80D0h                   |
| D4h      |       32 |                 | MCAN_CORE_TXBCR         | 2070 10D4h               | 04E0 80D4h                   | 04E1 80D4h                   |
| D8h      |       32 |                 | MCAN_CORE_TXBTO         | 2070 10D8h               | 04E0 80D8h                   | 04E1 80D8h                   |
| DCh      |       32 |                 | MCAN_CORE_TXBCF         | 2070 10DCh               | 04E0 80DCh                   | 04E1 80DCh                   |
| E0h      |       32 |                 | MCAN_CORE_TXBTIE        | 2070 10E0h               | 04E0 80E0h                   | 04E1 80E0h                   |
| E4h      |       32 |                 | MCAN_CORE_TXBCIE        | 2070 10E4h               | 04E0 80E4h                   | 04E1 80E4h                   |
| E8h      |       32 |                 | MCAN_CORE_RESERVED1414  | 2070 10E8h               | 04E0 80E8h                   | 04E1 80E8h                   |
| ECh      |       32 |                 | MCAN_CORE_RESERVED1515  | 2070 10ECh               | 04E0 80ECh                   | 04E1 80ECh                   |
| F0h      |       32 |                 | MCAN_CORE_TXEFC         | 2070 10F0h               | 04E0 80F0h                   | 04E1 80F0h                   |
| F4h      |       32 |                 | MCAN_CORE_TXEFS         | 2070 10F4h               | 04E0 80F4h                   | 04E1 80F4h                   |
| F8h      |       32 |                 | MCAN_CORE_TXEFA         | 2070 10F8h               | 04E0 80F8h                   | 04E1 80F8h                   |
| FCh      |       32 |                 | MCAN_CORE_RESERVED1616  | 2070 10FCh               | 04E0 80FCh                   | 04E1 80FCh                   |
| 100h     |       32 | 6_J             | MCAN_CORE_RESERVUPPER25 | 2070 1100h + formula     | 04E0 8100h + formula         | 04E1 8100h + formula         |

<!-- image -->

## Table 14-18780. MCAN\_MSGMEM\_RAM Registers, Base Address=2070 8000h, Length=32768

| Offset   |   Length | Register Name              | MCAN0 Physical Address   | MCU_MCAN0 Physical Address   | MCU_MCAN1 Physical Address   |
|----------|----------|----------------------------|--------------------------|------------------------------|------------------------------|
| 0h       |       32 | MCAN_MSGMEM_RAM_RAM_RE G_J | 2070 8000h + formula     | 04E0 0000h + formula         | 04E1 0000h + formula         |

Table 14-18781. ECC\_AGGR Registers, Base Address=2401 8000h, Length=1024

| Offset   |   Length | Register Name                 | MCAN0 Physical Address   | MCU_MCAN0 Physical Address   | MCU_MCAN1 Physical Address   |
|----------|----------|-------------------------------|--------------------------|------------------------------|------------------------------|
| 0h       |       32 | ECC_AGGR_REV                  | 2401 8000h               | 0470 1000h                   | 0470 2000h                   |
| 8h       |       32 | ECC_AGGR_VECTOR               | 2401 8008h               | 0470 1008h                   | 0470 2008h                   |
| Ch       |       32 | ECC_AGGR_STAT                 | 2401 800Ch               | 0470 100Ch                   | 0470 200Ch                   |
| 10h      |       32 | ECC_AGGR_RESERVED_SVBUS _J    | 2401 8010h + formula     | 0470 1010h + formula         | 0470 2010h + formula         |
| 3Ch      |       32 | ECC_AGGR_SEC_EOI_REG          | 2401 803Ch               | 0470 103Ch                   | 0470 203Ch                   |
| 40h      |       32 | ECC_AGGR_SEC_STATUS_REG0      | 2401 8040h               | 0470 1040h                   | 0470 2040h                   |
| 80h      |       32 | ECC_AGGR_SEC_ENABLE_SET_ REG0 | 2401 8080h               | 0470 1080h                   | 0470 2080h                   |
| C0h      |       32 | ECC_AGGR_SEC_ENABLE_CLR_ REG0 | 2401 80C0h               | 0470 10C0h                   | 0470 20C0h                   |
| 13Ch     |       32 | ECC_AGGR_DED_EOI_REG          | 2401 813Ch               | 0470 113Ch                   | 0470 213Ch                   |
| 140h     |       32 | ECC_AGGR_DED_STATUS_REG 0     | 2401 8140h               | 0470 1140h                   | 0470 2140h                   |
| 180h     |       32 | ECC_AGGR_DED_ENABLE_SET_ REG0 | 2401 8180h               | 0470 1180h                   | 0470 2180h                   |
| 1C0h     |       32 | ECC_AGGR_DED_ENABLE_CLR_ REG0 | 2401 81C0h               | 0470 11C0h                   | 0470 21C0h                   |
| 200h     |       32 | ECC_AGGR_AGGR_ENABLE_SE T     | 2401 8200h               | 0470 1200h                   | 0470 2200h                   |
| 204h     |       32 | ECC_AGGR_AGGR_ENABLE_CL R     | 2401 8204h               | 0470 1204h                   | 0470 2204h                   |
| 208h     |       32 | ECC_AGGR_AGGR_STATUS_SE T     | 2401 8208h               | 0470 1208h                   | 0470 2208h                   |
| 20Ch     |       32 | ECC_AGGR_AGGR_STATUS_CL R     | 2401 820Ch               | 0470 120Ch                   | 0470 220Ch                   |

14.8.5.1.2 MCAN Registers

MCAN Registers

## 14.8.5.1.2.1 MCAN\_PID Register

## 14.8.5.1.2.1.1 MCAN\_PID Register (Offset = 0h) [reset = 68E05901h]

The Revision Register contains the major and minor revisions for the module.

Return to Summary Table

Table 14-18782. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 0000h         |
| MCU_MCAN0       | 04E0 9000h         |
| MCU_MCAN1       | 04E1 9000h         |

## Figure 14-9287. MCAN\_PID Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| SCHEME    | SCHEME    | BU        | BU        | MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 1h        | 1h        | 2h        | 2h        | 8E0h      | 8E0h      | 8E0h      | 8E0h      |
| 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
| MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID | MODULE_ID |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 8E0h      | 8E0h      | 8E0h      | 8E0h      | 8E0h      | 8E0h      | 8E0h      | 8E0h      |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
|           |           | RTL       |           |           |           | MAJOR     |           |
|           |           | R         |           |           |           | R         |           |
|           |           | Bh        |           |           |           | 1h        |           |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| CUSTOM    | CUSTOM    | MINOR     | MINOR     | MINOR     | MINOR     | MINOR     | MINOR     |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 1h        | 1h        | 1h        | 1h        | 1h        | 1h        |

## Table 14-18783. MCAN\_PID Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                       |
|-------|-----------|--------|---------|---------------------------------------------------|
| 31:30 | SCHEME    | R      | 1h      | Scheme Reset Source: hsrst_n                      |
| 29:28 | BU        | R      | 2h      | Business Unit Reset Source: hsrst_n 2h Processors |
| 27:16 | MODULE_ID | R      | 8E0h    | Module ID Reset Source: hsrst_n                   |
| 15:11 | RTL       | R      | Bh      | RTL Revision Reset Source: hsrst_n                |
| 10:8  | MAJOR     | R      | 1h      | Major Revision Reset Source: hsrst_n              |
| 7:6   | CUSTOM    | R      | 0h      | Custom Reset Source: hsrst_n                      |
| 5:0   | MINOR     | R      | 1h      | Minor Revision Reset Source: hsrst_n              |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.2 MCAN\_CTRL Register

## 14.8.5.1.2.2.1 MCAN\_CTRL Register (Offset = 4h) [reset = 8h]

The Control Register contains general control bits for the MCANSS

Return to Summary Table

## Table 14-18784. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 0004h         |
| MCU_MCAN0       | 04E0 9004h         |
| MCU_MCAN1       | 04E1 9004h         |

## Figure 14-9288. MCAN\_CTRL Name Register

| 31       | 30              | 29         | 28           | 27            | 26       | 25       | 24       |
|----------|-----------------|------------|--------------|---------------|----------|----------|----------|
| RESERVED | RESERVED        | RESERVED   | RESERVED     | RESERVED      | RESERVED | RESERVED | RESERVED |
| NONE     | NONE            | NONE       | NONE         | NONE          | NONE     | NONE     | NONE     |
| 0h       | 0h              | 0h         | 0h           | 0h            | 0h       | 0h       | 0h       |
| 23       | 22              | 21         | 20           | 19            | 18       | 17       | 16       |
| RESERVED | RESERVED        | RESERVED   | RESERVED     | RESERVED      | RESERVED | RESERVED | RESERVED |
| NONE     | NONE            | NONE       | NONE         | NONE          | NONE     | NONE     | NONE     |
| 0h       | 0h              | 0h         | 0h           | 0h            | 0h       | 0h       | 0h       |
| 15       | 14              | 13         | 12           | 11            | 10       | 9        | 8        |
| RESERVED | RESERVED        | RESERVED   | RESERVED     | RESERVED      | RESERVED | RESERVED | RESERVED |
| NONE     | NONE            | NONE       | NONE         | NONE          | NONE     | NONE     | NONE     |
| 0h       | 0h              | 0h         | 0h           | 0h            | 0h       | 0h       | 0h       |
| 7        | 6               | 5          | 4            | 3             | 2        | 1        | 0        |
| RESERVED | EXT_TS_CNTR _EN | AUTOWAKEUP | WAKEUPREQE N | DBGSUSP_FR EE |          | RESERVED |          |
| NONE     | R/W             | R/W        | R/W          | R/W           |          | NONE     |          |
| 0h       | 0h              | 0h         | 0h           | 1h            |          | 0h       |          |

## Table 14-18785. MCAN\_CTRL Register Field Descriptions

| Bit   | Field          | Type   | Reset   | Description                                                                           |
|-------|----------------|--------|---------|---------------------------------------------------------------------------------------|
| 31:7  | RESERVED       | NONE   | 0h      | Reserved                                                                              |
| 6     | EXT_TS_CNTR_EN | R/W    | 0h      | External Timestamp Counter Enable Reset Source: hsrst_n                               |
| 5     | AUTOWAKEUP     | R/W    | 0h      | Automatic Wakeup Enable Reset Source: hsrst_n                                         |
| 4     | WAKEUPREQEN    | R/W    | 0h      | Wakeup Request Enable Reset Source: hsrst_n                                           |
| 3     | DBGSUSP_FREE   | R/W    | 1h      | Debug Suspend Reset Source: hsrst_n 0h Honor debug suspend 1h Disregard debug suspend |
| 2:0   | RESERVED       | NONE   | 0h      | Reserved                                                                              |

## 14.8.5.1.2.3 MCAN\_STAT Register

## 14.8.5.1.2.3.1 MCAN\_STAT Register (Offset = 8h) [reset = 0h]

The Status register provide general status bits for the MCANSS

Return to Summary Table

## Table 14-18786. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 0008h         |
| MCU_MCAN0       | 04E0 9008h         |
| MCU_MCAN1       | 04E1 9008h         |

## Figure 14-9289. MCAN\_STAT Name Register

| 31       | 30       | 29       | 28       | 27       | 26           | 25             | 24       |
|----------|----------|----------|----------|----------|--------------|----------------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED     | RESERVED       | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE         | NONE           | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h           | 0h             | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18           | 17             | 16       |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED     | RESERVED       | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE         | NONE           | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h           | 0h             | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10           | 9              | 8        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED     | RESERVED       | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE         | NONE           | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h           | 0h             | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2            | 1              | 0        |
|          |          | RESERVED |          |          | ENABLE_FDO E | MEM_INIT_DO NE | RESERVED |
|          |          | NONE     |          |          | R            | R              | NONE     |
|          |          | 0h       |          |          | X            | 0h             | 0h       |

## Table 14-18787. MCAN\_STAT Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                                                                                                                            |
|-------|---------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:3  | RESERVED      | NONE   | 0h      | Reserved                                                                                                                                               |
| 2     | ENABLE_FDOE   | R      | X       | Enable FD (Flexible Data-Rate) Configuration Reflects the value of mcanss_enable_fdoe configuration port, Reset Source: hsrst_n xh mcanss_enable_fdoe. |
| 1     | MEM_INIT_DONE | R      | 0h      | Memory Initialization Reset Source: hsrst_n 0h Memory initialization is in progress 1h Memory intialization done                                       |
| 0     | RESERVED      | NONE   | 0h      | Reserved                                                                                                                                               |

<!-- image -->

<!-- image -->

## 14.8.5.1.2.4 MCAN\_ICS Register

## 14.8.5.1.2.4.1 MCAN\_ICS Register (Offset = Ch) [reset = 0h]

Write to clear interrupt bits

Return to Summary Table

## Table 14-18788. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 000Ch         |
| MCU_MCAN0       | 04E0 900Ch         |
| MCU_MCAN1       | 04E1 900Ch         |

## Figure 14-9290. MCAN\_ICS Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24                |
|----------|----------|----------|----------|----------|----------|----------|-------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED          |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE              |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16                |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED          |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE              |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8                 |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED          |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE              |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0                 |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | EXT_TS_CNTR _OVFL |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | W                 |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |

## Table 14-18789. MCAN\_ICS Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                                                                        |
|-------|------------------|--------|---------|----------------------------------------------------------------------------------------------------|
| 31:1  | RESERVED         | NONE   | 0h      | Reserved                                                                                           |
| 0     | EXT_TS_CNTR_OVFL | W      | 0h      | External Timestamp Counter Overflow Interrupt Status Write 1h to clear bits. Reset Source: hsrst_n |

## 14.8.5.1.2.5 MCAN\_IRS Register

## 14.8.5.1.2.5.1 MCAN\_IRS Register (Offset = 10h) [reset = 0h]

Read raw interrupt status. Write '1' to set interrupt bits.

Return to Summary Table

## Table 14-18790. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 0010h         |
| MCU_MCAN0       | 04E0 9010h         |
| MCU_MCAN1       | 04E1 9010h         |

## Figure 14-9291. MCAN\_IRS Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24                |
|----------|----------|----------|----------|----------|----------|----------|-------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED          |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE              |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16                |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED          |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE              |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8                 |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED          |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE              |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0                 |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | EXT_TS_CNTR _OVFL |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TS            |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |

## Table 14-18791. MCAN\_IRS Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                                                                      |
|-------|------------------|--------|---------|--------------------------------------------------------------------------------------------------|
| 31:1  | RESERVED         | NONE   | 0h      | Reserved                                                                                         |
| 0     | EXT_TS_CNTR_OVFL | R/W1TS | 0h      | External Timestamp Counter Overflow Interrupt Status Write 1h to set bits. Reset Source: hsrst_n |

<!-- image -->

<!-- image -->

## 14.8.5.1.2.6 MCAN\_IECS Register

## 14.8.5.1.2.6.1 MCAN\_IECS Register (Offset = 14h) [reset = 0h]

Write to clear interrupt enable bits

Return to Summary Table

## Table 14-18792. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 0014h         |
| MCU_MCAN0       | 04E0 9014h         |
| MCU_MCAN1       | 04E1 9014h         |

## Figure 14-9292. MCAN\_IECS Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24                |
|----------|----------|----------|----------|----------|----------|----------|-------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED          |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE              |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16                |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED          |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE              |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8                 |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED          |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE              |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0                 |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | EXT_TS_CNTR _OVFL |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | W1TC              |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |

## Table 14-18793. MCAN\_IECS Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                                                                 |
|-------|------------------|--------|---------|---------------------------------------------------------------------------------------------|
| 31:1  | RESERVED         | NONE   | 0h      | Reserved                                                                                    |
| 0     | EXT_TS_CNTR_OVFL | W1TC   | 0h      | External Timestamp Counter Overflow Interrupt Write 1h to clear bits. Reset Source: hsrst_n |

## 14.8.5.1.2.7 MCAN\_IE Register

## 14.8.5.1.2.7.1 MCAN\_IE Register (Offset = 18h) [reset = 0h]

Read interrupt Enable

Return to Summary Table

## Table 14-18794. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 0018h         |
| MCU_MCAN0       | 04E0 9018h         |
| MCU_MCAN1       | 04E1 9018h         |

## Figure 14-9293. MCAN\_IE Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24                |
|----------|----------|----------|----------|----------|----------|----------|-------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED          |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE              |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16                |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED          |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE              |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8                 |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED          |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE              |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0                 |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | EXT_TS_CNTR _OVFL |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TS            |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |

## Table 14-18795. MCAN\_IE Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                                                               |
|-------|------------------|--------|---------|-------------------------------------------------------------------------------------------|
| 31:1  | RESERVED         | NONE   | 0h      | Reserved                                                                                  |
| 0     | EXT_TS_CNTR_OVFL | R/W1TS | 0h      | External Timestamp Counter Overflow Interrupt Write 1h to set bits. Reset Source: hsrst_n |

<!-- image -->

<!-- image -->

## 14.8.5.1.2.8 MCAN\_IES Register

## 14.8.5.1.2.8.1 MCAN\_IES Register (Offset = 1Ch) [reset = 0h]

Read Enabled Interrupts

Return to Summary Table

## Table 14-18796. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 001Ch         |
| MCU_MCAN0       | 04E0 901Ch         |
| MCU_MCAN1       | 04E1 901Ch         |

## Figure 14-9294. MCAN\_IES Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24                |
|----------|----------|----------|----------|----------|----------|----------|-------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED          |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE              |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16                |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED          |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE              |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8                 |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED          |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE              |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0                 |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | EXT_TS_CNTR _OVFL |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R                 |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                |

## Table 14-18797. MCAN\_IES Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                                         |
|-------|------------------|--------|---------|---------------------------------------------------------------------|
| 31:1  | RESERVED         | NONE   | 0h      | Reserved                                                            |
| 0     | EXT_TS_CNTR_OVFL | R      | 0h      | External Timestamp Counter Overflow Interrupt Reset Source: hsrst_n |

## 14.8.5.1.2.9 MCAN\_EOI Register

## 14.8.5.1.2.9.1 MCAN\_EOI Register (Offset = 20h) [reset = 0h]

End of Interrupt Register

Return to Summary Table

## Table 14-18798. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 0020h         |
| MCU_MCAN0       | 04E0 9020h         |
| MCU_MCAN1       | 04E1 9020h         |

## Figure 14-9295. MCAN\_EOI Name Register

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
| EOI      | EOI      | EOI      | EOI      | EOI      | EOI      | EOI      | EOI      |
| W        | W        | W        | W        | W        | W        | W        | W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18799. MCAN\_EOI Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                              |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                 |
| 7:0   | EOI      | W      | 0h      | End Of Interrupt Write with bit position of the targeted interrupt (example: external timestamp is bit 0). Upon write, level interrupt will clear and if unserviced interrupt counter > 1h will issue another pulse interrupt. Reset Source: hsrst_n 0h EOI value for external timestamp interrupt 1h EOI value for mcan[0] interrupt 2h EOI value for mcan[1] interrupt |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.10 MCAN\_EXT\_TS\_PRESCALER Register

## 14.8.5.1.2.10.1 MCAN\_EXT\_TS\_PRESCALER Register (Offset = 24h) [reset = 0h]

External TImeStamp PreScaler

Return to Summary Table

## Table 14-18800. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 0024h         |
| MCU_MCAN0       | 04E0 9024h         |
| MCU_MCAN1       | 04E1 9024h         |

## Figure 14-9296. MCAN\_EXT\_TS\_PRESCALER Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED  |
| NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      | NONE      |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
| PRESCALER | PRESCALER | PRESCALER | PRESCALER | PRESCALER | PRESCALER | PRESCALER | PRESCALER |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
| PRESCALER | PRESCALER | PRESCALER | PRESCALER | PRESCALER | PRESCALER | PRESCALER | PRESCALER |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| PRESCALER | PRESCALER | PRESCALER | PRESCALER | PRESCALER | PRESCALER | PRESCALER | PRESCALER |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-18801. MCAN\_EXT\_TS\_PRESCALER Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                          |
|-------|-----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:24 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                             |
| 23:0  | PRESCALER | R/W    | 0h      | External Timestamp Prescaler Reload Value External timestamp count rate is host clock rate divided by this value with one exception - a value of 0h has the same effect as 1h. Reset Source: hsrst_n |

## 14.8.5.1.2.11 MCAN\_EXT\_TS\_UNSERVICED\_INTR\_CNTR Register

## 14.8.5.1.2.11.1 MCAN\_EXT\_TS\_UNSERVICED\_INTR\_CNTR Register (Offset = 28h) [reset = 0h]

External TImeStamp Unserviced Interrupts Counter

Return to Summary Table

## Table 14-18802. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 0028h         |
| MCU_MCAN0       | 04E0 9028h         |
| MCU_MCAN1       | 04E1 9028h         |

## Figure 14-9297. MCAN\_EXT\_TS\_UNSERVICED\_INTR\_CNTR Name Register

| 31                        | 30                        | 29                        | 28                        | 27                        | 26                        | 25                        | 24                        |
|---------------------------|---------------------------|---------------------------|---------------------------|---------------------------|---------------------------|---------------------------|---------------------------|
| RESERVED                  | RESERVED                  | RESERVED                  | RESERVED                  | RESERVED                  | RESERVED                  | RESERVED                  | RESERVED                  |
| 22                        | 22                        | 22                        | 22                        | 22                        | 22                        | 22                        | 22                        |
| 21                        | 21                        | 21                        | 21                        | 21                        | 21                        | 21                        | 21                        |
| 23 20 15                  | 19                        | 18 NONE 0h                | 17                        | 16                        | RESERVED                  | 14                        | 13                        |
| 12                        | 12                        | 12                        | 12                        | 12                        | 12                        | 12                        | 12                        |
| 11                        | 11                        | 11                        | 11                        | 11                        | 11                        | 11                        | 11                        |
| 10                        | 10                        | 10                        | 10                        | 10                        | 10                        | 10                        | 10                        |
| 9 7                       | 8                         | RESERVED NONE 0h          | 6                         | 5                         | 4                         | 3                         | 2                         |
| 1                         | 1                         | 1                         | 1                         | 1                         | 1                         | 1                         | 1                         |
| 0                         | 0                         | 0                         | 0                         | 0                         | 0                         | 0                         | 0                         |
| RESERVED EXT_TS_INTR_CNTR | RESERVED EXT_TS_INTR_CNTR | RESERVED EXT_TS_INTR_CNTR | RESERVED EXT_TS_INTR_CNTR | RESERVED EXT_TS_INTR_CNTR | RESERVED EXT_TS_INTR_CNTR | RESERVED EXT_TS_INTR_CNTR | RESERVED EXT_TS_INTR_CNTR |
| NONE R 0h 0h              |                           |                           |                           |                           |                           |                           |                           |

## Table 14-18803. MCAN\_EXT\_TS\_UNSERVICED\_INTR\_CNTR Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                                                                                             |
|-------|------------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------|
| 31:5  | RESERVED         | NONE   | 0h      | Reserved                                                                                                                |
| 4:0   | EXT_TS_INTR_CNTR | R      | 0h      | Number of Unserviced Rollover Interrupts If > 1h an EOI write will issue another pulse interrupt. Reset Source: hsrst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.12 MCAN\_CORE\_CREL Register

## 14.8.5.1.2.12.1 MCAN\_CORE\_CREL Register (Offset = 0h) [reset = 32380608h]

Release dependent constant (version + date)

Return to Summary Table

## Table 14-18804. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1000h         |
| MCU_MCAN0       | 04E0 8000h         |
| MCU_MCAN1       | 04E1 8000h         |

## Figure 14-9298. MCAN\_CORE\_CREL Name Register

| 31      | 30      | 29      | 28      | 27   | 26   | 25   | 24   |
|---------|---------|---------|---------|------|------|------|------|
| REL     | REL     | REL     | REL     | STEP | STEP | STEP | STEP |
| R       | R       | R       | R       | R    | R    | R    | R    |
| 3h      | 3h      | 3h      | 3h      | 2h   | 2h   | 2h   | 2h   |
| 23      | 22      | 21      | 20      | 19   | 18   | 17   | 16   |
| SUBSTEP | SUBSTEP | SUBSTEP | SUBSTEP | YEAR | YEAR | YEAR | YEAR |
| R       | R       | R       | R       | R    | R    | R    | R    |
| 3h      | 3h      | 3h      | 3h      | 8h   | 8h   | 8h   | 8h   |
| 15      | 14      | 13      | 12      | 11   | 10   | 9    | 8    |
| MON     | MON     | MON     | MON     | MON  | MON  | MON  | MON  |
| R       | R       | R       | R       | R    | R    | R    | R    |
| 6h      | 6h      | 6h      | 6h      | 6h   | 6h   | 6h   | 6h   |
| 7       | 6       | 5       | 4       | 3    | 2    | 1    | 0    |
| DAY     | DAY     | DAY     | DAY     | DAY  | DAY  | DAY  | DAY  |
| R       | R       | R       | R       | R    | R    | R    | R    |
| 8h      | 8h      | 8h      | 8h      | 8h   | 8h   | 8h   | 8h   |

## Table 14-18805. MCAN\_CORE\_CREL Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                          |
|-------|---------|--------|---------|----------------------------------------------------------------------|
| 31:28 | REL     | R      | 3h      | Core Release One digit, BCD-coded. Reset Source: hsrst_n             |
| 27:24 | STEP    | R      | 2h      | Step of Core Release One digit, BCD-coded. Reset Source: hsrst_n     |
| 23:20 | SUBSTEP | R      | 3h      | Sub-step of Core Release One digit, BCD-coded. Reset Source: hsrst_n |
| 19:16 | YEAR    | R      | 8h      | Time Stamp Year One digit, BCD-coded. Reset Source: hsrst_n          |
| 15:8  | MON     | R      | 6h      | Time Stamp Month Two digits, BCD-coded. Reset Source: hsrst_n        |

<!-- image -->

## Table 14-18805. MCAN\_CORE\_CREL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                 |
|-------|---------|--------|---------|-------------------------------------------------------------|
| 7:0   | DAY     | R      | 8h      | Time Stamp Day Two digits, BCD-coded. Reset Source: hsrst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.13 MCAN\_CORE\_ENDN Register

## 14.8.5.1.2.13.1 MCAN\_CORE\_ENDN Register (Offset = 4h) [reset = 87654321h]

Constant "0x8765 4321"

Return to Summary Table

## Table 14-18806. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1004h         |
| MCU_MCAN0       | 04E0 8004h         |
| MCU_MCAN1       | 04E1 8004h         |

## Figure 14-9299. MCAN\_CORE\_ENDN Name Register

| 31        | 30        | 29        | 28        | 27        | 26        | 25        | 24        |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| ETV       | ETV       | ETV       | ETV       | ETV       | ETV       | ETV       | ETV       |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 87654321h | 87654321h | 87654321h | 87654321h | 87654321h | 87654321h | 87654321h | 87654321h |
| 23        | 22        | 21        | 20        | 19        | 18        | 17        | 16        |
| ETV       | ETV       | ETV       | ETV       | ETV       | ETV       | ETV       | ETV       |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 87654321h | 87654321h | 87654321h | 87654321h | 87654321h | 87654321h | 87654321h | 87654321h |
| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
| ETV       | ETV       | ETV       | ETV       | ETV       | ETV       | ETV       | ETV       |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 87654321h | 87654321h | 87654321h | 87654321h | 87654321h | 87654321h | 87654321h | 87654321h |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| ETV       | ETV       | ETV       | ETV       | ETV       | ETV       | ETV       | ETV       |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 87654321h | 87654321h | 87654321h | 87654321h | 87654321h | 87654321h | 87654321h | 87654321h |

## Table 14-18807. MCAN\_CORE\_ENDN Register Field Descriptions

| Bit   | Field   | Type   | Reset     | Description                                                                          |
|-------|---------|--------|-----------|--------------------------------------------------------------------------------------|
| 31:0  | ETV     | R      | 87654321h | Endianness Test Value The endianness test value is 8765 4321h. Reset Source: hsrst_n |

## 14.8.5.1.2.14 MCAN\_CORE\_CUST Register

## 14.8.5.1.2.14.1 MCAN\_CORE\_CUST Register (Offset = 8h) [reset = 0h]

Optional customer-specific register

Return to Summary Table

## Table 14-18808. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1008h         |
| MCU_MCAN0       | 04E0 8008h         |
| MCU_MCAN1       | 04E1 8008h         |

## Figure 14-9300. MCAN\_CORE\_CUST Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18809. MCAN\_CORE\_CUST Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:0  | RESERVED | NONE   | 0h      | Reserved      |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.15 MCAN\_CORE\_DBTP Register

## 14.8.5.1.2.15.1 MCAN\_CORE\_DBTP Register (Offset = Ch) [reset = A33h]

Configuration of data phase bit timing, transmitter delay compensation enable

Return to Summary Table

## Table 14-18810. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 100Ch         |
| MCU_MCAN0       | 04E0 800Ch         |
| MCU_MCAN1       | 04E1 800Ch         |

## Figure 14-9301. MCAN\_CORE\_DBTP Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| 22       | 22       | 22       | 22       | 22       | 22       | 22       | 22       |
| 21       | 21       | 21       | 21       | 21       | 21       | 21       | 21       |
| 23 20    | 19       | 18       | 17       | 16       | TDC      | RESERVED |          |
| NONE     |          |          | DBRP     |          | R/W      |          |          |
| 0h       |          |          | R/W      |          | 0h       |          |          |
| 14       |          |          | 0h       |          | 15 13    |          |          |
| 12       | 11       | 10       | 9        | 8        | RESERVED |          | DTSEG1   |
|          |          |          |          | R/W      |          |          |          |
| 7        |          |          |          | 0        | 5        |          | 6        |
| 4        |          | 3        | 2        | 1        | DTSEG2   |          |          |
| DSJW     | DSJW     | DSJW     |          |          |          |          |          |
|          |          |          | R/W      |          |          |          |          |
| 3h       |          |          | 3h       |          |          |          |          |

## Table 14-18811. MCAN\_CORE\_DBTP Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                             |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:24 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                |
| 23    | TDC      | R/W    | 0h      | Transmitter Delay Compensation Reset Source: hsrst_n 0h Transmitter Delay Compensation disabled 1h Transmitter Delay Compensation enabled                                                                                                                                                                                                                                               |
| 22:21 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                |
| 20:16 | DBRP     | R/W    | 0h      | Data Baud Rate Prescaler The value by which the oscillator frequency is divided for generating the bit time quanta. The bit time is built up from a multiple of this quanta. Valid values for the Baud Rate Prescaler are 0 to 31 (0h-1Fh). The actual interpretation by the hardware of this value is such that one more than the value programmed here is used. Reset Source: hsrst_n |
| 15:13 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                |

<!-- image -->

## Table 14-18811. MCAN\_CORE\_DBTP Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                       |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 12:8  | DTSEG1  | R/W    | Ah      | Data time segment before sample point Valid values are 0 to 31 (0h-1Fh). The actual interpretation by the hardware of this value is such that one more than the programmed value is used. Reset Source: hsrst_n   |
| 7:4   | DTSEG2  | R/W    | 3h      | Data time segment after sample point Valid values are 0 to 15 (0h-Fh). The actual interpretation by the hardware of this value is such that one more than the programmed value is used. Reset Source: hsrst_n     |
| 3:0   | DSJW    | R/W    | 3h      | Data (Re)Synchronization Jump Width Valid values are 0 to 15 (0h-Fh). The actual interpretation by the hardware of this value is such that one more than the value programmed here is used. Reset Source: hsrst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.16 MCAN\_CORE\_TEST Register

## 14.8.5.1.2.16.1 MCAN\_CORE\_TEST Register (Offset = 10h) [reset = 0h]

Test mode selection

Return to Summary Table

## Table 14-18812. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1010h         |
| MCU_MCAN0       | 04E0 8010h         |
| MCU_MCAN1       | 04E1 8010h         |

## Figure 14-9302. MCAN\_CORE\_TEST Name Register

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
| RX       | TX       | TX       | LBCK     |          | RESERVED | RESERVED |          |
| R        | R/W      | R/W      | R/W      |          | NONE     | NONE     |          |
| 0h       | 0h       | 0h       | 0h       |          | 0h       | 0h       |          |

## Table 14-18813. MCAN\_CORE\_TEST Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                       |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                          |
| 7     | RX       | R      | 0h      | Receive Pin Monitors the actual value of the MCAN RX pin Reset Source: hsrst_n 0h The CAN bus is dominant (MCAN RX = 0h) 1h The CAN bus is recessive (MCAN RX = 1h)                                                                                                               |
| 6:5   | TX       | R/W    | 0h      | Control of Transmit Pin Reset Source: hsrst_n 0h Reset value, the MCAN TX pin controlled by the CAN Core, updated at the end of the CAN bit time 1h Sample Point can be monitored at the MCAN TX pin 2h Dominant (0) level at the MCAN TX pin 3h Recessive (1) at the MCAN TX pin |
| 4     | LBCK     | R/W    | 0h      | Loopback Mode Reset Source: hsrst_n 0h Reset value, Loopback Mode is disabled 1h Loopback Mode is enabled (see Test Modes)                                                                                                                                                        |

<!-- image -->

## Table 14-18813. MCAN\_CORE\_TEST Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 3:0   | RESERVED | NONE   | 0h      | Reserved      |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.8.5.1.2.17 MCAN\_CORE\_RWD Register

## 14.8.5.1.2.17.1 MCAN\_CORE\_RWD Register (Offset = 14h) [reset = 0h]

Monitors the READY output of the Message RAM

Return to Summary Table

## Table 14-18814. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1014h         |
| MCU_MCAN0       | 04E0 8014h         |
| MCU_MCAN1       | 04E1 8014h         |

## Figure 14-9303. MCAN\_CORE\_RWD Name Register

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
| WDV      | WDV      | WDV      | WDV      | WDV      | WDV      | WDV      | WDV      |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| WDC      | WDC      | WDC      | WDC      | WDC      | WDC      | WDC      | WDC      |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18815. MCAN\_CORE\_RWD Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                       |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                          |
| 15:8  | WDV      | R      | 0h      | Watchdog Value Actual Message RAM Watchdog Counter Value. Reset Source: hsrst_n                                                                   |
| 7:0   | WDC      | R/W    | 0h      | Watchdog Configuration Start value of the Message RAM Watchdog Counter. With the reset value of 0h the counter is disabled. Reset Source: hsrst_n |

## 14.8.5.1.2.18 MCAN\_CORE\_CCCR Register

## 14.8.5.1.2.18.1 MCAN\_CORE\_CCCR Register (Offset = 18h) [reset = 1h]

Operation mode configuration

Return to Summary Table

Table 14-18816. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1018h         |
| MCU_MCAN0       | 04E0 8018h         |
| MCU_MCAN1       | 04E1 8018h         |

## Figure 14-9304. MCAN\_CORE\_CCCR Name Register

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
| NISO     | TXP      | EFBI     | PXHD     | RESERVED | RESERVED | BRSE     | FDOE     |
| R/W      | R/W      | R/W      | R/W      | NONE     | NONE     | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| TEST     | DAR      | MON      | CSR      | CSA      | ASM      | CCE      | INIT     |
| R/W      | R/W      | R/W      | R/W      | R        | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 1h       |

## Table 14-18817. MCAN\_CORE\_CCCR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                            |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                               |
| 15    | NISO     | R/W    | 0h      | Non ISO Operation Reset Source: hsrst_n 0h CAN FD frame format according to ISO 11898-1:2015. 1h CAN FD frame format according to Bosch CAN FD Specification 1.0.                                                                                                      |
| 14    | TXP      | R/W    | 0h      | Transmit Pause If this bit is set, the MCAN module pauses for two CAN bit times before starting the next transmission after itself has successfully transmitted a frame (see Tx Handling) . Reset Source: hsrst_n 0h Transmit pause disabled 1h Transmit pause enabled |
| 13    | EFBI     | R/W    | 0h      | Edge Filtering during Bus Integration Reset Source: hsrst_n 0h Edge filtering disabled 1h Two consecutive dominant tq required to detect an edge for hard synchronization                                                                                              |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18817. MCAN\_CORE\_CCCR Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                       |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 12    | PXHD     | R/W    | 0h      | Protocol Exception Handling Disable Note: When protocol exception handling is disabled, the MCAN module will transmit an error frame when it detects a protocol exception condition. Reset Source: hsrst_n 0h Protocol exception handling enabled 1h Protocol exception handling disabled         |
| 11:10 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                          |
| 9     | BRSE     | R/W    | 0h      | Bit Rate Switch Enable Note: When CAN FD operation is disabled the MCAN_CCCR[8] FDOE = 0h Reset Source: hsrst_n 0h Bit rate switching for transmissions disabled 1h Bit rate switching for transmissions enabled                                                                                  |
| 8     | FDOE     | R/W    | 0h      | FD Operation Enable Reset Source: hsrst_n 0h FD operation disabled 1h FD operation enabled                                                                                                                                                                                                        |
| 7     | TEST     | R/W    | 0h      | Test Mode Enable Reset Source: hsrst_n 0h Normal operation. The MCAN_TEST register holds reset values. 1h Test Mode. Write access to the MCAN_TEST register enabled.                                                                                                                              |
| 6     | DAR      | R/W    | 0h      | Disable Automatic Retransmission Reset Source: hsrst_n 0h Automatic retransmission of messages not transmitted successfully enabled 1h Automatic retransmission disabled                                                                                                                          |
| 5     | MON      | R/W    | 0h      | Bus Monitoring Mode The MCAN_CCCR[5] MON bit can only be set by the Host CPU when both MCAN_CCCR[1] CCE and MCAN_CCCR[0] INIT bits are set to 1. The bit can be reset by the Host CPU at any time. Reset Source: hsrst_n 0h Bus Monitoring Mode is disabled                                       |
| 4     | CSR      | R/W    | 0h      | Clock Stop Request Reset Source: hsrst_n 0h No clock stop is requested 1h Clock stop requested. When clock stop is requested, first the MCAN_CCCR[0] INIT bit and then the MCAN_CCCR[3] CSA bit will be set after all pending transfer requests have been completed and the CAN bus reached idle. |
| 3     | CSA      | R      | 0h      | Clock Stop Acknowledge Reset Source: hsrst_n 0h No clock stop acknowledged 1h The MCAN module may be set in power down by stopping MCAN interface clock and MCAN functional clock                                                                                                                 |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18817. MCAN\_CORE\_CCCR Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     2 | ASM     | R/W    | 0h      | Restricted Operation Mode The MCAN_CCCR[2] ASM bit can only be set by the Host CPU when both MCAN_CCCR[1] CCE and MCAN_CCCR[0] INIT bits are set to 1. The bit can be reset by the Host CPU at any time. For a description of the Restricted Operation Mode, see Restricted Operation Mode. Reset Source: hsrst_n 0h Normal CAN operation 1h Restricted Operation Mode active                                                                                                 |
|     1 | CCE     | R/W    | 0h      | Configuration Change Enable Reset Source: hsrst_n 0h The Host CPU has no write access to the protected configuration registers 1h The Host CPU has write access to the protected configuration registers (while the MCAN_CCCR[0] INIT = 1h)                                                                                                                                                                                                                                   |
|     0 | INIT    | R/W    | 1h      | Initialization Note: Due to the synchronization mechanism between the two clock domains, there may be a delay until the value written to the MCAN_CCCR[0] INIT bit can be read back. Therefore the software has to assure that the previous value written to the MCAN_CCCR[0] INIT bit has been accepted by Reading the MCAN_CCCR[0] INIT bit before setting the MCAN_CCCR[0] INIT bit to a new value. Reset Source: hsrst_n 0h Normal Operation 1h Initialization is started |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.8.5.1.2.19 MCAN\_CORE\_NBTP Register

## 14.8.5.1.2.19.1 MCAN\_CORE\_NBTP Register (Offset = 1Ch) [reset = 6000A03h]

Configuration of arbitration phase bit timing

Return to Summary Table

## Table 14-18818. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 101Ch         |
| MCU_MCAN0       | 04E0 801Ch         |
| MCU_MCAN1       | 04E1 801Ch         |

## Figure 14-9305. MCAN\_CORE\_NBTP Name Register

| 31       | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|----------|--------|--------|--------|--------|--------|--------|--------|
| NSJW     | NSJW   | NSJW   | NSJW   | NSJW   | NSJW   | NSJW   | NBRP   |
| R/W      | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 3h       | 3h     | 3h     | 3h     | 3h     | 3h     | 3h     | 0h     |
| 23       | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| NBRP     | NBRP   | NBRP   | NBRP   | NBRP   | NBRP   | NBRP   | NBRP   |
| R/W      | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h       | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15       | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| NTSEG1   | NTSEG1 | NTSEG1 | NTSEG1 | NTSEG1 | NTSEG1 | NTSEG1 | NTSEG1 |
| R/W      | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| Ah       | Ah     | Ah     | Ah     | Ah     | Ah     | Ah     | Ah     |
| 7        | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| RESERVED |        |        |        | NTSEG2 |        |        |        |
| NONE     |        |        |        | R/W    |        |        |        |
| 0h       |        |        |        | 3h     |        |        |        |

## Table 14-18819. MCAN\_CORE\_NBTP Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                  |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:25 | NSJW     | R/W    | 3h      | Nominal (Re)Synchronization Jump Width Valid values are 0 to 127 (0h-7Fh). The actual interpretation by the hardware of this value is such that one more than the value programmed here is used. Reset Source: hsrst_n                                                                                                                                                                       |
| 24:16 | NBRP     | R/W    | 0h      | Nominal Baud Rate Prescaler The value by which the oscillator frequency is divided for generating the bit time quanta. The bit time is built up from a multiple of this quanta. Valid values for the Baud Rate Prescaler are 0 to 511 (0h-1FFh). The actual interpretation by the hardware of this value is such that one more than the value programmed here is used. Reset Source: hsrst_n |
| 15:8  | NTSEG1   | R/W    | Ah      | Nominal Time segment before sample point Valid values are 1 to 255 (1h-FFh). The actual interpretation by the hardware of this value is such that one more than the programmed value is used. Reset Source: hsrst_n                                                                                                                                                                          |
| 7     | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                     |

<!-- image -->

## Table 14-18819. MCAN\_CORE\_NBTP Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                        |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 6:0   | NTSEG2  | R/W    | 3h      | Nominal Time segment after sample point Valid values are 0 to 127 (0h-7Fh). The actual interpretation by the hardware of this value is such that one more than the programmed value is used. Note: With a CAN clock (MCAN functional clock) of 8 MHz, the reset value of 0600 0A03h configures the MCAN module for a bit rate of 500 kbit/s. Reset Source: hsrst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.20 MCAN\_CORE\_TSCC Register

## 14.8.5.1.2.20.1 MCAN\_CORE\_TSCC Register (Offset = 20h) [reset = 0h]

Timestamp counter prescaler setting, selection of internal/external timestamp vector

Return to Summary Table

## Table 14-18820. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1020h         |
| MCU_MCAN0       | 04E0 8020h         |
| MCU_MCAN1       | 04E1 8020h         |

## Figure 14-9306. MCAN\_CORE\_TSCC Name Register

| 31         | 30       | 29               | 28       | 27       | 26       | 25       | 24       |
|------------|----------|------------------|----------|----------|----------|----------|----------|
| RESERVED   | RESERVED | RESERVED         | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| 22         | 22       | 22               | 22       | 22       | 22       | 22       | 22       |
| 21         | 21       | 21               | 21       | 21       | 21       | 21       | 21       |
| 23 20 NONE | 19       | 18               | 17       | 16       | RESERVED | TCP      | R/W      |
| 0h         | 0h       | 0h               | 0h       |          | 15       | 15       | 15       |
| 13         |          |                  |          | 14       |          | 10       | 8        |
|            |          |                  |          | 12       | 11       | 11       | 11       |
|            | 9        | RESERVED NONE 0h | 7        | 6        | 5        | 4        | 3 0      |
| 2          | 2        | 2                | 2        | 2        | 2        | 2        | 2        |
| 1          | 1        | 1                | 1        | 1        | 1        | 1        | 1        |
| 0h         | 0h       | 0h               | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18821. MCAN\_CORE\_TSCC Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                        |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                           |
| 19:16 | TCP      | R/W    | 0h      | Timestamp Counter Prescaler Configures the timestamp and timeout counters time unit in multiples of CAN bit times [1-16 (0h-Fh)]. The actual interpretation by the hardware of this value is such that one more than the value programmed here is used. Note: With CAN FD an external counter is required for timestamp generation (MCAN_TSCC[1-0] TSS = 2h) Reset Source: hsrst_n |
| 15:2  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                           |
| 1:0   | TSS      | R/W    | 0h      | Timestamp Select Reset Source: hsrst_n 0h Timestamp counter value always 0h 1h Timestamp counter value incremented according to the MCAN_TSCC[19-16] TCP field 2h External timestamp counter value used 3h Same as 0h                                                                                                                                                              |

## 14.8.5.1.2.21 MCAN\_CORE\_TSCV Register

## 14.8.5.1.2.21.1 MCAN\_CORE\_TSCV Register (Offset = 24h) [reset = 0h]

Read/reset timestamp counter

Return to Summary Table

## Table 14-18822. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1024h         |
| MCU_MCAN0       | 04E0 8024h         |
| MCU_MCAN1       | 04E1 8024h         |

## Figure 14-9307. MCAN\_CORE\_TSCV Name Register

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
| TSC      | TSC      | TSC      | TSC      | TSC      | TSC      | TSC      | TSC      |
| R/WTC    | R/WTC    | R/WTC    | R/WTC    | R/WTC    | R/WTC    | R/WTC    | R/WTC    |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| TSC      | TSC      | TSC      | TSC      | TSC      | TSC      | TSC      | TSC      |
| R/WTC    | R/WTC    | R/WTC    | R/WTC    | R/WTC    | R/WTC    | R/WTC    | R/WTC    |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18823. MCAN\_CORE\_TSCV Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| 15:0  | TSC      | R/WTC  | 0h      | Timestamp Counter The internal/external Timestamp Counter value is captured on start of frame (both Rx and Tx). When the MCAN_TSCC[1-0] TSS = 1h, the Timestamp Counter is incremented in multiples of CAN bit times [1-16] depending on the configuration of the MCAN_TSCC[19-16] TCP field. A wrap around sets interrupt flag MCAN_IR[16] TSW. Write access resets the counter to zero. When the MCAN_TSCC[1-0] TSS = 2h, the MCAN_TSCV[15-0] TSC field reflects the external Timestamp Counter value. A write access has no impact. Note: A 'wrap around' is a change of the Timestamp Counter value from non-zero to zero not caused by write access to the MCAN_TSCV register. Reset Source: hsrst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.22 MCAN\_CORE\_TOCC Register

## 14.8.5.1.2.22.1 MCAN\_CORE\_TOCC Register (Offset = 28h) [reset = FFFF0000h]

Configuration of timeout period, selection of timeout counter operation mode

Return to Summary Table

## Table 14-18824. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1028h         |
| MCU_MCAN0       | 04E0 8028h         |
| MCU_MCAN1       | 04E1 8028h         |

## Figure 14-9308. MCAN\_CORE\_TOCC Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| TOP      | TOP      | TOP      | TOP      | TOP      | TOP      | TOP      | TOP      |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| TOP      | TOP      | TOP      | TOP      | TOP      | TOP      | TOP      | TOP      |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
|          |          | RESERVED |          |          | TOS      |          | ETOC     |
|          |          | NONE     |          |          | R/W      |          | R/W      |
|          |          | 0h       |          |          | 0h       |          | 0h       |

## Table 14-18825. MCAN\_CORE\_TOCC Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | TOP      | R/W    | FFFFh   | Timeout Period Start value of the Timeout Counter (down-counter). Configures the Timeout Period. Reset Source: hsrst_n                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 15:3  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| 2:1   | TOS      | R/W    | 0h      | Timeout Select When operating in Continuous mode, a write to the MCAN_TOCV[15-0] TOC field presets the counter to the value configured by the MCAN_TOCC[31-16] TOP field and continues down-counting. When the Timeout Counter is controlled by one of the FIFOs, an empty FIFO presets the counter to the value configured by the MCAN_TOCC[31-16] TOP field. Down-counting is started when the first FIFO element is stored. Reset Source: hsrst_n 0h Continuous operation 1h Timeout controlled by Tx Event FIFO 2h Timeout controlled by Rx FIFO 0 3h Timeout controlled by Rx FIFO 1 |

<!-- image -->

## Table 14-18825. MCAN\_CORE\_TOCC Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                        |
|-------|---------|--------|---------|------------------------------------------------------------------------------------|
|     0 | ETOC    | R/W    | 0h      | Enable Timeout Counter Reset Source: hsrst_n 0h Timeout Counter 1h Timeout Counter |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.23 MCAN\_CORE\_TOCV Register

## 14.8.5.1.2.23.1 MCAN\_CORE\_TOCV Register (Offset = 2Ch) [reset = FFFFh]

Read/reset timeout counter

Return to Summary Table

## Table 14-18826. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 102Ch         |
| MCU_MCAN0       | 04E0 802Ch         |
| MCU_MCAN1       | 04E1 802Ch         |

## Figure 14-9309. MCAN\_CORE\_TOCV Name Register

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
| TOC      | TOC      | TOC      | TOC      | TOC      | TOC      | TOC      | TOC      |
| R/WTC    | R/WTC    | R/WTC    | R/WTC    | R/WTC    | R/WTC    | R/WTC    | R/WTC    |
| FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| TOC      | TOC      | TOC      | TOC      | TOC      | TOC      | TOC      | TOC      |
| R/WTC    | R/WTC    | R/WTC    | R/WTC    | R/WTC    | R/WTC    | R/WTC    | R/WTC    |
| FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    | FFFFh    |

## Table 14-18827. MCAN\_CORE\_TOCV Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                              |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                 |
| 15:0  | TOC      | R/WTC  | FFFFh   | Timeout Counter The Timeout Counter is decremented in multiples of CAN bit times [1-16] depending on the configuration of the MCAN_TSCC[19-16] TCP field. When decremented to zero, interrupt flag MCAN_IR[18] TOO is set and the Timeout Counter is stopped. Start and reset/ restart conditions are configured via the MCAN_TOCC[2-1] TOS field. Reset Source: hsrst_n |

## 14.8.5.1.2.24 MCAN\_CORE\_RESERVED00 Register

## 14.8.5.1.2.24.1 MCAN\_CORE\_RESERVED00 Register (Offset = 30h) [reset = 0h]

Reserved field

Return to Summary Table

## Table 14-18828. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1030h         |
| MCU_MCAN0       | 04E0 8030h         |
| MCU_MCAN1       | 04E1 8030h         |

## Figure 14-9310. MCAN\_CORE\_RESERVED00 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18829. MCAN\_CORE\_RESERVED00 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:0  | RESERVED | NONE   | 0h      | Reserved      |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.25 MCAN\_CORE\_RESERVED11 Register

## 14.8.5.1.2.25.1 MCAN\_CORE\_RESERVED11 Register (Offset = 34h) [reset = 0h]

Reserved field

Return to Summary Table

## Table 14-18830. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1034h         |
| MCU_MCAN0       | 04E0 8034h         |
| MCU_MCAN1       | 04E1 8034h         |

## Figure 14-9311. MCAN\_CORE\_RESERVED11 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18831. MCAN\_CORE\_RESERVED11 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:0  | RESERVED | NONE   | 0h      | Reserved      |

## 14.8.5.1.2.26 MCAN\_CORE\_RESERVED22 Register

## 14.8.5.1.2.26.1 MCAN\_CORE\_RESERVED22 Register (Offset = 38h) [reset = 0h]

Reserved field

Return to Summary Table

## Table 14-18832. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1038h         |
| MCU_MCAN0       | 04E0 8038h         |
| MCU_MCAN1       | 04E1 8038h         |

## Figure 14-9312. MCAN\_CORE\_RESERVED22 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18833. MCAN\_CORE\_RESERVED22 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:0  | RESERVED | NONE   | 0h      | Reserved      |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.27 MCAN\_CORE\_RESERVED33 Register

## 14.8.5.1.2.27.1 MCAN\_CORE\_RESERVED33 Register (Offset = 3Ch) [reset = 0h]

Reserved field

Return to Summary Table

## Table 14-18834. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 103Ch         |
| MCU_MCAN0       | 04E0 803Ch         |
| MCU_MCAN1       | 04E1 803Ch         |

## Figure 14-9313. MCAN\_CORE\_RESERVED33 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18835. MCAN\_CORE\_RESERVED33 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:0  | RESERVED | NONE   | 0h      | Reserved      |

## 14.8.5.1.2.28 MCAN\_CORE\_ECR Register

## 14.8.5.1.2.28.1 MCAN\_CORE\_ECR Register (Offset = 40h) [reset = 0h]

State of Rx/Tx Error Counter, CAN Error Logging

Return to Summary Table

Table 14-18836. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1040h         |
| MCU_MCAN0       | 04E0 8040h         |
| MCU_MCAN1       | 04E1 8040h         |

## Figure 14-9314. MCAN\_CORE\_ECR Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| CEL      | CEL      | CEL      | CEL      | CEL      | CEL      | CEL      | CEL      |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RP       |          |          |          | REC      |          |          |          |
| R        |          |          |          | R        |          |          |          |
| 0h       |          |          |          | 0h       |          |          |          |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| TEC      | TEC      | TEC      | TEC      | TEC      | TEC      | TEC      | TEC      |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18837. MCAN\_CORE\_ECR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                   |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:24 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                      |
| 23:16 | CEL      | R      | 0h      | CAN Error Logging The counter is incremented each time when a CAN protocol error causes the Transmit Error Counter or the Receive Error Counter to be incremented. It is reset by read access to the MCAN_ECR[23-16] CEL field. The counter stops at FFh; the next increment of the MCAN_ECR[7-0] TEC or MCAN_ECR[14-8] REC fields sets interrupt flag MCAN_IR[22] ELO. Reset Source: hsrst_n |
| 15    | RP       | R      | 0h      | Receive Error Passive Reset Source: hsrst_n 0h The Receive Error Counter is below the error passive level of 128 1h The Receive Error Counter has reached the                                                                                                                                                                                                                                 |
| 14:8  | REC      | R      | 0h      | Receive Error Counter Actual state of the Receive Error Counter, values between 0 and 127. Reset Source: hsrst_n                                                                                                                                                                                                                                                                              |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18837. MCAN\_CORE\_ECR Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                      |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 7:0   | TEC     | R      | 0h      | Transmit Error Counter Actual state of the Transmit Error Counter, values between 0 and 255. Note: When the MCAN_CCCR[2] ASM bit is set, the CAN protocol controller does not increment the MCAN_ECR[7-0] TEC and MCAN_ECR[14-8] REC fields when a CAN protocol error is detected, but the MCAN_ECR[23-16] CEL field is still incremented. Reset Source: hsrst_n |

## 14.8.5.1.2.29 MCAN\_CORE\_PSR Register

## 14.8.5.1.2.29.1 MCAN\_CORE\_PSR Register (Offset = 44h) [reset = 707h]

CAN protocol controller status, transmitter delay compensation value

Return to Summary Table

Table 14-18838. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1044h         |
| MCU_MCAN0       | 04E0 8044h         |
| MCU_MCAN1       | 04E1 8044h         |

## Figure 14-9315. MCAN\_CORE\_PSR Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED |          |          |          | TDCV     |          |          |          |
| NONE     |          |          |          | R        |          |          |          |
| 0h       |          |          |          | 0h       |          |          |          |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RESERVED | PXE      | RFDF     | RBRS     | RESI     |          | DLEC     |          |
| NONE     | R        | R        | R        | R        |          | R        |          |
| 0h       | 0h       | 0h       | 0h       | 0h       |          | 7h       |          |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| BO       | EW       | EP       | ACT      | ACT      |          | LEC      |          |
| R        | R        | R        | R        | R        |          | R        |          |
| 0h       | 0h       | 0h       | 0h       | 0h       |          | 7h       |          |

## Table 14-18839. MCAN\_CORE\_PSR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:23 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                    |
| 22:16 | TDCV     | R      | 0h      | Transmitter Delay Compensation Value Position of the secondary sample point, defined by the sum of the measured delay from the MCAN TX to MCAN RX pins and the MCAN_TDCR[14-8] TDCO field. The SSP position is, in the data phase, the number of mtq between the start of the transmitted bit and the secondary sample point. Valid values are 0 to 127 mtq (0h-7Fh). Reset Source: hsrst_n |
| 15    | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                    |
| 14    | PXE      | R      | 0h      | Protocol Exception Event Reset Source: hsrst_n 0h No protocol exception event occurred since last read access 1h Protocol exception event occurred                                                                                                                                                                                                                                          |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 13    | RFDF    | R      | 0h      | Received a CAN FD Message This bit is set independent of acceptance filtering. Reset Source: hsrst_n 0h Since this bit was reset by the Host CPU, no CAN FD message has been received 1h Message in CAN FD format with FDF flag set has been received                                                                                                          |
| 12    | RBRS    | R      | 0h      | BRS flag of last received CAN FD Message This bit is set together with the MCAN_PSR[13] RFDF bit, independent of acceptance filtering. Reset Source: hsrst_n 0h Last received CAN FD message did not have its BRS flag set 1h Last received CAN FD message had its BRS flag set                                                                                |
| 11    | RESI    | R      | 0h      | ESI flag of last received CAN FD Message This bit is set together with the MCAN_PSR[13] RFDF bit, independent of acceptance filtering. Reset Source: hsrst_n 0h Last received CAN FD message did not have its ESI flag set 1h Last received CAN FD message had its ESI                                                                                         |
| 10:8  | DLEC    | R      | 7h      | Data Phase Last Error Code Type of last error that occurred in the data phase of a CAN FD format frame with its BRS flag set. Coding is the same as for the MCAN_PSR[2-0] LEC field. This field will be cleared to zero when a CAN FD format frame with its BRS flag set has been transferred (reception or transmission) without error. Reset Source: hsrst_n |
| 7     | BO      | R      | 0h      | Bus_Off Status Reset Source: hsrst_n 0h The MCAN module is not Bus_Off 1h The MCAN module is in Bus_Off state                                                                                                                                                                                                                                                  |
| 6     | EW      | R      | 0h      | Warning Status Reset Source: hsrst_n 0h Both error counters are below the Error_Warning limit of 96 1h At least one of error counter has reached the Error_Warning limit of 96                                                                                                                                                                                 |
| 5     | EP      | R      | 0h      | Error Passive Reset Source: hsrst_n 0h The MCAN module is in the Error_Active state. It normally takes part in bus communication and sends an active error flag when an error has been detected 1h The MCAN module is in the Error_Passive state                                                                                                               |

## Table 14-18839. MCAN\_CORE\_PSR Register Field Descriptions (continued)

<!-- image -->

## Table 14-18839. MCAN\_CORE\_PSR Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4:3   | ACT     | R      | 0h      | Activity Monitors the module's CAN communication state. Note: ACT is set to 0h by a Protocol Exception Event. Reset Source: hsrst_n 0h Synchronizing - node is synchronizing on CAN communication 1h Idle - node is neither receiver nor transmitter 2h Receiver - node is operating as receiver 3h Transmitter - node is operating as transmitter                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| 2:0   | LEC     | R      | 7h      | Last Error Code The MCAN_PSR[2-0] LEC field indicates the type of the last error to occur on the CAN bus. This field will be cleared to 0h when a message has been transferred (reception or transmission) without error. Note: When a frame in CAN FD format has reached the data phase with BRS flag set, the next CAN event (error or valid frame) will be shown in the MCAN_PSR[10-8] DLEC field instead of the MCAN_PSR[2-0] LEC field. An error in a fixed stuff bit of a CAN FD CRC sequence will be shown as a Form Error, not Stuff Error. Reset Source: hsrst_n 0h No Error: No error occurred since the MCAN_PSR[2-0] LEC field has been reset by successful reception or transmission. 1h Stuff Error: More than 5 equal bits in a sequence have occurred in a part of a received message where this is not allowed. 2h Form Error: A fixed format part of a received frame has the wrong format. 3h AckError: The message transmitted by the MCAN module was not acknowledged by another node. 4h Bit1Error: During the transmission of a message (with the exception of the arbitration field), the device wanted to send a recessive level (bit of logical value 1), but the monitored bus value was dominant. 5h Bit0Error: During the transmission of a message (or acknowledge bit, or active error flag, or overload flag), the device wanted to send a dominant level (data or identifier bit logical value 0), but the monitored bus value was recessive. During Bus_Off recovery this status is set each time a sequence of 11 recessive bits has been monitored. This enables the Host CPU to monitor the proceeding of the Bus_Off recovery sequence (indicating the bus is not stuck at dominant or continuously disturbed). 6h CRCError: The CRC check sum of a received message was incorrect. The CRC of an incom- ing message does not match with the CRC calculated from the received data. 7h NoChange: Any read access to the Protocol Status Register re-initializes the MCAN_PSR[2-0] LEC field to 7h. When the MCAN_PSR[2-0] LEC field shows the value 7h, no CAN bus event was detected since the last Host CPU read access to the Protocol Status Register. |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.30 MCAN\_CORE\_TDCR Register

## 14.8.5.1.2.30.1 MCAN\_CORE\_TDCR Register (Offset = 48h) [reset = 0h]

configuration of transmitter delay compensation offset and filter window length

Return to Summary Table

## Table 14-18840. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1048h         |
| MCU_MCAN0       | 04E0 8048h         |
| MCU_MCAN1       | 04E1 8048h         |

## Figure 14-9316. MCAN\_CORE\_TDCR Name Register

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
| RESERVED |          |          |          | TDCO     |          |          |          |
| NONE     |          |          |          | R/W      |          |          |          |
| 0h       |          |          |          | 0h       |          |          |          |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED |          |          |          | TDCF     |          |          |          |
| NONE     |          |          |          | R/W      |          |          |          |
| 0h       |          |          |          | 0h       |          |          |          |

## Table 14-18841. MCAN\_CORE\_TDCR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                      |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:15 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                         |
| 14:8  | TDCO     | R/W    | 0h      | Transmitter Delay Compensation Offset Offset value defining the distance between the measured delay from the MCAN RX and MCAN TX pins and the secondary sample point. Valid values are 0 to 127 mtq (0h-7Fh). Reset Source: hsrst_n                                                                                                                                                                                              |
| 7     | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                         |
| 6:0   | TDCF     | R/W    | 0h      | Transmitter Delay Compensation Filter Window Length Defines the minimum value for the SSP position, dominant edges on the MCAN RX pin that would result in an earlier SSP position are ignored for transmitter delay measure-ment. The feature is enabled when the MCAN_TDCR[6-0] TDCF field is configured to a value greater than the MCAN_TDCR[14-8] TDCO field. Valid values are 0 to 127 mtq (0h-7Fh). Reset Source: hsrst_n |

## 14.8.5.1.2.31 MCAN\_CORE\_RESERVED44 Register

## 14.8.5.1.2.31.1 MCAN\_CORE\_RESERVED44 Register (Offset = 4Ch) [reset = 0h]

Reserved field

Return to Summary Table

## Table 14-18842. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 104Ch         |
| MCU_MCAN0       | 04E0 804Ch         |
| MCU_MCAN1       | 04E1 804Ch         |

## Figure 14-9317. MCAN\_CORE\_RESERVED44 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18843. MCAN\_CORE\_RESERVED44 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:0  | RESERVED | NONE   | 0h      | Reserved      |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.32 MCAN\_CORE\_IR Register

## 14.8.5.1.2.32.1 MCAN\_CORE\_IR Register (Offset = 50h) [reset = 0h]

Interrupt flags

Return to Summary Table

## Table 14-18844. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1050h         |
| MCU_MCAN0       | 04E0 8050h         |
| MCU_MCAN1       | 04E1 8050h         |

## Figure 14-9318. MCAN\_CORE\_IR Name Register

| 31       | 30       | 29     | 28       | 27     | 26     | 25     | 24     |
|----------|----------|--------|----------|--------|--------|--------|--------|
| RESERVED | RESERVED | ARA    | PED      | PEA    | WDI    | BO     | EW     |
| NONE     | NONE     | R/W1TC | R/W1TC   | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h       | 0h       | 0h     | 0h       | 0h     | 0h     | 0h     | 0h     |
| 23       | 22       | 21     | 20       | 19     | 18     | 17     | 16     |
| EP       | ELO      | BEU    | RESERVED | DRX    | TOO    | MRAF   | TSW    |
| R/W1TC   | R/W1TC   | R/W1TC | NONE     | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h       | 0h       | 0h     | 0h       | 0h     | 0h     | 0h     | 0h     |
| 15       | 14       | 13     | 12       | 11     | 10     | 9      | 8      |
| TEFL     | TEFF     | TEFW   | TEFN     | TFE    | TCF    | TC     | HPM    |
| R/W1TC   | R/W1TC   | R/W1TC | R/W1TC   | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h       | 0h       | 0h     | 0h       | 0h     | 0h     | 0h     | 0h     |
| 7        | 6        | 5      | 4        | 3      | 2      | 1      | 0      |
| RF1L     | RF1F     | RF1W   | RF1N     | RF0L   | RF0F   | RF0W   | RF0N   |
| R/W1TC   | R/W1TC   | R/W1TC | R/W1TC   | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h       | 0h       | 0h     | 0h       | 0h     | 0h     | 0h     | 0h     |

## Table 14-18845. MCAN\_CORE\_IR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                    |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:30 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                       |
| 29    | ARA      | R/W1TC | 0h      | Access to Reserved Address Reset Source: hsrst_n 0h No access to reserved address occurred 1h Access to reserved address occurred                                              |
| 28    | PED      | R/W1TC | 0h      | Protocol Error in Data Phase Reset Source: hsrst_n 0h No protocol error in data phase 1h Protocol error in data phase detected (MCAN_PSR[10-8] DLEC != 0.7)                    |
| 27    | PEA      | R/W1TC | 0h      | Protocol Error in Arbitration Phase Reset Source: hsrst_n 0h No protocol error in arbitration phase 1h Protocol error in arbitration phase detected (MCAN_PSR[2-0] LEC != 0.7) |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18845. MCAN\_CORE\_IR Register Field Descriptions (continued)

|   Bit | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                      |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|    26 | WDI      | R/W1TC | 0h      | Watchdog Interrupt Reset Source: hsrst_n 0h No Message RAM Watchdog event occurred 1h Message RAM Watchdog event due to missing READY                                                                                                                                                                                                                                                                                            |
|    25 | BO       | R/W1TC | 0h      | Bus_Off Status Reset Source: hsrst_n 0h Bus_Off status unchanged 1h Bus_Off status changed                                                                                                                                                                                                                                                                                                                                       |
|    24 | EW       | R/W1TC | 0h      | Warning Status Reset Source: hsrst_n 0h Error_Warning status unchanged 1h Error_Warning status changed                                                                                                                                                                                                                                                                                                                           |
|    23 | EP       | R/W1TC | 0h      | Error Passive Reset Source: hsrst_n 0h Error_Passive status unchanged 1h Error_Passive status changed                                                                                                                                                                                                                                                                                                                            |
|    22 | ELO      | R/W1TC | 0h      | Error Logging Overflow Reset Source: hsrst_n 0h CAN Error Logging Counter did not overflow 1h Overflow of CAN Error Logging Counter                                                                                                                                                                                                                                                                                              |
|    21 | BEU      | R/W1TC | 0h      | Bit Error Uncorrected Message RAM bit error detected, uncorrected. Controlled by input signal generated by parity/ECC logic attached to the Message RAM. An uncorrected Message RAM bit error sets the MCAN_CCCR[0] INIT bit to 1. This is done to avoid transmission of corrupted data. Reset Source: hsrst_n 0h No bit error detected when reading from Message RAM 1h Bit error detected, uncorrected (example: parity logic) |
|    20 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                         |
|    19 | DRX      | R/W1TC | 0h      | Message stored to Dedicated Rx Buffer The flag is set whenever a received message has been stored into a dedicated Rx Buffer. Reset Source: hsrst_n 0h No Rx Buffer updated 1h At least one received message stored into an Rx Buffer                                                                                                                                                                                            |
|    18 | TOO      | R/W1TC | 0h      | Timeout Occurred Reset Source: hsrst_n 0h No timeout 1h Timeout reached                                                                                                                                                                                                                                                                                                                                                          |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18845. MCAN\_CORE\_IR Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset                                                       | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|-------|---------|--------|-------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|    17 | MRAF    | R/W1TC | 0h                                                          | Message RAM Access Failure The flag is set, when the Rx Handler: a) has not completed acceptance filtering or storage of an accepted message until the arbitration field of the following message has been received. In this case acceptance filtering or message storage is aborted and the Rx Handler starts processing of the following message. b) was not able to write a message to the Message RAM. In this case message storage is aborted. In both cases the FIFO put index is not updated respectively the New Data flag for a dedicated Rx Buffer is not set, a partly stored message is overwritten when the next message is stored to this location. The flag is also set when the Tx Handler was not able to read a message from the Message RAM in time. In this case message transmission is aborted. In case of a Tx Handler access failure the MCAN module is switched into Restricted Operation Mode (see Restricted Operation Mode). To leave Restricted Operation Mode, the Host CPU has to reset the MCAN_CCCR[2] ASM bit. Reset Source: hsrst_n 0h No Message RAM access failure occurred |
|    16 | TSW     | R/W1TC | 0h Timestamp Wraparound                                     | 0h Timestamp Wraparound                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|    15 | TEFL    | R/W1TC | 0h Tx Event FIFO                                            | Element Lost Reset Source: hsrst_n 0h No Tx Event FIFO element lost 1h Tx Event FIFO element lost, also set after write attempt to Tx Event FIFO of size zero                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|    14 | TEFF    | R/W1TC | 0h Tx Event FIFO Full                                       | 0h Tx Event FIFO Full                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|    13 | TEFW    | R/W1TC | 0h Tx Event FIFO Watermark Reached Reset Source: hsrst_n    | 0h Tx Event FIFO Watermark Reached Reset Source: hsrst_n                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|    12 | TEFN    | R/W1TC | 0h Tx Event FIFO New Entry                                  | 0h Tx Event FIFO New Entry                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|    11 | TFE     | R/W1TC | 0h Tx FIFO Empty                                            | 0h Tx FIFO Empty                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|    10 | TCF     | R/W1TC | 0h Transmission Cancellation Finished Reset Source: hsrst_n | 0h Transmission Cancellation Finished Reset Source: hsrst_n                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18845. MCAN\_CORE\_IR Register Field Descriptions (continued)

|   Bit | Field   | Type Reset   | Description                                                                                                                                                 |
|-------|---------|--------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     9 | TC      | R/W1TC 0h    | Transmission Completed Reset Source: hsrst_n 0h No transmission completed 1h Transmission completed                                                         |
|     8 | HPM     | R/W1TC 0h    | High Priority Message Reset Source: hsrst_n 0h No high priority message received 1h High priority message received                                          |
|     7 | RF1L    | R/W1TC 0h    | Rx FIFO 1 Message Lost Reset Source: hsrst_n 0h No Rx FIFO 1 message lost 1h Rx FIFO 1 message lost, also set after write attempt to Rx FIFO 1 of size zero |
|     6 | RF1F    | R/W1TC 0h    | Rx FIFO 1 Full Reset Source: hsrst_n 0h Rx FIFO 1 not full 1h Rx FIFO 1 full                                                                                |
|     5 | RF1W    | R/W1TC 0h    | Rx FIFO 1 Watermark Reached Reset Source: hsrst_n 0h Rx FIFO 1 fill level below watermark 1h Rx FIFO 1 fill level reached watermark                         |
|     4 | RF1N    | R/W1TC 0h    | Rx FIFO 1 New Message Reset Source: hsrst_n 0h No new message written to Rx FIFO 1 1h New message written to Rx FIFO 1                                      |
|     3 | RF0L    | R/W1TC 0h    | Rx FIFO 0 Message Lost Reset Source: hsrst_n 0h No Rx FIFO 0 message lost 1h Rx FIFO 0 message lost, also set after                                         |
|     2 | RF0F    | R/W1TC 0h    | Rx FIFO 0 Full Reset Source: hsrst_n 0h Rx FIFO 0 not full 1h Rx FIFO 0 full                                                                                |
|     1 | RF0W    | R/W1TC 0h    | Rx FIFO 0 Watermark Reached Reset Source: hsrst_n 0h Rx FIFO 0 fill level below watermark 1h Rx FIFO 0 fill level reached watermark                         |
|     0 | RF0N    | R/W1TC 0h    | Rx FIFO 0 New Message Reset Source: hsrst_n 0h No new message written to Rx FIFO 0 1h New message written to Rx FIFO 0                                      |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.33 MCAN\_CORE\_IE Register

## 14.8.5.1.2.33.1 MCAN\_CORE\_IE Register (Offset = 54h) [reset = 0h]

Interrupt enable/disable

Return to Summary Table

## Table 14-18846. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1054h         |
| MCU_MCAN0       | 04E0 8054h         |
| MCU_MCAN1       | 04E1 8054h         |

## Figure 14-9319. MCAN\_CORE\_IE Name Register

| 31       | 30       | 29    | 28    | 27    | 26    | 25    | 24    |
|----------|----------|-------|-------|-------|-------|-------|-------|
| RESERVED | RESERVED | ARAE  | PEDE  | PEAE  | WDIE  | BOE   | EWE   |
| NONE     | NONE     | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h       | 0h       | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23       | 22       | 21    | 20    | 19    | 18    | 17    | 16    |
| EPE      | ELOE     | BEUE  | BECE  | DRX   | TOOE  | MRAFE | TSWE  |
| R/W      | R/W      | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h       | 0h       | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15       | 14       | 13    | 12    | 11    | 10    | 9     | 8     |
| TEFLE    | TEFFE    | TEFWE | TEFNE | TFEE  | TCFE  | TCE   | HPME  |
| R/W      | R/W      | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h       | 0h       | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7        | 6        | 5     | 4     | 3     | 2     | 1     | 0     |
| RF1LE    | RF1FE    | RF1WE | RF1NE | RF0LE | RF0FE | RF0WE | RF0NE |
| R/W      | R/W      | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h       | 0h       | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-18847. MCAN\_CORE\_IE Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                 |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------|
| 31:30 | RESERVED | NONE   | 0h      | Reserved                                                                                                    |
| 29    | ARAE     | R/W    | 0h      | Access to Reserved Address Enable Reset Source: hsrst_n 0h Interrupt disabled 1h Interrupt enabled          |
| 28    | PEDE     | R/W    | 0h      | Protocol Error in Data Phase Enable Reset Source: hsrst_n 0h Interrupt disabled 1h Interrupt enabled        |
| 27    | PEAE     | R/W    | 0h      | Protocol Error in Arbitration Phase Enable Reset Source: hsrst_n 0h Interrupt disabled 1h Interrupt enabled |
| 26    | WDIE     | R/W    | 0h      | Watchdog Interrupt Enable Reset Source: hsrst_n 0h Interrupt disabled 1h Interrupt enabled                  |

<!-- image -->

[www.ti.com](https://www.ti.com/)

|   Bit | Field   | Type   | Reset                                                                               | Description                                                                         |
|-------|---------|--------|-------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|
|    25 | BOE     | R/W    | 0h Bus_Off Status Interrupt Enable Reset Source: hsrst_n                            | 0h Bus_Off Status Interrupt Enable Reset Source: hsrst_n                            |
|    24 | EWE     | R/W 0h | Warning Status Interrupt Enable Reset Source: hsrst_n                               | Warning Status Interrupt Enable Reset Source: hsrst_n                               |
|    23 | EPE     | R/W    | 0h Error Passive Interrupt Enable Reset Source: hsrst_n 0h Interrupt disabled       | 0h Error Passive Interrupt Enable Reset Source: hsrst_n 0h Interrupt disabled       |
|    22 | ELOE    | R/W    | 0h Error Logging Overflow Interrupt Enable Reset Source: hsrst_n                    | 0h Error Logging Overflow Interrupt Enable Reset Source: hsrst_n                    |
|    21 | BEUE    | R/W    | 0h Bit Error Uncorrected Interrupt Enable Reset Source: hsrst_n                     | 0h Bit Error Uncorrected Interrupt Enable Reset Source: hsrst_n                     |
|    20 | BECE    | R/W    | 0h Bit Error Corrected Interrupt Enable Reset Source: hsrst_n 0h Interrupt disabled | 0h Bit Error Corrected Interrupt Enable Reset Source: hsrst_n 0h Interrupt disabled |
|    19 | DRX     | R/W    | 0h Message stored to Dedicated Rx Buffer Interrupt Enable                           | 0h Message stored to Dedicated Rx Buffer Interrupt Enable                           |
|    18 | TOOE    | R/W    | 0h Timeout Occurred Interrupt Enable Reset Source: hsrst_n                          | 0h Timeout Occurred Interrupt Enable Reset Source: hsrst_n                          |
|    17 | MRAFE   | R/W    | 0h Message RAM Access Failure Interrupt Enable                                      | 0h Message RAM Access Failure Interrupt Enable                                      |
|    16 | TSWE    | R/W    | 0h Timestamp Wraparound Interrupt Enable Reset Source: hsrst_n                      | 0h Timestamp Wraparound Interrupt Enable Reset Source: hsrst_n                      |
|    15 | TEFLE   | R/W    | 0h Tx Event FIFO Event Lost Interrupt Enable Reset Source: hsrst_n                  | 0h Tx Event FIFO Event Lost Interrupt Enable Reset Source: hsrst_n                  |
|    14 | TEFFE   | R/W    | 0h Tx Event FIFO Full Interrupt Enable Reset Source: hsrst_n                        | 0h Tx Event FIFO Full Interrupt Enable Reset Source: hsrst_n                        |

## Table 14-18847. MCAN\_CORE\_IE Register Field Descriptions (continued)

<!-- image -->

[www.ti.com](https://www.ti.com/)

|   Bit | Field   | Type   | Reset   |                                                                                                          | Description                                                                                              |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------|
|    13 | TEFWE   | R/W    | 0h      | Tx Event FIFO Watermark Reached Interrupt Enable Reset Source: hsrst_n                                   | Tx Event FIFO Watermark Reached Interrupt Enable Reset Source: hsrst_n                                   |
|    12 | TEFNE   | R/W    | 0h      | Tx Event FIFO New Entry Interrupt Enable                                                                 | Tx Event FIFO New Entry Interrupt Enable                                                                 |
|    11 | TFEE    | R/W    | 0h      | Tx FIFO Empty Interrupt Enable Reset Source: hsrst_n                                                     | Tx FIFO Empty Interrupt Enable Reset Source: hsrst_n                                                     |
|    10 | TCFE    | R/W    | 0h      | Transmission Cancellation Finished Interrupt Enable Reset Source: hsrst_n                                | Transmission Cancellation Finished Interrupt Enable Reset Source: hsrst_n                                |
|     9 | TCE     | R/W    | 0h      | Transmission Completed Interrupt Enable Reset Source: hsrst_n                                            | Transmission Completed Interrupt Enable Reset Source: hsrst_n                                            |
|     8 | HPME    | R/W    | 0h      | High Priority Message Interrupt Enable Reset Source: hsrst_n 0h Interrupt disabled                       | High Priority Message Interrupt Enable Reset Source: hsrst_n 0h Interrupt disabled                       |
|     7 | RF1LE   | R/W    | 0h      | Rx FIFO 1 Message Lost Interrupt Enable Reset Source: hsrst_n 0h Interrupt disabled                      | Rx FIFO 1 Message Lost Interrupt Enable Reset Source: hsrst_n 0h Interrupt disabled                      |
|     6 | RF1FE   | R/W    | 0h      | Rx FIFO 1 Full Interrupt Enable                                                                          | Rx FIFO 1 Full Interrupt Enable                                                                          |
|     5 | RF1WE   | R/W    | 0h      | Rx FIFO 1 Watermark Reached Interrupt Enable                                                             | Rx FIFO 1 Watermark Reached Interrupt Enable                                                             |
|     4 | RF1NE   | R/W    | 0h      | Rx FIFO 1 New Message Interrupt Enable Reset Source: hsrst_n                                             | Rx FIFO 1 New Message Interrupt Enable Reset Source: hsrst_n                                             |
|     3 | RF0LE   | R/W    | 0h      | 0h Interrupt disabled 1h Interrupt enabled Rx FIFO 0 Message Lost Interrupt Enable Reset Source: hsrst_n | 0h Interrupt disabled 1h Interrupt enabled Rx FIFO 0 Message Lost Interrupt Enable Reset Source: hsrst_n |

## Table 14-18847. MCAN\_CORE\_IE Register Field Descriptions (continued)

<!-- image -->

## Table 14-18847. MCAN\_CORE\_IE Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                   |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------|
|     2 | RF0FE   | R/W    | 0h      | Rx FIFO 0 Full Interrupt Enable Reset Source: hsrst_n 0h Interrupt disabled 1h Interrupt enabled              |
|     1 | RF0WE   | R/W    | 0h      | Rx FIFO 0 Watermark Reached Interrupt Enable Reset Source: hsrst_n 0h Interrupt disabled 1h Interrupt enabled |
|     0 | RF0NE   | R/W    | 0h      | Rx FIFO 0 New Message Interrupt Enable Reset Source: hsrst_n 0h Interrupt disabled 1h Interrupt enabled       |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.34 MCAN\_CORE\_ILS Register

## 14.8.5.1.2.34.1 MCAN\_CORE\_ILS Register (Offset = 58h) [reset = 0h]

Interrupt line select (m\_can\_int0 or m\_can\_int1)

Return to Summary Table

## Table 14-18848. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1058h         |
| MCU_MCAN0       | 04E0 8058h         |
| MCU_MCAN1       | 04E1 8058h         |

## Figure 14-9320. MCAN\_CORE\_ILS Name Register

| 31       | 30       | 29    | 28    | 27    | 26    | 25    | 24    |
|----------|----------|-------|-------|-------|-------|-------|-------|
| RESERVED | RESERVED | ARAL  | PEDL  | PEAL  | WDIL  | BOL   | EWL   |
| NONE     | NONE     | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h       | 0h       | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23       | 22       | 21    | 20    | 19    | 18    | 17    | 16    |
| EPL      | ELOL     | BEUL  | BECL  | DRXL  | TOOL  | MRAFL | TSWL  |
| R/W      | R/W      | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h       | 0h       | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15       | 14       | 13    | 12    | 11    | 10    | 9     | 8     |
| TEFLL    | TEFFL    | TEFWL | TEFNL | TFEL  | TCFL  | TCL   | HPML  |
| R/W      | R/W      | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h       | 0h       | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7        | 6        | 5     | 4     | 3     | 2     | 1     | 0     |
| RF1LL    | RF1FL    | RF1WL | RF1NL | RF0LL | RF0FL | RF0WL | RF0NL |
| R/W      | R/W      | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h       | 0h       | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-18849. MCAN\_CORE\_ILS Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                              |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:30 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                 |
| 29    | ARAL     | R/W    | 0h      | Access to Reserved Address Line Reset Source: hsrst_n 0h Interrupt assigned to interrupt line INT0 1h Interrupt assigned to interrupt line INT1          |
| 28    | PEDL     | R/W    | 0h      | Protocol Error in Data Phase Line Reset Source: hsrst_n 0h Interrupt assigned to interrupt line INT0 1h Interrupt assigned to interrupt line INT1        |
| 27    | PEAL     | R/W    | 0h      | Protocol Error in Arbitration Phase Line Reset Source: hsrst_n 0h Interrupt assigned to interrupt line INT0 1h Interrupt assigned to interrupt line INT1 |
| 26    | WDIL     | R/W    | 0h      | Watchdog Interrupt Line Reset Source: hsrst_n 0h Interrupt assigned to interrupt line INT0 1h Interrupt assigned to interrupt line INT1                  |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18849. MCAN\_CORE\_ILS Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                   | Description                                                   | Description                                                   | Description                                                   | Description                                                   | Description                                                   |
|-------|---------|--------|---------|---------------------------------------------------------------|---------------------------------------------------------------|---------------------------------------------------------------|---------------------------------------------------------------|---------------------------------------------------------------|---------------------------------------------------------------|
|    25 | BOL     | R/W    | 0h      | Bus_Off Status Interrupt Line Source: hsrst_n                 | Bus_Off Status Interrupt Line Source: hsrst_n                 | Bus_Off Status Interrupt Line Source: hsrst_n                 | Bus_Off Status Interrupt Line Source: hsrst_n                 | Bus_Off Status Interrupt Line Source: hsrst_n                 | Bus_Off Status Interrupt Line Source: hsrst_n                 |
|    25 | BOL     | R/W    | 0h      | Reset 0h 1h                                                   | Interrupt assigned Interrupt assigned                         | to to                                                         | interrupt interrupt                                           | line line                                                     | INT0 INT1                                                     |
|    24 | EWL     | R/W    | 0h      | Warning Status Interrupt Line Reset Source: hsrst_n           | Warning Status Interrupt Line Reset Source: hsrst_n           | Warning Status Interrupt Line Reset Source: hsrst_n           | Warning Status Interrupt Line Reset Source: hsrst_n           | Warning Status Interrupt Line Reset Source: hsrst_n           | Warning Status Interrupt Line Reset Source: hsrst_n           |
|    24 | EWL     | R/W    | 0h      | 0h 1h                                                         | Interrupt assigned Interrupt assigned                         | to to                                                         | interrupt interrupt                                           | line line                                                     | INT0 INT1                                                     |
|    23 | EPL     | R/W    | 0h      | Error Passive Interrupt Line                                  | Error Passive Interrupt Line                                  | Error Passive Interrupt Line                                  | Error Passive Interrupt Line                                  | Error Passive Interrupt Line                                  | Error Passive Interrupt Line                                  |
|    23 | EPL     | R/W    | 0h      | Reset 0h 1h                                                   | Source: hsrst_n Interrupt assigned Interrupt assigned         | to to                                                         | interrupt interrupt                                           | line line                                                     | INT0 INT1                                                     |
|    22 | ELOL    | R/W    | 0h      | Error Logging Overflow Interrupt Line Reset Source: hsrst_n   | Error Logging Overflow Interrupt Line Reset Source: hsrst_n   | Error Logging Overflow Interrupt Line Reset Source: hsrst_n   | Error Logging Overflow Interrupt Line Reset Source: hsrst_n   | Error Logging Overflow Interrupt Line Reset Source: hsrst_n   | Error Logging Overflow Interrupt Line Reset Source: hsrst_n   |
|    22 | ELOL    | R/W    | 0h      | 0h 1h                                                         | Interrupt assigned Interrupt assigned                         | to to                                                         | interrupt interrupt                                           | line line                                                     | INT0 INT1                                                     |
|    21 | BEUL    | R/W    | 0h      | Bit Error Uncorrected Interrupt Line                          | Bit Error Uncorrected Interrupt Line                          | Bit Error Uncorrected Interrupt Line                          | Bit Error Uncorrected Interrupt Line                          | Bit Error Uncorrected Interrupt Line                          | Bit Error Uncorrected Interrupt Line                          |
|    21 | BEUL    | R/W    | 0h      | Reset 0h 1h                                                   | Source: hsrst_n Interrupt assigned Interrupt assigned         | to to                                                         | interrupt interrupt                                           | line line                                                     | INT0 INT1                                                     |
|    20 | BECL    | R/W    | 0h      | Bit Error Corrected Interrupt Line Reset Source: hsrst_n      | Bit Error Corrected Interrupt Line Reset Source: hsrst_n      | Bit Error Corrected Interrupt Line Reset Source: hsrst_n      | Bit Error Corrected Interrupt Line Reset Source: hsrst_n      | Bit Error Corrected Interrupt Line Reset Source: hsrst_n      | Bit Error Corrected Interrupt Line Reset Source: hsrst_n      |
|    20 | BECL    | R/W    | 0h      | 0h 1h                                                         | Interrupt assigned Interrupt assigned                         | to to                                                         | interrupt interrupt                                           | line line                                                     | INT0 INT1                                                     |
|    19 | DRXL    | R/W    | 0h      | Message stored to Dedicated Rx Buffer Interrupt Line          | Message stored to Dedicated Rx Buffer Interrupt Line          | Message stored to Dedicated Rx Buffer Interrupt Line          | Message stored to Dedicated Rx Buffer Interrupt Line          | Message stored to Dedicated Rx Buffer Interrupt Line          | Message stored to Dedicated Rx Buffer Interrupt Line          |
|    19 | DRXL    | R/W    | 0h      | Reset 0h 1h                                                   | Source: hsrst_n Interrupt assigned Interrupt assigned         | to to                                                         | interrupt interrupt                                           | line line                                                     | INT0 INT1                                                     |
|    18 | TOOL    | R/W    | 0h      | Timeout Occurred Interrupt Line                               | Timeout Occurred Interrupt Line                               | Timeout Occurred Interrupt Line                               | Timeout Occurred Interrupt Line                               | Timeout Occurred Interrupt Line                               | Timeout Occurred Interrupt Line                               |
|    18 | TOOL    | R/W    | 0h      | 0h 1h                                                         | Interrupt assigned Interrupt assigned                         | to to                                                         | interrupt interrupt                                           | line line                                                     | INT0 INT1                                                     |
|    17 | MRAFL   | R/W    | 0h      | Message RAM Access Failure Interrupt Line                     | Message RAM Access Failure Interrupt Line                     | Message RAM Access Failure Interrupt Line                     | Message RAM Access Failure Interrupt Line                     | Message RAM Access Failure Interrupt Line                     | Message RAM Access Failure Interrupt Line                     |
|    17 | MRAFL   | R/W    | 0h      | 0h 1h                                                         | Interrupt assigned Interrupt assigned                         | to to                                                         | interrupt interrupt                                           | line line                                                     | INT0 INT1                                                     |
|    16 | TSWL    | R/W    | 0h      | Timestamp Wraparound Interrupt Line Reset Source: hsrst_n     | Timestamp Wraparound Interrupt Line Reset Source: hsrst_n     | Timestamp Wraparound Interrupt Line Reset Source: hsrst_n     | Timestamp Wraparound Interrupt Line Reset Source: hsrst_n     | Timestamp Wraparound Interrupt Line Reset Source: hsrst_n     | Timestamp Wraparound Interrupt Line Reset Source: hsrst_n     |
|    16 | TSWL    | R/W    | 0h      | 0h 1h                                                         | Interrupt assigned Interrupt assigned to                      | to                                                            | interrupt interrupt                                           | line line                                                     | INT0 INT1                                                     |
|    15 | TEFLL   | R/W    | 0h      | Tx Event FIFO Event Lost Interrupt Line Reset Source: hsrst_n | Tx Event FIFO Event Lost Interrupt Line Reset Source: hsrst_n | Tx Event FIFO Event Lost Interrupt Line Reset Source: hsrst_n | Tx Event FIFO Event Lost Interrupt Line Reset Source: hsrst_n | Tx Event FIFO Event Lost Interrupt Line Reset Source: hsrst_n | Tx Event FIFO Event Lost Interrupt Line Reset Source: hsrst_n |
|    15 | TEFLL   | R/W    | 0h      | 0h 1h                                                         | Interrupt assigned Interrupt assigned to                      | to                                                            | interrupt interrupt                                           | line line                                                     | INT0 INT1                                                     |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18849. MCAN\_CORE\_ILS Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                          | Description                                                          | Description                                                          | Description                                                          | Description                                                          | Description                                                          |
|-------|---------|--------|---------|----------------------------------------------------------------------|----------------------------------------------------------------------|----------------------------------------------------------------------|----------------------------------------------------------------------|----------------------------------------------------------------------|----------------------------------------------------------------------|
|    14 | TEFFL   | R/W    | 0h      | Tx Event FIFO Full Interrupt Line                                    | Tx Event FIFO Full Interrupt Line                                    | Tx Event FIFO Full Interrupt Line                                    | Tx Event FIFO Full Interrupt Line                                    | Tx Event FIFO Full Interrupt Line                                    | Tx Event FIFO Full Interrupt Line                                    |
|    14 | TEFFL   | R/W    | 0h      | Reset 0h 1h                                                          | Source: hsrst_n Interrupt assigned Interrupt assigned                | to to                                                                | interrupt interrupt                                                  | line line                                                            | INT0 INT1                                                            |
|    13 | TEFWL   | R/W    | 0h      | Tx Event FIFO Watermark Reached Interrupt Line Reset Source: hsrst_n | Tx Event FIFO Watermark Reached Interrupt Line Reset Source: hsrst_n | Tx Event FIFO Watermark Reached Interrupt Line Reset Source: hsrst_n | Tx Event FIFO Watermark Reached Interrupt Line Reset Source: hsrst_n | Tx Event FIFO Watermark Reached Interrupt Line Reset Source: hsrst_n | Tx Event FIFO Watermark Reached Interrupt Line Reset Source: hsrst_n |
|    13 | TEFWL   | R/W    | 0h      | 0h 1h                                                                | Interrupt assigned Interrupt assigned                                | to to                                                                | interrupt interrupt                                                  | line line                                                            | INT0 INT1                                                            |
|    12 | TEFNL   | R/W    | 0h      | Tx Event FIFO New Entry Interrupt Line                               | Tx Event FIFO New Entry Interrupt Line                               | Tx Event FIFO New Entry Interrupt Line                               | Tx Event FIFO New Entry Interrupt Line                               | Tx Event FIFO New Entry Interrupt Line                               | Tx Event FIFO New Entry Interrupt Line                               |
|    12 | TEFNL   | R/W    | 0h      | Reset 0h 1h                                                          | Source: hsrst_n Interrupt assigned Interrupt assigned                | to to                                                                | interrupt interrupt                                                  | line line                                                            | INT0 INT1                                                            |
|    11 | TFEL    | R/W    | 0h      | Tx FIFO Empty Interrupt Line Reset Source: hsrst_n                   | Tx FIFO Empty Interrupt Line Reset Source: hsrst_n                   | Tx FIFO Empty Interrupt Line Reset Source: hsrst_n                   | Tx FIFO Empty Interrupt Line Reset Source: hsrst_n                   | Tx FIFO Empty Interrupt Line Reset Source: hsrst_n                   | Tx FIFO Empty Interrupt Line Reset Source: hsrst_n                   |
|    11 | TFEL    | R/W    | 0h      | 0h 1h                                                                | Interrupt assigned Interrupt assigned                                | to                                                                   | interrupt interrupt                                                  | line line                                                            | INT0 INT1                                                            |
|    11 | TFEL    | R/W    | 0h      |                                                                      |                                                                      | to                                                                   |                                                                      |                                                                      |                                                                      |
|    10 | TCFL    | R/W    | 0h      | Transmission Cancellation Finished Interrupt Line                    | Transmission Cancellation Finished Interrupt Line                    | Transmission Cancellation Finished Interrupt Line                    | Transmission Cancellation Finished Interrupt Line                    | Transmission Cancellation Finished Interrupt Line                    | Transmission Cancellation Finished Interrupt Line                    |
|    10 | TCFL    | R/W    | 0h      | 0h 1h                                                                | Interrupt assigned Interrupt assigned                                | to to                                                                | interrupt interrupt                                                  | line line                                                            | INT0 INT1                                                            |
|     9 | TCL     | R/W    | 0h      | Transmission Completed Interrupt Line Reset Source: hsrst_n          | Transmission Completed Interrupt Line Reset Source: hsrst_n          | Transmission Completed Interrupt Line Reset Source: hsrst_n          | Transmission Completed Interrupt Line Reset Source: hsrst_n          | Transmission Completed Interrupt Line Reset Source: hsrst_n          | Transmission Completed Interrupt Line Reset Source: hsrst_n          |
|     9 | TCL     | R/W    | 0h      | 0h 1h                                                                | Interrupt assigned Interrupt assigned                                | to to                                                                | interrupt interrupt                                                  | line line                                                            | INT0 INT1                                                            |
|     8 | HPML    | R/W    | 0h      | High Priority Message Interrupt Line                                 | High Priority Message Interrupt Line                                 | High Priority Message Interrupt Line                                 | High Priority Message Interrupt Line                                 | High Priority Message Interrupt Line                                 | High Priority Message Interrupt Line                                 |
|     8 | HPML    | R/W    | 0h      | Reset 0h 1h                                                          | Source: hsrst_n Interrupt assigned Interrupt assigned                | to to                                                                | interrupt interrupt                                                  | line line                                                            | INT0 INT1                                                            |
|     7 | RF1LL   | R/W    | 0h      | Rx FIFO 1 Message Lost Interrupt Line Reset Source: hsrst_n          | Rx FIFO 1 Message Lost Interrupt Line Reset Source: hsrst_n          | Rx FIFO 1 Message Lost Interrupt Line Reset Source: hsrst_n          | Rx FIFO 1 Message Lost Interrupt Line Reset Source: hsrst_n          | Rx FIFO 1 Message Lost Interrupt Line Reset Source: hsrst_n          | Rx FIFO 1 Message Lost Interrupt Line Reset Source: hsrst_n          |
|     7 | RF1LL   | R/W    | 0h      | 0h 1h                                                                | Interrupt assigned Interrupt assigned                                | to to                                                                | interrupt interrupt                                                  | line line                                                            | INT0 INT1                                                            |
|     6 | RF1FL   | R/W    | 0h      | Rx FIFO 1 Full Interrupt Line                                        | Rx FIFO 1 Full Interrupt Line                                        | Rx FIFO 1 Full Interrupt Line                                        | Rx FIFO 1 Full Interrupt Line                                        | Rx FIFO 1 Full Interrupt Line                                        | Rx FIFO 1 Full Interrupt Line                                        |
|     6 | RF1FL   | R/W    | 0h      | 0h 1h                                                                | Interrupt assigned Interrupt assigned                                | to to                                                                | interrupt interrupt                                                  | line line                                                            | INT0 INT1                                                            |
|     5 | RF1WL   | R/W    | 0h      | Rx FIFO 1 Watermark Reached Interrupt Line Reset Source: hsrst_n     | Rx FIFO 1 Watermark Reached Interrupt Line Reset Source: hsrst_n     | Rx FIFO 1 Watermark Reached Interrupt Line Reset Source: hsrst_n     | Rx FIFO 1 Watermark Reached Interrupt Line Reset Source: hsrst_n     | Rx FIFO 1 Watermark Reached Interrupt Line Reset Source: hsrst_n     | Rx FIFO 1 Watermark Reached Interrupt Line Reset Source: hsrst_n     |
|     5 | RF1WL   | R/W    | 0h      | 0h 1h                                                                | Interrupt assigned Interrupt assigned                                | to to                                                                | interrupt interrupt                                                  | line line                                                            | INT0 INT1                                                            |
|     4 | RF1NL   | R/W    | 0h      | Rx FIFO 1 New Message Interrupt Line Reset Source: hsrst_n           | Rx FIFO 1 New Message Interrupt Line Reset Source: hsrst_n           | Rx FIFO 1 New Message Interrupt Line Reset Source: hsrst_n           | Rx FIFO 1 New Message Interrupt Line Reset Source: hsrst_n           | Rx FIFO 1 New Message Interrupt Line Reset Source: hsrst_n           | Rx FIFO 1 New Message Interrupt Line Reset Source: hsrst_n           |
|     4 | RF1NL   | R/W    | 0h      | 0h 1h                                                                | Interrupt assigned Interrupt assigned                                | to to                                                                | interrupt interrupt                                                  | line line                                                            | INT0 INT1                                                            |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18849. MCAN\_CORE\_ILS Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     3 | RF0LL   | R/W    | 0h      | Rx FIFO 0 Message Lost Interrupt Line Reset Source: hsrst_n 0h Interrupt assigned to interrupt line INT0 1h Interrupt assigned to interrupt line INT1      |
|     2 | RF0FL   | R/W    | 0h      | Rx FIFO 0 Full Interrupt Line Reset Source: hsrst_n 0h Interrupt assigned to interrupt line INT0 1h Interrupt assigned to interrupt line INT1              |
|     1 | RF0WL   | R/W    | 0h      | Rx FIFO 0 Watermark Reached Interrupt Line Reset Source: hsrst_n 0h Interrupt assigned to interrupt line INT0 1h Interrupt assigned to interrupt line INT1 |
|     0 | RF0NL   | R/W    | 0h      | Rx FIFO 0 New Message Interrupt Line Reset Source: hsrst_n 0h Interrupt assigned to interrupt line INT0 1h Interrupt assigned to interrupt line INT1       |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.35 MCAN\_CORE\_ILE Register

## 14.8.5.1.2.35.1 MCAN\_CORE\_ILE Register (Offset = 5Ch) [reset = 0h]

Enable/disable interrupt lines m\_can\_int0 / m\_can\_int1

Return to Summary Table

## Table 14-18850. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 105Ch         |
| MCU_MCAN0       | 04E0 805Ch         |
| MCU_MCAN1       | 04E1 805Ch         |

## Figure 14-9321. MCAN\_CORE\_ILE Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25         | 24       |
|----------|----------|----------|----------|----------|----------|------------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED |
| 22       | 22       | 22       | 22       | 22       | 22       | 22         | 22       |
| 21       | 21       | 21       | 21       | 21       | 21       | 21         | 21       |
| 23 20 15 | 19       | 18       | 17       | 16       | RESERVED | NONE 0h 14 | 13       |
| 12       | 12       | 12       | 12       | 12       | 12       | 12         | 12       |
| 11       | 11       | 11       | 11       | 11       | 11       | 11         | 11       |
| 10       | 10       | 10       | 10       | 10       | 10       | 10         | 10       |
| 9 7      | 8        | RESERVED | 6        | 5        | 4        | NONE 0h 3  | 2        |
| 1        | 1        | 1        | 1        | 1        | 1        | 1          | 1        |
| 0        | 0        | 0        | 0        | 0        | 0        | 0          | 0        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED |
| EINT0    | NONE     | R/W      | R/W      | 0h       | EINT1 0h | 0h         |          |

## Table 14-18851. MCAN\_CORE\_ILE Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                  |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------|
| 31:2  | RESERVED | NONE   | 0h      | Reserved                                                                                                     |
| 1     | EINT1    | R/W    | 0h      | Enable Interrupt Line 1 Reset Source: hsrst_n 0h Interrupt line INT1 disabled 1h Interrupt line INT1 enabled |
| 0     | EINT0    | R/W    | 0h      | Enable Interrupt Line 0 Reset Source: hsrst_n 0h Interrupt line INT0 disabled 1h Interrupt line INT0 enabled |

## 14.8.5.1.2.36 MCAN\_CORE\_RESERVED55 Register

## 14.8.5.1.2.36.1 MCAN\_CORE\_RESERVED55 Register (Offset = 60h) [reset = 0h]

Reserved field

Return to Summary Table

## Table 14-18852. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1060h         |
| MCU_MCAN0       | 04E0 8060h         |
| MCU_MCAN1       | 04E1 8060h         |

## Figure 14-9322. MCAN\_CORE\_RESERVED55 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18853. MCAN\_CORE\_RESERVED55 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:0  | RESERVED | NONE   | 0h      | Reserved      |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.37 MCAN\_CORE\_RESERVED66 Register

## 14.8.5.1.2.37.1 MCAN\_CORE\_RESERVED66 Register (Offset = 64h) [reset = 0h]

Reserved field

Return to Summary Table

## Table 14-18854. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1064h         |
| MCU_MCAN0       | 04E0 8064h         |
| MCU_MCAN1       | 04E1 8064h         |

## Figure 14-9323. MCAN\_CORE\_RESERVED66 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18855. MCAN\_CORE\_RESERVED66 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:0  | RESERVED | NONE   | 0h      | Reserved      |

## 14.8.5.1.2.38 MCAN\_CORE\_RESERVED77 Register

## 14.8.5.1.2.38.1 MCAN\_CORE\_RESERVED77 Register (Offset = 68h) [reset = 0h]

Reserved field

Return to Summary Table

## Table 14-18856. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1068h         |
| MCU_MCAN0       | 04E0 8068h         |
| MCU_MCAN1       | 04E1 8068h         |

## Figure 14-9324. MCAN\_CORE\_RESERVED77 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18857. MCAN\_CORE\_RESERVED77 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:0  | RESERVED | NONE   | 0h      | Reserved      |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.39 MCAN\_CORE\_RESERVED88 Register

## 14.8.5.1.2.39.1 MCAN\_CORE\_RESERVED88 Register (Offset = 6Ch) [reset = 0h]

Reserved field

Return to Summary Table

## Table 14-18858. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 106Ch         |
| MCU_MCAN0       | 04E0 806Ch         |
| MCU_MCAN1       | 04E1 806Ch         |

## Figure 14-9325. MCAN\_CORE\_RESERVED88 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18859. MCAN\_CORE\_RESERVED88 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:0  | RESERVED | NONE   | 0h      | Reserved      |

## 14.8.5.1.2.40 MCAN\_CORE\_RESERVED99 Register

## 14.8.5.1.2.40.1 MCAN\_CORE\_RESERVED99 Register (Offset = 70h) [reset = 0h]

Reserved field

Return to Summary Table

## Table 14-18860. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1070h         |
| MCU_MCAN0       | 04E0 8070h         |
| MCU_MCAN1       | 04E1 8070h         |

## Figure 14-9326. MCAN\_CORE\_RESERVED99 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18861. MCAN\_CORE\_RESERVED99 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:0  | RESERVED | NONE   | 0h      | Reserved      |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.41 MCAN\_CORE\_RESERVED1010 Register

## 14.8.5.1.2.41.1 MCAN\_CORE\_RESERVED1010 Register (Offset = 74h) [reset = 0h]

Reserved field

Return to Summary Table

## Table 14-18862. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1074h         |
| MCU_MCAN0       | 04E0 8074h         |
| MCU_MCAN1       | 04E1 8074h         |

## Figure 14-9327. MCAN\_CORE\_RESERVED1010 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18863. MCAN\_CORE\_RESERVED1010 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:0  | RESERVED | NONE   | 0h      | Reserved      |

## 14.8.5.1.2.42 MCAN\_CORE\_RESERVED1111 Register

## 14.8.5.1.2.42.1 MCAN\_CORE\_RESERVED1111 Register (Offset = 78h) [reset = 0h]

Reserved field

Return to Summary Table

## Table 14-18864. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1078h         |
| MCU_MCAN0       | 04E0 8078h         |
| MCU_MCAN1       | 04E1 8078h         |

## Figure 14-9328. MCAN\_CORE\_RESERVED1111 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18865. MCAN\_CORE\_RESERVED1111 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:0  | RESERVED | NONE   | 0h      | Reserved      |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.43 MCAN\_CORE\_RESERVED1212 Register

## 14.8.5.1.2.43.1 MCAN\_CORE\_RESERVED1212 Register (Offset = 7Ch) [reset = 0h]

Reserved field

Return to Summary Table

## Table 14-18866. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 107Ch         |
| MCU_MCAN0       | 04E0 807Ch         |
| MCU_MCAN1       | 04E1 807Ch         |

## Figure 14-9329. MCAN\_CORE\_RESERVED1212 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18867. MCAN\_CORE\_RESERVED1212 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:0  | RESERVED | NONE   | 0h      | Reserved      |

## 14.8.5.1.2.44 MCAN\_CORE\_GFC Register

## 14.8.5.1.2.44.1 MCAN\_CORE\_GFC Register (Offset = 80h) [reset = 0h]

Handling of non-matching frames and remote frames

Return to Summary Table

Table 14-18868. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1080h         |
| MCU_MCAN0       | 04E0 8080h         |
| MCU_MCAN1       | 04E1 8080h         |

## Figure 14-9330. MCAN\_CORE\_GFC Name Register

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
| RESERVED | RESERVED | ANFS     | ANFS     | ANFE     | ANFE     | RRFS     | RRFE     |
| NONE     | NONE     | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18869. MCAN\_CORE\_GFC Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                             |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                |
| 5:4   | ANFS     | R/W    | 0h      | Accept Non-matching Frames Standard Defines how received messages with 11-bit IDs that do not match any element of the filter list are treated. Reset Source: hsrst_n 0h Accept in Rx FIFO 0 1h Accept in Rx FIFO 1 2h Reject 3h Reject |
| 3:2   | ANFE     | R/W    | 0h      | Accept Non-matching Frames Extended Defines how received messages with 29-bit IDs that do not match any element of the filter list are treated. Reset Source: hsrst_n 0h Accept in Rx FIFO 0 1h Accept in Rx FIFO 1 2h Reject 3h Reject |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18869. MCAN\_CORE\_GFC Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                               |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
|     1 | RRFS    | R/W    | 0h      | Reject Remote Frames Standard Reset Source: hsrst_n 0h Filter remote frames with 11-bit standard IDs 1h Reject all remote frames with 11-bit standard IDs |
|     0 | RRFE    | R/W    | 0h      | Reject Remote Frames Extended Reset Source: hsrst_n 0h Filter remote frames with 29-bit extended IDs 1h Reject all remote frames with 29-bit extended IDs |

## 14.8.5.1.2.45 MCAN\_CORE\_SIDFC Register

## 14.8.5.1.2.45.1 MCAN\_CORE\_SIDFC Register (Offset = 84h) [reset = 0h]

Number of filter elements, pointer to start of filter list

Return to Summary Table

## Table 14-18870. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1084h         |
| MCU_MCAN0       | 04E0 8084h         |
| MCU_MCAN1       | 04E1 8084h         |

## Figure 14-9331. MCAN\_CORE\_SIDFC Name Register

| 31       | 30       | 29           | 28       | 27       | 26       | 25       | 24       |
|----------|----------|--------------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED     | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| 22       | 22       | 22           | 22       | 22       | 22       | 22       | 22       |
| 21       | 21       | 21           | 21       | 21       | 21       | 21       | 21       |
| 23 20 15 | 19       | 18 R/W 0h    | 17       | 16       | LSS      | 14       | 13       |
| 12       | 12       | 12           | 12       | 12       | 12       | 12       | 12       |
| 11       | 11       | 11           | 11       | 11       | 11       | 11       | 11       |
| 10       | 10       | 10           | 10       | 10       | 10       | 10       | 10       |
| 9 7      | 8        | FLSSA R/W 0h | 6        | 5        | 4        | 3        | 2        |
| 1        | 1        | 1            | 1        | 1        | 1        | 1        | 1        |
| 0        | 0        | 0            | 0        | 0        | 0        | 0        | 0        |
| FLSSA    | FLSSA    | FLSSA        | FLSSA    | FLSSA    | FLSSA    | FLSSA    | FLSSA    |
| 0h 0h    |          |              |          |          |          |          |          |

## Table 14-18871. MCAN\_CORE\_SIDFC Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                         |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:24 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                            |
| 23:16 | LSS      | R/W    | 0h      | List Size Standard Reset Source: hsrst_n 0h No standard Message ID filter 1h-80 Number of standard Message ID filter h elements >80h Values greater than 128 are interpreted as 128 |
| 15:2  | FLSSA    | R/W    | 0h      | Filter List Standard Start Address Start address of standard Message ID filter list (32-bit word address, see Message RAM Configuration). Reset Source: hsrst_n                     |
| 1:0   | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                            |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.46 MCAN\_CORE\_XIDFC Register

## 14.8.5.1.2.46.1 MCAN\_CORE\_XIDFC Register (Offset = 88h) [reset = 0h]

Number of filter elements, pointer to start of filter list

Return to Summary Table

## Table 14-18872. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1088h         |
| MCU_MCAN0       | 04E0 8088h         |
| MCU_MCAN1       | 04E1 8088h         |

## Figure 14-9332. MCAN\_CORE\_XIDFC Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED |          |          |          | LSE      |          |          |          |
| NONE     |          |          |          | R/W      |          |          |          |
| 0h       |          |          |          | 0h       |          |          |          |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| FLESA    | FLESA    | FLESA    | FLESA    | FLESA    | FLESA    | FLESA    | FLESA    |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
|          |          | FLESA    |          |          |          | RESERVED | RESERVED |
|          |          | R/W      |          |          |          | NONE     | NONE     |
|          |          | 0h       |          |          |          | 0h       | 0h       |

## Table 14-18873. MCAN\_CORE\_XIDFC Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                       |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:23 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                          |
| 22:16 | LSE      | R/W    | 0h      | List Size Extended Reset Source: hsrst_n 0h No extended Message ID filter 1h-40 Number of extended Message ID filter h elements >40h Values greater than 64 are interpreted as 64 |
| 15:2  | FLESA    | R/W    | 0h      | Filter List Extended Start Address Start address of extended Message ID filter list (32-bit word address, see Message RAM Configuration). Reset Source: hsrst_n                   |
| 1:0   | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                          |

## 14.8.5.1.2.47 MCAN\_CORE\_RESERVED1313 Register

## 14.8.5.1.2.47.1 MCAN\_CORE\_RESERVED1313 Register (Offset = 8Ch) [reset = 0h]

Reserved field

Return to Summary Table

## Table 14-18874. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 108Ch         |
| MCU_MCAN0       | 04E0 808Ch         |
| MCU_MCAN1       | 04E1 808Ch         |

## Figure 14-9333. MCAN\_CORE\_RESERVED1313 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18875. MCAN\_CORE\_RESERVED1313 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:0  | RESERVED | NONE   | 0h      | Reserved      |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.48 MCAN\_CORE\_XIDAM Register

## 14.8.5.1.2.48.1 MCAN\_CORE\_XIDAM Register (Offset = 90h) [reset = 1FFFFFFFh]

29-bit logical AND mask for J1939

Return to Summary Table

## Table 14-18876. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1090h         |
| MCU_MCAN0       | 04E0 8090h         |
| MCU_MCAN1       | 04E1 8090h         |

## Figure 14-9334. MCAN\_CORE\_XIDAM Name Register

|   31 | 30       |   29 | 28        |   27 | 26        |   25 |   24 |
|------|----------|------|-----------|------|-----------|------|------|
|      | RESERVED |      |           |      | EIDM      |      |      |
|      | NONE     |      |           |      | R/W       |      |      |
|      | 0h       |      |           |      | 1FFFFFFFh |      |      |
|   23 | 22       |   21 | 20        |   19 | 18        |   17 |   16 |
|      |          |      | EIDM      |      |           |      |      |
|      |          |      | R/W       |      |           |      |      |
|      |          |      | 1FFFFFFFh |      |           |      |      |
|   15 | 14       |   13 | 12        |   11 | 10        |    9 |    8 |
|      |          |      | EIDM      |      |           |      |      |
|      |          |      | R/W       |      |           |      |      |
|      |          |      | 1FFFFFFFh |      |           |      |      |
|    7 | 6        |    5 | 4         |    3 | 2         |    1 |    0 |
|      |          |      | EIDM      |      |           |      |      |
|      |          |      | R/W       |      |           |      |      |
|      |          |      | 1FFFFFFFh |      |           |      |      |

## Table 14-18877. MCAN\_CORE\_XIDAM Register Field Descriptions

| Bit   | Field    | Type   | Reset     | Description                                                                                                                                                                                                                                                                        |
|-------|----------|--------|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:29 | RESERVED | NONE   | 0h        | Reserved                                                                                                                                                                                                                                                                           |
| 28:0  | EIDM     | R/W    | 1FFFFFFFh | Extended ID Mask For acceptance filtering of extended frames the Extended ID AND Mask is ANDed with the Message ID of a received frame. Intended for masking of 29-bit IDs in SAE J1939. With the reset value of all bits set to one the mask is not active. Reset Source: hsrst_n |

## 14.8.5.1.2.49 MCAN\_CORE\_HPMS Register

## 14.8.5.1.2.49.1 MCAN\_CORE\_HPMS Register (Offset = 94h) [reset = 0h]

Status monitoring of incoming high priority messages

Return to Summary Table

Table 14-18878. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1094h         |
| MCU_MCAN0       | 04E0 8094h         |
| MCU_MCAN1       | 04E1 8094h         |

## Figure 14-9335. MCAN\_CORE\_HPMS Name Register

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
| FLST     |          |          |          | FIDX     |          |          |          |
| R        |          |          |          | R        |          |          |          |
| 0h       |          |          |          | 0h       |          |          |          |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| MSI      | MSI      |          |          | BIDX     |          |          |          |
| R        | R        |          |          | R        |          |          |          |
| 0h       | 0h       |          |          | 0h       |          |          |          |

## Table 14-18879. MCAN\_CORE\_HPMS Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                          |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                             |
| 15    | FLST     | R      | 0h      | Filter List Indicates the filter list of the matching filter element. Reset Source: hsrst_n 0h Standard Filter List 1h Extended Filter List          |
| 14:8  | FIDX     | R      | 0h      | Filter Index Index of matching filter element. Range is 0 to MCAN_SIDFC[23-16] LSS - 1 respectively MCAN_XIDFC[22-16] LSE - 1. Reset Source: hsrst_n |
| 7:6   | MSI      | R      | 0h      | Message Storage Indicator Reset Source: hsrst_n 0h No FIFO selected 1h FIFO message lost 2h Message stored in FIFO 0 3h Message stored in FIFO 1     |

<!-- image -->

<!-- image -->

## Table 14-18879. MCAN\_CORE\_HPMS Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                               |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------|
| 5:0   | BIDX    | R      | 0h      | Buffer Index Index of Rx FIFO element to which the message was stored. Only valid when the MCAN_HPMS[7-6] MSI = 1h. Reset Source: hsrst_n |

## 14.8.5.1.2.50 MCAN\_CORE\_NDAT1 Register

## 14.8.5.1.2.50.1 MCAN\_CORE\_NDAT1 Register (Offset = 98h) [reset = 0h]

NewDat flags of dedicated Rx buffers 0-31

Return to Summary Table

## Table 14-18880. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 1098h         |
| MCU_MCAN0       | 04E0 8098h         |
| MCU_MCAN1       | 04E1 8098h         |

## Figure 14-9336. MCAN\_CORE\_NDAT1 Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| ND31   | ND30   | ND29   | ND28   | ND27   | ND26   | ND25   | ND24   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| ND23   | ND22   | ND21   | ND20   | ND19   | ND18   | ND17   | ND16   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| ND15   | ND14   | ND13   | ND12   | ND11   | ND10   | ND9    | ND8    |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| ND7    | ND6    | ND5    | ND4    | ND3    | ND2    | ND1    | ND0    |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-18881. MCAN\_CORE\_NDAT1 Register Field Descriptions

|   Bit | Field   | Type   | Reset   | Description                                                                                   |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------|
|    31 | ND31    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    30 | ND30    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    29 | ND29    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    28 | ND28    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18881. MCAN\_CORE\_NDAT1 Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                   |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------|
|    27 | ND27    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    26 | ND26    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    25 | ND25    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    24 | ND24    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    23 | ND23    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    22 | ND22    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    21 | ND21    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated                                       |
|    20 | ND20    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    19 | ND19    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    18 | ND18    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    17 | ND17    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18881. MCAN\_CORE\_NDAT1 Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                   |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------|
|    16 | ND16    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    15 | ND15    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    14 | ND14    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    13 | ND13    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    12 | ND12    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    11 | ND11    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated                                       |
|    10 | ND10    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated                                       |
|     9 | ND9     | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|     8 | ND8     | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|     7 | ND7     | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|     6 | ND6     | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18881. MCAN\_CORE\_NDAT1 Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                   |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------|
|     5 | ND5     | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|     4 | ND4     | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|     3 | ND3     | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|     2 | ND2     | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|     1 | ND1     | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|     0 | ND0     | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |

## 14.8.5.1.2.51 MCAN\_CORE\_NDAT2 Register

## 14.8.5.1.2.51.1 MCAN\_CORE\_NDAT2 Register (Offset = 9Ch) [reset = 0h]

NewDat flags of dedicated Rx buffers 32-63

Return to Summary Table

## Table 14-18882. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 109Ch         |
| MCU_MCAN0       | 04E0 809Ch         |
| MCU_MCAN1       | 04E1 809Ch         |

## Figure 14-9337. MCAN\_CORE\_NDAT2 Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| ND63   | ND62   | ND61   | ND60   | ND59   | ND58   | ND57   | ND56   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| ND55   | ND54   | ND53   | ND52   | ND51   | ND50   | ND49   | ND48   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| ND47   | ND46   | ND45   | ND44   | ND43   | ND42   | ND41   | ND40   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| ND39   | ND38   | ND37   | ND36   | ND35   | ND34   | ND33   | ND32   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-18883. MCAN\_CORE\_NDAT2 Register Field Descriptions

|   Bit | Field   | Type   | Reset   | Description                                                                                   |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------|
|    31 | ND63    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    30 | ND62    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    29 | ND61    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    28 | ND60    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18883. MCAN\_CORE\_NDAT2 Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                   |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------|
|    27 | ND59    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    26 | ND58    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    25 | ND57    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    24 | ND56    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    23 | ND55    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    22 | ND54    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    21 | ND53    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated                                       |
|    20 | ND52    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    19 | ND51    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    18 | ND50    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    17 | ND49    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18883. MCAN\_CORE\_NDAT2 Register Field Descriptions (continued)

|   Bit | Field       | Type   | Reset   | Description                                                                                   |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------|
|    16 | ND48        | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    15 | ND47        | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    14 | ND46        | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    13 | ND45        | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    12 | ND44 R/W1TC |        | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|    11 | ND43        | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated                                       |
|    10 | ND42        | R/W1TC | 0h      | New Data Reset Source: hsrst_n                                                                |
|     9 | ND41        | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|     8 | ND40        | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|     7 | ND39        | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|     6 | ND38        | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18883. MCAN\_CORE\_NDAT2 Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                   |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------|
|     5 | ND37    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|     4 | ND36    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|     3 | ND35    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|     2 | ND34    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|     1 | ND33    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |
|     0 | ND32    | R/W1TC | 0h      | New Data Reset Source: hsrst_n 0h Rx Buffer not updated 1h Rx Buffer updated from new message |

## 14.8.5.1.2.52 MCAN\_CORE\_RXF0C Register

## 14.8.5.1.2.52.1 MCAN\_CORE\_RXF0C Register (Offset = A0h) [reset = 0h]

FIFO 0 operation mode, watermark, size and start address

Return to Summary Table

Table 14-18884. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10A0h         |
| MCU_MCAN0       | 04E0 80A0h         |
| MCU_MCAN1       | 04E1 80A0h         |

## Figure 14-9338. MCAN\_CORE\_RXF0C Name Register

| 31       | 30   | 29   | 28   | 27   | 26   | 25       | 24       |
|----------|------|------|------|------|------|----------|----------|
| F0OM     |      |      |      | F0WM |      |          |          |
| R/W      |      |      |      | R/W  |      |          |          |
| 0h       |      |      |      | 0h   |      |          |          |
| 23       | 22   | 21   | 20   | 19   | 18   | 17       | 16       |
| RESERVED |      |      |      | F0S  |      |          |          |
| NONE     |      |      |      | R/W  |      |          |          |
| 0h       |      |      |      | 0h   |      |          |          |
| 15       | 14   | 13   | 12   | 11   | 10   | 9        | 8        |
| F0SA     | F0SA | F0SA | F0SA | F0SA |      |          |          |
| R/W      | R/W  | R/W  | R/W  | R/W  |      |          |          |
| 0h       | 0h   | 0h   | 0h   | 0h   |      |          |          |
| 7        | 6    | 5    | 4    | 3    | 2    | 1        | 0        |
| F0SA     | F0SA | F0SA | F0SA | F0SA | F0SA | RESERVED | RESERVED |
| R/W      | R/W  | R/W  | R/W  | R/W  | R/W  | NONE     | NONE     |
| 0h       | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       | 0h       |

## Table 14-18885. MCAN\_CORE\_RXF0C Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                   |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | F0OM     | R/W    | 0h      | FIFO 0 Operation Mode FIFO 0 can be operated in blocking or in overwrite mode (see Rx FIFOs). Reset Source: hsrst_n 0h FIFO 0 blocking mode 1h FIFO 0 overwrite mode          |
| 30:24 | F0WM     | R/W    | 0h      | Rx FIFO 0 Watermark Reset Source: hsrst_n 0h Watermark interrupt disabled 1h-40 Level for Rx FIFO 0 watermark interrupt h (MCAN_IR[1] RF0W) >40h Watermark interrupt disabled |
| 23    | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                      |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18885. MCAN\_CORE\_RXF0C Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                         |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 22:16 | F0S      | R/W    | 0h      | Rx FIFO 0 Size Reset Source: hsrst_n 0h No Rx FIFO 0 1h-40 Number of Rx FIFO 0 elements h >40h Values greater than 64 are interpreted as 64 The Rx FIFO 0 elements are indexed from 0 to MCAN_RXF0C[22-16] F0S - 1. |
| 15:2  | F0SA     | R/W    | 0h      | Rx FIFO 0 Start Address Start address of Rx FIFO 0 in Message RAM (32-bit word address, see Message RAM Configuration). Reset Source: hsrst_n                                                                       |
| 1:0   | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                            |

## 14.8.5.1.2.53 MCAN\_CORE\_RXF0S Register

## 14.8.5.1.2.53.1 MCAN\_CORE\_RXF0S Register (Offset = A4h) [reset = 0h]

FIFO 0 message lost/full indication, put index, get index and fill level

Return to Summary Table

Table 14-18886. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10A4h         |
| MCU_MCAN0       | 04E0 80A4h         |
| MCU_MCAN1       | 04E1 80A4h         |

## Figure 14-9339. MCAN\_CORE\_RXF0S Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25   | 24   |
|----------|----------|----------|----------|----------|----------|------|------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RF0L | F0F  |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R    | R    |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h   | 0h   |
| 23       | 22       | 21       | 20       | 19       | 18       | 17   | 16   |
| RESERVED | RESERVED | F0PI     | F0PI     | F0PI     | F0PI     | F0PI | F0PI |
| NONE     | NONE     | R        | R        | R        | R        | R    | R    |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h   | 0h   |
| 15       | 14       | 13       | 12       | 11       | 10       | 9    | 8    |
| RESERVED | RESERVED | F0GI     | F0GI     | F0GI     | F0GI     | F0GI | F0GI |
| NONE     | NONE     | R        | R        | R        | R        | R    | R    |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h   | 0h   |
| 7        | 6        | 5        | 4        | 3        | 2        | 1    | 0    |
| RESERVED |          | F0FL     | F0FL     | F0FL     | F0FL     | F0FL | F0FL |
| NONE     |          | R        | R        | R        | R        | R    | R    |
| 0h       |          | 0h       | 0h       | 0h       | 0h       | 0h   | 0h   |

## Table 14-18887. MCAN\_CORE\_RXF0S Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                              |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:26 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                 |
| 25    | RF0L     | R      | 0h      | Rx FIFO 0 Message Lost This bit is a copy of interrupt flag MCAN_IR[3] RF0L. When the MCAN_IR[3] RF0L flag is reset, this bit is also reset. Note: OverWriting the oldest message when the MCAN_RXF0C[31] F0OM = 1h Reset Source: hsrst_n 0h No Rx FIFO 0 message lost 1h Rx FIFO 0 message lost, also set after write attempt to Rx FIFO 0 of size zero |
| 24    | F0F      | R      | 0h      | Rx FIFO 0 Full Reset Source: hsrst_n 0h Rx FIFO 0 not full 1h Rx FIFO 0 full                                                                                                                                                                                                                                                                             |
| 23:22 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                 |
| 21:16 | F0PI     | R      | 0h      | Rx FIFO 0 Put Index Rx FIFO 0 write index pointer, range 0 to 63. Reset Source: hsrst_n                                                                                                                                                                                                                                                                  |

<!-- image -->

<!-- image -->

## Table 14-18887. MCAN\_CORE\_RXF0S Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                       |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------|
| 15:14 | RESERVED | NONE   | 0h      | Reserved                                                                                          |
| 13:8  | F0GI     | R      | 0h      | Rx FIFO 0 Get Index Rx FIFO 0 read index pointer, range 0 to 63. Reset Source: hsrst_n            |
| 7     | RESERVED | NONE   | 0h      | Reserved                                                                                          |
| 6:0   | F0FL     | R      | 0h      | Rx FIFO 0 Fill Level Number of elements stored in Rx FIFO 0, range 0 to 64. Reset Source: hsrst_n |

## 14.8.5.1.2.54 MCAN\_CORE\_RXF0A Register

## 14.8.5.1.2.54.1 MCAN\_CORE\_RXF0A Register (Offset = A8h) [reset = 0h]

FIFO 0 acknowledge last index of read buffers, updates get index and fill level

Return to Summary Table

## Table 14-18888. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10A8h         |
| MCU_MCAN0       | 04E0 80A8h         |
| MCU_MCAN1       | 04E1 80A8h         |

## Figure 14-9340. MCAN\_CORE\_RXF0A Name Register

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
| RESERVED | RESERVED | F0AI     | F0AI     | F0AI     | F0AI     | F0AI     | F0AI     |
| NONE     | NONE     | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18889. MCAN\_CORE\_RXF0A Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                       |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                          |
| 5:0   | F0AI     | R/W    | 0h      | Rx FIFO 0 Acknowledge Index After the Host CPU has read a message or a sequence of messages from Rx FIFO 0 it has to write the buffer index of the last element read from Rx FIFO 0 to the MCAN_RXF0A[5-0] F0AI field. This will set the Rx FIFO 0 Get Index MCAN_RXF0S[13-8] F0GI field to the MCAN_RXF0A[5-0] F0AI field + 1 and update the FIFO 0 Fill Level MCAN_RXF0S[6-0] F0FL field. Reset Source: hsrst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.55 MCAN\_CORE\_RXBC Register

## 14.8.5.1.2.55.1 MCAN\_CORE\_RXBC Register (Offset = ACh) [reset = 0h]

Start address of Rx buffer section

Return to Summary Table

## Table 14-18890. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10ACh         |
| MCU_MCAN0       | 04E0 80ACh         |
| MCU_MCAN1       | 04E1 80ACh         |

## Figure 14-9341. MCAN\_CORE\_RXBC Name Register

| 31       | 30       | 29          | 28       | 27       | 26       | 25       | 24       |
|----------|----------|-------------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED    | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| 22       | 22       | 22          | 22       | 22       | 22       | 22       | 22       |
| 21       | 21       | 21          | 21       | 21       | 21       | 21       | 21       |
| 23 20 15 | 19       | 18 NONE 0h  | 17       | 16       | RESERVED | 14       | 13       |
| 12       | 12       | 12          | 12       | 12       | 12       | 12       | 12       |
| 11       | 11       | 11          | 11       | 11       | 11       | 11       | 11       |
| 10       | 10       | 10          | 10       | 10       | 10       | 10       | 10       |
| 9 7      | 8        | RBSA R/W 0h | 6        | 5        | 4        | 3        | 2        |
| 1        | 1        | 1           | 1        | 1        | 1        | 1        | 1        |
| 0        | 0        | 0           | 0        | 0        | 0        | 0        | 0        |
| RBSA     | RBSA     | RBSA        | RBSA     | RBSA     | RBSA     | RBSA     | RBSA     |

## Table 14-18891. MCAN\_CORE\_RXBC Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                        |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                           |
| 15:2  | RBSA     | R/W    | 0h      | Rx Buffer Start Address Configures the start address of the Rx Buffers section in the Message RAM (32-bit word address, see Message RAM Configuration). Also used to reference debug messages A, B, C. Note: Debug feature is not supported. Reset Source: hsrst_n |
| 1:0   | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                           |

## 14.8.5.1.2.56 MCAN\_CORE\_RXF1C Register

## 14.8.5.1.2.56.1 MCAN\_CORE\_RXF1C Register (Offset = B0h) [reset = 0h]

FIFO 1 operation mode, watermark, size and start address

Return to Summary Table

Table 14-18892. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10B0h         |
| MCU_MCAN0       | 04E0 80B0h         |
| MCU_MCAN1       | 04E1 80B0h         |

## Figure 14-9342. MCAN\_CORE\_RXF1C Name Register

| 31       | 30   | 29   | 28   | 27   | 26   | 25       | 24       |
|----------|------|------|------|------|------|----------|----------|
| F1OM     |      |      |      | F1WM |      |          |          |
| R/W      |      |      |      | R/W  |      |          |          |
| 0h       |      |      |      | 0h   |      |          |          |
| 23       | 22   | 21   | 20   | 19   | 18   | 17       | 16       |
| RESERVED |      |      |      | F1S  |      |          |          |
| NONE     |      |      |      | R/W  |      |          |          |
| 0h       |      |      |      | 0h   |      |          |          |
| 15       | 14   | 13   | 12   | 11   | 10   | 9        | 8        |
| F1SA     | F1SA | F1SA | F1SA | F1SA |      |          |          |
| R/W      | R/W  | R/W  | R/W  | R/W  |      |          |          |
| 0h       | 0h   | 0h   | 0h   | 0h   |      |          |          |
| 7        | 6    | 5    | 4    | 3    | 2    | 1        | 0        |
| F1SA     | F1SA | F1SA | F1SA | F1SA | F1SA | RESERVED | RESERVED |
| R/W      | R/W  | R/W  | R/W  | R/W  | R/W  | NONE     | NONE     |
| 0h       | 0h   | 0h   | 0h   | 0h   | 0h   | 0h       | 0h       |

## Table 14-18893. MCAN\_CORE\_RXF1C Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                   |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | F1OM     | R/W    | 0h      | FIFO 1 Operation Mode FIFO 1 can be operated in blocking or in overwrite mode (see Rx FIFOs). Reset Source: hsrst_n 0h FIFO 1 blocking mode 1h FIFO 1 overwrite mode          |
| 30:24 | F1WM     | R/W    | 0h      | Rx FIFO 1 Watermark Reset Source: hsrst_n 0h Watermark interrupt disabled 1h-40 Level for Rx FIFO 1 watermark interrupt h (MCAN_IR[5] RF1W) >40h Watermark interrupt disabled |
| 23    | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                      |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18893. MCAN\_CORE\_RXF1C Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                         |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 22:16 | F1S      | R/W    | 0h      | Rx FIFO 1 Size Reset Source: hsrst_n 0h No Rx FIFO 1 1h-40 Number of Rx FIFO 1 elements h >40h Values greater than 64 are interpreted as 64 The Rx FIFO 1 elements are indexed from 0 to MCAN_RXF1C[22-16] F1S - 1. |
| 15:2  | F1SA     | R/W    | 0h      | Rx FIFO 1 Start Address Start address of Rx FIFO 1 in Message RAM (32-bit word address, see Message RAM Configuration). Reset Source: hsrst_n                                                                       |
| 1:0   | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                            |

## 14.8.5.1.2.57 MCAN\_CORE\_RXF1S Register

## 14.8.5.1.2.57.1 MCAN\_CORE\_RXF1S Register (Offset = B4h) [reset = 0h]

FIFO 1 message lost/full indication, put index, get index and fill level

Return to Summary Table

Table 14-18894. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10B4h         |
| MCU_MCAN0       | 04E0 80B4h         |
| MCU_MCAN1       | 04E1 80B4h         |

## Figure 14-9343. MCAN\_CORE\_RXF1S Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25   | 24   |
|----------|----------|----------|----------|----------|----------|------|------|
| DMS      | DMS      | RESERVED | RESERVED | RESERVED | RESERVED | RF1L | F1F  |
| R        | R        | NONE     | NONE     | NONE     | NONE     | R    | R    |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h   | 0h   |
| 23       | 22       | 21       | 20       | 19       | 18       | 17   | 16   |
| RESERVED | RESERVED | F1PI     | F1PI     | F1PI     | F1PI     | F1PI | F1PI |
| NONE     | NONE     | R        | R        | R        | R        | R    | R    |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h   | 0h   |
| 15       | 14       | 13       | 12       | 11       | 10       | 9    | 8    |
| RESERVED | RESERVED | F1GI     | F1GI     | F1GI     | F1GI     | F1GI | F1GI |
| NONE     | NONE     | R        | R        | R        | R        | R    | R    |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h   | 0h   |
| 7        | 6        | 5        | 4        | 3        | 2        | 1    | 0    |
| RESERVED |          | F1FL     | F1FL     | F1FL     | F1FL     | F1FL | F1FL |
| NONE     |          | R        | R        | R        | R        | R    | R    |
| 0h       |          | 0h       | 0h       | 0h       | 0h       | 0h   | 0h   |

## Table 14-18895. MCAN\_CORE\_RXF1S Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                              |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:30 | DMS      | R      | 0h      | Debug Message Status Note: Debug feature is not supported. Reset Source: hsrst_n 0h Idle state, wait for reception of debug messages, DMA request is cleared 1h Debug message A received 2h Debug messages A, B received 3h Debug messages A, B, C received, DMA request is set                                                                          |
| 29:26 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                 |
| 25    | RF1L     | R      | 0h      | Rx FIFO 1 Message Lost This bit is a copy of interrupt flag MCAN_IR[7] RF1L. When the MCAN_IR[7] RF1L flag is reset, this bit is also reset. Note: OverWriting the oldest message when the MCAN_RXF1C[31] F1OM = 1h Reset Source: hsrst_n 0h No Rx FIFO 1 message lost 1h Rx FIFO 1 message lost, also set after write attempt to Rx FIFO 1 of size zero |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18895. MCAN\_CORE\_RXF1S Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                       |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------|
| 24    | F1F      | R      | 0h      | Rx FIFO 1 Full Reset Source: hsrst_n 0h Rx FIFO 1 not full 1h Rx FIFO 1 full                      |
| 23:22 | RESERVED | NONE   | 0h      | Reserved                                                                                          |
| 21:16 | F1PI     | R      | 0h      | Rx FIFO 1 Put Index Rx FIFO 1 write index pointer, range 0 to 63. Reset Source: hsrst_n           |
| 15:14 | RESERVED | NONE   | 0h      | Reserved                                                                                          |
| 13:8  | F1GI     | R      | 0h      | Rx FIFO 1 Get Index Rx FIFO 1 read index pointer, range 0 to 63. Reset Source: hsrst_n            |
| 7     | RESERVED | NONE   | 0h      | Reserved                                                                                          |
| 6:0   | F1FL     | R      | 0h      | Rx FIFO 1 Fill Level Number of elements stored in Rx FIFO 1, range 0 to 64. Reset Source: hsrst_n |

## 14.8.5.1.2.58 MCAN\_CORE\_RXF1A Register

## 14.8.5.1.2.58.1 MCAN\_CORE\_RXF1A Register (Offset = B8h) [reset = 0h]

FIFO 1 acknowledge last index of read buffers, updates get index and fill level

Return to Summary Table

## Table 14-18896. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10B8h         |
| MCU_MCAN0       | 04E0 80B8h         |
| MCU_MCAN1       | 04E1 80B8h         |

## Figure 14-9344. MCAN\_CORE\_RXF1A Name Register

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
| RESERVED | RESERVED |          |          |          | F1AI     |          |          |
| NONE     | NONE     |          |          |          | R/W      |          |          |
| 0h       | 0h       |          |          |          | 0h       |          |          |

## Table 14-18897. MCAN\_CORE\_RXF1A Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                       |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                          |
| 5:0   | F1AI     | R/W    | 0h      | Rx FIFO 1 Acknowledge Index After the Host CPU has read a message or a sequence of messages from Rx FIFO 1 it has to write the buffer index of the last element read from Rx FIFO 1 to the MCAN_RXF1A[5-0] F1AI field. This will set the Rx FIFO 1 Get Index MCAN_RXF1S[13-8] F1GI field to the MCAN_RXF1A[5-0] F1AI field + 1 and update the FIFO 1 Fill Level MCAN_RXF1S[6-0] F1FL field. Reset Source: hsrst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.59 MCAN\_CORE\_RXESC Register

## 14.8.5.1.2.59.1 MCAN\_CORE\_RXESC Register (Offset = BCh) [reset = 0h]

Configure data field size for storage of accepted frames

Return to Summary Table

## Table 14-18898. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10BCh         |
| MCU_MCAN0       | 04E0 80BCh         |
| MCU_MCAN1       | 04E1 80BCh         |

## Figure 14-9345. MCAN\_CORE\_RXESC Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |          | RBDS     |          |
| NONE     | NONE     | NONE     | NONE     | NONE     |          | R/W      |          |
| 0h       | 0h       | 0h       | 0h       | 0h       |          | 0h       |          |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED |          | F1DS     |          | RESERVED |          | F0DS     |          |
| NONE     |          | R/W      |          | NONE     |          | R/W      |          |
| 0h       |          | 0h       |          | 0h       |          | 0h       |          |

## Table 14-18899. MCAN\_CORE\_RXESC Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                    |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:11 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                       |
| 10:8  | RBDS     | R/W    | 0h      | Rx Buffer Data Field Size Reset Source: hsrst_n 0h 8 byte data field 1h 12 byte data field 2h 16 byte data field 3h 20 byte data field 4h 24 byte data field 5h 32 byte data field 6h 48 byte data field 7h 64 byte data field |
| 7     | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                       |

<!-- image -->

## Table 14-18899. MCAN\_CORE\_RXESC Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 6:4   | F1DS     | R/W    | 0h      | Rx FIFO 1 Data Field Size Reset Source: hsrst_n 0h 8 byte data field 1h 12 byte data field 2h 16 byte data field 3h 20 byte data field 4h 24 byte data field 5h 32 byte data field 6h 48 byte data field 7h 64 byte data field                                                                                                                                                                                                                                                                                                                     |
| 3     | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| 2:0   | F0DS     | R/W    | 0h      | Rx FIFO 0 Data Field Size Note: In case the data field size of an accepted CAN frame exceeds the data field size configured for the matching Rx Buffer or Rx FIFO, only the number of bytes as configured by the MCAN_RXESC register are stored to the Rx Buffer respectively Rx FIFO element. The rest of the frame's data field is ignored. Reset Source: hsrst_n 0h 8 byte data field 1h 12 byte data field 2h 16 byte data field 3h 20 byte data field 4h 24 byte data field 5h 32 byte data field 6h 48 byte data field 7h 64 byte data field |

<!-- image -->

## 14.8.5.1.2.60 MCAN\_CORE\_TXBC Register

## 14.8.5.1.2.60.1 MCAN\_CORE\_TXBC Register (Offset = C0h) [reset = 0h]

Configure Tx FIFO/Queue mode, Tx FIFO/Queue size, number of dedicated Tx buffers, Tx buffer start address Return to Summary Table

## Table 14-18900. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10C0h         |
| MCU_MCAN0       | 04E0 80C0h         |
| MCU_MCAN1       | 04E1 80C0h         |

## Figure 14-9346. MCAN\_CORE\_TXBC Name Register

| 31       | 30       | 29   | 28   | 27   | 26   | 25       | 24       |
|----------|----------|------|------|------|------|----------|----------|
| RESERVED | TFQM     |      |      |      | TFQS |          |          |
| NONE     | R/W      |      |      |      | R/W  |          |          |
| 0h       | 0h       |      |      |      | 0h   |          |          |
| 23       | 22       | 21   | 20   | 19   | 18   | 17       | 16       |
| RESERVED | RESERVED |      |      |      | NDTB |          |          |
| NONE     | NONE     |      |      |      | R/W  |          |          |
| 0h       | 0h       |      |      |      | 0h   |          |          |
| 15       | 14       | 13   | 12   | 11   | 10   | 9        | 8        |
| TBSA     | TBSA     | TBSA | TBSA | TBSA | TBSA | TBSA     | TBSA     |
| R/W      | R/W      | R/W  | R/W  | R/W  | R/W  | R/W      | R/W      |
| 0h       | 0h       | 0h   | 0h   | 0h   | 0h   | 0h       | 0h       |
| 7        | 6        | 5    | 4    | 3    | 2    | 1        | 0        |
| TBSA     | TBSA     | TBSA | TBSA | TBSA | TBSA | RESERVED | RESERVED |
| R/W      | R/W      | R/W  | R/W  | R/W  | R/W  | NONE     | NONE     |
| 0h       | 0h       | 0h   | 0h   | 0h   | 0h   | 0h       | 0h       |

## Table 14-18901. MCAN\_CORE\_TXBC Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                              |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                 |
| 30    | TFQM     | R/W    | 0h      | Tx FIFO/Queue Mode Reset Source: hsrst_n 0h Tx FIFO operation 1h Tx Queue operation                                                                                      |
| 29:24 | TFQS     | R/W    | 0h      | Transmit FIFO/Queue Size Reset Source: hsrst_n 0h No Tx FIFO/Queue 1h-20 Number of Tx Buffers used for Tx FIFO/Queue h >20h Values greater than 32 are interpreted as 32 |
| 23:22 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                 |

<!-- image -->

## Table 14-18901. MCAN\_CORE\_TXBC Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                   |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 21:16 | NDTB     | R/W    | 0h      | Number of Dedicated Transmit Buffers Reset Source: hsrst_n 0h No Dedicated Tx Buffers 1h-20 Number of Dedicated Tx Buffers h >20h Values greater than 32 are interpreted as                                                                                                                                                                                                                                   |
| 15:2  | TBSA     | R/W    | 0h      | Tx Buffers Start Address Start address of Tx Buffers section in Message RAM (32-bit word address, see Message RAM Configuration). Note: Be aware that the sum of the MCAN_TXBC[29-24] TFQS and MCAN_TXBC[21-16] NDTB fields may be not greater than 32. There is no check for erroneous configurations. The Tx Buffers section in the Message RAM starts with the dedicated Tx Buffers. Reset Source: hsrst_n |
| 1:0   | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                      |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.61 MCAN\_CORE\_TXFQS Register

## 14.8.5.1.2.61.1 MCAN\_CORE\_TXFQS Register (Offset = C4h) [reset = 0h]

Tx FIFO/Queue full indication and put index, Tx FIFO get index and fill level

Return to Summary Table

## Table 14-18902. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10C4h         |
| MCU_MCAN0       | 04E0 80C4h         |
| MCU_MCAN1       | 04E1 80C4h         |

## Figure 14-9347. MCAN\_CORE\_TXFQS Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| RESERVED | RESERVED | TFQF     |          |          | TFQPI    |          |          |
| NONE     | NONE     | R        |          |          | R        |          |          |
| 0h       | 0h       | 0h       |          |          | 0h       |          |          |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RESERVED | RESERVED | RESERVED |          |          | TFGI     |          |          |
| NONE     | NONE     | NONE     |          |          | R        |          |          |
| 0h       | 0h       | 0h       |          |          | 0h       |          |          |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED | RESERVED |          |          |          | TFFL     |          |          |
| NONE     | NONE     |          |          |          | R        |          |          |
| 0h       | 0h       |          |          |          | 0h       |          |          |

## Table 14-18903. MCAN\_CORE\_TXFQS Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                      |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:22 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                         |
| 21    | TFQF     | R      | 0h      | Tx FIFO/Queue Full Reset Source: hsrst_n 0h Tx FIFO/Queue not full 1h Tx FIFO/Queue full                                                                         |
| 20:16 | TFQPI    | R      | 0h      | Tx FIFO/Queue Put Index Tx FIFO/Queue write index pointer, range 0 to 31. Reset Source: hsrst_n                                                                  |
| 15:13 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                         |
| 12:8  | TFGI     | R      | 0h      | Tx FIFO Get Index Tx FIFO read index pointer, range 0 to 31. Read as zero when Tx Queue operation is configured (MCAN_TXBC[30] TFQM = 1h). Reset Source: hsrst_n |
| 7:6   | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                         |

<!-- image -->

## Table 14-18903. MCAN\_CORE\_TXFQS Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5:0   | TFFL    | R      | 0h      | Tx FIFO Free Level Number of consecutive free Tx FIFO elements starting from the MCAN_TXFQS[12-8] TFGI field, range 0 to 32. Read as zero when Tx Queue operation is configured (MCAN_TXBC[30] TFQM = 1h). Note: In case of mixed configurations where dedicated Tx Buffers are combined with a Tx FIFO or a Tx Queue, the Put and Get Indices indicate the number of the Tx Buffer starting with the first dedicated Tx Buffers. Reset Source: hsrst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.62 MCAN\_CORE\_TXESC Register

## 14.8.5.1.2.62.1 MCAN\_CORE\_TXESC Register (Offset = C8h) [reset = 0h]

Configure data field size for frame transmission

Return to Summary Table

## Table 14-18904. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10C8h         |
| MCU_MCAN0       | 04E0 80C8h         |
| MCU_MCAN1       | 04E1 80C8h         |

## Figure 14-9348. MCAN\_CORE\_TXESC Name Register

| 31            | 30            | 29               | 28            | 27            | 26            | 25            | 24            |
|---------------|---------------|------------------|---------------|---------------|---------------|---------------|---------------|
| RESERVED      | RESERVED      | RESERVED         | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      |
| 22            | 22            | 22               | 22            | 22            | 22            | 22            | 22            |
| 21            | 21            | 21               | 21            | 21            | 21            | 21            | 21            |
| 23 20 15      | 19            | 18 NONE 0h       | 17            | 16            | RESERVED      | 14            | 13            |
| 12            | 12            | 12               | 12            | 12            | 12            | 12            | 12            |
| 11            | 11            | 11               | 11            | 11            | 11            | 11            | 11            |
| 10            | 10            | 10               | 10            | 10            | 10            | 10            | 10            |
| 9 7           | 8             | RESERVED NONE 0h | 6             | 5             | 4             | 3             | 2             |
| 1             | 1             | 1                | 1             | 1             | 1             | 1             | 1             |
| 0             | 0             | 0                | 0             | 0             | 0             | 0             | 0             |
| RESERVED TBDS | RESERVED TBDS | RESERVED TBDS    | RESERVED TBDS | RESERVED TBDS | RESERVED TBDS | RESERVED TBDS | RESERVED TBDS |
| 0h 0h         |               |                  |               |               |               |               |               |

## Table 14-18905. MCAN\_CORE\_TXESC Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:3  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 2:0   | TBDS     | R/W    | 0h      | Tx Buffer Data Field Size Note: In case the data length code DLC of a Tx Buffer element is configured to a value higher than the Tx Buffer data field size MCAN_TXESC[2-0] TBDS, the bytes not defined by the Tx Buffer are transmitted as CCh (padding bytes). Reset Source: hsrst_n 0h 8 byte data field 1h 12 byte data field 2h 16 byte data field 3h 20 byte data field 4h 24 byte data field 5h 32 byte data field 6h 48 byte data field 7h 64 byte data field |

## 14.8.5.1.2.63 MCAN\_CORE\_TXBRP Register

## 14.8.5.1.2.63.1 MCAN\_CORE\_TXBRP Register (Offset = CCh) [reset = 0h]

Tx buffers with pending transmission request

Return to Summary Table

## Table 14-18906. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10CCh         |
| MCU_MCAN0       | 04E0 80CCh         |
| MCU_MCAN1       | 04E1 80CCh         |

## Figure 14-9349. MCAN\_CORE\_TXBRP Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| TRP31 | TRP30 | TRP29 | TRP28 | TRP27 | TRP26 | TRP25 | TRP24 |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| TRP23 | TRP22 | TRP21 | TRP20 | TRP19 | TRP18 | TRP17 | TRP16 |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| TRP15 | TRP14 | TRP13 | TRP12 | TRP11 | TRP10 | TRP9  | TRP8  |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| TRP7  | TRP6  | TRP5  | TRP4  | TRP3  | TRP2  | TRP1  | TRP0  |
| R     | R     | R     | R     | R     | R     | R     | R     |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-18907. MCAN\_CORE\_TXBRP Register Field Descriptions

|   Bit | Field   | Type   | Reset   | Description                                                                                                           |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------|
|    31 | TRP31   | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n 0h No transmission request pending 1h Transmission request pending |
|    30 | TRP30   | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n 0h No transmission request pending 1h Transmission request pending |
|    29 | TRP29   | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n 0h No transmission request pending 1h Transmission request pending |
|    28 | TRP28   | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n 0h No transmission request pending 1h Transmission request pending |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

|   Bit | Field   | Type   | Reset   |                                                                                                                       | Description                                                                                                           |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------|
|    27 | TRP27   | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n                                                                    | Transmission Request Pending Reset Source: hsrst_n                                                                    |
|    26 | TRP26   | R      | 0h      | Transmission Request Pending                                                                                          | Transmission Request Pending                                                                                          |
|    25 | TRP25   | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n                                                                    | Transmission Request Pending Reset Source: hsrst_n                                                                    |
|    24 | TRP24   | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n                                                                    | Transmission Request Pending Reset Source: hsrst_n                                                                    |
|    23 | TRP23   | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n 0h No transmission request pending 1h Transmission request pending | Transmission Request Pending Reset Source: hsrst_n 0h No transmission request pending 1h Transmission request pending |
|    22 | TRP22   | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n                                                                    | Transmission Request Pending Reset Source: hsrst_n                                                                    |
|    21 | TRP21   | R      | 0h      | Transmission Request Pending                                                                                          | Transmission Request Pending                                                                                          |
|    20 | TRP20   | R      | 0h      | Transmission Request Pending                                                                                          | Transmission Request Pending                                                                                          |
|    19 | TRP19   | R      | 0h      | Transmission Request Pending                                                                                          | Transmission Request Pending                                                                                          |
|    18 | TRP18   | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n                                                                    | Transmission Request Pending Reset Source: hsrst_n                                                                    |
|    17 | TRP17   | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n                                                                    | Transmission Request Pending Reset Source: hsrst_n                                                                    |

## Table 14-18907. MCAN\_CORE\_TXBRP Register Field Descriptions (continued)

<!-- image -->

## Table 14-18907. MCAN\_CORE\_TXBRP Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   |                                                                                                                       | Description                                                                                                           |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------|
|    16 | TRP16   | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n                                                                    | Transmission Request Pending Reset Source: hsrst_n                                                                    |
|    15 | TRP15   | R      | 0h      | Transmission Request Pending                                                                                          | Transmission Request Pending                                                                                          |
|    14 | TRP14   | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n                                                                    | Transmission Request Pending Reset Source: hsrst_n                                                                    |
|    13 | TRP13   | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n                                                                    | Transmission Request Pending Reset Source: hsrst_n                                                                    |
|    12 | TRP12   | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n 0h No transmission request pending 1h Transmission request pending | Transmission Request Pending Reset Source: hsrst_n 0h No transmission request pending 1h Transmission request pending |
|    11 | TRP11   | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n                                                                    | Transmission Request Pending Reset Source: hsrst_n                                                                    |
|    10 | TRP10   | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n                                                                    | Transmission Request Pending Reset Source: hsrst_n                                                                    |
|     9 | TRP9    | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n                                                                    | Transmission Request Pending Reset Source: hsrst_n                                                                    |
|     8 | TRP8    | R      | 0h      | Transmission Request Pending                                                                                          | Transmission Request Pending                                                                                          |
|     7 | TRP7    | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n                                                                    | Transmission Request Pending Reset Source: hsrst_n                                                                    |
|     6 | TRP6    | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n                                                                    | Transmission Request Pending Reset Source: hsrst_n                                                                    |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18907. MCAN\_CORE\_TXBRP Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                           |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------|
|     5 | TRP5    | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n 0h No transmission request pending 1h Transmission request pending |
|     4 | TRP4    | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n 0h No transmission request pending 1h Transmission request pending |
|     3 | TRP3    | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n 0h No transmission request pending 1h Transmission request pending |
|     2 | TRP2    | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n 0h No transmission request pending 1h Transmission request pending |
|     1 | TRP1    | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n 0h No transmission request pending 1h Transmission request pending |
|     0 | TRP0    | R      | 0h      | Transmission Request Pending Reset Source: hsrst_n 0h No transmission request pending 1h Transmission request pending |

## 14.8.5.1.2.64 MCAN\_CORE\_TXBAR Register

## 14.8.5.1.2.64.1 MCAN\_CORE\_TXBAR Register (Offset = D0h) [reset = 0h]

Add transmission requests

Return to Summary Table

## Table 14-18908. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10D0h         |
| MCU_MCAN0       | 04E0 80D0h         |
| MCU_MCAN1       | 04E1 80D0h         |

## Figure 14-9350. MCAN\_CORE\_TXBAR Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| AR31   | AR30   | AR29   | AR28   | AR27   | AR26   | AR25   | AR24   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| AR23   | AR22   | AR21   | AR20   | AR19   | AR18   | AR17   | AR16   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| AR15   | AR14   | AR13   | AR12   | AR11   | AR10   | AR9    | AR8    |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| AR7    | AR6    | AR5    | AR4    | AR3    | AR2    | AR1    | AR0    |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-18909. MCAN\_CORE\_TXBAR Register Field Descriptions

|   Bit | Field   | Type   | Reset   | Description                                                                                        |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------|
|    31 | AR31    | R/W1TC | 0h      | Add Request Reset Source: hsrst_n 0h No transmission request added 1h Transmission requested added |
|    30 | AR30    | R/W1TC | 0h      | Add Request Reset Source: hsrst_n 0h No transmission request added 1h Transmission requested added |
|    29 | AR29    | R/W1TC | 0h      | Add Request Reset Source: hsrst_n 0h No transmission request added 1h Transmission requested added |
|    28 | AR28    | R/W1TC | 0h      | Add Request Reset Source: hsrst_n 0h No transmission request added 1h Transmission requested added |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18909. MCAN\_CORE\_TXBAR Register Field Descriptions (continued)

|   Bit | Field   | Type      | Reset                                | Description                                          |
|-------|---------|-----------|--------------------------------------|------------------------------------------------------|
|    27 | AR27    | R/W1TC    | 0h                                   | Add Request Reset Source: hsrst_n 0h No transmission |
|    26 | AR26    | R/W1TC 0h | Add Request                          | Add Request                                          |
|    25 | AR25    | R/W1TC    | 0h Add Request Reset Source: hsrst_n | 0h Add Request Reset Source: hsrst_n                 |
|    24 | AR24    | R/W1TC    | 0h Add Request                       | 0h Add Request                                       |
|    23 | AR23    | R/W1TC 0h | Add Request                          | Add Request                                          |
|    22 | AR22    | R/W1TC 0h | Add Request Reset Source: hsrst_n    | Add Request Reset Source: hsrst_n                    |
|    21 | AR21    | R/W1TC    | 0h Add Request Reset Source: hsrst_n | 0h Add Request Reset Source: hsrst_n                 |
|    20 | AR20    | R/W1TC    | 0h Add Request                       | 0h Add Request                                       |
|    19 | AR19    | R/W1TC 0h | 0h No transmission request added     | Add Request                                          |
|    18 | AR18    | R/W1TC    | 0h Add Request                       | 0h Add Request                                       |
|       |         |           | Reset Source: hsrst_n                | Reset Source: hsrst_n                                |
|    17 | AR17    | R/W1TC    | 0h Add Request Reset Source: hsrst_n | 0h Add Request Reset Source: hsrst_n                 |

<!-- image -->

## Table 14-18909. MCAN\_CORE\_TXBAR Register Field Descriptions (continued)

|   Bit | Field       | Type      | Reset                                          | Description                                          |
|-------|-------------|-----------|------------------------------------------------|------------------------------------------------------|
|    16 | AR16        | R/W1TC    | 0h                                             | Add Request Reset Source: hsrst_n 0h No transmission |
|    15 | AR15        | R/W1TC 0h | Add Request                                    | Add Request                                          |
|    14 | AR14        | R/W1TC    | 0h Add Request Reset Source: hsrst_n           | 0h Add Request Reset Source: hsrst_n                 |
|    13 | AR13        | R/W1TC    | 0h Add Request                                 | 0h Add Request                                       |
|    12 | AR12 R/W1TC | 0h        | Add Request Reset Source: hsrst_n              | Add Request Reset Source: hsrst_n                    |
|    11 | AR11        | R/W1TC 0h | Add Request Reset Source: hsrst_n              | Add Request Reset Source: hsrst_n                    |
|    10 | AR10        | R/W1TC    | 0h Add Request Reset Source: hsrst_n           | 0h Add Request Reset Source: hsrst_n                 |
|     9 | AR9         | R/W1TC    | 1h Transmission requested added 0h Add Request | 1h Transmission requested added 0h Add Request       |
|     8 | AR8         | R/W1TC 0h | Add Request                                    | Add Request                                          |
|     7 | AR7         | R/W1TC    | 0h Add Request                                 | 0h Add Request                                       |
|       |             |           | Reset Source: hsrst_n                          | Reset Source: hsrst_n                                |
|     6 | AR6         | R/W1TC    | 0h Add Request Reset Source: hsrst_n           | 0h Add Request Reset Source: hsrst_n                 |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18909. MCAN\_CORE\_TXBAR Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                        |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------|
|     5 | AR5     | R/W1TC | 0h      | Add Request Reset Source: hsrst_n 0h No transmission request added 1h Transmission requested added |
|     4 | AR4     | R/W1TC | 0h      | Add Request Reset Source: hsrst_n 0h No transmission request added 1h Transmission requested added |
|     3 | AR3     | R/W1TC | 0h      | Add Request Reset Source: hsrst_n 0h No transmission request added 1h Transmission requested added |
|     2 | AR2     | R/W1TC | 0h      | Add Request Reset Source: hsrst_n 0h No transmission request added 1h Transmission requested added |
|     1 | AR1     | R/W1TC | 0h      | Add Request Reset Source: hsrst_n 0h No transmission request added 1h Transmission requested added |
|     0 | AR0     | R/W1TC | 0h      | Add Request Reset Source: hsrst_n 0h No transmission request added 1h Transmission requested added |

## 14.8.5.1.2.65 MCAN\_CORE\_TXBCR Register

## 14.8.5.1.2.65.1 MCAN\_CORE\_TXBCR Register (Offset = D4h) [reset = 0h]

Request cancellation of pending transmissions

Return to Summary Table

Table 14-18910. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10D4h         |
| MCU_MCAN0       | 04E0 80D4h         |
| MCU_MCAN1       | 04E1 80D4h         |

## Figure 14-9351. MCAN\_CORE\_TXBCR Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| CR31   | CR30   | CR29   | CR28   | CR27   | CR26   | CR25   | CR24   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| CR23   | CR22   | CR21   | CR20   | CR19   | CR18   | CR17   | CR16   |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| CR15   | CR14   | CR13   | CR12   | CR11   | CR10   | CR9    | CR8    |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| CR7    | CR6    | CR5    | CR4    | CR3    | CR2    | CR1    | CR0    |
| R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC | R/W1TC |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-18911. MCAN\_CORE\_TXBCR Register Field Descriptions

|   Bit | Field   | Type   | Reset   | Description                                                                                   |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------|
|    31 | CR31    | R/W1TC | 0h      | Cancellation Request Reset Source: hsrst_n 0h No cancellation pending 1h Cancellation pending |
|    30 | CR30    | R/W1TC | 0h      | Cancellation Request Reset Source: hsrst_n 0h No cancellation pending 1h Cancellation pending |
|    29 | CR29    | R/W1TC | 0h      | Cancellation Request Reset Source: hsrst_n 0h No cancellation pending 1h Cancellation pending |
|    28 | CR28    | R/W1TC | 0h      | Cancellation Request Reset Source: hsrst_n 0h No cancellation pending 1h Cancellation pending |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18911. MCAN\_CORE\_TXBCR Register Field Descriptions (continued)

|   Bit | Field   | Type      | Reset                                         | Description                                   |
|-------|---------|-----------|-----------------------------------------------|-----------------------------------------------|
|    27 | CR27    | R/W1TC    | 0h Cancellation Request Reset Source: hsrst_n | 0h Cancellation Request Reset Source: hsrst_n |
|    26 | CR26    | R/W1TC 0h | Cancellation Request                          | Cancellation Request                          |
|    25 | CR25    | R/W1TC    | 0h Cancellation Request                       | 0h Cancellation Request                       |
|    24 | CR24    | R/W1TC    | 0h Cancellation Request                       | 0h Cancellation Request                       |
|    23 | CR23    | R/W1TC    | 0h Cancellation Request Reset Source: hsrst_n | 0h Cancellation Request Reset Source: hsrst_n |
|    22 | CR22    | R/W1TC 0h | Cancellation Request Reset Source: hsrst_n    | Cancellation Request Reset Source: hsrst_n    |
|    21 | CR21    | R/W1TC    | 0h Cancellation Request Reset Source: hsrst_n | 0h Cancellation Request Reset Source: hsrst_n |
|    20 | CR20    | R/W1TC    | 0h Cancellation Request                       | 0h Cancellation Request                       |
|    19 | CR19    | R/W1TC 0h |                                               | Cancellation                                  |
|    18 | CR18    | R/W1TC    | 1h Cancellation pending 0h                    | 1h Cancellation pending 0h                    |
|       |         |           | Cancellation Request Reset Source: hsrst_n    | Cancellation Request Reset Source: hsrst_n    |
|    17 | CR17    | R/W1TC    | 0h Cancellation Request                       | 0h Cancellation Request                       |

<!-- image -->

## Table 14-18911. MCAN\_CORE\_TXBCR Register Field Descriptions (continued)

|   Bit | Field   | Type      | Reset                                                                                         | Description                                                                                   |
|-------|---------|-----------|-----------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
|    16 | CR16    | R/W1TC    | 0h Cancellation Request Reset Source: hsrst_n                                                 | 0h Cancellation Request Reset Source: hsrst_n                                                 |
|    15 | CR15    | R/W1TC 0h | Cancellation Request                                                                          | Cancellation Request                                                                          |
|    14 | CR14    | R/W1TC    | 0h Cancellation Request Reset Source: hsrst_n                                                 | 0h Cancellation Request Reset Source: hsrst_n                                                 |
|    13 | CR13    | R/W1TC    | 0h Cancellation Request Reset Source: hsrst_n                                                 | 0h Cancellation Request Reset Source: hsrst_n                                                 |
|    12 | CR12    | R/W1TC 0h | Cancellation Request Reset Source: hsrst_n 0h No cancellation pending 1h Cancellation pending | Cancellation Request Reset Source: hsrst_n 0h No cancellation pending 1h Cancellation pending |
|    11 | CR11    | R/W1TC 0h | Cancellation Request                                                                          | Cancellation Request                                                                          |
|    10 | CR10    | R/W1TC    | 0h Cancellation Request                                                                       | 0h Cancellation Request                                                                       |
|     9 | CR9     | R/W1TC 0h | Cancellation Request                                                                          | Cancellation Request                                                                          |
|     8 | CR8     | R/W1TC 0h | Cancellation Request                                                                          | Cancellation Request                                                                          |
|     7 | CR7     | R/W1TC 0h | Cancellation Request                                                                          | Cancellation Request                                                                          |
|     6 | CR6     | R/W1TC    | 0h Cancellation Request                                                                       | 0h Cancellation Request                                                                       |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18911. MCAN\_CORE\_TXBCR Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                   |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------|
|     5 | CR5     | R/W1TC | 0h      | Cancellation Request Reset Source: hsrst_n 0h No cancellation pending 1h Cancellation pending |
|     4 | CR4     | R/W1TC | 0h      | Cancellation Request Reset Source: hsrst_n 0h No cancellation pending 1h Cancellation pending |
|     3 | CR3     | R/W1TC | 0h      | Cancellation Request Reset Source: hsrst_n 0h No cancellation pending 1h Cancellation pending |
|     2 | CR2     | R/W1TC | 0h      | Cancellation Request Reset Source: hsrst_n 0h No cancellation pending 1h Cancellation pending |
|     1 | CR1     | R/W1TC | 0h      | Cancellation Request Reset Source: hsrst_n 0h No cancellation pending 1h Cancellation pending |
|     0 | CR0     | R/W1TC | 0h      | Cancellation Request Reset Source: hsrst_n 0h No cancellation pending 1h Cancellation pending |

## 14.8.5.1.2.66 MCAN\_CORE\_TXBTO Register

## 14.8.5.1.2.66.1 MCAN\_CORE\_TXBTO Register (Offset = D8h) [reset = 0h]

Signals successful transmissions, set when corresponding TXBRP flag is cleared

Return to Summary Table

## Table 14-18912. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10D8h         |
| MCU_MCAN0       | 04E0 80D8h         |
| MCU_MCAN1       | 04E1 80D8h         |

## Figure 14-9352. MCAN\_CORE\_TXBTO Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| TO31 | TO30 | TO29 | TO28 | TO27 | TO26 | TO25 | TO24 |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| TO23 | TO22 | TO21 | TO20 | TO19 | TO18 | TO17 | TO16 |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| TO15 | TO14 | TO13 | TO12 | TO11 | TO10 | TO9  | TO8  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| TO7  | TO6  | TO5  | TO4  | TO3  | TO2  | TO1  | TO0  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-18913. MCAN\_CORE\_TXBTO Register Field Descriptions

|   Bit | Field   | Type   | Reset   | Description                                                                                      |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------|
|    31 | TO31    | R      | 0h      | Transmission Occurred Reset Source: hsrst_n 0h No transmission occurred 1h Transmission occurred |
|    30 | TO30    | R      | 0h      | Transmission Occurred Reset Source: hsrst_n 0h No transmission occurred 1h Transmission occurred |
|    29 | TO29    | R      | 0h      | Transmission Occurred Reset Source: hsrst_n 0h No transmission occurred 1h Transmission occurred |
|    28 | TO28    | R      | 0h      | Transmission Occurred Reset Source: hsrst_n 0h No transmission occurred 1h Transmission occurred |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

|   Bit | Field   | Type   | Reset                                          | Description                                                                                      |
|-------|---------|--------|------------------------------------------------|--------------------------------------------------------------------------------------------------|
|    27 | TO27    | R      | 0h                                             | Transmission Occurred Reset Source: hsrst_n 0h No transmission occurred 1h Transmission occurred |
|    26 | TO26    | R      | 0h Transmission Occurred                       | 0h Transmission Occurred                                                                         |
|    25 | TO25    | R      | 0h Transmission Occurred                       | 0h Transmission Occurred                                                                         |
|    24 | TO24    | R      | 0h Transmission Occurred Reset Source: hsrst_n | 0h Transmission Occurred Reset Source: hsrst_n                                                   |
|    23 | TO23    | R      | 0h Transmission Occurred Reset Source: hsrst_n | 0h Transmission Occurred Reset Source: hsrst_n                                                   |
|    22 | TO22    | R      | 0h Transmission Occurred Reset Source: hsrst_n | 0h Transmission Occurred Reset Source: hsrst_n                                                   |
|    21 | TO21    | R      | 0h Transmission Occurred                       | 0h Transmission Occurred                                                                         |
|    20 | TO20    | R      | 0h Transmission Occurred                       | 0h Transmission Occurred                                                                         |
|    19 | TO19    | R      | 0h Transmission Occurred                       | 0h Transmission Occurred                                                                         |
|    18 | TO18    | R      | 0h Transmission Occurred                       | 0h Transmission Occurred                                                                         |
|    17 | TO17    | R      | 0h Transmission Occurred                       | 0h Transmission Occurred                                                                         |

## Table 14-18913. MCAN\_CORE\_TXBTO Register Field Descriptions (continued)

<!-- image -->

## Table 14-18913. MCAN\_CORE\_TXBTO Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset                                          | Description                                                                                      |
|-------|---------|--------|------------------------------------------------|--------------------------------------------------------------------------------------------------|
|    16 | TO16    | R      | 0h                                             | Transmission Occurred Reset Source: hsrst_n 0h No transmission occurred 1h Transmission occurred |
|    15 | TO15    | R      | 0h Transmission Occurred                       | 0h Transmission Occurred                                                                         |
|    14 | TO14    | R      | 0h Transmission Occurred Reset Source: hsrst_n | 0h Transmission Occurred Reset Source: hsrst_n                                                   |
|    13 | TO13    | R      | 0h Transmission Occurred Reset Source: hsrst_n | 0h Transmission Occurred Reset Source: hsrst_n                                                   |
|    12 | TO12    | R 0h   | Transmission Occurred Reset Source: hsrst_n    | Transmission Occurred Reset Source: hsrst_n                                                      |
|    11 | TO11    | R 0h   | Transmission Occurred Reset Source: hsrst_n    | Transmission Occurred Reset Source: hsrst_n                                                      |
|    10 | TO10    | R      | 0h Transmission Occurred                       | 0h Transmission Occurred                                                                         |
|     9 | TO9     | R      | 0h Transmission Occurred Reset Source: hsrst_n | 0h Transmission Occurred Reset Source: hsrst_n                                                   |
|     8 | TO8     | R      | 0h Transmission Occurred                       | 0h Transmission Occurred                                                                         |
|     7 | TO7     | R      | 0h Transmission Occurred Reset Source: hsrst_n | 0h Transmission Occurred Reset Source: hsrst_n                                                   |
|     6 | TO6     | R      | 0h Transmission Occurred Reset Source: hsrst_n | 0h Transmission Occurred Reset Source: hsrst_n                                                   |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18913. MCAN\_CORE\_TXBTO Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                      |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------|
|     5 | TO5     | R      | 0h      | Transmission Occurred Reset Source: hsrst_n 0h No transmission occurred 1h Transmission occurred |
|     4 | TO4     | R      | 0h      | Transmission Occurred Reset Source: hsrst_n 0h No transmission occurred 1h Transmission occurred |
|     3 | TO3     | R      | 0h      | Transmission Occurred Reset Source: hsrst_n 0h No transmission occurred 1h Transmission occurred |
|     2 | TO2     | R      | 0h      | Transmission Occurred Reset Source: hsrst_n 0h No transmission occurred 1h Transmission occurred |
|     1 | TO1     | R      | 0h      | Transmission Occurred Reset Source: hsrst_n 0h No transmission occurred 1h Transmission occurred |
|     0 | TO0     | R      | 0h      | Transmission Occurred Reset Source: hsrst_n 0h No transmission occurred 1h Transmission occurred |

## 14.8.5.1.2.67 MCAN\_CORE\_TXBCF Register

## 14.8.5.1.2.67.1 MCAN\_CORE\_TXBCF Register (Offset = DCh) [reset = 0h]

Signals successful transmit cancellation, set when corresponding TXBRP flag is cleared after cancellation request

Return to Summary Table

Table 14-18914. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10DCh         |
| MCU_MCAN0       | 04E0 80DCh         |
| MCU_MCAN1       | 04E1 80DCh         |

## Figure 14-9353. MCAN\_CORE\_TXBCF Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| CF31 | CF30 | CF29 | CF28 | CF27 | CF26 | CF25 | CF24 |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| CF23 | CF22 | CF21 | CF20 | CF19 | CF18 | CF17 | CF16 |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| CF15 | CF14 | CF13 | CF12 | CF11 | CF10 | CF9  | CF8  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| CF7  | CF6  | CF5  | CF4  | CF3  | CF2  | CF1  | CF0  |
| R    | R    | R    | R    | R    | R    | R    | R    |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-18915. MCAN\_CORE\_TXBCF Register Field Descriptions

|   Bit | Field   | Type   | Reset   | Description                                                                                                             |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------|
|    31 | CF31    | R      | 0h      | Cancellation Finished Reset Source: hsrst_n 0h No transmit buffer cancellation 1h Transmit buffer cancellation finished |
|    30 | CF30    | R      | 0h      | Cancellation Finished Reset Source: hsrst_n 0h No transmit buffer cancellation 1h Transmit buffer cancellation finished |
|    29 | CF29    | R      | 0h      | Cancellation Finished Reset Source: hsrst_n 0h No transmit buffer cancellation 1h Transmit buffer cancellation finished |
|    28 | CF28    | R      | 0h      | Cancellation Finished Reset Source: hsrst_n 0h No transmit buffer cancellation 1h Transmit buffer cancellation finished |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

|   Bit | Field   | Type   | Reset                                                                             | Description                                                                                                             |
|-------|---------|--------|-----------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|
|    27 | CF27    | R      | 0h                                                                                | Cancellation Finished Reset Source: hsrst_n 0h No transmit buffer cancellation 1h Transmit buffer cancellation finished |
|    26 | CF26    | R      | 0h Cancellation Finished Reset Source: hsrst_n                                    | 0h Cancellation Finished Reset Source: hsrst_n                                                                          |
|    25 | CF25    | R      | 0h Cancellation Finished Reset Source: hsrst_n 0h No transmit buffer cancellation | 0h Cancellation Finished Reset Source: hsrst_n 0h No transmit buffer cancellation                                       |
|    24 | CF24    | R      | 0h Cancellation Finished Reset Source: hsrst_n                                    | 0h Cancellation Finished Reset Source: hsrst_n                                                                          |
|    23 | CF23    | R      | 0h Cancellation Finished Reset Source: hsrst_n                                    | 0h Cancellation Finished Reset Source: hsrst_n                                                                          |
|    22 | CF22    | R      | 0h Cancellation Finished Reset Source: hsrst_n                                    | 0h Cancellation Finished Reset Source: hsrst_n                                                                          |
|    21 | CF21    | R      | 0h Cancellation Finished                                                          | 0h Cancellation Finished                                                                                                |
|    20 | CF20    | R      | 0h Cancellation Finished Reset Source: hsrst_n                                    | 0h Cancellation Finished Reset Source: hsrst_n                                                                          |
|    19 | CF19    | R      | 0h Cancellation Finished Reset Source: hsrst_n                                    | 0h Cancellation Finished Reset Source: hsrst_n                                                                          |
|    18 | CF18    | R      | 0h Cancellation Finished Reset Source: hsrst_n                                    | 0h Cancellation Finished Reset Source: hsrst_n                                                                          |
|    17 | CF17    | R      | 0h Cancellation Finished Reset Source: hsrst_n                                    | 0h Cancellation Finished Reset Source: hsrst_n                                                                          |

## Table 14-18915. MCAN\_CORE\_TXBCF Register Field Descriptions (continued)

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18915. MCAN\_CORE\_TXBCF Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset                                                                             | Description                                                                                                             |
|-------|---------|--------|-----------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|
|    16 | CF16    | R      | 0h                                                                                | Cancellation Finished Reset Source: hsrst_n 0h No transmit buffer cancellation 1h Transmit buffer cancellation finished |
|    15 | CF15    | R      | 0h Cancellation Finished Reset Source: hsrst_n                                    | 0h Cancellation Finished Reset Source: hsrst_n                                                                          |
|    14 | CF14    | R      | 0h Cancellation Finished Reset Source: hsrst_n 0h No transmit buffer cancellation | 0h Cancellation Finished Reset Source: hsrst_n 0h No transmit buffer cancellation                                       |
|    13 | CF13    | R      | 0h Cancellation Finished Reset Source: hsrst_n                                    | 0h Cancellation Finished Reset Source: hsrst_n                                                                          |
|    12 | CF12    | R 0h   | Cancellation Finished Reset Source: hsrst_n                                       | Cancellation Finished Reset Source: hsrst_n                                                                             |
|    11 | CF11    | R      | 0h Cancellation Finished Reset Source: hsrst_n                                    | 0h Cancellation Finished Reset Source: hsrst_n                                                                          |
|    10 | CF10    | R      | 0h Cancellation Finished                                                          | 0h Cancellation Finished                                                                                                |
|     9 | CF9     | R      | 0h Cancellation Finished Reset Source: hsrst_n                                    | 0h Cancellation Finished Reset Source: hsrst_n                                                                          |
|     8 | CF8     | R      | 0h Cancellation Finished                                                          | 0h Cancellation Finished                                                                                                |
|     7 | CF7     | R      | 0h Cancellation Finished Reset Source: hsrst_n 0h No transmit buffer cancellation | 0h Cancellation Finished Reset Source: hsrst_n 0h No transmit buffer cancellation                                       |
|     6 | CF6     | R      | 0h Cancellation Finished Reset Source: hsrst_n                                    | 0h Cancellation Finished Reset Source: hsrst_n                                                                          |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18915. MCAN\_CORE\_TXBCF Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                             |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------|
|     5 | CF5     | R      | 0h      | Cancellation Finished Reset Source: hsrst_n 0h No transmit buffer cancellation 1h Transmit buffer cancellation finished |
|     4 | CF4     | R      | 0h      | Cancellation Finished Reset Source: hsrst_n 0h No transmit buffer cancellation 1h Transmit buffer cancellation finished |
|     3 | CF3     | R      | 0h      | Cancellation Finished Reset Source: hsrst_n 0h No transmit buffer cancellation 1h Transmit buffer cancellation finished |
|     2 | CF2     | R      | 0h      | Cancellation Finished Reset Source: hsrst_n 0h No transmit buffer cancellation 1h Transmit buffer cancellation finished |
|     1 | CF1     | R      | 0h      | Cancellation Finished Reset Source: hsrst_n 0h No transmit buffer cancellation 1h Transmit buffer cancellation finished |
|     0 | CF0     | R      | 0h      | Cancellation Finished Reset Source: hsrst_n 0h No transmit buffer cancellation 1h Transmit buffer cancellation finished |

## 14.8.5.1.2.68 MCAN\_CORE\_TXBTIE Register

## 14.8.5.1.2.68.1 MCAN\_CORE\_TXBTIE Register (Offset = E0h) [reset = 0h]

Enable transmit interrupts for selected Tx buffers

Return to Summary Table

Table 14-18916. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10E0h         |
| MCU_MCAN0       | 04E0 80E0h         |
| MCU_MCAN1       | 04E1 80E0h         |

## Figure 14-9354. MCAN\_CORE\_TXBTIE Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| TIE31 | TIE30 | TIE29 | TIE28 | TIE27 | TIE26 | TIE25 | TIE24 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| TIE23 | TIE22 | TIE21 | TIE20 | TIE19 | TIE18 | TIE17 | TIE16 |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| TIE15 | TIE14 | TIE13 | TIE12 | TIE11 | TIE10 | TIE9  | TIE8  |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| TIE7  | TIE6  | TIE5  | TIE4  | TIE3  | TIE2  | TIE1  | TIE0  |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-18917. MCAN\_CORE\_TXBTIE Register Field Descriptions

|   Bit | Field   | Type   | Reset   | Description                                                                                                             |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------|
|    31 | TIE31   | R/W    | 0h      | Transmission Interrupt Enable Reset Source: hsrst_n 0h Transmission interrupt disabled 1h Transmission interrupt enable |
|    30 | TIE30   | R/W    | 0h      | Transmission Interrupt Enable Reset Source: hsrst_n 0h Transmission interrupt disabled 1h Transmission interrupt enable |
|    29 | TIE29   | R/W    | 0h      | Transmission Interrupt Enable Reset Source: hsrst_n 0h Transmission interrupt disabled 1h Transmission interrupt enable |
|    28 | TIE28   | R/W    | 0h      | Transmission Interrupt Enable Reset Source: hsrst_n 0h Transmission interrupt disabled 1h Transmission interrupt enable |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18917. MCAN\_CORE\_TXBTIE Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                   | Description                                                   |
|-------|---------|--------|---------|-------------------------------|---------------------------------------------------------------|
|    27 | TIE27   | R/W    | 0h      | Transmission Interrupt Enable | Transmission Interrupt Enable                                 |
|    27 | TIE27   | R/W    | 0h      | Reset 0h                      | Source: hsrst_n Transmission interrupt                        |
|    27 | TIE27   | R/W    | 0h      | disabled                      | disabled                                                      |
|    27 | TIE27   | R/W    | 0h      |                               | Transmission interrupt enable                                 |
|    27 | TIE27   | R/W    | 0h      | 1h                            | 1h                                                            |
|    27 | TIE27   | R/W    | 0h      | 0h                            | Transmission interrupt disabled Transmission interrupt enable |
|    27 | TIE27   | R/W    | 0h      | 1h                            |                                                               |
|    25 | TIE25   | R/W    | 0h      | Transmission Interrupt Enable | Transmission Interrupt Enable                                 |
|    25 | TIE25   | R/W    | 0h      | Reset Source: hsrst_n         | Reset Source: hsrst_n                                         |
|    25 | TIE25   | R/W    | 0h      | 0h                            | Transmission interrupt disabled interrupt enable              |
|    25 | TIE25   | R/W    | 0h      | 1h                            | Transmission                                                  |
|    25 | TIE25   | R/W    | 0h      | 0h                            | Transmission                                                  |
|    25 | TIE25   | R/W    | 0h      | 1h                            | interrupt disabled Transmission interrupt enable              |
|    23 | TIE23   | R/W    | 0h      | Transmission Interrupt Enable | Transmission Interrupt Enable                                 |
|    23 | TIE23   | R/W    | 0h      | Reset Source: hsrst_n         | Reset Source: hsrst_n                                         |
|    23 | TIE23   | R/W    | 0h      |                               | Transmission disabled                                         |
|    23 | TIE23   | R/W    | 0h      | 0h                            | interrupt Transmission enable                                 |
|    22 | TIE22   | R/W    | 0h      | 1h Transmission Interrupt     | interrupt Enable                                              |
|    23 | TIE23   | R/W    | 0h      | Reset Source:                 | hsrst_n                                                       |
|    23 | TIE23   | R/W    | 0h      | 0h Transmission               | Transmission interrupt disabled interrupt enable              |
|    21 | TIE21   | R/W    | 0h      | Transmission Interrupt Enable | Transmission Interrupt Enable                                 |
|    21 | TIE21   | R/W    | 0h      | 1h                            |                                                               |
|    21 | TIE21   | R/W    |         | Reset                         | Source: hsrst_n Transmission interrupt                        |
|    21 | TIE21   | R/W    |         | 0h                            | disabled Transmission interrupt enable                        |
|    20 | TIE20   | R/W    | 0h      | 1h Reset                      | Transmission Interrupt Enable Source: hsrst_n                 |
|    21 | TIE21   | R/W    |         | 0h 1h                         | Transmission interrupt disabled                               |
|    21 | TIE21   | R/W    |         |                               | Transmission interrupt enable                                 |
|    21 | TIE21   | R/W    |         |                               | Interrupt Enable                                              |
|    21 | TIE21   | R/W    |         |                               | hsrst_n                                                       |
|    19 | TIE19   | R/W    | 0h      | Transmission                  | Transmission                                                  |
|    19 | TIE19   | R/W    | 0h      | Reset                         | Source:                                                       |
|    19 | TIE19   | R/W    | 0h      | 0h                            | Transmission interrupt                                        |
|    19 | TIE19   | R/W    | 0h      | 1h                            | disabled Transmission interrupt enable                        |
|    18 | TIE18   | R/W    | 0h      | Reset                         | Transmission Interrupt Enable Source: hsrst_n                 |
|    19 | TIE19   | R/W    | 0h      | 0h                            | Transmission interrupt disabled Transmission interrupt enable |
|    19 | TIE19   | R/W    | 0h      | 1h                            |                                                               |
|    19 | TIE19   | R/W    | 0h      |                               | Transmission Interrupt Enable                                 |
|    19 | TIE19   | R/W    | 0h      | Reset                         | Source: hsrst_n Transmission interrupt disabled               |
|    19 | TIE19   | R/W    | 0h      | 0h                            |                                                               |
|    19 | TIE19   | R/W    | 0h      |                               | enable                                                        |
|    19 | TIE19   | R/W    | 0h      | 1h                            | Transmission interrupt                                        |
|    19 | TIE19   | R/W    | 0h      |                               |                                                               |
|    19 | TIE19   | R/W    | 0h      |                               |                                                               |
|    19 | TIE19   | R/W    | 0h      |                               |                                                               |
|    19 | TIE19   | R/W    | 0h      |                               |                                                               |
|    19 | TIE19   | R/W    | 0h      |                               |                                                               |
|    19 | TIE19   | R/W    | 0h      |                               |                                                               |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18917. MCAN\_CORE\_TXBTIE Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                   | Description                                                          |
|-------|---------|--------|---------|-------------------------------|----------------------------------------------------------------------|
|    16 | TIE16   | R/W    | 0h      | Transmission Interrupt Enable | Transmission Interrupt Enable                                        |
|    16 | TIE16   | R/W    | 0h      | Reset 0h                      | Source: hsrst_n Transmission                                         |
|    16 | TIE16   | R/W    | 0h      |                               | interrupt Transmission interrupt                                     |
|    16 | TIE16   | R/W    | 0h      |                               | disabled enable                                                      |
|    16 | TIE16   | R/W    | 0h      | 1h                            |                                                                      |
|    15 | TIE15   | R/W    | 0h      | Transmission Reset Source:    | Interrupt Enable hsrst_n Transmission interrupt disabled             |
|    16 | TIE16   | R/W    | 0h      | 0h                            | Transmission interrupt enable                                        |
|    16 | TIE16   | R/W    | 0h      | 1h                            |                                                                      |
|    14 | TIE14   | R/W    | 0h      | Transmission Interrupt Enable | Transmission Interrupt Enable                                        |
|    14 | TIE14   | R/W    | 0h      | Reset                         | Source: hsrst_n                                                      |
|    14 | TIE14   | R/W    | 0h      | 0h 1h                         | disabled enable                                                      |
|    13 | TIE13   | R/W    | 0h      | Transmission                  | Transmission interrupt Transmission interrupt Interrupt Enable       |
|    14 | TIE14   | R/W    | 0h      | Reset 0h                      | Source: hsrst_n                                                      |
|    14 | TIE14   | R/W    | 0h      |                               | Transmission interrupt disabled Transmission interrupt enable        |
|    14 | TIE14   | R/W    |         | 1h                            |                                                                      |
|    14 | TIE14   | R/W    | 0h      |                               |                                                                      |
|    12 | TIE12   | R/W    | 0h      | Transmission Reset            | Interrupt Enable Source: hsrst_n                                     |
|    14 | TIE14   | R/W    | 0h      | 0h                            | Transmission interrupt disabled Transmission interrupt               |
|    14 | TIE14   | R/W    | 0h      | 1h                            | enable                                                               |
|    11 | TIE11   | R/W    | 0h      |                               | Transmission Interrupt Enable Source: hsrst_n                        |
|    14 | TIE14   | R/W    | 0h      | Reset                         | Transmission                                                         |
|    14 | TIE14   | R/W    | 0h      | 0h                            | interrupt disabled                                                   |
|    14 | TIE14   | R/W    |         | 1h                            | Transmission interrupt enable                                        |
|    10 | TIE10   | R/W    | 0h      | Transmission Interrupt Enable | Transmission Interrupt Enable                                        |
|       |         |        |         |                               | Source: hsrst_n                                                      |
|       |         |        |         |                               | Transmission interrupt                                               |
|       |         |        |         | Reset                         |                                                                      |
|       |         |        |         | 0h                            |                                                                      |
|     9 | TIE9    | R/W    | 0h      | 1h                            | disabled Transmission interrupt enable Transmission Interrupt Enable |
|       |         |        |         | 0h 1h                         | Transmission interrupt Transmission interrupt                        |
|       |         |        |         |                               | disabled enable                                                      |
|     8 | TIE8    | R/W    | 0h      | Transmission                  | Interrupt Enable                                                     |
|       |         |        |         |                               | Source: hsrst_n                                                      |
|       |         |        |         | Reset                         |                                                                      |
|       |         |        |         |                               | interrupt                                                            |
|       |         |        |         | 0h                            |                                                                      |
|       |         |        |         |                               | disabled enable                                                      |
|       |         |        |         | 1h                            | interrupt                                                            |
|     7 | TIE7    | R/W    | 0h      | Transmission                  | Transmission Transmission                                            |
|       |         |        |         | Reset                         |                                                                      |
|       |         |        |         | 0h                            | Interrupt Enable                                                     |
|       |         |        |         |                               | Source: hsrst_n                                                      |
|       |         |        |         |                               | Transmission interrupt                                               |
|       |         |        |         |                               | Transmission interrupt                                               |
|       |         |        |         | 1h                            |                                                                      |
|       |         |        |         |                               | disabled                                                             |
|     6 | TIE6    | R/W    | 0h      |                               | enable Transmission Interrupt Enable                                 |
|       |         |        |         |                               | Source: hsrst_n                                                      |
|       |         |        |         |                               | Transmission interrupt disabled enable                               |
|       |         |        |         |                               | Transmission interrupt                                               |
|       |         |        |         | Reset                         |                                                                      |
|       |         |        |         | 0h                            |                                                                      |
|       |         |        |         | 1h                            |                                                                      |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18917. MCAN\_CORE\_TXBTIE Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                             |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------|
|     5 | TIE5    | R/W    | 0h      | Transmission Interrupt Enable Reset Source: hsrst_n 0h Transmission interrupt disabled 1h Transmission interrupt enable |
|     4 | TIE4    | R/W    | 0h      | Transmission Interrupt Enable Reset Source: hsrst_n 0h Transmission interrupt disabled 1h Transmission interrupt enable |
|     3 | TIE3    | R/W    | 0h      | Transmission Interrupt Enable Reset Source: hsrst_n 0h Transmission interrupt disabled 1h Transmission interrupt enable |
|     2 | TIE2    | R/W    | 0h      | Transmission Interrupt Enable Reset Source: hsrst_n 0h Transmission interrupt disabled 1h Transmission interrupt enable |
|     1 | TIE1    | R/W    | 0h      | Transmission Interrupt Enable Reset Source: hsrst_n 0h Transmission interrupt disabled 1h Transmission interrupt enable |
|     0 | TIE0    | R/W    | 0h      | Transmission Interrupt Enable Reset Source: hsrst_n 0h Transmission interrupt disabled 1h Transmission interrupt enable |

## 14.8.5.1.2.69 MCAN\_CORE\_TXBCIE Register

## 14.8.5.1.2.69.1 MCAN\_CORE\_TXBCIE Register (Offset = E4h) [reset = 0h]

Enable cancellation finished interrupts for selected Tx buffers

Return to Summary Table

Table 14-18918. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10E4h         |
| MCU_MCAN0       | 04E0 80E4h         |
| MCU_MCAN1       | 04E1 80E4h         |

## Figure 14-9355. MCAN\_CORE\_TXBCIE Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| CFIE31 | CFIE30 | CFIE29 | CFIE28 | CFIE27 | CFIE26 | CFIE25 | CFIE24 |
| R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| CFIE23 | CFIE22 | CFIE21 | CFIE20 | CFIE19 | CFIE18 | CFIE17 | CFIE16 |
| R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| CFIE15 | CFIE14 | CFIE13 | CFIE12 | CFIE11 | CFIE10 | CFIE9  | CFIE8  |
| R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| CFIE7  | CFIE6  | CFIE5  | CFIE4  | CFIE3  | CFIE2  | CFIE1  | CFIE0  |
| R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-18919. MCAN\_CORE\_TXBCIE Register Field Descriptions

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                         |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------|
|    31 | CFIE31  | R/W    | 0h      | Cancellation Finished Interrupt Enable Reset Source: hsrst_n 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled |
|    30 | CFIE30  | R/W    | 0h      | Cancellation Finished Interrupt Enable Reset Source: hsrst_n 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled |
|    29 | CFIE29  | R/W    | 0h      | Cancellation Finished Interrupt Enable Reset Source: hsrst_n 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled |
|    28 | CFIE28  | R/W    | 0h      | Cancellation Finished Interrupt Enable Reset Source: hsrst_n 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled |

<!-- image -->

[www.ti.com www.ti.com](https://www.ti.com/)

<!-- image -->

## Table 14-18919. MCAN\_CORE\_TXBCIE Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                            | Description                                                                            | Description                                                                            | Description                                                                            | Description                                                                            |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|
|    27 | CFIE27  | R/W    | 0h      | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 |
|       |         |        |         | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  |
|       |         |        |         | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled |
|    26 | CFIE26  | R/W    | 0h      | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 |
|       |         |        |         | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  |
|       |         |        |         | 0h Cancellation finished interrupt disabled Cancellation finished interrupt enabled    | 0h Cancellation finished interrupt disabled Cancellation finished interrupt enabled    | 0h Cancellation finished interrupt disabled Cancellation finished interrupt enabled    | 0h Cancellation finished interrupt disabled Cancellation finished interrupt enabled    | 0h Cancellation finished interrupt disabled Cancellation finished interrupt enabled    |
|       |         |        |         | 1h                                                                                     | 1h                                                                                     | 1h                                                                                     | 1h                                                                                     | 1h                                                                                     |
|    25 | CFIE25  | R/W    | 0h      | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 |
|       |         |        |         | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  |
|       |         |        |         | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled |
|       | CFIE24  | R/W    | 0h      | Cancellation Finished Interrupt Enable Reset Source: hsrst_n                           | Cancellation Finished Interrupt Enable Reset Source: hsrst_n                           | Cancellation Finished Interrupt Enable Reset Source: hsrst_n                           | Cancellation Finished Interrupt Enable Reset Source: hsrst_n                           | Cancellation Finished Interrupt Enable Reset Source: hsrst_n                           |
|    24 |         |        |         |                                                                                        |                                                                                        |                                                                                        |                                                                                        |                                                                                        |
|       |         |        |         | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled |
|       |         | R/W    | 0h      |                                                                                        |                                                                                        |                                                                                        |                                                                                        |                                                                                        |
|    23 | CFIE23  |        |         | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 |
|       |         |        |         | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  |
|       |         |        |         | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled |
|       | CFIE22  | R/W    | 0h      | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 |
|    22 |         |        |         |                                                                                        |                                                                                        |                                                                                        |                                                                                        |                                                                                        |
|       |         |        |         | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  |
|       |         |        |         | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            |
|       |         |        |         | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             |
|    21 |         |        | 0h      |                                                                                        |                                                                                        |                                                                                        |                                                                                        |                                                                                        |
|       | CFIE21  | R/W    |         | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 |
|       |         |        |         | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  |
|       |         | R/W    |         | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled |
|    20 | CFIE20  |        | 0h      | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 |
|       |         |        |         | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  |
|       |         |        |         | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            |
|    19 |         |        |         | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             |
|       | CFIE19  |        |         |                                                                                        |                                                                                        |                                                                                        |                                                                                        |                                                                                        |
|       |         | R/W    |         |                                                                                        |                                                                                        |                                                                                        |                                                                                        |                                                                                        |
|       |         |        | 0h      | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 |
|       |         |        |         | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  |
|       |         |        |         | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            |
|       |         |        |         | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             |
|       |         |        |         | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 |
|       | CFIE18  | R/W    | 0h      | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  |
|    18 |         |        |         |                                                                                        |                                                                                        |                                                                                        |                                                                                        |                                                                                        |
|       |         |        |         | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            |
|       |         |        |         | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             |
|       |         |        | 0h      |                                                                                        |                                                                                        |                                                                                        |                                                                                        |                                                                                        |
|       |         |        |         | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 |
|       |         |        |         | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  |
|    17 | CFIE17  |        |         |                                                                                        |                                                                                        |                                                                                        |                                                                                        |                                                                                        |
|       |         | R/W    |         |                                                                                        |                                                                                        |                                                                                        |                                                                                        |                                                                                        |
|       |         |        |         | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            |
|       |         |        |         | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18919. MCAN\_CORE\_TXBCIE Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                            | Description                                                                            | Description                                                                            | Description                                                                            | Description                                                                            |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|
|    16 | CFIE16  | R/W    | 0h      | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 |
|       |         |        |         | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  |
|       |         |        |         | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled |
|    15 | CFIE15  | R/W    | 0h      | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 |
|       |         |        |         | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  |
|       |         |        |         | 0h Cancellation finished interrupt disabled Cancellation finished interrupt enabled    | 0h Cancellation finished interrupt disabled Cancellation finished interrupt enabled    | 0h Cancellation finished interrupt disabled Cancellation finished interrupt enabled    | 0h Cancellation finished interrupt disabled Cancellation finished interrupt enabled    | 0h Cancellation finished interrupt disabled Cancellation finished interrupt enabled    |
|       |         |        |         | 1h                                                                                     | 1h                                                                                     | 1h                                                                                     | 1h                                                                                     | 1h                                                                                     |
|    14 | CFIE14  | R/W    | 0h      | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 |
|       |         |        |         | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  |
|       |         |        |         | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             |
|    13 | CFIE13  | R/W    | 0h      | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  |
|       |         |        |         | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            |
|       |         |        |         | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             |
|       |         |        | 0h      |                                                                                        |                                                                                        |                                                                                        |                                                                                        |                                                                                        |
|    12 | CFIE12  | R/W    |         | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 |
|       |         |        |         | Reset Source: hsrst_n 0h Cancellation finished interrupt disabled                      | Reset Source: hsrst_n 0h Cancellation finished interrupt disabled                      | Reset Source: hsrst_n 0h Cancellation finished interrupt disabled                      | Reset Source: hsrst_n 0h Cancellation finished interrupt disabled                      | Reset Source: hsrst_n 0h Cancellation finished interrupt disabled                      |
|       |         |        |         | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             |
|       |         | R/W    | 0h      | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 |
|    11 | CFIE11  |        |         | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  |
|       |         |        |         | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            |
|       |         |        |         | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             |
|       |         |        | 0h      |                                                                                        |                                                                                        |                                                                                        |                                                                                        |                                                                                        |
|    10 |         |        |         |                                                                                        |                                                                                        |                                                                                        |                                                                                        |                                                                                        |
|       | CFIE10  | R/W    |         | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 |
|       |         |        |         | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  |
|       |         |        |         | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled |
|       | CFIE9   | R/W    |         | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 |
|     9 |         |        | 0h      |                                                                                        |                                                                                        |                                                                                        |                                                                                        |                                                                                        |
|       |         |        |         | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  |
|       |         |        |         | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            |
|       |         |        |         | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             |
|     8 | CFIE8   |        |         | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 |
|       |         | R/W    |         |                                                                                        |                                                                                        |                                                                                        |                                                                                        |                                                                                        |
|       |         |        | 0h      |                                                                                        |                                                                                        |                                                                                        |                                                                                        |                                                                                        |
|       |         |        |         | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  |
|       |         |        |         | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled | 0h Cancellation finished interrupt disabled 1h Cancellation finished interrupt enabled |
|       |         |        |         | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 |
|       |         |        |         | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  |
|       | CFIE7   |        |         |                                                                                        |                                                                                        |                                                                                        |                                                                                        |                                                                                        |
|       |         | R/W    | 0h      |                                                                                        |                                                                                        |                                                                                        |                                                                                        |                                                                                        |
|     7 |         |        |         |                                                                                        |                                                                                        |                                                                                        |                                                                                        |                                                                                        |
|       |         |        |         | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            | 0h Cancellation finished interrupt disabled                                            |
|       |         |        |         | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             |
|       |         |        | 0h      | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 | Cancellation Finished Interrupt Enable                                                 |
|       |         |        |         | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  | Reset Source: hsrst_n                                                                  |
|       |         | R/W    |         |                                                                                        |                                                                                        |                                                                                        |                                                                                        |                                                                                        |
|     6 |         |        |         |                                                                                        |                                                                                        |                                                                                        |                                                                                        |                                                                                        |
|       |         |        |         | Cancellation finished interrupt disabled                                               | Cancellation finished interrupt disabled                                               | Cancellation finished interrupt disabled                                               | Cancellation finished interrupt disabled                                               | Cancellation finished interrupt disabled                                               |
|       |         |        |         | 0h                                                                                     | 0h                                                                                     | 0h                                                                                     | 0h                                                                                     | 0h                                                                                     |
|       |         |        |         | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             | 1h Cancellation finished interrupt enabled                                             |
|       | CFIE6   |        |         |                                                                                        |                                                                                        |                                                                                        |                                                                                        |                                                                                        |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18919. MCAN\_CORE\_TXBCIE Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                            |                                                        |                                        |                                        |                                        |
|-------|---------|--------|---------|----------------------------------------|--------------------------------------------------------|----------------------------------------|----------------------------------------|----------------------------------------|
|     5 | CFIE5   | R/W    | 0h      | Cancellation Finished Interrupt Enable | Cancellation Finished Interrupt Enable                 | Cancellation Finished Interrupt Enable | Cancellation Finished Interrupt Enable | Cancellation Finished Interrupt Enable |
|       |         |        |         | Reset Source: hsrst_n                  | Reset Source: hsrst_n                                  | Reset Source: hsrst_n                  | Reset Source: hsrst_n                  | Reset Source: hsrst_n                  |
|       |         |        |         | 0h                                     | Cancellation finished                                  | interrupt                              | disabled                               | disabled                               |
|       |         |        |         |                                        | Cancellation finished                                  | interrupt                              | enabled                                | enabled                                |
|       |         |        |         | 1h                                     |                                                        |                                        |                                        |                                        |
|     4 |         | R/W    | 0h      | Reset Source:                          | hsrst_n Cancellation finished                          | interrupt                              | disabled                               | disabled                               |
|       |         |        |         | 0h                                     |                                                        |                                        |                                        |                                        |
|       |         |        |         |                                        | finished                                               |                                        |                                        |                                        |
|       |         |        |         | 1h                                     | Cancellation                                           | interrupt                              | enabled                                | enabled                                |
|     3 | CFIE3   | R/W    | 0h      |                                        | Cancellation Finished Interrupt Enable                 | interrupt                              | disabled                               | disabled                               |
|       |         |        |         | 0h                                     | Cancellation finished finished                         |                                        |                                        |                                        |
|       |         |        |         |                                        | Cancellation                                           | interrupt                              |                                        |                                        |
|       |         |        |         | 1h                                     |                                                        |                                        | enabled                                | enabled                                |
|     2 | CFIE2   | R/W    | 0h      | Reset                                  | Cancellation Finished Interrupt Enable Source: hsrst_n |                                        |                                        |                                        |
|       |         |        |         | 0h                                     | Cancellation finished                                  | interrupt                              | disabled                               | disabled                               |
|       |         |        |         | 1h                                     |                                                        |                                        |                                        |                                        |
|       |         |        |         |                                        | finished                                               |                                        |                                        |                                        |
|       |         |        |         |                                        | Cancellation                                           |                                        |                                        |                                        |
|       |         |        |         |                                        |                                                        | interrupt                              | enabled                                | enabled                                |
|     1 |         | R/W    |         |                                        | Cancellation Finished Interrupt Enable                 |                                        |                                        |                                        |
|       | CFIE1   |        | 0h      | Reset                                  | Source: hsrst_n                                        |                                        |                                        |                                        |
|       |         |        |         | 0h                                     | Cancellation                                           |                                        | disabled                               | disabled                               |
|       |         |        |         |                                        | finished                                               |                                        |                                        |                                        |
|       |         |        |         |                                        |                                                        | interrupt                              |                                        |                                        |
|       |         |        |         | 1h                                     |                                                        |                                        |                                        |                                        |
|       |         |        |         | Cancellation                           | finished                                               |                                        | enabled                                | enabled                                |
|       |         | R/W    |         | Reset                                  | Cancellation                                           | interrupt                              |                                        |                                        |
|     0 | CFIE0   |        | 0h      |                                        | Finished Interrupt Enable                              |                                        |                                        |                                        |
|       |         |        |         |                                        | hsrst_n                                                |                                        |                                        |                                        |
|       |         |        |         |                                        | Cancellation                                           |                                        |                                        |                                        |
|       |         |        |         | 0h                                     |                                                        |                                        | disabled                               | disabled                               |
|       |         |        |         |                                        |                                                        | interrupt                              |                                        |                                        |
|       |         |        |         | 1h                                     |                                                        |                                        |                                        |                                        |
|       |         |        |         |                                        | Cancellation                                           |                                        |                                        |                                        |
|       |         |        |         |                                        |                                                        |                                        | enabled                                | enabled                                |
|       |         |        |         |                                        |                                                        | finished                               |                                        |                                        |
|       |         |        |         |                                        |                                                        | interrupt                              |                                        |                                        |
|       |         |        |         |                                        | finished                                               | finished                               | finished                               | finished                               |
|       |         |        |         | Source:                                |                                                        |                                        |                                        |                                        |

## 14.8.5.1.2.70 MCAN\_CORE\_RESERVED1414 Register

## 14.8.5.1.2.70.1 MCAN\_CORE\_RESERVED1414 Register (Offset = E8h) [reset = 0h]

Reserved Field

Return to Summary Table

## Table 14-18920. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10E8h         |
| MCU_MCAN0       | 04E0 80E8h         |
| MCU_MCAN1       | 04E1 80E8h         |

## Figure 14-9356. MCAN\_CORE\_RESERVED1414 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18921. MCAN\_CORE\_RESERVED1414 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:0  | RESERVED | NONE   | 0h      | Reserved      |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.71 MCAN\_CORE\_RESERVED1515 Register

## 14.8.5.1.2.71.1 MCAN\_CORE\_RESERVED1515 Register (Offset = ECh) [reset = 0h]

Reserved Field

Return to Summary Table

## Table 14-18922. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10ECh         |
| MCU_MCAN0       | 04E0 80ECh         |
| MCU_MCAN1       | 04E1 80ECh         |

## Figure 14-9357. MCAN\_CORE\_RESERVED1515 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18923. MCAN\_CORE\_RESERVED1515 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:0  | RESERVED | NONE   | 0h      | Reserved      |

## 14.8.5.1.2.72 MCAN\_CORE\_TXEFC Register

## 14.8.5.1.2.72.1 MCAN\_CORE\_TXEFC Register (Offset = F0h) [reset = 0h]

Tx event FIFO watermark, size and start address

Return to Summary Table

Table 14-18924. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10F0h         |
| MCU_MCAN0       | 04E0 80F0h         |
| MCU_MCAN1       | 04E1 80F0h         |

## Figure 14-9358. MCAN\_CORE\_TXEFC Name Register

| 31       | 30       | 29   | 28   | 27   | 26   | 25       | 24       |
|----------|----------|------|------|------|------|----------|----------|
| RESERVED | RESERVED | EFWM | EFWM | EFWM | EFWM | EFWM     | EFWM     |
| NONE     | NONE     | R/W  | R/W  | R/W  | R/W  | R/W      | R/W      |
| 0h       | 0h       | 0h   | 0h   | 0h   | 0h   | 0h       | 0h       |
| 23       | 22       | 21   | 20   | 19   | 18   | 17       | 16       |
| RESERVED | RESERVED | EFS  | EFS  | EFS  | EFS  | EFS      | EFS      |
| NONE     | NONE     | R/W  | R/W  | R/W  | R/W  | R/W      | R/W      |
| 0h       | 0h       | 0h   | 0h   | 0h   | 0h   | 0h       | 0h       |
| 15       | 14       | 13   | 12   | 11   | 10   | 9        | 8        |
| EFSA     | EFSA     | EFSA | EFSA | EFSA | EFSA | EFSA     | EFSA     |
| R/W      | R/W      | R/W  | R/W  | R/W  | R/W  | R/W      | R/W      |
| 0h       | 0h       | 0h   | 0h   | 0h   | 0h   | 0h       | 0h       |
| 7        | 6        | 5    | 4    | 3    | 2    | 1        | 0        |
| EFSA     | EFSA     | EFSA | EFSA | EFSA | EFSA | RESERVED | RESERVED |
| R/W      | R/W      | R/W  | R/W  | R/W  | R/W  | NONE     | NONE     |
| 0h       | 0h       | 0h   | 0h   | 0h   | 0h   | 0h       | 0h       |

## Table 14-18925. MCAN\_CORE\_TXEFC Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                  |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:30 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                     |
| 29:24 | EFWM     | R/W    | 0h      | Event FIFO Watermark Reset Source: hsrst_n 0h Watermark interrupt disabled 1h-20 Level for Tx Event FIFO watermark interrupt h (MCAN_IR[13] TEFW) >20h Watermark interrupt disabled                                                          |
| 23:22 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                     |
| 21:16 | EFS      | R/W    | 0h      | Event FIFO Size Reset Source: hsrst_n 0h Tx Event FIFO disabled 1h-20 Number of Tx Event FIFO elements h >20h Values greater than 32 are interpreted as 32 The Tx Event FIFO elements are indexed from 0 to MCAN_TXEFC[21-16] EFS field - 1. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18925. MCAN\_CORE\_TXEFC Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                        |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:2  | EFSA     | R/W    | 0h      | Event FIFO Start Address Start address of Tx Event FIFO in Message RAM (32-bit word address, see Message RAM Configuration). Reset Source: hsrst_n |
| 1:0   | RESERVED | NONE   | 0h      | Reserved                                                                                                                                           |

## 14.8.5.1.2.73 MCAN\_CORE\_TXEFS Register

## 14.8.5.1.2.73.1 MCAN\_CORE\_TXEFS Register (Offset = F4h) [reset = 0h]

Tx event FIFO element lost/full indication, put index, get index, and fill level

Return to Summary Table

Table 14-18926. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10F4h         |
| MCU_MCAN0       | 04E0 80F4h         |
| MCU_MCAN1       | 04E1 80F4h         |

## Figure 14-9359. MCAN\_CORE\_TXEFS Name Register

| 31       | 30       | 29       | 28       |   27 | 26   | 25   | 24   |
|----------|----------|----------|----------|------|------|------|------|
|          |          | RESERVED | RESERVED |      |      | TEFL | EFF  |
|          |          | NONE     | NONE     |      |      | R    | R    |
|          |          | 0h       | 0h       |      |      | 0h   | 0h   |
| 23       | 22       | 21       | 20       |   19 | 18   | 17   | 16   |
|          | RESERVED |          |          |      | EFPI |      |      |
|          | NONE     |          |          |      | R    |      |      |
|          | 0h       |          |          |      | 0h   |      |      |
| 15       | 14       | 13       | 12       |   11 | 10   | 9    | 8    |
|          | RESERVED |          |          |      | EFGI |      |      |
|          | NONE     |          |          |      | R    |      |      |
|          | 0h       |          |          |      | 0h   |      |      |
| 7        | 6        | 5        | 4        |    3 | 2    | 1    | 0    |
| RESERVED | RESERVED |          |          |      | EFFL |      |      |
| NONE     | NONE     |          |          |      | R    |      |      |
| 0h       | 0h       |          |          |      | 0h   |      |      |

## Table 14-18927. MCAN\_CORE\_TXEFS Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                               |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:26 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                  |
| 25    | TEFL     | R      | 0h      | This bit is a copy of interrupt flag MCAN_IR[15] TEFL. When the MCAN_IR[15] TEFL flag is reset, this bit is also reset. Reset Source: hsrst_n 0h No Tx Event FIFO element lost 1h Tx Event FIFO element lost, also set after write attempt to Tx Event FIFO of size zero. |
| 24    | EFF      | R      | 0h      | Event FIFO Full Reset Source: hsrst_n 0h Tx Event FIFO not full 1h Tx Event FIFO full                                                                                                                                                                                     |
| 23:21 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                  |
| 20:16 | EFPI     | R      | 0h      | Event FIFO Put Index Tx Event FIFO write index pointer, range 0 to 31. Reset Source: hsrst_n                                                                                                                                                                              |
| 15:13 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                  |

<!-- image -->

<!-- image -->

## Table 14-18927. MCAN\_CORE\_TXEFS Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                            |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------|
| 12:8  | EFGI     | R      | 0h      | Event FIFO Get Index Tx Event FIFO read index pointer, range 0 to 31. Reset Source: hsrst_n            |
| 7:6   | RESERVED | NONE   | 0h      | Reserved                                                                                               |
| 5:0   | EFFL     | R      | 0h      | Event FIFO Fill Level Number of elements stored in Tx Event FIFO, range 0 to 32. Reset Source: hsrst_n |

## 14.8.5.1.2.74 MCAN\_CORE\_TXEFA Register

## 14.8.5.1.2.74.1 MCAN\_CORE\_TXEFA Register (Offset = F8h) [reset = 0h]

Tx event FIFO acknowledge last index of read elements, updates get index and fill level

Return to Summary Table

## Table 14-18928. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10F8h         |
| MCU_MCAN0       | 04E0 80F8h         |
| MCU_MCAN1       | 04E1 80F8h         |

## Figure 14-9360. MCAN\_CORE\_TXEFA Name Register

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
|          | RESERVED |          |          |          | EFAI     |          |          |
|          | NONE     |          |          |          | R/W      |          |          |
|          | 0h       |          |          |          | 0h       |          |          |

## Table 14-18929. MCAN\_CORE\_TXEFA Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                         |
|-------|----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:5  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                            |
| 4:0   | EFAI     | R/W    | 0h      | After the Host CPU has read an element or a sequence of elements from the Tx Event FIFO it has to write the index of the last element read from Tx Event FIFO to the MCAN_TXEFA[4-0] EFAI field. This will set the Tx Event FIFO Get Index MCAN_TXEFS[12-8] EFGI field to the MCAN_TXEFA[4-0] EFAI field + 1 and update the Event FIFO Fill Level MCAN_TXEFS[5-0] EFFL field. Reset Source: hsrst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.75 MCAN\_CORE\_RESERVED1616 Register

## 14.8.5.1.2.75.1 MCAN\_CORE\_RESERVED1616 Register (Offset = FCh) [reset = 0h]

Reserved Field

Return to Summary Table

## Table 14-18930. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2070 10FCh         |
| MCU_MCAN0       | 04E0 80FCh         |
| MCU_MCAN1       | 04E1 80FCh         |

## Figure 14-9361. MCAN\_CORE\_RESERVED1616 Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18931. MCAN\_CORE\_RESERVED1616 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:0  | RESERVED | NONE   | 0h      | Reserved      |

## 14.8.5.1.2.76 MCAN\_CORE\_RESERVUPPER256\_j Register

## 14.8.5.1.2.76.1 MCAN\_CORE\_RESERVUPPER256\_j Register (Offset = 100h) [reset = 0h]

Reserved Field

Return to Summary Table

## Table 14-18932. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| MCAN0           | 2070 1100h + formula |
| MCU_MCAN0       | 04E0 8100h + formula |
| MCU_MCAN1       | 04E1 8100h + formula |

## Figure 14-9362. MCAN\_CORE\_RESERVUPPER256\_j Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18933. MCAN\_CORE\_RESERVUPPER256\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:0  | RESERVED | NONE   | 0h      | Reserved      |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.77 MCAN\_MSGMEM\_RAM\_RAM\_REG\_j Register

## 14.8.5.1.2.77.1 MCAN\_MSGMEM\_RAM\_RAM\_REG\_j Register (Offset = 0h) [reset = 0h]

The RAM memory words provide memory mapped random access data storage.

Return to Summary Table

## Table 14-18934. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| MCAN0           | 2070 8000h + formula |
| MCU_MCAN0       | 04E0 0000h + formula |
| MCU_MCAN1       | 04E1 0000h + formula |

## Figure 14-9363. MCAN\_MSGMEM\_RAM\_RAM\_REG\_j Name Register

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

## Table 14-18935. MCAN\_MSGMEM\_RAM\_RAM\_REG\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                       |
|-------|---------|--------|---------|---------------------------------------------------|
| 31:24 | BYTE3   | R/W    | 0h      | This is the MS byte Reset Source: rst_mod_g_rst_n |
| 23:16 | BYTE2   | R/W    | 0h      | This is the UM byte Reset Source: rst_mod_g_rst_n |
| 15:8  | BYTE1   | R/W    | 0h      | This is the LM byte Reset Source: rst_mod_g_rst_n |
| 7:0   | BYTE0   | R/W    | 0h      | This is the LS byte Reset Source: rst_mod_g_rst_n |

## 14.8.5.1.2.78 ECC\_AGGR\_REV Register

## 14.8.5.1.2.78.1 ECC\_AGGR\_REV Register (Offset = 0h) [reset = 66A03A01h]

Revision parameters

Return to Summary Table

## Table 14-18936. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2401 8000h         |
| MCU_MCAN0       | 0470 1000h         |
| MCU_MCAN1       | 0470 2000h         |

## Figure 14-9364. ECC\_AGGR\_REV Name Register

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

## Table 14-18937. ECC\_AGGR\_REV Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description    |
|-------|-----------|--------|---------|----------------|
| 31:30 | SCHEME    | R      | 1h      | Scheme         |
| 29:28 | BU        | R      | 2h      | Business Unit  |
| 27:16 | MODULE_ID | R      | 6A0h    | Module ID      |
| 15:11 | REVRTL    | R      | 7h      | RTL Version    |
| 10:8  | REVMAJ    | R      | 2h      | Major Version  |
| 7:6   | CUSTOM    | R      | 0h      | Custom Version |
| 5:0   | REVMIN    | R      | 1h      | Minor Version  |

<!-- image -->

<!-- image -->

## 14.8.5.1.2.79 ECC\_AGGR\_VECTOR Register

## 14.8.5.1.2.79.1 ECC\_AGGR\_VECTOR Register (Offset = 8h) [reset = 0h]

ECC Vector Register

Return to Summary Table

## Table 14-18938. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2401 8008h         |
| MCU_MCAN0       | 0470 1008h         |
| MCU_MCAN1       | 0470 2008h         |

## Figure 14-9365. ECC\_AGGR\_VECTOR Name Register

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

## Table 14-18939. ECC\_AGGR\_VECTOR Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                                                                                           |
|-------|------------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------|
| 31:25 | RESERVED         | NONE   | 0h      | Reserved                                                                                                              |
| 24    | RD_SVBUS_DONE    | R/W1TC | 0h      | Read Done Status to indicate if read on the serial ECC interface is complete, write of any value will clear this bit. |
| 23:16 | RD_SVBUS_ADDRESS | R/W    | 0h      | Read Address                                                                                                          |
| 15    | RD_SVBUS         | R/W1TS | 0h      | Read Trigger Write 1h to trigger a read on the serial ECC interface.                                                  |
| 14:11 | RESERVED         | NONE   | 0h      | Reserved                                                                                                              |
| 10:0  | ECC_VECTOR       | R/W    | 0h      | ECC RAM ID Value written to select the corresponding ECC RAM for control or status.                                   |

## 14.8.5.1.2.80 ECC\_AGGR\_STAT Register

## 14.8.5.1.2.80.1 ECC\_AGGR\_STAT Register (Offset = Ch) [reset = 2h]

Misc Status

Return to Summary Table

## Table 14-18940. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2401 800Ch         |
| MCU_MCAN0       | 0470 100Ch         |
| MCU_MCAN1       | 0470 200Ch         |

## Figure 14-9366. ECC\_AGGR\_STAT Name Register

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
|                   |                   | 0h                |                   |                   |                   | 2h                |                   |
| 7                 | 6                 | 5                 | 4                 | 3                 | 2                 | 1                 | 0                 |
| NUM_RAMS          | NUM_RAMS          | NUM_RAMS          | NUM_RAMS          | NUM_RAMS          | NUM_RAMS          | NUM_RAMS          | NUM_RAMS          |
| R                 | R                 | R                 | R                 | R                 | R                 | R                 | R                 |
| 2h                | 2h                | 2h                | 2h                | 2h                | 2h                | 2h                | 2h                |

## Table 14-18941. ECC\_AGGR\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                 |
|-------|----------|--------|---------|-----------------------------------------------------------------------------|
| 31:11 | RESERVED | NONE   | 0h      | Reserved                                                                    |
| 10:0  | NUM_RAMS | R      | 2h      | Number of RAMs Indicates the number of RAMs serviced by the ECC Aggregator. |

<!-- image -->

<!-- image -->

## 14.8.5.1.2.81 ECC\_AGGR\_RESERVED\_SVBUS\_j Register

## 14.8.5.1.2.81.1 ECC\_AGGR\_RESERVED\_SVBUS\_j Register (Offset = 10h) [reset = 0h]

Reference other documents that contain the ECC RAM wrapper and EDC controller serial vbus register sets.

Return to Summary Table

## Table 14-18942. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| MCAN0           | 2401 8010h + formula |
| MCU_MCAN0       | 0470 1010h + formula |
| MCU_MCAN1       | 0470 2010h + formula |

## Figure 14-9367. ECC\_AGGR\_RESERVED\_SVBUS\_j Name Register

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

## Table 14-18943. ECC\_AGGR\_RESERVED\_SVBUS\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description               |
|-------|---------|--------|---------|---------------------------|
| 31:0  | DATA    | R/W    | 0h      | Serial VBUS register data |

## 14.8.5.1.2.82 ECC\_AGGR\_SEC\_EOI\_REG Register

## 14.8.5.1.2.82.1 ECC\_AGGR\_SEC\_EOI\_REG Register (Offset = 3Ch) [reset = 0h]

EOI Register

Return to Summary Table

## Table 14-18944. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2401 803Ch         |
| MCU_MCAN0       | 0470 103Ch         |
| MCU_MCAN1       | 0470 203Ch         |

## Figure 14-9368. ECC\_AGGR\_SEC\_EOI\_REG Name Register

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

## Table 14-18945. ECC\_AGGR\_SEC\_EOI\_REG Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                        |
|-------|----------|--------|---------|----------------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                           |
| 0     | EOI_WR   | R/W1TS | 0h      | Single Error Correction End Of Interrupt (SEC EOI) |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.83 ECC\_AGGR\_SEC\_STATUS\_REG0 Register

## 14.8.5.1.2.83.1 ECC\_AGGR\_SEC\_STATUS\_REG0 Register (Offset = 40h) [reset = 0h]

Interrupt Status Register 0

Return to Summary Table

## Table 14-18946. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2401 8040h         |
| MCU_MCAN0       | 0470 1040h         |
| MCU_MCAN1       | 0470 2040h         |

## Figure 14-9369. ECC\_AGGR\_SEC\_STATUS\_REG0 Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25                   | 24           |
|----------|----------|----------|----------|----------|----------|----------------------|--------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED             | RESERVED     |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                 | NONE         |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                   | 0h           |
| 23       | 22       | 21       | 20       | 19       | 18       | 17                   | 16           |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED             | RESERVED     |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                 | NONE         |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                   | 0h           |
| 15       | 14       | 13       | 12       | 11       | 10       | 9                    | 8            |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED             | RESERVED     |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                 | NONE         |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                   | 0h           |
| 7        | 6        | 5        | 4        | 3        | 2        | 1                    | 0            |
|          |          | RESERVED |          |          |          | CTRL_EDC_VB USS_PEND | MSGMEM_PEN D |
|          |          | NONE     |          |          |          | R/W1TS               | R/W1TS       |
|          |          | 0h       |          |          |          | 0h                   | 0h           |

## Table 14-18947. ECC\_AGGR\_SEC\_STATUS\_REG0 Register Field Descriptions

| Bit   | Field                | Type   | Reset   | Description                                      |
|-------|----------------------|--------|---------|--------------------------------------------------|
| 31:2  | RESERVED             | NONE   | 0h      | Reserved                                         |
| 1     | CTRL_EDC_VBUSS_PEN D | R/W1TS | 0h      | Interrupt Pending Status for CTRL_EDC_VBUSS_PEND |
| 0     | MSGMEM_PEND          | R/W1TS | 0h      | Interrupt Pending Status for MSGMEM_PEND         |

## 14.8.5.1.2.84 ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register

## 14.8.5.1.2.84.1 ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register (Offset = 80h) [reset = 0h]

Interrupt Enable Set Register 0

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2401 8080h         |
| MCU_MCAN0       | 0470 1080h         |
| MCU_MCAN1       | 0470 2080h         |

## Table 14-18948. Instance Table

## Figure 14-9370. ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25                          | 24                 |
|----------|----------|----------|----------|----------|----------|-----------------------------|--------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                    | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                        | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                          | 0h                 |
| 23       | 22       | 21       | 20       | 19       | 18       | 17                          | 16                 |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                    | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                        | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                          | 0h                 |
| 15       | 14       | 13       | 12       | 11       | 10       | 9                           | 8                  |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                    | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                        | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                          | 0h                 |
| 7        | 6        | 5        | 4        | 3        | 2        | 1                           | 0                  |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | CTRL_EDC_VB USS_ENABLE_ SET | MSGMEM_ENA BLE_SET |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TS                      | R/W1TS             |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                          | 0h                 |

## Table 14-18949. ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register Field Descriptions

| Bit   | Field                      | Type   | Reset   | Description                                  |
|-------|----------------------------|--------|---------|----------------------------------------------|
| 31:2  | RESERVED                   | NONE   | 0h      | Reserved                                     |
| 1     | CTRL_EDC_VBUSS_ENA BLE_SET | R/W1TS | 0h      | Interrupt Enable Set for CTRL_EDC_VBUSS_PEND |
| 0     | MSGMEM_ENABLE_SET          | R/W1TS | 0h      | Interrupt Enable Set for MSGMEM_PEND         |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.85 ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register

## 14.8.5.1.2.85.1 ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register (Offset = C0h) [reset = 0h]

Interrupt Enable Clear Register 0

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2401 80C0h         |
| MCU_MCAN0       | 0470 10C0h         |
| MCU_MCAN1       | 0470 20C0h         |

## Table 14-18950. Instance Table

## Figure 14-9371. ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25                          | 24                 |
|----------|----------|----------|----------|----------|----------|-----------------------------|--------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                    | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                        | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                          | 0h                 |
| 23       | 22       | 21       | 20       | 19       | 18       | 17                          | 16                 |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                    | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                        | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                          | 0h                 |
| 15       | 14       | 13       | 12       | 11       | 10       | 9                           | 8                  |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                    | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                        | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                          | 0h                 |
| 7        | 6        | 5        | 4        | 3        | 2        | 1                           | 0                  |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | CTRL_EDC_VB USS_ENABLE_ CLR | MSGMEM_ENA BLE_CLR |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TC                      | R/W1TC             |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                          | 0h                 |

## Table 14-18951. ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register Field Descriptions

| Bit   | Field                      | Type   | Reset   | Description                                    |
|-------|----------------------------|--------|---------|------------------------------------------------|
| 31:2  | RESERVED                   | NONE   | 0h      | Reserved                                       |
| 1     | CTRL_EDC_VBUSS_ENA BLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear for CTRL_EDC_VBUSS_PEND |
| 0     | MSGMEM_ENABLE_CLR          | R/W1TC | 0h      | Interrupt Enable Clear for MSGMEM_PEND         |

## 14.8.5.1.2.86 ECC\_AGGR\_DED\_EOI\_REG Register

## 14.8.5.1.2.86.1 ECC\_AGGR\_DED\_EOI\_REG Register (Offset = 13Ch) [reset = 0h]

EOI Register

Return to Summary Table

## Table 14-18952. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2401 813Ch         |
| MCU_MCAN0       | 0470 113Ch         |
| MCU_MCAN1       | 0470 213Ch         |

## Figure 14-9372. ECC\_AGGR\_DED\_EOI\_REG Name Register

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

## Table 14-18953. ECC\_AGGR\_DED\_EOI\_REG Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                        |
|-------|----------|--------|---------|----------------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                           |
| 0     | EOI_WR   | R/W1TS | 0h      | Double Error Correction End Of Interrupt (DED EOI) |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.87 ECC\_AGGR\_DED\_STATUS\_REG0 Register

## 14.8.5.1.2.87.1 ECC\_AGGR\_DED\_STATUS\_REG0 Register (Offset = 140h) [reset = 0h]

Interrupt Status Register 0

Return to Summary Table

## Table 14-18954. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2401 8140h         |
| MCU_MCAN0       | 0470 1140h         |
| MCU_MCAN1       | 0470 2140h         |

## Figure 14-9373. ECC\_AGGR\_DED\_STATUS\_REG0 Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25                   | 24           |
|----------|----------|----------|----------|----------|----------|----------------------|--------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED             | RESERVED     |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                 | NONE         |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                   | 0h           |
| 23       | 22       | 21       | 20       | 19       | 18       | 17                   | 16           |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED             | RESERVED     |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                 | NONE         |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                   | 0h           |
| 15       | 14       | 13       | 12       | 11       | 10       | 9                    | 8            |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED             | RESERVED     |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                 | NONE         |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                   | 0h           |
| 7        | 6        | 5        | 4        | 3        | 2        | 1                    | 0            |
|          |          | RESERVED |          |          |          | CTRL_EDC_VB USS_PEND | MSGMEM_PEN D |
|          |          | NONE     |          |          |          | R/W1TS               | R/W1TS       |
|          |          | 0h       |          |          |          | 0h                   | 0h           |

## Table 14-18955. ECC\_AGGR\_DED\_STATUS\_REG0 Register Field Descriptions

| Bit   | Field                | Type   | Reset   | Description                                      |
|-------|----------------------|--------|---------|--------------------------------------------------|
| 31:2  | RESERVED             | NONE   | 0h      | Reserved                                         |
| 1     | CTRL_EDC_VBUSS_PEN D | R/W1TS | 0h      | Interrupt Pending Status for CTRL_EDC_VBUSS_PEND |
| 0     | MSGMEM_PEND          | R/W1TS | 0h      | Interrupt Pending Status for MSGMEM_PEND         |

## 14.8.5.1.2.88 ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register

## 14.8.5.1.2.88.1 ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register (Offset = 180h) [reset = 0h]

Interrupt Enable Set Register 0

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2401 8180h         |
| MCU_MCAN0       | 0470 1180h         |
| MCU_MCAN1       | 0470 2180h         |

## Table 14-18956. Instance Table

## Figure 14-9374. ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25                          | 24                 |
|----------|----------|----------|----------|----------|----------|-----------------------------|--------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                    | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                        | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                          | 0h                 |
| 23       | 22       | 21       | 20       | 19       | 18       | 17                          | 16                 |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                    | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                        | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                          | 0h                 |
| 15       | 14       | 13       | 12       | 11       | 10       | 9                           | 8                  |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                    | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                        | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                          | 0h                 |
| 7        | 6        | 5        | 4        | 3        | 2        | 1                           | 0                  |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | CTRL_EDC_VB USS_ENABLE_ SET | MSGMEM_ENA BLE_SET |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TS                      | R/W1TS             |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                          | 0h                 |

## Table 14-18957. ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register Field Descriptions

| Bit   | Field                      | Type   | Reset   | Description                                  |
|-------|----------------------------|--------|---------|----------------------------------------------|
| 31:2  | RESERVED                   | NONE   | 0h      | Reserved                                     |
| 1     | CTRL_EDC_VBUSS_ENA BLE_SET | R/W1TS | 0h      | Interrupt Enable Set for CTRL_EDC_VBUSS_PEND |
| 0     | MSGMEM_ENABLE_SET          | R/W1TS | 0h      | Interrupt Enable Set for MSGMEM_PEND         |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.89 ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register

## 14.8.5.1.2.89.1 ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register (Offset = 1C0h) [reset = 0h]

Interrupt Enable Clear Register 0

Return to Summary Table

## Table 14-18958. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2401 81C0h         |
| MCU_MCAN0       | 0470 11C0h         |
| MCU_MCAN1       | 0470 21C0h         |

## Figure 14-9375. ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25                          | 24                 |
|----------|----------|----------|----------|----------|----------|-----------------------------|--------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                    | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                        | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                          | 0h                 |
| 23       | 22       | 21       | 20       | 19       | 18       | 17                          | 16                 |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                    | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                        | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                          | 0h                 |
| 15       | 14       | 13       | 12       | 11       | 10       | 9                           | 8                  |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                    | RESERVED           |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                        | NONE               |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                          | 0h                 |
| 7        | 6        | 5        | 4        | 3        | 2        | 1                           | 0                  |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | CTRL_EDC_VB USS_ENABLE_ CLR | MSGMEM_ENA BLE_CLR |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TC                      | R/W1TC             |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                          | 0h                 |

## Table 14-18959. ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register Field Descriptions

| Bit   | Field                      | Type   | Reset   | Description                                    |
|-------|----------------------------|--------|---------|------------------------------------------------|
| 31:2  | RESERVED                   | NONE   | 0h      | Reserved                                       |
| 1     | CTRL_EDC_VBUSS_ENA BLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear for CTRL_EDC_VBUSS_PEND |
| 0     | MSGMEM_ENABLE_CLR          | R/W1TC | 0h      | Interrupt Enable Clear for MSGMEM_PEND         |

## 14.8.5.1.2.90 ECC\_AGGR\_AGGR\_ENABLE\_SET Register

## 14.8.5.1.2.90.1 ECC\_AGGR\_AGGR\_ENABLE\_SET Register (Offset = 200h) [reset = 0h]

AGGR interrupt enable set Register

Return to Summary Table

## Table 14-18960. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2401 8200h         |
| MCU_MCAN0       | 0470 1200h         |
| MCU_MCAN1       | 0470 2200h         |

## Figure 14-9376. ECC\_AGGR\_AGGR\_ENABLE\_SET Name Register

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
| PARITY   | NONE     | R/W1TS   | R/W1TS   | 0h       | TIMEOUT 0h | 0h         |          |

## Table 14-18961. ECC\_AGGR\_AGGR\_ENABLE\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                  |
|-------|----------|--------|---------|--------------------------------------------------------------|
| 31:2  | RESERVED | NONE   | 0h      | Reserved                                                     |
| 1     | TIMEOUT  | R/W1TS | 0h      | Interrupt Enable Set for Serial ECC Interface Timeout Errors |
| 0     | PARITY   | R/W1TS | 0h      | Interrupt Enable Set for Parity Errors                       |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.91 ECC\_AGGR\_AGGR\_ENABLE\_CLR Register

## 14.8.5.1.2.91.1 ECC\_AGGR\_AGGR\_ENABLE\_CLR Register (Offset = 204h) [reset = 0h]

AGGR interrupt enable clear Register

Return to Summary Table

## Table 14-18962. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2401 8204h         |
| MCU_MCAN0       | 0470 1204h         |
| MCU_MCAN1       | 0470 2204h         |

## Figure 14-9377. ECC\_AGGR\_AGGR\_ENABLE\_CLR Name Register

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
| PARITY           | NONE     | R/W1TC   | R/W1TC   | TIMEOUT 0h | 0h       | 0h       |          |

## Table 14-18963. ECC\_AGGR\_AGGR\_ENABLE\_CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                    |
|-------|----------|--------|---------|----------------------------------------------------------------|
| 31:2  | RESERVED | NONE   | 0h      | Reserved                                                       |
| 1     | TIMEOUT  | R/W1TC | 0h      | Interrupt Enable Clear for Serial ECC Interface Timeout Errors |
| 0     | PARITY   | R/W1TC | 0h      | Interrupt Enable Clear for Parity Errors                       |

## 14.8.5.1.2.92 ECC\_AGGR\_AGGR\_STATUS\_SET Register

## 14.8.5.1.2.92.1 ECC\_AGGR\_AGGR\_STATUS\_SET Register (Offset = 208h) [reset = 0h]

AGGR interrupt status set Register

Return to Summary Table

## Table 14-18964. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2401 8208h         |
| MCU_MCAN0       | 0470 1208h         |
| MCU_MCAN1       | 0470 2208h         |

## Figure 14-9378. ECC\_AGGR\_AGGR\_STATUS\_SET Name Register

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

## Table 14-18965. ECC\_AGGR\_AGGR\_STATUS\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                  |
|-------|----------|--------|---------|--------------------------------------------------------------|
| 31:4  | RESERVED | NONE   | 0h      | Reserved                                                     |
| 3:2   | TIMEOUT  | R/WI   | 0h      | Interrupt Status Set for Serial ECC Interface Timeout Errors |
| 1:0   | PARITY   | R/WI   | 0h      | Interrupt Status Set for Parity Errors                       |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.1.2.93 ECC\_AGGR\_AGGR\_STATUS\_CLR Register

## 14.8.5.1.2.93.1 ECC\_AGGR\_AGGR\_STATUS\_CLR Register (Offset = 20Ch) [reset = 0h]

AGGR interrupt status clear Register

Return to Summary Table

## Table 14-18966. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| MCAN0           | 2401 820Ch         |
| MCU_MCAN0       | 0470 120Ch         |
| MCU_MCAN1       | 0470 220Ch         |

## Figure 14-9379. ECC\_AGGR\_AGGR\_STATUS\_CLR Name Register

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

## Table 14-18967. ECC\_AGGR\_AGGR\_STATUS\_CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                    |
|-------|----------|--------|---------|----------------------------------------------------------------|
| 31:4  | RESERVED | NONE   | 0h      | Reserved                                                       |
| 3:2   | TIMEOUT  | R/WD   | 0h      | Interrupt Status Clear for Serial ECC Interface Timeout Errors |
| 1:0   | PARITY   | R/WD   | 0h      | Interrupt Status Clear for Parity Errors                       |

## 14.8.5.2 ECAP

## ECAP

14.8.5.2.1 ECAP Summaries

## ECAP Summaries

Table 14-18968. ECAP Registers, Base Address=2310 0000h, Length=256

| Offset   |   Length | Register Name      | ECAP0 Physical Address   | ECAP1 Physical Address   | ECAP2 Physical Address   |
|----------|----------|--------------------|--------------------------|--------------------------|--------------------------|
| 0h       |       32 | ECAP_TSCNT         | 2310 0000h               | 2311 0000h               | 2312 0000h               |
| 4h       |       32 | ECAP_CNTPHS        | 2310 0004h               | 2311 0004h               | 2312 0004h               |
| 8h       |       32 | ECAP_CAP1          | 2310 0008h               | 2311 0008h               | 2312 0008h               |
| Ch       |       32 | ECAP_CAP2          | 2310 000Ch               | 2311 000Ch               | 2312 000Ch               |
| 10h      |       32 | ECAP_CAP3          | 2310 0010h               | 2311 0010h               | 2312 0010h               |
| 14h      |       32 | ECAP_CAP4          | 2310 0014h               | 2311 0014h               | 2312 0014h               |
| 28h      |       32 | ECAP_ECCTL         | 2310 0028h               | 2311 0028h               | 2312 0028h               |
| 2Ch      |       32 | ECAP_ECINT_EN_FLG  | 2310 002Ch               | 2311 002Ch               | 2312 002Ch               |
| 30h      |       32 | ECAP_ECINT_CLR_FRC | 2310 0030h               | 2311 0030h               | 2312 0030h               |
| 5Ch      |       32 | ECAP_PID           | 2310 005Ch               | 2311 005Ch               | 2312 005Ch               |

14.8.5.2.2 ECAP Registers

## ECAP Registers

<!-- image -->

<!-- image -->

## 14.8.5.2.2.1 ECAP\_TSCNT Register

## 14.8.5.2.2.1.1 ECAP\_TSCNT Register (Offset = 0h) [reset = 0h]

Time Stamp Counter Register

Return to Summary Table

## Table 14-18969. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| ECAP0           | 2310 0000h         |
| ECAP1           | 2311 0000h         |
| ECAP2           | 2312 0000h         |

## Figure 14-9380. ECAP\_TSCNT Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| TSCNT | TSCNT | TSCNT | TSCNT | TSCNT | TSCNT | TSCNT | TSCNT |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| TSCNT | TSCNT | TSCNT | TSCNT | TSCNT | TSCNT | TSCNT | TSCNT |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| TSCNT | TSCNT | TSCNT | TSCNT | TSCNT | TSCNT | TSCNT | TSCNT |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| TSCNT | TSCNT | TSCNT | TSCNT | TSCNT | TSCNT | TSCNT | TSCNT |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-18970. ECAP\_TSCNT Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                               |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------|
| 31:0  | TSCNT   | R/W    | 0h      | Active 32 bit Counter register which is used as the Capture time- base Reset Source: vbus_rst_mod_g_rst_n |

## 14.8.5.2.2.2 ECAP\_CNTPHS Register

## 14.8.5.2.2.2.1 ECAP\_CNTPHS Register (Offset = 4h) [reset = 0h]

Counter Phase Control Register

Return to Summary Table

## Table 14-18971. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| ECAP0           | 2310 0004h         |
| ECAP1           | 2311 0004h         |
| ECAP2           | 2312 0004h         |

## Figure 14-9381. ECAP\_CNTPHS Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| CNTPHS | CNTPHS | CNTPHS | CNTPHS | CNTPHS | CNTPHS | CNTPHS | CNTPHS |
| R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| CNTPHS | CNTPHS | CNTPHS | CNTPHS | CNTPHS | CNTPHS | CNTPHS | CNTPHS |
| R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| CNTPHS | CNTPHS | CNTPHS | CNTPHS | CNTPHS | CNTPHS | CNTPHS | CNTPHS |
| R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| CNTPHS | CNTPHS | CNTPHS | CNTPHS | CNTPHS | CNTPHS | CNTPHS | CNTPHS |
| R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-18972. ECAP\_CNTPHS Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                           |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | CNTPHS  | R/W    | 0h      | Counter phase value register that can be programmed for phase Lag/Lead. This register shadows the ECAP_TSCNT register and is loaded into the ECAP_TSCNT register upon either a SYNCI event or software force via a control bit. Used to achieve phase control sync with respect to other ECAP and EPWM time-bases. Reset Source: vbus_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.2.2.3 ECAP\_CAP1 Register

## 14.8.5.2.2.3.1 ECAP\_CAP1 Register (Offset = 8h) [reset = 0h]

Capture-1 Register

Return to Summary Table

## Table 14-18973. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| ECAP0           | 2310 0008h         |
| ECAP1           | 2311 0008h         |
| ECAP2           | 2312 0008h         |

## Figure 14-9382. ECAP\_CAP1 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| CAP1 | CAP1 | CAP1 | CAP1 | CAP1 | CAP1 | CAP1 | CAP1 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| CAP1 | CAP1 | CAP1 | CAP1 | CAP1 | CAP1 | CAP1 | CAP1 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| CAP1 | CAP1 | CAP1 | CAP1 | CAP1 | CAP1 | CAP1 | CAP1 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| CAP1 | CAP1 | CAP1 | CAP1 | CAP1 | CAP1 | CAP1 | CAP1 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-18974. ECAP\_CAP1 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                  |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | CAP1    | R/W    | 0h      | This register can be loaded (written) by: 1. Time-Stamp (counter value) during a capture event. 2. Software - may be useful for test purposes/initialisation. 3. APRD shadow register (ECAP_CAP3) when used in APWM mode. Reset Source: vbus_rst_mod_g_rst_n |

## 14.8.5.2.2.4 ECAP\_CAP2 Register

## 14.8.5.2.2.4.1 ECAP\_CAP2 Register (Offset = Ch) [reset = 0h]

Capture-2 Register

Return to Summary Table

## Table 14-18975. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| ECAP0           | 2310 000Ch         |
| ECAP1           | 2311 000Ch         |
| ECAP2           | 2312 000Ch         |

## Figure 14-9383. ECAP\_CAP2 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| CAP2 | CAP2 | CAP2 | CAP2 | CAP2 | CAP2 | CAP2 | CAP2 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| CAP2 | CAP2 | CAP2 | CAP2 | CAP2 | CAP2 | CAP2 | CAP2 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| CAP2 | CAP2 | CAP2 | CAP2 | CAP2 | CAP2 | CAP2 | CAP2 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| CAP2 | CAP2 | CAP2 | CAP2 | CAP2 | CAP2 | CAP2 | CAP2 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-18976. ECAP\_CAP2 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                   |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | CAP2    | R/W    | 0h      | This register can be loaded (written) by: 1. Time-Stamp (counter value) during a capture event. 2. Software - may be useful for test purposes. 3. ACMP shadow register (ECAP_CAP4) when used in APWM mode. Reset Source: vbus_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.8.5.2.2.5 ECAP\_CAP3 Register

## 14.8.5.2.2.5.1 ECAP\_CAP3 Register (Offset = 10h) [reset = 0h]

Capture-3 Register

Return to Summary Table

## Table 14-18977. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| ECAP0           | 2310 0010h         |
| ECAP1           | 2311 0010h         |
| ECAP2           | 2312 0010h         |

## Figure 14-9384. ECAP\_CAP3 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| CAP3 | CAP3 | CAP3 | CAP3 | CAP3 | CAP3 | CAP3 | CAP3 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| CAP3 | CAP3 | CAP3 | CAP3 | CAP3 | CAP3 | CAP3 | CAP3 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| CAP3 | CAP3 | CAP3 | CAP3 | CAP3 | CAP3 | CAP3 | CAP3 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| CAP3 | CAP3 | CAP3 | CAP3 | CAP3 | CAP3 | CAP3 | CAP3 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-18978. ECAP\_CAP3 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                   |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | CAP3    | R/W    | 0h      | In CMP mode this is a time-stamp capture register. In APMW mode this is the period shadow (APER) register. User updates the PWM period value via this register. In this mode the ECAP_CAP3 (APRD) register shadows the ECAP_CAP1 register. Reset Source: vbus_rst_mod_g_rst_n |

## 14.8.5.2.2.6 ECAP\_CAP4 Register

## 14.8.5.2.2.6.1 ECAP\_CAP4 Register (Offset = 14h) [reset = 0h]

Capture-4 Register

Return to Summary Table

## Table 14-18979. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| ECAP0           | 2310 0014h         |
| ECAP1           | 2311 0014h         |
| ECAP2           | 2312 0014h         |

## Figure 14-9385. ECAP\_CAP4 Name Register

| 31   | 30   | 29   | 28   | 27   | 26   | 25   | 24   |
|------|------|------|------|------|------|------|------|
| CAP4 | CAP4 | CAP4 | CAP4 | CAP4 | CAP4 | CAP4 | CAP4 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 23   | 22   | 21   | 20   | 19   | 18   | 17   | 16   |
| CAP4 | CAP4 | CAP4 | CAP4 | CAP4 | CAP4 | CAP4 | CAP4 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 15   | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
| CAP4 | CAP4 | CAP4 | CAP4 | CAP4 | CAP4 | CAP4 | CAP4 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7    | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| CAP4 | CAP4 | CAP4 | CAP4 | CAP4 | CAP4 | CAP4 | CAP4 |
| R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-18980. ECAP\_CAP4 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                     |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | CAP4    | R/W    | 0h      | In CMP mode this is a time-stamp capture register. In APMW mode this is the compare shadow (ACMP) register. User updates the PWM Compare value via this register. In this mode the ECAP_CAP4 (ACMP) register shadows the ECAP_CAP2 register. Reset Source: vbus_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.8.5.2.2.7 ECAP\_ECCTL Register

## 14.8.5.2.2.7.1 ECAP\_ECCTL Register (Offset = 28h) [reset = 60000h]

ECAP Control Register

Return to Summary Table

## Table 14-18981. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| ECAP0           | 2310 0028h         |
| ECAP1           | 2311 0028h         |
| ECAP2           | 2312 0028h         |

## Figure 14-9386. ECAP\_ECCTL Name Register

| 31        | 30        | 29       | 28       | 27           | 26        | 25        | 24           |
|-----------|-----------|----------|----------|--------------|-----------|-----------|--------------|
|           |           | FILTER   |          |              | APWMPOL   | CAP_APWM  | SWSYNC       |
|           |           | R        |          |              | R/W       | R/W       | WTC          |
|           |           | 0h       |          |              | 0h        | 0h        | 0h           |
| 23        | 22        | 21       | 20       | 19           | 18        | 17        | 16           |
| SYNCO_SEL | SYNCO_SEL | SYNCI_EN | TSCNTSTP | REARM_RESE T | STOPVALUE | STOPVALUE | CONT_ONESH T |
| R/W       | R/W       | R/W      | R/W      | WTC          | R/W       | R/W       | R/W          |
| 0h        | 0h        | 0h       | 0h       | 0h           | 3h        | 3h        | 0h           |
| 15        | 14        | 13       | 12       | 11           | 10        | 9         | 8            |
| FREE_SOFT | FREE_SOFT | EVTFLTPS | EVTFLTPS | EVTFLTPS     | EVTFLTPS  | EVTFLTPS  | CAPLDEN      |
| R/W       | R/W       | R/W      | R/W      | R/W          | R/W       | R/W       | R/W          |
| 0h        | 0h        | 0h       | 0h       | 0h           | 0h        | 0h        | 0h           |
| 7         | 6         | 5        | 4        | 3            | 2         | 1         | 0            |
| CTRRST4   | CAP4POL   | CTRRST3  | CAP3POL  | CTRRST2      | CAP2POL   | CTRRST1   | CAP1POL      |
| R/W       | R/W       | R/W      | R/W      | R/W          | R/W       | R/W       | R/W          |
| 0h        | 0h        | 0h       | 0h       | 0h           | 0h        | 0h        | 0h           |

## Table 14-18982. ECAP\_ECCTL Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                               |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:27 | FILTER  | R      | 0h      | Reset Source: vbus_rst_mod_g_rst_n                                                                                                                                                                                                        |
| 26    | APWMPOL | R/W    | 0h      | APWM Output Polarity Select: Note: This is applicable only in APWM operating mode. Reset Source: vbus_rst_mod_g_rst_n 0h Output is Active High (Compare value defines High time) 1h Output is Active Low (Compare value defines Low time) |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18982. ECAP\_ECCTL Register Field Descriptions (continued)

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 25    | CAP_APWM    | R/W    | 0h      | CAP/APWM Operating Mode Select: Reset Source: vbus_rst_mod_g_rst_n 0h ECAP module operates in Capture mode. This mode forces the following configuration: 1. Inhibits the ECAP_TSCNT register resets via PRD event. 2. Inhibits the Shadow loads on the ECAP_CAP1 and ECAP_CAP2 registers. 3. Permits user to enable the ECAP_CAP1 to ECAP_CAP4 register load. 4. CAPx/APWMx pin operates as a Capture input. 1h ECAP module operates in APWM mode. This mode forces the following configuration: 1. Resets the ECAP_TSCNT register on PRD event (period boundary) 2. Permits Shadow loading on the ECAP_CAP1 and ECAP_CAP2 registers. 3. Disables loading of Time-stamps into the ECAP_CAP1 - ECAP_CAP4 registers 4. |
| 24    | SWSYNC      | WTC    | 0h      | Software Forced Counter (ECAP_TSCNT) Synchronizing: Reset Source: vbus_rst_mod_g_rst_n 0h Writing a zero has no effect. Reading will always return a zero. 1h Writing a one will force a ECAP_TSCNT shadow load of current ECAP module and any ECAP modules down-stream providing the SYNCO_SEL bits are 0h                                                                                                                                                                                                                                                                                                                                                                                                           |
| 23:22 | SYNCO_SEL   | R/W    | 0h      | SyncOut Select: Note: Selection PRD is meaningful only in APWM mode, however can still be chosen in CAP mode if user believes it to be useful. Reset Source: vbus_rst_mod_g_rst_n 0h Select SyncIn event to be the SyncOut signal (pass through) 1h Select PRD event to be the SyncOut signal 2h Disable SyncOut Signal 3h Disable SyncOut Signal                                                                                                                                                                                                                                                                                                                                                                     |
| 21    | SYNCI_EN    | R/W    | 0h      | Counter (ECAP_TSCNT) SyncIn select mode: Reset Source: vbus_rst_mod_g_rst_n 0h Disable SyncIn option 1h Enable Counter (ECAP_TSCNT) to be loaded from the ECAP_CNTPHS register upon either a                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| 20    | TSCNTSTP    | R/W    | 0h      | Counter Stop (freeze) Control: Reset Source: vbus_rst_mod_g_rst_n 0h Counter Stopped 1h Counter Free Running                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| 19    | REARM_RESET | WTC    | 0h      | One-Shot Re-arming Control Wait for stop trigger: Reset Source: vbus_rst_mod_g_rst_n 0h Has no effect. Reading always returns a 0h 1h Arms the One-Shot sequence: 1. Resets the Mod4 counter to zero. 2. Un-freezes the Mod4 counter. 3. Enables Capture Register                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18982. ECAP\_ECCTL Register Field Descriptions (continued)

| Bit   | Field       | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|-------|-------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 18:17 | STOPVALUE   | R/W    | 3h      | Stop Value for One-Shot Mode: This is the number (between 1 and 4) of captures allowed to occur before the ECAP_CAP1 through ECAP_CAP4 registers are frozen (capture sequence is stopped). Notes: [1] STOPVALUE is compared to Mod4 counter, when equal, two actions occur: 1. Mod4 Counter is stopped (frozen) 2. Capture register loads are inhibited [2] In one shot mode, further interrupt events are blocked until we re-arm, once the number of events captured has been reached. Reset Source: vbus_rst_mod_g_rst_n 0h Stop after Capture Event 1 1h Stop after Capture Event 2 2h Stop after Capture Event 3 3h Stop after Capture Event 4 |
| 16    | CONT_ONESHT | R/W    | 0h      | Continuous or One-shot Mode Control (applicable only in Capture mode): Reset Source: vbus_rst_mod_g_rst_n 0h Operate in Continuous mode 1h Operate in One-Shot mode                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| 15:14 | FREE_SOFT   | R/W    | 0h      | Emulation Control Reset Source: vbus_rst_mod_g_rst_n 0h ECAP_TSCNT Counter stops immediately on emulation suspend 1h ECAP_TSCNT Counter runs until = 0h 3h ECAP_TSCNT Counter is unaffected by emulation suspend (Run Free)                                                                                                                                                                                                                                                                                                                                                                                                                         |
| 13:9  | EVTFLTPS    | R/W    | 0h      | Event Filter Prescale Select: Reset Source: vbus_rst_mod_g_rst_n 0h Divide by 1 (no prescale, by-pass the prescaler) 1Eh Divide by 60 1Fh Divide by 62 1h Divide by 2 2h Divide by 4 3h Divide by 6 4h Divide by 8 5h Divide by 10                                                                                                                                                                                                                                                                                                                                                                                                                  |
| 8     | CAPLDEN     | R/W    | 0h      | Enable Loading of the ECAP_CAP1 to ECAP_CAP4 registers on a capture event: Reset Source: vbus_rst_mod_g_rst_n 0h Disable ECAP_CAP1 to ECAP_CAP4 register loads at capture event time. 1h Enable ECAP_CAP1 to ECAP_CAP4 register loads at capture event time.                                                                                                                                                                                                                                                                                                                                                                                        |
| 7     | CTRRST4     | R/W    | 0h      | Counter Reset on Capture Event 4: Reset Source: vbus_rst_mod_g_rst_n 0h Do Not reset Counter on Capture Event 4 (absolute time stamp) 1h Reset counter after Event 4 time-stamp has been captured (used in Difference mode operation)                                                                                                                                                                                                                                                                                                                                                                                                               |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18982. ECAP\_ECCTL Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                                                                           |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     6 | CAP4POL | R/W    | 0h      | Capture Event 4 Polarity Select: Reset Source: vbus_rst_mod_g_rst_n 0h Capture event 4 triggered on a Rising Edge (RE) 1h Capture event 4 triggered on a Falling Edge (FE)                                                            |
|     5 | CTRRST3 | R/W    | 0h      | Counter Reset on Capture Event 3: Reset Source: vbus_rst_mod_g_rst_n 0h Do not reset counter on Capture Event 3 (absolute time stamp) 1h Reset counter after Event 3 time-stamp has been captured (used in difference mode operation) |
|     4 | CAP3POL | R/W    | 0h      | Capture Event 3 Polarity Select: Reset Source: vbus_rst_mod_g_rst_n 0h Capture event 3 triggered on a Rising Edge (RE) 1h Capture event 3 triggered on a Falling Edge (FE)                                                            |
|     3 | CTRRST2 | R/W    | 0h      | Counter Reset on Capture Event 2: Reset Source: vbus_rst_mod_g_rst_n 0h Do not reset counter on Capture Event 2 (absolute time stamp) 1h Reset Counter after Event 2 time-stamp has been captured (used in difference mode operation) |
|     2 | CAP2POL | R/W    | 0h      | Capture Event 2 Polarity Select: Reset Source: vbus_rst_mod_g_rst_n 0h Capture event 2 triggered on a Rising Edge (RE) 1h Capture event 2 triggered on a Falling Edge (FE)                                                            |
|     1 | CTRRST1 | R/W    | 0h      | Counter Reset on Capture Event 1: Reset Source: vbus_rst_mod_g_rst_n 0h Do not reset counter on Capture Event 1 (absolute time stamp) 1h Reset counter after Event 1 time-stamp has been captured (used in difference mode operation) |
|     0 | CAP1POL | R/W    | 0h      | Capture Event 1 Polarity Select: Reset Source: vbus_rst_mod_g_rst_n 0h Capture event 1 triggered on a Rising Edge (RE) 1h Capture event 1 triggered on a Falling Edge (FE)                                                            |

<!-- image -->

## 14.8.5.2.2.8 ECAP\_ECINT\_EN\_FLG Register

## 14.8.5.2.2.8.1 ECAP\_ECINT\_EN\_FLG Register (Offset = 2Ch) [reset = 0h]

ECAP Interrupt Enable and Flag Register

Return to Summary Table

## Table 14-18983. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| ECAP0           | 2310 002Ch         |
| ECAP1           | 2311 002Ch         |
| ECAP2           | 2312 002Ch         |

## Figure 14-9387. ECAP\_ECINT\_EN\_FLG Name Register

| 31        | 30        | 29         | 28        | 27        | 26        | 25        | 24       |
|-----------|-----------|------------|-----------|-----------|-----------|-----------|----------|
| RESERVED  | RESERVED  | RESERVED   | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED |
| NONE      | NONE      | NONE       | NONE      | NONE      | NONE      | NONE      | NONE     |
| 0h        | 0h        | 0h         | 0h        | 0h        | 0h        | 0h        | 0h       |
| 23        | 22        | 21         | 20        | 19        | 18        | 17        | 16       |
| CMPEQ_FLG | PRDEQ_FLG | CNTOVF_FLG | CEVT4_FLG | CEVT3_FLG | CEVT2_FLG | CEVT1_FLG | INT_FLG  |
| R         | R         | R          | R         | R         | R         | R         | R        |
| 0h        | 0h        | 0h         | 0h        | 0h        | 0h        | 0h        | 0h       |
| 15        | 14        | 13         | 12        | 11        | 10        | 9         | 8        |
| RESERVED  | RESERVED  | RESERVED   | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED |
| NONE      | NONE      | NONE       | NONE      | NONE      | NONE      | NONE      | NONE     |
| 0h        | 0h        | 0h         | 0h        | 0h        | 0h        | 0h        | 0h       |
| 7         | 6         | 5          | 4         | 3         | 2         | 1         | 0        |
| CMPEQ_EN  | PRDEQ_EN  | CNTOVF_EN  | CEVT4_EN  | CEVT3_EN  | CEVT2_EN  | CEVT1_EN  | RESERVED |
| R/W       | R/W       | R/W        | R/W       | R/W       | R/W       | R/W       | NONE     |
| 0h        | 0h        | 0h         | 0h        | 0h        | 0h        | 0h        | 0h       |

## Table 14-18984. ECAP\_ECINT\_EN\_FLG Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                            |
|-------|-----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:24 | RESERVED  | NONE   | 0h      | Reserved                                                                                                                                                                                                                               |
| 23    | CMPEQ_FLG | R      | 0h      | Compare Equal Status Flag: Note: This flag is only active in APWM mode. Reset Source: vbus_rst_mod_g_rst_n 0h Indicates no event occurred 1h Indicates the counter (ECAP_TSCNT) reached the Compare register value (ACMP)              |
| 22    | PRDEQ_FLG | R      | 0h      | Period Equal Status Flag: Note: This flag is only active in APWM mode. Reset Source: vbus_rst_mod_g_rst_n 0h Indicates no event occurred 1h Indicates the Counter (ECAP_TSCNT) reached the Period register value (APER) and was reset. |

<!-- image -->

## Table 14-18984. ECAP\_ECINT\_EN\_FLG Register Field Descriptions (continued)

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                  |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 21    | CNTOVF_FLG | R      | 0h      | Counter Overflow Status Flag: Note: This flag is active in CAP and APWM mode. Reset Source: vbus_rst_mod_g_rst_n 0h Indicates no event occurred. 1h Indicates the Counter (ECAP_TSCNT) has made the transition from FFFF FFFFh to 0000 0000h |
| 20    | CEVT4_FLG  | R      | 0h      | Capture Event 4 Status Flag: Note: This flag is only active in CAP mode. Reset Source: vbus_rst_mod_g_rst_n 0h Indicates no event occurred. 1h Indicates the fourth event occurred at ECAPx pin.                                             |
| 19    | CEVT3_FLG  | R      | 0h      | Capture Event 3 Status Flag: Note: This flag is only active in CAP mode. Reset Source: vbus_rst_mod_g_rst_n 0h Indicates no event occurred. 1h Indicates the third event occurred at ECAPx pin.                                              |
| 18    | CEVT2_FLG  | R      | 0h      | Capture Event 2 Status Flag: Note: This flag is only active in CAP mode. Reset Source: vbus_rst_mod_g_rst_n 0h Indicates no event occurred. 1h Indicates the second event occurred at ECAPx pin.                                             |
| 17    | CEVT1_FLG  | R      | 0h      | Capture Event 1 Status Flag: Note: This flag is only active in CAP mode. Reset Source: vbus_rst_mod_g_rst_n 0h Indicates no event occurred. 1h Indicates the first event occurred at ECAPx pin.                                              |
| 16    | INT_FLG    | R      | 0h      | Global Interrupt Status Flag: Reset Source: vbus_rst_mod_g_rst_n 0h Indicates no interrupt generated. 1h Indicates that an interrupt was generated                                                                                           |
| 15:8  | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                                                     |
| 7     | CMPEQ_EN   | R/W    | 0h      | Compare Equal Interrupt Enable: Reset Source: vbus_rst_mod_g_rst_n 0h Disabled Compare Equal as an Interrupt source 1h Enable Compare Equal as an Interrupt source                                                                           |
| 6     | PRDEQ_EN   | R/W    | 0h      | Period Equal Interrupt Enable: Reset Source: vbus_rst_mod_g_rst_n 0h Disabled Period Equal as an Interrupt source 1h Enable Period Equal as an Interrupt source                                                                              |
| 5     | CNTOVF_EN  | R/W    | 0h      | Counter Overflow Interrupt Enable: Reset Source: vbus_rst_mod_g_rst_n 0h Disabled Counter Overflow as an Interrupt source 1h Enable Counter Overflow as an Interrupt source                                                                  |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18984. ECAP\_ECINT\_EN\_FLG Register Field Descriptions (continued)

|   Bit | Field    | Type   | Reset   | Description                                                                                                                                                               |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     4 | CEVT4_EN | R/W    | 0h      | Capture Event 4 Interrupt Enable: Reset Source: vbus_rst_mod_g_rst_n 0h Disabled Capture Event 4 as an Interrupt source: 1h Enable Capture Event 4 as an Interrupt source |
|     3 | CEVT3_EN | R/W    | 0h      | Capture Event 3 Interrupt Enable: Reset Source: vbus_rst_mod_g_rst_n 0h Disabled Capture Event 3 as an Interrupt source: 1h Enable Capture Event 3 as an Interrupt source |
|     2 | CEVT2_EN | R/W    | 0h      | Capture Event 2 Interrupt Enable: Reset Source: vbus_rst_mod_g_rst_n 0h Disabled Capture Event 2 as an Interrupt source: 1h Enable Capture Event 2 as an Interrupt source |
|     1 | CEVT1_EN | R/W    | 0h      | Capture Event 1 Interrupt Enable: Reset Source: vbus_rst_mod_g_rst_n 0h Disabled Capture Event 1 as an Interrupt source: 1h Enable Capture Event 1 as an Interrupt source |
|     0 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                  |

## 14.8.5.2.2.9 ECAP\_ECINT\_CLR\_FRC Register

## 14.8.5.2.2.9.1 ECAP\_ECINT\_CLR\_FRC Register (Offset = 30h) [reset = 0h]

ECAP Interrupt Clear and Forcing Register

Return to Summary Table

Table 14-18985. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| ECAP0           | 2310 0030h         |
| ECAP1           | 2311 0030h         |
| ECAP2           | 2312 0030h         |

## Figure 14-9388. ECAP\_ECINT\_CLR\_FRC Name Register

| 31        | 30        | 29         | 28        | 27        | 26        | 25        | 24       |
|-----------|-----------|------------|-----------|-----------|-----------|-----------|----------|
| RESERVED  | RESERVED  | RESERVED   | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED |
| NONE      | NONE      | NONE       | NONE      | NONE      | NONE      | NONE      | NONE     |
| 0h        | 0h        | 0h         | 0h        | 0h        | 0h        | 0h        | 0h       |
| 23        | 22        | 21         | 20        | 19        | 18        | 17        | 16       |
| CMPEQ_FRC | PRDEQ_FRC | CNTOVF_FRC | CEVT4_FRC | CEVT3_FRC | CEVT2_FRC | CEVT1_FRC | RESERVED |
| W1TS      | W1TS      | W1TS       | W1TS      | W1TS      | W1TS      | W1TS      | NONE     |
| 0h        | 0h        | 0h         | 0h        | 0h        | 0h        | 0h        | 0h       |
| 15        | 14        | 13         | 12        | 11        | 10        | 9         | 8        |
| RESERVED  | RESERVED  | RESERVED   | RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED |
| NONE      | NONE      | NONE       | NONE      | NONE      | NONE      | NONE      | NONE     |
| 0h        | 0h        | 0h         | 0h        | 0h        | 0h        | 0h        | 0h       |
| 7         | 6         | 5          | 4         | 3         | 2         | 1         | 0        |
| CMPEQ_CLR | PRDEQ_CLR | CNTOVF_CLR | CEVT4_CLR | CEVT3_CLR | CEVT2_CLR | CEVT1_CLR | INT_CLR  |
| W1TC      | W1TC      | W1TC       | W1TC      | W1TC      | W1TC      | W1TC      | W1TC     |
| 0h        | 0h        | 0h         | 0h        | 0h        | 0h        | 0h        | 0h       |

## Table 14-18986. ECAP\_ECINT\_CLR\_FRC Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                   |
|-------|------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:24 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                      |
| 23    | CMPEQ_FRC  | W1TS   | 0h      | Force Compare Equal: Reset Source: vbus_rst_mod_g_rst_n 0h No effect. Always reads back a 0h 1h Writing a 1h to this bit will set the CMPEQ_FLG flag bit.     |
| 22    | PRDEQ_FRC  | W1TS   | 0h      | Force Period Equal: Reset Source: vbus_rst_mod_g_rst_n 0h No effect. Always reads back a 0. 1h Writing a 1h to this bit will set the PRDEQ_FLG flag bit.      |
| 21    | CNTOVF_FRC | W1TS   | 0h      | Force Counter Overflow: Reset Source: vbus_rst_mod_g_rst_n 0h No effect. Always reads back a 0. 1h Writing a 1h to this bit will set the CNTOVF_FLG flag bit. |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18986. ECAP\_ECINT\_CLR\_FRC Register Field Descriptions (continued)

| Bit   | Field      | Type   | Reset       | Description                                                                                                                                                   |
|-------|------------|--------|-------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 20    | CEVT4_FRC  | W1TS   | 0h          | Force Capture Event 4: Reset Source: vbus_rst_mod_g_rst_n 0h No effect. Always reads back a 0. 1h Writing a 1h to this bit will set the CEVT4_FLG flag bit.   |
| 19    | CEVT3_FRC  | W1TS   | 0h          | Force Capture Event 3: Reset Source: vbus_rst_mod_g_rst_n 0h No effect. Always reads back a 0. 1h Writing a 1h to this bit will set the CEVT3_FLG flag bit.   |
| 18    | CEVT2_FRC  | W1TS   | 0h          | Force Capture Event 2: Reset Source: vbus_rst_mod_g_rst_n 0h No effect. Always reads back a 0. 1h Writing a 1h to this bit will set the CEVT2_FLG flag bit.   |
| 17    | CEVT1_FRC  | W1TS   | 0h          | Force Capture Event 1: Reset Source: vbus_rst_mod_g_rst_n 0h No effect. Always reads back a 0. 1h Writing a 1h to this bit will set the CEVT1_FLG flag bit.   |
| 16:8  | RESERVED   | NONE   | 0h Reserved | 0h Reserved                                                                                                                                                   |
| 7     | CMPEQ_CLR  | W1TC   | 0h          | Compare Equal Status Flag: Reset Source: vbus_rst_mod_g_rst_n 0h No effect. Always reads back a 0. 1h Writing a 1h will clear the CMPEQ_FLG flag condition.   |
| 6     | PRDEQ_CLR  | W1TC   | 0h          | Period Equal Status Flag: Reset Source: vbus_rst_mod_g_rst_n 0h No effect. Always reads back a 0. 1h Writing a 1h will clear the PRDEQ_FLG flag condition.    |
| 5     | CNTOVF_CLR | W1TC   | 0h          | Counter Overflow Status Flag: Reset Source: vbus_rst_mod_g_rst_n 0h No effect. Always reads back a 0. 1h Writing a 1h will clear the CNTOVF_FLG flag          |
| 4     | CEVT4_CLR  | W1TC   | 0h          | Capture Event 4 Status Flag: Reset Source: vbus_rst_mod_g_rst_n 0h No effect. Always reads back a 0. 1h Writing a 1h will clear the CEVT4_FLG flag condition. |
| 3     | CEVT3_CLR  | W1TC   | 0h          | Capture Event 3 Status Flag: Reset Source: vbus_rst_mod_g_rst_n 0h No effect. Always reads back a 0. 1h Writing a 1h will clear the CEVT3_FLG flag condition. |
| 2     | CEVT2_CLR  | W1TC   | 0h          | Capture Event 2 Status Flag: Reset Source: vbus_rst_mod_g_rst_n 0h No effect. Always reads back a 0. 1h Writing a 1h will clear the CEVT2_FLG flag condition. |

<!-- image -->

## Table 14-18986. ECAP\_ECINT\_CLR\_FRC Register Field Descriptions (continued)

|   Bit | Field     | Type   | Reset   | Description                                                                                                                                                                                                                             |
|-------|-----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     1 | CEVT1_CLR | W1TC   | 0h      | Capture Event 1 Status Flag: Reset Source: vbus_rst_mod_g_rst_n 0h No effect. Always reads back a 0. 1h Writing a 1h will clear the CEVT1_FLG flag condition.                                                                           |
|     0 | INT_CLR   | W1TC   | 0h      | Global Interrupt Clear Flag: Reset Source: vbus_rst_mod_g_rst_n 0h No effect. Always reads back a 0. 1h Writing a 1h will clear the INT_FLG flag and enable further interrupts to be generated if any of the event flags are set to 1h. |

<!-- image -->

## 14.8.5.2.2.10 ECAP\_PID Register

## 14.8.5.2.2.10.1 ECAP\_PID Register (Offset = 5Ch) [reset = 44D24100h]

Peripheral ID Register

Return to Summary Table

## Table 14-18987. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| ECAP0           | 2310 005Ch         |
| ECAP1           | 2311 005Ch         |
| ECAP2           | 2312 005Ch         |

## Figure 14-9389. ECAP\_PID Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| SCHEME   | SCHEME   | RESERVED | RESERVED | FUNCTION | FUNCTION | FUNCTION | FUNCTION |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 1h       | 1h       | 0h       | 0h       | 4D2h     | 4D2h     | 4D2h     | 4D2h     |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| FUNCTION | FUNCTION | FUNCTION | FUNCTION | FUNCTION | FUNCTION | FUNCTION | FUNCTION |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 4D2h     | 4D2h     | 4D2h     | 4D2h     | 4D2h     | 4D2h     | 4D2h     | 4D2h     |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RTL      | RTL      | RTL      | RTL      | RTL      | MAJOR    | MAJOR    | MAJOR    |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 8h       | 8h       | 8h       | 8h       | 8h       | 1h       | 1h       | 1h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| CUSTOM   | CUSTOM   | MINOR    | MINOR    | MINOR    | MINOR    | MINOR    | MINOR    |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-18988. ECAP\_PID Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                        |
|-------|----------|--------|---------|------------------------------------|
| 31:30 | SCHEME   | R      | 1h      | Reset Source: vbus_rst_mod_g_rst_n |
| 29:28 | RESERVED | R      | 0h      |                                    |
| 27:16 | FUNCTION | R      | 4D2h    | Reset Source: vbus_rst_mod_g_rst_n |
| 15:11 | RTL      | R      | 8h      | Reset Source: vbus_rst_mod_g_rst_n |
| 10:8  | MAJOR    | R      | 1h      | Reset Source: vbus_rst_mod_g_rst_n |
| 7:6   | CUSTOM   | R      | 0h      | Reset Source: vbus_rst_mod_g_rst_n |
| 5:0   | MINOR    | R      | 0h      | Reset Source: vbus_rst_mod_g_rst_n |

## 14.8.5.3 EPWM

## EPWM

14.8.5.3.1 EPWM Summaries

## EPWM Summaries

Table 14-18989. EPWM Registers, Base Address=2300 0000h, Length=256

| Offset   |   Length | Register Name   | EPWM0 Physical Address   | EPWM1 Physical Address   | EPWM2 Physical Address   |
|----------|----------|-----------------|--------------------------|--------------------------|--------------------------|
| 0h       |       16 | EPWM_TBCTL      | 2300 0000h               | 2301 0000h               | 2302 0000h               |
| 2h       |       16 | EPWM_TBSTS      | 2300 0002h               | 2301 0002h               | 2302 0002h               |
| 4h       |       16 | EPWM_TBPHSHR    | 2300 0004h               | 2301 0004h               | 2302 0004h               |
| 6h       |       16 | EPWM_TBPHS      | 2300 0006h               | 2301 0006h               | 2302 0006h               |
| 8h       |       16 | EPWM_TBCNT      | 2300 0008h               | 2301 0008h               | 2302 0008h               |
| Ah       |       16 | EPWM_TBPRD      | 2300 000Ah               | 2301 000Ah               | 2302 000Ah               |
| Eh       |       16 | EPWM_CMPCTL     | 2300 000Eh               | 2301 000Eh               | 2302 000Eh               |
| 10h      |       16 | EPWM_CMPAHR     | 2300 0010h               | 2301 0010h               | 2302 0010h               |
| 12h      |       16 | EPWM_CMPA       | 2300 0012h               | 2301 0012h               | 2302 0012h               |
| 14h      |       16 | EPWM_CMPB       | 2300 0014h               | 2301 0014h               | 2302 0014h               |
| 16h      |       16 | EPWM_AQCTLA     | 2300 0016h               | 2301 0016h               | 2302 0016h               |
| 18h      |       16 | EPWM_AQCTLB     | 2300 0018h               | 2301 0018h               | 2302 0018h               |
| 1Ah      |       16 | EPWM_AQSFRC     | 2300 001Ah               | 2301 001Ah               | 2302 001Ah               |
| 1Ch      |       16 | EPWM_AQCSFRC    | 2300 001Ch               | 2301 001Ch               | 2302 001Ch               |
| 1Eh      |       16 | EPWM_DBCTL      | 2300 001Eh               | 2301 001Eh               | 2302 001Eh               |
| 20h      |       16 | EPWM_DBRED      | 2300 0020h               | 2301 0020h               | 2302 0020h               |
| 22h      |       16 | EPWM_DBFED      | 2300 0022h               | 2301 0022h               | 2302 0022h               |
| 24h      |       16 | EPWM_TZSEL      | 2300 0024h               | 2301 0024h               | 2302 0024h               |
| 28h      |       16 | EPWM_TZCTL      | 2300 0028h               | 2301 0028h               | 2302 0028h               |
| 2Ah      |       16 | EPWM_TZEINT     | 2300 002Ah               | 2301 002Ah               | 2302 002Ah               |
| 2Ch      |       16 | EPWM_TZFLG      | 2300 002Ch               | 2301 002Ch               | 2302 002Ch               |
| 2Eh      |       16 | EPWM_TZCLR      | 2300 002Eh               | 2301 002Eh               | 2302 002Eh               |
| 30h      |       16 | EPWM_TZFRC      | 2300 0030h               | 2301 0030h               | 2302 0030h               |
| 32h      |       16 | EPWM_ETSEL      | 2300 0032h               | 2301 0032h               | 2302 0032h               |
| 34h      |       16 | EPWM_ETPS       | 2300 0034h               | 2301 0034h               | 2302 0034h               |
| 36h      |       16 | EPWM_ETFLG      | 2300 0036h               | 2301 0036h               | 2302 0036h               |
| 38h      |       16 | EPWM_ETCLR      | 2300 0038h               | 2301 0038h               | 2302 0038h               |
| 3Ah      |       16 | EPWM_ETFRC      | 2300 003Ah               | 2301 003Ah               | 2302 003Ah               |
| 3Ch      |       16 | EPWM_PCCTL      | 2300 003Ch               | 2301 003Ch               | 2302 003Ch               |
| 5Ch      |       32 | EPWM_PID        | 2300 005Ch               | 2301 005Ch               | 2302 005Ch               |

14.8.5.3.2 EPWM Registers

## EPWM Registers

<!-- image -->

<!-- image -->

## 14.8.5.3.2.1 EPWM\_TBCTL Register

## 14.8.5.3.2.1.1 EPWM\_TBCTL Register (Offset = 0h) [reset = 83h]

Time-Base Control Register

Return to Summary Table

## Table 14-18990. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 0000h         |
| EPWM1           | 2301 0000h         |
| EPWM2           | 2302 0000h         |

## Figure 14-9390. EPWM\_TBCTL Name Register

| 15        | 14        | 13       |   12 | 11     | 10    | 9         |   8 |
|-----------|-----------|----------|------|--------|-------|-----------|-----|
| FREE_SOFT | FREE_SOFT | PHSDIR   |      | CLKDIV |       | HSPCLKDIV |     |
| R/W       | R/W       | R/W      |      | R/W    |       | R/W       |     |
| 0h        | 0h        | 0h       |      | 0h     |       | 1h        |     |
| 7         | 6         | 5        |    4 | 3      | 2     | 1         |   0 |
| HSPCLKDIV | SWFSYNC   | SYNCOSEL |      | PRDLD  | PHSEN | CTRMODE   |     |
| R/W       | R/W       | R/W      |      | R/W    | R/W   | R/W       |     |
| 1h        | 0h        | 0h       |      | 0h     | 0h    | 3h        |     |

## Table 14-18991. EPWM\_TBCTL Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
|-------|-----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:14 | FREE_SOFT | R/W    | 0h      | Emulation Mode Bits These bits select the behavior of the ePWM time-base counter during emulation events: 0h Stop after the next time-base counter increment or decrement 1h Stop when counter completes a whole cycle (a) Up-count mode: stop when the time-base counter = period (EPWM_TBCNT[15-0] TBCNT = EPWM_TBPRD[15-0] TBPRD). (b) Down-count mode: stop when the time-base counter = 0000 (EPWM_TBCNT[15-0] TBCNT = 0000h) 2h Free run 3h Free run                                                                                 |
| 13    | PHSDIR    | R/W    | 0h      | Phase Direction Bit This bit is only used when the time-base counter is configured in the up-down-count mode The PHSDIR bit indicates the direction the time-base counter [TBCNT] will count after a synchronization event occurs and a new phase value is loaded from the phase [TBPHS] register This is irrespective of the direction of the counter before the synchronization event In the up-count and down-count modes this bit is ignored 0h Count down after the synchronization event 1h Count up after the synchronization event |
| 12:10 | CLKDIV    | R/W    | 0h      | Time-base Clock Prescale Bits These bits determine part of the time- base clock prescale value TBCLK = SYSCLKOUT/[HSPCLKDIV - CLKDIV] 0h /1 (default on reset) 1h /2 2h /4 3h /8 4h /16 5h /32 6h /64 7h /128                                                                                                                                                                                                                                                                                                                              |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-18991. EPWM\_TBCTL Register Field Descriptions (continued)

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|-------|-----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 9:7   | HSPCLKDIV | R/W    | 1h      | High-Speed Time-base Clock Prescale Bits These bits determine part of the time-base clock prescale value TBCLK = SYSCLKOUT/ [HSPCLKDIV - CLKDIV] This divisor emulates the HSPCLK in the TMS320x281x system as used on the Event Manager [EV] peripheral 0h /1                                                                                                                                                                                                                          |
| 6     | SWFSYNC   | R/W    | 0h      | Software Forced Synchronization Pulse 0h Writing a 0h 1h Writing a 1h                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 5:4   | SYNCOSEL  | R/W    | 0h      | Synchronization Output Select These bits select the source of the EPWMxSYNCO signal 0h EPWMxSYNC 1h TBCNT = 0: Time-base counter equal to zero (EPWM_TBCNT[15-0] TBCNT = 0000h) 2h TBCNT = CMPB: Time-base counter equal to counter-compare B (EPWM_TBCNT[15-0] TBCNT = EPWM_CMPB[15-0] CMPB) 3h Disable EPWMxSYNCO signal                                                                                                                                                              |
| 3     | PRDLD     | R/W    | 0h      | Active Period Register Load From Shadow Register Select 0h The period register (EPWM_TBPRD) is loaded from its shadow register when the time-base counter, EPWM_TBCNT[15-0] TBCNT, is equal to zero. A write or read to the EPWM_TBPRD register accesses the shadow register. 1h Load the EPWM_TBPRD register immediately without using a shadow register. A write or read to the EPWM_TBPRD register directly accesses the active register.                                            |
| 2     | PHSEN     | R/W    | 0h      | Counter Register Load From Phase Register Enable 0h Do not load the time-base counter (EPWM_TBCNT) from the time-base phase register (EPWM_TBPHS) 1h Load the time-base counter with the phase register when an EPWMxSYNCI input signal occurs or when a software synchronization is forced by the SWFSYNC bit.                                                                                                                                                                         |
| 1:0   | CTRMODE   | R/W    | 3h      | Counter Mode The time-base counter mode is normally configured once and not changed during normal operation If you change the mode of the counter, the change will take effect at the next TBCLK edge and the current counter value shall increment or decrement from the value before the mode change These bits set the time-base counter mode of operation as follows: 0h Up-count mode 1h Down-count mode 2h Up-down-count mode 3h Stop-freeze counter operation (default on reset) |

<!-- image -->

## 14.8.5.3.2.2 EPWM\_TBSTS Register

## 14.8.5.3.2.2.1 EPWM\_TBSTS Register (Offset = 2h) [reset = 0h]

Time-Base Status Register

Return to Summary Table

## Table 14-18992. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 0002h         |
| EPWM1           | 2301 0002h         |
| EPWM2           | 2302 0002h         |

## Figure 14-9391. EPWM\_TBSTS Name Register

| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
|           |           | RESERVED1 |           |           | CTRMAX    | SYNCI     | CTRDIR    |
|           |           | R         |           |           | R/W1TC    | R/W1TC    | R         |
|           |           | 0h        |           |           | 0h        | 0h        | 0h        |

## Table 14-18993. EPWM\_TBSTS Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                      |
|-------|-----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:3  | RESERVED1 | R      | 0h      | Reserved                                                                                                                                                                                                                                                                                         |
| 2     | CTRMAX    | R/W1TC | 0h      | Time-Base Counter Max Latched Status Bit 0h Reading a 0h 1h Reading a 1h                                                                                                                                                                                                                         |
| 1     | SYNCI     | R/W1TC | 0h      | Input Synchronization Latched Status Bit 0h Writing a 0h 1h Reading a 1h                                                                                                                                                                                                                         |
| 0     | CTRDIR    | R      | 0h      | Time-Base Counter Direction Status Bit At reset, the counter is frozen, therefore, this bit has no meaning To make this bit meaningful, you must first set the appropriate mode via TBCTL[CTRMODE] 0h Time-Base Counter is currently counting down 1h Time-Base Counter is currently counting up |

## 14.8.5.3.2.3 EPWM\_TBPHSHR Register

## 14.8.5.3.2.3.1 EPWM\_TBPHSHR Register (Offset = 4h) [reset = 0h]

Time Base Phase High Resolution Register

Return to Summary Table

## Table 14-18994. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 0004h         |
| EPWM1           | 2301 0004h         |
| EPWM2           | 2302 0004h         |

## Figure 14-9392. EPWM\_TBPHSHR Name Register

| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| TBPHSH    | TBPHSH    | TBPHSH    | TBPHSH    | TBPHSH    | TBPHSH    | TBPHSH    | TBPHSH    |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-18995. EPWM\_TBPHSHR Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                          |
|-------|-----------|--------|---------|--------------------------------------|
| 15:8  | TBPHSH    | R/W    | 0h      | Time-base phase high-resolution bits |
| 7:0   | RESERVED1 | R      | 0h      | Reserved                             |

<!-- image -->

<!-- image -->

## 14.8.5.3.2.4 EPWM\_TBPHS Register

## 14.8.5.3.2.4.1 EPWM\_TBPHS Register (Offset = 6h) [reset = 0h]

Time Base Phase Register. This register is only available on ePWM instances that include the high-resolution PWM (HRPWM) extension, otherwise, this location is reserved.

Return to Summary Table

## Table 14-18996. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 0006h         |
| EPWM1           | 2301 0006h         |
| EPWM2           | 2302 0006h         |

## Figure 14-9393. EPWM\_TBPHS Name Register

| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
|-------|-------|-------|-------|-------|-------|-------|-------|
| TBPHS | TBPHS | TBPHS | TBPHS | TBPHS | TBPHS | TBPHS | TBPHS |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| TBPHS | TBPHS | TBPHS | TBPHS | TBPHS | TBPHS | TBPHS | TBPHS |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-18997. EPWM\_TBPHS Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:0  | TBPHS   | R/W    | 0h      | These bits set time-base counter phase of the selected ePWM relative to the time-base that is supplying the synchronization input signal [a] If TBCTL[PHSEN] = 0, then the synchronization event is ignored and the time-base counter is not loaded with the phase [b] If TBCTL[PHSEN] = 1, then the time-base counter [TBCNT] will be loaded with the phase [TBPHS] when a synchronization event occurs The synchronization event can be initiated by the input synchronization signal [EPWMxSYNCI] or by a software forced synchronization |

## 14.8.5.3.2.5 EPWM\_TBCNT Register

## 14.8.5.3.2.5.1 EPWM\_TBCNT Register (Offset = 8h) [reset = 0h]

Time Base Counter Register

Return to Summary Table

## Table 14-18998. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 0008h         |
| EPWM1           | 2301 0008h         |
| EPWM2           | 2302 0008h         |

## Figure 14-9394. EPWM\_TBCNT Name Register

| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
|-------|-------|-------|-------|-------|-------|-------|-------|
| TBCNT | TBCNT | TBCNT | TBCNT | TBCNT | TBCNT | TBCNT | TBCNT |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| TBCNT | TBCNT | TBCNT | TBCNT | TBCNT | TBCNT | TBCNT | TBCNT |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-18999. EPWM\_TBCNT Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                              |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:0  | TBCNT   | R/W    | 0h      | Reading these bits gives the current time-base counter value Writing to these bits sets the current time-base counter value The update happens as soon as the write occurs The write is NOT synchronized to the time-base clock [TBCLK] and the register is not shadowed |

<!-- image -->

<!-- image -->

## 14.8.5.3.2.6 EPWM\_TBPRD Register

## 14.8.5.3.2.6.1 EPWM\_TBPRD Register (Offset = Ah) [reset = 0h]

Time Base Period Register

Return to Summary Table

## Table 14-19000. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 000Ah         |
| EPWM1           | 2301 000Ah         |
| EPWM2           | 2302 000Ah         |

## Figure 14-9395. EPWM\_TBPRD Name Register

| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
|-------|-------|-------|-------|-------|-------|-------|-------|
| TBPRD | TBPRD | TBPRD | TBPRD | TBPRD | TBPRD | TBPRD | TBPRD |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| TBPRD | TBPRD | TBPRD | TBPRD | TBPRD | TBPRD | TBPRD | TBPRD |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-19001. EPWM\_TBPRD Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:0  | TBPRD   | R/W    | 0h      | These bits determine the period of the time-base counter This sets the PWM frequency Shadowing of this register is enabled and disabled by the TBCTL[PRDLD] bit By default this register is shadowed [a] If TBCTL[PRDLD] = 0, then the shadow is enabled and any write or read will automatically go to the shadow register In this case, the active register will be loaded from the shadow register when the time-base counter equals zero [b] If TBCTL[PRDLD] = 1, then the shadow is disabled and any write or read will go directly to the active register, that is the register actively controlling the hardware [c] The active and shadow registers share the same memory map address |

## 14.8.5.3.2.7 EPWM\_CMPCTL Register

## 14.8.5.3.2.7.1 EPWM\_CMPCTL Register (Offset = Eh) [reset = 0h]

Counter Compare Control Register

Return to Summary Table

Table 14-19002. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 000Eh         |
| EPWM1           | 2301 000Eh         |
| EPWM2           | 2302 000Eh         |

## Figure 14-9396. EPWM\_CMPCTL Name Register

| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | SHDWBFULL | SHDWAFULL |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| RESERVED2 | SHDWBMODE | RESERVED3 | SHDWAMODE | LOADBMODE | LOADBMODE | LOADAMODE | LOADAMODE |
| R         | R/W       | R         | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-19003. EPWM\_CMPCTL Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|-----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:10 | RESERVED1 | R      | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                       |
| 9     | SHDWBFULL | R      | 0h      | Counter-compare B [CMPB] Shadow Register Full Status Flag This bit self clears once a load-strobe occurs 0h CMPB shadow FIFO not full yet 1h Indicates the CMPB shadow FIFO is full. A CPU write will overwrite current shadow value.                                                                                                                                                                          |
| 8     | SHDWAFULL | R      | 0h      | Counter-compare A [CMPA] Shadow Register Full Status Flag The flag bit is set when a 32 bit write to CMPA:CMPAHR register or a 16 bit write to CMPA register is made A 16 bit write to CMPAHR register will not affect the flag This bit self clears once a load-strobe occurs 0h CMPA shadow FIFO not full yet 1h Indicates the CMPA shadow FIFO is full, a CPU write will overwrite the current shadow value |
| 7     | RESERVED2 | R      | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                       |
| 6     | SHDWBMODE | R/W    | 0h      | Counter-compare B [CMPB] Register Operating Mode 0h Shadow mode. Operates as a double buffer. All writes via the CPU access the shadow register. 1h Immediate mode. Only the active compare B register is used. All writes and reads directly access the active register for immediate compare action.                                                                                                         |
| 5     | RESERVED3 | R      | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                       |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19003. EPWM\_CMPCTL Register Field Descriptions (continued)

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|-------|-----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4     | SHDWAMODE | R/W    | 0h      | Counter-compare A [CMPA] Register Operating Mode 0h Shadow mode. Operates as a double buffer. All writes via the CPU access the shadow register. 1h Immediate mode. Only the active compare register is used. All writes and reads directly access the active register for immediate compare action.                                                                                                                                                                                                               |
| 3:2   | LOADBMODE | R/W    | 0h      | Active Counter-Compare B [CMPB] Load From Shadow Select Mode This bit has no effect in immediate mode [CMPCTL[SHDWBMODE] = 1] 0h Load on EPWM_TBCNT[15-0] TBCNT = 0h Time-base counter equal to zero (EPWM_TBCNT[15-0] TBCNT= 0000h) 1h Load on EPWM_TBCNT[15-0] TBCNT = EPWM_TBPRD[15-0] TBPRD: Time-base counter equal to period (EPWM_TBCNT[15-0] TBCNT = EPWM_TBPRD[15-0] TBPRD) 2h Load on either EPWM_TBCNT[15-0] TBCNT = 0 or EPWM_TBCNT[15-0] TBCNT = EPWM_TBPRD[15-0] TBPRD 3h Freeze (no loads possible) |
| 1:0   | LOADAMODE | R/W    | 0h      | Active Counter-Compare A [CMPA] Load From Shadow Select Mode This bit has no effect in immediate mode [CMPCTL[SHDWAMODE] = 1] 0h Load on TBCNT = 0h Time-base counter equal to zero (EPWM_TBCNT[15-0] TBCNT = 0000h) 1h Load on TBCNT = TBPRD: Time-base counter equal to period (EPWM_TBCNT[15-0] TBCNT= EPWM_TBPRD[15-0] TBPRD) 2h Load on either EPWM_TBCNT[15-0] TBCNT = 0h 3h Freeze (no loads possible)                                                                                                      |

## 14.8.5.3.2.8 EPWM\_CMPAHR Register

## 14.8.5.3.2.8.1 EPWM\_CMPAHR Register (Offset = 10h) [reset = 0h]

Counter Compare A High Resolution Register. This register is only available on ePWM instances that include the high-resolution PWM (HRPWM) extension; otherwise, this location is reserved.

Return to Summary Table

Table 14-19004. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 0010h         |
| EPWM1           | 2301 0010h         |
| EPWM2           | 2302 0010h         |

## Figure 14-9397. EPWM\_CMPAHR Name Register

| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| CMPAHR    | CMPAHR    | CMPAHR    | CMPAHR    | CMPAHR    | CMPAHR    | CMPAHR    | CMPAHR    |
| R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-19005. EPWM\_CMPAHR Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:8  | CMPAHR    | R/W    | 0h      | Compare A High-Resolution register bits for MEP step control A minimum value of 1h is needed to enable HRPWM capabilities Valid MEP range of operation 1-255h |
| 7:0   | RESERVED1 | R      | 0h      | Reserved                                                                                                                                                      |

<!-- image -->

<!-- image -->

## 14.8.5.3.2.9 EPWM\_CMPA Register

## 14.8.5.3.2.9.1 EPWM\_CMPA Register (Offset = 12h) [reset = 0h]

Counter Compare A Register

Return to Summary Table

## Table 14-19006. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 0012h         |
| EPWM1           | 2301 0012h         |
| EPWM2           | 2302 0012h         |

## Figure 14-9398. EPWM\_CMPA Name Register

|   15 |   14 |   13 | 12   |   11 |   10 |   9 |   8 |
|------|------|------|------|------|------|-----|-----|
|      |      |      | CMPA |      |      |     |     |
|      |      |      | R/W  |      |      |     |     |
|    7 |    6 |    5 | 4    |    3 |    2 |   1 |   0 |
|      |      |      | CMPA |      |      |     |     |
|      |      |      | R/W  |      |      |     |     |

## Table 14-19007. EPWM\_CMPA Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:0  | CMPA    | R/W    | 0h      | The value in the active CMPA register is continuously compared to the time-base counter [TBCNT] When the values are equal, the counter-compare module generates a "time-base counter equal to counter compare A" event This event is sent to the action-qualifier where it is qualified and converted it into one or more actions These actions can be applied to either the EPWMxA or the EPWMxB output depending on the configuration of the AQCTLA and AQCTLB registers The actions that can be defined in the AQCTLA and AQCTLB registers include the following [a] Do nothing the event is ignored [b] Clear: Pull the EPWMxA and/or EPWMxB signal low [c] Set: Pull the EPWMxA and/or EPWMxB signal high [d] Toggle the EPWMxA and/or EPWMxB signal Shadowing of this register is enabled and disabled by the CMPCTL[SHDWAMODE] bit By default this register is shadowed [a] If CMPCTL[SHDWAMODE] = 0, then the shadow is enabled and any write or read will automatically go to the shadow register In this case, the CMPCTL[LOADAMODE] bit field determines which event will load the active register from the shadow register [b] Before a write, the CMPCTL[SHDWAFULL] bit can be read to determine if the shadow register is currently full [c] If CMPCTL[SHDWAMODE] = 1, then the shadow register is disabled and any write or read will go directly to the active register, that is the register actively controlling the hardware [d] In either mode, the active and shadow registers share the same memory map address |

## 14.8.5.3.2.10 EPWM\_CMPB Register

## 14.8.5.3.2.10.1 EPWM\_CMPB Register (Offset = 14h) [reset = 0h]

Counter Compare B Register

Return to Summary Table

## Table 14-19008. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 0014h         |
| EPWM1           | 2301 0014h         |
| EPWM2           | 2302 0014h         |

## Figure 14-9399. EPWM\_CMPB Name Register

| 15   |   14 |   13 | 12   |   11 |   10 |   9 |   8 |
|------|------|------|------|------|------|-----|-----|
| CMPB |      |      |      |      |      |     |     |
|      |      |      | R/W  |      |      |     |     |
| 7    |    6 |    5 | 4    |    3 |    2 |   1 |   0 |
| CMPB |      |      |      |      |      |     |     |
|      |      |      | R/W  |      |      |     |     |

## Table 14-19009. EPWM\_CMPB Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:0  | CMPB    | R/W    | 0h      | The value in the active CMPB register is continuously compared to the time-base counter [TBCNT] When the values are equal, the counter-compare module generates a "time-base counter equal to counter compare B" event This event is sent to the action-qualifier where it is qualified and converted it into one or more actions These actions can be applied to either the EPWMxA or the EPWMxB output depending on the configuration of the AQCTLA and AQCTLB registers The actions that can be defined in the AQCTLA and AQCTLB registers include the following [a] Do nothing, the event is ignored [b] Clear: Pull the EPWMxA and/or EPWMxB signal low [c] Set: Pull the EPWMxA and/or EPWMxB signal high [d] Toggle the EPWMxA and/or EPWMxB signal Shadowing of this register is enabled and disabled by the CMPCTL[SHDWBMODE] bit By default this register is shadowed [a] If CMPCTL[SHDWBMODE] = 0, then the shadow is enabled and any write or read will automatically go to the shadow register In this case, the CMPCTL[LOADBMODE] bit field determines which event will load the active register from the shadow register: [b] Before a write, the CMPCTL[SHDWBFULL] bit can be read to determine if the shadow register is currently full [c] If CMPCTL[SHDWBMODE] = 1, then the shadow register is disabled and any write or read will go directly to the active register, that is the register actively controlling the hardware [d] In either mode, the active and shadow registers share the same memory map address |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.3.2.11 EPWM\_AQCTLA Register

## 14.8.5.3.2.11.1 EPWM\_AQCTLA Register (Offset = 16h) [reset = 0h]

Action Qualifier Control Register For Output A

Return to Summary Table

## Table 14-19010. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 0016h         |
| EPWM1           | 2301 0016h         |
| EPWM2           | 2302 0016h         |

## Figure 14-9400. EPWM\_AQCTLA Name Register

| 15        | 14        | 13        | 12        | 11   | 10   | 9   | 8   |
|-----------|-----------|-----------|-----------|------|------|-----|-----|
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | CBD  | CBD  | CBU | CBU |
| R         | R         | R         | R         | R/W  | R/W  | R/W | R/W |
| 0h        | 0h        | 0h        | 0h        | 0h   | 0h   | 0h  | 0h  |
| 7         | 6         | 5         | 4         | 3    | 2    | 1   | 0   |
| CAD       | CAD       | CAU       | CAU       | PRD  | PRD  | ZRO | ZRO |
| R/W       | R/W       | R/W       | R/W       | R/W  | R/W  | R/W | R/W |
| 0h        | 0h        | 0h        | 0h        | 0h   | 0h   | 0h  | 0h  |

## Table 14-19011. EPWM\_AQCTLA Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                               |
|-------|-----------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:12 | RESERVED1 | R      | 0h      | Reserved                                                                                                                                                                                                                                                                                                  |
| 11:10 | CBD       | R/W    | 0h      | Action when the time-base counter equals the active CMPB register and the counter is decrementing 0h Do nothing (action disabled) 1h Clear: force EPWMxA output low 2h Set: force EPWMxA output high 3h Toggle EPWMxA output: low output signal will be forced high, and a high signal will be forced low |
| 9:8   | CBU       | R/W    | 0h      | Action when the counter equals the active CMPB register and the counter is incrementing 0h Do nothing (action disabled) 1h Clear: force EPWMxA output low 2h Set: force EPWMxA output high 3h Toggle EPWMxA output: low output signal will be forced high, and a high signal will be forced low           |
| 7:6   | CAD       | R/W    | 0h      | Action when the counter equals the active CMPA register and the counter is decrementing 0h Do nothing (action disabled) 1h Clear: force EPWMxA output low 2h Set: force EPWMxA output high 3h Toggle EPWMxA output: low output signal will be forced high, and a high signal will be forced low           |

<!-- image -->

## Table 14-19011. EPWM\_AQCTLA Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5:4   | CAU     | R/W    | 0h      | Action when the counter equals the active CMPA register and the counter is incrementing 0h Do nothing (action disabled) 1h Clear: force EPWMxA output low 2h Set: force EPWMxA output high 3h Toggle EPWMxA output: low output signal will be forced high, and a high signal will be forced low                                                                            |
| 3:2   | PRD     | R/W    | 0h      | Action when the counter equals the period Note: By definition, in count up-down mode when the counter equals period the direction is defined as 0 or counting down 0h Do nothing (action disabled) 1h Clear: force EPWMxA output low 2h Set: force EPWMxA output high 3h Toggle EPWMxA output: low output signal will be forced high, and a high signal will be forced low |
| 1:0   | ZRO     | R/W    | 0h      | Action when counter equals zero Note: By definition, in count up- down mode when the counter equals 0 the direction is defined as 1 or counting up 0h Do nothing (action disabled) 1h Clear: force EPWMxA output low 2h Set: force EPWMxA output high 3h Toggle EPWMxA output: low output signal will be forced high, and a high signal will be forced low                 |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.3.2.12 EPWM\_AQCTLB Register

## 14.8.5.3.2.12.1 EPWM\_AQCTLB Register (Offset = 18h) [reset = 0h]

Action Qualifier Control Register For Output B

Return to Summary Table

## Table 14-19012. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 0018h         |
| EPWM1           | 2301 0018h         |
| EPWM2           | 2302 0018h         |

## Figure 14-9401. EPWM\_AQCTLB Name Register

| 15        | 14        | 13        | 12        | 11   | 10   | 9   | 8   |
|-----------|-----------|-----------|-----------|------|------|-----|-----|
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | CBD  | CBD  | CBU | CBU |
| R         | R         | R         | R         | R/W  | R/W  | R/W | R/W |
| 0h        | 0h        | 0h        | 0h        | 0h   | 0h   | 0h  | 0h  |
| 7         | 6         | 5         | 4         | 3    | 2    | 1   | 0   |
| CAD       | CAD       | CAU       | CAU       | PRD  | PRD  | ZRO | ZRO |
| R/W       | R/W       | R/W       | R/W       | R/W  | R/W  | R/W | R/W |
| 0h        | 0h        | 0h        | 0h        | 0h   | 0h   | 0h  | 0h  |

## Table 14-19013. EPWM\_AQCTLB Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                     |
|-------|-----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:12 | RESERVED1 | R      | 0h      | Reserved                                                                                                                                                                                                                                                                                        |
| 11:10 | CBD       | R/W    | 0h      | Action when the counter equals the active CMPB register and the counter is decrementing 0h Do nothing (action disabled) 1h Clear: force EPWMxB output low 2h Set: force EPWMxB output high 3h Toggle EPWMxB output: low output signal will be forced high, and a high signal will be forced low |
| 9:8   | CBU       | R/W    | 0h      | Action when the counter equals the active CMPB register and the counter is incrementing 0h Do nothing (action disabled) 1h Clear: force EPWMxB output low 2h Set: force EPWMxB output high 3h Toggle EPWMxB output: low output signal will be forced high, and a high signal will be forced low |
| 7:6   | CAD       | R/W    | 0h      | Action when the counter equals the active CMPA register and the counter is decrementing 0h Do nothing (action disabled) 1h Clear: force EPWMxB output low 2h Set: force EPWMxB output high 3h Toggle EPWMxB output: low output signal will be forced high, and a high signal will be forced low |

<!-- image -->

## Table 14-19013. EPWM\_AQCTLB Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 5:4   | CAU     | R/W    | 0h      | Action when the counter equals the active CMPA register and the counter is incrementing 0h Do nothing (action disabled) 1h Clear: force EPWMxB output low 2h Set: force EPWMxB output high 3h Toggle EPWMxB output: low output signal will be forced high, and a high signal will be forced low                                                                            |
| 3:2   | PRD     | R/W    | 0h      | Action when the counter equals the period Note: By definition, in count up-down mode when the counter equals period the direction is defined as 0 or counting down 0h Do nothing (action disabled) 1h Clear: force EPWMxB output low 2h Set: force EPWMxB output high 3h Toggle EPWMxB output: low output signal will be forced high, and a high signal will be forced low |
| 1:0   | ZRO     | R/W    | 0h      | Action when counter equals zero Note: By definition, in count up- down mode when the counter equals 0 the direction is defined as 1 or counting up 0h Do nothing (action disabled) 1h Clear: force EPWMxB output low 2h Set: force EPWMxB output high 3h Toggle EPWMxB output: low output signal will be forced high, and a high signal will be forced low                 |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.3.2.13 EPWM\_AQSFRC Register

## 14.8.5.3.2.13.1 EPWM\_AQSFRC Register (Offset = 1Ah) [reset = 0h]

Action Qualifier Software Force Register

Return to Summary Table

## Table 14-19014. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 001Ah         |
| EPWM1           | 2301 001Ah         |
| EPWM2           | 2302 001Ah         |

## Figure 14-9402. EPWM\_AQSFRC Name Register

| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| RLDCSF    |           | OTSFB     | ACTSFB    |           | OTSFA     | ACTSFA    |           |
| R/W       |           | R/W1TC    | R/W       |           | R/W1TC    | R/W       |           |
| 0h        |           | 0h        | 0h        |           | 0h        | 0h        |           |

## Table 14-19015. EPWM\_AQSFRC Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                    |
|-------|-----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:8  | RESERVED1 | R      | 0h      | Reserved                                                                                                                                                                                                                                                       |
| 7:6   | RLDCSF    | R/W    | 0h      | AQCSFRC Active Register Reload From Shadow Options                                                                                                                                                                                                             |
| 5     | OTSFB     | R/W1TC | 0h      | One-Time Software Forced Event on Output B 0h Writing a 0h ( 1h Initiates a single s/w forced event                                                                                                                                                            |
| 4:3   | ACTSFB    | R/W    | 0h      | Action when One-Time Software Force B Is invoked 0h Does nothing (action disabled) 1h Clear (low) 2h Set (high) 3h Toggle (Low -> High, High -> Low).                                                                                                          |
| 2     | OTSFA     | R/W1TC | 0h      | One-Time Software Forced Event on Output A 0h Writing a 0 (zero) has no effect. Always reads back a 0. This bit is auto cleared once a write to this register is complete (that is, a forced event is initiated). 1h Initiates a single software forced event. |
| 1:0   | ACTSFA    | R/W    | 0h      | Action When One-Time Software Force A Is Invoked 0h Does nothing (action disabled). 1h Clear (low). 2h Set (high). 3h Toggle (Low -> High, High -> Low).                                                                                                       |

## 14.8.5.3.2.14 EPWM\_AQCSFRC Register

## 14.8.5.3.2.14.1 EPWM\_AQCSFRC Register (Offset = 1Ch) [reset = 0h]

Action Qualifier Continuous S/W Force Register

Return to Summary Table

Table 14-19016. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 001Ch         |
| EPWM1           | 2301 001Ch         |
| EPWM2           | 2302 001Ch         |

## Figure 14-9403. EPWM\_AQCSFRC Name Register

| 15         | 14        | 13        | 12            | 11        | 10        | 9           | 8         |
|------------|-----------|-----------|---------------|-----------|-----------|-------------|-----------|
| RESERVED1  | RESERVED1 | RESERVED1 | RESERVED1     | RESERVED1 | RESERVED1 | RESERVED1   | RESERVED1 |
| 5          | 5         | 5         | 5             | 5         | 5         | 5           | 5         |
| 7 6 4 R 0h | 3         | 2         | 1 CSFB R/W 0h | 0         | RESERVED1 | CSFA R/W 0h |           |

## Table 14-19017. EPWM\_AQCSFRC Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|-------|-----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:4  | RESERVED1 | R      | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| 3:2   | CSFB      | R/W    | 0h      | Continuous Software Force on Output B In immediate mode, a continuous force takes effect on the next TBCLK edge In shadow mode, a continuous force takes effect on the next TBCLK edge after a shadow load into the active register To configure shadow mode, use AQSFRC[RLDCSF] 0h Forcing disabled, that is, has no effect 1h Forces a continuous low on output B 2h Forces a continuous high on output B 3h Software forcing is disabled and has no |
| 1:0   | CSFA      | R/W    | 0h      | Continuous Software Force on Output A In immediate mode, a continuous force takes effect on the next TBCLK edge In shadow mode, a continuous force takes effect on the next TBCLK edge after a shadow load into the active register 0h Forcing disabled, that is, has no effect 1h Forces a continuous low on output A 2h Forces a continuous high on output A 3h Software forcing is disabled and has no effect                                       |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.3.2.15 EPWM\_DBCTL Register

## 14.8.5.3.2.15.1 EPWM\_DBCTL Register (Offset = 1Eh) [reset = 0h]

Dead-Band Generator Control Register

Return to Summary Table

## Table 14-19018. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 001Eh         |
| EPWM1           | 2301 001Eh         |
| EPWM2           | 2302 001Eh         |

## Figure 14-9404. EPWM\_DBCTL Name Register

| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| RESERVED1 | RESERVED1 | IN_MODE   | IN_MODE   | POLSEL    | POLSEL    | OUT_MODE  | OUT_MODE  |
| R         | R         | R/W       | R/W       | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-19019. EPWM\_DBCTL Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
|-------|-----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:6  | RESERVED1 | R      | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 5:4   | IN_MODE   | R/W    | 0h      | Dead Band Input Mode Control Bit 5 controls the S5 switch and bit 4 controls the S4 switch This allows you to select the input source to the falling-edge and rising-edge delay To produce classical dead- band waveforms, the default is EPWMxA In is the source for both falling and rising-edge delays 0h EPWMxA In (from the action-qualifier) is the source for both falling-edge and rising-edge delay. 1h EPWMxB In (from the action-qualifier) is the source for rising- edge delayed signal. EPWMxA In (from the action-qualifier) is the source for falling-edge delayed signal. 2h EPWMxA In (from the action-qualifier) is the source for rising- edge delayed signal. EPWMxB In (from the action-qualifier) is the source for falling-edge delayed signal. 3h EPWMxB In (from the action-qualifier) is the source for both rising-edge delay and falling-edge delayed signal. |

<!-- image -->

## Table 14-19019. EPWM\_DBCTL Register Field Descriptions (continued)

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 3:2   | POLSEL   | R/W    | 0h      | Polarity Select Control Bit 3 controls the S3 switch and bit 2 controls the S2 switch This allows you to selectively invert one of the delayed signals before it is sent out of the dead-band submodule The following descriptions correspond to classical upper/lower switch control as found in one leg of a digital motor control inverter These assume that DBCTL[OUT_MODE] = 1,1 and DBCTL[IN_MODE] = 0,0 Other enhanced modes are also possible, but not regarded as typical usage modes 0h Active high (AH) mode. Neither EPWMxA nor EPWMxB is inverted (default). 1h Active low complementary (ALC) mode. EPWMxA is inverted. 2h Active high complementary (AHC). EPWMxB is inverted. 3h Active low (AL) mode. Both EPWMxA and                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| 1:0   | OUT_MODE | R/W    | 0h      | EPWMxB are inverted. Dead-band Output Mode Control Bit 1 controls the S1 switch and bit 0 controls the S0 switch This allows you to selectively enable or bypass the dead-band generation for the falling-edge and rising- edge delay 0h Dead-band generation is bypassed for both output signals. In this mode, both the EPWMxA and EPWMxB output signals from the action-qualifier are passed directly to the PWM-chopper submodule. In this mode, the POLSEL and IN_MODE bits have no effect. 1h Disable rising-edge delay. The EPWMxA signal from the action- qualifier is passed straight through to the EPWMxA input of the PWM-chopper submodule. The falling-edge delayed signal is seen on output EPWMxB. The input signal for the delay is determined by the EPWM_DBCTL[5-4] IN_MODE bit field. 2h Disable falling-edge delay. The EPWMxB signal from the action- qualifier is passed straight through to the EPWMxB input of the PWM-chopper submodule. The rising-edge delayed signal is seen on output EPWMxA. The input signal for the delay is determined by the EPWM_DBCTL[5-4] IN_MODE bit field. 3h Dead-band is fully enabled for both rising- edge delay on output EPWMxA and falling- edge delay on output EPWMxB. The input signal for the delay is determined by the EPWM_DBCTL[5-4] IN_MODE bit field. |

<!-- image -->

## 14.8.5.3.2.16 EPWM\_DBRED Register

## 14.8.5.3.2.16.1 EPWM\_DBRED Register (Offset = 20h) [reset = 0h]

Dead-Band Generator Rising Edge Delay Count Register

Return to Summary Table

## Table 14-19020. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 0020h         |
| EPWM1           | 2301 0020h         |
| EPWM2           | 2302 0020h         |

## Figure 14-9405. EPWM\_DBRED Name Register

|   15 |   14 | 13        | 12   |   11 |   10 | 9   |   8 |
|------|------|-----------|------|------|------|-----|-----|
|      |      | RESERVED1 |      |      |      | DEL |     |
|      |      | R         |      |      |      | R/W |     |
|      |      | 0h        |      |      |      | 0h  |     |
|    7 |    6 | 5         | 4    |    3 |    2 | 1   |   0 |
|      |      |           | DEL  |      |      |     |     |
|      |      |           | R/W  |      |      |     |     |
|      |      |           | 0h   |      |      |     |     |

## Table 14-19021. EPWM\_DBRED Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                            |
|-------|-----------|--------|---------|----------------------------------------|
| 15:10 | RESERVED1 | R      | 0h      | Reserved                               |
| 9:0   | DEL       | R/W    | 0h      | Rising Edge Delay Count 10 bit counter |

## 14.8.5.3.2.17 EPWM\_DBFED Register

## 14.8.5.3.2.17.1 EPWM\_DBFED Register (Offset = 22h) [reset = 0h]

Dead-Band Generator Falling Edge Delay Count Register

Return to Summary Table

## Table 14-19022. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 0022h         |
| EPWM1           | 2301 0022h         |
| EPWM2           | 2302 0022h         |

## Figure 14-9406. EPWM\_DBFED Name Register

|   15 |   14 | 13        | 12   |   11 |   10 | 9   |   8 |
|------|------|-----------|------|------|------|-----|-----|
|      |      | RESERVED1 |      |      |      | DEL |     |
|      |      | R         |      |      |      | R/W |     |
|      |      | 0h        |      |      |      | 0h  |     |
|    7 |    6 | 5         | 4    |    3 |    2 | 1   |   0 |
|      |      |           | DEL  |      |      |     |     |
|      |      |           | R/W  |      |      |     |     |
|      |      |           | 0h   |      |      |     |     |

## Table 14-19023. EPWM\_DBFED Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                             |
|-------|-----------|--------|---------|-----------------------------------------|
| 15:10 | RESERVED1 | R      | 0h      | Reserved                                |
| 9:0   | DEL       | R/W    | 0h      | Falling Edge Delay Count 10 bit counter |

<!-- image -->

<!-- image -->

## 14.8.5.3.2.18 EPWM\_TZSEL Register

## 14.8.5.3.2.18.1 EPWM\_TZSEL Register (Offset = 24h) [reset = 0h]

Trip Zone Select Register

Return to Summary Table

## Table 14-19024. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 0024h         |
| EPWM1           | 2301 0024h         |
| EPWM2           | 2302 0024h         |

## Figure 14-9407. EPWM\_TZSEL Name Register

| 15    | 14   | 13   | 12   | 11   | 10   | 9    | 8    |
|-------|------|------|------|------|------|------|------|
| OSHTN |      |      |      |      |      |      |      |
| R/W   | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h    | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |
| 7     | 6    | 5    | 4    | 3    | 2    | 1    | 0    |
| CBCN  | CBCN | CBCN | CBCN | CBCN | CBCN | CBCN | CBCN |
| R/W   | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  | R/W  |
| 0h    | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   | 0h   |

## Table 14-19025. EPWM\_TZSEL Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:8  | OSHTN   | R/W    | 0h      | Trip-zone n [TZn] select One-Shot [OSHT] trip-zone enable/disable When any of the enabled pins go low, a one-shot trip event occurs for this ePWM module When the event occurs, the action defined in the TZCTL register is taken on the EPWMxA and EPWMxB outputs The one-shot trip condition remains latched until you clear the condition via the TZCLR register 0h Disable TZn as a one-shot trip source for this EPWM module 1h Enable TZn as a one-shot trip source for this EPWM module   |
| 7:0   | CBCN    | R/W    | 0h      | Trip-zone n [TZn] select Cycle-by-Cycle [CBC] trip-zone enable/ disable When any of the enabled pins go low, a cycle-by-cycle trip event occurs for this ePWM module When the event occurs, the action defined in the TZCTL register is taken on the EPWMxA and EPWMxB outputs A cycle-by-cycle trip condition is automatically cleared when the time-base counter reaches zero 0h Disable TZn as a CBC trip source for this EPWM module 1h Enable TZn as a CBC trip source for this EPWM module |

## 14.8.5.3.2.19 EPWM\_TZCTL Register

## 14.8.5.3.2.19.1 EPWM\_TZCTL Register (Offset = 28h) [reset = 0h]

Trip Zone Control Register

Return to Summary Table

## Table 14-19026. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 0028h         |
| EPWM1           | 2301 0028h         |
| EPWM2           | 2302 0028h         |

## Figure 14-9408. EPWM\_TZCTL Name Register

| 15         | 14        | 13        | 12           | 11        | 10        | 9          | 8         |
|------------|-----------|-----------|--------------|-----------|-----------|------------|-----------|
| RESERVED1  | RESERVED1 | RESERVED1 | RESERVED1    | RESERVED1 | RESERVED1 | RESERVED1  | RESERVED1 |
| 5          | 5         | 5         | 5            | 5         | 5         | 5          | 5         |
| 7 6 4 R 0h | 3         | 2         | 1 TZB R/W 0h | 0         | RESERVED1 | TZA R/W 0h |           |

## Table 14-19027. EPWM\_TZCTL Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                    |
|-------|-----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:4  | RESERVED1 | R      | 0h      | Reserved                                                                                                                                                                                                                                                                                                       |
| 3:2   | TZB       | R/W    | 0h      | When a trip event occurs the following action is taken on output EPWMxB Which trip-zone pins can cause an event is defined in the TZSEL register 0h High impedance (EPWMxB = High-impedance state) 1h Force EPWMxB to a high state 2h Force EPWMxB to a low state                                              |
| 1:0   | TZA       | R/W    | 0h      | When a trip event occurs the following action is taken on output EPWMxA Which trip-zone pins can cause an event is defined in the TZSEL register 0h High impedance (EPWMxA = High-impedance state) 1h Force EPWMxA to a high state 2h Force EPWMxA to a low state 3h Do nothing, no action is taken on EPWMxA. |

<!-- image -->

<!-- image -->

## 14.8.5.3.2.20 EPWM\_TZEINT Register

## 14.8.5.3.2.20.1 EPWM\_TZEINT Register (Offset = 2Ah) [reset = 0h]

Trip Zone Enable Interrupt Register

Return to Summary Table

## Table 14-19028. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 002Ah         |
| EPWM1           | 2301 002Ah         |
| EPWM2           | 2302 002Ah         |

## Figure 14-9409. EPWM\_TZEINT Name Register

| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
|           |           | RESERVED1 |           |           | OST       | CBC       | RESERVED2 |
|           |           | R         |           |           | R/W       | R/W       | R         |
|           |           | 0h        |           |           | 0h        | 0h        | 0h        |

## Table 14-19029. EPWM\_TZEINT Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                              |
|-------|-----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:3  | RESERVED1 | R      | 0h      | Reserved                                                                                                                                                                                 |
| 2     | OST       | R/W    | 0h      | Trip-zone One-Shot Interrupt Enable 0h Disable one-shot interrupt generation 1h Enable Interrupt generation a one-shot trip event will cause a EPWMxTZINT interrupt.                     |
| 1     | CBC       | R/W    | 0h      | Trip-zone Cycle-by-Cycle Interrupt Enable 0h Disable cycle-by-cycle interrupt generation 1h Enable interrupt generation a cycle-by- cycle trip event will cause an EPWMxTZINT interrupt. |
| 0     | RESERVED2 | R      | 0h      | Reserved                                                                                                                                                                                 |

## 14.8.5.3.2.21 EPWM\_TZFLG Register

## 14.8.5.3.2.21.1 EPWM\_TZFLG Register (Offset = 2Ch) [reset = 0h]

Trip Zone Flag Register

Return to Summary Table

## Table 14-19030. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 002Ch         |
| EPWM1           | 2301 002Ch         |
| EPWM2           | 2302 002Ch         |

## Figure 14-9410. EPWM\_TZFLG Name Register

| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
|           |           | RESERVED1 |           |           | OST       | CBC       | INT       |
|           |           | R         |           |           | R         | R         | R         |
|           |           | 0h        |           |           | 0h        | 0h        | 0h        |

## Table 14-19031. EPWM\_TZFLG Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|-------|-----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:3  | RESERVED1 | R      | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| 2     | OST       | R      | 0h      | Latched Status Flag for A One-Shot Trip Event 0h No one-shot trip event has occurred 1h Indicates a trip event has occurred on a pin selected as a one-shot trip source. This bit is cleared by writing the appropriate value to the EPWM_TZCLR register.                                                                                                                                                                                                                                                                                      |
| 1     | CBC       | R      | 0h      | Latched Status Flag for Cycle-By-Cycle Trip Event 0h No cycle-by-cycle trip event has occurred 1h Indicates a trip event has occurred on a pin selected as a cycle-by-cycle trip source. The EPWM_TZFLG[1] CBC bit will remain set until it is manually cleared by the user. If the cycle-by-cycle trip event is still present when the CBC bit is cleared, then CBC will be immediately set again. The specified condition on the pins is automatically cleared when the EPWM time-base counter reaches zero (EPWM_TBCNT[15-0] TBCNT = 0000h) |
| 0     | INT       | R      | 0h      | Latched Trip Interrupt Status Flag 0h Indicates no interrupt has been generated 1h Indicates an EPWMxTZINT interrupt was generated because of a trip condition. No further EPWMxTZINT interrupts will be generated until this flag is cleared. If the interrupt flag is cleared when either CBC or OST is set, then another interrupt pulse will be generated. Clearing all flag bits will prevent further interrupts. This bit is cleared by writing the appropriate value to the EPWM_TZCLR register.                                        |

<!-- image -->

<!-- image -->

## 14.8.5.3.2.22 EPWM\_TZCLR Register

## 14.8.5.3.2.22.1 EPWM\_TZCLR Register (Offset = 2Eh) [reset = 0h]

Trip Zone Clear Register

Return to Summary Table

## Table 14-19032. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 002Eh         |
| EPWM1           | 2301 002Eh         |
| EPWM2           | 2302 002Eh         |

## Figure 14-9411. EPWM\_TZCLR Name Register

| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
|           |           | RESERVED1 |           |           | OST       | CBC       | INT       |
|           |           | R         |           |           | R/W       | R/W       | R/W       |
|           |           | 0h        |           |           | 0h        | 0h        | 0h        |

## Table 14-19033. EPWM\_TZCLR Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                     |
|-------|-----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:3  | RESERVED1 | R      | 0h      | Reserved                                                                                                                                        |
| 2     | OST       | R/W    | 0h      | Clear Flag for One-Shot Trip [OST] Latch 0h Has no effect. Always reads back a 0h 1h Clears this Trip (set) condition                           |
| 1     | CBC       | R/W    | 0h      | Clear Flag for Cycle-By-Cycle [CBC] Trip Latch 0h Has no effect. Always reads back a 0h 1h Clears this Trip (set) condition                     |
| 0     | INT       | R/W    | 0h      | Global Interrupt Clear Flag 0h Has no effect. Always reads back a 0h 1h Clears the trip-interrupt flag for this EPWM module (EPWM_TZFLG[0] INT) |

## 14.8.5.3.2.23 EPWM\_TZFRC Register

## 14.8.5.3.2.23.1 EPWM\_TZFRC Register (Offset = 30h) [reset = 0h]

Trip Zone Force Register

Return to Summary Table

## Table 14-19034. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 0030h         |
| EPWM1           | 2301 0030h         |
| EPWM2           | 2302 0030h         |

## Figure 14-9412. EPWM\_TZFRC Name Register

| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
|           |           | RESERVED1 |           |           | OST       | CBC       | RESERVED2 |
|           |           | R         |           |           | R/W       | R/W       | R         |
|           |           | 0h        |           |           | 0h        | 0h        | 0h        |

## Table 14-19035. EPWM\_TZFRC Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                               |
|-------|-----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------|
| 15:3  | RESERVED1 | R      | 0h      | Reserved                                                                                                                                  |
| 2     | OST       | R/W    | 0h      | Force a One-Shot Trip Event via Software 0h Writing of 0h 1h Forces a one-shot trip event and sets the EPWM_TZFLG[2] OST bit.             |
| 1     | CBC       | R/W    | 0h      | Force a Cycle-by-Cycle Trip Event via Software 0h Writing of 0h 1h Forces a cycle-by-cycle trip event and sets the EPWM_TZFLG[1] CBC bit. |
| 0     | RESERVED2 | R      | 0h      | Reserved                                                                                                                                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.3.2.24 EPWM\_ETSEL Register

## 14.8.5.3.2.24.1 EPWM\_ETSEL Register (Offset = 32h) [reset = 0h]

Event Trigger Selection Register

Return to Summary Table

## Table 14-19036. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 0032h         |
| EPWM1           | 2301 0032h         |
| EPWM2           | 2302 0032h         |

## Figure 14-9413. EPWM\_ETSEL Name Register

| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | INTEN     | INTSEL    | INTSEL    | INTSEL    |
| R         | R         | R         | R         | R/W       | R/W       | R/W       | R/W       |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-19037. EPWM\_ETSEL Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
|-------|-----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:4  | RESERVED1 | R      | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| 3     | INTEN     | R/W    | 0h      | Enable ePWM Interrupt [EPWMx_INT] Generation 0h Disable EPWMx_INT generation 1h Enable EPWMx_INT generation                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 2:0   | INTSEL    | R/W    | 0h      | ePWM Interrupt [EPWMx_INT] Selection Options 0h Reserved 1h Enable event time-base counter equal to zero. (EPWM_TBCNT = 0000h) 2h Enable event time-base counter equal to period (EPWM_TBCNT = EPWM_TBPRD) 3h Reserved 4h Enable event time-base counter equal to CMPA when the timer is incrementing 5h Enable event time-base counter equal to CMPA when the timer is decrementing 6h Enable event time-base counter equal to CMPB when the timer is incrementing 7h Enable event time-base counter equal to CMPB when the timer is decrementing |

## 14.8.5.3.2.25 EPWM\_ETPS Register

## 14.8.5.3.2.25.1 EPWM\_ETPS Register (Offset = 34h) [reset = 0h]

Event Trigger Pre-Scale Register

Return to Summary Table

## Table 14-19038. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 0034h         |
| EPWM1           | 2301 0034h         |
| EPWM2           | 2302 0034h         |

## Figure 14-9414. EPWM\_ETPS Name Register

| 15         | 14        | 13        | 12            | 11        | 10        | 9             | 8         |
|------------|-----------|-----------|---------------|-----------|-----------|---------------|-----------|
| RESERVED1  | RESERVED1 | RESERVED1 | RESERVED1     | RESERVED1 | RESERVED1 | RESERVED1     | RESERVED1 |
| 5          | 5         | 5         | 5             | 5         | 5         | 5             | 5         |
| 7 6 4 R 0h | 3         | 2         | 1 INTCNT R 0h | 0         | RESERVED1 | INTPRD R/W 0h |           |

## Table 14-19039. EPWM\_ETPS Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:4  | RESERVED1 | R      | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| 3:2   | INTCNT    | R      | 0h      | ePWM Interrupt Event [EPWMx_INT] Counter Register These bits indicate how many selected ETSEL[INTSEL] events have occurred These bits are automatically cleared when an interrupt pulse is generated If interrupts are disabled, ETSEL[INT] = 0 or the interrupt flag is set, ETFLG[INT] = 1, the counter will stop counting events when it reaches the period value ETPS[INTCNT] = ETPS[INTPRD] 0h No events have occurred 1h 1 event has occurred 2h 2 events have occurred 3h 3 events have occurred |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19039. EPWM\_ETPS Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1:0   | INTPRD  | R/W    | 0h      | ePWM Interrupt [EPWMx_INT] Period Select These bits determine how many selected ETSEL[INTSEL] events need to occur before an interrupt is generated To be generated, the interrupt must be enabled [ETSEL[INT] = 1] If the interrupt status flag is set from a previous interrupt [ETFLG[INT] = 1] then no interrupt will be generated until the flag is cleared via the ETCLR[INT] bit This allows for one interrupt to be pending while another is still being serviced Once the interrupt is generated, the ETPS[INTCNT] bits will automatically be cleared Writing a INTPRD value that is the same as the current counter value will trigger an interrupt if it is enabled and the status flag is clear Writing a INTPRD value that is less than the current counter value will result in an undefined state If a counter event occurs at the same instant as a new zero or non-zero INTPRD value is written, the counter is incremented 0h Disable the interrupt event counter. No interrupt will be generated and the EPWM_ETFRC[0] INT bit is ignored. 1h Generate an interrupt on the first event INTCNT = 0b01 (first event) 2h Generate interrupt on the EPWM_ETPS[3-2] INTCNT = 0b10 (second event) 3h Generate interrupt on the EPWM_ETPS[3-2] INTCNT = 0b11 (third event) |

## 14.8.5.3.2.26 EPWM\_ETFLG Register

## 14.8.5.3.2.26.1 EPWM\_ETFLG Register (Offset = 36h) [reset = 0h]

Event Trigger Flag Register

Return to Summary Table

## Table 14-19040. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 0036h         |
| EPWM1           | 2301 0036h         |
| EPWM2           | 2302 0036h         |

## Figure 14-9415. EPWM\_ETFLG Name Register

| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | INT       |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-19041. EPWM\_ETFLG Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                   |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:1  | RESERVED1 | R      | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                      |
| 0     | INT       | R      | 0h      | Latched ePWM Interrupt [EPWMx_INT] Status Flag 0h Indicates no event occurred. 1h Indicates that an EPWMx interrupt (EWPMx_INT) was generated. No further interrupts will be generated until the flag bit is cleared. Up to one interrupt can be pending while the EPWM_ETFLG[0] INT bit is still set. If an interrupt is pending, it will not be generated until after the EPWM_ETFLG[0] INT bit is cleared. |

<!-- image -->

<!-- image -->

## 14.8.5.3.2.27 EPWM\_ETCLR Register

## 14.8.5.3.2.27.1 EPWM\_ETCLR Register (Offset = 38h) [reset = 0h]

Event Trigger Clear Register

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 0038h         |
| EPWM1           | 2301 0038h         |
| EPWM2           | 2302 0038h         |

## Table 14-19042. Instance Table

## Figure 14-9416. EPWM\_ETCLR Name Register

| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | INT       |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-19043. EPWM\_ETCLR Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                               |
|-------|-----------|--------|---------|-------------------------------------------|
| 15:1  | RESERVED1 | R      | 0h      | Reserved                                  |
| 0     | INT       | R      | 0h      | ePWM Interrupt [EPWMx_INT] Flag Clear Bit |

## 14.8.5.3.2.28 EPWM\_ETFRC Register

## 14.8.5.3.2.28.1 EPWM\_ETFRC Register (Offset = 3Ah) [reset = 0h]

Event Trigger Force Register

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 003Ah         |
| EPWM1           | 2301 003Ah         |
| EPWM2           | 2302 003Ah         |

## Table 14-19044. Instance Table

## Figure 14-9417. EPWM\_ETFRC Name Register

| 15        | 14        | 13        | 12        | 11        | 10        | 9         | 8         |
|-----------|-----------|-----------|-----------|-----------|-----------|-----------|-----------|
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |
| 7         | 6         | 5         | 4         | 3         | 2         | 1         | 0         |
| RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | RESERVED1 | INT       |
| R         | R         | R         | R         | R         | R         | R         | R         |
| 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        | 0h        |

## Table 14-19045. EPWM\_ETFRC Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                            |
|-------|-----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:1  | RESERVED1 | R      | 0h      | Reserved                                                                                                                                                                                                                                                                                               |
| 0     | INT       | R      | 0h      | INT Force Bit The interrupt will only be generated if the event is enabled in the ETSEL register The INT flag bit will be set regardless 0h Writing a 0 has no effect. Always reads back a 0h 1h Writing 1 clears the EPWM_ETFLG[0] INT flag bit and enable further interrupts pulses to be generated. |

<!-- image -->

<!-- image -->

## 14.8.5.3.2.29 EPWM\_PCCTL Register

## 14.8.5.3.2.29.1 EPWM\_PCCTL Register (Offset = 3Ch) [reset = 0h]

PWM Chopper Control Register

Return to Summary Table

## Table 14-19046. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 003Ch         |
| EPWM1           | 2301 003Ch         |
| EPWM2           | 2302 003Ch         |

## Figure 14-9418. EPWM\_PCCTL Name Register

|   15 | 14      | 13        |   12 | 11      |   10 | 9       | 8     |
|------|---------|-----------|------|---------|------|---------|-------|
|      |         | RESERVED1 |      |         |      | CHPDUTY |       |
|      |         | R         |      |         |      | R/W     |       |
|      |         | 0h        |      |         |      | 0h      |       |
|    7 | 6       | 5         |    4 | 3       |    2 | 1       | 0     |
|      | CHPFREQ |           |      | OSHTWTH |      |         | CHPEN |
|      | R/W     |           |      | R/W     |      |         | R/W   |
|      | 0h      |           |      | 0h      |      |         | 0h    |

## Table 14-19047. EPWM\_PCCTL Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                     |
|-------|-----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:11 | RESERVED1 | R      | 0h      | Reserved                                                                                                                                                                                        |
| 10:8  | CHPDUTY   | R/W    | 0h      | Chopping Clock Duty Cycle 0h Duty = 1/8 (12.5%) 1h Duty = 2/8 (25.0%) 2h Duty = 3/8 (37.5%) 3h Duty = 4/8 (50.0%) 4h Duty = 5/8 (62.5%) 5h Duty = 6/8 (75.0%) 6h Duty = 7/8 (87.5%) 7h Reserved |
| 7:5   | CHPFREQ   | R/W    | 0h      | Chopping Clock Frequency 0h Divide by 1 (no prescale) 1h Divide by 2 2h Divide by 3 3h Divide by 4 4h Divide by 5 5h Divide by 6 6h Divide by 7 7h Divide by 8                                  |
| 4:1   | OSHTWTH   | R/W    | 0h      | One-Shot Pulse Width 0h 1 - SYSCLKOUT/8 wide 1h 2 - SYSCLKOUT/8 wide 2h 3 - SYSCLKOUT/8 wide 3h 4 - SYSCLKOUT/8 wide 3h 4 - SYSCLKOUT/8 wide                                                    |
| 0     | CHPEN     | R/W    | 0h      | PWM-chopping Enable 0h Disable (bypass) PWM chopping function 1h Enable chopping function                                                                                                       |

## 14.8.5.3.2.30 EPWM\_PID Register

## 14.8.5.3.2.30.1 EPWM\_PID Register (Offset = 5Ch) [reset = 44D10903h]

EHRPWM Peripheral ID Register. The IP revision register is used by software to track features, bugs, and compatibility.

Return to Summary Table

Table 14-19048. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EPWM0           | 2300 005Ch         |
| EPWM1           | 2301 005Ch         |
| EPWM2           | 2302 005Ch         |

Figure 14-9419. EPWM\_PID Name Register

| 31     | 30     | 29        | 28        | 27      | 26      | 25      | 24      |
|--------|--------|-----------|-----------|---------|---------|---------|---------|
| SCHEME | SCHEME | RESERVED1 | RESERVED1 | FUNC    | FUNC    | FUNC    | FUNC    |
| R      | R      | R         | R         | R       | R       | R       | R       |
| 1h     | 1h     | 0h        | 0h        | 4D1h    | 4D1h    | 4D1h    | 4D1h    |
| 23     | 22     | 21        | 20        | 19      | 18      | 17      | 16      |
| FUNC   | FUNC   | FUNC      | FUNC      | FUNC    | FUNC    | FUNC    | FUNC    |
| R      | R      | R         | R         | R       | R       | R       | R       |
| 4D1h   | 4D1h   | 4D1h      | 4D1h      | 4D1h    | 4D1h    | 4D1h    | 4D1h    |
| 15     | 14     | 13        | 12        | 11      | 10      | 9       | 8       |
|        |        | R_RTL     |           |         |         | X_MAJOR |         |
|        |        | R         |           |         |         | R       |         |
|        |        | 1h        |           |         |         | 1h      |         |
| 7      | 6      | 5         | 4         | 3       | 2       | 1       | 0       |
| CUSTOM | CUSTOM | Y_MINOR   | Y_MINOR   | Y_MINOR | Y_MINOR | Y_MINOR | Y_MINOR |
| R      | R      | R         | R         | R       | R       | R       | R       |
| 0h     | 0h     | 3h        | 3h        | 3h      | 3h      | 3h      | 3h      |

## Table 14-19049. EPWM\_PID Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                            |
|-------|-----------|--------|---------|--------------------------------------------------------|
| 31:30 | SCHEME    | R      | 1h      | Used to distinguish between the old scheme and current |
| 29:28 | RESERVED1 | R      | 0h      | Reserved                                               |
| 27:16 | FUNC      | R      | 4D1h    | FUNC                                                   |
| 15:11 | R_RTL     | R      | 1h      | RTL version [R], maintained by IP design owner         |
| 10:8  | X_MAJOR   | R      | 1h      | Major revision [X]                                     |
| 7:6   | CUSTOM    | R      | 0h      | CUSTOM                                                 |
| 5:0   | Y_MINOR   | R      | 3h      | Minor revision [Y]                                     |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.4 EQEP

## EQEP

14.8.5.4.1 EQEP Summaries

## EQEP Summaries

Table 14-19050. EQEP Registers, Base Address=2320 0000h, Length=256

| Offset   |   Length | Register Name      | EQEP0 Physical Address   | EQEP1 Physical Address   | EQEP2 Physical Address   |
|----------|----------|--------------------|--------------------------|--------------------------|--------------------------|
| 0h       |       32 | EQEP_QPOSCNT       | 2320 0000h               | 2321 0000h               | 2322 0000h               |
| 4h       |       32 | EQEP_QPOSINIT      | 2320 0004h               | 2321 0004h               | 2322 0004h               |
| 8h       |       32 | EQEP_QPOSMAX       | 2320 0008h               | 2321 0008h               | 2322 0008h               |
| Ch       |       32 | EQEP_QPOSCMP       | 2320 000Ch               | 2321 000Ch               | 2322 000Ch               |
| 10h      |       32 | EQEP_QPOSILAT      | 2320 0010h               | 2321 0010h               | 2322 0010h               |
| 14h      |       32 | EQEP_QPOSSLAT      | 2320 0014h               | 2321 0014h               | 2322 0014h               |
| 18h      |       32 | EQEP_QPOSLAT       | 2320 0018h               | 2321 0018h               | 2322 0018h               |
| 1Ch      |       32 | EQEP_QUTMR         | 2320 001Ch               | 2321 001Ch               | 2322 001Ch               |
| 20h      |       32 | EQEP_QUPRD         | 2320 0020h               | 2321 0020h               | 2322 0020h               |
| 24h      |       16 | EQEP_QWDTMR        | 2320 0024h               | 2321 0024h               | 2322 0024h               |
| 26h      |       16 | EQEP_QWDPRD        | 2320 0026h               | 2321 0026h               | 2322 0026h               |
| 28h      |       16 | EQEP_QDECCTL_TYPE2 | 2320 0028h               | 2321 0028h               | 2322 0028h               |
| 2Ah      |       16 | EQEP_QEPCTL        | 2320 002Ah               | 2321 002Ah               | 2322 002Ah               |
| 2Ch      |       16 | EQEP_QCAPCTL       | 2320 002Ch               | 2321 002Ch               | 2322 002Ch               |
| 2Eh      |       16 | EQEP_QPOSCTL       | 2320 002Eh               | 2321 002Eh               | 2322 002Eh               |
| 30h      |       16 | EQEP_QEINT_TYPE1   | 2320 0030h               | 2321 0030h               | 2322 0030h               |
| 32h      |       16 | EQEP_QFLG_TYPE1    | 2320 0032h               | 2321 0032h               | 2322 0032h               |
| 34h      |       16 | EQEP_QCLR_TYPE1    | 2320 0034h               | 2321 0034h               | 2322 0034h               |
| 36h      |       16 | EQEP_QFRC_TYPE1    | 2320 0036h               | 2321 0036h               | 2322 0036h               |
| 38h      |       16 | EQEP_QEPSTS_TYPE1  | 2320 0038h               | 2321 0038h               | 2322 0038h               |
| 3Ah      |       16 | EQEP_QCTMR         | 2320 003Ah               | 2321 003Ah               | 2322 003Ah               |
| 3Ch      |       16 | EQEP_QCPRD         | 2320 003Ch               | 2321 003Ch               | 2322 003Ch               |
| 3Eh      |       16 | EQEP_QCTMRLAT      | 2320 003Eh               | 2321 003Eh               | 2322 003Eh               |
| 40h      |       16 | EQEP_QCPRDLAT      | 2320 0040h               | 2321 0040h               | 2322 0040h               |
| 42h      |       16 | EQEP_RESERVED_1_J  | 2320 0042h + formula     | 2321 0042h + formula     | 2322 0042h + formula     |
| 5Ch      |       32 | EQEP_PID           | 2320 005Ch               | 2321 005Ch               | 2322 005Ch               |
| 60h      |       32 | EQEP_REV_TYPE2     | 2320 0060h               | 2321 0060h               | 2322 0060h               |
| 64h      |       32 | EQEP_QEPSTROBESEL  | 2320 0064h               | 2321 0064h               | 2322 0064h               |
| 68h      |       32 | EQEP_QMACTRL       | 2320 0068h               | 2321 0068h               | 2322 0068h               |
| 6Ch      |       32 | EQEP_QEPSRCSEL     | 2320 006Ch               | 2321 006Ch               | 2322 006Ch               |
| 70h      |       16 | EQEP_RESERVED_2_J  | 2320 0070h + formula     | 2321 0070h + formula     | 2322 0070h + formula     |

14.8.5.4.2 EQEP Registers

## EQEP Registers

## 14.8.5.4.2.1 EQEP\_QPOSCNT Register

## 14.8.5.4.2.1.1 EQEP\_QPOSCNT Register (Offset = 0h) [reset = 0h]

Position Counter

Return to Summary Table

## Table 14-19051. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 0000h         |
| EQEP1           | 2321 0000h         |
| EQEP2           | 2322 0000h         |

## Figure 14-9420. EQEP\_QPOSCNT Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| QPOSCNT | QPOSCNT | QPOSCNT | QPOSCNT | QPOSCNT | QPOSCNT | QPOSCNT | QPOSCNT |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| QPOSCNT | QPOSCNT | QPOSCNT | QPOSCNT | QPOSCNT | QPOSCNT | QPOSCNT | QPOSCNT |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| QPOSCNT | QPOSCNT | QPOSCNT | QPOSCNT | QPOSCNT | QPOSCNT | QPOSCNT | QPOSCNT |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| QPOSCNT | QPOSCNT | QPOSCNT | QPOSCNT | QPOSCNT | QPOSCNT | QPOSCNT | QPOSCNT |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-19052. EQEP\_QPOSCNT Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | QPOSCNT | R/W    | 0h      | Position Counter This 32-bit position counter register counts up/down on every eQEP pulse based on direction input. This counter acts as a position integrator whose count value is proportional to position from a give reference point. This Register acts as a Read ONLY register while counter is counting up/down. Reset Source: vbus_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.8.5.4.2.2 EQEP\_QPOSINIT Register

## 14.8.5.4.2.2.1 EQEP\_QPOSINIT Register (Offset = 4h) [reset = 0h]

Position Counter Init

Return to Summary Table

## Table 14-19053. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 0004h         |
| EQEP1           | 2321 0004h         |
| EQEP2           | 2322 0004h         |

## Figure 14-9421. EQEP\_QPOSINIT Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| QPOSINIT | QPOSINIT | QPOSINIT | QPOSINIT | QPOSINIT | QPOSINIT | QPOSINIT | QPOSINIT |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| QPOSINIT | QPOSINIT | QPOSINIT | QPOSINIT | QPOSINIT | QPOSINIT | QPOSINIT | QPOSINIT |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| QPOSINIT | QPOSINIT | QPOSINIT | QPOSINIT | QPOSINIT | QPOSINIT | QPOSINIT | QPOSINIT |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| QPOSINIT | QPOSINIT | QPOSINIT | QPOSINIT | QPOSINIT | QPOSINIT | QPOSINIT | QPOSINIT |
| R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      | R/W      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19054. EQEP\_QPOSINIT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                        |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | QPOSINIT | R/W    | 0h      | Position Counter Init This register contains the position value that is used to initialize the position counter based on external strobe or index event. The position counter can be initialized through software. Writes to this register should always be full 32-bit writes. Reset Source: vbus_rst_mod_g_rst_n |

## 14.8.5.4.2.3 EQEP\_QPOSMAX Register

## 14.8.5.4.2.3.1 EQEP\_QPOSMAX Register (Offset = 8h) [reset = 0h]

Maximum Position Count

Return to Summary Table

## Table 14-19055. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 0008h         |
| EQEP1           | 2321 0008h         |
| EQEP2           | 2322 0008h         |

## Figure 14-9422. EQEP\_QPOSMAX Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| QPOSMAX | QPOSMAX | QPOSMAX | QPOSMAX | QPOSMAX | QPOSMAX | QPOSMAX | QPOSMAX |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| QPOSMAX | QPOSMAX | QPOSMAX | QPOSMAX | QPOSMAX | QPOSMAX | QPOSMAX | QPOSMAX |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| QPOSMAX | QPOSMAX | QPOSMAX | QPOSMAX | QPOSMAX | QPOSMAX | QPOSMAX | QPOSMAX |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| QPOSMAX | QPOSMAX | QPOSMAX | QPOSMAX | QPOSMAX | QPOSMAX | QPOSMAX | QPOSMAX |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-19056. EQEP\_QPOSMAX Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                       |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | QPOSMAX | R/W    | 0h      | Maximum Position Count This register contains the maximum position counter value. Writes to this register should always be full 32-bit writes. Reset Source: vbus_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.8.5.4.2.4 EQEP\_QPOSCMP Register

## 14.8.5.4.2.4.1 EQEP\_QPOSCMP Register (Offset = Ch) [reset = 0h]

Position Compare

Return to Summary Table

## Table 14-19057. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 000Ch         |
| EQEP1           | 2321 000Ch         |
| EQEP2           | 2322 000Ch         |

## Figure 14-9423. EQEP\_QPOSCMP Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| QPOSCMP | QPOSCMP | QPOSCMP | QPOSCMP | QPOSCMP | QPOSCMP | QPOSCMP | QPOSCMP |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| QPOSCMP | QPOSCMP | QPOSCMP | QPOSCMP | QPOSCMP | QPOSCMP | QPOSCMP | QPOSCMP |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| QPOSCMP | QPOSCMP | QPOSCMP | QPOSCMP | QPOSCMP | QPOSCMP | QPOSCMP | QPOSCMP |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| QPOSCMP | QPOSCMP | QPOSCMP | QPOSCMP | QPOSCMP | QPOSCMP | QPOSCMP | QPOSCMP |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-19058. EQEP\_QPOSCMP Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | QPOSCMP | R/W    | 0h      | Position Compare The position-compare value in this register is compared with the position counter [QPOSCNT] to generate sync output and/or interrupt on compare match. Reset Source: vbus_rst_mod_g_rst_n |

## 14.8.5.4.2.5 EQEP\_QPOSILAT Register

## 14.8.5.4.2.5.1 EQEP\_QPOSILAT Register (Offset = 10h) [reset = 0h]

Index Position Latch

Return to Summary Table

## Table 14-19059. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 0010h         |
| EQEP1           | 2321 0010h         |
| EQEP2           | 2322 0010h         |

## Figure 14-9424. EQEP\_QPOSILAT Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| QPOSILAT | QPOSILAT | QPOSILAT | QPOSILAT | QPOSILAT | QPOSILAT | QPOSILAT | QPOSILAT |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| QPOSILAT | QPOSILAT | QPOSILAT | QPOSILAT | QPOSILAT | QPOSILAT | QPOSILAT | QPOSILAT |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| QPOSILAT | QPOSILAT | QPOSILAT | QPOSILAT | QPOSILAT | QPOSILAT | QPOSILAT | QPOSILAT |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| QPOSILAT | QPOSILAT | QPOSILAT | QPOSILAT | QPOSILAT | QPOSILAT | QPOSILAT | QPOSILAT |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19060. EQEP\_QPOSILAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                            |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | QPOSILAT | R      | 0h      | Index Position Latch The position-counter value is latched into this register on an index event as defined by the QEPCTL[IEL] bits. Reset Source: vbus_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.8.5.4.2.6 EQEP\_QPOSSLAT Register

## 14.8.5.4.2.6.1 EQEP\_QPOSSLAT Register (Offset = 14h) [reset = 0h]

Strobe Position Latch

Return to Summary Table

## Table 14-19061. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 0014h         |
| EQEP1           | 2321 0014h         |
| EQEP2           | 2322 0014h         |

## Figure 14-9425. EQEP\_QPOSSLAT Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| QPOSSLAT | QPOSSLAT | QPOSSLAT | QPOSSLAT | QPOSSLAT | QPOSSLAT | QPOSSLAT | QPOSSLAT |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| QPOSSLAT | QPOSSLAT | QPOSSLAT | QPOSSLAT | QPOSSLAT | QPOSSLAT | QPOSSLAT | QPOSSLAT |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| QPOSSLAT | QPOSSLAT | QPOSSLAT | QPOSSLAT | QPOSSLAT | QPOSSLAT | QPOSSLAT | QPOSSLAT |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| QPOSSLAT | QPOSSLAT | QPOSSLAT | QPOSSLAT | QPOSSLAT | QPOSSLAT | QPOSSLAT | QPOSSLAT |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19062. EQEP\_QPOSSLAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                             |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | QPOSSLAT | R      | 0h      | Strobe Position Latch The position-counter value is latched into this register on a strobe event as defined by the QEPCTL[SEL] bits. Reset Source: vbus_rst_mod_g_rst_n |

## 14.8.5.4.2.7 EQEP\_QPOSLAT Register

## 14.8.5.4.2.7.1 EQEP\_QPOSLAT Register (Offset = 18h) [reset = 0h]

Position Latch

Return to Summary Table

## Table 14-19063. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 0018h         |
| EQEP1           | 2321 0018h         |
| EQEP2           | 2322 0018h         |

## Figure 14-9426. EQEP\_QPOSLAT Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| QPOSLAT | QPOSLAT | QPOSLAT | QPOSLAT | QPOSLAT | QPOSLAT | QPOSLAT | QPOSLAT |
| R       | R       | R       | R       | R       | R       | R       | R       |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| QPOSLAT | QPOSLAT | QPOSLAT | QPOSLAT | QPOSLAT | QPOSLAT | QPOSLAT | QPOSLAT |
| R       | R       | R       | R       | R       | R       | R       | R       |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| QPOSLAT | QPOSLAT | QPOSLAT | QPOSLAT | QPOSLAT | QPOSLAT | QPOSLAT | QPOSLAT |
| R       | R       | R       | R       | R       | R       | R       | R       |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| QPOSLAT | QPOSLAT | QPOSLAT | QPOSLAT | QPOSLAT | QPOSLAT | QPOSLAT | QPOSLAT |
| R       | R       | R       | R       | R       | R       | R       | R       |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-19064. EQEP\_QPOSLAT Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                          |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | QPOSLAT | R      | 0h      | Position Latch The position-counter value is latched into this register on a unit time out event. Reset Source: vbus_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.8.5.4.2.8 EQEP\_QUTMR Register

## 14.8.5.4.2.8.1 EQEP\_QUTMR Register (Offset = 1Ch) [reset = 0h]

QEP Unit Timer

Return to Summary Table

## Table 14-19065. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 001Ch         |
| EQEP1           | 2321 001Ch         |
| EQEP2           | 2322 001Ch         |

## Figure 14-9427. EQEP\_QUTMR Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| QUTMR | QUTMR | QUTMR | QUTMR | QUTMR | QUTMR | QUTMR | QUTMR |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| QUTMR | QUTMR | QUTMR | QUTMR | QUTMR | QUTMR | QUTMR | QUTMR |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| QUTMR | QUTMR | QUTMR | QUTMR | QUTMR | QUTMR | QUTMR | QUTMR |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| QUTMR | QUTMR | QUTMR | QUTMR | QUTMR | QUTMR | QUTMR | QUTMR |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-19066. EQEP\_QUTMR Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                |
|-------|---------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | QUTMR   | R/W    | 0h      | QEP Unit Timer This register acts as time base for unit time event generation. When this timer value matches the unit time period value a unit time event is generated. Reset Source: vbus_rst_mod_g_rst_n |

## 14.8.5.4.2.9 EQEP\_QUPRD Register

## 14.8.5.4.2.9.1 EQEP\_QUPRD Register (Offset = 20h) [reset = 0h]

QEP Unit Period

Return to Summary Table

## Table 14-19067. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 0020h         |
| EQEP1           | 2321 0020h         |
| EQEP2           | 2322 0020h         |

## Figure 14-9428. EQEP\_QUPRD Name Register

| 31    | 30    | 29    | 28    | 27    | 26    | 25    | 24    |
|-------|-------|-------|-------|-------|-------|-------|-------|
| QUPRD | QUPRD | QUPRD | QUPRD | QUPRD | QUPRD | QUPRD | QUPRD |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 23    | 22    | 21    | 20    | 19    | 18    | 17    | 16    |
| QUPRD | QUPRD | QUPRD | QUPRD | QUPRD | QUPRD | QUPRD | QUPRD |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
| QUPRD | QUPRD | QUPRD | QUPRD | QUPRD | QUPRD | QUPRD | QUPRD |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| QUPRD | QUPRD | QUPRD | QUPRD | QUPRD | QUPRD | QUPRD | QUPRD |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-19068. EQEP\_QUPRD Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                    |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:0  | QUPRD   | R/W    | 0h      | QEP Unit Period This register contains the period count for the unit timer to generate periodic unit time events. These events latch the eQEP position information at periodic intervals and optionally generate an interrupt. Writes to this register should always be full 32-bit writes. Reset Source: vbus_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.8.5.4.2.10 EQEP\_QWDTMR Register

## 14.8.5.4.2.10.1 EQEP\_QWDTMR Register (Offset = 24h) [reset = 0h]

QEP Watchdog Timer

Return to Summary Table

## Table 14-19069. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 0024h         |
| EQEP1           | 2321 0024h         |
| EQEP2           | 2322 0024h         |

## Figure 14-9429. EQEP\_QWDTMR Name Register

| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
|--------|--------|--------|--------|--------|--------|--------|--------|
| QWDTMR | QWDTMR | QWDTMR | QWDTMR | QWDTMR | QWDTMR | QWDTMR | QWDTMR |
| R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| QWDTMR | QWDTMR | QWDTMR | QWDTMR | QWDTMR | QWDTMR | QWDTMR | QWDTMR |
| R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-19070. EQEP\_QWDTMR Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                     |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:0  | QWDTMR  | R/W    | 0h      | QEP Watchdog Timer This register acts as time base for the watchdog to detect motor stalls. When this timer value matches with the watchdog's period value a watchdog timeout interrupt is generated. This register is reset upon edge transition in quadrature-clock indicating the motion. Reset Source: vbus_rst_mod_g_rst_n |

## 14.8.5.4.2.11 EQEP\_QWDPRD Register

## 14.8.5.4.2.11.1 EQEP\_QWDPRD Register (Offset = 26h) [reset = 0h]

QEP Watchdog Period

Return to Summary Table

## Table 14-19071. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 0026h         |
| EQEP1           | 2321 0026h         |
| EQEP2           | 2322 0026h         |

## Figure 14-9430. EQEP\_QWDPRD Name Register

| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
|--------|--------|--------|--------|--------|--------|--------|--------|
| QWDPRD | QWDPRD | QWDPRD | QWDPRD | QWDPRD | QWDPRD | QWDPRD | QWDPRD |
| R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| QWDPRD | QWDPRD | QWDPRD | QWDPRD | QWDPRD | QWDPRD | QWDPRD | QWDPRD |
| R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-19072. EQEP\_QWDPRD Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                           |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:0  | QWDPRD  | R/W    | 0h      | QEP Watchdog Period This register contains the time-out count for the eQEP peripheral watch dog timer. When the watchdog timer value matches the watchdog period value, a watchdog timeout interrupt is generated. Reset Source: vbus_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.4.2.12 EQEP\_QDECCTL\_TYPE2 Register

## 14.8.5.4.2.12.1 EQEP\_QDECCTL\_TYPE2 Register (Offset = 28h) [reset = 0h]

Quadrature Decoder Control

Return to Summary Table

## Table 14-19073. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 0028h         |
| EQEP1           | 2321 0028h         |
| EQEP2           | 2322 0028h         |

## Figure 14-9431. EQEP\_QDECCTL\_TYPE2 Name Register

| 15   | 14   | 13   | 12         | 11         | 10         | 9          | 8      |
|------|------|------|------------|------------|------------|------------|--------|
| QSRC | QSRC | SOEN | SPSEL      | XCR        | SWAP       | IGATE      | QAP    |
| R/W  | R/W  | R/W  | R/W        | R/W        | R/W        | R/W        | R/W    |
| 0h   | 0h   | 0h   | 0h         | 0h         | 0h         | 0h         | 0h     |
| 7    | 6    | 5    | 4          | 3          | 2          | 1          | 0      |
| QBP  | QIP  | QSP  | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | QIDIRE |
| R/W  | R/W  | R/W  | R          | R          | R          | R          | R/W    |
| 0h   | 0h   | 0h   | 0h         | 0h         | 0h         | 0h         | 0h     |

## Table 14-19074. EQEP\_QDECCTL\_TYPE2 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                   |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:14 | QSRC    | R/W    | 0h      | Position-counter source selection Reset Source: vbus_rst_mod_g_rst_n                                                                                          |
| 13    | SOEN    | R/W    | 0h      | Sync output-enable Reset Source: vbus_rst_mod_g_rst_n 0 Disable position-compare sync output 1 Enable position-compare sync output                            |
| 12    | SPSEL   | R/W    | 0h      | Sync output pin selection Reset Source: vbus_rst_mod_g_rst_n 0 Index pin is used for sync output 1 Strobe pin is used for sync output                         |
| 11    | XCR     | R/W    | 0h      | External Clock Rate Reset Source: vbus_rst_mod_g_rst_n 0 2x resolution: Count the rising/falling edge 1 1x resolution: Count the rising edge only             |
| 10    | SWAP    | R/W    | 0h      | CLK/DIR Signal Source for Position Counter Reset Source: vbus_rst_mod_g_rst_n 0 Quadrature-clock inputs are not swapped 1 Quadrature-clock inputs are swapped |
| 9     | IGATE   | R/W    | 0h      | Index pulse gating option Reset Source: vbus_rst_mod_g_rst_n 0 Disable gating of Index pulse 1 Gate the index pin with strobe                                 |

<!-- image -->

## Table 14-19074. EQEP\_QDECCTL\_TYPE2 Register Field Descriptions (continued)

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                 |
|-------|------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 8     | QAP        | R/W    | 0h      | QEPA input polarity Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Negates QEPA input                                                                     |
| 7     | QBP        | R/W    | 0h      | QEPB input polarity Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Negates QEPB input                                                                     |
| 6     | QIP        | R/W    | 0h      | QEPI input polarity Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Negates QEPI input                                                                     |
| 5     | QSP        | R/W    | 0h      | QEPS input polarity Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Negates QEPS input                                                                     |
| 4:1   | RESERVED_1 | R      | 0h      | Reserved                                                                                                                                                    |
| 0     | QIDIRE     | R/W    | 0h      | 0 - Compatible mode, Behavior same as existing devices 1 - Enhancement for Direction change during Index will be enabled Reset Source: vbus_rst_mod_g_rst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.5.4.2.13 EQEP\_QEPCTL Register

## 14.8.5.4.2.13.1 EQEP\_QEPCTL Register (Offset = 2Ah) [reset = 0h]

QEP Control

Return to Summary Table

## Table 14-19075. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 002Ah         |
| EQEP1           | 2321 002Ah         |
| EQEP2           | 2322 002Ah         |

## Figure 14-9432. EQEP\_QEPCTL Name Register

| 15        | 14        | 13   | 12   | 11   | 10   | 9   | 8   |
|-----------|-----------|------|------|------|------|-----|-----|
| FREE_SOFT | FREE_SOFT | PCRM | PCRM | SEI  | SEI  | IEI | IEI |
| R/W       | R/W       | R/W  | R/W  | R/W  | R/W  | R/W | R/W |
| 0h        | 0h        | 0h   | 0h   | 0h   | 0h   | 0h  | 0h  |
| 7         | 6         | 5    | 4    | 3    | 2    | 1   | 0   |
| SWI       | SEL       | IEL  | IEL  | QPEN | QCLM | UTE | WDE |
| R/W       | R/W       | R/W  | R/W  | R/W  | R/W  | R/W | R/W |
| 0h        | 0h        | 0h   | 0h   | 0h   | 0h   | 0h  | 0h  |

## Table 14-19076. EQEP\_QEPCTL Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:14 | FREE_SOFT | R/W    | 0h      | Emulation mode Reset Source: vbus_rst_mod_g_rst_n 0 QPOSCNT behavior Position counter stops immediately on emulation suspend 0h (R/W) = QWDTMR behavior Watchdog counter stops immediately 0h (R/W) = QUTMR behavior Unit timer stops immediately 0h (R/W) = QCTMR behavior Capture Timer stops immediately 1 QPOSCNT behavior Position counter continues to count until the rollover 1h (R/W) = QWDTMR behavior Watchdog counter counts until WD period match roll over 1h (R/W) = QUTMR behavior Unit timer counts until period rollover 1h (R/W) = QCTMR behavior Capture Timer counts until next unit period event 2 QPOSCNT behavior Position counter is unaffected by emulation suspend 2h (R/W) = QWDTMR behavior Watchdog counter is unaffected by emulation suspend 2h (R/W) = QUTMR behavior Unit timer is unaffected by emulation suspend 2h (R/W) = QCTMR behavior Capture Timer is unaffected by emulation suspend |
| 13:12 | PCRM      | R/W    | 0h      | Postion counter reset Reset Source: vbus_rst_mod_g_rst_n 0 Position counter reset on an index event 1 Position counter reset on the maximum position 2 Position counter reset on the first index event 3 Position counter reset on a unit time event                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19076. EQEP\_QEPCTL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 11:10 | SEI     | R/W    | 0h      | Strobe event initialization of position counter Reset Source: vbus_rst_mod_g_rst_n 0 Does nothing (action disabled) 1 Does nothing (action disabled) 2 Initializes the position counter on rising edge of the QEPS signal 3 Clockwise Direction: Initializes the position counter on the rising edge of QEPS strobe Counter Clockwise Direction: Initializes the position counter on the falling edge of QEPS strobe                                                                                                    |
| 9:8   | IEI     | R/W    | 0h      | Index event init of position count Reset Source: vbus_rst_mod_g_rst_n 0 Do nothing (action disabled) 1 Do nothing (action disabled) 2 Initializes the position counter on the rising edge of the QEPI signal (QPOSCNT = QPOSINIT) 3 Initializes the position counter on the falling edge of QEPI signal (QPOSCNT = QPOSINIT)                                                                                                                                                                                            |
| 7     | SWI     | R/W    | 0h      | Software init position counter Reset Source: vbus_rst_mod_g_rst_n 0 Do nothing (action disabled) 1 Initialize position counter (QPOSCNT=QPOSINIT). This bit is not cleared automatically                                                                                                                                                                                                                                                                                                                                |
| 6     | SEL     | R/W    | 0h      | Strobe event latch of position counter Reset Source: vbus_rst_mod_g_rst_n 0 The position counter is latched on the rising edge of QEPS strobe (QPOSSLAT = POSCCNT). Latching on the falling edge can be done by inverting the strobe input using the QSP bit in the QDECCTL register                                                                                                                                                                                                                                    |
| 5:4   | IEL     | R/W    | 0h      | Index event latch of position counter [software index marker] Reset Source: vbus_rst_mod_g_rst_n 0 Reserved 1 Latches position counter on rising edge of the index signal 2 Latches position counter on falling edge of the index signal 3 Software index marker. Latches the position counter and quadrature direction flag on index event marker. The position counter is latched to the QPOSILAT register and the direction flag is latched in the QEPSTS[QDLF] bit. This mode is useful for software index marking. |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19076. EQEP\_QEPCTL Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                      |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     3 | QPEN    | R/W    | 0h      | Quadrature position counter enable/software reset Reset Source: vbus_rst_mod_g_rst_n 0 Reset the eQEP peripheral internal operating flags/read-only registers. Control/configuration registers are not disturbed by a software reset. When QPEN is disabled, some flags in the QFLAG register do not show value as 0 and show the actual state of that flag. 1 eQEP position counter is enabled  |
|     2 | QCLM    | R/W    | 0h      | QEP capture latch mode Reset Source: vbus_rst_mod_g_rst_n 0 Latch on position counter read by CPU. Capture timer and capture period values are latched into QCTMRLAT and QCPRDLAT registers when CPU reads the QPOSCNT register. 1 Latch on unit time out. Position counter, capture timer and capture period values are latched into QPOSLAT, QCTMRLAT and QCPRDLAT registers on unit time out. |
|     1 | UTE     | R/W    | 0h      | QEP unit timer enable Reset Source: vbus_rst_mod_g_rst_n 0 Disable eQEP unit timer 1 Enable unit timer                                                                                                                                                                                                                                                                                           |
|     0 | WDE     | R/W    | 0h      | QEP watchdog enable Reset Source: vbus_rst_mod_g_rst_n 0 Disable the eQEP watchdog timer 1 Enable the eQEP watchdog timer                                                                                                                                                                                                                                                                        |

<!-- image -->

## 14.8.5.4.2.14 EQEP\_QCAPCTL Register

## 14.8.5.4.2.14.1 EQEP\_QCAPCTL Register (Offset = 2Ch) [reset = 0h]

Qaudrature Capture Control

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 002Ch         |
| EQEP1           | 2321 002Ch         |
| EQEP2           | 2322 002Ch         |

## Table 14-19077. Instance Table

## Figure 14-9433. EQEP\_QCAPCTL Name Register

| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
|------------|------------|------------|------------|------------|------------|------------|------------|
| CEN        | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 |
| R/W        | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| RESERVED_1 | CCPS       | CCPS       | CCPS       | UPPS       | UPPS       | UPPS       | UPPS       |
| R          | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-19078. EQEP\_QCAPCTL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                        |
|-------|------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15    | CEN        | R/W    | 0h      | Enable eQEP capture Reset Source: vbus_rst_mod_g_rst_n 0 eQEP capture unit is disabled 1 eQEP capture unit is enabled                                                                                                                                              |
| 14:7  | RESERVED_1 | R      | 0h      | Reserved                                                                                                                                                                                                                                                           |
| 6:4   | CCPS       | R/W    | 0h      | eQEP capture timer clock prescaler Reset Source: vbus_rst_mod_g_rst_n 0 CAPCLK = SYSCLKOUT/1 1 CAPCLK = SYSCLKOUT/2 2 CAPCLK = SYSCLKOUT/4 3 CAPCLK = SYSCLKOUT/8 4 CAPCLK = SYSCLKOUT/16 5 CAPCLK = SYSCLKOUT/32 6 CAPCLK = SYSCLKOUT/64 7 CAPCLK = SYSCLKOUT/128 |

<!-- image -->

## Table 14-19078. EQEP\_QCAPCTL Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                               |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 3:0   | UPPS    | R/W    | 0h      | Unit position event prescaler Reset Source: vbus_rst_mod_g_rst_n 0 UPEVNT = QCLK/1 1 UPEVNT = QCLK/2 2 UPEVNT = QCLK/4 3 UPEVNT = QCLK/8 4 UPEVNT = QCLK/16 5 UPEVNT = QCLK/32 6 UPEVNT = QCLK/64 7 UPEVNT = QCLK/128 8 UPEVNT = QCLK/256 9 UPEVNT = QCLK/512 10 UPEVNT = QCLK/1024 11 UPEVNT = QCLK/2048 12 Reserved 13 Reserved 14 Reserved 15 Reserved |

<!-- image -->

## 14.8.5.4.2.15 EQEP\_QPOSCTL Register

## 14.8.5.4.2.15.1 EQEP\_QPOSCTL Register (Offset = 2Eh) [reset = 0h]

Position Compare Control

Return to Summary Table

## Table 14-19079. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 002Eh         |
| EQEP1           | 2321 002Eh         |
| EQEP2           | 2322 002Eh         |

## Figure 14-9434. EQEP\_QPOSCTL Name Register

| 15     | 14     | 13    | 12    | 11    | 10    | 9     | 8     |
|--------|--------|-------|-------|-------|-------|-------|-------|
| PCSHDW | PCLOAD | PCPOL | PCE   |       |       | PCSPW |       |
| R/W    | R/W    | R/W   | R/W   |       |       | R/W   |       |
| 0h     | 0h     | 0h    | 0h    |       |       | 0h    |       |
| 7      | 6      | 5     | 4     | 3     | 2     | 1     | 0     |
| PCSPW  | PCSPW  | PCSPW | PCSPW | PCSPW | PCSPW | PCSPW | PCSPW |
| R/W    | R/W    | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h     | 0h     | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-19080. EQEP\_QPOSCTL Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                                                               |
|-------|---------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15    | PCSHDW  | R/W    | 0h      | Position compare of shadow enable Reset Source: vbus_rst_mod_g_rst_n 0 Shadow disabled, load Immediate 1 Shadow enabled                                                   |
| 14    | PCLOAD  | R/W    | 0h      | Position compare of shadow load Reset Source: vbus_rst_mod_g_rst_n 0 Load on QPOSCNT = 0 1 Load when QPOSCNT = QPOSCMP                                                    |
| 13    | PCPOL   | R/W    | 0h      | Polarity of sync output Reset Source: vbus_rst_mod_g_rst_n 0 Active HIGH pulse output 1 Active LOW pulse output                                                           |
| 12    | PCE     | R/W    | 0h      | Position compare enable/disable Reset Source: vbus_rst_mod_g_rst_n 0 Disable position compare unit 1 Enable position compare unit                                         |
| 11:0  | PCSPW   | R/W    | 0h      | Select-position-compare sync output pulse width Reset Source: vbus_rst_mod_g_rst_n 0 1 * 4 * SYSCLKOUT cycles 1 2 * 4 * SYSCLKOUT cycles 4095 4096 * 4 * SYSCLKOUT cycles |

## 14.8.5.4.2.16 EQEP\_QEINT\_TYPE1 Register

## 14.8.5.4.2.16.1 EQEP\_QEINT\_TYPE1 Register (Offset = 30h) [reset = 0h]

QEP Interrupt Control

Return to Summary Table

## Table 14-19081. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 0030h         |
| EQEP1           | 2321 0030h         |
| EQEP2           | 2322 0030h         |

## Figure 14-9435. EQEP\_QEINT\_TYPE1 Name Register

| 15   | 14         | 13   | 12   | 11   | 10   | 9   | 8          |
|------|------------|------|------|------|------|-----|------------|
|      | RESERVED_2 |      | QMAE | UTO  | IEL  | SEL | PCM        |
|      | R          |      | R/W  | R/W  | R/W  | R/W | R/W        |
|      | 0h         |      | 0h   | 0h   | 0h   | 0h  | 0h         |
| 7    | 6          | 5    | 4    | 3    | 2    | 1   | 0          |
| PCR  | PCO        | PCU  | WTO  | QDC  | QPE  | PCE | RESERVED_1 |
| R/W  | R/W        | R/W  | R/W  | R/W  | R/W  | R/W | R          |
| 0h   | 0h         | 0h   | 0h   | 0h   | 0h   | 0h  | 0h         |

## Table 14-19082. EQEP\_QEINT\_TYPE1 Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                               |
|-------|------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------|
| 15:13 | RESERVED_2 | R      | 0h      | Reserved                                                                                                                  |
| 12    | QMAE       | R/W    | 0h      | QMA Error Interrupt enable Reset Source: vbus_rst_mod_g_rst_n 0 Interrupt is disabled 1 Interrupt is enabled              |
| 11    | UTO        | R/W    | 0h      | Unit time out interrupt enable Reset Source: vbus_rst_mod_g_rst_n 0 Interrupt is disabled 1 Interrupt is enabled          |
| 10    | IEL        | R/W    | 0h      | Index event latch interrupt enable Reset Source: vbus_rst_mod_g_rst_n 0 Interrupt is disabled 1 Interrupt is enabled      |
| 9     | SEL        | R/W    | 0h      | Strobe event latch interrupt enable Reset Source: vbus_rst_mod_g_rst_n 0 Interrupt is disabled 1 Interrupt is enabled     |
| 8     | PCM        | R/W    | 0h      | Position-compare match interrupt enable Reset Source: vbus_rst_mod_g_rst_n 0 Interrupt is disabled 1 Interrupt is enabled |
| 7     | PCR        | R/W    | 0h      | Position-compare ready interrupt enable Reset Source: vbus_rst_mod_g_rst_n 0 Interrupt is disabled 1 Interrupt is enabled |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19082. EQEP\_QEINT\_TYPE1 Register Field Descriptions (continued)

|   Bit | Field      | Type   | Reset   | Description                                                                                                                    |
|-------|------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------|
|     6 | PCO        | R/W    | 0h      | Position counter overflow interrupt enable Reset Source: vbus_rst_mod_g_rst_n 0 Interrupt is disabled 1 Interrupt is enabled   |
|     5 | PCU        | R/W    | 0h      | Position counter underflow interrupt enable Reset Source: vbus_rst_mod_g_rst_n 0 Interrupt is disabled 1 Interrupt is enabled  |
|     4 | WTO        | R/W    | 0h      | Watchdog time out interrupt enable Reset Source: vbus_rst_mod_g_rst_n 0 Interrupt is disabled 1 Interrupt is enabled           |
|     3 | QDC        | R/W    | 0h      | Quadrature direction change interrupt enable Reset Source: vbus_rst_mod_g_rst_n 0 Interrupt is disabled 1 Interrupt is enabled |
|     2 | QPE        | R/W    | 0h      | Quadrature phase error interrupt enable Reset Source: vbus_rst_mod_g_rst_n 0 Interrupt is disabled 1 Interrupt is enabled      |
|     1 | PCE        | R/W    | 0h      | Position counter error interrupt enable Reset Source: vbus_rst_mod_g_rst_n 0 Interrupt is disabled 1 Interrupt is enabled      |
|     0 | RESERVED_1 | R      | 0h      | Reserved                                                                                                                       |

## 14.8.5.4.2.17 EQEP\_QFLG\_TYPE1 Register

## 14.8.5.4.2.17.1 EQEP\_QFLG\_TYPE1 Register (Offset = 32h) [reset = 0h]

QEP Interrupt Flag

Return to Summary Table

## Table 14-19083. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 0032h         |
| EQEP1           | 2321 0032h         |
| EQEP2           | 2322 0032h         |

## Figure 14-9436. EQEP\_QFLG\_TYPE1 Name Register

| 15         | 14         | 13         | 12   | 11   | 10   | 9   | 8   |
|------------|------------|------------|------|------|------|-----|-----|
| RESERVED_1 | RESERVED_1 | RESERVED_1 | QMAE | UTO  | IEL  | SEL | PCM |
| R          | R          | R          | R    | R    | R    | R   | R   |
| 0h         | 0h         | 0h         | 0h   | 0h   | 0h   | 0h  | 0h  |
| 7          | 6          | 5          | 4    | 3    | 2    | 1   | 0   |
| PCR        | PCO        | PCU        | WTO  | QDC  | PHE  | PCE | INT |
| R          | R          | R          | R    | R    | R    | R   | R   |
| 0h         | 0h         | 0h         | 0h   | 0h   | 0h   | 0h  | 0h  |

## Table 14-19084. EQEP\_QFLG\_TYPE1 Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                            |
|-------|------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:13 | RESERVED_1 | R      | 0h      | Reserved                                                                                                                                               |
| 12    | QMAE       | R      | 0h      | QMA Error interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No interrupt generated 1 Interrupt was generated                                         |
| 11    | UTO        | R      | 0h      | Unit time out interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No interrupt generated 1 Set by eQEP unit timer period match                         |
| 10    | IEL        | R      | 0h      | Index event latch interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No interrupt generated 1 This bit is set after latching the QPOSCNT to QPOSILAT  |
| 9     | SEL        | R      | 0h      | Strobe event latch interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No interrupt generated 1 This bit is set after latching the QPOSCNT to QPOSSLAT |
| 8     | PCM        | R      | 0h      | eQEP compare match event interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No interrupt generated 1 This bit is set on position-compare match        |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19084. EQEP\_QFLG\_TYPE1 Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|---------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     7 | PCR     | R      | 0h      | Position-compare ready interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No interrupt generated 1 This bit is set after transferring the shadow register value to the active position compare register |
|     6 | PCO     | R      | 0h      | Position counter overflow interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No interrupt generated 1 This bit is set on position counter overflow.                                                     |
|     5 | PCU     | R      | 0h      | Position counter underflow interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No interrupt generated 1 This bit is set on position counter underflow.                                                   |
|     4 | WTO     | R      | 0h      | Watchdog timeout interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No interrupt generated                                                                                                              |
|     3 | QDC     | R      | 0h      | Quadrature direction change interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No interrupt generated 1 Interrupt was generated                                                                         |
|     2 | PHE     | R      | 0h      | Quadrature phase error interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No interrupt generated 1 Set on simultaneous transition of QEPA and QEPB                                                      |
|     1 | PCE     | R      | 0h      | Position counter error interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No interrupt generated 1 Position counter error                                                                               |
|     0 | INT     | R      | 0h      | Global interrupt status flag Reset Source: vbus_rst_mod_g_rst_n 0 No interrupt generated 1 Interrupt was generated                                                                                       |

## 14.8.5.4.2.18 EQEP\_QCLR\_TYPE1 Register

## 14.8.5.4.2.18.1 EQEP\_QCLR\_TYPE1 Register (Offset = 34h) [reset = 0h]

QEP Interrupt Clear

Return to Summary Table

## Table 14-19085. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 0034h         |
| EQEP1           | 2321 0034h         |
| EQEP2           | 2322 0034h         |

## Figure 14-9437. EQEP\_QCLR\_TYPE1 Name Register

| 15         | 14         | 13         | 12   | 11   | 10   | 9   | 8   |
|------------|------------|------------|------|------|------|-----|-----|
| RESERVED_1 | RESERVED_1 | RESERVED_1 | QMAE | UTO  | IEL  | SEL | PCM |
| R          | R          | R          | R/W  | R/W  | R/W  | R/W | R/W |
| 0h         | 0h         | 0h         | 0h   | 0h   | 0h   | 0h  | 0h  |
| 7          | 6          | 5          | 4    | 3    | 2    | 1   | 0   |
| PCR        | PCO        | PCU        | WTO  | QDC  | PHE  | PCE | INT |
| R/W        | R/W        | R/W        | R/W  | R/W  | R/W  | R/W | R/W |
| 0h         | 0h         | 0h         | 0h   | 0h   | 0h   | 0h  | 0h  |

## Table 14-19086. EQEP\_QCLR\_TYPE1 Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                              |
|-------|------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------|
| 15:13 | RESERVED_1 | R      | 0h      | Reserved                                                                                                                 |
| 12    | QMAE       | R/W    | 0h      | Clear QMA Error interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Clears the interrupt flag                |
| 11    | UTO        | R/W    | 0h      | Clear unit time out interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Clears the interrupt flag            |
| 10    | IEL        | R/W    | 0h      | Clear index event latch interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Clears the interrupt flag        |
| 9     | SEL        | R/W    | 0h      | Clear strobe event latch interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Clears the interrupt flag       |
| 8     | PCM        | R/W    | 0h      | Clear eQEP compare match event interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Clears the interrupt flag |
| 7     | PCR        | R/W    | 0h      | Clear position-compare ready interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Clears the interrupt flag   |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19086. EQEP\_QCLR\_TYPE1 Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                 |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------|
|     6 | PCO     | R/W    | 0h      | Clear position counter overflow interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Clears the interrupt flag   |
|     5 | PCU     | R/W    | 0h      | Clear position counter underflow interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Clears the interrupt flag  |
|     4 | WTO     | R/W    | 0h      | Clear watchdog timeout interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Clears the interrupt flag            |
|     3 | QDC     | R/W    | 0h      | Clear quadrature direction change interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Clears the interrupt flag |
|     2 | PHE     | R/W    | 0h      | Clear quadrature phase error interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Clears the interrupt flag      |
|     1 | PCE     | R/W    | 0h      | Clear position counter error interrupt flag Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Clears the interrupt flag      |
|     0 | INT     | R/W    | 0h      | Global interrupt clear flag Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Clears the interrupt flag                      |

## 14.8.5.4.2.19 EQEP\_QFRC\_TYPE1 Register

## 14.8.5.4.2.19.1 EQEP\_QFRC\_TYPE1 Register (Offset = 36h) [reset = 0h]

QEP Interrupt Force

Return to Summary Table

## Table 14-19087. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 0036h         |
| EQEP1           | 2321 0036h         |
| EQEP2           | 2322 0036h         |

## Figure 14-9438. EQEP\_QFRC\_TYPE1 Name Register

| 15   | 14         | 13   | 12   | 11   | 10   | 9   | 8          |
|------|------------|------|------|------|------|-----|------------|
|      | RESERVED_2 |      | QMAE | UTO  | IEL  | SEL | PCM        |
|      | R          |      | R/W  | R/W  | R/W  | R/W | R/W        |
|      | 0h         |      | 0h   | 0h   | 0h   | 0h  | 0h         |
| 7    | 6          | 5    | 4    | 3    | 2    | 1   | 0          |
| PCR  | PCO        | PCU  | WTO  | QDC  | PHE  | PCE | RESERVED_1 |
| R/W  | R/W        | R/W  | R/W  | R/W  | R/W  | R/W | R          |
| 0h   | 0h         | 0h   | 0h   | 0h   | 0h   | 0h  | 0h         |

## Table 14-19088. EQEP\_QFRC\_TYPE1 Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                 |
|-------|------------|--------|---------|-------------------------------------------------------------------------------------------------------------|
| 15:13 | RESERVED_2 | R      | 0h      | Reserved                                                                                                    |
| 12    | QMAE       | R/W    | 0h      | Force QMA error interrupt Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Force the interrupt              |
| 11    | UTO        | R/W    | 0h      | Force unit time out interrupt Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Force the interrupt          |
| 10    | IEL        | R/W    | 0h      | Force index event latch interrupt Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Force the interrupt      |
| 9     | SEL        | R/W    | 0h      | Force strobe event latch interrupt Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Force the interrupt     |
| 8     | PCM        | R/W    | 0h      | Force position-compare match interrupt Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Force the interrupt |
| 7     | PCR        | R/W    | 0h      | Force position-compare ready interrupt Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Force the interrupt |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19088. EQEP\_QFRC\_TYPE1 Register Field Descriptions (continued)

|   Bit | Field      | Type   | Reset   | Description                                                                                                      |
|-------|------------|--------|---------|------------------------------------------------------------------------------------------------------------------|
|     6 | PCO        | R/W    | 0h      | Force position counter overflow interrupt Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Force the interrupt   |
|     5 | PCU        | R/W    | 0h      | Force position counter underflow interrupt Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Force the interrupt  |
|     4 | WTO        | R/W    | 0h      | Force watchdog time out interrupt Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Force the interrupt           |
|     3 | QDC        | R/W    | 0h      | Force quadrature direction change interrupt Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Force the interrupt |
|     2 | PHE        | R/W    | 0h      | Force quadrature phase error interrupt Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Force the interrupt      |
|     1 | PCE        | R/W    | 0h      | Force position counter error interrupt Reset Source: vbus_rst_mod_g_rst_n 0 No effect 1 Force the interrupt      |
|     0 | RESERVED_1 | R      | 0h      | Reserved                                                                                                         |

## 14.8.5.4.2.20 EQEP\_QEPSTS\_TYPE1 Register

## 14.8.5.4.2.20.1 EQEP\_QEPSTS\_TYPE1 Register (Offset = 38h) [reset = 80h]

QEP Status

Return to Summary Table

## Table 14-19089. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 0038h         |
| EQEP1           | 2321 0038h         |
| EQEP2           | 2322 0038h         |

## Figure 14-9439. EQEP\_QEPSTS\_TYPE1 Name Register

| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| UPEVNT     | FIDF       | QDF        | QDLF       | COEF       | CDEF       | FIMF       | PCEF       |
| R/W        | R          | R          | R          | R/W        | R/W        | R/W        | R          |
| 1h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-19090. EQEP\_QEPSTS\_TYPE1 Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                                                                |
|-------|------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:8  | RESERVED_1 | R      | 0h      | Reserved                                                                                                                                                                                                                                                                                   |
| 7     | UPEVNT     | R/W    | 1h      | Unit position event flag Reset Source: vbus_rst_mod_g_rst_n 0 No unit position event detected 1 Unit position event detected. Write 1 to clear                                                                                                                                             |
| 6     | FIDF       | R      | 0h      | Direction on the first index marker Status of the direction is latched on the first index event marker. Reset Source: vbus_rst_mod_g_rst_n 0 Counter-clockwise rotation (or reverse movement) on the first index event 1 Clockwise rotation (or forward movement) on the first index event |
| 5     | QDF        | R      | 0h      | Quadrature direction flag Reset Source: vbus_rst_mod_g_rst_n 0 Counter-clockwise rotation (or reverse movement) 1 Clockwise rotation (or forward movement)                                                                                                                                 |
| 4     | QDLF       | R      | 0h      | eQEP direction latch flag Reset Source: vbus_rst_mod_g_rst_n 0 Counter-clockwise rotation (or reverse movement) on index event marker 1 Clockwise rotation (or forward movement) on index event marker                                                                                     |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19090. EQEP\_QEPSTS\_TYPE1 Register Field Descriptions (continued)

|   Bit | Field   | Type   | Reset   | Description                                                                                                                                                                                                       |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|     3 | COEF    | R/W    | 0h      | Capture overflow error flag Reset Source: vbus_rst_mod_g_rst_n 0 Overflow has not occurred. 1 Overflow occurred in eQEP Capture timer (QEPCTMR). This bit is cleared by writing a '1'.                            |
|     2 | CDEF    | R/W    | 0h      | Capture direction error flag Reset Source: vbus_rst_mod_g_rst_n 0 Capture direction error has not occurred. 1 Direction change occurred between the capture position event. This bit is cleared by writing a '1'. |
|     1 | FIMF    | R/W    | 0h      | First index marker flag Reset Source: vbus_rst_mod_g_rst_n 0 First index pulse has not occurred. 1 Set by first occurrence of index pulse. This bit is cleared by writing a '1'.                                  |
|     0 | PCEF    | R      | 0h      | Position counter error flag. This bit is not sticky and it is updated for every index event. Reset Source: vbus_rst_mod_g_rst_n 0 No error occurred during the last index transition 1 Position counter error     |

## 14.8.5.4.2.21 EQEP\_QCTMR Register

## 14.8.5.4.2.21.1 EQEP\_QCTMR Register (Offset = 3Ah) [reset = 0h]

QEP Capture Timer

Return to Summary Table

## Table 14-19091. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 003Ah         |
| EQEP1           | 2321 003Ah         |
| EQEP2           | 2322 003Ah         |

## Figure 14-9440. EQEP\_QCTMR Name Register

| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
|-------|-------|-------|-------|-------|-------|-------|-------|
| QCTMR | QCTMR | QCTMR | QCTMR | QCTMR | QCTMR | QCTMR | QCTMR |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| QCTMR | QCTMR | QCTMR | QCTMR | QCTMR | QCTMR | QCTMR | QCTMR |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-19092. EQEP\_QCTMR Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                             |
|-------|---------|--------|---------|---------------------------------------------------------|
| 15:0  | QCTMR   | R/W    | 0h      | This register provides time base for edge capture unit. |

<!-- image -->

<!-- image -->

## 14.8.5.4.2.22 EQEP\_QCPRD Register

## 14.8.5.4.2.22.1 EQEP\_QCPRD Register (Offset = 3Ch) [reset = 0h]

QEP Capture Period

Return to Summary Table

## Table 14-19093. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 003Ch         |
| EQEP1           | 2321 003Ch         |
| EQEP2           | 2322 003Ch         |

## Figure 14-9441. EQEP\_QCPRD Name Register

| 15    | 14    | 13    | 12    | 11    | 10    | 9     | 8     |
|-------|-------|-------|-------|-------|-------|-------|-------|
| QCPRD | QCPRD | QCPRD | QCPRD | QCPRD | QCPRD | QCPRD | QCPRD |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |
| 7     | 6     | 5     | 4     | 3     | 2     | 1     | 0     |
| QCPRD | QCPRD | QCPRD | QCPRD | QCPRD | QCPRD | QCPRD | QCPRD |
| R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   | R/W   |
| 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    | 0h    |

## Table 14-19094. EQEP\_QCPRD Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                    |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------|
| 15:0  | QCPRD   | R/W    | 0h      | This register holds the period count value between the last successive eQEP position events Reset Source: vbus_rst_mod_g_rst_n |

## 14.8.5.4.2.23 EQEP\_QCTMRLAT Register

## 14.8.5.4.2.23.1 EQEP\_QCTMRLAT Register (Offset = 3Eh) [reset = 0h]

QEP Capture Latch

Return to Summary Table

## Table 14-19095. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 003Eh         |
| EQEP1           | 2321 003Eh         |
| EQEP2           | 2322 003Eh         |

## Figure 14-9442. EQEP\_QCTMRLAT Name Register

| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
|----------|----------|----------|----------|----------|----------|----------|----------|
| QCTMRLAT | QCTMRLAT | QCTMRLAT | QCTMRLAT | QCTMRLAT | QCTMRLAT | QCTMRLAT | QCTMRLAT |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| QCTMRLAT | QCTMRLAT | QCTMRLAT | QCTMRLAT | QCTMRLAT | QCTMRLAT | QCTMRLAT | QCTMRLAT |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19096. EQEP\_QCTMRLAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                  |
|-------|----------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:0  | QCTMRLAT | R      | 0h      | The eQEP capture timer value can be latched into this register on two events viz., unit timeout event, Reading the eQEP position counter. Reset Source: vbus_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.8.5.4.2.24 EQEP\_QCPRDLAT Register

## 14.8.5.4.2.24.1 EQEP\_QCPRDLAT Register (Offset = 40h) [reset = 0h]

QEP Capture Period Latch

Return to Summary Table

## Table 14-19097. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 0040h         |
| EQEP1           | 2321 0040h         |
| EQEP2           | 2322 0040h         |

## Figure 14-9443. EQEP\_QCPRDLAT Name Register

| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
|----------|----------|----------|----------|----------|----------|----------|----------|
| QCPRDLAT | QCPRDLAT | QCPRDLAT | QCPRDLAT | QCPRDLAT | QCPRDLAT | QCPRDLAT | QCPRDLAT |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| QCPRDLAT | QCPRDLAT | QCPRDLAT | QCPRDLAT | QCPRDLAT | QCPRDLAT | QCPRDLAT | QCPRDLAT |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19098. EQEP\_QCPRDLAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                               |
|-------|----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 15:0  | QCPRDLAT | R      | 0h      | eQEP capture period value can be latched into this register on two events viz., unit timeout event, Reading the eQEP position counter. Reset Source: vbus_rst_mod_g_rst_n |

## 14.8.5.4.2.25 EQEP\_RESERVED\_1\_j Register

## 14.8.5.4.2.25.1 EQEP\_RESERVED\_1\_j Register (Offset = 42h) [reset = 0h]

Return to Summary Table

Table 14-19099. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| EQEP0           | 2320 0042h + formula |
| EQEP1           | 2321 0042h + formula |
| EQEP2           | 2322 0042h + formula |

## Figure 14-9444. EQEP\_RESERVED\_1\_j Name Register

| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19100. EQEP\_RESERVED\_1\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 15:0  | RESERVED | NONE   | 0h      | Reserved      |

<!-- image -->

<!-- image -->

## 14.8.5.4.2.26 EQEP\_PID Register

## 14.8.5.4.2.26.1 EQEP\_PID Register (Offset = 5Ch) [reset = 44D30200h]

Peripheral ID Register

Return to Summary Table

## Table 14-19101. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 005Ch         |
| EQEP1           | 2321 005Ch         |
| EQEP2           | 2322 005Ch         |

## Figure 14-9445. EQEP\_PID Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| SCHEME   | SCHEME   | RESERVED | RESERVED | FUNCTION | FUNCTION | FUNCTION | FUNCTION |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 1h       | 1h       | 0h       | 0h       | 4D3h     | 4D3h     | 4D3h     | 4D3h     |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| FUNCTION | FUNCTION | FUNCTION | FUNCTION | FUNCTION | FUNCTION | FUNCTION | FUNCTION |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 4D3h     | 4D3h     | 4D3h     | 4D3h     | 4D3h     | 4D3h     | 4D3h     | 4D3h     |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RTL      | RTL      | RTL      | RTL      | RTL      | MAJOR    | MAJOR    | MAJOR    |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 2h       | 2h       | 2h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| CUSTOM   | CUSTOM   | MINOR    | MINOR    | MINOR    | MINOR    | MINOR    | MINOR    |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19102. EQEP\_PID Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                        |
|-------|----------|--------|---------|------------------------------------|
| 31:30 | SCHEME   | R      | 1h      | Reset Source: vbus_rst_mod_g_rst_n |
| 29:28 | RESERVED | R      | 0h      |                                    |
| 27:16 | FUNCTION | R      | 4D3h    | Reset Source: vbus_rst_mod_g_rst_n |
| 15:11 | RTL      | R      | 0h      | Reset Source: vbus_rst_mod_g_rst_n |
| 10:8  | MAJOR    | R      | 2h      | Reset Source: vbus_rst_mod_g_rst_n |
| 7:6   | CUSTOM   | R      | 0h      | Reset Source: vbus_rst_mod_g_rst_n |
| 5:0   | MINOR    | R      | 0h      | Reset Source: vbus_rst_mod_g_rst_n |

## 14.8.5.4.2.27 EQEP\_REV\_TYPE2 Register

## 14.8.5.4.2.27.1 EQEP\_REV\_TYPE2 Register (Offset = 60h) [reset = 9h]

QEP Revision Number

Return to Summary Table

## Table 14-19103. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 0060h         |
| EQEP1           | 2321 0060h         |
| EQEP2           | 2322 0060h         |

## Figure 14-9446. EQEP\_REV\_TYPE2 Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| RESERVED_1 | RESERVED_1 |            | MINOR      |            |            | MAJOR      |            |
| R          | R          |            | R          |            |            | R          |            |
| 0h         | 0h         |            | 1h         |            |            | 1h         |            |

## Table 14-19104. EQEP\_REV\_TYPE2 Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                        |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------|
| 31:6  | RESERVED_1 | R      | 0h      | Reserved                                                                                           |
| 5:3   | MINOR      | R      | 1h      | This field specifies the Minor Revision number for the eQEP IP. Reset Source: vbus_rst_mod_g_rst_n |
| 2:0   | MAJOR      | R      | 1h      | This field specifies the Major Revision number for the eQEP IP. Reset Source: vbus_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.8.5.4.2.28 EQEP\_QEPSTROBESEL Register

## 14.8.5.4.2.28.1 EQEP\_QEPSTROBESEL Register (Offset = 64h) [reset = 0h]

QEP Strobe select register

Return to Summary Table

## Table 14-19105. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 0064h         |
| EQEP1           | 2321 0064h         |
| EQEP2           | 2322 0064h         |

## Figure 14-9447. EQEP\_QEPSTROBESEL Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | STROBESEL  | STROBESEL  |
| R          | R          | R          | R          | R          | R          | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-19106. EQEP\_QEPSTROBESEL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                            |
|-------|------------|--------|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:2  | RESERVED_1 | R      | 0h      | Reserved                                                                                                                                                                                                                                               |
| 1:0   | STROBESEL  | R/W    | 0h      | Strobe source select: Reset Source: vbus_rst_mod_g_rst_n 0 QEP Strobe after polarity mux 1 QEP Strobe after polarity mux. Same as QS_AFTER_POL_MUX 2 QEP Strobe after polarity mux ORed with ADCSOCA 3 QEP Strobe after polarity mux ORed with ADCSOCB |

## 14.8.5.4.2.29 EQEP\_QMACTRL Register

## 14.8.5.4.2.29.1 EQEP\_QMACTRL Register (Offset = 68h) [reset = 0h]

QMA Control register

Return to Summary Table

## Table 14-19107. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 0068h         |
| EQEP1           | 2321 0068h         |
| EQEP2           | 2322 0068h         |

## Figure 14-9448. EQEP\_QMACTRL Name Register

| 31         | 30         | 29              | 28         | 27         | 26         | 25         | 24         |
|------------|------------|-----------------|------------|------------|------------|------------|------------|
| RESERVED_1 | RESERVED_1 | RESERVED_1      | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 |
| 22         | 22         | 22              | 22         | 22         | 22         | 22         | 22         |
| 21         | 21         | 21              | 21         | 21         | 21         | 21         | 21         |
| 23 20 15   | 19         | 18 R 0h         | 17         | 16         | RESERVED_1 | 14         | 13         |
| 12         | 12         | 12              | 12         | 12         | 12         | 12         | 12         |
| 11         | 11         | 11              | 11         | 11         | 11         | 11         | 11         |
| 10         | 10         | 10              | 10         | 10         | 10         | 10         | 10         |
| 9 7        | 8          | RESERVED_1 R 0h | 6          | 5          | 4          | 3          | 2          |
| 1          | 1          | 1               | 1          | 1          | 1          | 1          | 1          |
| 0          | 0          | 0               | 0          | 0          | 0          | 0          | 0          |
| RESERVED_1 | RESERVED_1 | RESERVED_1      | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 |
| 0h 0h      |            |                 |            |            |            |            |            |

## Table 14-19108. EQEP\_QMACTRL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                                                        |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:3  | RESERVED_1 | R      | 0h      | Reserved                                                                                                                                                                                                                                           |
| 2:0   | MODE       | R/W    | 0h      | Select Mode for QMA mode: 000 : QMA Module is bypassed. 001 : QMA Mode-1 operation selected 010 : QMA Mode-2 operation selected 011 : QMA Module is bypassed [reserved] 1xx : QMA Module is bypassed [reserved] Reset Source: vbus_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.8.5.4.2.30 EQEP\_QEPSRCSEL Register

## 14.8.5.4.2.30.1 EQEP\_QEPSRCSEL Register (Offset = 6Ch) [reset = 0h]

QEP Source Select Register

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| EQEP0           | 2320 006Ch         |
| EQEP1           | 2321 006Ch         |
| EQEP2           | 2322 006Ch         |

## Table 14-19109. Instance Table

## Figure 14-9449. EQEP\_QEPSRCSEL Name Register

| 31         | 30         | 29         | 28             | 27         | 26         | 25         | 24         |
|------------|------------|------------|----------------|------------|------------|------------|------------|
| RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1     | RESERVED_1 | RESERVED_1 | RESERVED_1 | RESERVED_1 |
| 22         | 22         | 22         | 22             | 22         | 22         | 22         | 22         |
| 21         | 21         | 21         | 21             | 21         | 21         | 21         | 21         |
| 23 20 15   | 19         | 18         | 17             | 16         | RESERVED_1 | R 0h 14    | 13         |
| 12         | 12         | 12         | 12             | 12         | 12         | 12         | 12         |
| 11         | 11         | 11         | 11             | 11         | 11         | 11         | 11         |
| 10         | 10         | 10         | 10             | 10         | 10         | 10         | 10         |
| 9 R/W 0h   | 8          | QEPSSEL    | QEPISEL R/W 0h | 7          | 6          | 5          | 4 0        |
| 3          | 3          | 3          | 3              | 2          | 2          | 2          | 2          |
|            |            |            |                | 1          | 1          | 1          | 1          |
|            |            |            |                | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         |            |                |            |            |            |            |

## Table 14-19110. EQEP\_QEPSRCSEL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                 |
|-------|------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------|
| 31:16 | RESERVED_1 | R      | 0h      | Reserved                                                                                                                    |
| 15:12 | QEPSSEL    | R/W    | 0h      | QEP Strobe source select: 0000: From device Pins [Default]. 0001-1111: Device dependent. Reset Source: vbus_rst_mod_g_rst_n |
| 11:8  | QEPISEL    | R/W    | 0h      | QEP Index source select: 0000: From device Pins [Default]. 0001-1111: Device dependent. Reset Source: vbus_rst_mod_g_rst_n  |
| 7:4   | QEPBSEL    | R/W    | 0h      | QEPB source select: 0000: From device Pins [Default]. 0001-1111: Device dependent. Reset Source: vbus_rst_mod_g_rst_n       |
| 3:0   | QEPASEL    | R/W    | 0h      | QEPA source select: 0000: From device Pins [Default]. 0001-1111: Device dependent. Reset Source: vbus_rst_mod_g_rst_n       |