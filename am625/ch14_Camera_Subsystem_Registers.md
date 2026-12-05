## 14.8.5.4.2.31 EQEP\_RESERVED\_2\_j Register

## 14.8.5.4.2.31.1 EQEP\_RESERVED\_2\_j Register (Offset = 70h) [reset = 0h]

Return to Summary Table

Table 14-19111. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| EQEP0           | 2320 0070h + formula |
| EQEP1           | 2321 0070h + formula |
| EQEP2           | 2322 0070h + formula |

## Figure 14-9450. EQEP\_RESERVED\_2\_j Name Register

| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
|----------|----------|----------|----------|----------|----------|----------|----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19112. EQEP\_RESERVED\_2\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 15:0  | RESERVED | NONE   | 0h      | Reserved      |

## 14.8.6 Camera Subsystem Registers

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.6.1 csi\_rx\_if

csi\_rx\_if 14.8.6.1.1 csi\_rx\_if Summaries

## csi\_rx\_if Summaries

Table 14-19113. ECC\_AGGR Registers, Base Address=0070 E000h, Length=1024

| Offset   |   Length | Register Name                | csi_rx_if0 Physical Address   |
|----------|----------|------------------------------|-------------------------------|
| 0h       |       32 | ECC_AGGR_REV                 | 0070 E000h                    |
| 8h       |       32 | ECC_AGGR_VECTOR              | 0070 E008h                    |
| Ch       |       32 | ECC_AGGR_STAT                | 0070 E00Ch                    |
| 10h      |       32 | ECC_AGGR_RESERVED_SVBUS_J    | 0070 E010h + formula          |
| 3Ch      |       32 | ECC_AGGR_SEC_EOI_REG         | 0070 E03Ch                    |
| 40h      |       32 | ECC_AGGR_SEC_STATUS_REG0     | 0070 E040h                    |
| 80h      |       32 | ECC_AGGR_SEC_ENABLE_SET_REG0 | 0070 E080h                    |
| C0h      |       32 | ECC_AGGR_SEC_ENABLE_CLR_REG0 | 0070 E0C0h                    |
| 13Ch     |       32 | ECC_AGGR_DED_EOI_REG         | 0070 E13Ch                    |
| 140h     |       32 | ECC_AGGR_DED_STATUS_REG0     | 0070 E140h                    |
| 180h     |       32 | ECC_AGGR_DED_ENABLE_SET_REG0 | 0070 E180h                    |
| 1C0h     |       32 | ECC_AGGR_DED_ENABLE_CLR_REG0 | 0070 E1C0h                    |
| 200h     |       32 | ECC_AGGR_AGGR_ENABLE_SET     | 0070 E200h                    |
| 204h     |       32 | ECC_AGGR_AGGR_ENABLE_CLR     | 0070 E204h                    |
| 208h     |       32 | ECC_AGGR_AGGR_STATUS_SET     | 0070 E208h                    |
| 20Ch     |       32 | ECC_AGGR_AGGR_STATUS_CLR     | 0070 E20Ch                    |

## Table 14-19114. INTD\_CFG Registers, Base Address=3010 0000h, Length=4096

| Offset   |   Length | Register Name                   | csi_rx_if0 Physical Address   |
|----------|----------|---------------------------------|-------------------------------|
| 0h       |       32 | INTD_CFG_REVISION               | 3010 0000h                    |
| 10h      |       32 | INTD_CFG_EOI_REG                | 3010 0010h                    |
| 14h      |       32 | INTD_CFG_INTR_VECTOR_REG        | 3010 0014h                    |
| 100h     |       32 | INTD_CFG_ENABLE_REG_LEVEL_0     | 3010 0100h                    |
| 104h     |       32 | INTD_CFG_ENABLE_REG_PULSE_0     | 3010 0104h                    |
| 300h     |       32 | INTD_CFG_ENABLE_CLR_REG_LEVEL_0 | 3010 0300h                    |
| 304h     |       32 | INTD_CFG_ENABLE_CLR_REG_PULSE_0 | 3010 0304h                    |
| 500h     |       32 | INTD_CFG_STATUS_REG_LEVEL_0     | 3010 0500h                    |
| 504h     |       32 | INTD_CFG_STATUS_REG_PULSE_0     | 3010 0504h                    |
| 700h     |       32 | INTD_CFG_STATUS_CLR_REG_LEVEL_0 | 3010 0700h                    |
| 704h     |       32 | INTD_CFG_STATUS_CLR_REG_PULSE_0 | 3010 0704h                    |
| A80h     |       32 | INTD_CFG_INTR_VECTOR_REG_LEVEL  | 3010 0A80h                    |
| A84h     |       32 | INTD_CFG_INTR_VECTOR_REG_PULSE  | 3010 0A84h                    |

## Table 14-19115. CSIRX Registers, Base Address=3010 1000h, Length=4096

| Offset   |   Length | Register Name       | csi_rx_if0 Physical Address   |
|----------|----------|---------------------|-------------------------------|
| 0h       |       32 | CSIRX_DEVICE_CONFIG | 3010 1000h                    |
| 4h       |       32 | CSIRX_SOFT_RESET    | 3010 1004h                    |

<!-- image -->

## Table 14-19115. CSIRX Registers, Base Address=3010 1000h, Length=4096 (continued)

| Offset   |   Length | Register Name               | csi_rx_if0 Physical Address   |
|----------|----------|-----------------------------|-------------------------------|
| 8h       |       32 | CSIRX_STATIC_CFG            | 3010 1008h                    |
| 10h      |       32 | CSIRX_ERROR_BYPASS_CFG      | 3010 1010h                    |
| 18h      |       32 | CSIRX_MONITOR_IRQS          | 3010 1018h                    |
| 1Ch      |       32 | CSIRX_MONITOR_IRQS_MASK_CFG | 3010 101Ch                    |
| 20h      |       32 | CSIRX_INFO_IRQS             | 3010 1020h                    |
| 24h      |       32 | CSIRX_INFO_IRQS_MASK_CFG    | 3010 1024h                    |
| 28h      |       32 | CSIRX_ERROR_IRQS            | 3010 1028h                    |
| 2Ch      |       32 | CSIRX_ERROR_IRQS_MASK_CFG   | 3010 102Ch                    |
| 40h      |       32 | CSIRX_DPHY_LANE_CONTROL     | 3010 1040h                    |
| 48h      |       32 | CSIRX_DPHY_STATUS           | 3010 1048h                    |
| 4Ch      |       32 | CSIRX_DPHY_ERR_STATUS_IRQ   | 3010 104Ch                    |
| 50h      |       32 | CSIRX_DPHY_ERR_IRQ_MASK_CFG | 3010 1050h                    |
| 60h      |       32 | CSIRX_INTEGRATION_DEBUG     | 3010 1060h                    |
| 74h      |       32 | CSIRX_ERROR_DEBUG           | 3010 1074h                    |
| 80h      |       32 | CSIRX_TEST_GENERIC          | 3010 1080h                    |
| 100h     |       32 | CSIRX_STREAM0_CTRL          | 3010 1100h                    |
| 104h     |       32 | CSIRX_STREAM0_STATUS        | 3010 1104h                    |
| 108h     |       32 | CSIRX_STREAM0_DATA_CFG      | 3010 1108h                    |
| 10Ch     |       32 | CSIRX_STREAM0_CFG           | 3010 110Ch                    |
| 110h     |       32 | CSIRX_STREAM0_MONITOR_CTRL  | 3010 1110h                    |
| 114h     |       32 | CSIRX_STREAM0_MONITOR_FRAME | 3010 1114h                    |
| 118h     |       32 | CSIRX_STREAM0_MONITOR_LB    | 3010 1118h                    |
| 11Ch     |       32 | CSIRX_STREAM0_TIMER         | 3010 111Ch                    |
| 120h     |       32 | CSIRX_STREAM0_FCC_CFG       | 3010 1120h                    |
| 124h     |       32 | CSIRX_STREAM0_FCC_CTRL      | 3010 1124h                    |
| 128h     |       32 | CSIRX_STREAM0_FIFO_FILL_LVL | 3010 1128h                    |
| 200h     |       32 | CSIRX_STREAM1_CTRL          | 3010 1200h                    |
| 204h     |       32 | CSIRX_STREAM1_STATUS        | 3010 1204h                    |
| 208h     |       32 | CSIRX_STREAM1_DATA_CFG      | 3010 1208h                    |
| 20Ch     |       32 | CSIRX_STREAM1_CFG           | 3010 120Ch                    |
| 210h     |       32 | CSIRX_STREAM1_MONITOR_CTRL  | 3010 1210h                    |
| 214h     |       32 | CSIRX_STREAM1_MONITOR_FRAME | 3010 1214h                    |
| 218h     |       32 | CSIRX_STREAM1_MONITOR_LB    | 3010 1218h                    |
| 21Ch     |       32 | CSIRX_STREAM1_TIMER         | 3010 121Ch                    |
| 220h     |       32 | CSIRX_STREAM1_FCC_CFG       | 3010 1220h                    |
| 224h     |       32 | CSIRX_STREAM1_FCC_CTRL      | 3010 1224h                    |
| 228h     |       32 | CSIRX_STREAM1_FIFO_FILL_LVL | 3010 1228h                    |
| 300h     |       32 | CSIRX_STREAM2_CTRL          | 3010 1300h                    |
| 304h     |       32 | CSIRX_STREAM2_STATUS        | 3010 1304h                    |
| 308h     |       32 | CSIRX_STREAM2_DATA_CFG      | 3010 1308h                    |
| 30Ch     |       32 | CSIRX_STREAM2_CFG           | 3010 130Ch                    |
| 310h     |       32 | CSIRX_STREAM2_MONITOR_CTRL  | 3010 1310h                    |
| 314h     |       32 | CSIRX_STREAM2_MONITOR_FRAME | 3010 1314h                    |
| 318h     |       32 | CSIRX_STREAM2_MONITOR_LB    | 3010 1318h                    |
| 31Ch     |       32 | CSIRX_STREAM2_TIMER         | 3010 131Ch                    |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19115. CSIRX Registers, Base Address=3010 1000h, Length=4096 (continued)

| Offset   |   Length | Register Name                      | csi_rx_if0 Physical Address   |
|----------|----------|------------------------------------|-------------------------------|
| 320h     |       32 | CSIRX_STREAM2_FCC_CFG              | 3010 1320h                    |
| 324h     |       32 | CSIRX_STREAM2_FCC_CTRL             | 3010 1324h                    |
| 328h     |       32 | CSIRX_STREAM2_FIFO_FILL_LVL        | 3010 1328h                    |
| 400h     |       32 | CSIRX_STREAM3_CTRL                 | 3010 1400h                    |
| 404h     |       32 | CSIRX_STREAM3_STATUS               | 3010 1404h                    |
| 408h     |       32 | CSIRX_STREAM3_DATA_CFG             | 3010 1408h                    |
| 40Ch     |       32 | CSIRX_STREAM3_CFG                  | 3010 140Ch                    |
| 410h     |       32 | CSIRX_STREAM3_MONITOR_CTRL         | 3010 1410h                    |
| 414h     |       32 | CSIRX_STREAM3_MONITOR_FRAME        | 3010 1414h                    |
| 418h     |       32 | CSIRX_STREAM3_MONITOR_LB           | 3010 1418h                    |
| 41Ch     |       32 | CSIRX_STREAM3_TIMER                | 3010 141Ch                    |
| 420h     |       32 | CSIRX_STREAM3_FCC_CFG              | 3010 1420h                    |
| 424h     |       32 | CSIRX_STREAM3_FCC_CTRL             | 3010 1424h                    |
| 428h     |       32 | CSIRX_STREAM3_FIFO_FILL_LVL        | 3010 1428h                    |
| 900h     |       32 | CSIRX_ASF_INT_STATUS               | 3010 1900h                    |
| 904h     |       32 | CSIRX_ASF_INT_RAW_STATUS           | 3010 1904h                    |
| 908h     |       32 | CSIRX_ASF_INT_MASK                 | 3010 1908h                    |
| 90Ch     |       32 | CSIRX_ASF_INT_TEST                 | 3010 190Ch                    |
| 910h     |       32 | CSIRX_ASF_FATAL_NONFATAL_SELECT    | 3010 1910h                    |
| 920h     |       32 | CSIRX_ASF_SRAM_CORR_FAULT_STATUS   | 3010 1920h                    |
| 924h     |       32 | CSIRX_ASF_SRAM_UNCORR_FAULT_STATUS | 3010 1924h                    |
| 928h     |       32 | CSIRX_ASF_SRAM_FAULT_STATS         | 3010 1928h                    |
| 930h     |       32 | CSIRX_ASF_TRANS_TO_CTRL            | 3010 1930h                    |
| 934h     |       32 | CSIRX_ASF_TRANS_TO_FAULT_MASK      | 3010 1934h                    |
| 938h     |       32 | CSIRX_ASF_TRANS_TO_FAULT_STATUS    | 3010 1938h                    |
| 940h     |       32 | CSIRX_ASF_PROTOCOL_FAULT_MASK      | 3010 1940h                    |
| 944h     |       32 | CSIRX_ASF_PROTOCOL_FAULT_STATUS    | 3010 1944h                    |
| FFCh     |       32 | CSIRX_ID_PROD_VER                  | 3010 1FFCh                    |

Table 14-19116. CSI\_RX\_IF Registers, Base Address=3010 2000h, Length=4096

| Offset   |   Length | Register Name                  | csi_rx_if0 Physical Address   |
|----------|----------|--------------------------------|-------------------------------|
| 0h       |       32 | CSI_RX_IF_CSIRX_ID             | 3010 2000h                    |
| 8h       |       32 | CSI_RX_IF_VP0                  | 3010 2008h                    |
| Ch       |       32 | CSI_RX_IF_VP1                  | 3010 200Ch                    |
| 10h      |       32 | CSI_RX_IF_CNTL                 | 3010 2010h                    |
| 0h       |       32 | CSI_RX_IF_CNTX_CNTL_DMACNTX_J  | 3010 2000h + formula          |
| 4h       |       32 | CSI_RX_IF_CNTX_CNTL_PSI_CFG0_J | 3010 2004h + formula          |
| 8h       |       32 | CSI_RX_IF_CNTX_CNTL_PSI_CFG1_J | 3010 2008h + formula          |

14.8.6.1.2 csi\_rx\_if Registers

csi\_rx\_if Registers

## 14.8.6.1.2.1 ECC\_AGGR\_REV Register

## 14.8.6.1.2.1.1 ECC\_AGGR\_REV Register (Offset = 0h) [reset = 66A02A01h]

Revision parameters

Return to Summary Table

## Table 14-19117. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 0070 E000h         |

## Figure 14-9451. ECC\_AGGR\_REV Name Register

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

## Table 14-19118. ECC\_AGGR\_REV Register Field Descriptions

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

## 14.8.6.1.2.2 ECC\_AGGR\_VECTOR Register

## 14.8.6.1.2.2.1 ECC\_AGGR\_VECTOR Register (Offset = 8h) [reset = 0h]

ECC Vector Register

Return to Summary Table

## Table 14-19119. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 0070 E008h         |

## Figure 14-9452. ECC\_AGGR\_VECTOR Name Register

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

## Table 14-19120. ECC\_AGGR\_VECTOR Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                                                                    |
|-------|------------------|--------|---------|------------------------------------------------------------------------------------------------|
| 31:25 | RESERVED         | NONE   | 0h      | Reserved                                                                                       |
| 24    | RD_SVBUS_DONE    | R/W1TC | 0h      | Status to indicate if read on serial VBUS is complete, write of any value will clear this bit. |
| 23:16 | RD_SVBUS_ADDRESS | R/W    | 0h      | Read address                                                                                   |
| 15    | RD_SVBUS         | R/W1TS | 0h      | Write 1 to trigger a read on the serial VBUS                                                   |
| 14:11 | RESERVED         | NONE   | 0h      | Reserved                                                                                       |
| 10:0  | ECC_VECTOR       | R/W    | 0h      | Value written to select the corresponding ECC RAM for control or status                        |

## 14.8.6.1.2.3 ECC\_AGGR\_STAT Register

## 14.8.6.1.2.3.1 ECC\_AGGR\_STAT Register (Offset = Ch) [reset = 8h]

Misc Status

Return to Summary Table

## Table 14-19121. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 0070 E00Ch         |

## Figure 14-9453. ECC\_AGGR\_STAT Name Register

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
| 0h       | 0h       | 0h       | 0h       | 0h       | 8h       | 8h       | 8h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS | NUM_RAMS |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 8h       | 8h       | 8h       | 8h       | 8h       | 8h       | 8h       | 8h       |

## Table 14-19122. ECC\_AGGR\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                 |
|-------|----------|--------|---------|-------------------------------------------------------------|
| 31:11 | RESERVED | NONE   | 0h      | Reserved                                                    |
| 10:0  | NUM_RAMS | R      | 8h      | Indicates the number of RAMS serviced by the ECC aggregator |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.4 ECC\_AGGR\_RESERVED\_SVBUS\_j Register

## 14.8.6.1.2.4.1 ECC\_AGGR\_RESERVED\_SVBUS\_j Register (Offset = 10h) [reset = 0h]

Reference other documents that contain the ECC RAM wrapper and EDC controller serial vbus register sets.

Return to Summary Table

## Table 14-19123. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| CSI_RX_IF0      | 0070 E010h + formula |

## Figure 14-9454. ECC\_AGGR\_RESERVED\_SVBUS\_j Name Register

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

## Table 14-19124. ECC\_AGGR\_RESERVED\_SVBUS\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description               |
|-------|---------|--------|---------|---------------------------|
| 31:0  | DATA    | R/W    | 0h      | Serial VBUS register data |

## 14.8.6.1.2.5 ECC\_AGGR\_SEC\_EOI\_REG Register

## 14.8.6.1.2.5.1 ECC\_AGGR\_SEC\_EOI\_REG Register (Offset = 3Ch) [reset = 0h]

EOI Register

Return to Summary Table

## Table 14-19125. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 0070 E03Ch         |

## Figure 14-9455. ECC\_AGGR\_SEC\_EOI\_REG Name Register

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

## Table 14-19126. ECC\_AGGR\_SEC\_EOI\_REG Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved      |
| 0     | EOI_WR   | R/W1TS | 0h      | EOI Register  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.6.1.2.6 ECC\_AGGR\_SEC\_STATUS\_REG0 Register

## 14.8.6.1.2.6.1 ECC\_AGGR\_SEC\_STATUS\_REG0 Register (Offset = 40h) [reset = 0h]

Interrupt Status Register 0

Return to Summary Table

## Table 14-19127. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 0070 E040h         |

## Figure 14-9456. ECC\_AGGR\_SEC\_STATUS\_REG0 Name Register

| 31                    | 30                    | 29                | 28                | 27                | 26                | 25                     | 24           |
|-----------------------|-----------------------|-------------------|-------------------|-------------------|-------------------|------------------------|--------------|
| RESERVED              | RESERVED              | RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED               | RESERVED     |
| NONE                  | NONE                  | NONE              | NONE              | NONE              | NONE              | NONE                   | NONE         |
| 0h                    | 0h                    | 0h                | 0h                | 0h                | 0h                | 0h                     | 0h           |
| 23                    | 22                    | 21                | 20                | 19                | 18                | 17                     | 16           |
| RESERVED              | RESERVED              | RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED               | RESERVED     |
| NONE                  | NONE                  | NONE              | NONE              | NONE              | NONE              | NONE                   | NONE         |
| 0h                    | 0h                    | 0h                | 0h                | 0h                | 0h                | 0h                     | 0h           |
| 15                    | 14                    | 13                | 12                | 11                | 10                | 9                      | 8            |
| RESERVED              | RESERVED              | RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED               | RESERVED     |
| NONE                  | NONE                  | NONE              | NONE              | NONE              | NONE              | NONE                   | NONE         |
| 0h                    | 0h                    | 0h                | 0h                | 0h                | 0h                | 0h                     | 0h           |
| 7                     | 6                     | 5                 | 4                 | 3                 | 2                 | 1                      | 0            |
| VP1_FIFO_RA MECC_PEND | VP0_FIFO_RA MECC_PEND | RAM_RAMECC 3_PEND | RAM_RAMECC 2_PEND | RAM_RAMECC 1_PEND | RAM_RAMECC 0_PEND | PSIL_FIFO_RA MECC_PEND | BUSECC_PEN D |
| R/W1TS                | R/W1TS                | R/W1TS            | R/W1TS            | R/W1TS            | R/W1TS            | R/W1TS                 | R/W1TS       |
| 0h                    | 0h                    | 0h                | 0h                | 0h                | 0h                | 0h                     | 0h           |

## Table 14-19128. ECC\_AGGR\_SEC\_STATUS\_REG0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                        |
|-------|------------------------|--------|---------|----------------------------------------------------|
| 31:8  | RESERVED               | NONE   | 0h      | Reserved                                           |
| 7     | VP1_FIFO_RAMECC_PE ND  | R/W1TS | 0h      | Interrupt Pending Status for vp1_fifo_ramecc_pend  |
| 6     | VP0_FIFO_RAMECC_PE ND  | R/W1TS | 0h      | Interrupt Pending Status for vp0_fifo_ramecc_pend  |
| 5     | RAM_RAMECC3_PEND       | R/W1TS | 0h      | Interrupt Pending Status for ram_ramecc3_pend      |
| 4     | RAM_RAMECC2_PEND       | R/W1TS | 0h      | Interrupt Pending Status for ram_ramecc2_pend      |
| 3     | RAM_RAMECC1_PEND       | R/W1TS | 0h      | Interrupt Pending Status for ram_ramecc1_pend      |
| 2     | RAM_RAMECC0_PEND       | R/W1TS | 0h      | Interrupt Pending Status for ram_ramecc0_pend      |
| 1     | PSIL_FIFO_RAMECC_PE ND | R/W1TS | 0h      | Interrupt Pending Status for psil_fifo_ramecc_pend |
| 0     | BUSECC_PEND            | R/W1TS | 0h      | Interrupt Pending Status for busecc_pend           |

## 14.8.6.1.2.7 ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register

## 14.8.6.1.2.7.1 ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register (Offset = 80h) [reset = 0h]

Interrupt Enable Set Register 0

Return to Summary Table

Table 14-19129. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 0070 E080h         |

## Figure 14-9457. ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Name Register

| 31                           | 30                           | 29                       | 28                       | 27                       | 26                       | 25                            | 24                 |
|------------------------------|------------------------------|--------------------------|--------------------------|--------------------------|--------------------------|-------------------------------|--------------------|
| RESERVED                     | RESERVED                     | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                      | RESERVED           |
| NONE                         | NONE                         | NONE                     | NONE                     | NONE                     | NONE                     | NONE                          | NONE               |
| 0h                           | 0h                           | 0h                       | 0h                       | 0h                       | 0h                       | 0h                            | 0h                 |
| 23                           | 22                           | 21                       | 20                       | 19                       | 18                       | 17                            | 16                 |
| RESERVED                     | RESERVED                     | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                      | RESERVED           |
| NONE                         | NONE                         | NONE                     | NONE                     | NONE                     | NONE                     | NONE                          | NONE               |
| 0h                           | 0h                           | 0h                       | 0h                       | 0h                       | 0h                       | 0h                            | 0h                 |
| 15                           | 14                           | 13                       | 12                       | 11                       | 10                       | 9                             | 8                  |
| RESERVED                     | RESERVED                     | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                      | RESERVED           |
| NONE                         | NONE                         | NONE                     | NONE                     | NONE                     | NONE                     | NONE                          | NONE               |
| 0h                           | 0h                           | 0h                       | 0h                       | 0h                       | 0h                       | 0h                            | 0h                 |
| 7                            | 6                            | 5                        | 4                        | 3                        | 2                        | 1                             | 0                  |
| VP1_FIFO_RA MECC_ENABL E_SET | VP0_FIFO_RA MECC_ENABL E_SET | RAM_RAMECC 3_ENABLE_SE T | RAM_RAMECC 2_ENABLE_SE T | RAM_RAMECC 1_ENABLE_SE T | RAM_RAMECC 0_ENABLE_SE T | PSIL_FIFO_RA MECC_ENABL E_SET | BUSECC_ENA BLE_SET |
| R/W1TS                       | R/W1TS                       | R/W1TS                   | R/W1TS                   | R/W1TS                   | R/W1TS                   | R/W1TS                        | R/W1TS             |
| 0h                           | 0h                           | 0h                       | 0h                       | 0h                       | 0h                       | 0h                            | 0h                 |

## Table 14-19130. ECC\_AGGR\_SEC\_ENABLE\_SET\_REG0 Register Field Descriptions

| Bit   | Field                        | Type   | Reset   | Description                                             |
|-------|------------------------------|--------|---------|---------------------------------------------------------|
| 31:8  | RESERVED                     | NONE   | 0h      | Reserved                                                |
| 7     | VP1_FIFO_RAMECC_EN ABLE_SET  | R/W1TS | 0h      | Interrupt Enable Set Register for vp1_fifo_ramecc_pend  |
| 6     | VP0_FIFO_RAMECC_EN ABLE_SET  | R/W1TS | 0h      | Interrupt Enable Set Register for vp0_fifo_ramecc_pend  |
| 5     | RAM_RAMECC3_ENABL E_SET      | R/W1TS | 0h      | Interrupt Enable Set Register for ram_ramecc3_pend      |
| 4     | RAM_RAMECC2_ENABL E_SET      | R/W1TS | 0h      | Interrupt Enable Set Register for ram_ramecc2_pend      |
| 3     | RAM_RAMECC1_ENABL E_SET      | R/W1TS | 0h      | Interrupt Enable Set Register for ram_ramecc1_pend      |
| 2     | RAM_RAMECC0_ENABL E_SET      | R/W1TS | 0h      | Interrupt Enable Set Register for ram_ramecc0_pend      |
| 1     | PSIL_FIFO_RAMECC_EN ABLE_SET | R/W1TS | 0h      | Interrupt Enable Set Register for psil_fifo_ramecc_pend |
| 0     | BUSECC_ENABLE_SET            | R/W1TS | 0h      | Interrupt Enable Set Register for busecc_pend           |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.6.1.2.8 ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register

## 14.8.6.1.2.8.1 ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register (Offset = C0h) [reset = 0h]

Interrupt Enable Clear Register 0

Return to Summary Table

Table 14-19131. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 0070 E0C0h         |

## Figure 14-9458. ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Name Register

| 31                           | 30                           | 29                       | 28                       | 27                       | 26                       | 25                            | 24                 |
|------------------------------|------------------------------|--------------------------|--------------------------|--------------------------|--------------------------|-------------------------------|--------------------|
| RESERVED                     | RESERVED                     | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                      | RESERVED           |
| NONE                         | NONE                         | NONE                     | NONE                     | NONE                     | NONE                     | NONE                          | NONE               |
| 0h                           | 0h                           | 0h                       | 0h                       | 0h                       | 0h                       | 0h                            | 0h                 |
| 23                           | 22                           | 21                       | 20                       | 19                       | 18                       | 17                            | 16                 |
| RESERVED                     | RESERVED                     | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                      | RESERVED           |
| NONE                         | NONE                         | NONE                     | NONE                     | NONE                     | NONE                     | NONE                          | NONE               |
| 0h                           | 0h                           | 0h                       | 0h                       | 0h                       | 0h                       | 0h                            | 0h                 |
| 15                           | 14                           | 13                       | 12                       | 11                       | 10                       | 9                             | 8                  |
| RESERVED                     | RESERVED                     | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                      | RESERVED           |
| NONE                         | NONE                         | NONE                     | NONE                     | NONE                     | NONE                     | NONE                          | NONE               |
| 0h                           | 0h                           | 0h                       | 0h                       | 0h                       | 0h                       | 0h                            | 0h                 |
| 7                            | 6                            | 5                        | 4                        | 3                        | 2                        | 1                             | 0                  |
| VP1_FIFO_RA MECC_ENABL E_CLR | VP0_FIFO_RA MECC_ENABL E_CLR | RAM_RAMECC 3_ENABLE_CL R | RAM_RAMECC 2_ENABLE_CL R | RAM_RAMECC 1_ENABLE_CL R | RAM_RAMECC 0_ENABLE_CL R | PSIL_FIFO_RA MECC_ENABL E_CLR | BUSECC_ENA BLE_CLR |
| R/W1TC                       | R/W1TC                       | R/W1TC                   | R/W1TC                   | R/W1TC                   | R/W1TC                   | R/W1TC                        | R/W1TC             |
| 0h                           | 0h                           | 0h                       | 0h                       | 0h                       | 0h                       | 0h                            | 0h                 |

## Table 14-19132. ECC\_AGGR\_SEC\_ENABLE\_CLR\_REG0 Register Field Descriptions

| Bit   | Field                        | Type   | Reset   | Description                                               |
|-------|------------------------------|--------|---------|-----------------------------------------------------------|
| 31:8  | RESERVED                     | NONE   | 0h      | Reserved                                                  |
| 7     | VP1_FIFO_RAMECC_EN ABLE_CLR  | R/W1TC | 0h      | Interrupt Enable Clear Register for vp1_fifo_ramecc_pend  |
| 6     | VP0_FIFO_RAMECC_EN ABLE_CLR  | R/W1TC | 0h      | Interrupt Enable Clear Register for vp0_fifo_ramecc_pend  |
| 5     | RAM_RAMECC3_ENABL E_CLR      | R/W1TC | 0h      | Interrupt Enable Clear Register for ram_ramecc3_pend      |
| 4     | RAM_RAMECC2_ENABL E_CLR      | R/W1TC | 0h      | Interrupt Enable Clear Register for ram_ramecc2_pend      |
| 3     | RAM_RAMECC1_ENABL E_CLR      | R/W1TC | 0h      | Interrupt Enable Clear Register for ram_ramecc1_pend      |
| 2     | RAM_RAMECC0_ENABL E_CLR      | R/W1TC | 0h      | Interrupt Enable Clear Register for ram_ramecc0_pend      |
| 1     | PSIL_FIFO_RAMECC_EN ABLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for psil_fifo_ramecc_pend |
| 0     | BUSECC_ENABLE_CLR            | R/W1TC | 0h      | Interrupt Enable Clear Register for busecc_pend           |

## 14.8.6.1.2.9 ECC\_AGGR\_DED\_EOI\_REG Register

## 14.8.6.1.2.9.1 ECC\_AGGR\_DED\_EOI\_REG Register (Offset = 13Ch) [reset = 0h]

EOI Register

Return to Summary Table

## Table 14-19133. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 0070 E13Ch         |

## Figure 14-9459. ECC\_AGGR\_DED\_EOI\_REG Name Register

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

## Table 14-19134. ECC\_AGGR\_DED\_EOI\_REG Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description   |
|-------|----------|--------|---------|---------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved      |
| 0     | EOI_WR   | R/W1TS | 0h      | EOI Register  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.6.1.2.10 ECC\_AGGR\_DED\_STATUS\_REG0 Register

## 14.8.6.1.2.10.1 ECC\_AGGR\_DED\_STATUS\_REG0 Register (Offset = 140h) [reset = 0h]

Interrupt Status Register 0

Return to Summary Table

## Table 14-19135. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 0070 E140h         |

## Figure 14-9460. ECC\_AGGR\_DED\_STATUS\_REG0 Name Register

| 31                    | 30                    | 29                | 28                | 27                | 26                | 25                     | 24           |
|-----------------------|-----------------------|-------------------|-------------------|-------------------|-------------------|------------------------|--------------|
| RESERVED              | RESERVED              | RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED               | RESERVED     |
| NONE                  | NONE                  | NONE              | NONE              | NONE              | NONE              | NONE                   | NONE         |
| 0h                    | 0h                    | 0h                | 0h                | 0h                | 0h                | 0h                     | 0h           |
| 23                    | 22                    | 21                | 20                | 19                | 18                | 17                     | 16           |
| RESERVED              | RESERVED              | RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED               | RESERVED     |
| NONE                  | NONE                  | NONE              | NONE              | NONE              | NONE              | NONE                   | NONE         |
| 0h                    | 0h                    | 0h                | 0h                | 0h                | 0h                | 0h                     | 0h           |
| 15                    | 14                    | 13                | 12                | 11                | 10                | 9                      | 8            |
| RESERVED              | RESERVED              | RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED               | RESERVED     |
| NONE                  | NONE                  | NONE              | NONE              | NONE              | NONE              | NONE                   | NONE         |
| 0h                    | 0h                    | 0h                | 0h                | 0h                | 0h                | 0h                     | 0h           |
| 7                     | 6                     | 5                 | 4                 | 3                 | 2                 | 1                      | 0            |
| VP1_FIFO_RA MECC_PEND | VP0_FIFO_RA MECC_PEND | RAM_RAMECC 3_PEND | RAM_RAMECC 2_PEND | RAM_RAMECC 1_PEND | RAM_RAMECC 0_PEND | PSIL_FIFO_RA MECC_PEND | BUSECC_PEN D |
| R/W1TS                | R/W1TS                | R/W1TS            | R/W1TS            | R/W1TS            | R/W1TS            | R/W1TS                 | R/W1TS       |
| 0h                    | 0h                    | 0h                | 0h                | 0h                | 0h                | 0h                     | 0h           |

## Table 14-19136. ECC\_AGGR\_DED\_STATUS\_REG0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                        |
|-------|------------------------|--------|---------|----------------------------------------------------|
| 31:8  | RESERVED               | NONE   | 0h      | Reserved                                           |
| 7     | VP1_FIFO_RAMECC_PE ND  | R/W1TS | 0h      | Interrupt Pending Status for vp1_fifo_ramecc_pend  |
| 6     | VP0_FIFO_RAMECC_PE ND  | R/W1TS | 0h      | Interrupt Pending Status for vp0_fifo_ramecc_pend  |
| 5     | RAM_RAMECC3_PEND       | R/W1TS | 0h      | Interrupt Pending Status for ram_ramecc3_pend      |
| 4     | RAM_RAMECC2_PEND       | R/W1TS | 0h      | Interrupt Pending Status for ram_ramecc2_pend      |
| 3     | RAM_RAMECC1_PEND       | R/W1TS | 0h      | Interrupt Pending Status for ram_ramecc1_pend      |
| 2     | RAM_RAMECC0_PEND       | R/W1TS | 0h      | Interrupt Pending Status for ram_ramecc0_pend      |
| 1     | PSIL_FIFO_RAMECC_PE ND | R/W1TS | 0h      | Interrupt Pending Status for psil_fifo_ramecc_pend |
| 0     | BUSECC_PEND            | R/W1TS | 0h      | Interrupt Pending Status for busecc_pend           |

## 14.8.6.1.2.11 ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register

## 14.8.6.1.2.11.1 ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register (Offset = 180h) [reset = 0h]

Interrupt Enable Set Register 0

Return to Summary Table

Table 14-19137. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 0070 E180h         |

## Figure 14-9461. ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Name Register

| 31                           | 30                           | 29                       | 28                       | 27                       | 26                       | 25                            | 24                 |
|------------------------------|------------------------------|--------------------------|--------------------------|--------------------------|--------------------------|-------------------------------|--------------------|
| RESERVED                     | RESERVED                     | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                      | RESERVED           |
| NONE                         | NONE                         | NONE                     | NONE                     | NONE                     | NONE                     | NONE                          | NONE               |
| 0h                           | 0h                           | 0h                       | 0h                       | 0h                       | 0h                       | 0h                            | 0h                 |
| 23                           | 22                           | 21                       | 20                       | 19                       | 18                       | 17                            | 16                 |
| RESERVED                     | RESERVED                     | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                      | RESERVED           |
| NONE                         | NONE                         | NONE                     | NONE                     | NONE                     | NONE                     | NONE                          | NONE               |
| 0h                           | 0h                           | 0h                       | 0h                       | 0h                       | 0h                       | 0h                            | 0h                 |
| 15                           | 14                           | 13                       | 12                       | 11                       | 10                       | 9                             | 8                  |
| RESERVED                     | RESERVED                     | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                      | RESERVED           |
| NONE                         | NONE                         | NONE                     | NONE                     | NONE                     | NONE                     | NONE                          | NONE               |
| 0h                           | 0h                           | 0h                       | 0h                       | 0h                       | 0h                       | 0h                            | 0h                 |
| 7                            | 6                            | 5                        | 4                        | 3                        | 2                        | 1                             | 0                  |
| VP1_FIFO_RA MECC_ENABL E_SET | VP0_FIFO_RA MECC_ENABL E_SET | RAM_RAMECC 3_ENABLE_SE T | RAM_RAMECC 2_ENABLE_SE T | RAM_RAMECC 1_ENABLE_SE T | RAM_RAMECC 0_ENABLE_SE T | PSIL_FIFO_RA MECC_ENABL E_SET | BUSECC_ENA BLE_SET |
| R/W1TS                       | R/W1TS                       | R/W1TS                   | R/W1TS                   | R/W1TS                   | R/W1TS                   | R/W1TS                        | R/W1TS             |
| 0h                           | 0h                           | 0h                       | 0h                       | 0h                       | 0h                       | 0h                            | 0h                 |

## Table 14-19138. ECC\_AGGR\_DED\_ENABLE\_SET\_REG0 Register Field Descriptions

| Bit   | Field                        | Type   | Reset   | Description                                             |
|-------|------------------------------|--------|---------|---------------------------------------------------------|
| 31:8  | RESERVED                     | NONE   | 0h      | Reserved                                                |
| 7     | VP1_FIFO_RAMECC_EN ABLE_SET  | R/W1TS | 0h      | Interrupt Enable Set Register for vp1_fifo_ramecc_pend  |
| 6     | VP0_FIFO_RAMECC_EN ABLE_SET  | R/W1TS | 0h      | Interrupt Enable Set Register for vp0_fifo_ramecc_pend  |
| 5     | RAM_RAMECC3_ENABL E_SET      | R/W1TS | 0h      | Interrupt Enable Set Register for ram_ramecc3_pend      |
| 4     | RAM_RAMECC2_ENABL E_SET      | R/W1TS | 0h      | Interrupt Enable Set Register for ram_ramecc2_pend      |
| 3     | RAM_RAMECC1_ENABL E_SET      | R/W1TS | 0h      | Interrupt Enable Set Register for ram_ramecc1_pend      |
| 2     | RAM_RAMECC0_ENABL E_SET      | R/W1TS | 0h      | Interrupt Enable Set Register for ram_ramecc0_pend      |
| 1     | PSIL_FIFO_RAMECC_EN ABLE_SET | R/W1TS | 0h      | Interrupt Enable Set Register for psil_fifo_ramecc_pend |
| 0     | BUSECC_ENABLE_SET            | R/W1TS | 0h      | Interrupt Enable Set Register for busecc_pend           |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.6.1.2.12 ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register

## 14.8.6.1.2.12.1 ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register (Offset = 1C0h) [reset = 0h]

Interrupt Enable Clear Register 0

Return to Summary Table

Table 14-19139. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 0070 E1C0h         |

## Figure 14-9462. ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Name Register

| 31                           | 30                           | 29                       | 28                       | 27                       | 26                       | 25                            | 24                 |
|------------------------------|------------------------------|--------------------------|--------------------------|--------------------------|--------------------------|-------------------------------|--------------------|
| RESERVED                     | RESERVED                     | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                      | RESERVED           |
| NONE                         | NONE                         | NONE                     | NONE                     | NONE                     | NONE                     | NONE                          | NONE               |
| 0h                           | 0h                           | 0h                       | 0h                       | 0h                       | 0h                       | 0h                            | 0h                 |
| 23                           | 22                           | 21                       | 20                       | 19                       | 18                       | 17                            | 16                 |
| RESERVED                     | RESERVED                     | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                      | RESERVED           |
| NONE                         | NONE                         | NONE                     | NONE                     | NONE                     | NONE                     | NONE                          | NONE               |
| 0h                           | 0h                           | 0h                       | 0h                       | 0h                       | 0h                       | 0h                            | 0h                 |
| 15                           | 14                           | 13                       | 12                       | 11                       | 10                       | 9                             | 8                  |
| RESERVED                     | RESERVED                     | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                 | RESERVED                      | RESERVED           |
| NONE                         | NONE                         | NONE                     | NONE                     | NONE                     | NONE                     | NONE                          | NONE               |
| 0h                           | 0h                           | 0h                       | 0h                       | 0h                       | 0h                       | 0h                            | 0h                 |
| 7                            | 6                            | 5                        | 4                        | 3                        | 2                        | 1                             | 0                  |
| VP1_FIFO_RA MECC_ENABL E_CLR | VP0_FIFO_RA MECC_ENABL E_CLR | RAM_RAMECC 3_ENABLE_CL R | RAM_RAMECC 2_ENABLE_CL R | RAM_RAMECC 1_ENABLE_CL R | RAM_RAMECC 0_ENABLE_CL R | PSIL_FIFO_RA MECC_ENABL E_CLR | BUSECC_ENA BLE_CLR |
| R/W1TC                       | R/W1TC                       | R/W1TC                   | R/W1TC                   | R/W1TC                   | R/W1TC                   | R/W1TC                        | R/W1TC             |
| 0h                           | 0h                           | 0h                       | 0h                       | 0h                       | 0h                       | 0h                            | 0h                 |

## Table 14-19140. ECC\_AGGR\_DED\_ENABLE\_CLR\_REG0 Register Field Descriptions

| Bit   | Field                        | Type   | Reset   | Description                                               |
|-------|------------------------------|--------|---------|-----------------------------------------------------------|
| 31:8  | RESERVED                     | NONE   | 0h      | Reserved                                                  |
| 7     | VP1_FIFO_RAMECC_EN ABLE_CLR  | R/W1TC | 0h      | Interrupt Enable Clear Register for vp1_fifo_ramecc_pend  |
| 6     | VP0_FIFO_RAMECC_EN ABLE_CLR  | R/W1TC | 0h      | Interrupt Enable Clear Register for vp0_fifo_ramecc_pend  |
| 5     | RAM_RAMECC3_ENABL E_CLR      | R/W1TC | 0h      | Interrupt Enable Clear Register for ram_ramecc3_pend      |
| 4     | RAM_RAMECC2_ENABL E_CLR      | R/W1TC | 0h      | Interrupt Enable Clear Register for ram_ramecc2_pend      |
| 3     | RAM_RAMECC1_ENABL E_CLR      | R/W1TC | 0h      | Interrupt Enable Clear Register for ram_ramecc1_pend      |
| 2     | RAM_RAMECC0_ENABL E_CLR      | R/W1TC | 0h      | Interrupt Enable Clear Register for ram_ramecc0_pend      |
| 1     | PSIL_FIFO_RAMECC_EN ABLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register for psil_fifo_ramecc_pend |
| 0     | BUSECC_ENABLE_CLR            | R/W1TC | 0h      | Interrupt Enable Clear Register for busecc_pend           |

## 14.8.6.1.2.13 ECC\_AGGR\_AGGR\_ENABLE\_SET Register

## 14.8.6.1.2.13.1 ECC\_AGGR\_AGGR\_ENABLE\_SET Register (Offset = 200h) [reset = 0h]

AGGR interrupt enable set Register

Return to Summary Table

## Table 14-19141. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 0070 E200h         |

## Figure 14-9463. ECC\_AGGR\_AGGR\_ENABLE\_SET Name Register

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

## Table 14-19142. ECC\_AGGR\_AGGR\_ENABLE\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                   |
|-------|----------|--------|---------|-----------------------------------------------|
| 31:2  | RESERVED | NONE   | 0h      | Reserved                                      |
| 1     | TIMEOUT  | R/W1TS | 0h      | interrupt enable set for svbus timeout errors |
| 0     | PARITY   | R/W1TS | 0h      | interrupt enable set for parity errors        |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.6.1.2.14 ECC\_AGGR\_AGGR\_ENABLE\_CLR Register

## 14.8.6.1.2.14.1 ECC\_AGGR\_AGGR\_ENABLE\_CLR Register (Offset = 204h) [reset = 0h]

AGGR interrupt enable clear Register

Return to Summary Table

## Table 14-19143. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 0070 E204h         |

## Figure 14-9464. ECC\_AGGR\_AGGR\_ENABLE\_CLR Name Register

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

## Table 14-19144. ECC\_AGGR\_AGGR\_ENABLE\_CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                     |
|-------|----------|--------|---------|-------------------------------------------------|
| 31:2  | RESERVED | NONE   | 0h      | Reserved                                        |
| 1     | TIMEOUT  | R/W1TC | 0h      | interrupt enable clear for svbus timeout errors |
| 0     | PARITY   | R/W1TC | 0h      | interrupt enable clear for parity errors        |

## 14.8.6.1.2.15 ECC\_AGGR\_AGGR\_STATUS\_SET Register

## 14.8.6.1.2.15.1 ECC\_AGGR\_AGGR\_STATUS\_SET Register (Offset = 208h) [reset = 0h]

AGGR interrupt status set Register

Return to Summary Table

## Table 14-19145. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 0070 E208h         |

## Figure 14-9465. ECC\_AGGR\_AGGR\_STATUS\_SET Name Register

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

## Table 14-19146. ECC\_AGGR\_AGGR\_STATUS\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                   |
|-------|----------|--------|---------|-----------------------------------------------|
| 31:4  | RESERVED | NONE   | 0h      | Reserved                                      |
| 3:2   | TIMEOUT  | R/WI   | 0h      | interrupt status set for svbus timeout errors |
| 1:0   | PARITY   | R/WI   | 0h      | interrupt status set for parity errors        |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.6.1.2.16 ECC\_AGGR\_AGGR\_STATUS\_CLR Register

## 14.8.6.1.2.16.1 ECC\_AGGR\_AGGR\_STATUS\_CLR Register (Offset = 20Ch) [reset = 0h]

AGGR interrupt status clear Register

Return to Summary Table

## Table 14-19147. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 0070 E20Ch         |

## Figure 14-9466. ECC\_AGGR\_AGGR\_STATUS\_CLR Name Register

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

## Table 14-19148. ECC\_AGGR\_AGGR\_STATUS\_CLR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                     |
|-------|----------|--------|---------|-------------------------------------------------|
| 31:4  | RESERVED | NONE   | 0h      | Reserved                                        |
| 3:2   | TIMEOUT  | R/WD   | 0h      | interrupt status clear for svbus timeout errors |
| 1:0   | PARITY   | R/WD   | 0h      | interrupt status clear for parity errors        |

## 14.8.6.1.2.17 INTD\_CFG\_REVISION Register

## 14.8.6.1.2.17.1 INTD\_CFG\_REVISION Register (Offset = 0h) [reset = 6690A200h]

Revision Register

Return to Summary Table

## Table 14-19149. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 0000h         |

## Figure 14-9467. INTD\_CFG\_REVISION Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24       |
|----------|----------|----------|----------|----------|----------|----------|----------|
| SCHEME   | SCHEME   | BU       | BU       | FUNCTION | FUNCTION | FUNCTION | FUNCTION |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 1h       | 1h       | 2h       | 2h       | 690h     | 690h     | 690h     | 690h     |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16       |
| FUNCTION | FUNCTION | FUNCTION | FUNCTION | FUNCTION | FUNCTION | FUNCTION | FUNCTION |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 690h     | 690h     | 690h     | 690h     | 690h     | 690h     | 690h     | 690h     |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8        |
| RTLVER   | RTLVER   | RTLVER   | RTLVER   | RTLVER   | MAJREV   | MAJREV   | MAJREV   |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 14h      | 14h      | 14h      | 14h      | 14h      | 2h       | 2h       | 2h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| CUSTOM   | CUSTOM   | MINREV   | MINREV   | MINREV   | MINREV   | MINREV   | MINREV   |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19150. INTD\_CFG\_REVISION Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description     |
|-------|----------|--------|---------|-----------------|
| 31:30 | SCHEME   | R      | 1h      | Scheme          |
| 29:28 | BU       | R      | 2h      | BU              |
| 27:16 | FUNCTION | R      | 690h    | Module ID       |
| 15:11 | RTLVER   | R      | 14h     | RTL revisions   |
| 10:8  | MAJREV   | R      | 2h      | Major revision  |
| 7:6   | CUSTOM   | R      | 0h      | Custom revision |
| 5:0   | MINREV   | R      | 0h      | Minor revision  |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.18 INTD\_CFG\_EOI\_REG Register

## 14.8.6.1.2.18.1 INTD\_CFG\_EOI\_REG Register (Offset = 10h) [reset = 0h]

End of Interrupt Register

Return to Summary Table

## Table 14-19151. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 0010h         |

## Figure 14-9468. INTD\_CFG\_EOI\_REG Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   |
| NONE       | NONE       | NONE       | NONE       | NONE       | NONE       | NONE       | NONE       |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   |
| NONE       | NONE       | NONE       | NONE       | NONE       | NONE       | NONE       | NONE       |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   |
| NONE       | NONE       | NONE       | NONE       | NONE       | NONE       | NONE       | NONE       |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| EOI_VECTOR | EOI_VECTOR | EOI_VECTOR | EOI_VECTOR | EOI_VECTOR | EOI_VECTOR | EOI_VECTOR | EOI_VECTOR |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-19152. INTD\_CFG\_EOI\_REG Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description             |
|-------|------------|--------|---------|-------------------------|
| 31:8  | RESERVED   | NONE   | 0h      | Reserved                |
| 7:0   | EOI_VECTOR | R/W    | 0h      | End of Interrupt Vector |

## 14.8.6.1.2.19 INTD\_CFG\_INTR\_VECTOR\_REG Register

## 14.8.6.1.2.19.1 INTD\_CFG\_INTR\_VECTOR\_REG Register (Offset = 14h) [reset = 0h]

Interrupt Vector Register

Return to Summary Table

## Table 14-19153. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 0014h         |

## Figure 14-9469. INTD\_CFG\_INTR\_VECTOR\_REG Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| INTR_VECTOR | INTR_VECTOR | INTR_VECTOR | INTR_VECTOR | INTR_VECTOR | INTR_VECTOR | INTR_VECTOR | INTR_VECTOR |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| INTR_VECTOR | INTR_VECTOR | INTR_VECTOR | INTR_VECTOR | INTR_VECTOR | INTR_VECTOR | INTR_VECTOR | INTR_VECTOR |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| INTR_VECTOR | INTR_VECTOR | INTR_VECTOR | INTR_VECTOR | INTR_VECTOR | INTR_VECTOR | INTR_VECTOR | INTR_VECTOR |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| INTR_VECTOR | INTR_VECTOR | INTR_VECTOR | INTR_VECTOR | INTR_VECTOR | INTR_VECTOR | INTR_VECTOR | INTR_VECTOR |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-19154. INTD\_CFG\_INTR\_VECTOR\_REG Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description               |
|-------|-------------|--------|---------|---------------------------|
| 31:0  | INTR_VECTOR | R      | 0h      | Interrupt Vector Register |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.8.6.1.2.20 INTD\_CFG\_ENABLE\_REG\_LEVEL\_0 Register

## 14.8.6.1.2.20.1 INTD\_CFG\_ENABLE\_REG\_LEVEL\_0 Register (Offset = 100h) [reset = 0h]

Enable Register 0

Return to Summary Table

## Table 14-19155. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 0100h         |

## Figure 14-9470. INTD\_CFG\_ENABLE\_REG\_LEVEL\_0 Name Register

| 31       | 30       | 29       | 28                                     | 27                                   | 26                                     | 25                                   | 24                              |
|----------|----------|----------|----------------------------------------|--------------------------------------|----------------------------------------|--------------------------------------|---------------------------------|
| RESERVED | RESERVED | RESERVED | RESERVED                               | RESERVED                             | RESERVED                               | RESERVED                             | RESERVED                        |
| NONE     | NONE     | NONE     | NONE                                   | NONE                                 | NONE                                   | NONE                                 | NONE                            |
| 0h       | 0h       | 0h       | 0h                                     | 0h                                   | 0h                                     | 0h                                   | 0h                              |
| 23       | 22       | 21       | 20                                     | 19                                   | 18                                     | 17                                   | 16                              |
| RESERVED | RESERVED | RESERVED | RESERVED                               | RESERVED                             | RESERVED                               | RESERVED                             | RESERVED                        |
| NONE     | NONE     | NONE     | NONE                                   | NONE                                 | NONE                                   | NONE                                 | NONE                            |
| 0h       | 0h       | 0h       | 0h                                     | 0h                                   | 0h                                     | 0h                                   | 0h                              |
| 15       | 14       | 13       | 12                                     | 11                                   | 10                                     | 9                                    | 8                               |
| RESERVED | RESERVED | RESERVED | RESERVED                               | RESERVED                             | RESERVED                               | RESERVED                             | RESERVED                        |
| NONE     | NONE     | NONE     | NONE                                   | NONE                                 | NONE                                   | NONE                                 | NONE                            |
| 0h       | 0h       | 0h       | 0h                                     | 0h                                   | 0h                                     | 0h                                   | 0h                              |
| 7        | 6        | 5        | 4                                      | 3                                    | 2                                      | 1                                    | 0                               |
|          | RESERVED |          | ENABLE_LEVE L_EN_INT_VP1 _ERROVERFL OW | ENABLE_LEVE L_EN_INT_VP1 _ERRINLNFRM | ENABLE_LEVE L_EN_INT_VP0 _ERROVERFL OW | ENABLE_LEVE L_EN_INT_VP0 _ERRINLNFRM | ENABLE_LEVE L_EN_FIFO_O VERFLOW |
|          | NONE     |          | R/W1TS                                 | R/W1TS                               | R/W1TS                                 | R/W1TS                               | R/W1TS                          |
|          | 0h       |          | 0h                                     | 0h                                   | 0h                                     | 0h                                   | 0h                              |

## Table 14-19156. INTD\_CFG\_ENABLE\_REG\_LEVEL\_0 Register Field Descriptions

| Bit   | Field                                | Type   | Reset   | Description                                 |
|-------|--------------------------------------|--------|---------|---------------------------------------------|
| 31:5  | RESERVED                             | NONE   | 0h      | Reserved                                    |
| 4     | ENABLE_LEVEL_EN_INT _VP1_ERROVERFLOW | R/W1TS | 0h      | Enable Set for level_en_int_vp1_erroverflow |
| 3     | ENABLE_LEVEL_EN_INT _VP1_ERRINLNFRM  | R/W1TS | 0h      | Enable Set for level_en_int_vp1_errInLnFrm  |
| 2     | ENABLE_LEVEL_EN_INT _VP0_ERROVERFLOW | R/W1TS | 0h      | Enable Set for level_en_int_vp0_erroverflow |
| 1     | ENABLE_LEVEL_EN_INT _VP0_ERRINLNFRM  | R/W1TS | 0h      | Enable Set for level_en_int_vp0_errInLnFrm  |
| 0     | ENABLE_LEVEL_EN_FIF O_OVERFLOW       | R/W1TS | 0h      | Enable Set for level_en_fifo_overflow       |

## 14.8.6.1.2.21 INTD\_CFG\_ENABLE\_REG\_PULSE\_0 Register

## 14.8.6.1.2.21.1 INTD\_CFG\_ENABLE\_REG\_PULSE\_0 Register (Offset = 104h) [reset = 0h]

Enable Register 1

Return to Summary Table

## Table 14-19157. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 0104h         |

## Figure 14-9471. INTD\_CFG\_ENABLE\_REG\_PULSE\_0 Name Register

| 31       | 30       | 29       | 28                                     | 27                                   | 26                                     | 25                                   | 24                              |
|----------|----------|----------|----------------------------------------|--------------------------------------|----------------------------------------|--------------------------------------|---------------------------------|
| RESERVED | RESERVED | RESERVED | RESERVED                               | RESERVED                             | RESERVED                               | RESERVED                             | RESERVED                        |
| NONE     | NONE     | NONE     | NONE                                   | NONE                                 | NONE                                   | NONE                                 | NONE                            |
| 0h       | 0h       | 0h       | 0h                                     | 0h                                   | 0h                                     | 0h                                   | 0h                              |
| 23       | 22       | 21       | 20                                     | 19                                   | 18                                     | 17                                   | 16                              |
| RESERVED | RESERVED | RESERVED | RESERVED                               | RESERVED                             | RESERVED                               | RESERVED                             | RESERVED                        |
| NONE     | NONE     | NONE     | NONE                                   | NONE                                 | NONE                                   | NONE                                 | NONE                            |
| 0h       | 0h       | 0h       | 0h                                     | 0h                                   | 0h                                     | 0h                                   | 0h                              |
| 15       | 14       | 13       | 12                                     | 11                                   | 10                                     | 9                                    | 8                               |
| RESERVED | RESERVED | RESERVED | RESERVED                               | RESERVED                             | RESERVED                               | RESERVED                             | RESERVED                        |
| NONE     | NONE     | NONE     | NONE                                   | NONE                                 | NONE                                   | NONE                                 | NONE                            |
| 0h       | 0h       | 0h       | 0h                                     | 0h                                   | 0h                                     | 0h                                   | 0h                              |
| 7        | 6        | 5        | 4                                      | 3                                    | 2                                      | 1                                    | 0                               |
|          | RESERVED |          | ENABLE_PULS E_EN_INT_VP1 _ERROVERFL OW | ENABLE_PULS E_EN_INT_VP1 _ERRINLNFRM | ENABLE_PULS E_EN_INT_VP0 _ERROVERFL OW | ENABLE_PULS E_EN_INT_VP0 _ERRINLNFRM | ENABLE_PULS E_EN_FIFO_O VERFLOW |
|          | NONE     |          | R/W1TS                                 | R/W1TS                               | R/W1TS                                 | R/W1TS                               | R/W1TS                          |
|          | 0h       |          | 0h                                     | 0h                                   | 0h                                     | 0h                                   | 0h                              |

## Table 14-19158. INTD\_CFG\_ENABLE\_REG\_PULSE\_0 Register Field Descriptions

| Bit   | Field                                | Type   | Reset   | Description                                 |
|-------|--------------------------------------|--------|---------|---------------------------------------------|
| 31:5  | RESERVED                             | NONE   | 0h      | Reserved                                    |
| 4     | ENABLE_PULSE_EN_INT _VP1_ERROVERFLOW | R/W1TS | 0h      | Enable Set for pulse_en_int_vp1_erroverflow |
| 3     | ENABLE_PULSE_EN_INT _VP1_ERRINLNFRM  | R/W1TS | 0h      | Enable Set for pulse_en_int_vp1_errInLnFrm  |
| 2     | ENABLE_PULSE_EN_INT _VP0_ERROVERFLOW | R/W1TS | 0h      | Enable Set for pulse_en_int_vp0_erroverflow |
| 1     | ENABLE_PULSE_EN_INT _VP0_ERRINLNFRM  | R/W1TS | 0h      | Enable Set for pulse_en_int_vp0_errInLnFrm  |
| 0     | ENABLE_PULSE_EN_FIF O_OVERFLOW       | R/W1TS | 0h      | Enable Set for pulse_en_fifo_overflow       |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.8.6.1.2.22 INTD\_CFG\_ENABLE\_CLR\_REG\_LEVEL\_0 Register

## 14.8.6.1.2.22.1 INTD\_CFG\_ENABLE\_CLR\_REG\_LEVEL\_0 Register (Offset = 300h) [reset = 0h]

Enable Clear Register 0

Return to Summary Table

## Table 14-19159. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 0300h         |

## Figure 14-9472. INTD\_CFG\_ENABLE\_CLR\_REG\_LEVEL\_0 Name Register

| 31       | 30       | 29       | 28                                         | 27                                        | 26                                         | 25                                        | 24                                   |
|----------|----------|----------|--------------------------------------------|-------------------------------------------|--------------------------------------------|-------------------------------------------|--------------------------------------|
| RESERVED | RESERVED | RESERVED | RESERVED                                   | RESERVED                                  | RESERVED                                   | RESERVED                                  | RESERVED                             |
| NONE     | NONE     | NONE     | NONE                                       | NONE                                      | NONE                                       | NONE                                      | NONE                                 |
| 0h       | 0h       | 0h       | 0h                                         | 0h                                        | 0h                                         | 0h                                        | 0h                                   |
| 23       | 22       | 21       | 20                                         | 19                                        | 18                                         | 17                                        | 16                                   |
| RESERVED | RESERVED | RESERVED | RESERVED                                   | RESERVED                                  | RESERVED                                   | RESERVED                                  | RESERVED                             |
| NONE     | NONE     | NONE     | NONE                                       | NONE                                      | NONE                                       | NONE                                      | NONE                                 |
| 0h       | 0h       | 0h       | 0h                                         | 0h                                        | 0h                                         | 0h                                        | 0h                                   |
| 15       | 14       | 13       | 12                                         | 11                                        | 10                                         | 9                                         | 8                                    |
| RESERVED | RESERVED | RESERVED | RESERVED                                   | RESERVED                                  | RESERVED                                   | RESERVED                                  | RESERVED                             |
| NONE     | NONE     | NONE     | NONE                                       | NONE                                      | NONE                                       | NONE                                      | NONE                                 |
| 0h       | 0h       | 0h       | 0h                                         | 0h                                        | 0h                                         | 0h                                        | 0h                                   |
| 7        | 6        | 5        | 4                                          | 3                                         | 2                                          | 1                                         | 0                                    |
|          | RESERVED |          | ENABLE_LEVE L_EN_INT_VP1 _ERROVERFL OW_CLR | ENABLE_LEVE L_EN_INT_VP1 _ERRINLNFRM _CLR | ENABLE_LEVE L_EN_INT_VP0 _ERROVERFL OW_CLR | ENABLE_LEVE L_EN_INT_VP0 _ERRINLNFRM _CLR | ENABLE_LEVE L_EN_FIFO_O VERFLOW_CL R |
|          | NONE     |          | R/W1TC                                     | R/W1TC                                    | R/W1TC                                     | R/W1TC                                    | R/W1TC                               |
|          | 0h       |          | 0h                                         | 0h                                        | 0h                                         | 0h                                        | 0h                                   |

## Table 14-19160. INTD\_CFG\_ENABLE\_CLR\_REG\_LEVEL\_0 Register Field Descriptions

| Bit   | Field                                     | Type   | Reset   | Description                                   |
|-------|-------------------------------------------|--------|---------|-----------------------------------------------|
| 31:5  | RESERVED                                  | NONE   | 0h      | Reserved                                      |
| 4     | ENABLE_LEVEL_EN_INT _VP1_ERROVERFLOW_ CLR | R/W1TC | 0h      | Enable Clear for level_en_int_vp1_erroverflow |
| 3     | ENABLE_LEVEL_EN_INT _VP1_ERRINLNFRM_CL R  | R/W1TC | 0h      | Enable Clear for level_en_int_vp1_errInLnFrm  |
| 2     | ENABLE_LEVEL_EN_INT _VP0_ERROVERFLOW_ CLR | R/W1TC | 0h      | Enable Clear for level_en_int_vp0_erroverflow |
| 1     | ENABLE_LEVEL_EN_INT _VP0_ERRINLNFRM_CL R  | R/W1TC | 0h      | Enable Clear for level_en_int_vp0_errInLnFrm  |
| 0     | ENABLE_LEVEL_EN_FIF O_OVERFLOW_CLR        | R/W1TC | 0h      | Enable Clear for level_en_fifo_overflow       |

## 14.8.6.1.2.23 INTD\_CFG\_ENABLE\_CLR\_REG\_PULSE\_0 Register

## 14.8.6.1.2.23.1 INTD\_CFG\_ENABLE\_CLR\_REG\_PULSE\_0 Register (Offset = 304h) [reset = 0h]

Enable Clear Register 1

Return to Summary Table

## Table 14-19161. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 0304h         |

## Figure 14-9473. INTD\_CFG\_ENABLE\_CLR\_REG\_PULSE\_0 Name Register

| 31       | 30       | 29       | 28                                         | 27                                        | 26                                         | 25                                        | 24                                   |
|----------|----------|----------|--------------------------------------------|-------------------------------------------|--------------------------------------------|-------------------------------------------|--------------------------------------|
| RESERVED | RESERVED | RESERVED | RESERVED                                   | RESERVED                                  | RESERVED                                   | RESERVED                                  | RESERVED                             |
| NONE     | NONE     | NONE     | NONE                                       | NONE                                      | NONE                                       | NONE                                      | NONE                                 |
| 0h       | 0h       | 0h       | 0h                                         | 0h                                        | 0h                                         | 0h                                        | 0h                                   |
| 23       | 22       | 21       | 20                                         | 19                                        | 18                                         | 17                                        | 16                                   |
| RESERVED | RESERVED | RESERVED | RESERVED                                   | RESERVED                                  | RESERVED                                   | RESERVED                                  | RESERVED                             |
| NONE     | NONE     | NONE     | NONE                                       | NONE                                      | NONE                                       | NONE                                      | NONE                                 |
| 0h       | 0h       | 0h       | 0h                                         | 0h                                        | 0h                                         | 0h                                        | 0h                                   |
| 15       | 14       | 13       | 12                                         | 11                                        | 10                                         | 9                                         | 8                                    |
| RESERVED | RESERVED | RESERVED | RESERVED                                   | RESERVED                                  | RESERVED                                   | RESERVED                                  | RESERVED                             |
| NONE     | NONE     | NONE     | NONE                                       | NONE                                      | NONE                                       | NONE                                      | NONE                                 |
| 0h       | 0h       | 0h       | 0h                                         | 0h                                        | 0h                                         | 0h                                        | 0h                                   |
| 7        | 6        | 5        | 4                                          | 3                                         | 2                                          | 1                                         | 0                                    |
|          | RESERVED |          | ENABLE_PULS E_EN_INT_VP1 _ERROVERFL OW_CLR | ENABLE_PULS E_EN_INT_VP1 _ERRINLNFRM _CLR | ENABLE_PULS E_EN_INT_VP0 _ERROVERFL OW_CLR | ENABLE_PULS E_EN_INT_VP0 _ERRINLNFRM _CLR | ENABLE_PULS E_EN_FIFO_O VERFLOW_CL R |
|          | NONE     |          | R/W1TC                                     | R/W1TC                                    | R/W1TC                                     | R/W1TC                                    | R/W1TC                               |
|          | 0h       |          | 0h                                         | 0h                                        | 0h                                         | 0h                                        | 0h                                   |

## Table 14-19162. INTD\_CFG\_ENABLE\_CLR\_REG\_PULSE\_0 Register Field Descriptions

| Bit   | Field                                     | Type   | Reset   | Description                                   |
|-------|-------------------------------------------|--------|---------|-----------------------------------------------|
| 31:5  | RESERVED                                  | NONE   | 0h      | Reserved                                      |
| 4     | ENABLE_PULSE_EN_INT _VP1_ERROVERFLOW_ CLR | R/W1TC | 0h      | Enable Clear for pulse_en_int_vp1_erroverflow |
| 3     | ENABLE_PULSE_EN_INT _VP1_ERRINLNFRM_CL R  | R/W1TC | 0h      | Enable Clear for pulse_en_int_vp1_errInLnFrm  |
| 2     | ENABLE_PULSE_EN_INT _VP0_ERROVERFLOW_ CLR | R/W1TC | 0h      | Enable Clear for pulse_en_int_vp0_erroverflow |
| 1     | ENABLE_PULSE_EN_INT _VP0_ERRINLNFRM_CL R  | R/W1TC | 0h      | Enable Clear for pulse_en_int_vp0_errInLnFrm  |
| 0     | ENABLE_PULSE_EN_FIF O_OVERFLOW_CLR        | R/W1TC | 0h      | Enable Clear for pulse_en_fifo_overflow       |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.8.6.1.2.24 INTD\_CFG\_STATUS\_REG\_LEVEL\_0 Register

## 14.8.6.1.2.24.1 INTD\_CFG\_STATUS\_REG\_LEVEL\_0 Register (Offset = 500h) [reset = 0h]

Status Register 0

Return to Summary Table

## Table 14-19163. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 0500h         |

## Figure 14-9474. INTD\_CFG\_STATUS\_REG\_LEVEL\_0 Name Register

| 31       | 30       | 29       | 28                                 | 27                                | 26                                 | 25                                | 24                           |
|----------|----------|----------|------------------------------------|-----------------------------------|------------------------------------|-----------------------------------|------------------------------|
| RESERVED | RESERVED | RESERVED | RESERVED                           | RESERVED                          | RESERVED                           | RESERVED                          | RESERVED                     |
| NONE     | NONE     | NONE     | NONE                               | NONE                              | NONE                               | NONE                              | NONE                         |
| 0h       | 0h       | 0h       | 0h                                 | 0h                                | 0h                                 | 0h                                | 0h                           |
| 23       | 22       | 21       | 20                                 | 19                                | 18                                 | 17                                | 16                           |
| RESERVED | RESERVED | RESERVED | RESERVED                           | RESERVED                          | RESERVED                           | RESERVED                          | RESERVED                     |
| NONE     | NONE     | NONE     | NONE                               | NONE                              | NONE                               | NONE                              | NONE                         |
| 0h       | 0h       | 0h       | 0h                                 | 0h                                | 0h                                 | 0h                                | 0h                           |
| 15       | 14       | 13       | 12                                 | 11                                | 10                                 | 9                                 | 8                            |
| RESERVED | RESERVED | RESERVED | RESERVED                           | RESERVED                          | RESERVED                           | RESERVED                          | RESERVED                     |
| NONE     | NONE     | NONE     | NONE                               | NONE                              | NONE                               | NONE                              | NONE                         |
| 0h       | 0h       | 0h       | 0h                                 | 0h                                | 0h                                 | 0h                                | 0h                           |
| 7        | 6        | 5        | 4                                  | 3                                 | 2                                  | 1                                 | 0                            |
|          | RESERVED |          | STATUS_LEVE L_INT_VP1_ER ROVERFLOW | STATUS_LEVE L_INT_VP1_ER RINLNFRM | STATUS_LEVE L_INT_VP0_ER ROVERFLOW | STATUS_LEVE L_INT_VP0_ER RINLNFRM | STATUS_LEVE L_FIFO_OVER FLOW |
|          | NONE     |          | R/W1TS                             | R/W1TS                            | R/W1TS                             | R/W1TS                            | R/W1TS                       |
|          | 0h       |          | 0h                                 | 0h                                | 0h                                 | 0h                                | 0h                           |

## Table 14-19164. INTD\_CFG\_STATUS\_REG\_LEVEL\_0 Register Field Descriptions

| Bit   | Field                             | Type   | Reset   | Description                                              |
|-------|-----------------------------------|--------|---------|----------------------------------------------------------|
| 31:5  | RESERVED                          | NONE   | 0h      | Reserved                                                 |
| 4     | STATUS_LEVEL_INT_VP 1_ERROVERFLOW | R/W1TS | 0h      | Status ,write 1 to set, for level_en_int_vp1_erroverflow |
| 3     | STATUS_LEVEL_INT_VP 1_ERRINLNFRM  | R/W1TS | 0h      | Status ,write 1 to set, for level_en_int_vp1_errInLnFrm  |
| 2     | STATUS_LEVEL_INT_VP 0_ERROVERFLOW | R/W1TS | 0h      | Status ,write 1 to set, for level_en_int_vp0_erroverflow |
| 1     | STATUS_LEVEL_INT_VP 0_ERRINLNFRM  | R/W1TS | 0h      | Status ,write 1 to set, for level_en_int_vp0_errInLnFrm  |
| 0     | STATUS_LEVEL_FIFO_O VERFLOW       | R/W1TS | 0h      | Status ,write 1 to set, for level_en_fifo_overflow       |

## 14.8.6.1.2.25 INTD\_CFG\_STATUS\_REG\_PULSE\_0 Register

## 14.8.6.1.2.25.1 INTD\_CFG\_STATUS\_REG\_PULSE\_0 Register (Offset = 504h) [reset = 0h]

Status Register 1

Return to Summary Table

## Table 14-19165. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 0504h         |

## Figure 14-9475. INTD\_CFG\_STATUS\_REG\_PULSE\_0 Name Register

| 31       | 30       | 29       | 28                                 | 27                                | 26                                 | 25                                | 24                           |
|----------|----------|----------|------------------------------------|-----------------------------------|------------------------------------|-----------------------------------|------------------------------|
| RESERVED | RESERVED | RESERVED | RESERVED                           | RESERVED                          | RESERVED                           | RESERVED                          | RESERVED                     |
| NONE     | NONE     | NONE     | NONE                               | NONE                              | NONE                               | NONE                              | NONE                         |
| 0h       | 0h       | 0h       | 0h                                 | 0h                                | 0h                                 | 0h                                | 0h                           |
| 23       | 22       | 21       | 20                                 | 19                                | 18                                 | 17                                | 16                           |
| RESERVED | RESERVED | RESERVED | RESERVED                           | RESERVED                          | RESERVED                           | RESERVED                          | RESERVED                     |
| NONE     | NONE     | NONE     | NONE                               | NONE                              | NONE                               | NONE                              | NONE                         |
| 0h       | 0h       | 0h       | 0h                                 | 0h                                | 0h                                 | 0h                                | 0h                           |
| 15       | 14       | 13       | 12                                 | 11                                | 10                                 | 9                                 | 8                            |
| RESERVED | RESERVED | RESERVED | RESERVED                           | RESERVED                          | RESERVED                           | RESERVED                          | RESERVED                     |
| NONE     | NONE     | NONE     | NONE                               | NONE                              | NONE                               | NONE                              | NONE                         |
| 0h       | 0h       | 0h       | 0h                                 | 0h                                | 0h                                 | 0h                                | 0h                           |
| 7        | 6        | 5        | 4                                  | 3                                 | 2                                  | 1                                 | 0                            |
|          | RESERVED |          | STATUS_PULS E_INT_VP1_ER ROVERFLOW | STATUS_PULS E_INT_VP1_ER RINLNFRM | STATUS_PULS E_INT_VP0_ER ROVERFLOW | STATUS_PULS E_INT_VP0_ER RINLNFRM | STATUS_PULS E_FIFO_OVER FLOW |
|          | NONE     |          | R/W1TS                             | R/W1TS                            | R/W1TS                             | R/W1TS                            | R/W1TS                       |
|          | 0h       |          | 0h                                 | 0h                                | 0h                                 | 0h                                | 0h                           |

## Table 14-19166. INTD\_CFG\_STATUS\_REG\_PULSE\_0 Register Field Descriptions

| Bit   | Field                             | Type   | Reset   | Description                                              |
|-------|-----------------------------------|--------|---------|----------------------------------------------------------|
| 31:5  | RESERVED                          | NONE   | 0h      | Reserved                                                 |
| 4     | STATUS_PULSE_INT_VP 1_ERROVERFLOW | R/W1TS | 0h      | Status ,write 1 to set, for pulse_en_int_vp1_erroverflow |
| 3     | STATUS_PULSE_INT_VP 1_ERRINLNFRM  | R/W1TS | 0h      | Status ,write 1 to set, for pulse_en_int_vp1_errInLnFrm  |
| 2     | STATUS_PULSE_INT_VP 0_ERROVERFLOW | R/W1TS | 0h      | Status ,write 1 to set, for pulse_en_int_vp0_erroverflow |
| 1     | STATUS_PULSE_INT_VP 0_ERRINLNFRM  | R/W1TS | 0h      | Status ,write 1 to set, for pulse_en_int_vp0_errInLnFrm  |
| 0     | STATUS_PULSE_FIFO_O VERFLOW       | R/W1TS | 0h      | Status ,write 1 to set, for pulse_en_fifo_overflow       |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.6.1.2.26 INTD\_CFG\_STATUS\_CLR\_REG\_LEVEL\_0 Register

## 14.8.6.1.2.26.1 INTD\_CFG\_STATUS\_CLR\_REG\_LEVEL\_0 Register (Offset = 700h) [reset = 0h]

Status Clear Register 0

Return to Summary Table

## Table 14-19167. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 0700h         |

## Figure 14-9476. INTD\_CFG\_STATUS\_CLR\_REG\_LEVEL\_0 Name Register

| 31       | 30       | 29       | 28                                      | 27                                     | 26                                      | 25                                     | 24                               |
|----------|----------|----------|-----------------------------------------|----------------------------------------|-----------------------------------------|----------------------------------------|----------------------------------|
| RESERVED | RESERVED | RESERVED | RESERVED                                | RESERVED                               | RESERVED                                | RESERVED                               | RESERVED                         |
| NONE     | NONE     | NONE     | NONE                                    | NONE                                   | NONE                                    | NONE                                   | NONE                             |
| 0h       | 0h       | 0h       | 0h                                      | 0h                                     | 0h                                      | 0h                                     | 0h                               |
| 23       | 22       | 21       | 20                                      | 19                                     | 18                                      | 17                                     | 16                               |
| RESERVED | RESERVED | RESERVED | RESERVED                                | RESERVED                               | RESERVED                                | RESERVED                               | RESERVED                         |
| NONE     | NONE     | NONE     | NONE                                    | NONE                                   | NONE                                    | NONE                                   | NONE                             |
| 0h       | 0h       | 0h       | 0h                                      | 0h                                     | 0h                                      | 0h                                     | 0h                               |
| 15       | 14       | 13       | 12                                      | 11                                     | 10                                      | 9                                      | 8                                |
| RESERVED | RESERVED | RESERVED | RESERVED                                | RESERVED                               | RESERVED                                | RESERVED                               | RESERVED                         |
| NONE     | NONE     | NONE     | NONE                                    | NONE                                   | NONE                                    | NONE                                   | NONE                             |
| 0h       | 0h       | 0h       | 0h                                      | 0h                                     | 0h                                      | 0h                                     | 0h                               |
| 7        | 6        | 5        | 4                                       | 3                                      | 2                                       | 1                                      | 0                                |
|          | RESERVED |          | STATUS_LEVE L_INT_VP1_ER ROVERFLOW_ CLR | STATUS_LEVE L_INT_VP1_ER RINLNFRM_CL R | STATUS_LEVE L_INT_VP0_ER ROVERFLOW_ CLR | STATUS_LEVE L_INT_VP0_ER RINLNFRM_CL R | STATUS_LEVE L_FIFO_OVER FLOW_CLR |
|          | NONE     |          | R/W1TC                                  | R/W1TC                                 | R/W1TC                                  | R/W1TC                                 | R/W1TC                           |
|          | 0h       |          | 0h                                      | 0h                                     | 0h                                      | 0h                                     | 0h                               |

## Table 14-19168. INTD\_CFG\_STATUS\_CLR\_REG\_LEVEL\_0 Register Field Descriptions

| Bit   | Field                                 | Type   | Reset   | Description                                                |
|-------|---------------------------------------|--------|---------|------------------------------------------------------------|
| 31:5  | RESERVED                              | NONE   | 0h      | Reserved                                                   |
| 4     | STATUS_LEVEL_INT_VP 1_ERROVERFLOW_CLR | R/W1TC | 0h      | Status ,write 1 to clear, for level_en_int_vp1_erroverflow |
| 3     | STATUS_LEVEL_INT_VP 1_ERRINLNFRM_CLR  | R/W1TC | 0h      | Status ,write 1 to clear, for level_en_int_vp1_errInLnFrm  |
| 2     | STATUS_LEVEL_INT_VP 0_ERROVERFLOW_CLR | R/W1TC | 0h      | Status ,write 1 to clear, for level_en_int_vp0_erroverflow |
| 1     | STATUS_LEVEL_INT_VP 0_ERRINLNFRM_CLR  | R/W1TC | 0h      | Status ,write 1 to clear, for level_en_int_vp0_errInLnFrm  |
| 0     | STATUS_LEVEL_FIFO_O VERFLOW_CLR       | R/W1TC | 0h      | Status ,write 1 to clear, for level_en_fifo_overflow       |

## 14.8.6.1.2.27 INTD\_CFG\_STATUS\_CLR\_REG\_PULSE\_0 Register

## 14.8.6.1.2.27.1 INTD\_CFG\_STATUS\_CLR\_REG\_PULSE\_0 Register (Offset = 704h) [reset = 0h]

Status Clear Register 1

Return to Summary Table

## Table 14-19169. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 0704h         |

## Figure 14-9477. INTD\_CFG\_STATUS\_CLR\_REG\_PULSE\_0 Name Register

| 31       | 30       | 29       | 28                                      | 27                                     | 26                                      | 25                                     | 24                               |
|----------|----------|----------|-----------------------------------------|----------------------------------------|-----------------------------------------|----------------------------------------|----------------------------------|
| RESERVED | RESERVED | RESERVED | RESERVED                                | RESERVED                               | RESERVED                                | RESERVED                               | RESERVED                         |
| NONE     | NONE     | NONE     | NONE                                    | NONE                                   | NONE                                    | NONE                                   | NONE                             |
| 0h       | 0h       | 0h       | 0h                                      | 0h                                     | 0h                                      | 0h                                     | 0h                               |
| 23       | 22       | 21       | 20                                      | 19                                     | 18                                      | 17                                     | 16                               |
| RESERVED | RESERVED | RESERVED | RESERVED                                | RESERVED                               | RESERVED                                | RESERVED                               | RESERVED                         |
| NONE     | NONE     | NONE     | NONE                                    | NONE                                   | NONE                                    | NONE                                   | NONE                             |
| 0h       | 0h       | 0h       | 0h                                      | 0h                                     | 0h                                      | 0h                                     | 0h                               |
| 15       | 14       | 13       | 12                                      | 11                                     | 10                                      | 9                                      | 8                                |
| RESERVED | RESERVED | RESERVED | RESERVED                                | RESERVED                               | RESERVED                                | RESERVED                               | RESERVED                         |
| NONE     | NONE     | NONE     | NONE                                    | NONE                                   | NONE                                    | NONE                                   | NONE                             |
| 0h       | 0h       | 0h       | 0h                                      | 0h                                     | 0h                                      | 0h                                     | 0h                               |
| 7        | 6        | 5        | 4                                       | 3                                      | 2                                       | 1                                      | 0                                |
|          | RESERVED |          | STATUS_PULS E_INT_VP1_ER ROVERFLOW_ CLR | STATUS_PULS E_INT_VP1_ER RINLNFRM_CL R | STATUS_PULS E_INT_VP0_ER ROVERFLOW_ CLR | STATUS_PULS E_INT_VP0_ER RINLNFRM_CL R | STATUS_PULS E_FIFO_OVER FLOW_CLR |
|          | NONE     |          | R/W1TC                                  | R/W1TC                                 | R/W1TC                                  | R/W1TC                                 | R/W1TC                           |
|          | 0h       |          | 0h                                      | 0h                                     | 0h                                      | 0h                                     | 0h                               |

## Table 14-19170. INTD\_CFG\_STATUS\_CLR\_REG\_PULSE\_0 Register Field Descriptions

| Bit   | Field                                 | Type   | Reset   | Description                                                |
|-------|---------------------------------------|--------|---------|------------------------------------------------------------|
| 31:5  | RESERVED                              | NONE   | 0h      | Reserved                                                   |
| 4     | STATUS_PULSE_INT_VP 1_ERROVERFLOW_CLR | R/W1TC | 0h      | Status ,write 1 to clear, for pulse_en_int_vp1_erroverflow |
| 3     | STATUS_PULSE_INT_VP 1_ERRINLNFRM_CLR  | R/W1TC | 0h      | Status ,write 1 to clear, for pulse_en_int_vp1_errInLnFrm  |
| 2     | STATUS_PULSE_INT_VP 0_ERROVERFLOW_CLR | R/W1TC | 0h      | Status ,write 1 to clear, for pulse_en_int_vp0_erroverflow |
| 1     | STATUS_PULSE_INT_VP 0_ERRINLNFRM_CLR  | R/W1TC | 0h      | Status ,write 1 to clear, for pulse_en_int_vp0_errInLnFrm  |
| 0     | STATUS_PULSE_FIFO_O VERFLOW_CLR       | R/W1TC | 0h      | Status ,write 1 to clear, for pulse_en_fifo_overflow       |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.6.1.2.28 INTD\_CFG\_INTR\_VECTOR\_REG\_LEVEL Register

## 14.8.6.1.2.28.1 INTD\_CFG\_INTR\_VECTOR\_REG\_LEVEL Register (Offset = A80h) [reset = 0h]

Interrupt Vector for level

Return to Summary Table

## Table 14-19171. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 0A80h         |

## Figure 14-9478. INTD\_CFG\_INTR\_VECTOR\_REG\_LEVEL Name Register

| 31                | 30                | 29                | 28                | 27                | 26                | 25                | 24                |
|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|
| INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL |
| R                 | R                 | R                 | R                 | R                 | R                 | R                 | R                 |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 23                | 22                | 21                | 20                | 19                | 18                | 17                | 16                |
| INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL |
| R                 | R                 | R                 | R                 | R                 | R                 | R                 | R                 |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 15                | 14                | 13                | 12                | 11                | 10                | 9                 | 8                 |
| INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL |
| R                 | R                 | R                 | R                 | R                 | R                 | R                 | R                 |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 7                 | 6                 | 5                 | 4                 | 3                 | 2                 | 1                 | 0                 |
| INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL | INTR_VECTOR_LEVEL |
| R                 | R                 | R                 | R                 | R                 | R                 | R                 | R                 |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |

## Table 14-19172. INTD\_CFG\_INTR\_VECTOR\_REG\_LEVEL Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description      |
|-------|-------------------|--------|---------|------------------|
| 31:0  | INTR_VECTOR_LEVEL | R      | 0h      | Interrupt Vector |

## 14.8.6.1.2.29 INTD\_CFG\_INTR\_VECTOR\_REG\_PULSE Register

## 14.8.6.1.2.29.1 INTD\_CFG\_INTR\_VECTOR\_REG\_PULSE Register (Offset = A84h) [reset = 0h]

Interrupt Vector for pulse

Return to Summary Table

## Table 14-19173. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 0A84h         |

## Figure 14-9479. INTD\_CFG\_INTR\_VECTOR\_REG\_PULSE Name Register

| 31                | 30                | 29                | 28                | 27                | 26                | 25                | 24                |
|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|
| INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE |
| R                 | R                 | R                 | R                 | R                 | R                 | R                 | R                 |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 23                | 22                | 21                | 20                | 19                | 18                | 17                | 16                |
| INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE |
| R                 | R                 | R                 | R                 | R                 | R                 | R                 | R                 |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 15                | 14                | 13                | 12                | 11                | 10                | 9                 | 8                 |
| INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE |
| R                 | R                 | R                 | R                 | R                 | R                 | R                 | R                 |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 7                 | 6                 | 5                 | 4                 | 3                 | 2                 | 1                 | 0                 |
| INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE | INTR_VECTOR_PULSE |
| R                 | R                 | R                 | R                 | R                 | R                 | R                 | R                 |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |

## Table 14-19174. INTD\_CFG\_INTR\_VECTOR\_REG\_PULSE Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description      |
|-------|-------------------|--------|---------|------------------|
| 31:0  | INTR_VECTOR_PULSE | R      | 0h      | Interrupt Vector |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.30 CSIRX\_DEVICE\_CONFIG Register

## 14.8.6.1.2.30.1 CSIRX\_DEVICE\_CONFIG Register (Offset = 0h) [reset = 8421064Ch]

This register provides information related to the current configuration. This should be read by FW to determine the number of streams available and other associated parameters that will influence how the device should be controlled.

Return to Summary Table

Table 14-19175. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1000h         |

Figure 14-9480. CSIRX\_DEVICE\_CONFIG Name Register

| 31                        | 30                 | 29                        | 28                 | 27                 | 26                        | 25                 | 24                        |
|---------------------------|--------------------|---------------------------|--------------------|--------------------|---------------------------|--------------------|---------------------------|
| STREAM3_MO NITOR_PRESE NT | STREAM3_NUM_PIXELS | STREAM3_NUM_PIXELS        | STREAM3_FIFO_MODE  | STREAM3_FIFO_MODE  | STREAM2_MO NITOR_PRESE NT | STREAM2_NUM_PIXELS | STREAM2_NUM_PIXELS        |
| R                         | R                  | R                         | R                  | R                  | R                         | R                  | R                         |
| 1h                        | 0h                 | 0h                        | 0h                 | 0h                 | 1h                        | 0h                 | 0h                        |
| 23                        | 22                 | 21                        | 20                 | 19                 | 18                        | 17                 | 16                        |
| STREAM2_FIFO_MODE         | STREAM2_FIFO_MODE  | STREAM1_MO NITOR_PRESE NT | STREAM1_NUM_PIXELS | STREAM1_NUM_PIXELS | STREAM1_FIFO_MODE         | STREAM1_FIFO_MODE  | STREAM0_MO NITOR_PRESE NT |
| R                         | R                  | R                         | R                  | R                  | R                         | R                  | R                         |
| 0h                        | 0h                 | 1h                        | 0h                 | 0h                 | 0h                        | 0h                 | 1h                        |
| 15                        | 14                 | 13                        | 12                 | 11                 | 10                        | 9                  | 8                         |
| STREAM0_NUM_PIXELS        | STREAM0_NUM_PIXELS | STREAM0_FIFO_MODE         | STREAM0_FIFO_MODE  | RESERVED           | ASF_CONFIG                | VCX_CONFIG         | DATAPATH_SIZ E            |
| R                         | R                  | R                         | R                  | NONE               | R                         | R                  | R                         |
| 0h                        | 0h                 | 0h                        | 0h                 | 0h                 | 1h                        | 1h                 | 0h                        |
| 7                         | 6                  | 5                         | 4                  | 3                  | 2                         | 1                  | 0                         |
| DATAPATH_SIZ E            | NUM_STREAMS        | NUM_STREAMS               | NUM_STREAMS        | CDNS_PHY_P RESENT  | MAX_LANE_NB               | MAX_LANE_NB        | MAX_LANE_NB               |
| R                         | R                  | R                         | R                  | R                  | R                         | R                  | R                         |
| 0h                        | 4h                 | 4h                        | 4h                 | 1h                 | 4h                        | 4h                 | 4h                        |

## Table 14-19176. CSIRX\_DEVICE\_CONFIG Register Field Descriptions

| Bit   | Field                    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                        |
|-------|--------------------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | STREAM3_MONITOR_P RESENT | R      | 1h      | Pixel stream 3 Monitor present 1 = implemented                                                                                                                                                                                                                                                     |
| 30:29 | STREAM3_NUM_PIXELS       | R      | 0h      | The width of the pixel interface and the bits per pixel for the selected datatype will determine how many pixels can be output in a single cycle. Default will be 1 pixel per clock. 00 -> 1 pixel per clock 01 -> 2 pixels per clock 10 -> 4 pixels per clock 11 -> 8 pixels per clock [Reserved] |
| 28:27 | STREAM3_FIFO_MODE        | R      | 0h      | Stream 3 FIFO Mode.                                                                                                                                                                                                                                                                                |
| 26    | STREAM2_MONITOR_P RESENT | R      | 1h      | Pixel stream 2 Monitor present 1 = implemented                                                                                                                                                                                                                                                     |

<!-- image -->

## Table 14-19176. CSIRX\_DEVICE\_CONFIG Register Field Descriptions (continued)

| Bit   | Field                    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                        |
|-------|--------------------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 25:24 | STREAM2_NUM_PIXELS       | R      | 0h      | The width of the pixel interface and the bits per pixel for the selected datatype will determine how many pixels can be output in a single cycle. Default will be 1 pixel per clock. 00 -> 1 pixel per clock 01 -> 2 pixels per clock 10 -> 4 pixels per clock 11 -> 8 pixels per clock [Reserved] |
| 23:22 | STREAM2_FIFO_MODE        | R      | 0h      | Stream 2 FIFO Mode.                                                                                                                                                                                                                                                                                |
| 21    | STREAM1_MONITOR_P RESENT | R      | 1h      | Pixel stream 1 Monitor present 1 = implemented                                                                                                                                                                                                                                                     |
| 20:19 | STREAM1_NUM_PIXELS       | R      | 0h      | The width of the pixel interface and the bits per pixel for the selected datatype will determine how many pixels can be output in a single cycle. Default will be 1 pixel per clock. 00 -> 1 pixel per clock 01 -> 2 pixels per clock 10 -> 4 pixels per clock 11 -> 8 pixels per clock [Reserved] |
| 18:17 | STREAM1_FIFO_MODE        | R      | 0h      | Stream 1 FIFO Mode.                                                                                                                                                                                                                                                                                |
| 16    | STREAM0_MONITOR_P RESENT | R      | 1h      | Pixel stream 0 Monitor present 1 = implemented                                                                                                                                                                                                                                                     |
| 15:14 | STREAM0_NUM_PIXELS       | R      | 0h      | The width of the pixel interface and the bits per pixel for the selected datatype will determine how many pixels can be output in a single cycle. Default will be 1 pixel per clock. 00 -> 1 pixel per clock 01 -> 2 pixels per clock 10 -> 4 pixels per clock 11 -> 8 pixels per clock [Reserved] |
| 13:12 | STREAM0_FIFO_MODE        | R      | 0h      | Stream 0 FIFO Mode.                                                                                                                                                                                                                                                                                |
| 11    | RESERVED                 | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                           |
| 10    | ASF_CONFIG               | R      | 1h      | Additional Safety Features [ASF] Configuration: 0 = None; 1 = Full ASF.                                                                                                                                                                                                                            |
| 9     | VCX_CONFIG               | R      | 1h      | Extended Virtual Channel [VCX] Configuration: 0 = 4 VCs; 1 = 16 VCs                                                                                                                                                                                                                                |
| 8:7   | DATAPATH_SIZE            | R      | 0h      | Internal Datapath width 00 - 32 bit, 01 - 64bit, 10 - 16 bit, 11 - 8 Bits.                                                                                                                                                                                                                         |
| 6:4   | NUM_STREAMS              | R      | 4h      | Number of Stream interfaces [1-4]                                                                                                                                                                                                                                                                  |
| 3     | CDNS_PHY_PRESENT         | R      | 1h      | Cadence DPDHY present 1 = Yes                                                                                                                                                                                                                                                                      |
| 2:0   | MAX_LANE_NB              | R      | 4h      | Max Number of Lanes [1-4]                                                                                                                                                                                                                                                                          |

<!-- image -->

## 14.8.6.1.2.31 CSIRX\_SOFT\_RESET Register

## 14.8.6.1.2.31.1 CSIRX\_SOFT\_RESET Register (Offset = 4h) [reset = 0h]

CSI2 Target Controller Individual Soft Reset for Front and Protocol blocks. Writing to these registers will cause a single cycle pulse to be applied to the soft reset signals. Soft reset must only be applied when the associated clocks are running. These are used to recover from error conditions and should not be required during normal operation.

## Return to Summary Table

Table 14-19177. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1004h         |

## Figure 14-9481. CSIRX\_SOFT\_RESET Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | PROTOCOL | FRONT    |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TC   | R/W1TC   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19178. CSIRX\_SOFT\_RESET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                             |
|-------|----------|--------|---------|-------------------------------------------------------------------------|
| 31:2  | RESERVED | NONE   | 0h      | Reserved                                                                |
| 1     | PROTOCOL | R/W1TC | 0h      | Writing 1'b1 will apply a synchronous soft reset to the protocol module |
| 0     | FRONT    | R/W1TC | 0h      | Writing 1'b1 will apply a synchronous soft reset to the Front module    |

## 14.8.6.1.2.32 CSIRX\_STATIC\_CFG Register

## 14.8.6.1.2.32.1 CSIRX\_STATIC\_CFG Register (Offset = 8h) [reset = 43210100h]

Configuration register to set the physical/logical DPHY lane mapping, the number of lanes being used, external DPHY selection and ECC support for CSI2RX v2.0. This register should be set prior to enabling the streams and must not be updated when the stream is running.

Return to Summary Table

Table 14-19179. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1008h         |

## Figure 14-9482. CSIRX\_STATIC\_CFG Name Register

| 31       | 30       | 29       | 28                   | 27       |   26 | 25      |   24 |
|----------|----------|----------|----------------------|----------|------|---------|------|
| RESERVED |          | DL3_MAP  |                      | RESERVED |      | DL2_MAP |      |
| NONE     |          | R/W      |                      | NONE     |      | R/W     |      |
| 0h       |          | 4h       |                      | 0h       |      | 3h      |      |
| 23       | 22       | 21       | 20                   | 19       |   18 | 17      |   16 |
| RESERVED |          | DL1_MAP  |                      | RESERVED |      | DL0_MAP |      |
| NONE     |          | R/W      |                      | NONE     |      | R/W     |      |
| 0h       |          | 2h       |                      | 0h       |      | 1h      |      |
| 15       | 14       | 13       | 12                   | 11       |   10 | 9       |    8 |
|          |          | RESERVED |                      |          |      | LANE_NB |      |
|          |          | NONE     |                      |          |      | R/W     |      |
|          |          | 0h       |                      |          |      | 1h      |      |
| 7        | 6        | 5        | 4                    | 3        |    2 | 1       |    0 |
|          | RESERVED |          | V2P0_SUPPOR T_ENABLE | RESERVED |      | SEL     |      |
|          | NONE     |          | R/W                  | NONE     |      | R/W     |      |
|          | 0h       |          | 0h                   | 0h       |      | 0h      |      |

## Table 14-19180. CSIRX\_STATIC\_CFG Register Field Descriptions

| Bit   | Field                | Type   | Reset   | Description                                                                                                                                               |
|-------|----------------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RESERVED             | NONE   | 0h      | Reserved                                                                                                                                                  |
| 30:28 | DL3_MAP              | R/W    | 4h      | physical mapping of logical data lane 3                                                                                                                   |
| 27    | RESERVED             | NONE   | 0h      | Reserved                                                                                                                                                  |
| 26:24 | DL2_MAP              | R/W    | 3h      | physical mapping of logical data lane 2.                                                                                                                  |
| 23    | RESERVED             | NONE   | 0h      | Reserved                                                                                                                                                  |
| 22:20 | DL1_MAP              | R/W    | 2h      | physical mapping of logical data lane 1.                                                                                                                  |
| 19    | RESERVED             | NONE   | 0h      | Reserved                                                                                                                                                  |
| 18:16 | DL0_MAP              | R/W    | 1h      | physical mapping of logical data lane 0.                                                                                                                  |
| 15:11 | RESERVED             | NONE   | 0h      | Reserved                                                                                                                                                  |
| 10:8  | LANE_NB              | R/W    | 1h      | The number of lanes                                                                                                                                       |
| 7:5   | RESERVED             | NONE   | 0h      | Reserved                                                                                                                                                  |
| 4     | V2P0_SUPPORT_ENABL E | R/W    | 0h      | Support extended VC, up to 16 virtual channels [4-bits] and RAW16/20. as per CSI2RX v2.0. Default is up to 4 virtual channels [3-bits] as per CSI2RX v1.3 |
| 3:2   | RESERVED             | NONE   | 0h      | Reserved                                                                                                                                                  |
| 1:0   | SEL                  | R/W    | 0h      | selection of DPHY used as input of CSI2RX module                                                                                                          |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.33 CSIRX\_ERROR\_BYPASS\_CFG Register

## 14.8.6.1.2.33.1 CSIRX\_ERROR\_BYPASS\_CFG Register (Offset = 10h) [reset = 0h]

Error detection event flag configuration. This allows various error conditions to be masked that would normally prevent data being applied to the pixel interface. This applies to ALL streams that are enabled. This register should only be modified while the datapath is disabled. In case this register is modified while the datapath is enabled, the behavior on the current frame is unpredictable. Hard reset value is 0x00000000, meaning all error masking is disabled.

Return to Summary Table

Table 14-19181. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1010h         |

## Figure 14-9483. CSIRX\_ERROR\_BYPASS\_CFG Name Register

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
|          |          | RESERVED |          |          | DATA_ID  | ECC      | CRC      |
|          |          | NONE     |          |          | R/W      | R/W      | R/W      |
|          |          | 0h       |          |          | 0h       | 0h       | 0h       |

## Table 14-19182. CSIRX\_ERROR\_BYPASS\_CFG Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                      |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:3  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                         |
| 2     | DATA_ID  | R/W    | 0h      | Enables Data ID error bypass for stream outputs. When enabled, Data ID errors in packets are signalled as interrupt events, however the data is still passed to the pixel/packed data outputs. The system must decide to mask of use the pixel data.                             |
| 1     | ECC      | R/W    | 0h      | Enables ECC error bypass for stream outputs. When enabled, CRC errors in packets are signalled as interrupt events, however the data is still passed to the pixel/packed data outputs. The system must decide to mask of use the pixel data. NOTE:Currently not fully supported. |
| 0     | CRC      | R/W    | 0h      | Enables CRC error bypass for stream outputs. When enabled, CRC errors in packets are signalled as interrupt events, however the data is still passed to the pixel/packed data outputs. The system must decide to mask of use the pixel data.                                     |

## 14.8.6.1.2.34 CSIRX\_MONITOR\_IRQS Register

## 14.8.6.1.2.34.1 CSIRX\_MONITOR\_IRQS Register (Offset = 18h) [reset = 0h]

Information type Interrupt status (non-error conditions)

Return to Summary Table

Table 14-19183. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1018h         |

## Figure 14-9484. CSIRX\_MONITOR\_IRQS Name Register

| 31                           | 30                           | 29                            | 28                    | 27                     | 26                 | 25              | 24                 |
|------------------------------|------------------------------|-------------------------------|-----------------------|------------------------|--------------------|-----------------|--------------------|
| STREAM3_LIN E_CNT_ERRO R_IRQ | STREAM3_FR AME_MISMAT CH_IRQ | STREAM3_FR AME_CNT_ER ROR_IRQ | STREAM3_FC C_STOP_IRQ | STREAM3_FC C_START_IRQ | STREAM3_FR AME_IRQ | STREAM3_LB_ IRQ | STREAM3_TIM ER_IRQ |
| R/W1TC                       | R/W1TC                       | R/W1TC                        | R/W1TC                | R/W1TC                 | R/W1TC             | R/W1TC          | R/W1TC             |
| 0h                           | 0h                           | 0h                            | 0h                    | 0h                     | 0h                 | 0h              | 0h                 |
| 23                           | 22                           | 21                            | 20                    | 19                     | 18                 | 17              | 16                 |
| STREAM2_LIN E_CNT_ERRO R_IRQ | STREAM2_FR AME_MISMAT CH_IRQ | STREAM2_FR AME_CNT_ER ROR_IRQ | STREAM2_FC C_STOP_IRQ | STREAM2_FC C_START_IRQ | STREAM2_FR AME_IRQ | STREAM2_LB_ IRQ | STREAM2_TIM ER_IRQ |
| R/W1TC                       | R/W1TC                       | R/W1TC                        | R/W1TC                | R/W1TC                 | R/W1TC             | R/W1TC          | R/W1TC             |
| 0h                           | 0h                           | 0h                            | 0h                    | 0h                     | 0h                 | 0h              | 0h                 |
| 15                           | 14                           | 13                            | 12                    | 11                     | 10                 | 9               | 8                  |
| STREAM1_LIN E_CNT_ERRO R_IRQ | STREAM1_FR AME_MISMAT CH_IRQ | STREAM1_FR AME_CNT_ER ROR_IRQ | STREAM1_FC C_STOP_IRQ | STREAM1_FC C_START_IRQ | STREAM1_FR AME_IRQ | STREAM1_LB_ IRQ | STREAM1_TIM ER_IRQ |
| R/W1TC                       | R/W1TC                       | R/W1TC                        | R/W1TC                | R/W1TC                 | R/W1TC             | R/W1TC          | R/W1TC             |
| 0h                           | 0h                           | 0h                            | 0h                    | 0h                     | 0h                 | 0h              | 0h                 |
| 7                            | 6                            | 5                             | 4                     | 3                      | 2                  | 1               | 0                  |
| STREAM0_LIN E_CNT_ERRO R_IRQ | STREAM0_FR AME_MISMAT CH_IRQ | STREAM0_FR AME_CNT_ER ROR_IRQ | STREAM0_FC C_STOP_IRQ | STREAM0_FC C_START_IRQ | STREAM0_FR AME_IRQ | STREAM0_LB_ IRQ | STREAM0_TIM ER_IRQ |
| R/W1TC                       | R/W1TC                       | R/W1TC                        | R/W1TC                | R/W1TC                 | R/W1TC             | R/W1TC          | R/W1TC             |
| 0h                           | 0h                           | 0h                            | 0h                    | 0h                     | 0h                 | 0h              | 0h                 |

## Table 14-19184. CSIRX\_MONITOR\_IRQS Register Field Descriptions

|   Bit | Field                        | Type   | Reset   | Description                             |
|-------|------------------------------|--------|---------|-----------------------------------------|
|    31 | STREAM3_LINE_CNT_E RROR_IRQ  | R/W1TC | 0h      | Stream 3 Line count error interrupt     |
|    30 | STREAM3_FRAME_MIS MATCH_IRQ  | R/W1TC | 0h      | Stream 3 Frame mismatch error interrupt |
|    29 | STREAM3_FRAME_CNT _ERROR_IRQ | R/W1TC | 0h      | Stream 3 Frame count error interrupt    |
|    28 | STREAM3_FCC_STOP_I RQ        | R/W1TC | 0h      | Stream 3 FCC stop interrupt             |
|    27 | STREAM3_FCC_START_I RQ       | R/W1TC | 0h      | Stream 3 FCC start interrupt            |
|    26 | STREAM3_FRAME_IRQ            | R/W1TC | 0h      | Stream 3 Frame interrupt                |
|    25 | STREAM3_LB_IRQ               | R/W1TC | 0h      | Stream 3 Line/byte interrupt            |
|    24 | STREAM3_TIMER_IRQ            | R/W1TC | 0h      | Stream 3 Timer interrupt                |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19184. CSIRX\_MONITOR\_IRQS Register Field Descriptions (continued)

|   Bit | Field                        | Type   | Reset   | Description                             |
|-------|------------------------------|--------|---------|-----------------------------------------|
|    23 | STREAM2_LINE_CNT_E RROR_IRQ  | R/W1TC | 0h      | Stream 2 Line count error interrupt     |
|    22 | STREAM2_FRAME_MIS MATCH_IRQ  | R/W1TC | 0h      | Stream 2 Frame mismatch error interrupt |
|    21 | STREAM2_FRAME_CNT _ERROR_IRQ | R/W1TC | 0h      | Stream 2 Frame count error interrupt    |
|    20 | STREAM2_FCC_STOP_I RQ        | R/W1TC | 0h      | Stream 2 FCC stop interrupt             |
|    19 | STREAM2_FCC_START_I RQ       | R/W1TC | 0h      | Stream 2 FCC start interrupt            |
|    18 | STREAM2_FRAME_IRQ            | R/W1TC | 0h      | Stream 2 Frame interrupt                |
|    17 | STREAM2_LB_IRQ               | R/W1TC | 0h      | Stream 2 Line/byte interrupt            |
|    16 | STREAM2_TIMER_IRQ            | R/W1TC | 0h      | Stream 2 Timer interrupt                |
|    15 | STREAM1_LINE_CNT_E RROR_IRQ  | R/W1TC | 0h      | Stream 1 Line count error interrupt     |
|    14 | STREAM1_FRAME_MIS MATCH_IRQ  | R/W1TC | 0h      | Stream 1 Frame mismatch error interrupt |
|    13 | STREAM1_FRAME_CNT _ERROR_IRQ | R/W1TC | 0h      | Stream 1 Frame count error interrupt    |
|    12 | STREAM1_FCC_STOP_I RQ        | R/W1TC | 0h      | Stream 1 FCC stop interrupt             |
|    11 | STREAM1_FCC_START_I RQ       | R/W1TC | 0h      | Stream 1 FCC start interrupt            |
|    10 | STREAM1_FRAME_IRQ            | R/W1TC | 0h      | Stream 1 Frame interrupt                |
|     9 | STREAM1_LB_IRQ               | R/W1TC | 0h      | Stream 1 Line/byte interrupt            |
|     8 | STREAM1_TIMER_IRQ            | R/W1TC | 0h      | Stream 1 Timer interrupt                |
|     7 | STREAM0_LINE_CNT_E RROR_IRQ  | R/W1TC | 0h      | Stream 0 Line count error interrupt     |
|     6 | STREAM0_FRAME_MIS MATCH_IRQ  | R/W1TC | 0h      | Stream 0 Frame mismatch error interrupt |
|     5 | STREAM0_FRAME_CNT _ERROR_IRQ | R/W1TC | 0h      | Stream 0 Frame count error interrupt    |
|     4 | STREAM0_FCC_STOP_I RQ        | R/W1TC | 0h      | Stream 0 FCC stop interrupt             |
|     3 | STREAM0_FCC_START_I RQ       | R/W1TC | 0h      | Stream 0 FCC start interrupt            |
|     2 | STREAM0_FRAME_IRQ            | R/W1TC | 0h      | Stream 0 Frame interrupt                |
|     1 | STREAM0_LB_IRQ               | R/W1TC | 0h      | Stream 0 Line/byte interrupt            |
|     0 | STREAM0_TIMER_IRQ            | R/W1TC | 0h      | Stream 0 Timer interrupt                |

## 14.8.6.1.2.35 CSIRX\_MONITOR\_IRQS\_MASK\_CFG Register

## 14.8.6.1.2.35.1 CSIRX\_MONITOR\_IRQS\_MASK\_CFG Register (Offset = 1Ch) [reset = 0h]

Monitor interrupt mask. Bit addressable mask register in order to independently enable each event to trigger the monitor\_irq line. Only events whose corresponding bit is set to 1 can trigger the interruption line. Hard reset is 0x00000000, i.e. interrupt line disabled

Return to Summary Table

Table 14-19185. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 101Ch         |

Figure 14-9485. CSIRX\_MONITOR\_IRQS\_MASK\_CFG Name Register

| 31                            | 30                            | 29                             | 28                     | 27                       | 26                  | 25               | 24                  |
|-------------------------------|-------------------------------|--------------------------------|------------------------|--------------------------|---------------------|------------------|---------------------|
| STREAM3_LIN E_CNT_ERRO R_IRQM | STREAM3_FR AME_MISMAT CH_IRQM | STREAM3_FR AME_CNT_ER ROR_IRQM | STREAM3_FC C_STOP_IRQM | STREAM3_FC C_START_IRQ M | STREAM3_FR AME_IRQM | STREAM3_LB_ IRQM | STREAM3_TIM ER_IRQM |
| R/W                           | R/W                           | R/W                            | R/W                    | R/W                      | R/W                 | R/W              | R/W                 |
| 0h                            | 0h                            | 0h                             | 0h                     | 0h                       | 0h                  | 0h               | 0h                  |
| 23                            | 22                            | 21                             | 20                     | 19                       | 18                  | 17               | 16                  |
| STREAM2_LIN E_CNT_ERRO R_IRQM | STREAM2_FR AME_MISMAT CH_IRQM | STREAM2_FR AME_CNT_ER ROR_IRQM | STREAM2_FC C_STOP_IRQM | STREAM2_FC C_START_IRQ M | STREAM2_FR AME_IRQM | STREAM2_LB_ IRQM | STREAM2_TIM ER_IRQM |
| R/W                           | R/W                           | R/W                            | R/W                    | R/W                      | R/W                 | R/W              | R/W                 |
| 0h                            | 0h                            | 0h                             | 0h                     | 0h                       | 0h                  | 0h               | 0h                  |
| 15                            | 14                            | 13                             | 12                     | 11                       | 10                  | 9                | 8                   |
| STREAM1_LIN E_CNT_ERRO R_IRQM | STREAM1_FR AME_MISMAT CH_IRQM | STREAM1_FR AME_CNT_ER ROR_IRQM | STREAM1_FC C_STOP_IRQM | STREAM1_FC C_START_IRQ M | STREAM1_FR AME_IRQM | STREAM1_LB_ IRQM | STREAM1_TIM ER_IRQM |
| R/W                           | R/W                           | R/W                            | R/W                    | R/W                      | R/W                 | R/W              | R/W                 |
| 0h                            | 0h                            | 0h                             | 0h                     | 0h                       | 0h                  | 0h               | 0h                  |
| 7                             | 6                             | 5                              | 4                      | 3                        | 2                   | 1                | 0                   |
| STREAM0_LIN E_CNT_ERRO R_IRQM | STREAM0_FR AME_MISMAT CH_IRQM | STREAM0_FR AME_CNT_ER ROR_IRQM | STREAM0_FC C_STOP_IRQM | STREAM0_FC C_START_IRQ M | STREAM0_FR AME_IRQM | STREAM0_LB_ IRQM | STREAM0_TIM ER_IRQM |
| R/W                           | R/W                           | R/W                            | R/W                    | R/W                      | R/W                 | R/W              | R/W                 |
| 0h                            | 0h                            | 0h                             | 0h                     | 0h                       | 0h                  | 0h               | 0h                  |

## Table 14-19186. CSIRX\_MONITOR\_IRQS\_MASK\_CFG Register Field Descriptions

|   Bit | Field                         | Type   | Reset   | Description                                       |
|-------|-------------------------------|--------|---------|---------------------------------------------------|
|    31 | STREAM3_LINE_CNT_E RROR_IRQM  | R/W    | 0h      | Interrupt mask for stream 3 Line count error.     |
|    30 | STREAM3_FRAME_MIS MATCH_IRQM  | R/W    | 0h      | Interrupt mask for stream 3 Frame mismatch error. |
|    29 | STREAM3_FRAME_CNT _ERROR_IRQM | R/W    | 0h      | Interrupt mask for stream 3 Frame count error.    |
|    28 | STREAM3_FCC_STOP_I RQM        | R/W    | 0h      | Interrupt mask for stream 3 FCC stop.             |
|    27 | STREAM3_FCC_START_I RQM       | R/W    | 0h      | Interrupt mask for stream 3 FCC start.            |
|    26 | STREAM3_FRAME_IRQ M           | R/W    | 0h      | Interrupt mask for stream 3 Frame.                |
|    25 | STREAM3_LB_IRQM               | R/W    | 0h      | Interrupt mask for stream 3 Line/byte.            |

<!-- image -->

<!-- image -->

## Table 14-19186. CSIRX\_MONITOR\_IRQS\_MASK\_CFG Register Field Descriptions (continued)

|   Bit | Field                         | Type   | Reset   | Description                                       |
|-------|-------------------------------|--------|---------|---------------------------------------------------|
|    24 | STREAM3_TIMER_IRQM            | R/W    | 0h      | Interrupt mask stream 3 Timer                     |
|    23 | STREAM2_LINE_CNT_E RROR_IRQM  | R/W    | 0h      | Interrupt mask for stream 2 Line count error.     |
|    22 | STREAM2_FRAME_MIS MATCH_IRQM  | R/W    | 0h      | Interrupt mask for stream 2 Frame mismatch error. |
|    21 | STREAM2_FRAME_CNT _ERROR_IRQM | R/W    | 0h      | Interrupt mask for stream 2 Frame count error.    |
|    20 | STREAM2_FCC_STOP_I RQM        | R/W    | 0h      | Interrupt mask for stream 2 FCC stop.             |
|    19 | STREAM2_FCC_START_I RQM       | R/W    | 0h      | Interrupt mask for stream 2 FCC start.            |
|    18 | STREAM2_FRAME_IRQ M           | R/W    | 0h      | Interrupt mask for stream 2 Frame.                |
|    17 | STREAM2_LB_IRQM               | R/W    | 0h      | Interrupt mask for stream 2 Line/byte.            |
|    16 | STREAM2_TIMER_IRQM            | R/W    | 0h      | Interrupt mask stream 2 Timer                     |
|    15 | STREAM1_LINE_CNT_E RROR_IRQM  | R/W    | 0h      | Interrupt mask for stream 1 Line count error.     |
|    14 | STREAM1_FRAME_MIS MATCH_IRQM  | R/W    | 0h      | Interrupt mask for stream 1 Frame mismatch error. |
|    13 | STREAM1_FRAME_CNT _ERROR_IRQM | R/W    | 0h      | Interrupt mask for stream 1 Frame count error.    |
|    12 | STREAM1_FCC_STOP_I RQM        | R/W    | 0h      | Interrupt mask for stream 1 FCC stop.             |
|    11 | STREAM1_FCC_START_I RQM       | R/W    | 0h      | Interrupt mask for stream 1 FCC start.            |
|    10 | STREAM1_FRAME_IRQ M           | R/W    | 0h      | Interrupt mask for stream 1 Frame.                |
|     9 | STREAM1_LB_IRQM               | R/W    | 0h      | Interrupt mask for stream 1 Line/byte.            |
|     8 | STREAM1_TIMER_IRQM            | R/W    | 0h      | Interrupt mask stream 1 Timer                     |
|     7 | STREAM0_LINE_CNT_E RROR_IRQM  | R/W    | 0h      | Interrupt mask for stream 0 Line count error.     |
|     6 | STREAM0_FRAME_MIS MATCH_IRQM  | R/W    | 0h      | Interrupt mask for stream 0 Frame mismatch error. |
|     5 | STREAM0_FRAME_CNT _ERROR_IRQM | R/W    | 0h      | Interrupt mask for stream 0 Frame count error.    |
|     4 | STREAM0_FCC_STOP_I RQM        | R/W    | 0h      | Interrupt mask for stream 0 FCC stop.             |
|     3 | STREAM0_FCC_START_I RQM       | R/W    | 0h      | Interrupt mask for stream 0 FCC start.            |
|     2 | STREAM0_FRAME_IRQ M           | R/W    | 0h      | Interrupt mask for stream 0 Frame.                |
|     1 | STREAM0_LB_IRQM               | R/W    | 0h      | Interrupt mask for stream 0 Line/byte.            |
|     0 | STREAM0_TIMER_IRQM            | R/W    | 0h      | Interrupt mask stream 0 Timer                     |

## 14.8.6.1.2.36 CSIRX\_INFO\_IRQS Register

## 14.8.6.1.2.36.1 CSIRX\_INFO\_IRQS Register (Offset = 20h) [reset = 0h]

Information type Interrupt status (non-error conditions)

Return to Summary Table

Table 14-19187. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1020h         |

## Figure 14-9486. CSIRX\_INFO\_IRQS Name Register

| 31                | 30                   | 29                | 28                       | 27                | 26                 | 25                | 24                 |
|-------------------|----------------------|-------------------|--------------------------|-------------------|--------------------|-------------------|--------------------|
| RESERVED          | RESERVED             | RESERVED          | RESERVED                 | RESERVED          | RESERVED           | RESERVED          | RESERVED           |
| NONE              | NONE                 | NONE              | NONE                     | NONE              | NONE               | NONE              | NONE               |
| 0h                | 0h                   | 0h                | 0h                       | 0h                | 0h                 | 0h                | 0h                 |
| 23                | 22                   | 21                | 20                       | 19                | 18                 | 17                | 16                 |
| RESERVED          | RESERVED             | RESERVED          | RESERVED                 | RESERVED          | RESERVED           | RESERVED          | RESERVED           |
| NONE              | NONE                 | NONE              | NONE                     | NONE              | NONE               | NONE              | NONE               |
| 0h                | 0h                   | 0h                | 0h                       | 0h                | 0h                 | 0h                | 0h                 |
| 15                | 14                   | 13                | 12                       | 11                | 10                 | 9                 | 8                  |
| RESERVED          | STREAM3_AB ORT_IRQ   | STREAM3_ST OP_IRQ | STREAM2_AB ORT_IRQ       | STREAM2_ST OP_IRQ | STREAM1_AB ORT_IRQ | STREAM1_ST OP_IRQ | STREAM0_AB ORT_IRQ |
| NONE              | R/W1TC               | R/W1TC            | R/W1TC                   | R/W1TC            | R/W1TC             | R/W1TC            | R/W1TC             |
| 0h                | 0h                   | 0h                | 0h                       | 0h                | 0h                 | 0h                | 0h                 |
| 7                 | 6                    | 5                 | 4                        | 3                 | 2                  | 1                 | 0                  |
| STREAM0_ST OP_IRQ | SP_GENERIC_ RCVD_IRQ | DESKEW_ENT RY_IRQ | ECC_SPARES_ NONZERO_IR Q | WAKEUP_IRQ        | SLEEP_IRQ          | LP_RCVD_IRQ       | SP_RCVD_IRQ        |
| R/W1TC            | R/W1TC               | R/W1TC            | R/W1TC                   | R/W1TC            | R/W1TC             | R/W1TC            | R/W1TC             |
| 0h                | 0h                   | 0h                | 0h                       | 0h                | 0h                 | 0h                | 0h                 |

## Table 14-19188. CSIRX\_INFO\_IRQS Register Field Descriptions

| Bit   | Field                | Type   | Reset   | Description                                                                         |
|-------|----------------------|--------|---------|-------------------------------------------------------------------------------------|
| 31:15 | RESERVED             | NONE   | 0h      | Reserved                                                                            |
| 14    | STREAM3_ABORT_IRQ    | R/W1TC | 0h      | Stream 3 Abort process complete. Apply a Soft reset before re- enabling the stream. |
| 13    | STREAM3_STOP_IRQ     | R/W1TC | 0h      | Stream 3 Stop process complete. Apply a Soft reset before re- enabling the stream.  |
| 12    | STREAM2_ABORT_IRQ    | R/W1TC | 0h      | Stream 2 Abort process complete. Apply a Soft reset before re- enabling the stream. |
| 11    | STREAM2_STOP_IRQ     | R/W1TC | 0h      | Stream 2 Stop process complete. Apply a Soft reset before re- enabling the stream.  |
| 10    | STREAM1_ABORT_IRQ    | R/W1TC | 0h      | Stream 1 Abort process complete. Apply a Soft reset before re- enabling the stream. |
| 9     | STREAM1_STOP_IRQ     | R/W1TC | 0h      | Stream 1 Stop process complete. Apply a Soft reset before re- enabling the stream.  |
| 8     | STREAM0_ABORT_IRQ    | R/W1TC | 0h      | Stream 0 Abort process complete. Apply a Soft reset before re- enabling the stream. |
| 7     | STREAM0_STOP_IRQ     | R/W1TC | 0h      | Stream 0 Stop process complete. Apply a Soft reset before re- enabling the stream.  |
| 6     | SP_GENERIC_RCVD_IR Q | R/W1TC | 0h      | A generic short packet has been received.                                           |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19188. CSIRX\_INFO\_IRQS Register Field Descriptions (continued)

|   Bit | Field                   | Type   | Reset   | Description                                                                                                                                       |
|-------|-------------------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------|
|     5 | DESKEW_ENTRY_IRQ        | R/W1TC | 0h      | Either clock or any datalane has entered deskew                                                                                                   |
|     4 | ECC_SPARES_NONZER O_IRQ | R/W1TC | 0h      | Bits 7:6 of the ECC byte are non-zero. Indicates non compliance with the MIPI specification although the core will continue to operate as normal. |
|     3 | WAKEUP_IRQ              | R/W1TC | 0h      | Wake-up interrupt.                                                                                                                                |
|     2 | SLEEP_IRQ               | R/W1TC | 0h      | Sleep interrupt.                                                                                                                                  |
|     1 | LP_RCVD_IRQ             | R/W1TC | 0h      | Long Packet received by the protocol module                                                                                                       |
|     0 | SP_RCVD_IRQ             | R/W1TC | 0h      | Short Packet received by the protocol module                                                                                                      |

## 14.8.6.1.2.37 CSIRX\_INFO\_IRQS\_MASK\_CFG Register

## 14.8.6.1.2.37.1 CSIRX\_INFO\_IRQS\_MASK\_CFG Register (Offset = 24h) [reset = 0h]

Information interrupt mask. Bit addressable mask register in order to independently enable each event to trigger the info\_irq line. Only events whose corresponding bit is set to 1 can trigger the interruption line. Hard reset is 0x00000000, i.e. interrupt line disabled

Return to Summary Table

Table 14-19189. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1024h         |

Figure 14-9487. CSIRX\_INFO\_IRQS\_MASK\_CFG Name Register

| 31                 | 30                    | 29                 | 28                        | 27                 | 26                  | 25                 | 24                  |
|--------------------|-----------------------|--------------------|---------------------------|--------------------|---------------------|--------------------|---------------------|
| RESERVED           | RESERVED              | RESERVED           | RESERVED                  | RESERVED           | RESERVED            | RESERVED           | RESERVED            |
| NONE               | NONE                  | NONE               | NONE                      | NONE               | NONE                | NONE               | NONE                |
| 0h                 | 0h                    | 0h                 | 0h                        | 0h                 | 0h                  | 0h                 | 0h                  |
| 23                 | 22                    | 21                 | 20                        | 19                 | 18                  | 17                 | 16                  |
| RESERVED           | RESERVED              | RESERVED           | RESERVED                  | RESERVED           | RESERVED            | RESERVED           | RESERVED            |
| NONE               | NONE                  | NONE               | NONE                      | NONE               | NONE                | NONE               | NONE                |
| 0h                 | 0h                    | 0h                 | 0h                        | 0h                 | 0h                  | 0h                 | 0h                  |
| 15                 | 14                    | 13                 | 12                        | 11                 | 10                  | 9                  | 8                   |
| RESERVED           | STREAM3_AB ORT_IRQM   | STREAM3_ST OP_IRQM | STREAM2_AB ORT_IRQM       | STREAM2_ST OP_IRQM | STREAM1_AB ORT_IRQM | STREAM1_ST OP_IRQM | STREAM0_AB ORT_IRQM |
| NONE               | R/W                   | R/W                | R/W                       | R/W                | R/W                 | R/W                | R/W                 |
| 0h                 | 0h                    | 0h                 | 0h                        | 0h                 | 0h                  | 0h                 | 0h                  |
| 7                  | 6                     | 5                  | 4                         | 3                  | 2                   | 1                  | 0                   |
| STREAM0_ST OP_IRQM | SP_GENERIC_ RCVD_IRQM | DESKEW_ENT RY_IRQM | ECC_SPARES_ NONZERO_IR QM | WAKEUP_IRQ M       | SLEEP_IRQM          | LP_RCVD_IRQ M      | SP_RCVD_IRQ M       |
| R/W                | R/W                   | R/W                | R/W                       | R/W                | R/W                 | R/W                | R/W                 |
| 0h                 | 0h                    | 0h                 | 0h                        | 0h                 | 0h                  | 0h                 | 0h                  |

## Table 14-19190. CSIRX\_INFO\_IRQS\_MASK\_CFG Register Field Descriptions

| Bit   | Field                    | Type   | Reset   | Description                                        |
|-------|--------------------------|--------|---------|----------------------------------------------------|
| 31:15 | RESERVED                 | NONE   | 0h      | Reserved                                           |
| 14    | STREAM3_ABORT_IRQM       | R/W    | 0h      | Interrupt mask for stream 3 Abort process.         |
| 13    | STREAM3_STOP_IRQM        | R/W    | 0h      | Interrupt mask for Stream 3 Stop process complete. |
| 12    | STREAM2_ABORT_IRQM       | R/W    | 0h      | Interrupt mask for stream 2 Abort process.         |
| 11    | STREAM2_STOP_IRQM        | R/W    | 0h      | Interrupt mask for Stream 2 Stop process complete. |
| 10    | STREAM1_ABORT_IRQM       | R/W    | 0h      | Interrupt mask for stream 1 Abort process.         |
| 9     | STREAM1_STOP_IRQM        | R/W    | 0h      | Interrupt mask for Stream 1 Stop process complete. |
| 8     | STREAM0_ABORT_IRQM       | R/W    | 0h      | Interrupt mask for stream 0 Abort process.         |
| 7     | STREAM0_STOP_IRQM        | R/W    | 0h      | Interrupt mask for Stream 0 Stop process complete. |
| 6     | SP_GENERIC_RCVD_IR QM    | R/W    | 0h      | Interrupt mask for Generic Short Packet received   |
| 5     | DESKEW_ENTRY_IRQM        | R/W    | 0h      | Interrupt mask for Deskew entry check              |
| 4     | ECC_SPARES_NONZER O_IRQM | R/W    | 0h      | Interrupt mask for ECC spares check                |
| 3     | WAKEUP_IRQM              | R/W    | 0h      | Interrupt mask for Wake-up interrupt.              |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19190. CSIRX\_INFO\_IRQS\_MASK\_CFG Register Field Descriptions (continued)

|   Bit | Field        | Type   | Reset   | Description                                  |
|-------|--------------|--------|---------|----------------------------------------------|
|     2 | SLEEP_IRQM   | R/W    | 0h      | Interrupt mask for Sleep interrupt.          |
|     1 | LP_RCVD_IRQM | R/W    | 0h      | Interrupt mask for Long Packet received flag |
|     0 | SP_RCVD_IRQM | R/W    | 0h      | Interrupt mask for Short Packet received     |

## 14.8.6.1.2.38 CSIRX\_ERROR\_IRQS Register

## 14.8.6.1.2.38.1 CSIRX\_ERROR\_IRQS Register (Offset = 28h) [reset = 0h]

Datapath error interrupt status. Provides information about data path errors. The host processor can read the interrupt status register to identify the root cause of the event, typically after that the csi2rx\_err\_irq interrupt line is raised

Return to Summary Table

Table 14-19191. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1028h         |

## Figure 14-9488. CSIRX\_ERROR\_IRQS Name Register

| 31          | 30                         | 29              | 28                   | 27                          | 26                          | 25                          | 24                          |
|-------------|----------------------------|-----------------|----------------------|-----------------------------|-----------------------------|-----------------------------|-----------------------------|
| RESERVED    | RESERVED                   | RESERVED        | RESERVED             | RESERVED                    | RESERVED                    | RESERVED                    | RESERVED                    |
| NONE        | NONE                       | NONE            | NONE                 | NONE                        | NONE                        | NONE                        | NONE                        |
| 0h          | 0h                         | 0h              | 0h                   | 0h                          | 0h                          | 0h                          | 0h                          |
| 23          | 22                         | 21              | 20                   | 19                          | 18                          | 17                          | 16                          |
|             | RESERVED                   |                 |                      | STREAM3_FIF O_OVERFLOW _IRQ | STREAM2_FIF O_OVERFLOW _IRQ | STREAM1_FIF O_OVERFLOW _IRQ | STREAM0_FIF O_OVERFLOW _IRQ |
| NONE        | NONE                       | NONE            | NONE                 | R/W1TC                      | R/W1TC                      | R/W1TC                      | R/W1TC                      |
| 0h          | 0h                         | 0h              | 0h                   | 0h                          | 0h                          | 0h                          | 0h                          |
| 15          | 14                         | 13              | 12                   | 11                          | 10                          | 9                           | 8                           |
|             | RESERVED                   |                 | FRONT_TRUN C_HDR_IRQ | PROT_TRUNC ATED_PACKET _IRQ | FRONT_LP_N O_PAYLOAD_I RQ   | SP_INVALID_R CVD_IRQ        | INVALID_ACCE SS_IRQ         |
| NONE        |                            |                 | R/W1TC               | R/W1TC                      | R/W1TC                      | R/W1TC                      | R/W1TC                      |
|             | 0h                         |                 | 0h                   | 0h                          | 0h                          | 0h                          | 0h                          |
| 7           | 6                          | 5               | 4                    | 3                           | 2                           | 1                           | 0                           |
| DATA_ID_IRQ | HEADER_COR RECTED_ECC _IRQ | HEADER_ECC _IRQ | PAYLOAD_CR C_IRQ     | RESERVED                    | RESERVED                    | RESERVED                    | FRONT_FIFO_ OVERFLOW_I RQ   |
| R/W1TC      | R/W1TC                     | R/W1TC          | R/W1TC               | NONE                        | NONE                        | NONE                        | R/W1TC                      |
| 0h          | 0h                         | 0h              | 0h                   | 0h                          | 0h                          | 0h                          | 0h                          |

## Table 14-19192. CSIRX\_ERROR\_IRQS Register Field Descriptions

| Bit   | Field                      | Type   | Reset   | Description                                                                         |
|-------|----------------------------|--------|---------|-------------------------------------------------------------------------------------|
| 31:20 | RESERVED                   | NONE   | 0h      | Reserved                                                                            |
| 19    | STREAM3_FIFO_OVERF LOW_IRQ | R/W1TC | 0h      | Overflow of the Stream FIFO detected: stream_fifo_overflow[19] -> Stream 3 overflow |
| 18    | STREAM2_FIFO_OVERF LOW_IRQ | R/W1TC | 0h      | Overflow of the Stream FIFO detected: stream_fifo_overflow[18] -> Stream 2 overflow |
| 17    | STREAM1_FIFO_OVERF LOW_IRQ | R/W1TC | 0h      | Overflow of the Stream FIFO detected: stream_fifo_overflow[17] -> Stream 1 overflow |
| 16    | STREAM0_FIFO_OVERF LOW_IRQ | R/W1TC | 0h      | Overflow of the Stream FIFO detected: stream_fifo_overflow[16] -> Stream 0 overflow |
| 15:13 | RESERVED                   | NONE   | 0h      | Reserved                                                                            |
| 12    | FRONT_TRUNC_HDR_IR Q       | R/W1TC | 0h      | A truncated header [short or Long] has been received                                |
| 11    | PROT_TRUNCATED_PA CKET_IRQ | R/W1TC | 0h      | A truncated Long packet has been received. Too few/many bytes                       |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19192. CSIRX\_ERROR\_IRQS Register Field Descriptions (continued)

| Bit   | Field                     | Type   | Reset   | Description                                                                                                                                                                                                 |
|-------|---------------------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 10    | FRONT_LP_NO_PAYLOA D_IRQ  | R/W1TC | 0h      | A truncated Long packet has been received. No payload                                                                                                                                                       |
| 9     | SP_INVALID_RCVD_IRQ       | R/W1TC | 0h      | A reserved or invalid short packet has been received                                                                                                                                                        |
| 8     | INVALID_ACCESS_IRQ        | R/W1TC | 0h      | Invalid access to the configuration register space.                                                                                                                                                         |
| 7     | DATA_ID_IRQ               | R/W1TC | 0h      | Data ID error has been detected in the header packet                                                                                                                                                        |
| 6     | HEADER_CORRECTED_ ECC_IRQ | R/W1TC | 0h      | ECC error has been detected and corrected.                                                                                                                                                                  |
| 5     | HEADER_ECC_IRQ            | R/W1TC | 0h      | Unrecoverable ECC error has been detected.                                                                                                                                                                  |
| 4     | PAYLOAD_CRC_IRQ           | R/W1TC | 0h      | CRC error has been detected.                                                                                                                                                                                |
| 3:1   | RESERVED                  | NONE   | 0h      | Reserved                                                                                                                                                                                                    |
| 0     | FRONT_FIFO_OVERFLO W_IRQ  | R/W1TC | 0h      | Overflow detected in resynchronization FIFO between DPHY Lane Management and Protocol blocks. This will occur if sys_clk is not fast enough and should be increased since the byte clock frequency is fixed |

## 14.8.6.1.2.39 CSIRX\_ERROR\_IRQS\_MASK\_CFG Register

## 14.8.6.1.2.39.1 CSIRX\_ERROR\_IRQS\_MASK\_CFG Register (Offset = 2Ch) [reset = 0h]

Datapath error interrupt enable Bits. This register is used to independently enable each event to trigger the err\_irq interrupt line. Only events whose corresponding enable bit is set to 1 can trigger the interrupt line. Hard reset is 0x0000000, i.e. all interrupt lines are disabled

Return to Summary Table

Table 14-19193. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 102Ch         |

Figure 14-9489. CSIRX\_ERROR\_IRQS\_MASK\_CFG Name Register

| 31           | 30                          | 29               | 28                    | 27                           | 26                           | 25                           | 24                           |
|--------------|-----------------------------|------------------|-----------------------|------------------------------|------------------------------|------------------------------|------------------------------|
| RESERVED     | RESERVED                    | RESERVED         | RESERVED              | RESERVED                     | RESERVED                     | RESERVED                     | RESERVED                     |
| NONE         | NONE                        | NONE             | NONE                  | NONE                         | NONE                         | NONE                         | NONE                         |
| 0h           | 0h                          | 0h               | 0h                    | 0h                           | 0h                           | 0h                           | 0h                           |
| 23           | 22                          | 21               | 20                    | 19                           | 18                           | 17                           | 16                           |
|              | RESERVED                    |                  |                       | STREAM3_FIF O_OVERFLOW _IRQM | STREAM2_FIF O_OVERFLOW _IRQM | STREAM1_FIF O_OVERFLOW _IRQM | STREAM0_FIF O_OVERFLOW _IRQM |
| NONE         | NONE                        | NONE             | NONE                  | R/W                          | R/W                          | R/W                          | R/W                          |
| 0h           | 0h                          | 0h               | 0h                    | 0h                           | 0h                           | 0h                           | 0h                           |
| 15           | 14                          | 13               | 12                    | 11                           | 10                           | 9                            | 8                            |
|              | RESERVED                    |                  | FRONT_TRUN C_HDR_IRQM | PROT_TRUNC ATED_PACKET _IRQM | FRONT_LP_N O_PAYLOAD_I RQM   | SP_INVALID_R CVD_IRQM        | INVALID_ACCE SS_IRQM         |
| NONE         | NONE                        | NONE             | R/W                   | R/W                          | R/W                          | R/W                          | R/W                          |
| 0h           | 0h                          | 0h               | 0h                    | 0h                           | 0h                           | 0h                           | 0h                           |
| 7            | 6                           | 5                | 4                     | 3                            | 2                            | 1                            | 0                            |
| DATA_ID_IRQM | HEADER_COR RECTED_ECC _IRQM | HEADER_ECC _IRQM | PAYLOAD_CR C_IRQM     | RESERVED                     | RESERVED                     | RESERVED                     | FRONT_FIFO_ OVERFLOW_I RQM   |
| R/W          | R/W                         | R/W              | R/W                   | NONE                         | NONE                         | NONE                         | R/W                          |
| 0h           | 0h                          | 0h               | 0h                    | 0h                           | 0h                           | 0h                           | 0h                           |

## Table 14-19194. CSIRX\_ERROR\_IRQS\_MASK\_CFG Register Field Descriptions

| Bit   | Field                       | Type   | Reset   | Description                                                             |
|-------|-----------------------------|--------|---------|-------------------------------------------------------------------------|
| 31:20 | RESERVED                    | NONE   | 0h      | Reserved                                                                |
| 19    | STREAM3_FIFO_OVERF LOW_IRQM | R/W    | 0h      | Interrupt enable bit for: stream_fifo_overflow[19] -> Stream 3 overflow |
| 18    | STREAM2_FIFO_OVERF LOW_IRQM | R/W    | 0h      | Interrupt enable bit for: stream_fifo_overflow[18] -> Stream 2 overflow |
| 17    | STREAM1_FIFO_OVERF LOW_IRQM | R/W    | 0h      | Interrupt enable bit for: stream_fifo_overflow[17] -> Stream 1 overflow |
| 16    | STREAM0_FIFO_OVERF LOW_IRQM | R/W    | 0h      | Interrupt enable bit for: stream_fifo_overflow[16] -> Stream 0 overflow |
| 15:13 | RESERVED                    | NONE   | 0h      | Reserved                                                                |
| 12    | FRONT_TRUNC_HDR_IR QM       | R/W    | 0h      | Interrupt enable bit for truncated hdr.                                 |
| 11    | PROT_TRUNCATED_PA CKET_IRQM | R/W    | 0h      | Interrupt enable bit for long packet payload with too many/few bytes    |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19194. CSIRX\_ERROR\_IRQS\_MASK\_CFG Register Field Descriptions (continued)

| Bit   | Field                      | Type   | Reset   | Description                                                          |
|-------|----------------------------|--------|---------|----------------------------------------------------------------------|
| 10    | FRONT_LP_NO_PAYLOA D_IRQM  | R/W    | 0h      | Interrupt enable bit for long packet header received with no payload |
| 9     | SP_INVALID_RCVD_IRQ M      | R/W    | 0h      | Interrupt enable bit for invalid short packet                        |
| 8     | INVALID_ACCESS_IRQM        | R/W    | 0h      | Interrupt enable bit for error_irqs_invalid_access.                  |
| 7     | DATA_ID_IRQM               | R/W    | 0h      | Interrupt enable bit for error_irqs_data_id                          |
| 6     | HEADER_CORRECTED_ ECC_IRQM | R/W    | 0h      | Interrupt enable bit for error_irqs_header_corrected_ecc             |
| 5     | HEADER_ECC_IRQM            | R/W    | 0h      | Interrupt enable bit for error_irqs_header_ecc                       |
| 4     | PAYLOAD_CRC_IRQM           | R/W    | 0h      | Interrupt enable bit for error_irqs_payload_crc                      |
| 3:1   | RESERVED                   | NONE   | 0h      | Reserved                                                             |
| 0     | FRONT_FIFO_OVERFLO W_IRQM  | R/W    | 0h      | Interrupt enable bit for error_irqs_front_fifo_overflow              |

## 14.8.6.1.2.40 CSIRX\_DPHY\_LANE\_CONTROL Register

## 14.8.6.1.2.40.1 CSIRX\_DPHY\_LANE\_CONTROL Register (Offset = 40h) [reset = 0h]

DPHY lane control for data and clock lanes enables and resets

Return to Summary Table

Table 14-19195. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1040h         |

## Figure 14-9490. CSIRX\_DPHY\_LANE\_CONTROL Name Register

| 31        | 30        | 29        | 28        | 27         | 26         | 25         | 24         |
|-----------|-----------|-----------|-----------|------------|------------|------------|------------|
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED   | RESERVED   | RESERVED   | RESERVED   |
| NONE      | NONE      | NONE      | NONE      | NONE       | NONE       | NONE       | NONE       |
| 0h        | 0h        | 0h        | 0h        | 0h         | 0h         | 0h         | 0h         |
| 23        | 22        | 21        | 20        | 19         | 18         | 17         | 16         |
| RESERVED  | RESERVED  | RESERVED  | RESERVED  | RESERVED   | RESERVED   | RESERVED   | CL_RESET   |
| NONE      | NONE      | NONE      | NONE      | NONE       | NONE       | NONE       | R/W        |
| 0h        | 0h        | 0h        | 0h        | 0h         | 0h         | 0h         | 0h         |
| 15        | 14        | 13        | 12        | 11         | 10         | 9          | 8          |
| DL3_RESET | DL2_RESET | DL1_RESET | DL0_RESET | RESERVED   | RESERVED   | RESERVED   | RESERVED   |
| R/W       | R/W       | R/W       | R/W       | NONE       | NONE       | NONE       | NONE       |
| 0h        | 0h        | 0h        | 0h        | 0h         | 0h         | 0h         | 0h         |
| 7         | 6         | 5         | 4         | 3          | 2          | 1          | 0          |
| RESERVED  | RESERVED  | RESERVED  | CL_ENABLE | DL3_ENABLE | DL2_ENABLE | DL1_ENABLE | DL0_ENABLE |
| NONE      | NONE      | NONE      | R/W       | R/W        | R/W        | R/W        | R/W        |
| 0h        | 0h        | 0h        | 0h        | 0h         | 0h         | 0h         | 0h         |

## Table 14-19196. CSIRX\_DPHY\_LANE\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description             |
|-------|------------|--------|---------|-------------------------|
| 31:17 | RESERVED   | NONE   | 0h      | Reserved                |
| 16    | CL_RESET   | R/W    | 0h      | DPHY Clock lane Reset   |
| 15    | DL3_RESET  | R/W    | 0h      | DPHY data lane 3 Reset  |
| 14    | DL2_RESET  | R/W    | 0h      | DPHY data lane 2 Reset  |
| 13    | DL1_RESET  | R/W    | 0h      | DPHY data lane 1 Reset  |
| 12    | DL0_RESET  | R/W    | 0h      | DPHY data lane 0 Reset  |
| 11:5  | RESERVED   | NONE   | 0h      | Reserved                |
| 4     | CL_ENABLE  | R/W    | 0h      | DPHY Clock lane Enable  |
| 3     | DL3_ENABLE | R/W    | 0h      | DPHY data lane 3 Enable |
| 2     | DL2_ENABLE | R/W    | 0h      | DPHY data lane 2 Enable |
| 1     | DL1_ENABLE | R/W    | 0h      | DPHY data lane 1 Enable |
| 0     | DL0_ENABLE | R/W    | 0h      | DPHY data lane 0 Enable |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.6.1.2.41 CSIRX\_DPHY\_STATUS Register

## 14.8.6.1.2.41.1 CSIRX\_DPHY\_STATUS Register (Offset = 48h) [reset = 0h]

DPHY Clock and Data Lane mode status

Return to Summary Table

## Table 14-19197. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1048h         |

## Figure 14-9491. CSIRX\_DPHY\_STATUS Name Register

| 31       | 30             | 29                 | 28             | 27       | 26               | 25                 | 24             |
|----------|----------------|--------------------|----------------|----------|------------------|--------------------|----------------|
| RESERVED | RESERVED       | RESERVED           | RESERVED       | RESERVED | RESERVED         | RESERVED           | RESERVED       |
| NONE     | NONE           | NONE               | NONE           | NONE     | NONE             | NONE               | NONE           |
| 0h       | 0h             | 0h                 | 0h             | 0h       | 0h               | 0h                 | 0h             |
| 23       | 22             | 21                 | 20             | 19       | 18               | 17                 | 16             |
| RESERVED | DL3_RXULPSE SC | DL3_ULPSACT IVENOT | DL3_STOPSTA TE | RESERVED | DL2_RXULPSE SC   | DL2_ULPSACT IVENOT | DL2_STOPSTA TE |
| NONE     | R              | R                  | R              | NONE     | R                | R                  | R              |
| 0h       | 0h             | 0h                 | X              | 0h       | 0h               | 0h                 | X              |
| 15       | 14             | 13                 | 12             | 11       | 10               | 9                  | 8              |
| RESERVED | DL1_RXULPSE SC | DL1_ULPSACT IVENOT | DL1_STOPSTA TE | RESERVED | DL0_RXULPSE SC   | DL0_ULPSACT IVENOT | DL0_STOPSTA TE |
| NONE     | R              | R                  | R              | NONE     | R                | R                  | R              |
| 0h       | 0h             | 0h                 | X              | 0h       | 0h               | 0h                 | X              |
| 7        | 6              | 5                  | 4              | 3        | 2                | 1                  | 0              |
| RESERVED | RESERVED       | RESERVED           | RESERVED       | RESERVED | CL_RXULPSCL KNOT | CL_ULPSACTI VENOT  | CL_STOPSTAT E  |
| NONE     | NONE           | NONE               | NONE           | NONE     | R                | R                  | R              |
| 0h       | 0h             | 0h                 | 0h             | 0h       | 0h               | 0h                 | X              |

## Table 14-19198. CSIRX\_DPHY\_STATUS Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                    |
|-------|-------------------|--------|---------|--------------------------------|
| 31:23 | RESERVED          | NONE   | 0h      | Reserved                       |
| 22    | DL3_RXULPSESC     | R      | 0h      | DPHY Data lane 3 ULPS Esc      |
| 21    | DL3_ULPSACTIVENOT | R      | 0h      | DPHY Data lane 3 ULPSActiveNot |
| 20    | DL3_STOPSTATE     | R      | X       | DPHY Data lane 3 Stop State    |
| 19    | RESERVED          | NONE   | 0h      | Reserved                       |
| 18    | DL2_RXULPSESC     | R      | 0h      | DPHY Data lane 2 ULPS Esc      |
| 17    | DL2_ULPSACTIVENOT | R      | 0h      | DPHY Data lane 2 ULPSActiveNot |
| 16    | DL2_STOPSTATE     | R      | X       | DPHY Data lane 2 Stop State    |
| 15    | RESERVED          | NONE   | 0h      | Reserved                       |
| 14    | DL1_RXULPSESC     | R      | 0h      | DPHY Data lane 1 ULPS Esc      |
| 13    | DL1_ULPSACTIVENOT | R      | 0h      | DPHY Data lane 1 ULPSActiveNot |
| 12    | DL1_STOPSTATE     | R      | X       | DPHY Data lane 1 Stop State    |
| 11    | RESERVED          | NONE   | 0h      | Reserved                       |
| 10    | DL0_RXULPSESC     | R      | 0h      | DPHY Data lane 0 ULPS Esc      |
| 9     | DL0_ULPSACTIVENOT | R      | 0h      | DPHY Data lane 0 ULPSActiveNot |
| 8     | DL0_STOPSTATE     | R      | X       | DPHY Data lane 0 Stop State    |

<!-- image -->

## Table 14-19198. CSIRX\_DPHY\_STATUS Register Field Descriptions (continued)

| Bit   | Field            | Type   | Reset   | Description                   |
|-------|------------------|--------|---------|-------------------------------|
| 7:3   | RESERVED         | NONE   | 0h      | Reserved                      |
| 2     | CL_RXULPSCLKNOT  | R      | 0h      | DPHY Clock lane RxULPSClkNot  |
| 1     | CL_ULPSACTIVENOT | R      | 0h      | DPHY Clock lane ULPSActiveNot |
| 0     | CL_STOPSTATE     | R      | X       | DPHY Clock lane Stop State    |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.6.1.2.42 CSIRX\_DPHY\_ERR\_STATUS\_IRQ Register

## 14.8.6.1.2.42.1 CSIRX\_DPHY\_ERR\_STATUS\_IRQ Register (Offset = 4Ch) [reset = 0h]

DPHY error interrupt status

Return to Summary Table

## Table 14-19199. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 104Ch         |

## Figure 14-9492. CSIRX\_DPHY\_ERR\_STATUS\_IRQ Name Register

| 31       | 30       | 29       | 28                | 27       | 26       | 25       | 24                |
|----------|----------|----------|-------------------|----------|----------|----------|-------------------|
| RESERVED | RESERVED | RESERVED | RESERVED          | RESERVED | RESERVED | RESERVED | RESERVED          |
| NONE     | NONE     | NONE     | NONE              | NONE     | NONE     | NONE     | NONE              |
| 0h       | 0h       | 0h       | 0h                | 0h       | 0h       | 0h       | 0h                |
| 23       | 22       | 21       | 20                | 19       | 18       | 17       | 16                |
|          | RESERVED |          | DL3_ERRSOT HS_IRQ |          | RESERVED |          | DL2_ERRSOT HS_IRQ |
|          | NONE     |          | R/W1TC            |          | NONE     |          | R/W1TC            |
|          | 0h       |          | 0h                |          | 0h       |          | 0h                |
| 15       | 14       | 13       | 12                | 11       | 10       | 9        | 8                 |
|          | RESERVED |          | DL1_ERRSOT HS_IRQ |          | RESERVED |          | DL0_ERRSOT HS_IRQ |
|          | NONE     |          | R/W1TC            |          | NONE     |          | R/W1TC            |
|          | 0h       |          | 0h                |          | 0h       |          | 0h                |
| 7        | 6        | 5        | 4                 | 3        | 2        | 1        | 0                 |
| RESERVED | RESERVED | RESERVED | RESERVED          | RESERVED | RESERVED | RESERVED | RESERVED          |
| NONE     | NONE     | NONE     | NONE              | NONE     | NONE     | NONE     | NONE              |
| 0h       | 0h       | 0h       | 0h                | 0h       | 0h       | 0h       | 0h                |

## Table 14-19200. CSIRX\_DPHY\_ERR\_STATUS\_IRQ Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description               |
|-------|------------------|--------|---------|---------------------------|
| 31:21 | RESERVED         | NONE   | 0h      | Reserved                  |
| 20    | DL3_ERRSOTHS_IRQ | R/W1TC | 0h      | DPHY Data lane 3 ErrSotHS |
| 19:17 | RESERVED         | NONE   | 0h      | Reserved                  |
| 16    | DL2_ERRSOTHS_IRQ | R/W1TC | 0h      | DPHY Data lane 2 ErrSotHS |
| 15:13 | RESERVED         | NONE   | 0h      | Reserved                  |
| 12    | DL1_ERRSOTHS_IRQ | R/W1TC | 0h      | DPHY Data lane 1 ErrSotHS |
| 11:9  | RESERVED         | NONE   | 0h      | Reserved                  |
| 8     | DL0_ERRSOTHS_IRQ | R/W1TC | 0h      | DPHY Data lane 0 ErrSotHS |
| 7:0   | RESERVED         | NONE   | 0h      | Reserved                  |

## 14.8.6.1.2.43 CSIRX\_DPHY\_ERR\_IRQ\_MASK\_CFG Register

## 14.8.6.1.2.43.1 CSIRX\_DPHY\_ERR\_IRQ\_MASK\_CFG Register (Offset = 50h) [reset = 0h]

DPHY error interrupt status

Return to Summary Table

## Table 14-19201. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1050h         |

## Figure 14-9493. CSIRX\_DPHY\_ERR\_IRQ\_MASK\_CFG Name Register

| 31       | 30       | 29       | 28                 | 27       | 26       | 25       | 24                 |
|----------|----------|----------|--------------------|----------|----------|----------|--------------------|
| RESERVED | RESERVED | RESERVED | RESERVED           | RESERVED | RESERVED | RESERVED | RESERVED           |
| NONE     | NONE     | NONE     | NONE               | NONE     | NONE     | NONE     | NONE               |
| 0h       | 0h       | 0h       | 0h                 | 0h       | 0h       | 0h       | 0h                 |
| 23       | 22       | 21       | 20                 | 19       | 18       | 17       | 16                 |
|          | RESERVED |          | DL3_ERRSOT HS_IRQM |          | RESERVED |          | DL2_ERRSOT HS_IRQM |
|          | NONE     |          | R/W                |          | NONE     |          | R/W                |
|          | 0h       |          | 0h                 |          | 0h       |          | 0h                 |
| 15       | 14       | 13       | 12                 | 11       | 10       | 9        | 8                  |
|          | RESERVED |          | DL1_ERRSOT HS_IRQM |          | RESERVED |          | DL0_ERRSOT HS_IRQM |
|          | NONE     |          | R/W                |          | NONE     |          | R/W                |
|          | 0h       |          | 0h                 |          | 0h       |          | 0h                 |
| 7        | 6        | 5        | 4                  | 3        | 2        | 1        | 0                  |
| RESERVED | RESERVED | RESERVED | RESERVED           | RESERVED | RESERVED | RESERVED | RESERVED           |
| NONE     | NONE     | NONE     | NONE               | NONE     | NONE     | NONE     | NONE               |
| 0h       | 0h       | 0h       | 0h                 | 0h       | 0h       | 0h       | 0h                 |

## Table 14-19202. CSIRX\_DPHY\_ERR\_IRQ\_MASK\_CFG Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                    |
|-------|-------------------|--------|---------|--------------------------------|
| 31:21 | RESERVED          | NONE   | 0h      | Reserved                       |
| 20    | DL3_ERRSOTHS_IRQM | R/W    | 0h      | DPHY Data lane 3 ErrSotHS mask |
| 19:17 | RESERVED          | NONE   | 0h      | Reserved                       |
| 16    | DL2_ERRSOTHS_IRQM | R/W    | 0h      | DPHY Data lane 2 ErrSotHS mask |
| 15:13 | RESERVED          | NONE   | 0h      | Reserved                       |
| 12    | DL1_ERRSOTHS_IRQM | R/W    | 0h      | DPHY Data lane 1 ErrSotHS mask |
| 11:9  | RESERVED          | NONE   | 0h      | Reserved                       |
| 8     | DL0_ERRSOTHS_IRQM | R/W    | 0h      | DPHY Data lane 0 ErrSotHS mask |
| 7:0   | RESERVED          | NONE   | 0h      | Reserved                       |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.44 CSIRX\_INTEGRATION\_DEBUG Register

## 14.8.6.1.2.44.1 CSIRX\_INTEGRATION\_DEBUG Register (Offset = 60h) [reset = 0h]

Used to observe the current data field, extracted by the protocol block from the last short packet data field and FSM state. FSM states are one-hot. It also indicates what data type and virtual channels were used for that short packet. This is primarily used during error condition debug. Since the data can come from asynchronous domains the data coherency cannot be relied upon.

Return to Summary Table

Table 14-19203. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1060h         |

## Figure 14-9494. CSIRX\_INTEGRATION\_DEBUG Name Register

| 31              | 30              | 29              | 28              | 27              | 26              | 25              | 24              |
|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|-----------------|
|                 | PROT_FSM_STATE  | PROT_FSM_STATE  |                 | RESERVED        | RESERVED        | PROT_VC         | PROT_VC         |
|                 | R               | R               |                 | NONE            | NONE            | R               | R               |
|                 | X               | X               |                 | 0h              | 0h              | 0h              | 0h              |
| 23              | 22              | 21              | 20              | 19              | 18              | 17              | 16              |
| PROT_VC         | PROT_VC         |                 |                 | PROT_DT         | PROT_DT         |                 |                 |
| R               | R               |                 |                 | R               | R               |                 |                 |
| 0h              | 0h              |                 |                 | 0h              | 0h              |                 |                 |
| 15              | 14              | 13              | 12              | 11              | 10              | 9               | 8               |
| PROT_WORD_COUNT | PROT_WORD_COUNT | PROT_WORD_COUNT | PROT_WORD_COUNT | PROT_WORD_COUNT | PROT_WORD_COUNT | PROT_WORD_COUNT | PROT_WORD_COUNT |
| R               | R               | R               | R               | R               | R               | R               | R               |
| 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |
| 7               | 6               | 5               | 4               | 3               | 2               | 1               | 0               |
| PROT_WORD_COUNT | PROT_WORD_COUNT | PROT_WORD_COUNT | PROT_WORD_COUNT | PROT_WORD_COUNT | PROT_WORD_COUNT | PROT_WORD_COUNT | PROT_WORD_COUNT |
| R               | R               | R               | R               | R               | R               | R               | R               |
| 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              | 0h              |

## Table 14-19204. CSIRX\_INTEGRATION\_DEBUG Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                      |
|-------|-----------------|--------|---------|----------------------------------------------------------------------------------|
| 31:28 | PROT_FSM_STATE  | R      | X       | csi2rx_fsm_state 0x1: WAIT_FOR_PACKET 0x2: PAYLOAD_DATA 0x4: PACKET_FOOTER_CHECK |
| 27:26 | RESERVED        | NONE   | 0h      | Reserved                                                                         |
| 25:22 | PROT_VC         | R      | 0h      | Protocol Virtual Channel                                                         |
| 21:16 | PROT_DT         | R      | 0h      | Protocol Datatype                                                                |
| 15:0  | PROT_WORD_COUNT | R      | 0h      | Protocol Word Count [Data Field]                                                 |

## 14.8.6.1.2.45 CSIRX\_ERROR\_DEBUG Register

## 14.8.6.1.2.45.1 CSIRX\_ERROR\_DEBUG Register (Offset = 74h) [reset = 0h]

Error condition debug. After an error is detected by the CSI2RX, this register indicates which virtual channel, datatype and data field is impacted.

Return to Summary Table

Table 14-19205. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1074h         |

## Figure 14-9495. CSIRX\_ERROR\_DEBUG Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| DATA_FIELD | DATA_FIELD | DATA_FIELD | DATA_FIELD | DATA_FIELD | DATA_FIELD | DATA_FIELD | DATA_FIELD |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| DATA_FIELD | DATA_FIELD | DATA_FIELD | DATA_FIELD | DATA_FIELD | DATA_FIELD | DATA_FIELD | DATA_FIELD |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED   | VC         | VC         |
| NONE       | NONE       | NONE       | NONE       | NONE       | NONE       | R          | R          |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| VC         | VC         |            |            |            |            |            |            |
| R          | R          |            |            |            |            |            |            |
| 0h         | 0h         |            |            |            |            |            |            |

## Table 14-19206. CSIRX\_ERROR\_DEBUG Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                 |
|-------|------------|--------|---------|-------------------------------------------------------------|
| 31:16 | DATA_FIELD | R      | 0h      | Indicates the Data Field for an invalid CRC/ECC/Data ID     |
| 15:10 | RESERVED   | NONE   | 0h      | Reserved                                                    |
| 9:6   | VC         | R      | 0h      | Indicates the Virtual Channel for a invalid CRC/ECC/Data ID |
| 5:0   | DT         | R      | 0h      | Indicates the Data Type for a invalid CRC/ECC/Data ID       |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.6.1.2.46 CSIRX\_TEST\_GENERIC Register

## 14.8.6.1.2.46.1 CSIRX\_TEST\_GENERIC Register (Offset = 80h) [reset = 0h]

Generic test control and status register that controls and reads primary I/O.

Return to Summary Table

## Table 14-19207. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1080h         |

## Figure 14-9496. CSIRX\_TEST\_GENERIC Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS | STATUS |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| CTRL   | CTRL   | CTRL   | CTRL   | CTRL   | CTRL   | CTRL   | CTRL   |
| R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| CTRL   | CTRL   | CTRL   | CTRL   | CTRL   | CTRL   | CTRL   | CTRL   |
| R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-19208. CSIRX\_TEST\_GENERIC Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                                                       |
|-------|---------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | STATUS  | R      | 0h      | Test status - Directly reflects, after resynchronisation into the pclk domain, the state of 'test_generic_status' primary inputs. |
| 15:0  | CTRL    | R/W    | 0h      | Test control - Directly controls primary outputs 'test_generic_ctrl'                                                              |

## 14.8.6.1.2.47 CSIRX\_STREAM0\_CTRL Register

## 14.8.6.1.2.47.1 CSIRX\_STREAM0\_CTRL Register (Offset = 100h) [reset = 0h]

CSI2RX Stream Data output datapath control. Start and Stop commands are independent for each output with the exception of pixel outputs that can never be enabled together. If a pixel output is started while the other is already running, the start command will be ignored. If both pixel outputs are enabled in a single register access, then both start commands are ignored and no pixel output is started.

## Return to Summary Table

Table 14-19209. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1100h         |

## Figure 14-9497. CSIRX\_STREAM0\_CTRL Name Register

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
|          | RESERVED |          | SOFT_RST | RESERVED | ABORT    | STOP     | START    |
|          | NONE     |          | R/W1TC   | NONE     | W        | W        | W        |
|          | 0h       |          | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19210. CSIRX\_STREAM0\_CTRL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                          |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:5  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                             |
| 4     | SOFT_RST | R/W1TC | 0h      | Writing 1'b1 will apply a synchronous soft reset of this stream registers/FIFO                                                                                                                                                                                                                                       |
| 3     | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                             |
| 2     | ABORT    | W      | 0h      | Writing 1 this register will cause the csi2rx to stop streaming on the corresponding output immediately. This may corrupt the output protocol. stream_abort_irq is generated on completion of the abort operation.                                                                                                   |
| 1     | STOP     | W      | 0h      | Writing 1 in this register will cause csi2rx to stop streaming on the corresponding output at the end of the current frame. If the command is issued during frame blanking, then the datapath will immediately stop streaming data on that output. stream_stop_irq is generated on completion of the stop operation. |
| 0     | START    | W      | 0h      | Writing 1 in this register enables the corresponding datapath output. It will start streaming data at the start of the next frame that complies with the output configuration. stream_status[31] running indicates when data stream is enabled.                                                                      |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.48 CSIRX\_STREAM0\_STATUS Register

## 14.8.6.1.2.48.1 CSIRX\_STREAM0\_STATUS Register (Offset = 104h) [reset = 0h]

CSI2 Target Controller Status. Contains useful debug information such as FSM states.

Return to Summary Table

## Table 14-19211. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1104h         |

## Figure 14-9498. CSIRX\_STREAM0\_STATUS Name Register

| 31         | 30         | 29         | 28         | 27       | 26       | 25           | 24           |
|------------|------------|------------|------------|----------|----------|--------------|--------------|
| RUNNING    | RESERVED   | RESERVED   | RESERVED   | RESERVED | RESERVED | RESERVED     | RESERVED     |
| R          | NONE       | NONE       | NONE       | NONE     | NONE     | NONE         | NONE         |
| 0h         | 0h         | 0h         | 0h         | 0h       | 0h       | 0h           | 0h           |
| 23         | 22         | 21         | 20         | 19       | 18       | 17           | 16           |
| RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED | RESERVED | RESERVED     | RESERVED     |
| NONE       | NONE       | NONE       | NONE       | NONE     | NONE     | NONE         | NONE         |
| 0h         | 0h         | 0h         | 0h         | 0h       | 0h       | 0h           | 0h           |
| 15         | 14         | 13         | 12         | 11       | 10       | 9            | 8            |
| RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED | RESERVED | RESERVED     | READY_STATE  |
| NONE       | NONE       | NONE       | NONE       | NONE     | NONE     | NONE         | R            |
| 0h         | 0h         | 0h         | 0h         | 0h       | 0h       | 0h           | X            |
| 7          | 6          | 5          | 4          | 3        | 2        | 1            | 0            |
| STREAM_FSM | STREAM_FSM | STREAM_FSM | STREAM_FSM | RESERVED | RESERVED | PROTOCOL_FSM | PROTOCOL_FSM |
| R          | R          | R          | R          | NONE     | NONE     | R            | R            |
| 0h         | 0h         | 0h         | 0h         | 0h       | 0h       | 0h           | 0h           |

## Table 14-19212. CSIRX\_STREAM0\_STATUS Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                               |
|-------|-------------|--------|---------|---------------------------------------------------------------------------|
| 31    | RUNNING     | R      | 0h      | The Stream is enabled                                                     |
| 30:9  | RESERVED    | NONE   | 0h      | Reserved                                                                  |
| 8     | READY_STATE | R      | X       | Indicates the state of the pushback signal pixel_ready_if for this stream |

<!-- image -->

## Table 14-19212. CSIRX\_STREAM0\_STATUS Register Field Descriptions (continued)

| Bit   | Field        | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-------|--------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 7:4   | STREAM_FSM   | R      | 0h      | Output to Stream FSM states: 0x0: STREAM_IDLE 0x1: STREAM_WAIT_CTRL_DATA // Expecting control data next 0x2: STREAM_CTRL // Check contents of Ctrl packet and extract header information 0x3: STREAM_DATA // Pixel stream pixel data unpacking 0x4: STREAM_CONV_PIX_NB // 1st cycle delay for byte2pixel conversion 0x5: STREAM_CONV_PIX_NB_EXT // 2nd cycle delay for byte2pixel conversion 0x6: STREAM_DATA_START // Assert Hsync 0x7: STREAM_DATA_END // De-assert Hysnc 0x8: STREAM_FILL_WAIT // Elastic Buffer cfg - wait until fill level is reached 0x9: STREAM_STOP // Stop at the end of Frame - used to set irq 0xA: STREAM_WAIT_CRC // Wait until CRC check has completed - Full Line cfg 0xB: STREAM_WAIT_PKT_DONE // Wait for CRC to complete before proceeding 0xC: STREAM_PKT_DONE // Packet complete - no error conditions after this point 0xD: STREAM_NULL // NULL pkt received 0xE: STREAM_FLUSH // Flush due to CRC error |
| 3:2   | RESERVED     | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| 1:0   | PROTOCOL_FSM | R      | 0h      | Input to Stream FSM states: 0x0: PROT_IDLE 0x1: PROT_WAIT_CTRL 0x2: PROT_CTRL 0x3: PROT_DATA                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |

<!-- image -->

## 14.8.6.1.2.49 CSIRX\_STREAM0\_DATA\_CFG Register

## 14.8.6.1.2.49.1 CSIRX\_STREAM0\_DATA\_CFG Register (Offset = 108h) [reset = 0h]

Secondary CSI2 Target Controller Data outputs configuration. This register is used to configure the data types and virtual channels are processed and output by this stream.

Return to Summary Table

Table 14-19213. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1108h         |

## Figure 14-9499. CSIRX\_STREAM0\_DATA\_CFG Name Register

| 31         | 30        | 29               | 28               | 27               | 26               | 25               | 24               |
|------------|-----------|------------------|------------------|------------------|------------------|------------------|------------------|
| VC_SELECT  | VC_SELECT | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        |
| R/W        | R/W       | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| 0h         | 0h        | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 23         | 22        | 21               | 20               | 19               | 18               | 17               | 16               |
| VC_SELECT  | VC_SELECT | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        |
| R/W        | R/W       | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| 0h         | 0h        | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 15         | 14        | 13               | 12               | 11               | 10               | 9                | 8                |
| ENABLE_DT1 | RESERVED  | DATATYPE_SELECT1 | DATATYPE_SELECT1 | DATATYPE_SELECT1 | DATATYPE_SELECT1 | DATATYPE_SELECT1 | DATATYPE_SELECT1 |
| R/W        | NONE      | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| 0h         | 0h        | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 7          | 6         | 5                | 4                | 3                | 2                | 1                | 0                |
| ENABLE_DT0 | RESERVED  | DATATYPE_SELECT0 | DATATYPE_SELECT0 | DATATYPE_SELECT0 | DATATYPE_SELECT0 | DATATYPE_SELECT0 | DATATYPE_SELECT0 |
| R/W        | NONE      | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| 0h         | 0h        | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |

## Table 14-19214. CSIRX\_STREAM0\_DATA\_CFG Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|-------|------------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | VC_SELECT        | R/W    | 0h      | Selection of Virtual Channels to be processed: Default '0' -> All Virtual Channels are processed vc_select0[16] -> Virtual Channel Select 0 is processed vc_select1[17] -> Virtual Channel Select 1 is processed vc_select2[18] -> Virtual Channel Select 2 is processed vc_select3[19] -> Virtual Channel Select 3 is processed vc_select4[20] -> Virtual Channel Select 4 is processed vc_select5[21] -> Virtual Channel Select 5 is processed vc_select6[22] -> Virtual Channel Select 6 is processed vc_select7[23] -> Virtual Channel Select 7 is processed vc_select8[24] -> Virtual Channel Select 8 is processed vc_select9[25] -> Virtual Channel Select 9 is processed vc_select10[26] -> Virtual Channel Select 10 is processed vc_select11[27] -> Virtual Channel Select 11 is processed vc_select12[28] -> Virtual Channel Select 12 is processed vc_select13[29] -> Virtual Channel Select 13 is processed vc_select14[30] -> Virtual Channel Select 14 is processed vc_select15[31] -> Virtual Channel Select 15 is processed |
| 15    | ENABLE_DT1       | R/W    | 0h      | Enable processing of dt1                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 14    | RESERVED         | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 13:8  | DATATYPE_SELECT1 | R/W    | 0h      | Second data type format that this stream will process                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 7     | ENABLE_DT0       | R/W    | 0h      | Enable processing of dt0                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

<!-- image -->

## Table 14-19214. CSIRX\_STREAM0\_DATA\_CFG Register Field Descriptions (continued)

| Bit   | Field            | Type   | Reset   | Description                                          |
|-------|------------------|--------|---------|------------------------------------------------------|
| 6     | RESERVED         | NONE   | 0h      | Reserved                                             |
| 5:0   | DATATYPE_SELECT0 | R/W    | 0h      | First data type format that this stream will process |

<!-- image -->

## 14.8.6.1.2.50 CSIRX\_STREAM0\_CFG Register

## 14.8.6.1.2.50.1 CSIRX\_STREAM0\_CFG Register (Offset = 10Ch) [reset = 0h]

Primary CSI2 Target Controller Data pixel outputs configuration. This register is used to configure the output mode. It is also used to set up some Stream FIFO related settings.

Return to Summary Table

Table 14-19215. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 110Ch         |

## Figure 14-9500. CSIRX\_STREAM0\_CFG Name Register

| 31        | 30         | 29         | 28         | 27        | 26        | 25         | 24              |
|-----------|------------|------------|------------|-----------|-----------|------------|-----------------|
| FIFO_FILL | FIFO_FILL  | FIFO_FILL  | FIFO_FILL  | FIFO_FILL | FIFO_FILL | FIFO_FILL  | FIFO_FILL       |
| R/W       | R/W        | R/W        | R/W        | R/W       | R/W       | R/W        | R/W             |
| 0h        | 0h         | 0h         | 0h         | 0h        | 0h        | 0h         | 0h              |
| 23        | 22         | 21         | 20         | 19        | 18        | 17         | 16              |
| FIFO_FILL | FIFO_FILL  | FIFO_FILL  | FIFO_FILL  | FIFO_FILL | FIFO_FILL | FIFO_FILL  | FIFO_FILL       |
| R/W       | R/W        | R/W        | R/W        | R/W       | R/W       | R/W        | R/W             |
| 0h        | 0h         | 0h         | 0h         | 0h        | 0h        | 0h         | 0h              |
| 15        | 14         | 13         | 12         | 11        | 10        | 9          | 8               |
| RESERVED  | BPP_BYPASS | BPP_BYPASS | BPP_BYPASS | RESERVED  | RESERVED  | FIFO_MODE  | FIFO_MODE       |
| NONE      | R/W        | R/W        | R/W        | NONE      | NONE      | R/W        | R/W             |
| 0h        | 0h         | 0h         | 0h         | 0h        | 0h        | 0h         | 0h              |
| 7         | 6          | 5          | 4          | 3         | 2         | 1          | 0               |
| RESERVED  | RESERVED   | NUM_PIXELS | NUM_PIXELS | RESERVED  | RESERVED  | LS_LE_MODE | INTERFACE_M ODE |
| NONE      | NONE       | R/W        | R/W        | NONE      | NONE      | R/W        | R/W             |
| 0h        | 0h         | 0h         | 0h         | 0h        | 0h        | 0h         | 0h              |

## Table 14-19216. CSIRX\_STREAM0\_CFG Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                   |
|-------|------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | FIFO_FILL  | R/W    | 0h      | Set the FIFO_FILL_LEVEL which is used to hold data in the FIFO until this level is reached before allow data to be pulled. This setting is only used when fifo_mode is set for Large Buffer operation         |
| 15    | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                      |
| 14:12 | BPP_BYPASS | R/W    | 0h      | Force unpacking of any Data type as selected RAW type. 0 - No bypass 1 - unpack as RAW6 2 - unpack as RAW7 3 - unpack as RAW8 4 - unpack as RAW10 5 - unpack as RAW12 6 - unpack as RAW14 7 - unpack as RAW16 |
| 11:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                      |

<!-- image -->

## Table 14-19216. CSIRX\_STREAM0\_CFG Register Field Descriptions (continued)

| Bit   | Field          | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|----------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 9:8   | FIFO_MODE      | R/W    | 0h      | Stream FIFO configuration, which must be set in accordance to FIFO sizing, flow control and the relationship between the link and pixel interface data rates. Refer to Use Case descriptions for further guidance on FIFO sizing and valid stream configuration options. 00: Full Line Buffer. Hold data in FIFO until CRC check completes. 01: Large Buffer [Fill Level Controlled]. Hold data in FIFO until FIFO_FILL_LEVEL is reached. 1x: Short Buffer. When pixel output data rate can match link data rate, a small buffer can be used to accommodate CDC, pixel data packing, and data rate matching |
| 7:6   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 5:4   | NUM_PIXELS     | R/W    | 0h      | Number of pixels to output from the stream. Valid values are 1, 2, 4 and 8. The width of the pixel interface and the bits per pixel for the selected datatype will determine how many pixels can be output in a single cycle. Default will be 1 pixel per clock. 00 -> 1 pixel per clock 01 -> 2 pixels per clock 10 -> 4 pixels per clock 11 -> 8 pixels per clock [Reserved]                                                                                                                                                                                                                              |
| 3:2   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 1     | LS_LE_MODE     | R/W    | 0h      | Enable LS/LE control of HYSNC_VALID output. By default, LS and LE short packets are not required and HYSC_VALID will be generated from the start and end of payload data.                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 0     | INTERFACE_MODE | R/W    | 0h      | Select the output configuration. Pixel = 0 [default] Packed = 1                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

<!-- image -->

## 14.8.6.1.2.51 CSIRX\_STREAM0\_MONITOR\_CTRL Register

## 14.8.6.1.2.51.1 CSIRX\_STREAM0\_MONITOR\_CTRL Register (Offset = 110h) [reset = 0h]

Stream Monitor configuration. This register is used to configure the CSI2RX Monitors: Programmable Frame monitor to trigger an event if a truncated frame is detected, Programmable Timer to trigger an event based on a clock cycle counter after a frame start or frame end, Programmable line/byte counters to trigger an event at a specific byte in a line. This register is used to enable/disable CSI2RX programmable interrupt, select the virtual channel for each programmable IT and select the point which will trigger the event. This register should not be modified while the data path is enabled, nor should any of settings be changed when the respective monitor/ counter/timer is enabled. In these cases, the behaviour is unpredictable. Hard reset value is 0x00000000, all interrupt generators disabled on Virtual Channel 0.

## Return to Summary Table

Table 14-19217. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1110h         |

## Figure 14-9501. CSIRX\_STREAM0\_MONITOR\_CTRL Name Register

| 31            | 30           | 29           | 28           | 27           | 26           | 25           | 24           |
|---------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|
| FRAME_LENGTH  | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH |
| R/W           | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h            | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 23            | 22           | 21           | 20           | 19           | 18           | 17           | 16           |
| FRAME_LENGTH  | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH |
| R/W           | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h            | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 15            | 14           | 13           | 12           | 11           | 10           | 9            | 8            |
| FRAME_MON_ EN | FRAME_MON_VC | FRAME_MON_VC | FRAME_MON_VC | FRAME_MON_VC | TIMER_EOF    | TIMER_EN     | TIMER_VC     |
| R/W           | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h            | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 7             | 6            | 5            | 4            | 3            | 2            | 1            | 0            |
| TIMER_VC      | TIMER_VC     | TIMER_VC     | LB_EN        | LB_VC        | LB_VC        | LB_VC        | LB_VC        |
| R/W           | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h            | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |

## Table 14-19218. CSIRX\_STREAM0\_MONITOR\_CTRL Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                                                                                                                                                                                 |
|-------|--------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | FRAME_LENGTH | R/W    | 0h      | Indicates the frame length in lines to detect truncated frames. This value must not change while monitor is enabled, i.e. it must only be changed when the frame_mon_en bit is low. 0x0000 means truncated frame detection feature disabled |
| 15    | FRAME_MON_EN | R/W    | 0h      | Enables monitor. This bit must only be set high after the frame_mon_vc and frame_length have been set.                                                                                                                                      |
| 14:11 | FRAME_MON_VC | R/W    | 0h      | Indicates virtual channel for monitor. This value must not change while monitor is enabled, i.e. it must only be changed when the frame_mon_en bit is low.                                                                                  |

<!-- image -->

## Table 14-19218. CSIRX\_STREAM0\_MONITOR\_CTRL Register Field Descriptions (continued)

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                             |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 10    | TIMER_EOF | R/W    | 0h      | Select the starting point of the timer: 0x0: Start of Frame event on selected virtual channel 0x1: End of Frame event on selected virtual channel. This value must not change while timer_en is enabled |
| 9     | TIMER_EN  | R/W    | 0h      | Enables timer based interrupt. This bit must only be set high after the timer_eof and timer_vc have been set.                                                                                           |
| 8:5   | TIMER_VC  | R/W    | 0h      | Indicates which VC should be used to generate timer based interrupt. This value must not change while timer_en is enabled.                                                                              |
| 4     | LB_EN     | R/W    | 0h      | Enables line/byte counter. This bit must only be set high after the lb_vc, line_count and byte_count have been set.                                                                                     |
| 3:0   | LB_VC     | R/W    | 0h      | Indicates which VC should be used to generate line/byte counter interrupt. This value must not change while lb_en is enabled                                                                            |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.6.1.2.52 CSIRX\_STREAM0\_MONITOR\_FRAME Register

## 14.8.6.1.2.52.1 CSIRX\_STREAM0\_MONITOR\_FRAME Register (Offset = 114h) [reset = 0h]

Stream Monitor Frame. Used to observe the current frame number and packet size on monitored virtual channels. These values are extracted by the CSI2RX from the last frame start short packet data field.

Return to Summary Table

Table 14-19219. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1114h         |

## Figure 14-9502. CSIRX\_STREAM0\_MONITOR\_FRAME Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| NB          | NB          | NB          | NB          | NB          | NB          | NB          | NB          |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| NB          | NB          | NB          | NB          | NB          | NB          | NB          | NB          |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-19220. CSIRX\_STREAM0\_MONITOR\_FRAME Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                         |
|-------|-------------|--------|---------|-------------------------------------|
| 31:16 | PACKET_SIZE | R      | 0h      | Size of the current payload         |
| 15:0  | NB          | R      | 0h      | Number of the last frame processed. |

## 14.8.6.1.2.53 CSIRX\_STREAM0\_MONITOR\_LB Register

## 14.8.6.1.2.53.1 CSIRX\_STREAM0\_MONITOR\_LB Register (Offset = 118h) [reset = 0h]

Stream Monitor Line. Used to specify the byte and line numbers that will generate an interrupt. This register must only be modified when the corresponding line/byte enable is disabled.

Return to Summary Table

Table 14-19221. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1118h         |

## Figure 14-9503. CSIRX\_STREAM0\_MONITOR\_LB Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-19222. CSIRX\_STREAM0\_MONITOR\_LB Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                             |
|-------|------------|--------|---------|---------------------------------------------------------------------------------------------------------|
| 31:16 | LINE_COUNT | R/W    | 0h      | Indicates the line number to generate an interrupt. [First line of a Frame is line number 0]            |
| 15:0  | BYTE_COUNT | R/W    | 0h      | Indicates the byte number of the line to generate an interrupt. [First byte of a line is byte number 0] |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.54 CSIRX\_STREAM0\_TIMER Register

## 14.8.6.1.2.54.1 CSIRX\_STREAM0\_TIMER Register (Offset = 11Ch) [reset = 0h]

Stream Timer. Used to specify the number of clock cycles until the interrupt is triggered after frame start or frame end. This register must only be modified when the corresponding timer enable is disabled.

Return to Summary Table

Table 14-19223. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 111Ch         |

## Figure 14-9504. CSIRX\_STREAM0\_TIMER Name Register

|   31 |   30 |   29 | 28       |   27 |   26 |   25 | 24    |
|------|------|------|----------|------|------|------|-------|
|      |      |      | RESERVED |      |      |      | COUNT |
|      |      |      | NONE     |      |      |      | R/W   |
|      |      |      | 0h       |      |      |      | 0h    |
|   23 |   22 |   21 | 20       |   19 |   18 |   17 | 16    |
|      |      |      | COUNT    |      |      |      |       |
|      |      |      | R/W      |      |      |      |       |
|      |      |      | 0h       |      |      |      |       |
|   15 |   14 |   13 | 12       |   11 |   10 |    9 | 8     |
|      |      |      | COUNT    |      |      |      |       |
|      |      |      | R/W      |      |      |      |       |
|      |      |      | 0h       |      |      |      |       |
|    7 |    6 |    5 | 4        |    3 |    2 |    1 | 0     |
|      |      |      | COUNT    |      |      |      |       |
|      |      |      | R/W      |      |      |      |       |
|      |      |      | 0h       |      |      |      |       |

## Table 14-19224. CSIRX\_STREAM0\_TIMER Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description            |
|-------|----------|--------|---------|------------------------|
| 31:25 | RESERVED | NONE   | 0h      | Reserved               |
| 24:0  | COUNT    | R/W    | 0h      | Number of clock cycles |

## 14.8.6.1.2.55 CSIRX\_STREAM0\_FCC\_CFG Register

## 14.8.6.1.2.55.1 CSIRX\_STREAM0\_FCC\_CFG Register (Offset = 120h) [reset = 0h]

Stream Frame Capture Control configuration. Used to specify the frame count value when when the CSI2RX must generate interrupts FCC\_START and FCC\_STOP. This register must only be modified when the corresponding frame count enable is disabled.

Return to Summary Table

Table 14-19225. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1120h         |

## Figure 14-9505. CSIRX\_STREAM0\_FCC\_CFG Name Register

| 31                | 30                | 29                | 28                | 27                | 26                | 25                | 24                |
|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|
| FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 23                | 22                | 21                | 20                | 19                | 18                | 17                | 16                |
| FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 15                | 14                | 13                | 12                | 11                | 10                | 9                 | 8                 |
| FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 7                 | 6                 | 5                 | 4                 | 3                 | 2                 | 1                 | 0                 |
| FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |

## Table 14-19226. CSIRX\_STREAM0\_FCC\_CFG Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                                                                 |
|-------|-------------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | FRAME_COUNT_STOP  | R/W    | 0h      | Indicates the frame number on which the interrupt should be generated and the stream will stop outputting data on the pixel interface. [0x0000 will be continuous frames.]  |
| 15:0  | FRAME_COUNT_START | R/W    | 0h      | Indicates the frame number on which the interrupt should be generated and the stream will start outputting data on the pixel interface. [0x0000 will be the current frame.] |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.56 CSIRX\_STREAM0\_FCC\_CTRL Register

## 14.8.6.1.2.56.1 CSIRX\_STREAM0\_FCC\_CTRL Register (Offset = 124h) [reset = 0h]

Stream Frame Capture Counter control. Used to enable / disable the FCC and specify which virtual channel it should operate on.

Return to Summary Table

Table 14-19227. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1124h         |

## Figure 14-9506. CSIRX\_STREAM0\_FCC\_CTRL Name Register

| 31            | 30            | 29            | 28            | 27            | 26            | 25            | 24            |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|
| FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER |
| R             | R             | R             | R             | R             | R             | R             | R             |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 23            | 22            | 21            | 20            | 19            | 18            | 17            | 16            |
| FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER |
| R             | R             | R             | R             | R             | R             | R             | R             |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 15            | 14            | 13            | 12            | 11            | 10            | 9             | 8             |
| RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      |
| NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 7             | 6             | 5             | 4             | 3             | 2             | 1             | 0             |
| RESERVED      |               |               |               | FCC_VC        |               |               | FCC_EN        |
| NONE          |               |               |               | R/W           |               |               | R/W           |
|               | 0h            |               |               | 0h            |               |               | 0h            |

## Table 14-19228. CSIRX\_STREAM0\_FCC\_CTRL Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                                                                                      |
|-------|---------------|--------|---------|------------------------------------------------------------------------------------------------------------------|
| 31:16 | FRAME_COUNTER | R      | 0h      | Current Frame number being processed                                                                             |
| 15:5  | RESERVED      | NONE   | 0h      | Reserved                                                                                                         |
| 4:1   | FCC_VC        | R/W    | 0h      | Indicates which VC should be used to generate FCC interrupts. This value must not change while fcc_en is enabled |
| 0     | FCC_EN        | R/W    | 0h      | Frame Capture Counter enable.                                                                                    |

## 14.8.6.1.2.57 CSIRX\_STREAM0\_FIFO\_FILL\_LVL Register

## 14.8.6.1.2.57.1 CSIRX\_STREAM0\_FIFO\_FILL\_LVL Register (Offset = 128h) [reset = 0h]

Stream FIFO fill level monitor. This can operate in 2 modes: 1 - Monitor peak fill level until the stream is stopped. 2 - Monitor peak fill level when the first FIFO read is made during a frame.

Return to Summary Table

Table 14-19229. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1128h         |

## Figure 14-9507. CSIRX\_STREAM0\_FIFO\_FILL\_LVL Name Register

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
| RESERVED | RESERVED | MODE     | MODE     | RESERVED | RESERVED | COUNT    | COUNT    |
| NONE     | NONE     | R/W      | R/W      | NONE     | NONE     | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| COUNT    | COUNT    | COUNT    | COUNT    | COUNT    | COUNT    | COUNT    | COUNT    |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19230. CSIRX\_STREAM0\_FIFO\_FILL\_LVL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                  |
|-------|----------|--------|---------|------------------------------------------------------------------------------|
| 31:14 | RESERVED | NONE   | 0h      | Reserved                                                                     |
| 13:12 | MODE     | R/W    | 0h      | 00 -> Fill level detection disabled 01 -> Mode 1 10 -> Mode 2 11 -> Reserved |
| 11:10 | RESERVED | NONE   | 0h      | Reserved                                                                     |
| 9:0   | COUNT    | R      | 0h      | Peak fill level of FIFO.                                                     |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.58 CSIRX\_STREAM1\_CTRL Register

## 14.8.6.1.2.58.1 CSIRX\_STREAM1\_CTRL Register (Offset = 200h) [reset = 0h]

CSI2RX Stream Data output datapath control. Start and Stop commands are independent for each output with the exception of pixel outputs that can never be enabled together. If a pixel output is started while the other is already running, the start command will be ignored. If both pixel outputs are enabled in a single register access, then both start commands are ignored and no pixel output is started.

Return to Summary Table

Table 14-19231. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1200h         |

## Figure 14-9508. CSIRX\_STREAM1\_CTRL Name Register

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
|          | RESERVED |          | SOFT_RST | RESERVED | ABORT    | STOP     | START    |
|          | NONE     |          | R/W1TC   | NONE     | W        | W        | W        |
|          | 0h       |          | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19232. CSIRX\_STREAM1\_CTRL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                          |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:5  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                             |
| 4     | SOFT_RST | R/W1TC | 0h      | Writing 1'b1 will apply a synchronous soft reset of this stream registers/FIFO                                                                                                                                                                                                                                       |
| 3     | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                             |
| 2     | ABORT    | W      | 0h      | Writing 1 this register will cause the csi2rx to stop streaming on the corresponding output immediately. This may corrupt the output protocol. stream_abort_irq is generated on completion of the abort operation.                                                                                                   |
| 1     | STOP     | W      | 0h      | Writing 1 in this register will cause csi2rx to stop streaming on the corresponding output at the end of the current frame. If the command is issued during frame blanking, then the datapath will immediately stop streaming data on that output. stream_stop_irq is generated on completion of the stop operation. |
| 0     | START    | W      | 0h      | Writing 1 in this register enables the corresponding datapath output. It will start streaming data at the start of the next frame that complies with the output configuration. stream_status[31] running indicates when data stream is enabled.                                                                      |

## 14.8.6.1.2.59 CSIRX\_STREAM1\_STATUS Register

## 14.8.6.1.2.59.1 CSIRX\_STREAM1\_STATUS Register (Offset = 204h) [reset = 0h]

CSI2 Target Controller Status. Contains useful debug information such as FSM states.

Return to Summary Table

## Table 14-19233. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1204h         |

## Figure 14-9509. CSIRX\_STREAM1\_STATUS Name Register

| 31         | 30         | 29         | 28         | 27       | 26       | 25           | 24           |
|------------|------------|------------|------------|----------|----------|--------------|--------------|
| RUNNING    | RESERVED   | RESERVED   | RESERVED   | RESERVED | RESERVED | RESERVED     | RESERVED     |
| R          | NONE       | NONE       | NONE       | NONE     | NONE     | NONE         | NONE         |
| 0h         | 0h         | 0h         | 0h         | 0h       | 0h       | 0h           | 0h           |
| 23         | 22         | 21         | 20         | 19       | 18       | 17           | 16           |
| RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED | RESERVED | RESERVED     | RESERVED     |
| NONE       | NONE       | NONE       | NONE       | NONE     | NONE     | NONE         | NONE         |
| 0h         | 0h         | 0h         | 0h         | 0h       | 0h       | 0h           | 0h           |
| 15         | 14         | 13         | 12         | 11       | 10       | 9            | 8            |
| RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED | RESERVED | RESERVED     | READY_STATE  |
| NONE       | NONE       | NONE       | NONE       | NONE     | NONE     | NONE         | R            |
| 0h         | 0h         | 0h         | 0h         | 0h       | 0h       | 0h           | X            |
| 7          | 6          | 5          | 4          | 3        | 2        | 1            | 0            |
| STREAM_FSM | STREAM_FSM | STREAM_FSM | STREAM_FSM | RESERVED | RESERVED | PROTOCOL_FSM | PROTOCOL_FSM |
| R          | R          | R          | R          | NONE     | NONE     | R            | R            |
| 0h         | 0h         | 0h         | 0h         | 0h       | 0h       | 0h           | 0h           |

## Table 14-19234. CSIRX\_STREAM1\_STATUS Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                               |
|-------|-------------|--------|---------|---------------------------------------------------------------------------|
| 31    | RUNNING     | R      | 0h      | The Stream is enabled                                                     |
| 30:9  | RESERVED    | NONE   | 0h      | Reserved                                                                  |
| 8     | READY_STATE | R      | X       | Indicates the state of the pushback signal pixel_ready_if for this stream |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19234. CSIRX\_STREAM1\_STATUS Register Field Descriptions (continued)

| Bit   | Field        | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-------|--------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 7:4   | STREAM_FSM   | R      | 0h      | Output to Stream FSM states: 0x0: STREAM_IDLE 0x1: STREAM_WAIT_CTRL_DATA // Expecting control data next 0x2: STREAM_CTRL // Check contents of Ctrl packet and extract header information 0x3: STREAM_DATA // Pixel stream pixel data unpacking 0x4: STREAM_CONV_PIX_NB // 1st cycle delay for byte2pixel conversion 0x5: STREAM_CONV_PIX_NB_EXT // 2nd cycle delay for byte2pixel conversion 0x6: STREAM_DATA_START // Assert Hsync 0x7: STREAM_DATA_END // De-assert Hysnc 0x8: STREAM_FILL_WAIT // Elastic Buffer cfg - wait until fill level is reached 0x9: STREAM_STOP // Stop at the end of Frame - used to set irq 0xA: STREAM_WAIT_CRC // Wait until CRC check has completed - Full Line cfg 0xB: STREAM_WAIT_PKT_DONE // Wait for CRC to complete before proceeding 0xC: STREAM_PKT_DONE // Packet complete - no error conditions after this point 0xD: STREAM_NULL // NULL pkt received 0xE: STREAM_FLUSH // Flush due to CRC error |
| 3:2   | RESERVED     | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| 1:0   | PROTOCOL_FSM | R      | 0h      | Input to Stream FSM states: 0x0: PROT_IDLE 0x1: PROT_WAIT_CTRL 0x2: PROT_CTRL 0x3: PROT_DATA                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |

## 14.8.6.1.2.60 CSIRX\_STREAM1\_DATA\_CFG Register

## 14.8.6.1.2.60.1 CSIRX\_STREAM1\_DATA\_CFG Register (Offset = 208h) [reset = 0h]

Secondary CSI2 Target Controller Data outputs configuration. This register is used to configure the data types and virtual channels are processed and output by this stream.

Return to Summary Table

Table 14-19235. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1208h         |

## Figure 14-9510. CSIRX\_STREAM1\_DATA\_CFG Name Register

| 31         | 30        | 29               | 28               | 27               | 26               | 25               | 24               |
|------------|-----------|------------------|------------------|------------------|------------------|------------------|------------------|
| VC_SELECT  | VC_SELECT | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        |
| R/W        | R/W       | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| 0h         | 0h        | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 23         | 22        | 21               | 20               | 19               | 18               | 17               | 16               |
| VC_SELECT  | VC_SELECT | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        |
| R/W        | R/W       | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| 0h         | 0h        | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 15         | 14        | 13               | 12               | 11               | 10               | 9                | 8                |
| ENABLE_DT1 | RESERVED  | DATATYPE_SELECT1 | DATATYPE_SELECT1 | DATATYPE_SELECT1 | DATATYPE_SELECT1 | DATATYPE_SELECT1 | DATATYPE_SELECT1 |
| R/W        | NONE      | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| 0h         | 0h        | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 7          | 6         | 5                | 4                | 3                | 2                | 1                | 0                |
| ENABLE_DT0 | RESERVED  | DATATYPE_SELECT0 | DATATYPE_SELECT0 | DATATYPE_SELECT0 | DATATYPE_SELECT0 | DATATYPE_SELECT0 | DATATYPE_SELECT0 |
| R/W        | NONE      | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| 0h         | 0h        | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |

## Table 14-19236. CSIRX\_STREAM1\_DATA\_CFG Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|-------|------------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | VC_SELECT        | R/W    | 0h      | Selection of Virtual Channels to be processed: Default '0' -> All Virtual Channels are processed vc_select0[16] -> Virtual Channel Select 0 is processed vc_select1[17] -> Virtual Channel Select 1 is processed vc_select2[18] -> Virtual Channel Select 2 is processed vc_select3[19] -> Virtual Channel Select 3 is processed vc_select4[20] -> Virtual Channel Select 4 is processed vc_select5[21] -> Virtual Channel Select 5 is processed vc_select6[22] -> Virtual Channel Select 6 is processed vc_select7[23] -> Virtual Channel Select 7 is processed vc_select8[24] -> Virtual Channel Select 8 is processed vc_select9[25] -> Virtual Channel Select 9 is processed vc_select10[26] -> Virtual Channel Select 10 is processed vc_select11[27] -> Virtual Channel Select 11 is processed vc_select12[28] -> Virtual Channel Select 12 is processed vc_select13[29] -> Virtual Channel Select 13 is processed vc_select14[30] -> Virtual Channel Select 14 is processed vc_select15[31] -> Virtual Channel Select 15 is processed |
| 15    | ENABLE_DT1       | R/W    | 0h      | Enable processing of dt1                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 14    | RESERVED         | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 13:8  | DATATYPE_SELECT1 | R/W    | 0h      | Second data type format that this stream will process                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 7     | ENABLE_DT0       | R/W    | 0h      | Enable processing of dt0                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

<!-- image -->

<!-- image -->

## Table 14-19236. CSIRX\_STREAM1\_DATA\_CFG Register Field Descriptions (continued)

| Bit   | Field            | Type   | Reset   | Description                                          |
|-------|------------------|--------|---------|------------------------------------------------------|
| 6     | RESERVED         | NONE   | 0h      | Reserved                                             |
| 5:0   | DATATYPE_SELECT0 | R/W    | 0h      | First data type format that this stream will process |

## 14.8.6.1.2.61 CSIRX\_STREAM1\_CFG Register

## 14.8.6.1.2.61.1 CSIRX\_STREAM1\_CFG Register (Offset = 20Ch) [reset = 0h]

Primary CSI2 Target Controller Data pixel outputs configuration. This register is used to configure the output mode. It is also used to set up some Stream FIFO related settings.

Return to Summary Table

Table 14-19237. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 120Ch         |

## Figure 14-9511. CSIRX\_STREAM1\_CFG Name Register

| 31        | 30         | 29         | 28         | 27        | 26        | 25         | 24              |
|-----------|------------|------------|------------|-----------|-----------|------------|-----------------|
| FIFO_FILL | FIFO_FILL  | FIFO_FILL  | FIFO_FILL  | FIFO_FILL | FIFO_FILL | FIFO_FILL  | FIFO_FILL       |
| R/W       | R/W        | R/W        | R/W        | R/W       | R/W       | R/W        | R/W             |
| 0h        | 0h         | 0h         | 0h         | 0h        | 0h        | 0h         | 0h              |
| 23        | 22         | 21         | 20         | 19        | 18        | 17         | 16              |
| FIFO_FILL | FIFO_FILL  | FIFO_FILL  | FIFO_FILL  | FIFO_FILL | FIFO_FILL | FIFO_FILL  | FIFO_FILL       |
| R/W       | R/W        | R/W        | R/W        | R/W       | R/W       | R/W        | R/W             |
| 0h        | 0h         | 0h         | 0h         | 0h        | 0h        | 0h         | 0h              |
| 15        | 14         | 13         | 12         | 11        | 10        | 9          | 8               |
| RESERVED  | BPP_BYPASS | BPP_BYPASS | BPP_BYPASS | RESERVED  | RESERVED  | FIFO_MODE  | FIFO_MODE       |
| NONE      | R/W        | R/W        | R/W        | NONE      | NONE      | R/W        | R/W             |
| 0h        | 0h         | 0h         | 0h         | 0h        | 0h        | 0h         | 0h              |
| 7         | 6          | 5          | 4          | 3         | 2         | 1          | 0               |
| RESERVED  | RESERVED   | NUM_PIXELS | NUM_PIXELS | RESERVED  | RESERVED  | LS_LE_MODE | INTERFACE_M ODE |
| NONE      | NONE       | R/W        | R/W        | NONE      | NONE      | R/W        | R/W             |
| 0h        | 0h         | 0h         | 0h         | 0h        | 0h        | 0h         | 0h              |

## Table 14-19238. CSIRX\_STREAM1\_CFG Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                   |
|-------|------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | FIFO_FILL  | R/W    | 0h      | Set the FIFO_FILL_LEVEL which is used to hold data in the FIFO until this level is reached before allow data to be pulled. This setting is only used when fifo_mode is set for Large Buffer operation         |
| 15    | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                      |
| 14:12 | BPP_BYPASS | R/W    | 0h      | Force unpacking of any Data type as selected RAW type. 0 - No bypass 1 - unpack as RAW6 2 - unpack as RAW7 3 - unpack as RAW8 4 - unpack as RAW10 5 - unpack as RAW12 6 - unpack as RAW14 7 - unpack as RAW16 |
| 11:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                      |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19238. CSIRX\_STREAM1\_CFG Register Field Descriptions (continued)

| Bit   | Field          | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|----------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 9:8   | FIFO_MODE      | R/W    | 0h      | Stream FIFO configuration, which must be set in accordance to FIFO sizing, flow control and the relationship between the link and pixel interface data rates. Refer to Use Case descriptions for further guidance on FIFO sizing and valid stream configuration options. 00: Full Line Buffer. Hold data in FIFO until CRC check completes. 01: Large Buffer [Fill Level Controlled]. Hold data in FIFO until FIFO_FILL_LEVEL is reached. 1x: Short Buffer. When pixel output data rate can match link data rate, a small buffer can be used to accommodate CDC, pixel data packing, and data rate matching |
| 7:6   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 5:4   | NUM_PIXELS     | R/W    | 0h      | Number of pixels to output from the stream. Valid values are 1, 2, 4 and 8. The width of the pixel interface and the bits per pixel for the selected datatype will determine how many pixels can be output in a single cycle. Default will be 1 pixel per clock. 00 -> 1 pixel per clock 01 -> 2 pixels per clock 10 -> 4 pixels per clock 11 -> 8 pixels per clock [Reserved]                                                                                                                                                                                                                              |
| 3:2   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 1     | LS_LE_MODE     | R/W    | 0h      | Enable LS/LE control of HYSNC_VALID output. By default, LS and LE short packets are not required and HYSC_VALID will be generated from the start and end of payload data.                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 0     | INTERFACE_MODE | R/W    | 0h      | Select the output configuration. Pixel = 0 [default] Packed = 1                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

## 14.8.6.1.2.62 CSIRX\_STREAM1\_MONITOR\_CTRL Register

## 14.8.6.1.2.62.1 CSIRX\_STREAM1\_MONITOR\_CTRL Register (Offset = 210h) [reset = 0h]

Stream Monitor configuration. This register is used to configure the CSI2RX Monitors: Programmable Frame monitor to trigger an event if a truncated frame is detected, Programmable Timer to trigger an event based on a clock cycle counter after a frame start or frame end, Programmable line/byte counters to trigger an event at a specific byte in a line. This register is used to enable/disable CSI2RX programmable interrupt, select the virtual channel for each programmable IT and select the point which will trigger the event. This register should not be modified while the data path is enabled, nor should any of settings be changed when the respective monitor/ counter/timer is enabled. In these cases, the behaviour is unpredictable. Hard reset value is 0x00000000, all interrupt generators disabled on Virtual Channel 0.

## Return to Summary Table

Table 14-19239. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1210h         |

## Figure 14-9512. CSIRX\_STREAM1\_MONITOR\_CTRL Name Register

| 31            | 30           | 29           | 28           | 27           | 26           | 25           | 24           |
|---------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|
| FRAME_LENGTH  | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH |
| R/W           | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h            | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 23            | 22           | 21           | 20           | 19           | 18           | 17           | 16           |
| FRAME_LENGTH  | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH |
| R/W           | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h            | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 15            | 14           | 13           | 12           | 11           | 10           | 9            | 8            |
| FRAME_MON_ EN | FRAME_MON_VC | FRAME_MON_VC | FRAME_MON_VC | FRAME_MON_VC | TIMER_EOF    | TIMER_EN     | TIMER_VC     |
| R/W           | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h            | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 7             | 6            | 5            | 4            | 3            | 2            | 1            | 0            |
| TIMER_VC      | TIMER_VC     | TIMER_VC     | LB_EN        | LB_VC        | LB_VC        | LB_VC        | LB_VC        |
| R/W           | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h            | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |

## Table 14-19240. CSIRX\_STREAM1\_MONITOR\_CTRL Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                                                                                                                                                                                 |
|-------|--------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | FRAME_LENGTH | R/W    | 0h      | Indicates the frame length in lines to detect truncated frames. This value must not change while monitor is enabled, i.e. it must only be changed when the frame_mon_en bit is low. 0x0000 means truncated frame detection feature disabled |
| 15    | FRAME_MON_EN | R/W    | 0h      | Enables monitor. This bit must only be set high after the frame_mon_vc and frame_length have been set.                                                                                                                                      |
| 14:11 | FRAME_MON_VC | R/W    | 0h      | Indicates virtual channel for monitor. This value must not change while monitor is enabled, i.e. it must only be changed when the frame_mon_en bit is low.                                                                                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19240. CSIRX\_STREAM1\_MONITOR\_CTRL Register Field Descriptions (continued)

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                             |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 10    | TIMER_EOF | R/W    | 0h      | Select the starting point of the timer: 0x0: Start of Frame event on selected virtual channel 0x1: End of Frame event on selected virtual channel. This value must not change while timer_en is enabled |
| 9     | TIMER_EN  | R/W    | 0h      | Enables timer based interrupt. This bit must only be set high after the timer_eof and timer_vc have been set.                                                                                           |
| 8:5   | TIMER_VC  | R/W    | 0h      | Indicates which VC should be used to generate timer based interrupt. This value must not change while timer_en is enabled.                                                                              |
| 4     | LB_EN     | R/W    | 0h      | Enables line/byte counter. This bit must only be set high after the lb_vc, line_count and byte_count have been set.                                                                                     |
| 3:0   | LB_VC     | R/W    | 0h      | Indicates which VC should be used to generate line/byte counter interrupt. This value must not change while lb_en is enabled                                                                            |

## 14.8.6.1.2.63 CSIRX\_STREAM1\_MONITOR\_FRAME Register

## 14.8.6.1.2.63.1 CSIRX\_STREAM1\_MONITOR\_FRAME Register (Offset = 214h) [reset = 0h]

Stream Monitor Frame. Used to observe the current frame number and packet size on monitored virtual channels. These values are extracted by the CSI2RX from the last frame start short packet data field.

Return to Summary Table

Table 14-19241. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1214h         |

## Figure 14-9513. CSIRX\_STREAM1\_MONITOR\_FRAME Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| NB          | NB          | NB          | NB          | NB          | NB          | NB          | NB          |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| NB          | NB          | NB          | NB          | NB          | NB          | NB          | NB          |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-19242. CSIRX\_STREAM1\_MONITOR\_FRAME Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                         |
|-------|-------------|--------|---------|-------------------------------------|
| 31:16 | PACKET_SIZE | R      | 0h      | Size of the current payload         |
| 15:0  | NB          | R      | 0h      | Number of the last frame processed. |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.64 CSIRX\_STREAM1\_MONITOR\_LB Register

## 14.8.6.1.2.64.1 CSIRX\_STREAM1\_MONITOR\_LB Register (Offset = 218h) [reset = 0h]

Stream Monitor Line. Used to specify the byte and line numbers that will generate an interrupt. This register must only be modified when the corresponding line/byte enable is disabled.

Return to Summary Table

Table 14-19243. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1218h         |

## Figure 14-9514. CSIRX\_STREAM1\_MONITOR\_LB Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-19244. CSIRX\_STREAM1\_MONITOR\_LB Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                             |
|-------|------------|--------|---------|---------------------------------------------------------------------------------------------------------|
| 31:16 | LINE_COUNT | R/W    | 0h      | Indicates the line number to generate an interrupt. [First line of a Frame is line number 0]            |
| 15:0  | BYTE_COUNT | R/W    | 0h      | Indicates the byte number of the line to generate an interrupt. [First byte of a line is byte number 0] |

## 14.8.6.1.2.65 CSIRX\_STREAM1\_TIMER Register

## 14.8.6.1.2.65.1 CSIRX\_STREAM1\_TIMER Register (Offset = 21Ch) [reset = 0h]

Stream Timer. Used to specify the number of clock cycles until the interrupt is triggered after frame start or frame end. This register must only be modified when the corresponding timer enable is disabled.

Return to Summary Table

Table 14-19245. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 121Ch         |

## Figure 14-9515. CSIRX\_STREAM1\_TIMER Name Register

|   31 |   30 |   29 | 28       |   27 |   26 |   25 | 24    |
|------|------|------|----------|------|------|------|-------|
|      |      |      | RESERVED |      |      |      | COUNT |
|      |      |      | NONE     |      |      |      | R/W   |
|      |      |      | 0h       |      |      |      | 0h    |
|   23 |   22 |   21 | 20       |   19 |   18 |   17 | 16    |
|      |      |      | COUNT    |      |      |      |       |
|      |      |      | R/W      |      |      |      |       |
|      |      |      | 0h       |      |      |      |       |
|   15 |   14 |   13 | 12       |   11 |   10 |    9 | 8     |
|      |      |      | COUNT    |      |      |      |       |
|      |      |      | R/W      |      |      |      |       |
|      |      |      | 0h       |      |      |      |       |
|    7 |    6 |    5 | 4        |    3 |    2 |    1 | 0     |
|      |      |      | COUNT    |      |      |      |       |
|      |      |      | R/W      |      |      |      |       |
|      |      |      | 0h       |      |      |      |       |

## Table 14-19246. CSIRX\_STREAM1\_TIMER Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description            |
|-------|----------|--------|---------|------------------------|
| 31:25 | RESERVED | NONE   | 0h      | Reserved               |
| 24:0  | COUNT    | R/W    | 0h      | Number of clock cycles |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.66 CSIRX\_STREAM1\_FCC\_CFG Register

## 14.8.6.1.2.66.1 CSIRX\_STREAM1\_FCC\_CFG Register (Offset = 220h) [reset = 0h]

Stream Frame Capture Control configuration. Used to specify the frame count value when when the CSI2RX must generate interrupts FCC\_START and FCC\_STOP. This register must only be modified when the corresponding frame count enable is disabled.

Return to Summary Table

Table 14-19247. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1220h         |

## Figure 14-9516. CSIRX\_STREAM1\_FCC\_CFG Name Register

| 31                | 30                | 29                | 28                | 27                | 26                | 25                | 24                |
|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|
| FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 23                | 22                | 21                | 20                | 19                | 18                | 17                | 16                |
| FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 15                | 14                | 13                | 12                | 11                | 10                | 9                 | 8                 |
| FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 7                 | 6                 | 5                 | 4                 | 3                 | 2                 | 1                 | 0                 |
| FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |

## Table 14-19248. CSIRX\_STREAM1\_FCC\_CFG Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                                                                 |
|-------|-------------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | FRAME_COUNT_STOP  | R/W    | 0h      | Indicates the frame number on which the interrupt should be generated and the stream will stop outputting data on the pixel interface. [0x0000 will be continuous frames.]  |
| 15:0  | FRAME_COUNT_START | R/W    | 0h      | Indicates the frame number on which the interrupt should be generated and the stream will start outputting data on the pixel interface. [0x0000 will be the current frame.] |

## 14.8.6.1.2.67 CSIRX\_STREAM1\_FCC\_CTRL Register

## 14.8.6.1.2.67.1 CSIRX\_STREAM1\_FCC\_CTRL Register (Offset = 224h) [reset = 0h]

Stream Frame Capture Counter control. Used to enable / disable the FCC and specify which virtual channel it should operate on.

Return to Summary Table

Table 14-19249. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1224h         |

## Figure 14-9517. CSIRX\_STREAM1\_FCC\_CTRL Name Register

| 31            | 30            | 29            | 28            | 27            | 26            | 25            | 24            |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|
| FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER |
| R             | R             | R             | R             | R             | R             | R             | R             |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 23            | 22            | 21            | 20            | 19            | 18            | 17            | 16            |
| FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER |
| R             | R             | R             | R             | R             | R             | R             | R             |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 15            | 14            | 13            | 12            | 11            | 10            | 9             | 8             |
| RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      |
| NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 7             | 6             | 5             | 4             | 3             | 2             | 1             | 0             |
| RESERVED      |               |               |               | FCC_VC        |               |               | FCC_EN        |
| NONE          |               |               |               | R/W           |               |               | R/W           |
|               | 0h            |               |               | 0h            |               |               | 0h            |

## Table 14-19250. CSIRX\_STREAM1\_FCC\_CTRL Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                                                                                      |
|-------|---------------|--------|---------|------------------------------------------------------------------------------------------------------------------|
| 31:16 | FRAME_COUNTER | R      | 0h      | Current Frame number being processed                                                                             |
| 15:5  | RESERVED      | NONE   | 0h      | Reserved                                                                                                         |
| 4:1   | FCC_VC        | R/W    | 0h      | Indicates which VC should be used to generate FCC interrupts. This value must not change while fcc_en is enabled |
| 0     | FCC_EN        | R/W    | 0h      | Frame Capture Counter enable.                                                                                    |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.68 CSIRX\_STREAM1\_FIFO\_FILL\_LVL Register

## 14.8.6.1.2.68.1 CSIRX\_STREAM1\_FIFO\_FILL\_LVL Register (Offset = 228h) [reset = 0h]

Stream FIFO fill level monitor. This can operate in 2 modes: 1 - Monitor peak fill level until the stream is stopped. 2 - Monitor peak fill level when the first FIFO read is made during a frame.

Return to Summary Table

Table 14-19251. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1228h         |

## Figure 14-9518. CSIRX\_STREAM1\_FIFO\_FILL\_LVL Name Register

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
| RESERVED | RESERVED | MODE     | MODE     | RESERVED | RESERVED | COUNT    | COUNT    |
| NONE     | NONE     | R/W      | R/W      | NONE     | NONE     | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| COUNT    | COUNT    | COUNT    | COUNT    | COUNT    | COUNT    | COUNT    | COUNT    |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19252. CSIRX\_STREAM1\_FIFO\_FILL\_LVL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                  |
|-------|----------|--------|---------|------------------------------------------------------------------------------|
| 31:14 | RESERVED | NONE   | 0h      | Reserved                                                                     |
| 13:12 | MODE     | R/W    | 0h      | 00 -> Fill level detection disabled 01 -> Mode 1 10 -> Mode 2 11 -> Reserved |
| 11:10 | RESERVED | NONE   | 0h      | Reserved                                                                     |
| 9:0   | COUNT    | R      | 0h      | Peak fill level of FIFO.                                                     |

## 14.8.6.1.2.69 CSIRX\_STREAM2\_CTRL Register

## 14.8.6.1.2.69.1 CSIRX\_STREAM2\_CTRL Register (Offset = 300h) [reset = 0h]

CSI2RX Stream Data output datapath control. Start and Stop commands are independent for each output with the exception of pixel outputs that can never be enabled together. If a pixel output is started while the other is already running, the start command will be ignored. If both pixel outputs are enabled in a single register access, then both start commands are ignored and no pixel output is started.

## Return to Summary Table

Table 14-19253. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1300h         |

## Figure 14-9519. CSIRX\_STREAM2\_CTRL Name Register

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
|          | RESERVED |          | SOFT_RST | RESERVED | ABORT    | STOP     | START    |
|          | NONE     |          | R/W1TC   | NONE     | W        | W        | W        |
|          | 0h       |          | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19254. CSIRX\_STREAM2\_CTRL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                          |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:5  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                             |
| 4     | SOFT_RST | R/W1TC | 0h      | Writing 1'b1 will apply a synchronous soft reset of this stream registers/FIFO                                                                                                                                                                                                                                       |
| 3     | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                             |
| 2     | ABORT    | W      | 0h      | Writing 1 this register will cause the csi2rx to stop streaming on the corresponding output immediately. This may corrupt the output protocol. stream_abort_irq is generated on completion of the abort operation.                                                                                                   |
| 1     | STOP     | W      | 0h      | Writing 1 in this register will cause csi2rx to stop streaming on the corresponding output at the end of the current frame. If the command is issued during frame blanking, then the datapath will immediately stop streaming data on that output. stream_stop_irq is generated on completion of the stop operation. |
| 0     | START    | W      | 0h      | Writing 1 in this register enables the corresponding datapath output. It will start streaming data at the start of the next frame that complies with the output configuration. stream_status[31] running indicates when data stream is enabled.                                                                      |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.70 CSIRX\_STREAM2\_STATUS Register

## 14.8.6.1.2.70.1 CSIRX\_STREAM2\_STATUS Register (Offset = 304h) [reset = 0h]

CSI2 Target Controller Status. Contains useful debug information such as FSM states.

Return to Summary Table

## Table 14-19255. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1304h         |

## Figure 14-9520. CSIRX\_STREAM2\_STATUS Name Register

| 31         | 30         | 29         | 28         | 27       | 26       | 25           | 24           |
|------------|------------|------------|------------|----------|----------|--------------|--------------|
| RUNNING    | RESERVED   | RESERVED   | RESERVED   | RESERVED | RESERVED | RESERVED     | RESERVED     |
| R          | NONE       | NONE       | NONE       | NONE     | NONE     | NONE         | NONE         |
| 0h         | 0h         | 0h         | 0h         | 0h       | 0h       | 0h           | 0h           |
| 23         | 22         | 21         | 20         | 19       | 18       | 17           | 16           |
| RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED | RESERVED | RESERVED     | RESERVED     |
| NONE       | NONE       | NONE       | NONE       | NONE     | NONE     | NONE         | NONE         |
| 0h         | 0h         | 0h         | 0h         | 0h       | 0h       | 0h           | 0h           |
| 15         | 14         | 13         | 12         | 11       | 10       | 9            | 8            |
| RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED | RESERVED | RESERVED     | READY_STATE  |
| NONE       | NONE       | NONE       | NONE       | NONE     | NONE     | NONE         | R            |
| 0h         | 0h         | 0h         | 0h         | 0h       | 0h       | 0h           | X            |
| 7          | 6          | 5          | 4          | 3        | 2        | 1            | 0            |
| STREAM_FSM | STREAM_FSM | STREAM_FSM | STREAM_FSM | RESERVED | RESERVED | PROTOCOL_FSM | PROTOCOL_FSM |
| R          | R          | R          | R          | NONE     | NONE     | R            | R            |
| 0h         | 0h         | 0h         | 0h         | 0h       | 0h       | 0h           | 0h           |

## Table 14-19256. CSIRX\_STREAM2\_STATUS Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                               |
|-------|-------------|--------|---------|---------------------------------------------------------------------------|
| 31    | RUNNING     | R      | 0h      | The Stream is enabled                                                     |
| 30:9  | RESERVED    | NONE   | 0h      | Reserved                                                                  |
| 8     | READY_STATE | R      | X       | Indicates the state of the pushback signal pixel_ready_if for this stream |

<!-- image -->

## Table 14-19256. CSIRX\_STREAM2\_STATUS Register Field Descriptions (continued)

| Bit   | Field        | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-------|--------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 7:4   | STREAM_FSM   | R      | 0h      | Output to Stream FSM states: 0x0: STREAM_IDLE 0x1: STREAM_WAIT_CTRL_DATA // Expecting control data next 0x2: STREAM_CTRL // Check contents of Ctrl packet and extract header information 0x3: STREAM_DATA // Pixel stream pixel data unpacking 0x4: STREAM_CONV_PIX_NB // 1st cycle delay for byte2pixel conversion 0x5: STREAM_CONV_PIX_NB_EXT // 2nd cycle delay for byte2pixel conversion 0x6: STREAM_DATA_START // Assert Hsync 0x7: STREAM_DATA_END // De-assert Hysnc 0x8: STREAM_FILL_WAIT // Elastic Buffer cfg - wait until fill level is reached 0x9: STREAM_STOP // Stop at the end of Frame - used to set irq 0xA: STREAM_WAIT_CRC // Wait until CRC check has completed - Full Line cfg 0xB: STREAM_WAIT_PKT_DONE // Wait for CRC to complete before proceeding 0xC: STREAM_PKT_DONE // Packet complete - no error conditions after this point 0xD: STREAM_NULL // NULL pkt received 0xE: STREAM_FLUSH // Flush due to CRC error |
| 3:2   | RESERVED     | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| 1:0   | PROTOCOL_FSM | R      | 0h      | Input to Stream FSM states: 0x0: PROT_IDLE 0x1: PROT_WAIT_CTRL 0x2: PROT_CTRL 0x3: PROT_DATA                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |

<!-- image -->

## 14.8.6.1.2.71 CSIRX\_STREAM2\_DATA\_CFG Register

## 14.8.6.1.2.71.1 CSIRX\_STREAM2\_DATA\_CFG Register (Offset = 308h) [reset = 0h]

Secondary CSI2 Target Controller Data outputs configuration. This register is used to configure the data types and virtual channels are processed and output by this stream.

Return to Summary Table

Table 14-19257. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1308h         |

## Figure 14-9521. CSIRX\_STREAM2\_DATA\_CFG Name Register

| 31         | 30        | 29               | 28               | 27               | 26               | 25               | 24               |
|------------|-----------|------------------|------------------|------------------|------------------|------------------|------------------|
| VC_SELECT  | VC_SELECT | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        |
| R/W        | R/W       | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| 0h         | 0h        | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 23         | 22        | 21               | 20               | 19               | 18               | 17               | 16               |
| VC_SELECT  | VC_SELECT | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        |
| R/W        | R/W       | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| 0h         | 0h        | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 15         | 14        | 13               | 12               | 11               | 10               | 9                | 8                |
| ENABLE_DT1 | RESERVED  | DATATYPE_SELECT1 | DATATYPE_SELECT1 | DATATYPE_SELECT1 | DATATYPE_SELECT1 | DATATYPE_SELECT1 | DATATYPE_SELECT1 |
| R/W        | NONE      | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| 0h         | 0h        | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 7          | 6         | 5                | 4                | 3                | 2                | 1                | 0                |
| ENABLE_DT0 | RESERVED  | DATATYPE_SELECT0 | DATATYPE_SELECT0 | DATATYPE_SELECT0 | DATATYPE_SELECT0 | DATATYPE_SELECT0 | DATATYPE_SELECT0 |
| R/W        | NONE      | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| 0h         | 0h        | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |

## Table 14-19258. CSIRX\_STREAM2\_DATA\_CFG Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|-------|------------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | VC_SELECT        | R/W    | 0h      | Selection of Virtual Channels to be processed: Default '0' -> All Virtual Channels are processed vc_select0[16] -> Virtual Channel Select 0 is processed vc_select1[17] -> Virtual Channel Select 1 is processed vc_select2[18] -> Virtual Channel Select 2 is processed vc_select3[19] -> Virtual Channel Select 3 is processed vc_select4[20] -> Virtual Channel Select 4 is processed vc_select5[21] -> Virtual Channel Select 5 is processed vc_select6[22] -> Virtual Channel Select 6 is processed vc_select7[23] -> Virtual Channel Select 7 is processed vc_select8[24] -> Virtual Channel Select 8 is processed vc_select9[25] -> Virtual Channel Select 9 is processed vc_select10[26] -> Virtual Channel Select 10 is processed vc_select11[27] -> Virtual Channel Select 11 is processed vc_select12[28] -> Virtual Channel Select 12 is processed vc_select13[29] -> Virtual Channel Select 13 is processed vc_select14[30] -> Virtual Channel Select 14 is processed vc_select15[31] -> Virtual Channel Select 15 is processed |
| 15    | ENABLE_DT1       | R/W    | 0h      | Enable processing of dt1                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 14    | RESERVED         | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 13:8  | DATATYPE_SELECT1 | R/W    | 0h      | Second data type format that this stream will process                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 7     | ENABLE_DT0       | R/W    | 0h      | Enable processing of dt0                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

<!-- image -->

## Table 14-19258. CSIRX\_STREAM2\_DATA\_CFG Register Field Descriptions (continued)

| Bit   | Field            | Type   | Reset   | Description                                          |
|-------|------------------|--------|---------|------------------------------------------------------|
| 6     | RESERVED         | NONE   | 0h      | Reserved                                             |
| 5:0   | DATATYPE_SELECT0 | R/W    | 0h      | First data type format that this stream will process |

<!-- image -->

## 14.8.6.1.2.72 CSIRX\_STREAM2\_CFG Register

## 14.8.6.1.2.72.1 CSIRX\_STREAM2\_CFG Register (Offset = 30Ch) [reset = 0h]

Primary CSI2 Target Controller Data pixel outputs configuration. This register is used to configure the output mode. It is also used to set up some Stream FIFO related settings.

Return to Summary Table

Table 14-19259. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 130Ch         |

## Figure 14-9522. CSIRX\_STREAM2\_CFG Name Register

| 31        | 30         | 29         | 28         | 27        | 26        | 25         | 24              |
|-----------|------------|------------|------------|-----------|-----------|------------|-----------------|
| FIFO_FILL | FIFO_FILL  | FIFO_FILL  | FIFO_FILL  | FIFO_FILL | FIFO_FILL | FIFO_FILL  | FIFO_FILL       |
| R/W       | R/W        | R/W        | R/W        | R/W       | R/W       | R/W        | R/W             |
| 0h        | 0h         | 0h         | 0h         | 0h        | 0h        | 0h         | 0h              |
| 23        | 22         | 21         | 20         | 19        | 18        | 17         | 16              |
| FIFO_FILL | FIFO_FILL  | FIFO_FILL  | FIFO_FILL  | FIFO_FILL | FIFO_FILL | FIFO_FILL  | FIFO_FILL       |
| R/W       | R/W        | R/W        | R/W        | R/W       | R/W       | R/W        | R/W             |
| 0h        | 0h         | 0h         | 0h         | 0h        | 0h        | 0h         | 0h              |
| 15        | 14         | 13         | 12         | 11        | 10        | 9          | 8               |
| RESERVED  | BPP_BYPASS | BPP_BYPASS | BPP_BYPASS | RESERVED  | RESERVED  | FIFO_MODE  | FIFO_MODE       |
| NONE      | R/W        | R/W        | R/W        | NONE      | NONE      | R/W        | R/W             |
| 0h        | 0h         | 0h         | 0h         | 0h        | 0h        | 0h         | 0h              |
| 7         | 6          | 5          | 4          | 3         | 2         | 1          | 0               |
| RESERVED  | RESERVED   | NUM_PIXELS | NUM_PIXELS | RESERVED  | RESERVED  | LS_LE_MODE | INTERFACE_M ODE |
| NONE      | NONE       | R/W        | R/W        | NONE      | NONE      | R/W        | R/W             |
| 0h        | 0h         | 0h         | 0h         | 0h        | 0h        | 0h         | 0h              |

## Table 14-19260. CSIRX\_STREAM2\_CFG Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                   |
|-------|------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | FIFO_FILL  | R/W    | 0h      | Set the FIFO_FILL_LEVEL which is used to hold data in the FIFO until this level is reached before allow data to be pulled. This setting is only used when fifo_mode is set for Large Buffer operation         |
| 15    | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                      |
| 14:12 | BPP_BYPASS | R/W    | 0h      | Force unpacking of any Data type as selected RAW type. 0 - No bypass 1 - unpack as RAW6 2 - unpack as RAW7 3 - unpack as RAW8 4 - unpack as RAW10 5 - unpack as RAW12 6 - unpack as RAW14 7 - unpack as RAW16 |
| 11:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                      |

<!-- image -->

## Table 14-19260. CSIRX\_STREAM2\_CFG Register Field Descriptions (continued)

| Bit   | Field          | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|----------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 9:8   | FIFO_MODE      | R/W    | 0h      | Stream FIFO configuration, which must be set in accordance to FIFO sizing, flow control and the relationship between the link and pixel interface data rates. Refer to Use Case descriptions for further guidance on FIFO sizing and valid stream configuration options. 00: Full Line Buffer. Hold data in FIFO until CRC check completes. 01: Large Buffer [Fill Level Controlled]. Hold data in FIFO until FIFO_FILL_LEVEL is reached. 1x: Short Buffer. When pixel output data rate can match link data rate, a small buffer can be used to accommodate CDC, pixel data packing, and data rate matching |
| 7:6   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 5:4   | NUM_PIXELS     | R/W    | 0h      | Number of pixels to output from the stream. Valid values are 1, 2, 4 and 8. The width of the pixel interface and the bits per pixel for the selected datatype will determine how many pixels can be output in a single cycle. Default will be 1 pixel per clock. 00 -> 1 pixel per clock 01 -> 2 pixels per clock 10 -> 4 pixels per clock 11 -> 8 pixels per clock [Reserved]                                                                                                                                                                                                                              |
| 3:2   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 1     | LS_LE_MODE     | R/W    | 0h      | Enable LS/LE control of HYSNC_VALID output. By default, LS and LE short packets are not required and HYSC_VALID will be generated from the start and end of payload data.                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 0     | INTERFACE_MODE | R/W    | 0h      | Select the output configuration. Pixel = 0 [default] Packed = 1                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

<!-- image -->

## 14.8.6.1.2.73 CSIRX\_STREAM2\_MONITOR\_CTRL Register

## 14.8.6.1.2.73.1 CSIRX\_STREAM2\_MONITOR\_CTRL Register (Offset = 310h) [reset = 0h]

Stream Monitor configuration. This register is used to configure the CSI2RX Monitors: Programmable Frame monitor to trigger an event if a truncated frame is detected, Programmable Timer to trigger an event based on a clock cycle counter after a frame start or frame end, Programmable line/byte counters to trigger an event at a specific byte in a line. This register is used to enable/disable CSI2RX programmable interrupt, select the virtual channel for each programmable IT and select the point which will trigger the event. This register should not be modified while the data path is enabled, nor should any of settings be changed when the respective monitor/ counter/timer is enabled. In these cases, the behaviour is unpredictable. Hard reset value is 0x00000000, all interrupt generators disabled on Virtual Channel 0.

## Return to Summary Table

Table 14-19261. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1310h         |

## Figure 14-9523. CSIRX\_STREAM2\_MONITOR\_CTRL Name Register

| 31            | 30           | 29           | 28           | 27           | 26           | 25           | 24           |
|---------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|
| FRAME_LENGTH  | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH |
| R/W           | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h            | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 23            | 22           | 21           | 20           | 19           | 18           | 17           | 16           |
| FRAME_LENGTH  | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH |
| R/W           | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h            | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 15            | 14           | 13           | 12           | 11           | 10           | 9            | 8            |
| FRAME_MON_ EN | FRAME_MON_VC | FRAME_MON_VC | FRAME_MON_VC | FRAME_MON_VC | TIMER_EOF    | TIMER_EN     | TIMER_VC     |
| R/W           | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h            | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 7             | 6            | 5            | 4            | 3            | 2            | 1            | 0            |
| TIMER_VC      | TIMER_VC     | TIMER_VC     | LB_EN        | LB_VC        | LB_VC        | LB_VC        | LB_VC        |
| R/W           | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h            | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |

## Table 14-19262. CSIRX\_STREAM2\_MONITOR\_CTRL Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                                                                                                                                                                                 |
|-------|--------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | FRAME_LENGTH | R/W    | 0h      | Indicates the frame length in lines to detect truncated frames. This value must not change while monitor is enabled, i.e. it must only be changed when the frame_mon_en bit is low. 0x0000 means truncated frame detection feature disabled |
| 15    | FRAME_MON_EN | R/W    | 0h      | Enables monitor. This bit must only be set high after the frame_mon_vc and frame_length have been set.                                                                                                                                      |
| 14:11 | FRAME_MON_VC | R/W    | 0h      | Indicates virtual channel for monitor. This value must not change while monitor is enabled, i.e. it must only be changed when the frame_mon_en bit is low.                                                                                  |

<!-- image -->

## Table 14-19262. CSIRX\_STREAM2\_MONITOR\_CTRL Register Field Descriptions (continued)

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                             |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 10    | TIMER_EOF | R/W    | 0h      | Select the starting point of the timer: 0x0: Start of Frame event on selected virtual channel 0x1: End of Frame event on selected virtual channel. This value must not change while timer_en is enabled |
| 9     | TIMER_EN  | R/W    | 0h      | Enables timer based interrupt. This bit must only be set high after the timer_eof and timer_vc have been set.                                                                                           |
| 8:5   | TIMER_VC  | R/W    | 0h      | Indicates which VC should be used to generate timer based interrupt. This value must not change while timer_en is enabled.                                                                              |
| 4     | LB_EN     | R/W    | 0h      | Enables line/byte counter. This bit must only be set high after the lb_vc, line_count and byte_count have been set.                                                                                     |
| 3:0   | LB_VC     | R/W    | 0h      | Indicates which VC should be used to generate line/byte counter interrupt. This value must not change while lb_en is enabled                                                                            |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.6.1.2.74 CSIRX\_STREAM2\_MONITOR\_FRAME Register

## 14.8.6.1.2.74.1 CSIRX\_STREAM2\_MONITOR\_FRAME Register (Offset = 314h) [reset = 0h]

Stream Monitor Frame. Used to observe the current frame number and packet size on monitored virtual channels. These values are extracted by the CSI2RX from the last frame start short packet data field.

Return to Summary Table

Table 14-19263. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1314h         |

## Figure 14-9524. CSIRX\_STREAM2\_MONITOR\_FRAME Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| NB          | NB          | NB          | NB          | NB          | NB          | NB          | NB          |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| NB          | NB          | NB          | NB          | NB          | NB          | NB          | NB          |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-19264. CSIRX\_STREAM2\_MONITOR\_FRAME Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                         |
|-------|-------------|--------|---------|-------------------------------------|
| 31:16 | PACKET_SIZE | R      | 0h      | Size of the current payload         |
| 15:0  | NB          | R      | 0h      | Number of the last frame processed. |

## 14.8.6.1.2.75 CSIRX\_STREAM2\_MONITOR\_LB Register

## 14.8.6.1.2.75.1 CSIRX\_STREAM2\_MONITOR\_LB Register (Offset = 318h) [reset = 0h]

Stream Monitor Line. Used to specify the byte and line numbers that will generate an interrupt. This register must only be modified when the corresponding line/byte enable is disabled.

Return to Summary Table

Table 14-19265. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1318h         |

## Figure 14-9525. CSIRX\_STREAM2\_MONITOR\_LB Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-19266. CSIRX\_STREAM2\_MONITOR\_LB Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                             |
|-------|------------|--------|---------|---------------------------------------------------------------------------------------------------------|
| 31:16 | LINE_COUNT | R/W    | 0h      | Indicates the line number to generate an interrupt. [First line of a Frame is line number 0]            |
| 15:0  | BYTE_COUNT | R/W    | 0h      | Indicates the byte number of the line to generate an interrupt. [First byte of a line is byte number 0] |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.76 CSIRX\_STREAM2\_TIMER Register

## 14.8.6.1.2.76.1 CSIRX\_STREAM2\_TIMER Register (Offset = 31Ch) [reset = 0h]

Stream Timer. Used to specify the number of clock cycles until the interrupt is triggered after frame start or frame end. This register must only be modified when the corresponding timer enable is disabled.

Return to Summary Table

Table 14-19267. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 131Ch         |

## Figure 14-9526. CSIRX\_STREAM2\_TIMER Name Register

|   31 |   30 |   29 | 28       |   27 |   26 |   25 | 24    |
|------|------|------|----------|------|------|------|-------|
|      |      |      | RESERVED |      |      |      | COUNT |
|      |      |      | NONE     |      |      |      | R/W   |
|      |      |      | 0h       |      |      |      | 0h    |
|   23 |   22 |   21 | 20       |   19 |   18 |   17 | 16    |
|      |      |      | COUNT    |      |      |      |       |
|      |      |      | R/W      |      |      |      |       |
|      |      |      | 0h       |      |      |      |       |
|   15 |   14 |   13 | 12       |   11 |   10 |    9 | 8     |
|      |      |      | COUNT    |      |      |      |       |
|      |      |      | R/W      |      |      |      |       |
|      |      |      | 0h       |      |      |      |       |
|    7 |    6 |    5 | 4        |    3 |    2 |    1 | 0     |
|      |      |      | COUNT    |      |      |      |       |
|      |      |      | R/W      |      |      |      |       |
|      |      |      | 0h       |      |      |      |       |

## Table 14-19268. CSIRX\_STREAM2\_TIMER Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description            |
|-------|----------|--------|---------|------------------------|
| 31:25 | RESERVED | NONE   | 0h      | Reserved               |
| 24:0  | COUNT    | R/W    | 0h      | Number of clock cycles |

## 14.8.6.1.2.77 CSIRX\_STREAM2\_FCC\_CFG Register

## 14.8.6.1.2.77.1 CSIRX\_STREAM2\_FCC\_CFG Register (Offset = 320h) [reset = 0h]

Stream Frame Capture Control configuration. Used to specify the frame count value when when the CSI2RX must generate interrupts FCC\_START and FCC\_STOP. This register must only be modified when the corresponding frame count enable is disabled.

Return to Summary Table

Table 14-19269. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1320h         |

## Figure 14-9527. CSIRX\_STREAM2\_FCC\_CFG Name Register

| 31                | 30                | 29                | 28                | 27                | 26                | 25                | 24                |
|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|
| FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 23                | 22                | 21                | 20                | 19                | 18                | 17                | 16                |
| FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 15                | 14                | 13                | 12                | 11                | 10                | 9                 | 8                 |
| FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 7                 | 6                 | 5                 | 4                 | 3                 | 2                 | 1                 | 0                 |
| FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |

## Table 14-19270. CSIRX\_STREAM2\_FCC\_CFG Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                                                                 |
|-------|-------------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | FRAME_COUNT_STOP  | R/W    | 0h      | Indicates the frame number on which the interrupt should be generated and the stream will stop outputting data on the pixel interface. [0x0000 will be continuous frames.]  |
| 15:0  | FRAME_COUNT_START | R/W    | 0h      | Indicates the frame number on which the interrupt should be generated and the stream will start outputting data on the pixel interface. [0x0000 will be the current frame.] |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.78 CSIRX\_STREAM2\_FCC\_CTRL Register

## 14.8.6.1.2.78.1 CSIRX\_STREAM2\_FCC\_CTRL Register (Offset = 324h) [reset = 0h]

Stream Frame Capture Counter control. Used to enable / disable the FCC and specify which virtual channel it should operate on.

Return to Summary Table

Table 14-19271. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1324h         |

## Figure 14-9528. CSIRX\_STREAM2\_FCC\_CTRL Name Register

| 31            | 30            | 29            | 28            | 27            | 26            | 25            | 24            |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|
| FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER |
| R             | R             | R             | R             | R             | R             | R             | R             |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 23            | 22            | 21            | 20            | 19            | 18            | 17            | 16            |
| FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER |
| R             | R             | R             | R             | R             | R             | R             | R             |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 15            | 14            | 13            | 12            | 11            | 10            | 9             | 8             |
| RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      |
| NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 7             | 6             | 5             | 4             | 3             | 2             | 1             | 0             |
| RESERVED      |               |               |               | FCC_VC        |               |               | FCC_EN        |
| NONE          |               |               |               | R/W           |               |               | R/W           |
|               | 0h            |               |               | 0h            |               |               | 0h            |

## Table 14-19272. CSIRX\_STREAM2\_FCC\_CTRL Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                                                                                      |
|-------|---------------|--------|---------|------------------------------------------------------------------------------------------------------------------|
| 31:16 | FRAME_COUNTER | R      | 0h      | Current Frame number being processed                                                                             |
| 15:5  | RESERVED      | NONE   | 0h      | Reserved                                                                                                         |
| 4:1   | FCC_VC        | R/W    | 0h      | Indicates which VC should be used to generate FCC interrupts. This value must not change while fcc_en is enabled |
| 0     | FCC_EN        | R/W    | 0h      | Frame Capture Counter enable.                                                                                    |

## 14.8.6.1.2.79 CSIRX\_STREAM2\_FIFO\_FILL\_LVL Register

## 14.8.6.1.2.79.1 CSIRX\_STREAM2\_FIFO\_FILL\_LVL Register (Offset = 328h) [reset = 0h]

Stream FIFO fill level monitor. This can operate in 2 modes: 1 - Monitor peak fill level until the stream is stopped. 2 - Monitor peak fill level when the first FIFO read is made during a frame.

Return to Summary Table

Table 14-19273. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1328h         |

## Figure 14-9529. CSIRX\_STREAM2\_FIFO\_FILL\_LVL Name Register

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
| RESERVED | RESERVED | MODE     | MODE     | RESERVED | RESERVED | COUNT    | COUNT    |
| NONE     | NONE     | R/W      | R/W      | NONE     | NONE     | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| COUNT    | COUNT    | COUNT    | COUNT    | COUNT    | COUNT    | COUNT    | COUNT    |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19274. CSIRX\_STREAM2\_FIFO\_FILL\_LVL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                  |
|-------|----------|--------|---------|------------------------------------------------------------------------------|
| 31:14 | RESERVED | NONE   | 0h      | Reserved                                                                     |
| 13:12 | MODE     | R/W    | 0h      | 00 -> Fill level detection disabled 01 -> Mode 1 10 -> Mode 2 11 -> Reserved |
| 11:10 | RESERVED | NONE   | 0h      | Reserved                                                                     |
| 9:0   | COUNT    | R      | 0h      | Peak fill level of FIFO.                                                     |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.80 CSIRX\_STREAM3\_CTRL Register

## 14.8.6.1.2.80.1 CSIRX\_STREAM3\_CTRL Register (Offset = 400h) [reset = 0h]

CSI2RX Stream Data output datapath control. Start and Stop commands are independent for each output with the exception of pixel outputs that can never be enabled together. If a pixel output is started while the other is already running, the start command will be ignored. If both pixel outputs are enabled in a single register access, then both start commands are ignored and no pixel output is started.

Return to Summary Table

Table 14-19275. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1400h         |

## Figure 14-9530. CSIRX\_STREAM3\_CTRL Name Register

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
|          | RESERVED |          | SOFT_RST | RESERVED | ABORT    | STOP     | START    |
|          | NONE     |          | R/W1TC   | NONE     | W        | W        | W        |
|          | 0h       |          | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19276. CSIRX\_STREAM3\_CTRL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                          |
|-------|----------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:5  | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                             |
| 4     | SOFT_RST | R/W1TC | 0h      | Writing 1'b1 will apply a synchronous soft reset of this stream registers/FIFO                                                                                                                                                                                                                                       |
| 3     | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                             |
| 2     | ABORT    | W      | 0h      | Writing 1 this register will cause the csi2rx to stop streaming on the corresponding output immediately. This may corrupt the output protocol. stream_abort_irq is generated on completion of the abort operation.                                                                                                   |
| 1     | STOP     | W      | 0h      | Writing 1 in this register will cause csi2rx to stop streaming on the corresponding output at the end of the current frame. If the command is issued during frame blanking, then the datapath will immediately stop streaming data on that output. stream_stop_irq is generated on completion of the stop operation. |
| 0     | START    | W      | 0h      | Writing 1 in this register enables the corresponding datapath output. It will start streaming data at the start of the next frame that complies with the output configuration. stream_status[31] running indicates when data stream is enabled.                                                                      |

## 14.8.6.1.2.81 CSIRX\_STREAM3\_STATUS Register

## 14.8.6.1.2.81.1 CSIRX\_STREAM3\_STATUS Register (Offset = 404h) [reset = 0h]

CSI2 Target Controller Status. Contains useful debug information such as FSM states.

Return to Summary Table

## Table 14-19277. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1404h         |

## Figure 14-9531. CSIRX\_STREAM3\_STATUS Name Register

| 31         | 30         | 29         | 28         | 27       | 26       | 25           | 24           |
|------------|------------|------------|------------|----------|----------|--------------|--------------|
| RUNNING    | RESERVED   | RESERVED   | RESERVED   | RESERVED | RESERVED | RESERVED     | RESERVED     |
| R          | NONE       | NONE       | NONE       | NONE     | NONE     | NONE         | NONE         |
| 0h         | 0h         | 0h         | 0h         | 0h       | 0h       | 0h           | 0h           |
| 23         | 22         | 21         | 20         | 19       | 18       | 17           | 16           |
| RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED | RESERVED | RESERVED     | RESERVED     |
| NONE       | NONE       | NONE       | NONE       | NONE     | NONE     | NONE         | NONE         |
| 0h         | 0h         | 0h         | 0h         | 0h       | 0h       | 0h           | 0h           |
| 15         | 14         | 13         | 12         | 11       | 10       | 9            | 8            |
| RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED | RESERVED | RESERVED     | READY_STATE  |
| NONE       | NONE       | NONE       | NONE       | NONE     | NONE     | NONE         | R            |
| 0h         | 0h         | 0h         | 0h         | 0h       | 0h       | 0h           | X            |
| 7          | 6          | 5          | 4          | 3        | 2        | 1            | 0            |
| STREAM_FSM | STREAM_FSM | STREAM_FSM | STREAM_FSM | RESERVED | RESERVED | PROTOCOL_FSM | PROTOCOL_FSM |
| R          | R          | R          | R          | NONE     | NONE     | R            | R            |
| 0h         | 0h         | 0h         | 0h         | 0h       | 0h       | 0h           | 0h           |

## Table 14-19278. CSIRX\_STREAM3\_STATUS Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                                                               |
|-------|-------------|--------|---------|---------------------------------------------------------------------------|
| 31    | RUNNING     | R      | 0h      | The Stream is enabled                                                     |
| 30:9  | RESERVED    | NONE   | 0h      | Reserved                                                                  |
| 8     | READY_STATE | R      | X       | Indicates the state of the pushback signal pixel_ready_if for this stream |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19278. CSIRX\_STREAM3\_STATUS Register Field Descriptions (continued)

| Bit   | Field        | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-------|--------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 7:4   | STREAM_FSM   | R      | 0h      | Output to Stream FSM states: 0x0: STREAM_IDLE 0x1: STREAM_WAIT_CTRL_DATA // Expecting control data next 0x2: STREAM_CTRL // Check contents of Ctrl packet and extract header information 0x3: STREAM_DATA // Pixel stream pixel data unpacking 0x4: STREAM_CONV_PIX_NB // 1st cycle delay for byte2pixel conversion 0x5: STREAM_CONV_PIX_NB_EXT // 2nd cycle delay for byte2pixel conversion 0x6: STREAM_DATA_START // Assert Hsync 0x7: STREAM_DATA_END // De-assert Hysnc 0x8: STREAM_FILL_WAIT // Elastic Buffer cfg - wait until fill level is reached 0x9: STREAM_STOP // Stop at the end of Frame - used to set irq 0xA: STREAM_WAIT_CRC // Wait until CRC check has completed - Full Line cfg 0xB: STREAM_WAIT_PKT_DONE // Wait for CRC to complete before proceeding 0xC: STREAM_PKT_DONE // Packet complete - no error conditions after this point 0xD: STREAM_NULL // NULL pkt received 0xE: STREAM_FLUSH // Flush due to CRC error |
| 3:2   | RESERVED     | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| 1:0   | PROTOCOL_FSM | R      | 0h      | Input to Stream FSM states: 0x0: PROT_IDLE 0x1: PROT_WAIT_CTRL 0x2: PROT_CTRL 0x3: PROT_DATA                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |

## 14.8.6.1.2.82 CSIRX\_STREAM3\_DATA\_CFG Register

## 14.8.6.1.2.82.1 CSIRX\_STREAM3\_DATA\_CFG Register (Offset = 408h) [reset = 0h]

Secondary CSI2 Target Controller Data outputs configuration. This register is used to configure the data types and virtual channels are processed and output by this stream.

Return to Summary Table

Table 14-19279. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1408h         |

## Figure 14-9532. CSIRX\_STREAM3\_DATA\_CFG Name Register

| 31         | 30        | 29               | 28               | 27               | 26               | 25               | 24               |
|------------|-----------|------------------|------------------|------------------|------------------|------------------|------------------|
| VC_SELECT  | VC_SELECT | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        |
| R/W        | R/W       | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| 0h         | 0h        | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 23         | 22        | 21               | 20               | 19               | 18               | 17               | 16               |
| VC_SELECT  | VC_SELECT | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        | VC_SELECT        |
| R/W        | R/W       | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| 0h         | 0h        | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 15         | 14        | 13               | 12               | 11               | 10               | 9                | 8                |
| ENABLE_DT1 | RESERVED  | DATATYPE_SELECT1 | DATATYPE_SELECT1 | DATATYPE_SELECT1 | DATATYPE_SELECT1 | DATATYPE_SELECT1 | DATATYPE_SELECT1 |
| R/W        | NONE      | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| 0h         | 0h        | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |
| 7          | 6         | 5                | 4                | 3                | 2                | 1                | 0                |
| ENABLE_DT0 | RESERVED  | DATATYPE_SELECT0 | DATATYPE_SELECT0 | DATATYPE_SELECT0 | DATATYPE_SELECT0 | DATATYPE_SELECT0 | DATATYPE_SELECT0 |
| R/W        | NONE      | R/W              | R/W              | R/W              | R/W              | R/W              | R/W              |
| 0h         | 0h        | 0h               | 0h               | 0h               | 0h               | 0h               | 0h               |

## Table 14-19280. CSIRX\_STREAM3\_DATA\_CFG Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
|-------|------------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | VC_SELECT        | R/W    | 0h      | Selection of Virtual Channels to be processed: Default '0' -> All Virtual Channels are processed vc_select0[16] -> Virtual Channel Select 0 is processed vc_select1[17] -> Virtual Channel Select 1 is processed vc_select2[18] -> Virtual Channel Select 2 is processed vc_select3[19] -> Virtual Channel Select 3 is processed vc_select4[20] -> Virtual Channel Select 4 is processed vc_select5[21] -> Virtual Channel Select 5 is processed vc_select6[22] -> Virtual Channel Select 6 is processed vc_select7[23] -> Virtual Channel Select 7 is processed vc_select8[24] -> Virtual Channel Select 8 is processed vc_select9[25] -> Virtual Channel Select 9 is processed vc_select10[26] -> Virtual Channel Select 10 is processed vc_select11[27] -> Virtual Channel Select 11 is processed vc_select12[28] -> Virtual Channel Select 12 is processed vc_select13[29] -> Virtual Channel Select 13 is processed vc_select14[30] -> Virtual Channel Select 14 is processed vc_select15[31] -> Virtual Channel Select 15 is processed |
| 15    | ENABLE_DT1       | R/W    | 0h      | Enable processing of dt1                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 14    | RESERVED         | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| 13:8  | DATATYPE_SELECT1 | R/W    | 0h      | Second data type format that this stream will process                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 7     | ENABLE_DT0       | R/W    | 0h      | Enable processing of dt0                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

<!-- image -->

<!-- image -->

## Table 14-19280. CSIRX\_STREAM3\_DATA\_CFG Register Field Descriptions (continued)

| Bit   | Field            | Type   | Reset   | Description                                          |
|-------|------------------|--------|---------|------------------------------------------------------|
| 6     | RESERVED         | NONE   | 0h      | Reserved                                             |
| 5:0   | DATATYPE_SELECT0 | R/W    | 0h      | First data type format that this stream will process |

## 14.8.6.1.2.83 CSIRX\_STREAM3\_CFG Register

## 14.8.6.1.2.83.1 CSIRX\_STREAM3\_CFG Register (Offset = 40Ch) [reset = 0h]

Primary CSI2 Target Controller Data pixel outputs configuration. This register is used to configure the output mode. It is also used to set up some Stream FIFO related settings.

Return to Summary Table

Table 14-19281. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 140Ch         |

## Figure 14-9533. CSIRX\_STREAM3\_CFG Name Register

| 31        | 30         | 29         | 28         | 27        | 26        | 25         | 24              |
|-----------|------------|------------|------------|-----------|-----------|------------|-----------------|
| FIFO_FILL | FIFO_FILL  | FIFO_FILL  | FIFO_FILL  | FIFO_FILL | FIFO_FILL | FIFO_FILL  | FIFO_FILL       |
| R/W       | R/W        | R/W        | R/W        | R/W       | R/W       | R/W        | R/W             |
| 0h        | 0h         | 0h         | 0h         | 0h        | 0h        | 0h         | 0h              |
| 23        | 22         | 21         | 20         | 19        | 18        | 17         | 16              |
| FIFO_FILL | FIFO_FILL  | FIFO_FILL  | FIFO_FILL  | FIFO_FILL | FIFO_FILL | FIFO_FILL  | FIFO_FILL       |
| R/W       | R/W        | R/W        | R/W        | R/W       | R/W       | R/W        | R/W             |
| 0h        | 0h         | 0h         | 0h         | 0h        | 0h        | 0h         | 0h              |
| 15        | 14         | 13         | 12         | 11        | 10        | 9          | 8               |
| RESERVED  | BPP_BYPASS | BPP_BYPASS | BPP_BYPASS | RESERVED  | RESERVED  | FIFO_MODE  | FIFO_MODE       |
| NONE      | R/W        | R/W        | R/W        | NONE      | NONE      | R/W        | R/W             |
| 0h        | 0h         | 0h         | 0h         | 0h        | 0h        | 0h         | 0h              |
| 7         | 6          | 5          | 4          | 3         | 2         | 1          | 0               |
| RESERVED  | RESERVED   | NUM_PIXELS | NUM_PIXELS | RESERVED  | RESERVED  | LS_LE_MODE | INTERFACE_M ODE |
| NONE      | NONE       | R/W        | R/W        | NONE      | NONE      | R/W        | R/W             |
| 0h        | 0h         | 0h         | 0h         | 0h        | 0h        | 0h         | 0h              |

## Table 14-19282. CSIRX\_STREAM3\_CFG Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                                   |
|-------|------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | FIFO_FILL  | R/W    | 0h      | Set the FIFO_FILL_LEVEL which is used to hold data in the FIFO until this level is reached before allow data to be pulled. This setting is only used when fifo_mode is set for Large Buffer operation         |
| 15    | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                      |
| 14:12 | BPP_BYPASS | R/W    | 0h      | Force unpacking of any Data type as selected RAW type. 0 - No bypass 1 - unpack as RAW6 2 - unpack as RAW7 3 - unpack as RAW8 4 - unpack as RAW10 5 - unpack as RAW12 6 - unpack as RAW14 7 - unpack as RAW16 |
| 11:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                      |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19282. CSIRX\_STREAM3\_CFG Register Field Descriptions (continued)

| Bit   | Field          | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------|----------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 9:8   | FIFO_MODE      | R/W    | 0h      | Stream FIFO configuration, which must be set in accordance to FIFO sizing, flow control and the relationship between the link and pixel interface data rates. Refer to Use Case descriptions for further guidance on FIFO sizing and valid stream configuration options. 00: Full Line Buffer. Hold data in FIFO until CRC check completes. 01: Large Buffer [Fill Level Controlled]. Hold data in FIFO until FIFO_FILL_LEVEL is reached. 1x: Short Buffer. When pixel output data rate can match link data rate, a small buffer can be used to accommodate CDC, pixel data packing, and data rate matching |
| 7:6   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 5:4   | NUM_PIXELS     | R/W    | 0h      | Number of pixels to output from the stream. Valid values are 1, 2, 4 and 8. The width of the pixel interface and the bits per pixel for the selected datatype will determine how many pixels can be output in a single cycle. Default will be 1 pixel per clock. 00 -> 1 pixel per clock 01 -> 2 pixels per clock 10 -> 4 pixels per clock 11 -> 8 pixels per clock [Reserved]                                                                                                                                                                                                                              |
| 3:2   | RESERVED       | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| 1     | LS_LE_MODE     | R/W    | 0h      | Enable LS/LE control of HYSNC_VALID output. By default, LS and LE short packets are not required and HYSC_VALID will be generated from the start and end of payload data.                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 0     | INTERFACE_MODE | R/W    | 0h      | Select the output configuration. Pixel = 0 [default] Packed = 1                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

## 14.8.6.1.2.84 CSIRX\_STREAM3\_MONITOR\_CTRL Register

## 14.8.6.1.2.84.1 CSIRX\_STREAM3\_MONITOR\_CTRL Register (Offset = 410h) [reset = 0h]

Stream Monitor configuration. This register is used to configure the CSI2RX Monitors: Programmable Frame monitor to trigger an event if a truncated frame is detected, Programmable Timer to trigger an event based on a clock cycle counter after a frame start or frame end, Programmable line/byte counters to trigger an event at a specific byte in a line. This register is used to enable/disable CSI2RX programmable interrupt, select the virtual channel for each programmable IT and select the point which will trigger the event. This register should not be modified while the data path is enabled, nor should any of settings be changed when the respective monitor/ counter/timer is enabled. In these cases, the behaviour is unpredictable. Hard reset value is 0x00000000, all interrupt generators disabled on Virtual Channel 0.

## Return to Summary Table

Table 14-19283. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1410h         |

## Figure 14-9534. CSIRX\_STREAM3\_MONITOR\_CTRL Name Register

| 31            | 30           | 29           | 28           | 27           | 26           | 25           | 24           |
|---------------|--------------|--------------|--------------|--------------|--------------|--------------|--------------|
| FRAME_LENGTH  | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH |
| R/W           | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h            | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 23            | 22           | 21           | 20           | 19           | 18           | 17           | 16           |
| FRAME_LENGTH  | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH | FRAME_LENGTH |
| R/W           | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h            | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 15            | 14           | 13           | 12           | 11           | 10           | 9            | 8            |
| FRAME_MON_ EN | FRAME_MON_VC | FRAME_MON_VC | FRAME_MON_VC | FRAME_MON_VC | TIMER_EOF    | TIMER_EN     | TIMER_VC     |
| R/W           | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h            | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |
| 7             | 6            | 5            | 4            | 3            | 2            | 1            | 0            |
| TIMER_VC      | TIMER_VC     | TIMER_VC     | LB_EN        | LB_VC        | LB_VC        | LB_VC        | LB_VC        |
| R/W           | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          | R/W          |
| 0h            | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           | 0h           |

Table 14-19284. CSIRX\_STREAM3\_MONITOR\_CTRL Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                                                                                                                                                                                 |
|-------|--------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | FRAME_LENGTH | R/W    | 0h      | Indicates the frame length in lines to detect truncated frames. This value must not change while monitor is enabled, i.e. it must only be changed when the frame_mon_en bit is low. 0x0000 means truncated frame detection feature disabled |
| 15    | FRAME_MON_EN | R/W    | 0h      | Enables monitor. This bit must only be set high after the frame_mon_vc and frame_length have been set.                                                                                                                                      |
| 14:11 | FRAME_MON_VC | R/W    | 0h      | Indicates virtual channel for monitor. This value must not change while monitor is enabled, i.e. it must only be changed when the frame_mon_en bit is low.                                                                                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19284. CSIRX\_STREAM3\_MONITOR\_CTRL Register Field Descriptions (continued)

| Bit   | Field     | Type   | Reset   | Description                                                                                                                                                                                             |
|-------|-----------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 10    | TIMER_EOF | R/W    | 0h      | Select the starting point of the timer: 0x0: Start of Frame event on selected virtual channel 0x1: End of Frame event on selected virtual channel. This value must not change while timer_en is enabled |
| 9     | TIMER_EN  | R/W    | 0h      | Enables timer based interrupt. This bit must only be set high after the timer_eof and timer_vc have been set.                                                                                           |
| 8:5   | TIMER_VC  | R/W    | 0h      | Indicates which VC should be used to generate timer based interrupt. This value must not change while timer_en is enabled.                                                                              |
| 4     | LB_EN     | R/W    | 0h      | Enables line/byte counter. This bit must only be set high after the lb_vc, line_count and byte_count have been set.                                                                                     |
| 3:0   | LB_VC     | R/W    | 0h      | Indicates which VC should be used to generate line/byte counter interrupt. This value must not change while lb_en is enabled                                                                            |

## 14.8.6.1.2.85 CSIRX\_STREAM3\_MONITOR\_FRAME Register

## 14.8.6.1.2.85.1 CSIRX\_STREAM3\_MONITOR\_FRAME Register (Offset = 414h) [reset = 0h]

Stream Monitor Frame. Used to observe the current frame number and packet size on monitored virtual channels. These values are extracted by the CSI2RX from the last frame start short packet data field.

Return to Summary Table

Table 14-19285. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1414h         |

## Figure 14-9535. CSIRX\_STREAM3\_MONITOR\_FRAME Name Register

| 31          | 30          | 29          | 28          | 27          | 26          | 25          | 24          |
|-------------|-------------|-------------|-------------|-------------|-------------|-------------|-------------|
| PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 23          | 22          | 21          | 20          | 19          | 18          | 17          | 16          |
| PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE | PACKET_SIZE |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 15          | 14          | 13          | 12          | 11          | 10          | 9           | 8           |
| NB          | NB          | NB          | NB          | NB          | NB          | NB          | NB          |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |
| 7           | 6           | 5           | 4           | 3           | 2           | 1           | 0           |
| NB          | NB          | NB          | NB          | NB          | NB          | NB          | NB          |
| R           | R           | R           | R           | R           | R           | R           | R           |
| 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          | 0h          |

## Table 14-19286. CSIRX\_STREAM3\_MONITOR\_FRAME Register Field Descriptions

| Bit   | Field       | Type   | Reset   | Description                         |
|-------|-------------|--------|---------|-------------------------------------|
| 31:16 | PACKET_SIZE | R      | 0h      | Size of the current payload         |
| 15:0  | NB          | R      | 0h      | Number of the last frame processed. |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.86 CSIRX\_STREAM3\_MONITOR\_LB Register

## 14.8.6.1.2.86.1 CSIRX\_STREAM3\_MONITOR\_LB Register (Offset = 418h) [reset = 0h]

Stream Monitor Line. Used to specify the byte and line numbers that will generate an interrupt. This register must only be modified when the corresponding line/byte enable is disabled.

Return to Summary Table

Table 14-19287. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1418h         |

## Figure 14-9536. CSIRX\_STREAM3\_MONITOR\_LB Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT | LINE_COUNT |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT | BYTE_COUNT |
| R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        | R/W        |
| 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         | 0h         |

## Table 14-19288. CSIRX\_STREAM3\_MONITOR\_LB Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                             |
|-------|------------|--------|---------|---------------------------------------------------------------------------------------------------------|
| 31:16 | LINE_COUNT | R/W    | 0h      | Indicates the line number to generate an interrupt. [First line of a Frame is line number 0]            |
| 15:0  | BYTE_COUNT | R/W    | 0h      | Indicates the byte number of the line to generate an interrupt. [First byte of a line is byte number 0] |

## 14.8.6.1.2.87 CSIRX\_STREAM3\_TIMER Register

## 14.8.6.1.2.87.1 CSIRX\_STREAM3\_TIMER Register (Offset = 41Ch) [reset = 0h]

Stream Timer. Used to specify the number of clock cycles until the interrupt is triggered after frame start or frame end. This register must only be modified when the corresponding timer enable is disabled.

Return to Summary Table

Table 14-19289. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 141Ch         |

## Figure 14-9537. CSIRX\_STREAM3\_TIMER Name Register

|   31 |   30 |   29 | 28       |   27 |   26 |   25 | 24    |
|------|------|------|----------|------|------|------|-------|
|      |      |      | RESERVED |      |      |      | COUNT |
|      |      |      | NONE     |      |      |      | R/W   |
|      |      |      | 0h       |      |      |      | 0h    |
|   23 |   22 |   21 | 20       |   19 |   18 |   17 | 16    |
|      |      |      | COUNT    |      |      |      |       |
|      |      |      | R/W      |      |      |      |       |
|      |      |      | 0h       |      |      |      |       |
|   15 |   14 |   13 | 12       |   11 |   10 |    9 | 8     |
|      |      |      | COUNT    |      |      |      |       |
|      |      |      | R/W      |      |      |      |       |
|      |      |      | 0h       |      |      |      |       |
|    7 |    6 |    5 | 4        |    3 |    2 |    1 | 0     |
|      |      |      | COUNT    |      |      |      |       |
|      |      |      | R/W      |      |      |      |       |
|      |      |      | 0h       |      |      |      |       |

## Table 14-19290. CSIRX\_STREAM3\_TIMER Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description            |
|-------|----------|--------|---------|------------------------|
| 31:25 | RESERVED | NONE   | 0h      | Reserved               |
| 24:0  | COUNT    | R/W    | 0h      | Number of clock cycles |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.88 CSIRX\_STREAM3\_FCC\_CFG Register

## 14.8.6.1.2.88.1 CSIRX\_STREAM3\_FCC\_CFG Register (Offset = 420h) [reset = 0h]

Stream Frame Capture Control configuration. Used to specify the frame count value when when the CSI2RX must generate interrupts FCC\_START and FCC\_STOP. This register must only be modified when the corresponding frame count enable is disabled.

Return to Summary Table

Table 14-19291. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1420h         |

## Figure 14-9538. CSIRX\_STREAM3\_FCC\_CFG Name Register

| 31                | 30                | 29                | 28                | 27                | 26                | 25                | 24                |
|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|
| FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 23                | 22                | 21                | 20                | 19                | 18                | 17                | 16                |
| FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  | FRAME_COUNT_STOP  |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 15                | 14                | 13                | 12                | 11                | 10                | 9                 | 8                 |
| FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 7                 | 6                 | 5                 | 4                 | 3                 | 2                 | 1                 | 0                 |
| FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START | FRAME_COUNT_START |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |

## Table 14-19292. CSIRX\_STREAM3\_FCC\_CFG Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                                                                 |
|-------|-------------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:16 | FRAME_COUNT_STOP  | R/W    | 0h      | Indicates the frame number on which the interrupt should be generated and the stream will stop outputting data on the pixel interface. [0x0000 will be continuous frames.]  |
| 15:0  | FRAME_COUNT_START | R/W    | 0h      | Indicates the frame number on which the interrupt should be generated and the stream will start outputting data on the pixel interface. [0x0000 will be the current frame.] |

## 14.8.6.1.2.89 CSIRX\_STREAM3\_FCC\_CTRL Register

## 14.8.6.1.2.89.1 CSIRX\_STREAM3\_FCC\_CTRL Register (Offset = 424h) [reset = 0h]

Stream Frame Capture Counter control. Used to enable / disable the FCC and specify which virtual channel it should operate on.

Return to Summary Table

Table 14-19293. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1424h         |

## Figure 14-9539. CSIRX\_STREAM3\_FCC\_CTRL Name Register

| 31            | 30            | 29            | 28            | 27            | 26            | 25            | 24            |
|---------------|---------------|---------------|---------------|---------------|---------------|---------------|---------------|
| FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER |
| R             | R             | R             | R             | R             | R             | R             | R             |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 23            | 22            | 21            | 20            | 19            | 18            | 17            | 16            |
| FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER | FRAME_COUNTER |
| R             | R             | R             | R             | R             | R             | R             | R             |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 15            | 14            | 13            | 12            | 11            | 10            | 9             | 8             |
| RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      | RESERVED      |
| NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          | NONE          |
| 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            | 0h            |
| 7             | 6             | 5             | 4             | 3             | 2             | 1             | 0             |
| RESERVED      |               |               |               | FCC_VC        |               |               | FCC_EN        |
| NONE          |               |               |               | R/W           |               |               | R/W           |
|               | 0h            |               |               | 0h            |               |               | 0h            |

## Table 14-19294. CSIRX\_STREAM3\_FCC\_CTRL Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                                                                                      |
|-------|---------------|--------|---------|------------------------------------------------------------------------------------------------------------------|
| 31:16 | FRAME_COUNTER | R      | 0h      | Current Frame number being processed                                                                             |
| 15:5  | RESERVED      | NONE   | 0h      | Reserved                                                                                                         |
| 4:1   | FCC_VC        | R/W    | 0h      | Indicates which VC should be used to generate FCC interrupts. This value must not change while fcc_en is enabled |
| 0     | FCC_EN        | R/W    | 0h      | Frame Capture Counter enable.                                                                                    |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.90 CSIRX\_STREAM3\_FIFO\_FILL\_LVL Register

## 14.8.6.1.2.90.1 CSIRX\_STREAM3\_FIFO\_FILL\_LVL Register (Offset = 428h) [reset = 0h]

Stream FIFO fill level monitor. This can operate in 2 modes: 1 - Monitor peak fill level until the stream is stopped. 2 - Monitor peak fill level when the first FIFO read is made during a frame.

Return to Summary Table

Table 14-19295. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1428h         |

## Figure 14-9540. CSIRX\_STREAM3\_FIFO\_FILL\_LVL Name Register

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
| RESERVED | RESERVED | MODE     | MODE     | RESERVED | RESERVED | COUNT    | COUNT    |
| NONE     | NONE     | R/W      | R/W      | NONE     | NONE     | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0        |
| COUNT    | COUNT    | COUNT    | COUNT    | COUNT    | COUNT    | COUNT    | COUNT    |
| R        | R        | R        | R        | R        | R        | R        | R        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-19296. CSIRX\_STREAM3\_FIFO\_FILL\_LVL Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                  |
|-------|----------|--------|---------|------------------------------------------------------------------------------|
| 31:14 | RESERVED | NONE   | 0h      | Reserved                                                                     |
| 13:12 | MODE     | R/W    | 0h      | 00 -> Fill level detection disabled 01 -> Mode 1 10 -> Mode 2 11 -> Reserved |
| 11:10 | RESERVED | NONE   | 0h      | Reserved                                                                     |
| 9:0   | COUNT    | R      | 0h      | Peak fill level of FIFO.                                                     |

## 14.8.6.1.2.91 CSIRX\_ASF\_INT\_STATUS Register

## 14.8.6.1.2.91.1 CSIRX\_ASF\_INT\_STATUS Register (Offset = 900h) [reset = 0h]

ASF Interrupt Status Register. This register indicates the source of ASF interrupts. The corresponding bit in the mask register must be clear for a bit to be set. If any bit is set in this register the asf\_int\_fatal or asf\_int\_nonfatal signal will be asserted. Writing to either raw or masked status registers, clear both registers. For test purposes, trigger signal interrupt event by writing to the ASF interrupt status test register.

## Return to Summary Table

Table 14-19297. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1900h         |

## Figure 14-9541. CSIRX\_ASF\_INT\_STATUS Name Register

| 31             | 30                 | 29                | 28                | 27            | 26            | 25                   | 24                 |
|----------------|--------------------|-------------------|-------------------|---------------|---------------|----------------------|--------------------|
| RESERVED_31_7  | RESERVED_31_7      | RESERVED_31_7     | RESERVED_31_7     | RESERVED_31_7 | RESERVED_31_7 | RESERVED_31_7        | RESERVED_31_7      |
| R              | R                  | R                 | R                 | R             | R             | R                    | R                  |
| 0h             | 0h                 | 0h                | 0h                | 0h            | 0h            | 0h                   | 0h                 |
| 23             | 22                 | 21                | 20                | 19            | 18            | 17                   | 16                 |
| RESERVED_31_7  | RESERVED_31_7      | RESERVED_31_7     | RESERVED_31_7     | RESERVED_31_7 | RESERVED_31_7 | RESERVED_31_7        | RESERVED_31_7      |
| R              | R                  | R                 | R                 | R             | R             | R                    | R                  |
| 0h             | 0h                 | 0h                | 0h                | 0h            | 0h            | 0h                   | 0h                 |
| 15             | 14                 | 13                | 12                | 11            | 10            | 9                    | 8                  |
| RESERVED_31_7  | RESERVED_31_7      | RESERVED_31_7     | RESERVED_31_7     | RESERVED_31_7 | RESERVED_31_7 | RESERVED_31_7        | RESERVED_31_7      |
| R              | R                  | R                 | R                 | R             | R             | R                    | R                  |
| 0h             | 0h                 | 0h                | 0h                | 0h            | 0h            | 0h                   | 0h                 |
| 7              | 6                  | 5                 | 4                 | 3             | 2             | 1                    | 0                  |
| RESERVED_31 _7 | ASF_INTEGRIT Y_ERR | ASF_PROTOC OL_ERR | ASF_TRANS_T O_ERR | ASF_CSR_ER R  | ASF_DAP_ERR   | ASF_SRAM_U NCORR_ERR | ASF_SRAM_C ORR_ERR |
| R              | R/W1TC             | R/W1TC            | R/W1TC            | R/W1TC        | R/W1TC        | R/W1TC               | R/W1TC             |
| 0h             | 0h                 | 0h                | 0h                | 0h            | 0h            | 0h                   | 0h                 |

## Table 14-19298. CSIRX\_ASF\_INT\_STATUS Register Field Descriptions

| Bit   | Field                | Type   | Reset   | Description                                        |
|-------|----------------------|--------|---------|----------------------------------------------------|
| 31:7  | RESERVED_31_7        | R      | 0h      | Reserved, read as 0, ignored on write.             |
| 6     | ASF_INTEGRITY_ERR    | R/W1TC | 0h      | Integrity error interrupt                          |
| 5     | ASF_PROTOCOL_ERR     | R/W1TC | 0h      | Protocol error interrupt                           |
| 4     | ASF_TRANS_TO_ERR     | R/W1TC | 0h      | Transaction timeouts error interrupt               |
| 3     | ASF_CSR_ERR          | R/W1TC | 0h      | Configuration and status registers error interrupt |
| 2     | ASF_DAP_ERR          | R/W1TC | 0h      | Data and address paths parity error interrupt      |
| 1     | ASF_SRAM_UNCORR_E RR | R/W1TC | 0h      | SRAM uncorrectable error interrupt                 |
| 0     | ASF_SRAM_CORR_ERR    | R/W1TC | 0h      | SRAM correctable error interrupt                   |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.92 CSIRX\_ASF\_INT\_RAW\_STATUS Register

## 14.8.6.1.2.92.1 CSIRX\_ASF\_INT\_RAW\_STATUS Register (Offset = 904h) [reset = 0h]

ASF Interrupt Raw Status Register. A bit set in this raw register indicates a source of ASF fault in the corresponding feature. Writing to either raw or masked status registers, clear both registers. For test purposes, trigger signal interrupt event by writing to the ASF interrupt status test register.

Return to Summary Table

Table 14-19299. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1904h         |

## Figure 14-9542. CSIRX\_ASF\_INT\_RAW\_STATUS Name Register

| 31             | 30                 | 29                | 28                | 27            | 26            | 25                   | 24                 |
|----------------|--------------------|-------------------|-------------------|---------------|---------------|----------------------|--------------------|
| RESERVED_31_7  | RESERVED_31_7      | RESERVED_31_7     | RESERVED_31_7     | RESERVED_31_7 | RESERVED_31_7 | RESERVED_31_7        | RESERVED_31_7      |
| R              | R                  | R                 | R                 | R             | R             | R                    | R                  |
| 0h             | 0h                 | 0h                | 0h                | 0h            | 0h            | 0h                   | 0h                 |
| 23             | 22                 | 21                | 20                | 19            | 18            | 17                   | 16                 |
| RESERVED_31_7  | RESERVED_31_7      | RESERVED_31_7     | RESERVED_31_7     | RESERVED_31_7 | RESERVED_31_7 | RESERVED_31_7        | RESERVED_31_7      |
| R              | R                  | R                 | R                 | R             | R             | R                    | R                  |
| 0h             | 0h                 | 0h                | 0h                | 0h            | 0h            | 0h                   | 0h                 |
| 15             | 14                 | 13                | 12                | 11            | 10            | 9                    | 8                  |
| RESERVED_31_7  | RESERVED_31_7      | RESERVED_31_7     | RESERVED_31_7     | RESERVED_31_7 | RESERVED_31_7 | RESERVED_31_7        | RESERVED_31_7      |
| R              | R                  | R                 | R                 | R             | R             | R                    | R                  |
| 0h             | 0h                 | 0h                | 0h                | 0h            | 0h            | 0h                   | 0h                 |
| 7              | 6                  | 5                 | 4                 | 3             | 2             | 1                    | 0                  |
| RESERVED_31 _7 | ASF_INTEGRIT Y_ERR | ASF_PROTOC OL_ERR | ASF_TRANS_T O_ERR | ASF_CSR_ER R  | ASF_DAP_ERR   | ASF_SRAM_U NCORR_ERR | ASF_SRAM_C ORR_ERR |
| R              | R/W1TC             | R/W1TC            | R/W1TC            | R/W1TC        | R/W1TC        | R/W1TC               | R/W1TC             |
| 0h             | 0h                 | 0h                | 0h                | 0h            | 0h            | 0h                   | 0h                 |

## Table 14-19300. CSIRX\_ASF\_INT\_RAW\_STATUS Register Field Descriptions

| Bit   | Field                | Type   | Reset   | Description                                        |
|-------|----------------------|--------|---------|----------------------------------------------------|
| 31:7  | RESERVED_31_7        | R      | 0h      | Reserved, read as 0, ignored on write.             |
| 6     | ASF_INTEGRITY_ERR    | R/W1TC | 0h      | Integrity error interrupt                          |
| 5     | ASF_PROTOCOL_ERR     | R/W1TC | 0h      | Protocol error interrupt                           |
| 4     | ASF_TRANS_TO_ERR     | R/W1TC | 0h      | Transaction timeouts error interrupt               |
| 3     | ASF_CSR_ERR          | R/W1TC | 0h      | Configuration and status registers error interrupt |
| 2     | ASF_DAP_ERR          | R/W1TC | 0h      | Data and address paths parity error interrupt      |
| 1     | ASF_SRAM_UNCORR_E RR | R/W1TC | 0h      | SRAM uncorrectable error interrupt                 |
| 0     | ASF_SRAM_CORR_ERR    | R/W1TC | 0h      | SRAM correctable error interrupt                   |

## 14.8.6.1.2.93 CSIRX\_ASF\_INT\_MASK Register

## 14.8.6.1.2.93.1 CSIRX\_ASF\_INT\_MASK Register (Offset = 908h) [reset = 7Fh]

The ASF interrupt mask register indicating which interrupt bits in the ASF interrupt status register are masked. All bits are set at reset. Clear the individual bit to enable the corresponding interrupt.

Return to Summary Table

Table 14-19301. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1908h         |

## Figure 14-9543. CSIRX\_ASF\_INT\_MASK Name Register

| 31             | 30                      | 29                      | 28                     | 27                | 26                | 25                         | 24                       |
|----------------|-------------------------|-------------------------|------------------------|-------------------|-------------------|----------------------------|--------------------------|
| RESERVED_31_7  | RESERVED_31_7           | RESERVED_31_7           | RESERVED_31_7          | RESERVED_31_7     | RESERVED_31_7     | RESERVED_31_7              | RESERVED_31_7            |
| R              | R                       | R                       | R                      | R                 | R                 | R                          | R                        |
| 0h             | 0h                      | 0h                      | 0h                     | 0h                | 0h                | 0h                         | 0h                       |
| 23             | 22                      | 21                      | 20                     | 19                | 18                | 17                         | 16                       |
| RESERVED_31_7  | RESERVED_31_7           | RESERVED_31_7           | RESERVED_31_7          | RESERVED_31_7     | RESERVED_31_7     | RESERVED_31_7              | RESERVED_31_7            |
| R              | R                       | R                       | R                      | R                 | R                 | R                          | R                        |
| 0h             | 0h                      | 0h                      | 0h                     | 0h                | 0h                | 0h                         | 0h                       |
| 15             | 14                      | 13                      | 12                     | 11                | 10                | 9                          | 8                        |
| RESERVED_31_7  | RESERVED_31_7           | RESERVED_31_7           | RESERVED_31_7          | RESERVED_31_7     | RESERVED_31_7     | RESERVED_31_7              | RESERVED_31_7            |
| R              | R                       | R                       | R                      | R                 | R                 | R                          | R                        |
| 0h             | 0h                      | 0h                      | 0h                     | 0h                | 0h                | 0h                         | 0h                       |
| 7              | 6                       | 5                       | 4                      | 3                 | 2                 | 1                          | 0                        |
| RESERVED_31 _7 | ASF_INTEGRIT Y_ERR_MASK | ASF_PROTOC OL_ERR_MAS K | ASF_TRANS_T O_ERR_MASK | ASF_CSR_ER R_MASK | ASF_DAP_ERR _MASK | ASF_SRAM_U NCORR_ERR_ MASK | ASF_SRAM_C ORR_ERR_MA SK |
| R              | R/W                     | R/W                     | R/W                    | R/W               | R/W               | R/W                        | R/W                      |
| 0h             | 1h                      | 1h                      | 1h                     | 1h                | 1h                | 1h                         | 1h                       |

## Table 14-19302. CSIRX\_ASF\_INT\_MASK Register Field Descriptions

| Bit   | Field                     | Type   | Reset   | Description                                                      |
|-------|---------------------------|--------|---------|------------------------------------------------------------------|
| 31:7  | RESERVED_31_7             | R      | 0h      | Reserved, read as 0, ignored on write.                           |
| 6     | ASF_INTEGRITY_ERR_M ASK   | R/W    | 1h      | Mask bit for integrity error interrupt                           |
| 5     | ASF_PROTOCOL_ERR_ MASK    | R/W    | 1h      | Mask bit for protocol error interrupt.                           |
| 4     | ASF_TRANS_TO_ERR_M ASK    | R/W    | 1h      | Mask bit for transaction timeouts error interrupt.               |
| 3     | ASF_CSR_ERR_MASK          | R/W    | 1h      | Mask bit for configuration and status registers error interrupt. |
| 2     | ASF_DAP_ERR_MASK          | R/W    | 1h      | Mask bit for data and address paths parity error interrupt.      |
| 1     | ASF_SRAM_UNCORR_E RR_MASK | R/W    | 1h      | Mask bit for SRAM uncorrectable error interrupt.                 |
| 0     | ASF_SRAM_CORR_ERR _MASK   | R/W    | 1h      | Mask bit for SRAM correctable error interrupt.                   |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.94 CSIRX\_ASF\_INT\_TEST Register

## 14.8.6.1.2.94.1 CSIRX\_ASF\_INT\_TEST Register (Offset = 90Ch) [reset = 0h]

The ASF interrupt test register emulate hardware even. Write one to individual bit to trigger single event in (masked and raw) status registers according to mask and will generate interrupt accordingly.

Return to Summary Table

Table 14-19303. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 190Ch         |

## Figure 14-9544. CSIRX\_ASF\_INT\_TEST Name Register

| 31             | 30                      | 29                     | 28                     | 27                | 26                | 25                         | 24                       |
|----------------|-------------------------|------------------------|------------------------|-------------------|-------------------|----------------------------|--------------------------|
| RESERVED_31_7  | RESERVED_31_7           | RESERVED_31_7          | RESERVED_31_7          | RESERVED_31_7     | RESERVED_31_7     | RESERVED_31_7              | RESERVED_31_7            |
| R              | R                       | R                      | R                      | R                 | R                 | R                          | R                        |
| 0h             | 0h                      | 0h                     | 0h                     | 0h                | 0h                | 0h                         | 0h                       |
| 23             | 22                      | 21                     | 20                     | 19                | 18                | 17                         | 16                       |
| RESERVED_31_7  | RESERVED_31_7           | RESERVED_31_7          | RESERVED_31_7          | RESERVED_31_7     | RESERVED_31_7     | RESERVED_31_7              | RESERVED_31_7            |
| R              | R                       | R                      | R                      | R                 | R                 | R                          | R                        |
| 0h             | 0h                      | 0h                     | 0h                     | 0h                | 0h                | 0h                         | 0h                       |
| 15             | 14                      | 13                     | 12                     | 11                | 10                | 9                          | 8                        |
| RESERVED_31_7  | RESERVED_31_7           | RESERVED_31_7          | RESERVED_31_7          | RESERVED_31_7     | RESERVED_31_7     | RESERVED_31_7              | RESERVED_31_7            |
| R              | R                       | R                      | R                      | R                 | R                 | R                          | R                        |
| 0h             | 0h                      | 0h                     | 0h                     | 0h                | 0h                | 0h                         | 0h                       |
| 7              | 6                       | 5                      | 4                      | 3                 | 2                 | 1                          | 0                        |
| RESERVED_31 _7 | ASF_INTEGRIT Y_ERR_TEST | ASF_PROTOC OL_ERR_TEST | ASF_TRANS_T O_ERR_TEST | ASF_CSR_ER R_TEST | ASF_DAP_ERR _TEST | ASF_SRAM_U NCORR_ERR_ TEST | ASF_SRAM_C ORR_ERR_TE ST |
| R              | W                       | W                      | W                      | W                 | W                 | W                          | W                        |
| 0h             | 0h                      | 0h                     | 0h                     | 0h                | 0h                | 0h                         | 0h                       |

## Table 14-19304. CSIRX\_ASF\_INT\_TEST Register Field Descriptions

| Bit   | Field                     | Type   | Reset   | Description                                                      |
|-------|---------------------------|--------|---------|------------------------------------------------------------------|
| 31:7  | RESERVED_31_7             | R      | 0h      | Reserved, read as 0, ignored on write.                           |
| 6     | ASF_INTEGRITY_ERR_T EST   | W      | 0h      | Test bit for integrity error interrupt                           |
| 5     | ASF_PROTOCOL_ERR_ TEST    | W      | 0h      | Test bit for protocol error interrupt.                           |
| 4     | ASF_TRANS_TO_ERR_T EST    | W      | 0h      | Test bit for transaction timeouts error interrupt.               |
| 3     | ASF_CSR_ERR_TEST          | W      | 0h      | Test bit for configuration and status registers error interrupt. |
| 2     | ASF_DAP_ERR_TEST          | W      | 0h      | Test bit for data and address paths parity error interrupt.      |
| 1     | ASF_SRAM_UNCORR_E RR_TEST | W      | 0h      | Test bit for SRAM uncorrectable error interrupt.                 |
| 0     | ASF_SRAM_CORR_ERR _TEST   | W      | 0h      | Test bit for SRAM correctable error interrupt.                   |

## 14.8.6.1.2.95 CSIRX\_ASF\_FATAL\_NONFATAL\_SELECT Register

## 14.8.6.1.2.95.1 CSIRX\_ASF\_FATAL\_NONFATAL\_SELECT Register (Offset = 910h) [reset = 7Fh]

The fatal or non-fatal interrupt register selects whether a fatal (asf\_int\_fatal) or non-fatal (asf\_int\_nonfatal) interrupt is triggered. If the bit of the event will be set to one then fatal interrupt (asf\_int\_fatal) will be triggered. Otherwise the non-fatal interrupt (asf\_int\_nonfatal) will be triggered.

Return to Summary Table

Table 14-19305. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1910h         |

## Figure 14-9545. CSIRX\_ASF\_FATAL\_NONFATAL\_SELECT Name Register

| 31             | 30                 | 29                | 28                | 27            | 26            | 25                   | 24                 |
|----------------|--------------------|-------------------|-------------------|---------------|---------------|----------------------|--------------------|
| RESERVED_31_7  | RESERVED_31_7      | RESERVED_31_7     | RESERVED_31_7     | RESERVED_31_7 | RESERVED_31_7 | RESERVED_31_7        | RESERVED_31_7      |
| R              | R                  | R                 | R                 | R             | R             | R                    | R                  |
| 0h             | 0h                 | 0h                | 0h                | 0h            | 0h            | 0h                   | 0h                 |
| 23             | 22                 | 21                | 20                | 19            | 18            | 17                   | 16                 |
| RESERVED_31_7  | RESERVED_31_7      | RESERVED_31_7     | RESERVED_31_7     | RESERVED_31_7 | RESERVED_31_7 | RESERVED_31_7        | RESERVED_31_7      |
| R              | R                  | R                 | R                 | R             | R             | R                    | R                  |
| 0h             | 0h                 | 0h                | 0h                | 0h            | 0h            | 0h                   | 0h                 |
| 15             | 14                 | 13                | 12                | 11            | 10            | 9                    | 8                  |
| RESERVED_31_7  | RESERVED_31_7      | RESERVED_31_7     | RESERVED_31_7     | RESERVED_31_7 | RESERVED_31_7 | RESERVED_31_7        | RESERVED_31_7      |
| R              | R                  | R                 | R                 | R             | R             | R                    | R                  |
| 0h             | 0h                 | 0h                | 0h                | 0h            | 0h            | 0h                   | 0h                 |
| 7              | 6                  | 5                 | 4                 | 3             | 2             | 1                    | 0                  |
| RESERVED_31 _7 | ASF_INTEGRIT Y_ERR | ASF_PROTOC OL_ERR | ASF_TRANS_T O_ERR | ASF_CSR_ER R  | ASF_DAP_ERR   | ASF_SRAM_U NCORR_ERR | ASF_SRAM_C ORR_ERR |
| R              | R/W                | R/W               | R/W               | R/W           | R/W           | R/W                  | R/W                |
| 0h             | 1h                 | 1h                | 1h                | 1h            | 1h            | 1h                   | 1h                 |

## Table 14-19306. CSIRX\_ASF\_FATAL\_NONFATAL\_SELECT Register Field Descriptions

| Bit   | Field                | Type   | Reset   | Description                                                         |
|-------|----------------------|--------|---------|---------------------------------------------------------------------|
| 31:7  | RESERVED_31_7        | R      | 0h      | Reserved, read as 0, ignored on write.                              |
| 6     | ASF_INTEGRITY_ERR    | R/W    | 1h      | Enable integrity error interrupt as fatal                           |
| 5     | ASF_PROTOCOL_ERR     | R/W    | 1h      | Enable protocol error interrupt as fatal.                           |
| 4     | ASF_TRANS_TO_ERR     | R/W    | 1h      | Enable transaction timeouts error interrupt as fatal.               |
| 3     | ASF_CSR_ERR          | R/W    | 1h      | Enable configuration and status registers error interrupt as fatal. |
| 2     | ASF_DAP_ERR          | R/W    | 1h      | Enable data and address paths parity error interrupt as fatal.      |
| 1     | ASF_SRAM_UNCORR_E RR | R/W    | 1h      | Enable SRAM uncorrectable error interrupt as fatal.                 |
| 0     | ASF_SRAM_CORR_ERR    | R/W    | 1h      | Enable SRAM correctable error interrupt as fatal.                   |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.96 CSIRX\_ASF\_SRAM\_CORR\_FAULT\_STATUS Register

## 14.8.6.1.2.96.1 CSIRX\_ASF\_SRAM\_CORR\_FAULT\_STATUS Register (Offset = 920h) [reset = 0h]

Status register for SRAM correctable fault. These fields are updated whenever asf\_sram\_corr\_fault input is active.

Return to Summary Table

Table 14-19307. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1920h         |

## Figure 14-9546. CSIRX\_ASF\_SRAM\_CORR\_FAULT\_STATUS Name Register

| 31                       | 30                       | 29                       | 28                       | 27                       | 26                       | 25                       | 24                       |
|--------------------------|--------------------------|--------------------------|--------------------------|--------------------------|--------------------------|--------------------------|--------------------------|
| ASF_SRAM_CORR_FAULT_INST | ASF_SRAM_CORR_FAULT_INST | ASF_SRAM_CORR_FAULT_INST | ASF_SRAM_CORR_FAULT_INST | ASF_SRAM_CORR_FAULT_INST | ASF_SRAM_CORR_FAULT_INST | ASF_SRAM_CORR_FAULT_INST | ASF_SRAM_CORR_FAULT_INST |
| R                        | R                        | R                        | R                        | R                        | R                        | R                        | R                        |
| 0h                       | 0h                       | 0h                       | 0h                       | 0h                       | 0h                       | 0h                       | 0h                       |
| 23                       | 22                       | 21                       | 20                       | 19                       | 18                       | 17                       | 16                       |
| ASF_SRAM_CORR_FAULT_ADDR | ASF_SRAM_CORR_FAULT_ADDR | ASF_SRAM_CORR_FAULT_ADDR | ASF_SRAM_CORR_FAULT_ADDR | ASF_SRAM_CORR_FAULT_ADDR | ASF_SRAM_CORR_FAULT_ADDR | ASF_SRAM_CORR_FAULT_ADDR | ASF_SRAM_CORR_FAULT_ADDR |
| R                        | R                        | R                        | R                        | R                        | R                        | R                        | R                        |
| 0h                       | 0h                       | 0h                       | 0h                       | 0h                       | 0h                       | 0h                       | 0h                       |
| 15                       | 14                       | 13                       | 12                       | 11                       | 10                       | 9                        | 8                        |
| ASF_SRAM_CORR_FAULT_ADDR | ASF_SRAM_CORR_FAULT_ADDR | ASF_SRAM_CORR_FAULT_ADDR | ASF_SRAM_CORR_FAULT_ADDR | ASF_SRAM_CORR_FAULT_ADDR | ASF_SRAM_CORR_FAULT_ADDR | ASF_SRAM_CORR_FAULT_ADDR | ASF_SRAM_CORR_FAULT_ADDR |
| R                        | R                        | R                        | R                        | R                        | R                        | R                        | R                        |
| 0h                       | 0h                       | 0h                       | 0h                       | 0h                       | 0h                       | 0h                       | 0h                       |
| 7                        | 6                        | 5                        | 4                        | 3                        | 2                        | 1                        | 0                        |
| ASF_SRAM_CORR_FAULT_ADDR | ASF_SRAM_CORR_FAULT_ADDR | ASF_SRAM_CORR_FAULT_ADDR | ASF_SRAM_CORR_FAULT_ADDR | ASF_SRAM_CORR_FAULT_ADDR | ASF_SRAM_CORR_FAULT_ADDR | ASF_SRAM_CORR_FAULT_ADDR | ASF_SRAM_CORR_FAULT_ADDR |
| R                        | R                        | R                        | R                        | R                        | R                        | R                        | R                        |
| 0h                       | 0h                       | 0h                       | 0h                       | 0h                       | 0h                       | 0h                       | 0h                       |

## Table 14-19308. CSIRX\_ASF\_SRAM\_CORR\_FAULT\_STATUS Register Field Descriptions

| Bit   | Field                     | Type   | Reset   | Description                              |
|-------|---------------------------|--------|---------|------------------------------------------|
| 31:24 | ASF_SRAM_CORR_FAU LT_INST | R      | 0h      | Last SRAM instance that generated fault. |
| 23:0  | ASF_SRAM_CORR_FAU LT_ADDR | R      | 0h      | Last SRAM address that generated fault.  |

## 14.8.6.1.2.97 CSIRX\_ASF\_SRAM\_UNCORR\_FAULT\_STATUS Register

## 14.8.6.1.2.97.1 CSIRX\_ASF\_SRAM\_UNCORR\_FAULT\_STATUS Register (Offset = 924h) [reset = 0h]

Status register for SRAM uncorrectable fault. These fields are updated whenever asf\_sram\_uncorr\_fault input is active.

Return to Summary Table

Table 14-19309. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1924h         |

## Figure 14-9547. CSIRX\_ASF\_SRAM\_UNCORR\_FAULT\_STATUS Name Register

| 31                         | 30                         | 29                         | 28                         | 27                         | 26                         | 25                         | 24                         |
|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|----------------------------|
| ASF_SRAM_UNCORR_FAULT_INST | ASF_SRAM_UNCORR_FAULT_INST | ASF_SRAM_UNCORR_FAULT_INST | ASF_SRAM_UNCORR_FAULT_INST | ASF_SRAM_UNCORR_FAULT_INST | ASF_SRAM_UNCORR_FAULT_INST | ASF_SRAM_UNCORR_FAULT_INST | ASF_SRAM_UNCORR_FAULT_INST |
| R                          | R                          | R                          | R                          | R                          | R                          | R                          | R                          |
| 0h                         | 0h                         | 0h                         | 0h                         | 0h                         | 0h                         | 0h                         | 0h                         |
| 23                         | 22                         | 21                         | 20                         | 19                         | 18                         | 17                         | 16                         |
| ASF_SRAM_UNCORR_FAULT_ADDR | ASF_SRAM_UNCORR_FAULT_ADDR | ASF_SRAM_UNCORR_FAULT_ADDR | ASF_SRAM_UNCORR_FAULT_ADDR | ASF_SRAM_UNCORR_FAULT_ADDR | ASF_SRAM_UNCORR_FAULT_ADDR | ASF_SRAM_UNCORR_FAULT_ADDR | ASF_SRAM_UNCORR_FAULT_ADDR |
| R                          | R                          | R                          | R                          | R                          | R                          | R                          | R                          |
| 0h                         | 0h                         | 0h                         | 0h                         | 0h                         | 0h                         | 0h                         | 0h                         |
| 15                         | 14                         | 13                         | 12                         | 11                         | 10                         | 9                          | 8                          |
| ASF_SRAM_UNCORR_FAULT_ADDR | ASF_SRAM_UNCORR_FAULT_ADDR | ASF_SRAM_UNCORR_FAULT_ADDR | ASF_SRAM_UNCORR_FAULT_ADDR | ASF_SRAM_UNCORR_FAULT_ADDR | ASF_SRAM_UNCORR_FAULT_ADDR | ASF_SRAM_UNCORR_FAULT_ADDR | ASF_SRAM_UNCORR_FAULT_ADDR |
| R                          | R                          | R                          | R                          | R                          | R                          | R                          | R                          |
| 0h                         | 0h                         | 0h                         | 0h                         | 0h                         | 0h                         | 0h                         | 0h                         |
| 7                          | 6                          | 5                          | 4                          | 3                          | 2                          | 1                          | 0                          |
| ASF_SRAM_UNCORR_FAULT_ADDR | ASF_SRAM_UNCORR_FAULT_ADDR | ASF_SRAM_UNCORR_FAULT_ADDR | ASF_SRAM_UNCORR_FAULT_ADDR | ASF_SRAM_UNCORR_FAULT_ADDR | ASF_SRAM_UNCORR_FAULT_ADDR | ASF_SRAM_UNCORR_FAULT_ADDR | ASF_SRAM_UNCORR_FAULT_ADDR |
| R                          | R                          | R                          | R                          | R                          | R                          | R                          | R                          |
| 0h                         | 0h                         | 0h                         | 0h                         | 0h                         | 0h                         | 0h                         | 0h                         |

## Table 14-19310. CSIRX\_ASF\_SRAM\_UNCORR\_FAULT\_STATUS Register Field Descriptions

| Bit   | Field                       | Type   | Reset   | Description                              |
|-------|-----------------------------|--------|---------|------------------------------------------|
| 31:24 | ASF_SRAM_UNCORR_F AULT_INST | R      | 0h      | Last SRAM instance that generated fault. |
| 23:0  | ASF_SRAM_UNCORR_F AULT_ADDR | R      | 0h      | Last SRAM address that generated fault.  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.6.1.2.98 CSIRX\_ASF\_SRAM\_FAULT\_STATS Register

## 14.8.6.1.2.98.1 CSIRX\_ASF\_SRAM\_FAULT\_STATS Register (Offset = 928h) [reset = 0h]

Statistics register for SRAM faults. Note that this register clears when software writes to any field.

Return to Summary Table

## Table 14-19311. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1928h         |

## Figure 14-9548. CSIRX\_ASF\_SRAM\_FAULT\_STATS Name Register

| 31                        | 30                        | 29                        | 28                        | 27                        | 26                        | 25                        | 24                        |
|---------------------------|---------------------------|---------------------------|---------------------------|---------------------------|---------------------------|---------------------------|---------------------------|
| RESERVED_31_16            | RESERVED_31_16            | RESERVED_31_16            | RESERVED_31_16            | RESERVED_31_16            | RESERVED_31_16            | RESERVED_31_16            | RESERVED_31_16            |
| R                         | R                         | R                         | R                         | R                         | R                         | R                         | R                         |
| 0h                        | 0h                        | 0h                        | 0h                        | 0h                        | 0h                        | 0h                        | 0h                        |
| 23                        | 22                        | 21                        | 20                        | 19                        | 18                        | 17                        | 16                        |
| RESERVED_31_16            | RESERVED_31_16            | RESERVED_31_16            | RESERVED_31_16            | RESERVED_31_16            | RESERVED_31_16            | RESERVED_31_16            | RESERVED_31_16            |
| R                         | R                         | R                         | R                         | R                         | R                         | R                         | R                         |
| 0h                        | 0h                        | 0h                        | 0h                        | 0h                        | 0h                        | 0h                        | 0h                        |
| 15                        | 14                        | 13                        | 12                        | 11                        | 10                        | 9                         | 8                         |
| ASF_SRAM_FAULT_CORR_STATS | ASF_SRAM_FAULT_CORR_STATS | ASF_SRAM_FAULT_CORR_STATS | ASF_SRAM_FAULT_CORR_STATS | ASF_SRAM_FAULT_CORR_STATS | ASF_SRAM_FAULT_CORR_STATS | ASF_SRAM_FAULT_CORR_STATS | ASF_SRAM_FAULT_CORR_STATS |
| R/W1TC                    | R/W1TC                    | R/W1TC                    | R/W1TC                    | R/W1TC                    | R/W1TC                    | R/W1TC                    | R/W1TC                    |
| 0h                        | 0h                        | 0h                        | 0h                        | 0h                        | 0h                        | 0h                        | 0h                        |
| 7                         | 6                         | 5                         | 4                         | 3                         | 2                         | 1                         | 0                         |
| ASF_SRAM_FAULT_CORR_STATS | ASF_SRAM_FAULT_CORR_STATS | ASF_SRAM_FAULT_CORR_STATS | ASF_SRAM_FAULT_CORR_STATS | ASF_SRAM_FAULT_CORR_STATS | ASF_SRAM_FAULT_CORR_STATS | ASF_SRAM_FAULT_CORR_STATS | ASF_SRAM_FAULT_CORR_STATS |
| R/W1TC                    | R/W1TC                    | R/W1TC                    | R/W1TC                    | R/W1TC                    | R/W1TC                    | R/W1TC                    | R/W1TC                    |
| 0h                        | 0h                        | 0h                        | 0h                        | 0h                        | 0h                        | 0h                        | 0h                        |

## Table 14-19312. CSIRX\_ASF\_SRAM\_FAULT\_STATS Register Field Descriptions

| Bit   | Field                      | Type   | Reset   | Description                                                                                |
|-------|----------------------------|--------|---------|--------------------------------------------------------------------------------------------|
| 31:16 | RESERVED_31_16             | R      | 0h      | Reserved, read as 0, ignored on write.                                                     |
| 15:0  | ASF_SRAM_FAULT_COR R_STATS | R/W1TC | 0h      | Count of number of correctable errors if implemented. Count value will saturate at 0xffff. |

## 14.8.6.1.2.99 CSIRX\_ASF\_TRANS\_TO\_CTRL Register

## 14.8.6.1.2.99.1 CSIRX\_ASF\_TRANS\_TO\_CTRL Register (Offset = 930h) [reset = 0h]

Control register to configure the ASF transaction timeout monitors.

Return to Summary Table

## Table 14-19313. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1930h         |

## Figure 14-9549. CSIRX\_ASF\_TRANS\_TO\_CTRL Name Register

| 31                | 30                | 29                | 28                | 27                | 26                | 25                | 24                |
|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|
| ASF_TRANS_T O_EN  | RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED          |
| R/W               | NONE              | NONE              | NONE              | NONE              | NONE              | NONE              | NONE              |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 23                | 22                | 21                | 20                | 19                | 18                | 17                | 16                |
| RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED          | RESERVED          |
| NONE              | NONE              | NONE              | NONE              | NONE              | NONE              | NONE              | NONE              |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 15                | 14                | 13                | 12                | 11                | 10                | 9                 | 8                 |
| ASF_TRANS_TO_CTRL | ASF_TRANS_TO_CTRL | ASF_TRANS_TO_CTRL | ASF_TRANS_TO_CTRL | ASF_TRANS_TO_CTRL | ASF_TRANS_TO_CTRL | ASF_TRANS_TO_CTRL | ASF_TRANS_TO_CTRL |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |
| 7                 | 6                 | 5                 | 4                 | 3                 | 2                 | 1                 | 0                 |
| ASF_TRANS_TO_CTRL | ASF_TRANS_TO_CTRL | ASF_TRANS_TO_CTRL | ASF_TRANS_TO_CTRL | ASF_TRANS_TO_CTRL | ASF_TRANS_TO_CTRL | ASF_TRANS_TO_CTRL | ASF_TRANS_TO_CTRL |
| R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               | R/W               |
| 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                | 0h                |

## Table 14-19314. CSIRX\_ASF\_TRANS\_TO\_CTRL Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                         |
|-------|-------------------|--------|---------|-----------------------------------------------------|
| 31    | ASF_TRANS_TO_EN   | R/W    | 0h      | Enable transaction timeout monitoring.              |
| 30:16 | RESERVED          | NONE   | 0h      | Reserved                                            |
| 15:0  | ASF_TRANS_TO_CTRL | R/W    | 0h      | Timer value to use for transaction timeout monitor. |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.100 CSIRX\_ASF\_TRANS\_TO\_FAULT\_MASK Register

## 14.8.6.1.2.100.1 CSIRX\_ASF\_TRANS\_TO\_FAULT\_MASK Register (Offset = 934h) [reset = 1h]

Control register to mask out ASF transaction timeout faults from triggering interrupts. On reset, all bits are set to mask out all sources. Clear the corresponding bit to enable the interrupt source. The width of this field is parameterisable and the bit definitions are implementation specific.

Return to Summary Table

Table 14-19315. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1934h         |

## Figure 14-9550. CSIRX\_ASF\_TRANS\_TO\_FAULT\_MASK Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | ASF_TRANS_T O_FAULT_0_M ASK |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W                         |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 1h                          |

## Table 14-19316. CSIRX\_ASF\_TRANS\_TO\_FAULT\_MASK Register Field Descriptions

| Bit   | Field                      | Type   | Reset   | Description                                                  |
|-------|----------------------------|--------|---------|--------------------------------------------------------------|
| 31:1  | RESERVED                   | NONE   | 0h      | Reserved                                                     |
| 0     | ASF_TRANS_TO_FAULT _0_MASK | R/W    | 1h      | Mask register for each ASF transaction timeout fault source. |

## 14.8.6.1.2.101 CSIRX\_ASF\_TRANS\_TO\_FAULT\_STATUS Register

## 14.8.6.1.2.101.1 CSIRX\_ASF\_TRANS\_TO\_FAULT\_STATUS Register (Offset = 938h) [reset = 0h]

Status register for transaction timeouts fault. If a fault occurs the revelant status bit will be set to 1. Each bit can be cleared by software writing 1 to each bit.

Return to Summary Table

Table 14-19317. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1938h         |

## Figure 14-9551. CSIRX\_ASF\_TRANS\_TO\_FAULT\_STATUS Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25       | 24                            |
|----------|----------|----------|----------|----------|----------|----------|-------------------------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                      |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                          |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                            |
| 23       | 22       | 21       | 20       | 19       | 18       | 17       | 16                            |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                      |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                          |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                            |
| 15       | 14       | 13       | 12       | 11       | 10       | 9        | 8                             |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED                      |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE                          |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                            |
| 7        | 6        | 5        | 4        | 3        | 2        | 1        | 0                             |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | ASF_TRANS_T O_FAULT_0_S TATUS |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TC                        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h                            |

## Table 14-19318. CSIRX\_ASF\_TRANS\_TO\_FAULT\_STATUS Register Field Descriptions

| Bit   | Field                        | Type   | Reset   | Description                                  |
|-------|------------------------------|--------|---------|----------------------------------------------|
| 31:1  | RESERVED                     | NONE   | 0h      | Reserved                                     |
| 0     | ASF_TRANS_TO_FAULT _0_STATUS | R/W1TC | 0h      | Status bits for transaction timeouts faults. |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.102 CSIRX\_ASF\_PROTOCOL\_FAULT\_MASK Register

## 14.8.6.1.2.102.1 CSIRX\_ASF\_PROTOCOL\_FAULT\_MASK Register (Offset = 940h) [reset = 3FFFh]

Control register to mask out ASF Protocol faults from triggering interrupts. On reset, all bits are set to mask out all sources. Clear the corresponding bit to enable the interrupt source. The width of this field is parameterisable and the bit definitions are implementation specific.

Return to Summary Table

Table 14-19319. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1940h         |

## Figure 14-9552. CSIRX\_ASF\_PROTOCOL\_FAULT\_MASK Name Register

| 31                          | 30                          | 29                           | 28                           | 27                           | 26                           | 25                          | 24                          |
|-----------------------------|-----------------------------|------------------------------|------------------------------|------------------------------|------------------------------|-----------------------------|-----------------------------|
| RESERVED                    | RESERVED                    | RESERVED                     | RESERVED                     | RESERVED                     | RESERVED                     | RESERVED                    | RESERVED                    |
| NONE                        | NONE                        | NONE                         | NONE                         | NONE                         | NONE                         | NONE                        | NONE                        |
| 0h                          | 0h                          | 0h                           | 0h                           | 0h                           | 0h                           | 0h                          | 0h                          |
| 23                          | 22                          | 21                           | 20                           | 19                           | 18                           | 17                          | 16                          |
| RESERVED                    | RESERVED                    | RESERVED                     | RESERVED                     | RESERVED                     | RESERVED                     | RESERVED                    | RESERVED                    |
| NONE                        | NONE                        | NONE                         | NONE                         | NONE                         | NONE                         | NONE                        | NONE                        |
| 0h                          | 0h                          | 0h                           | 0h                           | 0h                           | 0h                           | 0h                          | 0h                          |
| 15                          | 14                          | 13                           | 12                           | 11                           | 10                           | 9                           | 8                           |
| RESERVED                    | RESERVED                    | ASF_PROTOC OL_FAULT_13_ MASK | ASF_PROTOC OL_FAULT_12_ MASK | ASF_PROTOC OL_FAULT_11_ MASK | ASF_PROTOC OL_FAULT_10_ MASK | ASF_PROTOC OL_FAULT_9_ MASK | ASF_PROTOC OL_FAULT_8_ MASK |
| NONE                        | NONE                        | R/W                          | R/W                          | R/W                          | R/W                          | R/W                         | R/W                         |
| 0h                          | 0h                          | 1h                           | 1h                           | 1h                           | 1h                           | 1h                          | 1h                          |
| 7                           | 6                           | 5                            | 4                            | 3                            | 2                            | 1                           | 0                           |
| ASF_PROTOC OL_FAULT_7_ MASK | ASF_PROTOC OL_FAULT_6_ MASK | ASF_PROTOC OL_FAULT_5_ MASK  | ASF_PROTOC OL_FAULT_4_ MASK  | ASF_PROTOC OL_FAULT_3_ MASK  | ASF_PROTOC OL_FAULT_2_ MASK  | ASF_PROTOC OL_FAULT_1_ MASK | ASF_PROTOC OL_FAULT_0_ MASK |
| R/W                         | R/W                         | R/W                          | R/W                          | R/W                          | R/W                          | R/W                         | R/W                         |
| 1h                          | 1h                          | 1h                           | 1h                           | 1h                           | 1h                           | 1h                          | 1h                          |

## Table 14-19320. CSIRX\_ASF\_PROTOCOL\_FAULT\_MASK Register Field Descriptions

| Bit   | Field                       | Type   | Reset   | Description                                       |
|-------|-----------------------------|--------|---------|---------------------------------------------------|
| 31:14 | RESERVED                    | NONE   | 0h      | Reserved                                          |
| 13    | ASF_PROTOCOL_FAULT _13_MASK | R/W    | 1h      | Mask register for each ASF protocol fault source. |
| 12    | ASF_PROTOCOL_FAULT _12_MASK | R/W    | 1h      | Mask register for each ASF protocol fault source. |
| 11    | ASF_PROTOCOL_FAULT _11_MASK | R/W    | 1h      | Mask register for each ASF protocol fault source. |
| 10    | ASF_PROTOCOL_FAULT _10_MASK | R/W    | 1h      | Mask register for each ASF protocol fault source. |
| 9     | ASF_PROTOCOL_FAULT _9_MASK  | R/W    | 1h      | Mask register for each ASF protocol fault source. |
| 8     | ASF_PROTOCOL_FAULT _8_MASK  | R/W    | 1h      | Mask register for each ASF protocol fault source. |
| 7     | ASF_PROTOCOL_FAULT _7_MASK  | R/W    | 1h      | Mask register for each ASF protocol fault source. |

<!-- image -->

## Table 14-19320. CSIRX\_ASF\_PROTOCOL\_FAULT\_MASK Register Field Descriptions (continued)

|   Bit | Field                      | Type   | Reset   | Description                                       |
|-------|----------------------------|--------|---------|---------------------------------------------------|
|     6 | ASF_PROTOCOL_FAULT _6_MASK | R/W    | 1h      | Mask register for each ASF protocol fault source. |
|     5 | ASF_PROTOCOL_FAULT _5_MASK | R/W    | 1h      | Mask register for each ASF protocol fault source. |
|     4 | ASF_PROTOCOL_FAULT _4_MASK | R/W    | 1h      | Mask register for each ASF protocol fault source. |
|     3 | ASF_PROTOCOL_FAULT _3_MASK | R/W    | 1h      | Mask register for each ASF protocol fault source. |
|     2 | ASF_PROTOCOL_FAULT _2_MASK | R/W    | 1h      | Mask register for each ASF protocol fault source. |
|     1 | ASF_PROTOCOL_FAULT _1_MASK | R/W    | 1h      | Mask register for each ASF protocol fault source. |
|     0 | ASF_PROTOCOL_FAULT _0_MASK | R/W    | 1h      | Mask register for each ASF protocol fault source. |

<!-- image -->

## 14.8.6.1.2.103 CSIRX\_ASF\_PROTOCOL\_FAULT\_STATUS Register

## 14.8.6.1.2.103.1 CSIRX\_ASF\_PROTOCOL\_FAULT\_STATUS Register (Offset = 944h) [reset = 0h]

Status register for protocol faults. If a fault occurs the revelant status bit will be set to 1. Each bit can be cleared by software writing 1 to each bit

Return to Summary Table

Table 14-19321. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1944h         |

## Figure 14-9553. CSIRX\_ASF\_PROTOCOL\_FAULT\_STATUS Name Register

| 31                            | 30                            | 29                             | 28                             | 27                             | 26                             | 25                            | 24                            |
|-------------------------------|-------------------------------|--------------------------------|--------------------------------|--------------------------------|--------------------------------|-------------------------------|-------------------------------|
| RESERVED                      | RESERVED                      | RESERVED                       | RESERVED                       | RESERVED                       | RESERVED                       | RESERVED                      | RESERVED                      |
| NONE                          | NONE                          | NONE                           | NONE                           | NONE                           | NONE                           | NONE                          | NONE                          |
| 0h                            | 0h                            | 0h                             | 0h                             | 0h                             | 0h                             | 0h                            | 0h                            |
| 23                            | 22                            | 21                             | 20                             | 19                             | 18                             | 17                            | 16                            |
| RESERVED                      | RESERVED                      | RESERVED                       | RESERVED                       | RESERVED                       | RESERVED                       | RESERVED                      | RESERVED                      |
| NONE                          | NONE                          | NONE                           | NONE                           | NONE                           | NONE                           | NONE                          | NONE                          |
| 0h                            | 0h                            | 0h                             | 0h                             | 0h                             | 0h                             | 0h                            | 0h                            |
| 15                            | 14                            | 13                             | 12                             | 11                             | 10                             | 9                             | 8                             |
| RESERVED                      | RESERVED                      | ASF_PROTOC OL_FAULT_13_ STATUS | ASF_PROTOC OL_FAULT_12_ STATUS | ASF_PROTOC OL_FAULT_11_ STATUS | ASF_PROTOC OL_FAULT_10_ STATUS | ASF_PROTOC OL_FAULT_9_ STATUS | ASF_PROTOC OL_FAULT_8_ STATUS |
| NONE                          | NONE                          | R/W1TC                         | R/W1TC                         | R/W1TC                         | R/W1TC                         | R/W1TC                        | R/W1TC                        |
| 0h                            | 0h                            | 0h                             | 0h                             | 0h                             | 0h                             | 0h                            | 0h                            |
| 7                             | 6                             | 5                              | 4                              | 3                              | 2                              | 1                             | 0                             |
| ASF_PROTOC OL_FAULT_7_ STATUS | ASF_PROTOC OL_FAULT_6_ STATUS | ASF_PROTOC OL_FAULT_5_ STATUS  | ASF_PROTOC OL_FAULT_4_ STATUS  | ASF_PROTOC OL_FAULT_3_ STATUS  | ASF_PROTOC OL_FAULT_2_ STATUS  | ASF_PROTOC OL_FAULT_1_ STATUS | ASF_PROTOC OL_FAULT_0_ STATUS |
| R/W1TC                        | R/W1TC                        | R/W1TC                         | R/W1TC                         | R/W1TC                         | R/W1TC                         | R/W1TC                        | R/W1TC                        |
| 0h                            | 0h                            | 0h                             | 0h                             | 0h                             | 0h                             | 0h                            | 0h                            |

## Table 14-19322. CSIRX\_ASF\_PROTOCOL\_FAULT\_STATUS Register Field Descriptions

| Bit   | Field                         | Type   | Reset   | Description                      |
|-------|-------------------------------|--------|---------|----------------------------------|
| 31:14 | RESERVED                      | NONE   | 0h      | Reserved                         |
| 13    | ASF_PROTOCOL_FAULT _13_STATUS | R/W1TC | 0h      | Status bits for protocol faults. |
| 12    | ASF_PROTOCOL_FAULT _12_STATUS | R/W1TC | 0h      | Status bits for protocol faults. |
| 11    | ASF_PROTOCOL_FAULT _11_STATUS | R/W1TC | 0h      | Status bits for protocol faults. |
| 10    | ASF_PROTOCOL_FAULT _10_STATUS | R/W1TC | 0h      | Status bits for protocol faults. |
| 9     | ASF_PROTOCOL_FAULT _9_STATUS  | R/W1TC | 0h      | Status bits for protocol faults. |
| 8     | ASF_PROTOCOL_FAULT _8_STATUS  | R/W1TC | 0h      | Status bits for protocol faults. |
| 7     | ASF_PROTOCOL_FAULT _7_STATUS  | R/W1TC | 0h      | Status bits for protocol faults. |
| 6     | ASF_PROTOCOL_FAULT _6_STATUS  | R/W1TC | 0h      | Status bits for protocol faults. |

<!-- image -->

## Table 14-19322. CSIRX\_ASF\_PROTOCOL\_FAULT\_STATUS Register Field Descriptions (continued)

|   Bit | Field                        | Type   | Reset   | Description                      |
|-------|------------------------------|--------|---------|----------------------------------|
|     5 | ASF_PROTOCOL_FAULT _5_STATUS | R/W1TC | 0h      | Status bits for protocol faults. |
|     4 | ASF_PROTOCOL_FAULT _4_STATUS | R/W1TC | 0h      | Status bits for protocol faults. |
|     3 | ASF_PROTOCOL_FAULT _3_STATUS | R/W1TC | 0h      | Status bits for protocol faults. |
|     2 | ASF_PROTOCOL_FAULT _2_STATUS | R/W1TC | 0h      | Status bits for protocol faults. |
|     1 | ASF_PROTOCOL_FAULT _1_STATUS | R/W1TC | 0h      | Status bits for protocol faults. |
|     0 | ASF_PROTOCOL_FAULT _0_STATUS | R/W1TC | 0h      | Status bits for protocol faults. |

<!-- image -->

## 14.8.6.1.2.104 CSIRX\_ID\_PROD\_VER Register

## 14.8.6.1.2.104.1 CSIRX\_ID\_PROD\_VER Register (Offset = FFCh) [reset = 50220200h]

This register is hard-coded in order to allow software to identify the product and its release version. The product ID will be fixed for all versions, while the version will be updated as new releases for the CSI2RX product are made.

## Return to Summary Table

Table 14-19323. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 1FFCh         |

## Figure 14-9554. CSIRX\_ID\_PROD\_VER Name Register

| 31         | 30         | 29         | 28         | 27         | 26         | 25         | 24         |
|------------|------------|------------|------------|------------|------------|------------|------------|
| PRODUCT_ID | PRODUCT_ID | PRODUCT_ID | PRODUCT_ID | PRODUCT_ID | PRODUCT_ID | PRODUCT_ID | PRODUCT_ID |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 5022h      | 5022h      | 5022h      | 5022h      | 5022h      | 5022h      | 5022h      | 5022h      |
| 23         | 22         | 21         | 20         | 19         | 18         | 17         | 16         |
| PRODUCT_ID | PRODUCT_ID | PRODUCT_ID | PRODUCT_ID | PRODUCT_ID | PRODUCT_ID | PRODUCT_ID | PRODUCT_ID |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 5022h      | 5022h      | 5022h      | 5022h      | 5022h      | 5022h      | 5022h      | 5022h      |
| 15         | 14         | 13         | 12         | 11         | 10         | 9          | 8          |
| VERSION_ID | VERSION_ID | VERSION_ID | VERSION_ID | VERSION_ID | VERSION_ID | VERSION_ID | VERSION_ID |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 200h       | 200h       | 200h       | 200h       | 200h       | 200h       | 200h       | 200h       |
| 7          | 6          | 5          | 4          | 3          | 2          | 1          | 0          |
| VERSION_ID | VERSION_ID | VERSION_ID | VERSION_ID | VERSION_ID | VERSION_ID | VERSION_ID | VERSION_ID |
| R          | R          | R          | R          | R          | R          | R          | R          |
| 200h       | 200h       | 200h       | 200h       | 200h       | 200h       | 200h       | 200h       |

## Table 14-19324. CSIRX\_ID\_PROD\_VER Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                     |
|-------|------------|--------|---------|-------------------------------------------------|
| 31:16 | PRODUCT_ID | R      | 5022h   | Product Identification Number [IP5022/IP5022A]. |
| 15:0  | VERSION_ID | R      | 200h    | Product Version Number [R200].                  |

## 14.8.6.1.2.105 CSI\_RX\_IF\_CSIRX\_ID Register

## 14.8.6.1.2.105.1 CSI\_RX\_IF\_CSIRX\_ID Register (Offset = 0h) [reset = 64700101h]

nothing

Return to Summary Table

## Table 14-19325. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 2000h         |

## Figure 14-9555. CSI\_RX\_IF\_CSIRX\_ID Name Register

| 31     | 30     | 29     | 28     | 27     | 26     | 25     | 24     |
|--------|--------|--------|--------|--------|--------|--------|--------|
| SCHEME | SCHEME | BU     | BU     | FUNC   | FUNC   | FUNC   | FUNC   |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 1h     | 1h     | 2h     | 2h     | 470h   | 470h   | 470h   | 470h   |
| 23     | 22     | 21     | 20     | 19     | 18     | 17     | 16     |
| FUNC   | FUNC   | FUNC   | FUNC   | FUNC   | FUNC   | FUNC   | FUNC   |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 470h   | 470h   | 470h   | 470h   | 470h   | 470h   | 470h   | 470h   |
| 15     | 14     | 13     | 12     | 11     | 10     | 9      | 8      |
| RTLVER | RTLVER | RTLVER | RTLVER | RTLVER | MAJREV | MAJREV | MAJREV |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 0h     | 0h     | 0h     | 1h     | 1h     | 1h     |
| 7      | 6      | 5      | 4      | 3      | 2      | 1      | 0      |
| CUSTOM | CUSTOM | MINREV | MINREV | MINREV | MINREV | MINREV | MINREV |
| R      | R      | R      | R      | R      | R      | R      | R      |
| 0h     | 0h     | 1h     | 1h     | 1h     | 1h     | 1h     | 1h     |

## Table 14-19326. CSI\_RX\_IF\_CSIRX\_ID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                     |
|-------|---------|--------|---------|-------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | scheme Reset Source: main_mod_g_srst_n          |
| 29:28 | BU      | R      | 2h      | bu Reset Source: main_mod_g_srst_n              |
| 27:16 | FUNC    | R      | 470h    | function Reset Source: main_mod_g_srst_n        |
| 15:11 | RTLVER  | R      | 0h      | rtl version Reset Source: main_mod_g_srst_n     |
| 10:8  | MAJREV  | R      | 1h      | major revision Reset Source: main_mod_g_srst_n  |
| 7:6   | CUSTOM  | R      | 0h      | custom revision Reset Source: main_mod_g_srst_n |
| 5:0   | MINREV  | R      | 1h      | min revision Reset Source: main_mod_g_srst_n    |

<!-- image -->

<!-- image -->

## 14.8.6.1.2.106 CSI\_RX\_IF\_VP0 Register

## 14.8.6.1.2.106.1 CSI\_RX\_IF\_VP0 Register (Offset = 8h) [reset = 0h]

Video Port 0 configuration

Return to Summary Table

## Table 14-19327. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 2008h         |

## Figure 14-9556. CSI\_RX\_IF\_VP0 Name Register

| 31       | 30       | 29       | 28     | 27     | 26     | 25     | 24     |
|----------|----------|----------|--------|--------|--------|--------|--------|
| EN_CFG   | RESERVED |          |        |        | IH_CFG |        |        |
| R/W      | NONE     |          |        |        | R/W    |        |        |
| 0h       | 0h       |          |        |        | 0h     |        |        |
| 23       | 22       | 21       | 20     | 19     | 18     | 17     | 16     |
| IH_CFG   | IH_CFG   | IH_CFG   | IH_CFG | IH_CFG | IH_CFG | IH_CFG | IH_CFG |
| R/W      | R/W      | R/W      | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h       | 0h       | 0h       | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15       | 14       | 13       | 12     | 11     | 10     | 9      | 8      |
| RESERVED | RESERVED | RESERVED | IW_CFG | IW_CFG | IW_CFG | IW_CFG | IW_CFG |
| NONE     | NONE     | NONE     | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h       | 0h       | 0h       | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7        | 6        | 5        | 4      | 3      | 2      | 1      | 0      |
| IW_CFG   | IW_CFG   | IW_CFG   | IW_CFG | IW_CFG | IW_CFG | IW_CFG | IW_CFG |
| R/W      | R/W      | R/W      | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h       | 0h       | 0h       | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-19328. CSI\_RX\_IF\_VP0 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                       |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | EN_CFG   | R/W    | 0h      | Video Port enable. Disable:drops pixel data Enable: start on VS, captures and sends frame data. Will force ih and iw size by zero pad or trunc. When 1 prevents Writing rest of fields in this register. Reset Source: main_mod_g_srst_n                                                                          |
| 30:29 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                          |
| 28:16 | IH_CFG   | R/W    | 0h      | (U13) input height in units of lines. Only writable when vp0_en_cfg=0. writes blockes when vp0_en_cfg=1 Reset Source: main_mod_g_srst_n                                                                                                                                                                           |
| 15:13 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                          |
| 12:0  | IW_CFG   | R/W    | 0h      | (U13) input width in units of RAW data samples. Max usable value determined by populated line buffer RAM size. Only writable when vp0_en_cfg=0. writes blockes when vp0_en_cfg=1. You should read this value first and if set to 0 then you should write the height/width values. Reset Source: main_mod_g_srst_n |

## 14.8.6.1.2.107 CSI\_RX\_IF\_VP1 Register

## 14.8.6.1.2.107.1 CSI\_RX\_IF\_VP1 Register (Offset = Ch) [reset = 0h]

Video Port 1 configuration

Return to Summary Table

## Table 14-19329. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 200Ch         |

## Figure 14-9557. CSI\_RX\_IF\_VP1 Name Register

| 31       | 30       | 29       | 28     | 27     | 26     | 25     | 24     |
|----------|----------|----------|--------|--------|--------|--------|--------|
| EN_CFG   | RESERVED |          |        |        | IH_CFG |        |        |
| R/W      | NONE     |          |        |        | R/W    |        |        |
| 0h       | 0h       |          |        |        | 0h     |        |        |
| 23       | 22       | 21       | 20     | 19     | 18     | 17     | 16     |
| IH_CFG   | IH_CFG   | IH_CFG   | IH_CFG | IH_CFG | IH_CFG | IH_CFG | IH_CFG |
| R/W      | R/W      | R/W      | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h       | 0h       | 0h       | 0h     | 0h     | 0h     | 0h     | 0h     |
| 15       | 14       | 13       | 12     | 11     | 10     | 9      | 8      |
| RESERVED | RESERVED | RESERVED | IW_CFG | IW_CFG | IW_CFG | IW_CFG | IW_CFG |
| NONE     | NONE     | NONE     | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h       | 0h       | 0h       | 0h     | 0h     | 0h     | 0h     | 0h     |
| 7        | 6        | 5        | 4      | 3      | 2      | 1      | 0      |
| IW_CFG   | IW_CFG   | IW_CFG   | IW_CFG | IW_CFG | IW_CFG | IW_CFG | IW_CFG |
| R/W      | R/W      | R/W      | R/W    | R/W    | R/W    | R/W    | R/W    |
| 0h       | 0h       | 0h       | 0h     | 0h     | 0h     | 0h     | 0h     |

## Table 14-19330. CSI\_RX\_IF\_VP1 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                       |
|-------|----------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | EN_CFG   | R/W    | 0h      | Video Port enable. Disable:drops pixel data Enable: start on VS, captures and sends frame data. Will force ih and iw size by zero pad or trunc. When 1 prevents Writing rest of fields in this register. Reset Source: main_mod_g_srst_n                                                                          |
| 30:29 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                          |
| 28:16 | IH_CFG   | R/W    | 0h      | (U13) input height in units of lines. Only writable when vp0_en_cfg=0. writes blovkes when vp1_en_cfg=1 Reset Source: main_mod_g_srst_n                                                                                                                                                                           |
| 15:13 | RESERVED | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                          |
| 12:0  | IW_CFG   | R/W    | 0h      | (U13) input width in units of RAW data samples. Max usable value determined by populated line buffer RAM size. Only writable when vp1_en_cfg=0. writes blockes when vp1_en_cfg=1. You should read this value first and if set to 0 then you should write the height/width values. Reset Source: main_mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.6.1.2.108 CSI\_RX\_IF\_CNTL Register

## 14.8.6.1.2.108.1 CSI\_RX\_IF\_CNTL Register (Offset = 10h) [reset = F00h]

control register for csi rx wrapper

Return to Summary Table

## Table 14-19331. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CSI_RX_IF0      | 3010 2010h         |

## Figure 14-9558. CSI\_RX\_IF\_CNTL Name Register

| 31       | 30       | 29       | 28       | 27            | 26            | 25            | 24            |
|----------|----------|----------|----------|---------------|---------------|---------------|---------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED      | RESERVED      | RESERVED      |
| NONE     | NONE     | NONE     | NONE     | NONE          | NONE          | NONE          | NONE          |
| 0h       | 0h       | 0h       | 0h       | 0h            | 0h            | 0h            | 0h            |
| 23       | 22       | 21       | 20       | 19            | 18            | 17            | 16            |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED      | RESERVED      | RESERVED      |
| NONE     | NONE     | NONE     | NONE     | NONE          | NONE          | NONE          | NONE          |
| 0h       | 0h       | 0h       | 0h       | 0h            | 0h            | 0h            | 0h            |
| 15       | 14       | 13       | 12       | 11            | 10            | 9             | 8             |
|          | RESERVED |          |          | STREAM3_IDL E | STREAM2_IDL E | STREAM1_IDL E | STREAM0_IDL E |
|          | NONE     |          |          | R             | R             | R             | R             |
|          | 0h       |          |          | 1h            | 1h            | 1h            | 1h            |
| 7        | 6        | 5        | 4        | 3             | 2             | 1             | 0             |
|          |          |          | RESERVED |               |               |               | PIXEL_RESET   |
|          |          |          | NONE     |               |               |               | R/W           |
|          |          |          | 0h       |               |               |               | 0h            |

## Table 14-19332. CSI\_RX\_IF\_CNTL Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                                                                                                                       |
|-------|--------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | RESERVED     | NONE   | 0h      | Reserved                                                                                                                                                                          |
| 11    | STREAM3_IDLE | R      | 1h      | indicates if stream interface is idle(1) or not(0) Reset Source: main_mod_g_srst_n                                                                                                |
| 10    | STREAM2_IDLE | R      | 1h      | indicates if stream interface is idle(1) or not(0) Reset Source: main_mod_g_srst_n                                                                                                |
| 9     | STREAM1_IDLE | R      | 1h      | indicates if stream interface is idle(1) or not(0) Reset Source: main_mod_g_srst_n                                                                                                |
| 8     | STREAM0_IDLE | R      | 1h      | indicates if stream interface is idle(1) or not(0) Reset Source: main_mod_g_srst_n                                                                                                |
| 7:1   | RESERVED     | NONE   | 0h      | Reserved                                                                                                                                                                          |
| 0     | PIXEL_RESET  | R/W    | 0h      | reset for the pixeal interface. 0-reset, 1 not in reset. this shoud be asserted till after you program the csi controller configuration registers Reset Source: main_mod_g_srst_n |

## 14.8.6.1.2.109 CSI\_RX\_IF\_CNTX\_CNTL\_DMACNTX\_j Register

## 14.8.6.1.2.109.1 CSI\_RX\_IF\_CNTX\_CNTL\_DMACNTX\_j Register (Offset = 0h) [reset = C000000h]

DMA Channel Context. Configuration for each of 32 possible channel contexts. Illegal to program 2 chanCntx with same extraction values.

Return to Summary Table

Table 14-19333. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| CSI_RX_IF0      | 3010 2000h + formula |

## Figure 14-9559. CSI\_RX\_IF\_CNTX\_CNTL\_DMACNTX\_j Name Register

| 31         | 30         | 29         | 28         | 27              | 26              | 25         | 24            |
|------------|------------|------------|------------|-----------------|-----------------|------------|---------------|
| EN_CFG     | RESERVED   | RSV0       | RSV1       | YUV422_MODE_CFG | YUV422_MODE_CFG | RSV2       | DUAL_PCK_CF G |
| R/W        | NONE       | R/W        | R/W        | R/W             | R/W             | R/W        | R/W           |
| 0h         | 0h         | 0h         | 0h         | 3h              | 3h              | 0h         | 0h            |
| 23         | 22         | 21         | 20         | 19              | 18              | 17         | 16            |
| RESERVED   | RESERVED   | SIZE_CFG   | SIZE_CFG   | RESERVED        | PCK12_CFG       | RESERVED   | RESERVED      |
| NONE       | NONE       | R/W        | R/W        | NONE            | R/W             | NONE       | NONE          |
| 0h         | 0h         | 0h         | 0h         | 0h              | 0h              | 0h         | 0h            |
| 15         | 14         | 13         | 12         | 11              | 10              | 9          | 8             |
| RESERVED   | RESERVED   | RESERVED   | RESERVED   | RESERVED        | RESERVED        | VIRTCH_CFG | VIRTCH_CFG    |
| NONE       | NONE       | NONE       | NONE       | NONE            | NONE            | R/W        | R/W           |
| 0h         | 0h         | 0h         | 0h         | 0h              | 0h              | 0h         | 0h            |
| 7          | 6          | 5          | 4          | 3               | 2               | 1          | 0             |
| VIRTCH_CFG | VIRTCH_CFG | DATTYP_CFG | DATTYP_CFG | DATTYP_CFG      | DATTYP_CFG      | DATTYP_CFG | DATTYP_CFG    |
| R/W        | R/W        | R/W        | R/W        | R/W             | R/W             | R/W        | R/W           |
| 0h         | 0h         | 0h         | 0h         | 0h              | 0h              | 0h         | 0h            |

## Table 14-19334. CSI\_RX\_IF\_CNTX\_CNTL\_DMACNTX\_j Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                            |
|-------|-----------------|--------|---------|------------------------------------------------------------------------------------------------------------------------|
| 31    | EN_CFG          | R/W    | 0h      | DMA context is enabled. Will extract channel if input matches dataType and VirtualChan Reset Source: main_mod_g_srst_n |
| 30    | RESERVED        | NONE   | 0h      | Reserved                                                                                                               |
| 29    | RSV0            | R/W    | 0h      | reserved Reset Source: main_mod_g_srst_n                                                                               |
| 28    | RSV1            | R/W    | 0h      | reserved Reset Source: main_mod_g_srst_n                                                                               |
| 27:26 | YUV422_MODE_CFG | R/W    | 3h      | yuv422 mode 00:UYVY, 01:VYUY, 10:YUYV, 11:YVYU Reset Source: main_mod_g_srst_n                                         |
| 25    | RSV2            | R/W    | 0h      | reserved Reset Source: main_mod_g_srst_n                                                                               |
| 24    | DUAL_PCK_CFG    | R/W    | 0h      | dual packed format extraction for 8 bits or less Reset Source: main_mod_g_srst_n                                       |
| 23:22 | RESERVED        | NONE   | 0h      | Reserved                                                                                                               |
| 21:20 | SIZE_CFG        | R/W    | 0h      | data size shift when unpacking, 00=8, 01=16, 10=32, 11=RSVD Reset Source: main_mod_g_srst_n                            |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-19334. CSI\_RX\_IF\_CNTX\_CNTL\_DMACNTX\_j Register Field Descriptions (continued)

| Bit   | Field      | Type   | Reset   | Description                                                                                                                     |
|-------|------------|--------|---------|---------------------------------------------------------------------------------------------------------------------------------|
| 19    | RESERVED   | NONE   | 0h      | Reserved                                                                                                                        |
| 18    | PCK12_CFG  | R/W    | 0h      | 12-bit packing enable Reset Source: main_mod_g_srst_n                                                                           |
| 17:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                        |
| 9:6   | VIRTCH_CFG | R/W    | 0h      | CSI virtual channel index. Supplied by MIPI CSI protocol to DPHY. For CSIver1.3 program 2MSb==0 Reset Source: main_mod_g_srst_n |
| 5:0   | DATTYP_CFG | R/W    | 0h      | CSI data type index. Supplied by MIPI CSI protocol to DPHY Reset Source: main_mod_g_srst_n                                      |

## 14.8.6.1.2.110 CSI\_RX\_IF\_CNTX\_CNTL\_PSI\_CFG0\_j Register

## 14.8.6.1.2.110.1 CSI\_RX\_IF\_CNTX\_CNTL\_PSI\_CFG0\_j Register (Offset = 4h) [reset = 0h]

psi configuration register0

Return to Summary Table

## Table 14-19335. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| CSI_RX_IF0      | 3010 2004h + formula |

## Figure 14-9560. CSI\_RX\_IF\_CNTX\_CNTL\_PSI\_CFG0\_j Name Register

| 31      | 30      | 29      | 28      | 27      | 26      | 25      | 24      |
|---------|---------|---------|---------|---------|---------|---------|---------|
| DST_TAG | DST_TAG | DST_TAG | DST_TAG | DST_TAG | DST_TAG | DST_TAG | DST_TAG |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 23      | 22      | 21      | 20      | 19      | 18      | 17      | 16      |
| DST_TAG | DST_TAG | DST_TAG | DST_TAG | DST_TAG | DST_TAG | DST_TAG | DST_TAG |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 15      | 14      | 13      | 12      | 11      | 10      | 9       | 8       |
| SRC_TAG | SRC_TAG | SRC_TAG | SRC_TAG | SRC_TAG | SRC_TAG | SRC_TAG | SRC_TAG |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |
| 7       | 6       | 5       | 4       | 3       | 2       | 1       | 0       |
| SRC_TAG | SRC_TAG | SRC_TAG | SRC_TAG | SRC_TAG | SRC_TAG | SRC_TAG | SRC_TAG |
| R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     | R/W     |
| 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      | 0h      |

## Table 14-19336. CSI\_RX\_IF\_CNTX\_CNTL\_PSI\_CFG0\_j Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                    |
|-------|---------|--------|---------|------------------------------------------------|
| 31:16 | DST_TAG | R/W    | 0h      | psi dst tag Reset Source: main_mod_g_srst_n    |
| 15:0  | SRC_TAG | R/W    | 0h      | psi source tag Reset Source: main_mod_g_srst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.8.6.1.2.111 CSI\_RX\_IF\_CNTX\_CNTL\_PSI\_CFG1\_j Register

## 14.8.6.1.2.111.1 CSI\_RX\_IF\_CNTX\_CNTL\_PSI\_CFG1\_j Register (Offset = 8h) [reset = 0h]

psi configuration register1

Return to Summary Table

## Table 14-19337. Instance Table

| Instance Name   | Physical Address     |
|-----------------|----------------------|
| CSI_RX_IF0      | 3010 2008h + formula |

## Figure 14-9561. CSI\_RX\_IF\_CNTX\_CNTL\_PSI\_CFG1\_j Name Register

| 31        | 30       | 29       | 28              | 27       | 26       | 25         | 24       |
|-----------|----------|----------|-----------------|----------|----------|------------|----------|
| RESERVED  | RESERVED | RESERVED | RESERVED        | RESERVED | RESERVED | RESERVED   | RESERVED |
| 22        | 22       | 22       | 22              | 22       | 22       | 22         | 22       |
| 21        | 21       | 21       | 21              | 21       | 21       | 21         | 21       |
| 23 20 15  | 19       | 18       | 17              | 16       | RESERVED | NONE 0h 14 | 13       |
| 12        | 12       | 12       | 12              | 12       | 12       | 12         | 12       |
| 11        | 11       | 11       | 11              | 11       | 11       | 11         | 11       |
| 10        | 10       | 10       | 10              | 10       | 10       | 10         | 10       |
| 9 NONE 0h | 8        | RESERVED | PS_FLAGS R/W 0h | 7        | 6        | 5          | 4 0      |
| 3         | 3        | 3        | 3               | 2        | 2        | 2          | 2        |
|           |          |          |                 | 1        | 1        | 1          | 1        |
|           |          |          |                 | R/W      | R/W      | R/W        | R/W      |
| 0h        | 0h       |          |                 |          |          |            |          |

## Table 14-19338. CSI\_RX\_IF\_CNTX\_CNTL\_PSI\_CFG1\_j Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                     |
|-------|----------|--------|---------|-------------------------------------------------|
| 31:12 | RESERVED | NONE   | 0h      | Reserved                                        |
| 11:8  | PS_FLAGS | R/W    | 0h      | ps flags Reset Source: main_mod_g_srst_n        |
| 7:5   | RESERVED | NONE   | 0h      | Reserved                                        |
| 4:0   | PKT_TYPE | R/W    | 0h      | psi packet type Reset Source: main_mod_g_srst_n |

## 14.8.6.2 dphy\_rx

dphy\_rx 14.8.6.2.1 dphy\_rx Summaries

## dphy\_rx Summaries

Table 14-19339. K3\_DPHY\_RX Registers, Base Address=3011 0000h, Length=4096

| Offset   |   Length | Register Name                  | DPHY_RX0 Physical Address   |
|----------|----------|--------------------------------|-----------------------------|
| 20h      |       32 | K3_DPHY_RX_CMN0_CMN_DIG_TBIT2  | 3011 0020h                  |
| 40h      |       32 | K3_DPHY_RX_CMN0_CMN_DIG_TBIT10 | 3011 0040h                  |
| 4Ch      |       32 | K3_DPHY_RX_CMN0_CMN_DIG_TBIT13 | 3011 004Ch                  |
| 50h      |       32 | K3_DPHY_RX_CMN0_CMN_DIG_TBIT14 | 3011 0050h                  |
| B00h     |       32 | K3_DPHY_RX_PCS_TX_DIG_TBIT0    | 3011 0B00h                  |
| B04h     |       32 | K3_DPHY_RX_PCS_TX_DIG_TBIT1    | 3011 0B04h                  |
| B08h     |       32 | K3_DPHY_RX_PCS_TX_DIG_TBIT2    | 3011 0B08h                  |
| B0Ch     |       32 | K3_DPHY_RX_PCS_TX_DIG_TBIT3    | 3011 0B0Ch                  |

## Table 14-19340. K3\_DPHY\_WRAP\_REGS Registers, Base Address=3011 1000h, Length=256

| Offset   |   Length | Register Name          | DPHY_RX0 Physical Address   |
|----------|----------|------------------------|-----------------------------|
| 0h       |       32 | K3_DPHY_WRAP_REGS_LANE | 3011 1000h                  |

14.8.6.2.2 dphy\_rx Registers

dphy\_rx Registers

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.8.6.2.2.1 K3\_DPHY\_RX\_CMN0\_CMN\_DIG\_TBIT2 Register

## 14.8.6.2.2.1.1 K3\_DPHY\_RX\_CMN0\_CMN\_DIG\_TBIT2 Register (Offset = 20h) [reset = 28h] CMN\_DIG\_TBIT2

Return to Summary Table

## Table 14-19341. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| DPHY_RX0        | 3011 0020h         |

## Figure 14-9562. K3\_DPHY\_RX\_CMN0\_CMN\_DIG\_TBIT2 Name Register

| 31                  | 30                  | 29                  | 28                  | 27                  | 26                  | 25                  | 24                   |
|---------------------|---------------------|---------------------|---------------------|---------------------|---------------------|---------------------|----------------------|
| UNUSED              | UNUSED              | UNUSED              | UNUSED              | UNUSED              | UNUSED              | UNUSED              | UNUSED               |
| R                   | R                   | R                   | R                   | R                   | R                   | R                   | R                    |
| 0h                  | 0h                  | 0h                  | 0h                  | 0h                  | 0h                  | 0h                  | 0h                   |
| 23                  | 22                  | 21                  | 20                  | 19                  | 18                  | 17                  | 16                   |
| UNUSED              | UNUSED              | UNUSED              | UNUSED              | UNUSED              | UNUSED              | UNUSED              | UNUSED               |
| R                   | R                   | R                   | R                   | R                   | R                   | R                   | R                    |
| 0h                  | 0h                  | 0h                  | 0h                  | 0h                  | 0h                  | 0h                  | 0h                   |
| 15                  | 14                  | 13                  | 12                  | 11                  | 10                  | 9                   | 8                    |
|                     |                     | UNUSED              |                     |                     | O_CMN_RX_M ODE_EN   | O_CMN_TX_M ODE_EN   | O_SSM_WAIT_ BGCAL_EN |
|                     |                     | R                   |                     |                     | R/W                 | R/W                 | R/W                  |
|                     |                     | 0h                  |                     |                     | 0h                  | 0h                  | 14h                  |
| 7                   | 6                   | 5                   | 4                   | 3                   | 2                   | 1                   | 0                    |
| O_SSM_WAIT_BGCAL_EN | O_SSM_WAIT_BGCAL_EN | O_SSM_WAIT_BGCAL_EN | O_SSM_WAIT_BGCAL_EN | O_SSM_WAIT_BGCAL_EN | O_SSM_WAIT_BGCAL_EN | O_SSM_WAIT_BGCAL_EN | O_CMN_SSM_ EN        |
| R/W                 | R/W                 | R/W                 | R/W                 | R/W                 | R/W                 | R/W                 | R/W                  |
| 14h                 | 14h                 | 14h                 | 14h                 | 14h                 | 14h                 | 14h                 | 0h                   |

## Table 14-19342. K3\_DPHY\_RX\_CMN0\_CMN\_DIG\_TBIT2 Register Field Descriptions

| Bit   | Field                | Type   | Reset   | Description                                                        |
|-------|----------------------|--------|---------|--------------------------------------------------------------------|
| 31:11 | UNUSED               | R      | 0h      | RESERVED                                                           |
| 10    | O_CMN_RX_MODE_EN     | R/W    | 0h      | Enable CMN RX related StateMachines                                |
| 9     | O_CMN_TX_MODE_EN     | R/W    | 0h      | Enable CMN TX related StateMachines                                |
| 8:1   | O_SSM_WAIT_BGCAL_E N | R/W    | 14h     | Wait time for Calibrations enable after bandgap is enabled [in us] |
| 0     | O_CMN_SSM_EN         | R/W    | 0h      | Enable CMN startup state machine                                   |

## 14.8.6.2.2.2 K3\_DPHY\_RX\_CMN0\_CMN\_DIG\_TBIT10 Register

## 14.8.6.2.2.2.1 K3\_DPHY\_RX\_CMN0\_CMN\_DIG\_TBIT10 Register (Offset = 40h) [reset = 800000h] CMN\_DIG\_TBIT10

Return to Summary Table

## Table 14-19343. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| DPHY_RX0        | 3011 0040h         |

## Figure 14-9563. K3\_DPHY\_RX\_CMN0\_CMN\_DIG\_TBIT10 Name Register

| 31                        | 30                        | 29                        | 28                        | 27                        | 26                        | 25                         | 24                         |
|---------------------------|---------------------------|---------------------------|---------------------------|---------------------------|---------------------------|----------------------------|----------------------------|
| UNUSED                    | UNUSED                    | UNUSED                    | UNUSED                    | O_ANA_PLL_BYTECLK_DIV     | O_ANA_PLL_BYTECLK_DIV     | O_ANA_PLL_BYTECLK_DIV      | O_ANA_PLL_BYTECLK_DIV      |
| R                         | R                         | R                         | R                         | R/W                       | R/W                       | R/W                        | R/W                        |
| 0h                        | 0h                        | 0h                        | 0h                        | 8h                        | 8h                        | 8h                         | 8h                         |
| 23                        | 22                        | 21                        | 20                        | 19                        | 18                        | 17                         | 16                         |
| O_ANA_PLL_BYTECLK_DIV     | O_ANA_PLL_BYTECLK_DIV     | O_ANA_PLL_BYTECLK_DIV     | O_ANA_PLL_BYTECLK_DIV     | O_ANA_PLL_GM_PWM_DIV_LOW  | O_ANA_PLL_GM_PWM_DIV_LOW  | O_ANA_PLL_GM_PWM_DIV_LOW   | O_ANA_PLL_GM_PWM_DIV_LOW   |
| R/W                       | R/W                       | R/W                       | R/W                       | R/W                       | R/W                       | R/W                        | R/W                        |
| 8h                        | 8h                        | 8h                        | 8h                        | 0h                        | 0h                        | 0h                         | 0h                         |
| 15                        | 14                        | 13                        | 12                        | 11                        | 10                        | 9                          | 8                          |
| O_ANA_PLL_GM_PWM_DIV_LOW  | O_ANA_PLL_GM_PWM_DIV_LOW  | O_ANA_PLL_GM_PWM_DIV_LOW  | O_ANA_PLL_GM_PWM_DIV_LOW  | O_ANA_PLL_GM_PWM_DIV_LOW  |                           | O_ANA_PLL_GM_PWM_DIV_HI GH | O_ANA_PLL_GM_PWM_DIV_HI GH |
| R/W                       | R/W                       | R/W                       | R/W                       | R/W                       | R/W                       | R/W                        | R/W                        |
| 0h                        | 0h                        | 0h                        | 0h                        | 0h                        | 0h                        | 0h                         | 0h                         |
| 7                         | 6                         | 5                         | 4                         | 3                         | 2                         | 1                          | 0                          |
| O_ANA_PLL_GM_PWM_DIV_HIGH | O_ANA_PLL_GM_PWM_DIV_HIGH | O_ANA_PLL_GM_PWM_DIV_HIGH | O_ANA_PLL_GM_PWM_DIV_HIGH | O_ANA_PLL_GM_PWM_DIV_HIGH | O_ANA_PLL_GM_PWM_DIV_HIGH | O_ANA_PLL_GM_PWM_DIV_HIGH  | O_ANA_PLL_GM_PWM_DIV_HIGH  |
| R/W                       | R/W                       | R/W                       | R/W                       | R/W                       | R/W                       | R/W                        | R/W                        |
| 0h                        | 0h                        | 0h                        | 0h                        | 0h                        | 0h                        | 0h                         | 0h                         |

## Table 14-19344. K3\_DPHY\_RX\_CMN0\_CMN\_DIG\_TBIT10 Register Field Descriptions

| Bit   | Field                      | Type   | Reset   | Description                                                |
|-------|----------------------------|--------|---------|------------------------------------------------------------|
| 31:28 | UNUSED                     | R      | 0h      | RESERVED                                                   |
| 27:20 | O_ANA_PLL_BYTECLK_ DIV     | R/W    | 8h      | Byteclk divider value                                      |
| 19:10 | O_ANA_PLL_GM_PWM_ DIV_LOW  | R/W    | 0h      | Low division value setting for the gm PWM control divider  |
| 9:0   | O_ANA_PLL_GM_PWM_ DIV_HIGH | R/W    | 0h      | High division value setting for the gm PWM control divider |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.8.6.2.2.3 K3\_DPHY\_RX\_CMN0\_CMN\_DIG\_TBIT13 Register

## 14.8.6.2.2.3.1 K3\_DPHY\_RX\_CMN0\_CMN\_DIG\_TBIT13 Register (Offset = 4Ch) [reset = 0h]

CMN\_DIG\_TBIT13

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| DPHY_RX0        | 3011 004Ch         |

## Table 14-19345. Instance Table

## Figure 14-9564. K3\_DPHY\_RX\_CMN0\_CMN\_DIG\_TBIT13 Name Register

| 31                       | 30                       | 29                            | 28                       | 27                       | 26                             | 25                       | 24                       |
|--------------------------|--------------------------|-------------------------------|--------------------------|--------------------------|--------------------------------|--------------------------|--------------------------|
| O_ANA_PLL_FB_DIV_LOW_TM  | O_ANA_PLL_FB_DIV_LOW_TM  | O_ANA_PLL_FB_DIV_LOW_TM       | O_ANA_PLL_FB_DIV_LOW_TM  | O_ANA_PLL_FB_DIV_LOW_TM  | O_ANA_PLL_FB_DIV_LOW_TM        | O_ANA_PLL_FB_DIV_LOW_TM  | O_ANA_PLL_FB_DIV_LOW_TM  |
| R/W                      | R/W                      | R/W                           | R/W                      | R/W                      | R/W                            | R/W                      | R/W                      |
| 0h                       | 0h                       | 0h                            | 0h                       | 0h                       | 0h                             | 0h                       | 0h                       |
| 23                       | 22                       | 21                            | 20                       | 19                       | 18                             | 17                       | 16                       |
| O_ANA_PLL_FB_DIV_LOW_TM  | O_ANA_PLL_FB_DIV_LOW_TM  | O_ANA_PLL_F B_DIV_LOW_T M_SEL | O_ANA_PLL_FB_DIV_HIGH_TM | O_ANA_PLL_FB_DIV_HIGH_TM | O_ANA_PLL_FB_DIV_HIGH_TM       | O_ANA_PLL_FB_DIV_HIGH_TM | O_ANA_PLL_FB_DIV_HIGH_TM |
| R/W                      | R/W                      | R/W                           | R/W                      | R/W                      | R/W                            | R/W                      | R/W                      |
| 0h                       | 0h                       | 0h                            | 0h                       | 0h                       | 0h                             | 0h                       | 0h                       |
| 15                       | 14                       | 13                            | 12                       | 11                       | 10                             | 9                        | 8                        |
| O_ANA_PLL_FB_DIV_HIGH_TM | O_ANA_PLL_FB_DIV_HIGH_TM | O_ANA_PLL_FB_DIV_HIGH_TM      | O_ANA_PLL_FB_DIV_HIGH_TM | O_ANA_PLL_FB_DIV_HIGH_TM | O_ANA_PLL_F B_DIV_HIGH_T M_SEL | UNUSED                   | UNUSED                   |
| R/W                      | R/W                      | R/W                           | R/W                      | R/W                      | R/W                            | R                        | R                        |
| 0h                       | 0h                       | 0h                            | 0h                       | 0h                       | 0h                             | 0h                       | 0h                       |
| 7                        | 6                        | 5                             | 4                        | 3                        | 2                              | 1                        | 0                        |
| UNUSED                   | UNUSED                   | UNUSED                        | UNUSED                   | UNUSED                   | UNUSED                         | UNUSED                   | UNUSED                   |
| R                        | R                        | R                             | R                        | R                        | R                              | R                        | R                        |
| 0h                       | 0h                       | 0h                            | 0h                       | 0h                       | 0h                             | 0h                       | 0h                       |

## Table 14-19346. K3\_DPHY\_RX\_CMN0\_CMN\_DIG\_TBIT13 Register Field Descriptions

| Bit   | Field                         | Type   | Reset   | Description                                    |
|-------|-------------------------------|--------|---------|------------------------------------------------|
| 31:22 | O_ANA_PLL_FB_DIV_LO W_TM      | R/W    | 0h      | forced value for pll_fb_div_clk_low            |
| 21    | O_ANA_PLL_FB_DIV_LO W_TM_SEL  | R/W    | 0h      | pll_fb_div_clk_low forced from test registers  |
| 20:11 | O_ANA_PLL_FB_DIV_HI GH_TM     | R/W    | 0h      | forced value for pll_fb_div_clk_high           |
| 10    | O_ANA_PLL_FB_DIV_HI GH_TM_SEL | R/W    | 0h      | pll_fb_div_clk_high forced from test registers |
| 9:0   | UNUSED                        | R      | 0h      | RESERVED                                       |

## 14.8.6.2.2.4 K3\_DPHY\_RX\_CMN0\_CMN\_DIG\_TBIT14 Register

## 14.8.6.2.2.4.1 K3\_DPHY\_RX\_CMN0\_CMN\_DIG\_TBIT14 Register (Offset = 50h) [reset = 0h] CMN\_DIG\_TBIT14

Return to Summary Table

## Table 14-19347. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| DPHY_RX0        | 3011 0050h         |

## Figure 14-9565. K3\_DPHY\_RX\_CMN0\_CMN\_DIG\_TBIT14 Name Register

| 31                   | 30                        | 29                  | 28                  | 27                  | 26                  | 25                  | 24                       |
|----------------------|---------------------------|---------------------|---------------------|---------------------|---------------------|---------------------|--------------------------|
| UNUSED               | UNUSED                    | UNUSED              | UNUSED              | UNUSED              | UNUSED              | UNUSED              | UNUSED                   |
| R                    | R                         | R                   | R                   | R                   | R                   | R                   | R                        |
| 0h                   | 0h                        | 0h                  | 0h                  | 0h                  | 0h                  | 0h                  | 0h                       |
| 23                   | 22                        | 21                  | 20                  | 19                  | 18                  | 17                  | 16                       |
| UNUSED               | UNUSED                    | UNUSED              | UNUSED              | UNUSED              | UNUSED              | UNUSED              | UNUSED                   |
| R                    | R                         | R                   | R                   | R                   | R                   | R                   | R                        |
| 0h                   | 0h                        | 0h                  | 0h                  | 0h                  | 0h                  | 0h                  | 0h                       |
| 15                   | 14                        | 13                  | 12                  | 11                  | 10                  | 9                   | 8                        |
| UNUSED               | UNUSED                    | UNUSED              | O_ANA_PLL_OP_DIV_TM | O_ANA_PLL_OP_DIV_TM | O_ANA_PLL_OP_DIV_TM | O_ANA_PLL_OP_DIV_TM | O_ANA_PLL_OP_DIV_TM      |
| R                    | R                         | R                   | R/W                 | R/W                 | R/W                 | R/W                 | R/W                      |
| 0h                   | 0h                        | 0h                  | 0h                  | 0h                  | 0h                  | 0h                  | 0h                       |
| 7                    | 6                         | 5                   | 4                   | 3                   | 2                   | 1                   | 0                        |
| O_ANA_PLL_O P_DIV_TM | O_ANA_PLL_O P_DIV_TM_SE L | O_ANA_PLL_IP_DIV_TM | O_ANA_PLL_IP_DIV_TM | O_ANA_PLL_IP_DIV_TM | O_ANA_PLL_IP_DIV_TM | O_ANA_PLL_IP_DIV_TM | O_ANA_PLL_IP _DIV_TM_SEL |
| R/W                  | R/W                       | R/W                 | R/W                 | R/W                 | R/W                 | R/W                 | R/W                      |
| 0h                   | 0h                        | 0h                  | 0h                  | 0h                  | 0h                  | 0h                  | 0h                       |

## Table 14-19348. K3\_DPHY\_RX\_CMN0\_CMN\_DIG\_TBIT14 Register Field Descriptions

| Bit   | Field                    | Type   | Reset   | Description                       |
|-------|--------------------------|--------|---------|-----------------------------------|
| 31:13 | UNUSED                   | R      | 0h      | RESERVED                          |
| 12:7  | O_ANA_PLL_OP_DIV_T M     | R/W    | 0h      | forced value for op_div           |
| 6     | O_ANA_PLL_OP_DIV_T M_SEL | R/W    | 0h      | op_div forced from test registers |
| 5:1   | O_ANA_PLL_IP_DIV_TM      | R/W    | 0h      | forced value for ip_div           |
| 0     | O_ANA_PLL_IP_DIV_TM _SEL | R/W    | 0h      | ip_div forced from test registers |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.8.6.2.2.5 K3\_DPHY\_RX\_PCS\_TX\_DIG\_TBIT0 Register

## 14.8.6.2.2.5.1 K3\_DPHY\_RX\_PCS\_TX\_DIG\_TBIT0 Register (Offset = B00h) [reset = 0h]

PHY\_BAND\_CONTROL

Return to Summary Table

## Table 14-19349. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| DPHY_RX0        | 3011 0B00h         |

## Figure 14-9566. K3\_DPHY\_RX\_PCS\_TX\_DIG\_TBIT0 Name Register

| 31       | 30     | 29      | 28     | 27                      | 26     | 25     | 24     |
|----------|--------|---------|--------|-------------------------|--------|--------|--------|
| UNUSED   | UNUSED | UNUSED  | UNUSED | UNUSED                  | UNUSED | UNUSED | UNUSED |
| 22       | 22     | 22      | 22     | 22                      | 22     | 22     | 22     |
| 21       | 21     | 21      | 21     | 21                      | 21     | 21     | 21     |
| 23 20 15 | 19     | 18 R 0h | 17     | 16                      | UNUSED | 14     | 13     |
| 12       | 12     | 12      | 12     | 12                      | 12     | 12     | 12     |
| 11       | 11     | 11      | 11     | 11                      | 11     | 11     | 11     |
| 10       | 10     | 10      | 10     | 10                      | 10     | 10     | 10     |
| 9 R 0h 7 | 8      | UNUSED  | 6      | BAND_CTL_REG_R R/W 0h 5 | 4      | 3      | 2      |
| 1        | 1      | 1       | 1      | 1                       | 1      | 0      | 0      |
|          |        |         |        |                         |        | 0h     | 0h     |

## Table 14-19350. K3\_DPHY\_RX\_PCS\_TX\_DIG\_TBIT0 Register Field Descriptions

| Bit   | Field          | Type   | Reset   | Description            |
|-------|----------------|--------|---------|------------------------|
| 31:10 | UNUSED         | R      | 0h      | RESERVED               |
| 9:5   | BAND_CTL_REG_R | R/W    | 0h      | Data Rate [80_100] MHz |
| 4:0   | BAND_CTL_REG_L | R/W    | 0h      | Data Rate [80_100] MHz |

## 14.8.6.2.2.6 K3\_DPHY\_RX\_PCS\_TX\_DIG\_TBIT1 Register

## 14.8.6.2.2.6.1 K3\_DPHY\_RX\_PCS\_TX\_DIG\_TBIT1 Register (Offset = B04h) [reset = 0h]

PHY\_PSM\_CONFIG

Return to Summary Table

## Table 14-19351. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| DPHY_RX0        | 3011 0B04h         |

## Figure 14-9567. K3\_DPHY\_RX\_PCS\_TX\_DIG\_TBIT1 Name Register

| 31             | 30             | 29             | 28             | 27             | 26             | 25             | 24                 |
|----------------|----------------|----------------|----------------|----------------|----------------|----------------|--------------------|
| UNUSED         | UNUSED         | UNUSED         | UNUSED         | UNUSED         | UNUSED         | UNUSED         | UNUSED             |
| R              | R              | R              | R              | R              | R              | R              | R                  |
| 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h                 |
| 23             | 22             | 21             | 20             | 19             | 18             | 17             | 16                 |
| UNUSED         | UNUSED         | UNUSED         | UNUSED         | UNUSED         | UNUSED         | UNUSED         | UNUSED             |
| R              | R              | R              | R              | R              | R              | R              | R                  |
| 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h                 |
| 15             | 14             | 13             | 12             | 11             | 10             | 9              | 8                  |
| UNUSED         | UNUSED         | UNUSED         | UNUSED         | UNUSED         | UNUSED         | UNUSED         | PSM_CLOCK_ FREQ    |
| R              | R              | R              | R              | R              | R              | R              | R/W                |
| 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h                 |
| 7              | 6              | 5              | 4              | 3              | 2              | 1              | 0                  |
| PSM_CLOCK_FREQ | PSM_CLOCK_FREQ | PSM_CLOCK_FREQ | PSM_CLOCK_FREQ | PSM_CLOCK_FREQ | PSM_CLOCK_FREQ | PSM_CLOCK_FREQ | PSM_CLOCK_ FREQ_EN |
| R/W            | R/W            | R/W            | R/W            | R/W            | R/W            | R/W            | R/W                |
| 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h             | 0h                 |

## Table 14-19352. K3\_DPHY\_RX\_PCS\_TX\_DIG\_TBIT1 Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                   |
|-------|-------------------|--------|---------|-------------------------------|
| 31:9  | UNUSED            | R      | 0h      | RESERVED                      |
| 8:1   | PSM_CLOCK_FREQ    | R/W    | 0h      | psm_clock freq value          |
| 0     | PSM_CLOCK_FREQ_EN | R/W    | 0h      | take psm_clock_freq from tbit |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.8.6.2.2.7 K3\_DPHY\_RX\_PCS\_TX\_DIG\_TBIT2 Register

## 14.8.6.2.2.7.1 K3\_DPHY\_RX\_PCS\_TX\_DIG\_TBIT2 Register (Offset = B08h) [reset = 22222222h]

PHY\_PI\_PH2\_DL\_CONFIG

Return to Summary Table

## Table 14-19353. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| DPHY_RX0        | 3011 0B08h         |

## Figure 14-9568. K3\_DPHY\_RX\_PCS\_TX\_DIG\_TBIT2 Name Register

| 31                     | 30                     | 29                     | 28                     | 27                     | 26                     | 25                     | 24                     |
|------------------------|------------------------|------------------------|------------------------|------------------------|------------------------|------------------------|------------------------|
| POWER_SW_2_TIME_DL_R_3 | POWER_SW_2_TIME_DL_R_3 | POWER_SW_2_TIME_DL_R_3 | POWER_SW_2_TIME_DL_R_3 | POWER_SW_2_TIME_DL_R_2 | POWER_SW_2_TIME_DL_R_2 | POWER_SW_2_TIME_DL_R_2 | POWER_SW_2_TIME_DL_R_2 |
| R/W                    | R/W                    | R/W                    | R/W                    | R/W                    | R/W                    | R/W                    | R/W                    |
| 2h                     | 2h                     | 2h                     | 2h                     | 2h                     | 2h                     | 2h                     | 2h                     |
| 23                     | 22                     | 21                     | 20                     | 19                     | 18                     | 17                     | 16                     |
| POWER_SW_2_TIME_DL_R_1 | POWER_SW_2_TIME_DL_R_1 | POWER_SW_2_TIME_DL_R_1 | POWER_SW_2_TIME_DL_R_1 | POWER_SW_2_TIME_DL_R_0 | POWER_SW_2_TIME_DL_R_0 | POWER_SW_2_TIME_DL_R_0 | POWER_SW_2_TIME_DL_R_0 |
| R/W                    | R/W                    | R/W                    | R/W                    | R/W                    | R/W                    | R/W                    | R/W                    |
| 2h                     | 2h                     | 2h                     | 2h                     | 2h                     | 2h                     | 2h                     | 2h                     |
| 15                     | 14                     | 13                     | 12                     | 11                     | 10                     | 9                      | 8                      |
| POWER_SW_2_TIME_DL_L_3 | POWER_SW_2_TIME_DL_L_3 | POWER_SW_2_TIME_DL_L_3 | POWER_SW_2_TIME_DL_L_3 | POWER_SW_2_TIME_DL_L_2 | POWER_SW_2_TIME_DL_L_2 | POWER_SW_2_TIME_DL_L_2 | POWER_SW_2_TIME_DL_L_2 |
| R/W                    | R/W                    | R/W                    | R/W                    | R/W                    | R/W                    | R/W                    | R/W                    |
| 2h                     | 2h                     | 2h                     | 2h                     | 2h                     | 2h                     | 2h                     | 2h                     |
| 7                      | 6                      | 5                      | 4                      | 3                      | 2                      | 1                      | 0                      |
| POWER_SW_2_TIME_DL_L_1 | POWER_SW_2_TIME_DL_L_1 | POWER_SW_2_TIME_DL_L_1 | POWER_SW_2_TIME_DL_L_1 | POWER_SW_2_TIME_DL_L_0 | POWER_SW_2_TIME_DL_L_0 | POWER_SW_2_TIME_DL_L_0 | POWER_SW_2_TIME_DL_L_0 |
| R/W                    | R/W                    | R/W                    | R/W                    | R/W                    | R/W                    | R/W                    | R/W                    |
| 2h                     | 2h                     | 2h                     | 2h                     | 2h                     | 2h                     | 2h                     | 2h                     |

## Table 14-19354. K3\_DPHY\_RX\_PCS\_TX\_DIG\_TBIT2 Register Field Descriptions

| Bit   | Field                   | Type   | Reset   | Description            |
|-------|-------------------------|--------|---------|------------------------|
| 31:28 | POWER_SW_2_TIME_DL _R_3 | R/W    | 2h      | power_sw_2_time_dl_r_3 |
| 27:24 | POWER_SW_2_TIME_DL _R_2 | R/W    | 2h      | power_sw_2_time_dl_r_2 |
| 23:20 | POWER_SW_2_TIME_DL _R_1 | R/W    | 2h      | power_sw_2_time_dl_r_1 |
| 19:16 | POWER_SW_2_TIME_DL _R_0 | R/W    | 2h      | power_sw_2_time_dl_r_0 |
| 15:12 | POWER_SW_2_TIME_DL _L_3 | R/W    | 2h      | power_sw_2_time_dl_l_3 |
| 11:8  | POWER_SW_2_TIME_DL _L_2 | R/W    | 2h      | power_sw_2_time_dl_l_2 |
| 7:4   | POWER_SW_2_TIME_DL _L_1 | R/W    | 2h      | power_sw_2_time_dl_l_1 |
| 3:0   | POWER_SW_2_TIME_DL _L_0 | R/W    | 2h      | power_sw_2_time_dl_l_0 |

## 14.8.6.2.2.8 K3\_DPHY\_RX\_PCS\_TX\_DIG\_TBIT3 Register

## 14.8.6.2.2.8.1 K3\_DPHY\_RX\_PCS\_TX\_DIG\_TBIT3 Register (Offset = B0Ch) [reset = 222h]

PHY\_PI\_PH2\_CL\_CMN\_CONFIG

Return to Summary Table

## Table 14-19355. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| DPHY_RX0        | 3011 0B0Ch         |

## Figure 14-9569. K3\_DPHY\_RX\_PCS\_TX\_DIG\_TBIT3 Name Register

| 31       | 30     | 29     | 28                         | 27     | 26     | 25      | 24     |
|----------|--------|--------|----------------------------|--------|--------|---------|--------|
| UNUSED   | UNUSED | UNUSED | UNUSED                     | UNUSED | UNUSED | UNUSED  | UNUSED |
| 22       | 22     | 22     | 22                         | 22     | 22     | 22      | 22     |
| 21       | 21     | 21     | 21                         | 21     | 21     | 21      | 21     |
| 23 20 15 | 19     | 18     | 17                         | 16     | UNUSED | R 0h 14 | 13     |
| 12       | 12     | 12     | 12                         | 12     | 12     | 12      | 12     |
| 11       | 11     | 11     | 11                         | 11     | 11     | 11      | 11     |
| 10       | 10     | 10     | 10                         | 10     | 10     | 10      | 10     |
| 9 R 0h   | 8      | UNUSED | POWER_SW_2_TIME_CMN R/W 2h | 7      | 6      | 5       | 4 0    |
| 3        | 3      | 3      | 3                          | 2      | 2      | 2       | 2      |
|          |        |        |                            | 1      | 1      | 1       | 1      |
|          |        |        |                            | R/W    | R/W    | R/W     | R/W    |
| 2h       | 2h     |        |                            |        |        |         |        |

## Table 14-19356. K3\_DPHY\_RX\_PCS\_TX\_DIG\_TBIT3 Register Field Descriptions

| Bit   | Field                 | Type   | Reset   | Description          |
|-------|-----------------------|--------|---------|----------------------|
| 31:12 | UNUSED                | R      | 0h      | RESERVED             |
| 11:8  | POWER_SW_2_TIME_C MN  | R/W    | 2h      | power_sw_2_time_cmn  |
| 7:4   | POWER_SW_2_TIME_CL _R | R/W    | 2h      | power_sw_2_time_cl_r |
| 3:0   | POWER_SW_2_TIME_CL _L | R/W    | 2h      | power_sw_2_time_cl_l |

<!-- image -->

<!-- image -->

## 14.8.6.2.2.9 K3\_DPHY\_WRAP\_REGS\_LANE Register

## 14.8.6.2.2.9.1 K3\_DPHY\_WRAP\_REGS\_LANE Register (Offset = 0h) [reset = 0h]

lane control and status

Return to Summary Table

## Table 14-19357. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| DPHY_RX0        | 3011 1000h         |

## Figure 14-9570. K3\_DPHY\_WRAP\_REGS\_LANE Name Register

| 31                   | 30                    | 29                    | 28                   | 27                   | 26                    | 25                    | 24                   |
|----------------------|-----------------------|-----------------------|----------------------|----------------------|-----------------------|-----------------------|----------------------|
| RXCLKACTIVE HSCLK    | CMN_READY             |                       | RESERVED             |                      | PSO_DISABLE           | RESERVED              | PSO_CMN              |
| R                    | R                     |                       | NONE                 |                      | R/W                   | NONE                  | R/W                  |
| 0h                   | 0h                    |                       | 0h                   |                      | 0h                    | 0h                    | 0h                   |
| 23                   | 22                    | 21                    | 20                   | 19                   | 18                    | 17                    | 16                   |
| LANE_RSTB_C MN       | PSM_CLOCK_FREQ        | PSM_CLOCK_FREQ        | PSM_CLOCK_FREQ       | PSM_CLOCK_FREQ       | PSM_CLOCK_FREQ        | PSM_CLOCK_FREQ        | PSM_CLOCK_FREQ       |
| R/W                  | R/W                   | R/W                   | R/W                  | R/W                  | R/W                   | R/W                   | R/W                  |
| 0h                   | 0h                    | 0h                    | 0h                   | 0h                   | 0h                    | 0h                    | 0h                   |
| 15                   | 14                    | 13                    | 12                   | 11                   | 10                    | 9                     | 8                    |
| RESERVED             | RESERVED              | RESERVED              | RESERVED             | IPCONFIG_CMN         | IPCONFIG_CMN          | IPCONFIG_CMN          | CLK_SWAPDP DN_DL_L_3 |
| NONE                 | NONE                  | NONE                  | NONE                 | R/W                  | R/W                   | R/W                   | R/W                  |
| 0h                   | 0h                    | 0h                    | 0h                   | 0h                   | 0h                    | 0h                    | 0h                   |
| 7                    | 6                     | 5                     | 4                    | 3                    | 2                     | 1                     | 0                    |
| CLK_SWAPDP DN_DL_L_2 | DATA_SWAPD PDN_DL_L_3 | DATA_SWAPD PDN_DL_L_2 | CLK_SWAPDP DN_DL_L_1 | CLK_SWAPDP DN_DL_L_0 | DATA_SWAPD PDN_DL_L_1 | DATA_SWAPD PDN_DL_L_0 | CLK_SWAPDP DN_CL_L   |
| R/W                  | R/W                   | R/W                   | R/W                  | R/W                  | R/W                   | R/W                   | R/W                  |
| 0h                   | 0h                    | 0h                    | 0h                   | 0h                   | 0h                    | 0h                    | 0h                   |

## Table 14-19358. K3\_DPHY\_WRAP\_REGS\_LANE Register Field Descriptions

| Bit   | Field            | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|-------|------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31    | RXCLKACTIVEHSCLK | R      | 0h      | Receiver high speed clock active: Driven active when the receiver high speed clock is active. 1'b0: Receiver high speed clock not active, 1'b1: Receiver high speed clock active Reset Source: rst_n                                                                                                                                                                                                                                                                                                                                                                                                 |
| 30    | CMN_READY        | R      | 0h      | Common ready indication: Indicates the completion of the startup process of the common module. Once this signal is driven active, the PMA lanes may be released from reset. 1'b0 : Indicates that the startup process for the common components is not complete. This will be the case for both the power on reset sequence, and when the common is transitioning into and out of the low power modes. 1'b1: Indicates that the startup process for the common components is complete and the common is ready. Note that this is a function of the PLL being enabled and locked. Reset Source: rst_n |
| 29:27 | RESERVED         | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |

<!-- image -->

## Table 14-19358. K3\_DPHY\_WRAP\_REGS\_LANE Register Field Descriptions (continued)

| Bit   | Field                 | Type   | Reset   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|-------|-----------------------|--------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 26    | PSO_DISABLE           | R/W    | 0h      | Disable power shut off: Disables the ability to switch off the analog switched power islands in the lane when in the ultra low power state. 1'b0: Power islands are switched off and on under the normal control of the escape mode process. 1'b1: Power island shutoff functions disabled, and switched power islands forced to the enabled state. Reset Source: rst_n                                                                                                                                                                                                                                                                                                                                                                                                       |
| 25    | RESERVED              | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| 24    | PSO_CMN               | R/W    | 0h      | Disable power shut off: Power Shutoff signal for CMN 1 : CMN is power OFF 0 : CMN is power ON Reset Source: rst_n                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| 23    | LANE_RSTB_CMN         | R/W    | 0h      | SW reset for CMN. 0:asserted 1:released Reset Source: rst_n                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| 22:16 | PSM_CLOCK_FREQ        | R/W    | 0h      | PMA state machine clock frequency divider control: This signal specifies a divider value used to create an internal divided clock that is a function of the psm_clock clock. This signal must be driven with a value such that the frequency of the divided clock is 1 MHz. In the case where it is not possible for the divided clock to be exactly 1 MHz, a value should be selected that results in the clock frequency being the closest to 1 MHz. The following specifies the divider settings that the values of this signal correspond to. # 8'h00 : Reserved # 8'h01 : Div 1 # 8'h02 : Div 2 # 8'h03 : Div 3 # 8'h04 : Div 4 ... # 8'hFF : Div 255 Note: PSM clock has a maximum frequency of 100 MHz. values beyond 100 should not be programmed Reset Source: rst_n |
| 15:12 | RESERVED              | NONE   | 0h      | Reserved                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| 11:9  | IPCONFIG_CMN          | R/W    | 0h      | This signal decides which clock lane acts as initiator clock lane to all data lanes. Needed only for RX IP. Bit[2]: Reserved CASE {Bit[1],Bit[0]}: 00: Left RX clk lane provides clock to all left and right data lanes. 01: Left RX clk lane provides clock to all right data lanes, Right RX clk lane provides clock to all left data lanes. 10: Right RX clk lane provides clock to all right data lanes, Left RX clk lane provides clock to all left data lanes. 11: Right RX clk lane provides clock to all left and right data lanes. Reset Source: rst_n                                                                                                                                                                                                               |
| 8     | CLK_SWAPDPDN_DL_L_ 3  | R/W    | 0h      | Swap DP and DN: When enabled, the rx_p and rx_m differential pins will be swapped. 1'b0: Not swapped 1'b1: Swapped Reset Source: rst_n                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 7     | CLK_SWAPDPDN_DL_L_ 2  | R/W    | 0h      | Swap DP and DN: When enabled, the rx_p and rx_m differential pins will be swapped. 1'b0: Not swapped 1'b1: Swapped Reset Source: rst_n                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 6     | DATA_SWAPDPDN_DL_L _3 | R/W    | 0h      | Swap DP and DN: When enabled, the rx_p and rx_m differential pins will be swapped. 1'b0: Not swapped 1'b1: Swapped Reset Source: rst_n                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 5     | DATA_SWAPDPDN_DL_L _2 | R/W    | 0h      | Swap DP and DN: When enabled, the rx_p and rx_m differential pins will be swapped. 1'b0: Not swapped 1'b1: Swapped Reset Source: rst_n                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 4     | CLK_SWAPDPDN_DL_L_ 1  | R/W    | 0h      | Swap DP and DN: When enabled, the rx_p and rx_m differential pins will be swapped. 1'b0: Not swapped 1'b1: Swapped Reset Source: rst_n                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 3     | CLK_SWAPDPDN_DL_L_ 0  | R/W    | 0h      | Swap DP and DN: When enabled, the rx_p and rx_m differential pins will be swapped. 1'b0: Not swapped 1'b1: Swapped Reset Source: rst_n                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |