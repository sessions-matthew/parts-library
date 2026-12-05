<!-- image -->

## 14.1.8 cbass\_ipcss

cbass\_ipcss

14.1.8.1 cbass\_ipcss Summaries

cbass\_ipcss Summaries

Table 14-3064. CBASS\_IPCSS\_ERR Registers, Base Address=0023 0000h, Length=1024

| Offset   |   Length | Register Name                             | CBASS_IPCSS0 Physical Address   |
|----------|----------|-------------------------------------------|---------------------------------|
| 0h       |       32 | CBASS_IPCSS_ERR_PID                       | 0023 0000h                      |
| 4h       |       32 | CBASS_IPCSS_ERR_DESTINATION_ID            | 0023 0004h                      |
| 24h      |       32 | CBASS_IPCSS_ERR_EXCEPTION_LOGGING_HEADER0 | 0023 0024h                      |
| 28h      |       32 | CBASS_IPCSS_ERR_EXCEPTION_LOGGING_HEADER1 | 0023 0028h                      |
| 2Ch      |       32 | CBASS_IPCSS_ERR_EXCEPTION_LOGGING_DATA0   | 0023 002Ch                      |
| 30h      |       32 | CBASS_IPCSS_ERR_EXCEPTION_LOGGING_DATA1   | 0023 0030h                      |
| 34h      |       32 | CBASS_IPCSS_ERR_EXCEPTION_LOGGING_DATA2   | 0023 0034h                      |
| 38h      |       32 | CBASS_IPCSS_ERR_EXCEPTION_LOGGING_DATA3   | 0023 0038h                      |
| 50h      |       32 | CBASS_IPCSS_ERR_ERR_INTR_RAW_STAT         | 0023 0050h                      |
| 54h      |       32 | CBASS_IPCSS_ERR_ERR_INTR_ENABLED_STAT     | 0023 0054h                      |
| 58h      |       32 | CBASS_IPCSS_ERR_ERR_INTR_ENABLE_SET       | 0023 0058h                      |
| 5Ch      |       32 | CBASS_IPCSS_ERR_ERR_INTR_ENABLE_CLR       | 0023 005Ch                      |
| 60h      |       32 | CBASS_IPCSS_ERR_EOI                       | 0023 0060h                      |

## Table 14-3065. CBASS\_IPCSS\_FW Registers, Base Address=4502 8000h, Length=2048

| Offset   |   Length | Register Name                                                               | CBASS_IPCSS0 Physical Address   |
|----------|----------|-----------------------------------------------------------------------------|---------------------------------|
| 0h       |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_0_CONTROL         | 4502 8000h                      |
| 4h       |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_0_PERMISSION_0    | 4502 8004h                      |
| 8h       |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_0_PERMISSION_1    | 4502 8008h                      |
| Ch       |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_0_PERMISSION_2    | 4502 800Ch                      |
| 10h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_0_START_ADDRESS_L | 4502 8010h                      |
| 14h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_0_START_ADDRESS_H | 4502 8014h                      |
| 18h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_0_END_ADDRESS_L   | 4502 8018h                      |
| 1Ch      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_0_END_ADDRESS_H   | 4502 801Ch                      |
| 20h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_1_CONTROL         | 4502 8020h                      |
| 24h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_1_PERMISSION_0    | 4502 8024h                      |
| 28h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_1_PERMISSION_1    | 4502 8028h                      |
| 2Ch      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_1_PERMISSION_2    | 4502 802Ch                      |
| 30h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_1_START_ADDRESS_L | 4502 8030h                      |

<!-- image -->

## Table 14-3065. CBASS\_IPCSS\_FW Registers, Base Address=4502 8000h, Length=2048 (continued)

| Offset   |   Length | Register Name                                                               | CBASS_IPCSS0 Physical Address   |
|----------|----------|-----------------------------------------------------------------------------|---------------------------------|
| 34h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_1_START_ADDRESS_H | 4502 8034h                      |
| 38h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_1_END_ADDRESS_L   | 4502 8038h                      |
| 3Ch      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_1_END_ADDRESS_H   | 4502 803Ch                      |
| 40h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_2_CONTROL         | 4502 8040h                      |
| 44h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_2_PERMISSION_0    | 4502 8044h                      |
| 48h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_2_PERMISSION_1    | 4502 8048h                      |
| 4Ch      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_2_PERMISSION_2    | 4502 804Ch                      |
| 50h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_2_START_ADDRESS_L | 4502 8050h                      |
| 54h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_2_START_ADDRESS_H | 4502 8054h                      |
| 58h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_2_END_ADDRESS_L   | 4502 8058h                      |
| 5Ch      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_2_END_ADDRESS_H   | 4502 805Ch                      |
| 60h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_3_CONTROL         | 4502 8060h                      |
| 64h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_3_PERMISSION_0    | 4502 8064h                      |
| 68h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_3_PERMISSION_1    | 4502 8068h                      |
| 6Ch      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_3_PERMISSION_2    | 4502 806Ch                      |
| 70h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_3_START_ADDRESS_L | 4502 8070h                      |
| 74h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_3_START_ADDRESS_H | 4502 8074h                      |
| 78h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_3_END_ADDRESS_L   | 4502 8078h                      |
| 7Ch      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_3_END_ADDRESS_H   | 4502 807Ch                      |
| 80h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_4_CONTROL         | 4502 8080h                      |
| 84h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_4_PERMISSION_0    | 4502 8084h                      |
| 88h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_4_PERMISSION_1    | 4502 8088h                      |
| 8Ch      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_4_PERMISSION_2    | 4502 808Ch                      |
| 90h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_4_START_ADDRESS_L | 4502 8090h                      |
| 94h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_4_START_ADDRESS_H | 4502 8094h                      |
| 98h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_4_END_ADDRESS_L   | 4502 8098h                      |

<!-- image -->

## Table 14-3065. CBASS\_IPCSS\_FW Registers, Base Address=4502 8000h, Length=2048 (continued)

| Offset   |   Length | Register Name                                                               | CBASS_IPCSS0 Physical Address   |
|----------|----------|-----------------------------------------------------------------------------|---------------------------------|
| 9Ch      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_4_END_ADDRESS_H   | 4502 809Ch                      |
| A0h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_5_CONTROL         | 4502 80A0h                      |
| A4h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_5_PERMISSION_0    | 4502 80A4h                      |
| A8h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_5_PERMISSION_1    | 4502 80A8h                      |
| ACh      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_5_PERMISSION_2    | 4502 80ACh                      |
| B0h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_5_START_ADDRESS_L | 4502 80B0h                      |
| B4h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_5_START_ADDRESS_H | 4502 80B4h                      |
| B8h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_5_END_ADDRESS_L   | 4502 80B8h                      |
| BCh      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_5_END_ADDRESS_H   | 4502 80BCh                      |
| C0h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_6_CONTROL         | 4502 80C0h                      |
| C4h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_6_PERMISSION_0    | 4502 80C4h                      |
| C8h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_6_PERMISSION_1    | 4502 80C8h                      |
| CCh      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_6_PERMISSION_2    | 4502 80CCh                      |
| D0h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_6_START_ADDRESS_L | 4502 80D0h                      |
| D4h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_6_START_ADDRESS_H | 4502 80D4h                      |
| D8h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_6_END_ADDRESS_L   | 4502 80D8h                      |
| DCh      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_6_END_ADDRESS_H   | 4502 80DCh                      |
| E0h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_7_CONTROL         | 4502 80E0h                      |
| E4h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_7_PERMISSION_0    | 4502 80E4h                      |
| E8h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_7_PERMISSION_1    | 4502 80E8h                      |
| ECh      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_7_PERMISSION_2    | 4502 80ECh                      |
| F0h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_7_START_ADDRESS_L | 4502 80F0h                      |
| F4h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_7_START_ADDRESS_H | 4502 80F4h                      |
| F8h      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_7_END_ADDRESS_L   | 4502 80F8h                      |
| FCh      |       32 | CBASS_IPCSS_FW_IDMSS_AM62_MAIN_0_IPCSS_VBM _DST_FW_REGION_7_END_ADDRESS_H   | 4502 80FCh                      |
| 400h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_0_CONTROL        | 4502 8400h                      |

<!-- image -->

## Table 14-3065. CBASS\_IPCSS\_FW Registers, Base Address=4502 8000h, Length=2048 (continued)

| Offset   |   Length | Register Name                                                                | CBASS_IPCSS0 Physical Address   |
|----------|----------|------------------------------------------------------------------------------|---------------------------------|
| 404h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_0_PERMISSION_0    | 4502 8404h                      |
| 408h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_0_PERMISSION_1    | 4502 8408h                      |
| 40Ch     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_0_PERMISSION_2    | 4502 840Ch                      |
| 410h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_0_START_ADDRESS_L | 4502 8410h                      |
| 414h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_0_START_ADDRESS_H | 4502 8414h                      |
| 418h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_0_END_ADDRESS_L   | 4502 8418h                      |
| 41Ch     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_0_END_ADDRESS_H   | 4502 841Ch                      |
| 420h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_1_CONTROL         | 4502 8420h                      |
| 424h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_1_PERMISSION_0    | 4502 8424h                      |
| 428h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_1_PERMISSION_1    | 4502 8428h                      |
| 42Ch     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_1_PERMISSION_2    | 4502 842Ch                      |
| 430h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_1_START_ADDRESS_L | 4502 8430h                      |
| 434h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_1_START_ADDRESS_H | 4502 8434h                      |
| 438h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_1_END_ADDRESS_L   | 4502 8438h                      |
| 43Ch     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_1_END_ADDRESS_H   | 4502 843Ch                      |
| 440h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_2_CONTROL         | 4502 8440h                      |
| 444h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_2_PERMISSION_0    | 4502 8444h                      |
| 448h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_2_PERMISSION_1    | 4502 8448h                      |
| 44Ch     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_2_PERMISSION_2    | 4502 844Ch                      |
| 450h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_2_START_ADDRESS_L | 4502 8450h                      |
| 454h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_2_START_ADDRESS_H | 4502 8454h                      |
| 458h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_2_END_ADDRESS_L   | 4502 8458h                      |
| 45Ch     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_2_END_ADDRESS_H   | 4502 845Ch                      |
| 460h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_3_CONTROL         | 4502 8460h                      |
| 464h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_3_PERMISSION_0    | 4502 8464h                      |
| 468h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_3_PERMISSION_1    | 4502 8468h                      |

<!-- image -->

## Table 14-3065. CBASS\_IPCSS\_FW Registers, Base Address=4502 8000h, Length=2048 (continued)

| Offset   |   Length | Register Name                                                                | CBASS_IPCSS0 Physical Address   |
|----------|----------|------------------------------------------------------------------------------|---------------------------------|
| 46Ch     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_3_PERMISSION_2    | 4502 846Ch                      |
| 470h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_3_START_ADDRESS_L | 4502 8470h                      |
| 474h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_3_START_ADDRESS_H | 4502 8474h                      |
| 478h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_3_END_ADDRESS_L   | 4502 8478h                      |
| 47Ch     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_3_END_ADDRESS_H   | 4502 847Ch                      |
| 480h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_4_CONTROL         | 4502 8480h                      |
| 484h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_4_PERMISSION_0    | 4502 8484h                      |
| 488h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_4_PERMISSION_1    | 4502 8488h                      |
| 48Ch     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_4_PERMISSION_2    | 4502 848Ch                      |
| 490h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_4_START_ADDRESS_L | 4502 8490h                      |
| 494h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_4_START_ADDRESS_H | 4502 8494h                      |
| 498h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_4_END_ADDRESS_L   | 4502 8498h                      |
| 49Ch     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_4_END_ADDRESS_H   | 4502 849Ch                      |
| 4A0h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_5_CONTROL         | 4502 84A0h                      |
| 4A4h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_5_PERMISSION_0    | 4502 84A4h                      |
| 4A8h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_5_PERMISSION_1    | 4502 84A8h                      |
| 4ACh     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_5_PERMISSION_2    | 4502 84ACh                      |
| 4B0h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_5_START_ADDRESS_L | 4502 84B0h                      |
| 4B4h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_5_START_ADDRESS_H | 4502 84B4h                      |
| 4B8h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_5_END_ADDRESS_L   | 4502 84B8h                      |
| 4BCh     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_5_END_ADDRESS_H   | 4502 84BCh                      |
| 4C0h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_6_CONTROL         | 4502 84C0h                      |
| 4C4h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_6_PERMISSION_0    | 4502 84C4h                      |
| 4C8h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_6_PERMISSION_1    | 4502 84C8h                      |
| 4CCh     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_6_PERMISSION_2    | 4502 84CCh                      |
| 4D0h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_6_START_ADDRESS_L | 4502 84D0h                      |

<!-- image -->

## Table 14-3065. CBASS\_IPCSS\_FW Registers, Base Address=4502 8000h, Length=2048 (continued)

| Offset   |   Length | Register Name                                                                | CBASS_IPCSS0 Physical Address   |
|----------|----------|------------------------------------------------------------------------------|---------------------------------|
| 4D4h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_6_START_ADDRESS_H | 4502 84D4h                      |
| 4D8h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_6_END_ADDRESS_L   | 4502 84D8h                      |
| 4DCh     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_6_END_ADDRESS_H   | 4502 84DCh                      |
| 4E0h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_7_CONTROL         | 4502 84E0h                      |
| 4E4h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_7_PERMISSION_0    | 4502 84E4h                      |
| 4E8h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_7_PERMISSION_1    | 4502 84E8h                      |
| 4ECh     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_7_PERMISSION_2    | 4502 84ECh                      |
| 4F0h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_7_START_ADDRESS_L | 4502 84F0h                      |
| 4F4h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_7_START_ADDRESS_H | 4502 84F4h                      |
| 4F8h     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_7_END_ADDRESS_L   | 4502 84F8h                      |
| 4FCh     |       32 | CBASS_IPCSS_FW_ISA3SS_AM62_MAIN_0_IPCSS_VB M_DST_FW_REGION_7_END_ADDRESS_H   | 4502 84FCh                      |

Table 14-3066. CBASS\_IPCSS\_GLB Registers, Base Address=45B0 1000h, Length=1024

| Offset   |   Length | Register Name                             | CBASS_IPCSS0 Physical Address   |
|----------|----------|-------------------------------------------|---------------------------------|
| 0h       |       32 | CBASS_IPCSS_GLB_PID                       | 45B0 1000h                      |
| 4h       |       32 | CBASS_IPCSS_GLB_DESTINATION_ID            | 45B0 1004h                      |
| 20h      |       32 | CBASS_IPCSS_GLB_EXCEPTION_LOGGING_CONTROL | 45B0 1020h                      |
| 24h      |       32 | CBASS_IPCSS_GLB_EXCEPTION_LOGGING_HEADER0 | 45B0 1024h                      |
| 28h      |       32 | CBASS_IPCSS_GLB_EXCEPTION_LOGGING_HEADER1 | 45B0 1028h                      |
| 2Ch      |       32 | CBASS_IPCSS_GLB_EXCEPTION_LOGGING_DATA0   | 45B0 102Ch                      |
| 30h      |       32 | CBASS_IPCSS_GLB_EXCEPTION_LOGGING_DATA1   | 45B0 1030h                      |
| 34h      |       32 | CBASS_IPCSS_GLB_EXCEPTION_LOGGING_DATA2   | 45B0 1034h                      |
| 38h      |       32 | CBASS_IPCSS_GLB_EXCEPTION_LOGGING_DATA3   | 45B0 1038h                      |
| 40h      |       32 | CBASS_IPCSS_GLB_EXCEPTION_PEND_SET        | 45B0 1040h                      |
| 44h      |       32 | CBASS_IPCSS_GLB_EXCEPTION_PEND_CLEAR      | 45B0 1044h                      |

14.1.8.2 cbass\_ipcss Registers

cbass\_ipcss Registers

<!-- image -->

## 14.1.8.2.1 CBASS\_IPCSS\_ERR\_PID Register

## 14.1.8.2.1.1 CBASS\_IPCSS\_ERR\_PID Register (Offset = 0h) [reset = 66000102h]

The Revision Register contains the major and minor revisions for the module.

Return to Summary Table

Table 14-3067. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 0023 0000h         |

## Figure 14-1522. CBASS\_IPCSS\_ERR\_PID Name Register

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

## Table 14-3068. CBASS\_IPCSS\_ERR\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                               |
|-------|---------|--------|---------|-------------------------------------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | PID register scheme Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n                           |
| 29:28 | BU      | R      | 2h      | Business Unit: 10 = Processors Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n                |
| 27:16 | FUNC    | R      | 600h    | Module ID Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n                                     |
| 15:11 | RTL     | R      | 0h      | RTL revision. Will vary depending on release. Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n |
| 10:8  | MAJOR   | R      | 1h      | Major revision Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n                                |
| 7:6   | CUSTOM  | R      | 0h      | Custom Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n                                        |
| 5:0   | MINOR   | R      | 2h      | Minor revision Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n                                |

## 14.1.8.2.2 CBASS\_IPCSS\_ERR\_DESTINATION\_ID Register

## 14.1.8.2.2.1 CBASS\_IPCSS\_ERR\_DESTINATION\_ID Register (Offset = 4h) [reset = 0h]

The Destination ID Register defines the destination ID value for error messages.

Return to Summary Table

## Table 14-3069. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 0023 0004h         |

## Figure 14-1523. CBASS\_IPCSS\_ERR\_DESTINATION\_ID Name Register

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

## Table 14-3070. CBASS\_IPCSS\_ERR\_DESTINATION\_ID Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                     |
|-------|----------|--------|---------|-----------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                        |
| 7:0   | DEST_ID  | R/W    | 0h      | The destination ID. Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.1.8.2.3 CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_HEADER0 Register

## 14.1.8.2.3.1 CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_HEADER0 Register (Offset = 24h) [reset = 0h]

The Exception Logging Header 0 Register contains the first word of the header.

Return to Summary Table

## Table 14-3071. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 0023 0024h         |

Figure 14-1524. CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_HEADER0 Name Register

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

## Table 14-3072. CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_HEADER0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                      |
|-------|---------|--------|---------|------------------------------------------------------------------|
| 31:24 | TYPE_F  | R      | 0h      | Type. 7 = CBASS. Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n     |
| 23:8  | SRC_ID  | R      | 0h      | Source ID. Always 0. Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n |
| 7:0   | DEST_ID | R      | 0h      | Destination ID. Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n      |

## 14.1.8.2.4 CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_HEADER1 Register

## 14.1.8.2.4.1 CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_HEADER1 Register (Offset = 28h) [reset = 0h]

The Exception Logging Header 1 Register contains the second word of the header.

Return to Summary Table

## Table 14-3073. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 0023 0028h         |

Figure 14-1525. CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_HEADER1 Name Register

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

## Table 14-3074. CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_HEADER1 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                               |
|-------|----------|--------|---------|---------------------------------------------------------------------------|
| 31:24 | GROUP    | R      | 0h      | Group. Always 0. Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n              |
| 23:16 | CODE     | R      | 0h      | Code. 0 = CBASS decode error. Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n |
| 15:0  | RESERVED | NONE   | 0h      | Reserved                                                                  |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.8.2.5 CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_DATA0 Register

## 14.1.8.2.5.1 CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_DATA0 Register (Offset = 2Ch) [reset = 0h]

The Exception Logging Data 0 Register contains the first word of the data.

Return to Summary Table

## Table 14-3075. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 0023 002Ch         |

Figure 14-1526. CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_DATA0 Name Register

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

## Table 14-3076. CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_DATA0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                        |
|-------|---------|--------|---------|--------------------------------------------------------------------|
| 31:0  | ADDR_L  | R      | 0h      | Address lower 32 bits. Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n |

## 14.1.8.2.6 CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_DATA1 Register

## 14.1.8.2.6.1 CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_DATA1 Register (Offset = 30h) [reset = 0h]

The Exception Logging Data 1 Register contains the second word of the data.

Return to Summary Table

## Table 14-3077. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 0023 0030h         |

Figure 14-1527. CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_DATA1 Name Register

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

## Table 14-3078. CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_DATA1 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                        |
|-------|----------|--------|---------|--------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                           |
| 15:0  | ADDR_H   | R      | 0h      | Address upper 16 bits. Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.8.2.7 CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_DATA2 Register

## 14.1.8.2.7.1 CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_DATA2 Register (Offset = 34h) [reset = 0h]

The Exception Logging Data 2 Register contains the third word of the data.

Return to Summary Table

Table 14-3079. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 0023 0034h         |

Figure 14-1528. CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_DATA2 Name Register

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

## Table 14-3080. CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_DATA2 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                            |
|-------|-----------|--------|---------|--------------------------------------------------------|
| 31:28 | RESERVED  | NONE   | 0h      | Reserved                                               |
| 27:16 | ROUTEID   | R      | 0h      | Route ID. Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n  |
| 15:14 | RESERVED  | NONE   | 0h      | Reserved                                               |
| 13    | WRITE     | R      | 0h      | Write. Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n     |
| 12    | READ      | R      | 0h      | Read. Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n      |
| 11    | DEBUG     | R      | 0h      | Debug. Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n     |
| 10    | CACHEABLE | R      | 0h      | Cacheable. Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n |
| 9     | PRIV      | R      | 0h      | Priv. Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n      |
| 8     | SECURE    | R      | 0h      | Secure. Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n    |

<!-- image -->

## Table 14-3080. CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_DATA2 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                          |
|-------|---------|--------|---------|------------------------------------------------------|
| 7:0   | PRIV_ID | R      | 0h      | Priv ID. Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n |

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.8.2.8 CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_DATA3 Register

## 14.1.8.2.8.1 CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_DATA3 Register (Offset = 38h) [reset = 0h]

The Exception Logging Data 3 Register contains the fourth word of the data.

Return to Summary Table

## Table 14-3081. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 0023 0038h         |

Figure 14-1529. CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_DATA3 Name Register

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

## Table 14-3082. CBASS\_IPCSS\_ERR\_EXCEPTION\_LOGGING\_DATA3 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                             |
|-------|----------|--------|---------|---------------------------------------------------------|
| 31:10 | RESERVED | NONE   | 0h      | Reserved                                                |
| 9:0   | BYTECNT  | R      | 0h      | Byte count. Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n |

## 14.1.8.2.9 CBASS\_IPCSS\_ERR\_ERR\_INTR\_RAW\_STAT Register

## 14.1.8.2.9.1 CBASS\_IPCSS\_ERR\_ERR\_INTR\_RAW\_STAT Register (Offset = 50h) [reset = 0h]

Global Interrupt Raw Status Register

Return to Summary Table

## Table 14-3083. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 0023 0050h         |

Figure 14-1530. CBASS\_IPCSS\_ERR\_ERR\_INTR\_RAW\_STAT Name Register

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

## Table 14-3084. CBASS\_IPCSS\_ERR\_ERR\_INTR\_RAW\_STAT Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                        |
|-------|----------|--------|---------|--------------------------------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                                           |
| 0     | INTR     | R/W1TS | 0h      | Level Interrupt status Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

## 14.1.8.2.10 CBASS\_IPCSS\_ERR\_ERR\_INTR\_ENABLED\_STAT Register

## 14.1.8.2.10.1 CBASS\_IPCSS\_ERR\_ERR\_INTR\_ENABLED\_STAT Register (Offset = 54h) [reset = 0h]

Global Interrupt Enabled Status Register

Return to Summary Table

## Table 14-3085. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 0023 0054h         |

## Figure 14-1531. CBASS\_IPCSS\_ERR\_ERR\_INTR\_ENABLED\_STAT Name Register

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

## Table 14-3086. CBASS\_IPCSS\_ERR\_ERR\_INTR\_ENABLED\_STAT Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                |
|-------|--------------|--------|---------|----------------------------------------------------------------------------|
| 31:1  | RESERVED     | NONE   | 0h      | Reserved                                                                   |
| 0     | ENABLED_INTR | R/W1TC | 0h      | Level Enabled Interrupt status Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n |

## 14.1.8.2.11 CBASS\_IPCSS\_ERR\_ERR\_INTR\_ENABLE\_SET Register

## 14.1.8.2.11.1 CBASS\_IPCSS\_ERR\_ERR\_INTR\_ENABLE\_SET Register (Offset = 58h) [reset = 0h]

Interrupt Enable Set Register

Return to Summary Table

## Table 14-3087. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 0023 0058h         |

## Figure 14-1532. CBASS\_IPCSS\_ERR\_ERR\_INTR\_ENABLE\_SET Name Register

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

## Table 14-3088. CBASS\_IPCSS\_ERR\_ERR\_INTR\_ENABLE\_SET Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                               |
|-------|-----------------|--------|---------|---------------------------------------------------------------------------|
| 31:1  | RESERVED        | NONE   | 0h      | Reserved                                                                  |
| 0     | INTR_ENABLE_SET | R/W1TS | 0h      | Interrupt Enable Set Register Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.1.8.2.12 CBASS\_IPCSS\_ERR\_ERR\_INTR\_ENABLE\_CLR Register

## 14.1.8.2.12.1 CBASS\_IPCSS\_ERR\_ERR\_INTR\_ENABLE\_CLR Register (Offset = 5Ch) [reset = 0h]

Interrupt Enable Clear Register

Return to Summary Table

## Table 14-3089. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 0023 005Ch         |

Figure 14-1533. CBASS\_IPCSS\_ERR\_ERR\_INTR\_ENABLE\_CLR Name Register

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

## Table 14-3090. CBASS\_IPCSS\_ERR\_ERR\_INTR\_ENABLE\_CLR Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                 |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------|
| 31:1  | RESERVED        | NONE   | 0h      | Reserved                                                                    |
| 0     | INTR_ENABLE_CLR | R/W1TC | 0h      | Interrupt Enable Clear Register Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n |

## 14.1.8.2.13 CBASS\_IPCSS\_ERR\_EOI Register

## 14.1.8.2.13.1 CBASS\_IPCSS\_ERR\_EOI Register (Offset = 60h) [reset = 0h]

EOI Register

Return to Summary Table

## Table 14-3091. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 0023 0060h         |

## Figure 14-1534. CBASS\_IPCSS\_ERR\_EOI Name Register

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

## Table 14-3092. CBASS\_IPCSS\_ERR\_EOI Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                              |
|-------|----------|--------|---------|----------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                 |
| 15:0  | EOI_WR   | R/W    | 0h      | EOI Register Reset Source: SCRM_64b_clk2_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

14.1.8.2.14 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_CONTROL Register

## 14.1.8.2.14.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_CONTROL Register (Offset = 0h) [reset = 0h]

The FW Region 0 Control Register defines the control fields for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 0 firewall.

Return to Summary Table

Table 14-3093. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8000h         |

Figure 14-1535. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_CONTROL Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25         | 24         |
|----------|----------|----------|----------|----------|----------|------------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 23       | 22       | 21       | 20       | 19       | 18       | 17         | 16         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 15       | 14       | 13       | 12       | 11       | 10       | 9          | 8          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | CACHE_MODE | BACKGROUND |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 7        | 6        | 5        | 4        | 3        | 2        | 1          | 0          |
| RESERVED | RESERVED | RESERVED | LOCK     |          | ENABLE   | ENABLE     | ENABLE     |
| NONE     | NONE     | NONE     | R/W1TS   |          | R/W      | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       |          | 0h       | 0h         | 0h         |

## Table 14-3094. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                      |

Table 14-3095. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8004h         |

Figure 14-1536. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_0 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3096. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.15 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_0 Register

## 14.1.8.2.15.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_0 Register

## (Offset = 4h) [reset = 0h]

The FW Region 0 Permission 0 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 0 firewall.

Return to Summary Table

<!-- image -->

## Table 14-3096.

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3097. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8008h         |

Figure 14-1537. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_1 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3098. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.16 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_1 Register

## 14.1.8.2.16.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_1 Register

## (Offset = 8h) [reset = 0h]

The FW Region 0 Permission 1 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 0 firewall.

Return to Summary Table

<!-- image -->

## Table 14-3098.

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3099. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 800Ch         |

Figure 14-1538. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_2 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3100. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.17 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_2 Register

## 14.1.8.2.17.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_2 Register

## (Offset = Ch) [reset = 0h]

The FW Region 0 Permission 2 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 0 firewall.

Return to Summary Table

<!-- image -->

## Table 14-3100.

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3101. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8010h         |

Figure 14-1539.

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_START\_ADDRESS\_L Name Register

| 31              | 30              | 29                         | 28                     | 27              | 26              | 25              | 24              |
|-----------------|-----------------|----------------------------|------------------------|-----------------|-----------------|-----------------|-----------------|
| START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L            | START_ADDRESS_L        | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L |
| 22              | 22              | 22                         | 22                     | 22              | 22              | 22              | 22              |
| 21              | 21              | 21                         | 21                     | 21              | 21              | 21              | 21              |
| 23 20 15        | 19              | 18                         | 17                     | 16              | START_ADDRESS_L | R/W 4D000h 14   | 13              |
| 12              | 12              | 12                         | 12                     | 12              | 12              | 12              | 12              |
| 11              | 11              | 11                         | 11                     | 11              | 11              | 11              | 11              |
| 10              | 10              | 10                         | 10                     | 10              | 10              | 10              | 10              |
| 9               | 8 3             | START_ADDRESS_L R/W 4D000h | START_ADDRESS_LSB R 0h | 7               | 6               | 5               | 4 0             |
|                 |                 |                            |                        | 2               | 2               | 2               | 2               |
|                 |                 |                            |                        | 1               | 1               | 1               | 1               |
|                 |                 |                            |                        | 0h              | 0h              | 0h              | 0h              |

Table 14-3102. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 4D000h  | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

<!-- image -->

14.1.8.2.18 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_START\_ADDRESS\_L Register

## 14.1.8.2.18.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_START\_ADDRESS\_L Register (Offset = 10h) [reset = 4D000000h]

The FW Region 0 Start Address Low Register defines the start address bits 31 to 0 for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 0 firewall.

Return to Summary Table

<!-- image -->

14.1.8.2.19 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_START\_ADDRESS\_H Register

## 14.1.8.2.19.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_START\_ADDRESS\_H Register (Offset = 14h) [reset = 0h]

The FW Region 0 Start Address High Register defines the start address bits 47 to 32 for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 0 firewall.

Return to Summary Table

Table 14-3103. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8014h         |

## Figure 14-1540. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_START\_ADDRESS\_H

## Name Register

Table 14-3104. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_START\_ADDRESS\_H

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

## Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                  |
|-------|-----------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32.                 |
|       |                 |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

Table 14-3105. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8018h         |

Figure 14-1541. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_END\_ADDRESS\_L Name Register

Table 14-3106. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_END\_ADDRESS\_L

| 31            | 30            | 29            | 28                     | 27            | 26            | 25            | 24            |
|---------------|---------------|---------------|------------------------|---------------|---------------|---------------|---------------|
| END_ADDRESS_L | END_ADDRESS_L | END_ADDRESS_L | END_ADDRESS_L          | END_ADDRESS_L | END_ADDRESS_L | END_ADDRESS_L | END_ADDRESS_L |
| 22            | 22            | 22            | 22                     | 22            | 22            | 22            | 22            |
| 21            | 21            | 21            | 21                     | 21            | 21            | 21            | 21            |
| 23 20 15      | 19            | 18            | 17                     | 16            | END_ADDRESS_L | R/W 4D07Fh 14 | 13            |
| 12            | 12            | 12            | 12                     | 12            | 12            | 12            | 12            |
| 11            | 11            | 11            | 11                     | 11            | 11            | 11            | 11            |
| 10            | 10            | 10            | 10                     | 10            | 10            | 10            | 10            |
| 9 R/W 4D07Fh  | 8 3           | END_ADDRESS_L | END_ADDRESS_LSB R FFFh | 7             | 6             | 5             | 4 0           |
|               |               |               |                        |               | 2             | 2             | 2             |
|               |               |               |                        |               | 1             | 1             | 1             |
|               |               |               |                        |               | FFFh          | FFFh          | FFFh          |

## Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 4D07Fh  | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

<!-- image -->

14.1.8.2.20 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_END\_ADDRESS\_L Register

## 14.1.8.2.20.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_END\_ADDRESS\_L Register (Offset = 18h) [reset = 4D07FFFFh]

The FW Region 0 End Address Low Register defines the end address bits 31 to 0 to include for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 0 firewall.

Return to Summary Table www.ti.com

<!-- image -->

14.1.8.2.21 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_END\_ADDRESS\_H Register

14.1.8.2.21.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_END\_ADDRESS\_H Register (Offset = 1Ch) [reset = 0h]

The FW Region 0 End Address High Register defines the end address bits 47 to 32 to include for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 0 firewall.

Return to Summary Table

Table 14-3107. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 801Ch         |

Figure 14-1542. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_END\_ADDRESS\_H Name Register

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

Table 14-3108. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |
|       |               |        |         | Reset Source: domain_default_rst_mod_g_rst_n       |

Table 14-3109. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8020h         |

Figure 14-1543. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_CONTROL Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25         | 24         |
|----------|----------|----------|----------|----------|----------|------------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 23       | 22       | 21       | 20       | 19       | 18       | 17         | 16         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 15       | 14       | 13       | 12       | 11       | 10       | 9          | 8          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | CACHE_MODE | BACKGROUND |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 7        | 6        | 5        | 4        | 3        | 2        | 1          | 0          |
| RESERVED | RESERVED | RESERVED | LOCK     |          | ENABLE   | ENABLE     |            |
| NONE     | NONE     | NONE     | R/W1TS   |          | R/W      | R/W        |            |
| 0h       | 0h       | 0h       | 0h       |          | 0h       | 0h         |            |

## Table 14-3110. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                      |

<!-- image -->

14.1.8.2.22 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_CONTROL Register

## 14.1.8.2.22.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_CONTROL Register (Offset = 20h) [reset = 0h]

The FW Region 1 Control Register defines the control fields for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 1 firewall.

Return to Summary Table

<!-- image -->

14.1.8.2.23 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_0 Register

## 14.1.8.2.23.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_0 Register (Offset = 24h) [reset = 0h]

The FW Region 1 Permission 0 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 1 firewall.

Return to Summary Table

Table 14-3111. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8024h         |

Figure 14-1544. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_0 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3112. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

## Table 14-3112.

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

<!-- image -->

14.1.8.2.24 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_1 Register

## 14.1.8.2.24.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_1 Register (Offset = 28h) [reset = 0h]

The FW Region 1 Permission 1 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 1 firewall.

Return to Summary Table

Table 14-3113. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8028h         |

Figure 14-1545. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_1 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3114. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

## Table 14-3114. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

14.1.8.2.25 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_2 Register

## 14.1.8.2.25.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_2 Register (Offset = 2Ch) [reset = 0h]

The FW Region 1 Permission 2 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 1 firewall.

Return to Summary Table

Table 14-3115. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 802Ch         |

Figure 14-1546. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_2 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3116. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

## Table 14-3116. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.26 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_START\_ADDRESS\_L Register

## 14.1.8.2.26.1

CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_START\_ADDRESS\_L Register (Offset = 30h) [reset = 0h]

The FW Region 1 Start Address Low Register defines the start address bits 31 to 0 for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 1 firewall.

Return to Summary Table

Table 14-3117. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8030h         |

Figure 14-1547. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_START\_ADDRESS\_L Name Register

| 31              | 30              | 29                     | 28                     | 27              | 26              | 25              | 24              |
|-----------------|-----------------|------------------------|------------------------|-----------------|-----------------|-----------------|-----------------|
| START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L        | START_ADDRESS_L        | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L |
| 22              | 22              | 22                     | 22                     | 22              | 22              | 22              | 22              |
| 21              | 21              | 21                     | 21                     | 21              | 21              | 21              | 21              |
| 23 20 15        | 19              | 18                     | 17                     | 16              | START_ADDRESS_L | R/W 0h 14       | 13              |
| 12              | 12              | 12                     | 12                     | 12              | 12              | 12              | 12              |
| 11              | 11              | 11                     | 11                     | 11              | 11              | 11              | 11              |
| 10              | 10              | 10                     | 10                     | 10              | 10              | 10              | 10              |
| 9               | 8 3             | START_ADDRESS_L R/W 0h | START_ADDRESS_LSB R 0h | 7               | 6               | 5               | 4 0             |
|                 |                 |                        |                        | 2               | 2               | 2               | 2               |
|                 |                 |                        |                        | 1               | 1               | 1               | 1               |
|                 |                 |                        |                        | 0h              | 0h              | 0h              | 0h              |

Table 14-3118. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

Table 14-3119. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8034h         |

## Figure 14-1548. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_START\_ADDRESS\_H

## Name Register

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

## Table 14-3120. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                  |
|-------|-----------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32.                 |
|       |                 |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

14.1.8.2.27 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_START\_ADDRESS\_H Register

## 14.1.8.2.27.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_START\_ADDRESS\_H Register (Offset = 34h) [reset = 0h]

The FW Region 1 Start Address High Register defines the start address bits 47 to 32 for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 1 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.28 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_END\_ADDRESS\_L Register

## 14.1.8.2.28.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_END\_ADDRESS\_L Register (Offset = 38h) [reset = FFFh]

The FW Region 1 End Address Low Register defines the end address bits 31 to 0 to include for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 1 firewall.

Return to Summary Table

Table 14-3121. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8038h         |

Figure 14-1549. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_END\_ADDRESS\_L Name Register

Table 14-3122. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_END\_ADDRESS\_L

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
|               |               |               |                        |               | 2             | 2             | 2             |
|               |               |               |                        |               | 1             | 1             | 1             |
|               |               |               |                        |               | FFFh          | FFFh          | FFFh          |

## Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

Table 14-3123. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 803Ch         |

Figure 14-1550. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_END\_ADDRESS\_H Name Register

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

Table 14-3124. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |
|       |               |        |         | Reset Source: domain_default_rst_mod_g_rst_n       |

<!-- image -->

14.1.8.2.29 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_END\_ADDRESS\_H Register

## 14.1.8.2.29.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_END\_ADDRESS\_H Register (Offset = 3Ch) [reset = 0h]

The FW Region 1 End Address High Register defines the end address bits 47 to 32 to include for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 1 firewall.

Return to Summary Table

<!-- image -->

14.1.8.2.30 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_CONTROL Register

## 14.1.8.2.30.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_CONTROL Register (Offset = 40h) [reset = 0h]

The FW Region 2 Control Register defines the control fields for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 2 firewall.

Return to Summary Table

Table 14-3125. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8040h         |

Figure 14-1551. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_CONTROL Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25         | 24         |
|----------|----------|----------|----------|----------|----------|------------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 23       | 22       | 21       | 20       | 19       | 18       | 17         | 16         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 15       | 14       | 13       | 12       | 11       | 10       | 9          | 8          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | CACHE_MODE | BACKGROUND |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 7        | 6        | 5        | 4        | 3        | 2        | 1          | 0          |
| RESERVED | RESERVED | RESERVED | LOCK     |          | ENABLE   | ENABLE     | ENABLE     |
| NONE     | NONE     | NONE     | R/W1TS   |          | R/W      | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       |          | 0h       | 0h         | 0h         |

## Table 14-3126. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                      |

Table 14-3127. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8044h         |

Figure 14-1552. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_0 Name

## Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3128. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.31 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_0 Register

## 14.1.8.2.31.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_0 Register

## (Offset = 44h) [reset = 0h]

The FW Region 2 Permission 0 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 2 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-3128.

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3129. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8048h         |

Figure 14-1553. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_1 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3130. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.32 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_1 Register

## 14.1.8.2.32.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_1 Register

## (Offset = 48h) [reset = 0h]

The FW Region 2 Permission 1 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 2 firewall.

Return to Summary Table

<!-- image -->

## Table 14-3130.

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3131. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 804Ch         |

Figure 14-1554. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_2 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3132. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.33 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_2 Register

## 14.1.8.2.33.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_2 Register

## (Offset = 4Ch) [reset = 0h]

The FW Region 2 Permission 2 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 2 firewall.

Return to Summary Table

<!-- image -->

## Table 14-3132.

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3133. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8050h         |

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_START\_ADDRESS\_L

Figure 14-1555. Name Register

| 31              | 30              | 29                     | 28                     | 27              | 26              | 25              | 24              |
|-----------------|-----------------|------------------------|------------------------|-----------------|-----------------|-----------------|-----------------|
| START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L        | START_ADDRESS_L        | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L |
| 22              | 22              | 22                     | 22                     | 22              | 22              | 22              | 22              |
| 21              | 21              | 21                     | 21                     | 21              | 21              | 21              | 21              |
| 23 20 15        | 19              | 18                     | 17                     | 16              | START_ADDRESS_L | R/W 0h 14       | 13              |
| 12              | 12              | 12                     | 12                     | 12              | 12              | 12              | 12              |
| 11              | 11              | 11                     | 11                     | 11              | 11              | 11              | 11              |
| 10              | 10              | 10                     | 10                     | 10              | 10              | 10              | 10              |
| 9               | 8 3             | START_ADDRESS_L R/W 0h | START_ADDRESS_LSB R 0h | 7               | 6               | 5               | 4 0             |
|                 |                 |                        |                        | 2               | 2               | 2               | 2               |
|                 |                 |                        |                        | 1               | 1               | 1               | 1               |
|                 |                 |                        |                        | 0h              | 0h              | 0h              | 0h              |

Table 14-3134. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

<!-- image -->

14.1.8.2.34 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_START\_ADDRESS\_L Register

## 14.1.8.2.34.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_START\_ADDRESS\_L Register (Offset = 50h) [reset = 0h]

The FW Region 2 Start Address Low Register defines the start address bits 31 to 0 for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 2 firewall.

Return to Summary Table

<!-- image -->

14.1.8.2.35 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_START\_ADDRESS\_H Register

## 14.1.8.2.35.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_START\_ADDRESS\_H Register (Offset = 54h) [reset = 0h]

The FW Region 2 Start Address High Register defines the start address bits 47 to 32 for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 2 firewall.

Return to Summary Table

Table 14-3135. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8054h         |

## Figure 14-1556. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_START\_ADDRESS\_H

## Name Register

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

Table 14-3136. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                  |
|-------|-----------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32.                 |
|       |                 |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

Table 14-3137. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8058h         |

Figure 14-1557. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_END\_ADDRESS\_L Name

Register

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
|               |               |               |                        |               | 2             | 2             | 2             |
|               |               |               |                        |               | 1             | 1             | 1             |
|               |               |               |                        |               | FFFh          | FFFh          | FFFh          |

Table 14-3138. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_END\_ADDRESS\_L

## Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

<!-- image -->

14.1.8.2.36 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_END\_ADDRESS\_L Register

## 14.1.8.2.36.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_END\_ADDRESS\_L Register (Offset = 58h) [reset = FFFh]

The FW Region 2 End Address Low Register defines the end address bits 31 to 0 to include for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 2 firewall.

Return to Summary Table www.ti.com

<!-- image -->

14.1.8.2.37 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_END\_ADDRESS\_H Register

## 14.1.8.2.37.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_END\_ADDRESS\_H Register (Offset = 5Ch) [reset = 0h]

The FW Region 2 End Address High Register defines the end address bits 47 to 32 to include for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 2 firewall.

Return to Summary Table

Table 14-3139. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 805Ch         |

Figure 14-1558. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_END\_ADDRESS\_H Name Register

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

Table 14-3140. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |
|       |               |        |         | Reset Source: domain_default_rst_mod_g_rst_n       |

Table 14-3141. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8060h         |

Figure 14-1559. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_CONTROL Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25         | 24         |
|----------|----------|----------|----------|----------|----------|------------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 23       | 22       | 21       | 20       | 19       | 18       | 17         | 16         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 15       | 14       | 13       | 12       | 11       | 10       | 9          | 8          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | CACHE_MODE | BACKGROUND |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 7        | 6        | 5        | 4        | 3        | 2        | 1          | 0          |
| RESERVED | RESERVED | RESERVED | LOCK     |          | ENABLE   | ENABLE     |            |
| NONE     | NONE     | NONE     | R/W1TS   |          | R/W      | R/W        |            |
| 0h       | 0h       | 0h       | 0h       |          | 0h       | 0h         |            |

## Table 14-3142. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                      |

<!-- image -->

14.1.8.2.38 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_CONTROL Register

## 14.1.8.2.38.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_CONTROL Register (Offset = 60h) [reset = 0h]

The FW Region 3 Control Register defines the control fields for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 3 firewall.

Return to Summary Table

<!-- image -->

14.1.8.2.39 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_0 Register

## 14.1.8.2.39.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_0 Register

## (Offset = 64h) [reset = 0h]

The FW Region 3 Permission 0 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 3 firewall.

Return to Summary Table

Table 14-3143. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8064h         |

Figure 14-1560. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_0 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3144. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

## Table 14-3144.

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

<!-- image -->

14.1.8.2.40 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_1 Register

## 14.1.8.2.40.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_1 Register

## (Offset = 68h) [reset = 0h]

The FW Region 3 Permission 1 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 3 firewall.

Return to Summary Table

Table 14-3145. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8068h         |

Figure 14-1561. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_1 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3146. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

## Table 14-3146. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

14.1.8.2.41 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_2 Register

## 14.1.8.2.41.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_2 Register (Offset = 6Ch) [reset = 0h]

The FW Region 3 Permission 2 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 3 firewall.

Return to Summary Table

Table 14-3147. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 806Ch         |

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_2 Name

Figure 14-1562. Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3148. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

## Table 14-3148. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.42 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_START\_ADDRESS\_L Register

## 14.1.8.2.42.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_START\_ADDRESS\_L Register (Offset = 70h) [reset = 0h]

The FW Region 3 Start Address Low Register defines the start address bits 31 to 0 for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 3 firewall.

Return to Summary Table

Table 14-3149. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8070h         |

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_START\_ADDRESS\_L

Figure 14-1563. Name Register

| 31              | 30              | 29                     | 28                     | 27              | 26              | 25              | 24              |
|-----------------|-----------------|------------------------|------------------------|-----------------|-----------------|-----------------|-----------------|
| START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L        | START_ADDRESS_L        | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L |
| 22              | 22              | 22                     | 22                     | 22              | 22              | 22              | 22              |
| 21              | 21              | 21                     | 21                     | 21              | 21              | 21              | 21              |
| 23 20 15        | 19              | 18                     | 17                     | 16              | START_ADDRESS_L | R/W 0h 14       | 13              |
| 12              | 12              | 12                     | 12                     | 12              | 12              | 12              | 12              |
| 11              | 11              | 11                     | 11                     | 11              | 11              | 11              | 11              |
| 10              | 10              | 10                     | 10                     | 10              | 10              | 10              | 10              |
| 9               | 8 3             | START_ADDRESS_L R/W 0h | START_ADDRESS_LSB R 0h | 7               | 6               | 5               | 4 0             |
|                 |                 |                        |                        | 2               | 2               | 2               | 2               |
|                 |                 |                        |                        | 1               | 1               | 1               | 1               |
|                 |                 |                        |                        | 0h              | 0h              | 0h              | 0h              |

Table 14-3150. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

Table 14-3151. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8074h         |

## Figure 14-1564. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_START\_ADDRESS\_H

## Name Register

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

Table 14-3152. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                  |
|-------|-----------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32.                 |
|       |                 |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

14.1.8.2.43 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_START\_ADDRESS\_H Register

## 14.1.8.2.43.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_START\_ADDRESS\_H Register (Offset = 74h) [reset = 0h]

The FW Region 3 Start Address High Register defines the start address bits 47 to 32 for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 3 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.44 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_END\_ADDRESS\_L Register

## 14.1.8.2.44.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_END\_ADDRESS\_L Register (Offset = 78h) [reset = FFFh]

The FW Region 3 End Address Low Register defines the end address bits 31 to 0 to include for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 3 firewall.

Return to Summary Table

Table 14-3153. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8078h         |

CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_END\_ADDRESS\_L Name

Figure 14-1565. Register

Table 14-3154. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_END\_ADDRESS\_L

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
|               |               |               |                        |               | 2             | 2             | 2             |
|               |               |               |                        |               | 1             | 1             | 1             |
|               |               |               |                        |               | FFFh          | FFFh          | FFFh          |

## Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

Table 14-3155. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 807Ch         |

Figure 14-1566. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_END\_ADDRESS\_H Name Register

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

Table 14-3156. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |
|       |               |        |         | Reset Source: domain_default_rst_mod_g_rst_n       |

<!-- image -->

14.1.8.2.45 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_END\_ADDRESS\_H Register

## 14.1.8.2.45.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_END\_ADDRESS\_H Register (Offset = 7Ch) [reset = 0h]

The FW Region 3 End Address High Register defines the end address bits 47 to 32 to include for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 3 firewall.

Return to Summary Table

<!-- image -->

14.1.8.2.46 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_CONTROL Register

## 14.1.8.2.46.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_CONTROL Register (Offset = 80h) [reset = 0h]

The FW Region 4 Control Register defines the control fields for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 4 firewall.

Return to Summary Table

Table 14-3157. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8080h         |

Figure 14-1567. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_CONTROL Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25         | 24         |
|----------|----------|----------|----------|----------|----------|------------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 23       | 22       | 21       | 20       | 19       | 18       | 17         | 16         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 15       | 14       | 13       | 12       | 11       | 10       | 9          | 8          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | CACHE_MODE | BACKGROUND |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 7        | 6        | 5        | 4        | 3        | 2        | 1          | 0          |
| RESERVED | RESERVED | RESERVED | LOCK     |          | ENABLE   | ENABLE     | ENABLE     |
| NONE     | NONE     | NONE     | R/W1TS   |          | R/W      | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       |          | 0h       | 0h         | 0h         |

## Table 14-3158. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                      |

Table 14-3159. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8084h         |

Figure 14-1568. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_0 Name

## Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_0 Register

Table 14-3160. Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.47 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_0 Register

## 14.1.8.2.47.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_0 Register

## (Offset = 84h) [reset = 0h]

The FW Region 4 Permission 0 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 4 firewall.

Return to Summary Table

<!-- image -->

## Table 14-3160.

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3161. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8088h         |

Figure 14-1569. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_1 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3162. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.48 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_1 Register

## 14.1.8.2.48.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_1 Register (Offset = 88h) [reset = 0h]

The FW Region 4 Permission 1 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 4 firewall.

Return to Summary Table

<!-- image -->

## Table 14-3162.

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3163. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 808Ch         |

Figure 14-1570. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_2 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3164. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.49 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_2 Register

## 14.1.8.2.49.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_2 Register (Offset = 8Ch) [reset = 0h]

The FW Region 4 Permission 2 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 4 firewall.

Return to Summary Table

<!-- image -->

## Table 14-3164.

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3165. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8090h         |

Figure 14-1571. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_START\_ADDRESS\_L Name Register

| 31              | 30              | 29                     | 28                     | 27              | 26              | 25              | 24              |
|-----------------|-----------------|------------------------|------------------------|-----------------|-----------------|-----------------|-----------------|
| START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L        | START_ADDRESS_L        | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L |
| 22              | 22              | 22                     | 22                     | 22              | 22              | 22              | 22              |
| 21              | 21              | 21                     | 21                     | 21              | 21              | 21              | 21              |
| 23 20 15        | 19              | 18                     | 17                     | 16              | START_ADDRESS_L | R/W 0h 14       | 13              |
| 12              | 12              | 12                     | 12                     | 12              | 12              | 12              | 12              |
| 11              | 11              | 11                     | 11                     | 11              | 11              | 11              | 11              |
| 10              | 10              | 10                     | 10                     | 10              | 10              | 10              | 10              |
| 9               | 8 3             | START_ADDRESS_L R/W 0h | START_ADDRESS_LSB R 0h | 7               | 6               | 5               | 4 0             |
|                 |                 |                        |                        | 2               | 2               | 2               | 2               |
|                 |                 |                        |                        | 1               | 1               | 1               | 1               |
|                 |                 |                        |                        | 0h              | 0h              | 0h              | 0h              |

Table 14-3166. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

<!-- image -->

14.1.8.2.50 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_START\_ADDRESS\_L Register

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_START\_ADDRESS\_L

## 14.1.8.2.50.1 Register (Offset = 90h) [reset = 0h]

The FW Region 4 Start Address Low Register defines the start address bits 31 to 0 for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 4 firewall.

Return to Summary Table

<!-- image -->

14.1.8.2.51 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_START\_ADDRESS\_H Register

## 14.1.8.2.51.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_START\_ADDRESS\_H Register (Offset = 94h) [reset = 0h]

The FW Region 4 Start Address High Register defines the start address bits 47 to 32 for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 4 firewall.

Return to Summary Table

Table 14-3167. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8094h         |

## Figure 14-1572. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_START\_ADDRESS\_H Name Register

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

## Table 14-3168. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                  |
|-------|-----------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32.                 |
|       |                 |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

Table 14-3169. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8098h         |

Figure 14-1573. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_END\_ADDRESS\_L Name

Register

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
|               |               |               |                        |               | 2             | 2             | 2             |
|               |               |               |                        |               | 1             | 1             | 1             |
|               |               |               |                        |               | FFFh          | FFFh          | FFFh          |

Table 14-3170. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_END\_ADDRESS\_L

## Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

<!-- image -->

14.1.8.2.52 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_END\_ADDRESS\_L Register

## 14.1.8.2.52.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_END\_ADDRESS\_L Register (Offset = 98h) [reset = FFFh]

The FW Region 4 End Address Low Register defines the end address bits 31 to 0 to include for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 4 firewall.

Return to Summary Table www.ti.com

<!-- image -->

14.1.8.2.53 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_END\_ADDRESS\_H Register

## 14.1.8.2.53.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_END\_ADDRESS\_H Register (Offset = 9Ch) [reset = 0h]

The FW Region 4 End Address High Register defines the end address bits 47 to 32 to include for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 4 firewall.

Return to Summary Table

Table 14-3171. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 809Ch         |

Figure 14-1574. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_END\_ADDRESS\_H Name Register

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

Table 14-3172. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |
|       |               |        |         | Reset Source: domain_default_rst_mod_g_rst_n       |

Table 14-3173. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80A0h         |

Figure 14-1575. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_CONTROL Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25         | 24         |
|----------|----------|----------|----------|----------|----------|------------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 23       | 22       | 21       | 20       | 19       | 18       | 17         | 16         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 15       | 14       | 13       | 12       | 11       | 10       | 9          | 8          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | CACHE_MODE | BACKGROUND |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 7        | 6        | 5        | 4        | 3        | 2        | 1          | 0          |
| RESERVED | RESERVED | RESERVED | LOCK     |          | ENABLE   | ENABLE     |            |
| NONE     | NONE     | NONE     | R/W1TS   |          | R/W      | R/W        |            |
| 0h       | 0h       | 0h       | 0h       |          | 0h       | 0h         |            |

## Table 14-3174. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                      |

<!-- image -->

14.1.8.2.54 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_CONTROL Register

## 14.1.8.2.54.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_CONTROL Register (Offset = A0h) [reset = 0h]

The FW Region 5 Control Register defines the control fields for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 5 firewall.

Return to Summary Table

<!-- image -->

14.1.8.2.55 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_0 Register

## 14.1.8.2.55.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_0 Register (Offset = A4h) [reset = 0h]

The FW Region 5 Permission 0 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 5 firewall.

Return to Summary Table

Table 14-3175. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80A4h         |

Figure 14-1576. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_0 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3176. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

## Table 14-3176. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

14.1.8.2.56 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_1 Register

## 14.1.8.2.56.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_1 Register

## (Offset = A8h) [reset = 0h]

The FW Region 5 Permission 1 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 5 firewall.

Return to Summary Table

Table 14-3177. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80A8h         |

Figure 14-1577. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_1 Name

## Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3178. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

## Table 14-3178. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

14.1.8.2.57 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_2 Register

14.1.8.2.57.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_2 Register (Offset = ACh) [reset = 0h]

The FW Region 5 Permission 2 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 5 firewall.

Return to Summary Table

Table 14-3179. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80ACh         |

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_2 Name

Figure 14-1578. Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3180. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

## Table 14-3180. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.58 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_START\_ADDRESS\_L Register

## 14.1.8.2.58.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_START\_ADDRESS\_L Register (Offset = B0h) [reset = 0h]

The FW Region 5 Start Address Low Register defines the start address bits 31 to 0 for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 5 firewall.

Return to Summary Table

Table 14-3181. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80B0h         |

Figure 14-1579. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_START\_ADDRESS\_L Name Register

| 31              | 30              | 29                     | 28                     | 27              | 26              | 25              | 24              |
|-----------------|-----------------|------------------------|------------------------|-----------------|-----------------|-----------------|-----------------|
| START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L        | START_ADDRESS_L        | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L |
| 22              | 22              | 22                     | 22                     | 22              | 22              | 22              | 22              |
| 21              | 21              | 21                     | 21                     | 21              | 21              | 21              | 21              |
| 23 20 15        | 19              | 18                     | 17                     | 16              | START_ADDRESS_L | R/W 0h 14       | 13              |
| 12              | 12              | 12                     | 12                     | 12              | 12              | 12              | 12              |
| 11              | 11              | 11                     | 11                     | 11              | 11              | 11              | 11              |
| 10              | 10              | 10                     | 10                     | 10              | 10              | 10              | 10              |
| 9               | 8 3             | START_ADDRESS_L R/W 0h | START_ADDRESS_LSB R 0h | 7               | 6               | 5               | 4 0             |
|                 |                 |                        |                        | 2               | 2               | 2               | 2               |
|                 |                 |                        |                        | 1               | 1               | 1               | 1               |
|                 |                 |                        |                        | 0h              | 0h              | 0h              | 0h              |

Table 14-3182. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

Table 14-3183. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80B4h         |

## Figure 14-1580. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_START\_ADDRESS\_H Name Register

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

Table 14-3184. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                  |
|-------|-----------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32.                 |
|       |                 |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

14.1.8.2.59 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_START\_ADDRESS\_H Register

## 14.1.8.2.59.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_START\_ADDRESS\_H Register (Offset = B4h) [reset = 0h]

The FW Region 5 Start Address High Register defines the start address bits 47 to 32 for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 5 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.60 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_END\_ADDRESS\_L Register

## 14.1.8.2.60.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_END\_ADDRESS\_L Register (Offset = B8h) [reset = FFFh]

The FW Region 5 End Address Low Register defines the end address bits 31 to 0 to include for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 5 firewall.

Return to Summary Table

Table 14-3185. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80B8h         |

CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_END\_ADDRESS\_L Name

Figure 14-1581. Register

Table 14-3186. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_END\_ADDRESS\_L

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
|               |               |               |                        |               | 2             | 2             | 2             |
|               |               |               |                        |               | 1             | 1             | 1             |
|               |               |               |                        |               | FFFh          | FFFh          | FFFh          |

## Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

Table 14-3187. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80BCh         |

Figure 14-1582. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_END\_ADDRESS\_H Name Register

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

Table 14-3188. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |
|       |               |        |         | Reset Source: domain_default_rst_mod_g_rst_n       |

<!-- image -->

14.1.8.2.61 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_END\_ADDRESS\_H Register

## 14.1.8.2.61.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_END\_ADDRESS\_H Register (Offset = BCh) [reset = 0h]

The FW Region 5 End Address High Register defines the end address bits 47 to 32 to include for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 5 firewall.

Return to Summary Table

<!-- image -->

14.1.8.2.62 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_CONTROL Register

## 14.1.8.2.62.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_CONTROL Register (Offset = C0h) [reset = 0h]

The FW Region 6 Control Register defines the control fields for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 6 firewall.

Return to Summary Table

Table 14-3189. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80C0h         |

Figure 14-1583. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_CONTROL Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25         | 24         |
|----------|----------|----------|----------|----------|----------|------------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 23       | 22       | 21       | 20       | 19       | 18       | 17         | 16         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 15       | 14       | 13       | 12       | 11       | 10       | 9          | 8          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | CACHE_MODE | BACKGROUND |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 7        | 6        | 5        | 4        | 3        | 2        | 1          | 0          |
| RESERVED | RESERVED | RESERVED | LOCK     |          | ENABLE   | ENABLE     | ENABLE     |
| NONE     | NONE     | NONE     | R/W1TS   |          | R/W      | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       |          | 0h       | 0h         | 0h         |

## Table 14-3190. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                      |

Table 14-3191. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80C4h         |

Figure 14-1584. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_0 Name

## Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3192. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.63 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_0 Register

## 14.1.8.2.63.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_0 Register

## (Offset = C4h) [reset = 0h]

The FW Region 6 Permission 0 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 6 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-3192.

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3193. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80C8h         |

Figure 14-1585. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_1 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3194. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.64 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_1 Register

## 14.1.8.2.64.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_1 Register

## (Offset = C8h) [reset = 0h]

The FW Region 6 Permission 1 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 6 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-3194.

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3195. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80CCh         |

Figure 14-1586. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_2 Name

## Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3196. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.65 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_2 Register

## 14.1.8.2.65.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_2 Register

## (Offset = CCh) [reset = 0h]

The FW Region 6 Permission 2 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 6 firewall.

Return to Summary Table

<!-- image -->

## Table 14-3196.

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3197. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80D0h         |

Figure 14-1587. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_START\_ADDRESS\_L Name Register

| 31              | 30              | 29                     | 28                     | 27              | 26              | 25              | 24              |
|-----------------|-----------------|------------------------|------------------------|-----------------|-----------------|-----------------|-----------------|
| START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L        | START_ADDRESS_L        | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L |
| 22              | 22              | 22                     | 22                     | 22              | 22              | 22              | 22              |
| 21              | 21              | 21                     | 21                     | 21              | 21              | 21              | 21              |
| 23 20 15        | 19              | 18                     | 17                     | 16              | START_ADDRESS_L | R/W 0h 14       | 13              |
| 12              | 12              | 12                     | 12                     | 12              | 12              | 12              | 12              |
| 11              | 11              | 11                     | 11                     | 11              | 11              | 11              | 11              |
| 10              | 10              | 10                     | 10                     | 10              | 10              | 10              | 10              |
| 9               | 8 3             | START_ADDRESS_L R/W 0h | START_ADDRESS_LSB R 0h | 7               | 6               | 5               | 4 0             |
|                 |                 |                        |                        | 2               | 2               | 2               | 2               |
|                 |                 |                        |                        | 1               | 1               | 1               | 1               |
|                 |                 |                        |                        | 0h              | 0h              | 0h              | 0h              |

Table 14-3198. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

<!-- image -->

14.1.8.2.66 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_START\_ADDRESS\_L Register

## 14.1.8.2.66.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_START\_ADDRESS\_L Register (Offset = D0h) [reset = 0h]

The FW Region 6 Start Address Low Register defines the start address bits 31 to 0 for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 6 firewall.

Return to Summary Table

<!-- image -->

14.1.8.2.67 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_START\_ADDRESS\_H Register

## 14.1.8.2.67.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_START\_ADDRESS\_H Register (Offset = D4h) [reset = 0h]

The FW Region 6 Start Address High Register defines the start address bits 47 to 32 for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 6 firewall.

Return to Summary Table

Table 14-3199. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80D4h         |

## Figure 14-1588.

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_START\_ADDRESS\_H Name Register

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

## Table 14-3200. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                  |
|-------|-----------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32.                 |
|       |                 |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

Table 14-3201. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80D8h         |

Figure 14-1589.

CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_END\_ADDRESS\_L Name Register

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
|               |               |               |                        |               | 2             | 2             | 2             |
|               |               |               |                        |               | 1             | 1             | 1             |
|               |               |               |                        |               | FFFh          | FFFh          | FFFh          |

Table 14-3202. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_END\_ADDRESS\_L

## Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

<!-- image -->

14.1.8.2.68 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_END\_ADDRESS\_L Register

## 14.1.8.2.68.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_END\_ADDRESS\_L Register (Offset = D8h) [reset = FFFh]

The FW Region 6 End Address Low Register defines the end address bits 31 to 0 to include for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 6 firewall.

Return to Summary Table www.ti.com

<!-- image -->

14.1.8.2.69 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_END\_ADDRESS\_H Register

## 14.1.8.2.69.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_END\_ADDRESS\_H Register (Offset = DCh) [reset = 0h]

The FW Region 6 End Address High Register defines the end address bits 47 to 32 to include for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 6 firewall.

Return to Summary Table

Table 14-3203. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80DCh         |

Figure 14-1590. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_END\_ADDRESS\_H Name Register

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

Table 14-3204. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |
|       |               |        |         | Reset Source: domain_default_rst_mod_g_rst_n       |

Table 14-3205. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80E0h         |

Figure 14-1591. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_CONTROL Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25         | 24         |
|----------|----------|----------|----------|----------|----------|------------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 23       | 22       | 21       | 20       | 19       | 18       | 17         | 16         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 15       | 14       | 13       | 12       | 11       | 10       | 9          | 8          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | CACHE_MODE | BACKGROUND |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 7        | 6        | 5        | 4        | 3        | 2        | 1          | 0          |
| RESERVED | RESERVED | RESERVED | LOCK     |          | ENABLE   | ENABLE     |            |
| NONE     | NONE     | NONE     | R/W1TS   |          | R/W      | R/W        |            |
| 0h       | 0h       | 0h       | 0h       |          | 0h       | 0h         |            |

## Table 14-3206. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                      |

<!-- image -->

14.1.8.2.70 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_CONTROL Register

## 14.1.8.2.70.1 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_CONTROL Register (Offset = E0h) [reset = 0h]

The FW Region 7 Control Register defines the control fields for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 7 firewall.

Return to Summary Table

<!-- image -->

14.1.8.2.71 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_0 Register

## 14.1.8.2.71.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_0 Register (Offset = E4h) [reset = 0h]

The FW Region 7 Permission 0 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 7 firewall.

Return to Summary Table

Table 14-3207. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80E4h         |

Figure 14-1592.

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_0 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3208. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

## Table 14-3208. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

14.1.8.2.72 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_1 Register

## 14.1.8.2.72.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_1 Register (Offset = E8h) [reset = 0h]

The FW Region 7 Permission 1 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 7 firewall.

Return to Summary Table

Table 14-3209. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80E8h         |

Figure 14-1593. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_1 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3210. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

## Table 14-3210. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

14.1.8.2.73 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_2 Register

## 14.1.8.2.73.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_2 Register (Offset = ECh) [reset = 0h]

The FW Region 7 Permission 2 Register defines the permissions for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 7 firewall.

Return to Summary Table

Table 14-3211. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80ECh         |

Figure 14-1594. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_2 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3212. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

## Table 14-3212. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.74 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_START\_ADDRESS\_L Register

## 14.1.8.2.74.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_START\_ADDRESS\_L Register (Offset = F0h) [reset = 0h]

The FW Region 7 Start Address Low Register defines the start address bits 31 to 0 for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 7 firewall.

Return to Summary Table

Table 14-3213. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80F0h         |

Figure 14-1595. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_START\_ADDRESS\_L Name Register

| 31              | 30              | 29                     | 28                     | 27              | 26              | 25              | 24              |
|-----------------|-----------------|------------------------|------------------------|-----------------|-----------------|-----------------|-----------------|
| START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L        | START_ADDRESS_L        | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L |
| 22              | 22              | 22                     | 22                     | 22              | 22              | 22              | 22              |
| 21              | 21              | 21                     | 21                     | 21              | 21              | 21              | 21              |
| 23 20 15        | 19              | 18                     | 17                     | 16              | START_ADDRESS_L | R/W 0h 14       | 13              |
| 12              | 12              | 12                     | 12                     | 12              | 12              | 12              | 12              |
| 11              | 11              | 11                     | 11                     | 11              | 11              | 11              | 11              |
| 10              | 10              | 10                     | 10                     | 10              | 10              | 10              | 10              |
| 9               | 8 3             | START_ADDRESS_L R/W 0h | START_ADDRESS_LSB R 0h | 7               | 6               | 5               | 4 0             |
|                 |                 |                        |                        | 2               | 2               | 2               | 2               |
|                 |                 |                        |                        | 1               | 1               | 1               | 1               |
|                 |                 |                        |                        | 0h              | 0h              | 0h              | 0h              |

Table 14-3214. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

Table 14-3215. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80F4h         |

## Figure 14-1596. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_START\_ADDRESS\_H Name Register

Table 14-3216. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_START\_ADDRESS\_H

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

## Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                  |
|-------|-----------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32.                 |
|       |                 |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

14.1.8.2.75 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_START\_ADDRESS\_H Register

## 14.1.8.2.75.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_START\_ADDRESS\_H Register (Offset = F4h) [reset = 0h]

The FW Region 7 Start Address High Register defines the start address bits 47 to 32 for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 7 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.76 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_END\_ADDRESS\_L Register

14.1.8.2.76.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_END\_ADDRESS\_L Register (Offset = F8h) [reset = FFFh]

The FW Region 7 End Address Low Register defines the end address bits 31 to 0 to include for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 7 firewall.

Return to Summary Table

Table 14-3217. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80F8h         |

Figure 14-1597. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_END\_ADDRESS\_L Name Register

Table 14-3218. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_END\_ADDRESS\_L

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
|               |               |               |                        |               | 2             | 2             | 2             |
|               |               |               |                        |               | 1             | 1             | 1             |
|               |               |               |                        |               | FFFh          | FFFh          | FFFh          |

## Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

Table 14-3219. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 80FCh         |

Figure 14-1598. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_END\_ADDRESS\_H Name Register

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

Table 14-3220. CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |
|       |               |        |         | Reset Source: domain_default_rst_mod_g_rst_n       |

<!-- image -->

14.1.8.2.77 CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_END\_ADDRESS\_H Register

## 14.1.8.2.77.1

## CBASS\_IPCSS\_FW\_IDMSS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_END\_ADDRESS\_H Register (Offset = FCh) [reset = 0h]

The FW Region 7 End Address High Register defines the end address bits 47 to 32 to include for the target Idmss\_am62\_main\_0.ipcss\_vbm\_dst region 7 firewall.

Return to Summary Table

<!-- image -->

14.1.8.2.78 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_CONTROL Register

## 14.1.8.2.78.1 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_CONTROL Register (Offset = 400h) [reset = 0h]

The FW Region 0 Control Register defines the control fields for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 0 firewall.

Return to Summary Table

Table 14-3221. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8400h         |

Figure 14-1599. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_CONTROL Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25         | 24         |
|----------|----------|----------|----------|----------|----------|------------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 23       | 22       | 21       | 20       | 19       | 18       | 17         | 16         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 15       | 14       | 13       | 12       | 11       | 10       | 9          | 8          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | CACHE_MODE | BACKGROUND |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 7        | 6        | 5        | 4        | 3        | 2        | 1          | 0          |
|          | RESERVED |          | LOCK     |          | ENABLE   | ENABLE     |            |
|          | NONE     |          | R/W1TS   |          | R/W      | R/W        |            |
|          | 0h       |          | 0h       |          | 0h       | 0h         |            |

Table 14-3222. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                      |

Table 14-3223. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8404h         |

Figure 14-1600. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_0 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3224. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.79 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_0 Register

## 14.1.8.2.79.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_0 Register (Offset = 404h) [reset = 0h]

The FW Region 0 Permission 0 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 0 firewall.

Return to Summary Table

<!-- image -->

## Table 14-3224.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3225. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8408h         |

Figure 14-1601. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_1 Name Register

Table 14-3226.

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.80 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_1 Register

## 14.1.8.2.80.1 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_1 Register

## (Offset = 408h) [reset = 0h]

The FW Region 0 Permission 1 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 0 firewall.

Return to Summary Table

<!-- image -->

## Table 14-3226.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3227. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 840Ch         |

Figure 14-1602. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_2 Name

## Register

Table 14-3228. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_2 Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

## Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.81 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_2 Register

## 14.1.8.2.81.1 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_2 Register

## (Offset = 40Ch) [reset = 0h]

The FW Region 0 Permission 2 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 0 firewall.

Return to Summary Table

<!-- image -->

## Table 14-3228.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3229. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8410h         |

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_START\_ADDRESS\_L

Figure 14-1603. Name Register

| 31              | 30              | 29                         | 28                     | 27              | 26              | 25              | 24              |
|-----------------|-----------------|----------------------------|------------------------|-----------------|-----------------|-----------------|-----------------|
| START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L            | START_ADDRESS_L        | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L |
| 22              | 22              | 22                         | 22                     | 22              | 22              | 22              | 22              |
| 21              | 21              | 21                         | 21                     | 21              | 21              | 21              | 21              |
| 23 20 15        | 19              | 18                         | 17                     | 16              | START_ADDRESS_L | R/W 43600h 14   | 13              |
| 12              | 12              | 12                         | 12                     | 12              | 12              | 12              | 12              |
| 11              | 11              | 11                         | 11                     | 11              | 11              | 11              | 11              |
| 10              | 10              | 10                         | 10                     | 10              | 10              | 10              | 10              |
| 9               | 8 3             | START_ADDRESS_L R/W 43600h | START_ADDRESS_LSB R 0h | 7               | 6               | 5               | 4 0             |
|                 |                 |                            |                        | 2               | 2               | 2               | 2               |
|                 |                 |                            |                        | 1               | 1               | 1               | 1               |
|                 |                 |                            |                        | 0h              | 0h              | 0h              | 0h              |

Table 14-3230. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 43600h  | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

<!-- image -->

14.1.8.2.82 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_START\_ADDRESS\_L Register

## 14.1.8.2.82.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_START\_ADDRESS\_L Register (Offset = 410h) [reset = 43600000h]

The FW Region 0 Start Address Low Register defines the start address bits 31 to 0 for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 0 firewall.

Return to Summary Table

<!-- image -->

14.1.8.2.83 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_START\_ADDRESS\_H Register

14.1.8.2.83.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_START\_ADDRESS\_H Register (Offset = 414h) [reset = 0h]

The FW Region 0 Start Address High Register defines the start address bits 47 to 32 for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 0 firewall.

Return to Summary Table

Table 14-3231. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8414h         |

## Figure 14-1604. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_START\_ADDRESS\_H

## Name Register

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

Table 14-3232. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                  |
|-------|-----------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32.                 |
|       |                 |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

Table 14-3233. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8418h         |

Figure 14-1605. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_END\_ADDRESS\_L Name

Register

| 31            | 30            | 29            | 28                     | 27            | 26            | 25            | 24            |
|---------------|---------------|---------------|------------------------|---------------|---------------|---------------|---------------|
| END_ADDRESS_L | END_ADDRESS_L | END_ADDRESS_L | END_ADDRESS_L          | END_ADDRESS_L | END_ADDRESS_L | END_ADDRESS_L | END_ADDRESS_L |
| 22            | 22            | 22            | 22                     | 22            | 22            | 22            | 22            |
| 21            | 21            | 21            | 21                     | 21            | 21            | 21            | 21            |
| 23 20 15      | 19            | 18            | 17                     | 16            | END_ADDRESS_L | R/W 4360Fh 14 | 13            |
| 12            | 12            | 12            | 12                     | 12            | 12            | 12            | 12            |
| 11            | 11            | 11            | 11                     | 11            | 11            | 11            | 11            |
| 10            | 10            | 10            | 10                     | 10            | 10            | 10            | 10            |
| 9 R/W 4360Fh  | 8 3           | END_ADDRESS_L | END_ADDRESS_LSB R FFFh | 7             | 6             | 5             | 4 0           |
|               |               |               |                        |               | 2             | 2             | 2             |
|               |               |               |                        |               | 1             | 1             | 1             |
|               |               |               |                        |               | FFFh          | FFFh          | FFFh          |

Table 14-3234. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 4360Fh  | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

<!-- image -->

14.1.8.2.84 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_END\_ADDRESS\_L Register

## 14.1.8.2.84.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_END\_ADDRESS\_L Register (Offset = 418h) [reset = 4360FFFFh]

The FW Region 0 End Address Low Register defines the end address bits 31 to 0 to include for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 0 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.85 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_END\_ADDRESS\_H Register

14.1.8.2.85.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_END\_ADDRESS\_H Register (Offset = 41Ch) [reset = 0h]

The FW Region 0 End Address High Register defines the end address bits 47 to 32 to include for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 0 firewall.

Return to Summary Table

Table 14-3235. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 841Ch         |

Figure 14-1606. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_END\_ADDRESS\_H Name Register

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

Table 14-3236. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_0\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |
|       |               |        |         | Reset Source: domain_default_rst_mod_g_rst_n       |

Table 14-3237. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8420h         |

Figure 14-1607. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_CONTROL Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25         | 24         |
|----------|----------|----------|----------|----------|----------|------------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 23       | 22       | 21       | 20       | 19       | 18       | 17         | 16         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 15       | 14       | 13       | 12       | 11       | 10       | 9          | 8          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | CACHE_MODE | BACKGROUND |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 7        | 6        | 5        | 4        | 3        | 2        | 1          | 0          |
|          | RESERVED |          | LOCK     |          | ENABLE   | ENABLE     |            |
|          | NONE     |          | R/W1TS   |          | R/W      | R/W        |            |
|          | 0h       |          | 0h       |          | 0h       | 0h         |            |

Table 14-3238. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                      |

<!-- image -->

14.1.8.2.86 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_CONTROL Register

## 14.1.8.2.86.1 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_CONTROL Register (Offset = 420h) [reset = 0h]

The FW Region 1 Control Register defines the control fields for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 1 firewall.

Return to Summary Table

<!-- image -->

14.1.8.2.87 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_0 Register

14.1.8.2.87.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_0 Register (Offset = 424h) [reset = 0h]

The FW Region 1 Permission 0 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 1 firewall.

Return to Summary Table

Table 14-3239. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8424h         |

Figure 14-1608. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_0 Name

## Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_0 Register

Table 14-3240. Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

## Table 14-3240. Field Descriptions (continued)

<!-- image -->

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_0 Register

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

14.1.8.2.88 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_1 Register

## 14.1.8.2.88.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_1 Register (Offset = 428h) [reset = 0h]

The FW Region 1 Permission 1 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 1 firewall.

Return to Summary Table

Table 14-3241. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8428h         |

Figure 14-1609. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_1 Name Register

Table 14-3242.

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

## Table 14-3242. Field Descriptions (continued)

<!-- image -->

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_1 Register

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

14.1.8.2.89 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_2 Register

## 14.1.8.2.89.1 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_2 Register

## (Offset = 42Ch) [reset = 0h]

The FW Region 1 Permission 2 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 1 firewall.

Return to Summary Table

Table 14-3243. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 842Ch         |

Figure 14-1610. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_2 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_2 Register

Table 14-3244. Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

## Table 14-3244. Field Descriptions (continued)

<!-- image -->

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_PERMISSION\_2 Register

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.90 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_START\_ADDRESS\_L Register

## 14.1.8.2.90.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_START\_ADDRESS\_L Register (Offset = 430h) [reset = 0h]

The FW Region 1 Start Address Low Register defines the start address bits 31 to 0 for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 1 firewall.

Return to Summary Table

Table 14-3245. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8430h         |

Figure 14-1611. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_START\_ADDRESS\_L Name Register

| 31              | 30              | 29                     | 28                     | 27              | 26              | 25              | 24              |
|-----------------|-----------------|------------------------|------------------------|-----------------|-----------------|-----------------|-----------------|
| START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L        | START_ADDRESS_L        | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L |
| 22              | 22              | 22                     | 22                     | 22              | 22              | 22              | 22              |
| 21              | 21              | 21                     | 21                     | 21              | 21              | 21              | 21              |
| 23 20 15        | 19              | 18                     | 17                     | 16              | START_ADDRESS_L | R/W 0h 14       | 13              |
| 12              | 12              | 12                     | 12                     | 12              | 12              | 12              | 12              |
| 11              | 11              | 11                     | 11                     | 11              | 11              | 11              | 11              |
| 10              | 10              | 10                     | 10                     | 10              | 10              | 10              | 10              |
| 9               | 8 3             | START_ADDRESS_L R/W 0h | START_ADDRESS_LSB R 0h | 7               | 6               | 5               | 4 0             |
|                 |                 |                        |                        | 2               | 2               | 2               | 2               |
|                 |                 |                        |                        | 1               | 1               | 1               | 1               |
|                 |                 |                        |                        | 0h              | 0h              | 0h              | 0h              |

Table 14-3246. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

Table 14-3247. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8434h         |

## Figure 14-1612.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_START\_ADDRESS\_H Name Register

Table 14-3248. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_START\_ADDRESS\_H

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

## Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                  |
|-------|-----------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32.                 |
|       |                 |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

14.1.8.2.91 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_START\_ADDRESS\_H Register

## 14.1.8.2.91.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_START\_ADDRESS\_H Register (Offset = 434h) [reset = 0h]

The FW Region 1 Start Address High Register defines the start address bits 47 to 32 for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 1 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.92 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_END\_ADDRESS\_L Register

## 14.1.8.2.92.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_END\_ADDRESS\_L Register (Offset = 438h) [reset = FFFh]

The FW Region 1 End Address Low Register defines the end address bits 31 to 0 to include for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 1 firewall.

Return to Summary Table

Table 14-3249. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8438h         |

CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_END\_ADDRESS\_L Name

Figure 14-1613. Register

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
|               |               |               |                        |               | 2             | 2             | 2             |
|               |               |               |                        |               | 1             | 1             | 1             |
|               |               |               |                        |               | FFFh          | FFFh          | FFFh          |

Table 14-3250. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

Table 14-3251. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 843Ch         |

Figure 14-1614. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_END\_ADDRESS\_H Name Register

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

Table 14-3252. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |
|       |               |        |         | Reset Source: domain_default_rst_mod_g_rst_n       |

<!-- image -->

14.1.8.2.93 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_END\_ADDRESS\_H Register

## 14.1.8.2.93.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_1\_END\_ADDRESS\_H Register (Offset = 43Ch) [reset = 0h]

The FW Region 1 End Address High Register defines the end address bits 47 to 32 to include for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 1 firewall.

Return to Summary Table

<!-- image -->

14.1.8.2.94 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_CONTROL Register

## 14.1.8.2.94.1 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_CONTROL Register (Offset = 440h) [reset = 0h]

The FW Region 2 Control Register defines the control fields for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 2 firewall.

Return to Summary Table

Table 14-3253. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8440h         |

Figure 14-1615. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_CONTROL Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25         | 24         |
|----------|----------|----------|----------|----------|----------|------------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 23       | 22       | 21       | 20       | 19       | 18       | 17         | 16         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 15       | 14       | 13       | 12       | 11       | 10       | 9          | 8          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | CACHE_MODE | BACKGROUND |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 7        | 6        | 5        | 4        | 3        | 2        | 1          | 0          |
|          | RESERVED |          | LOCK     |          | ENABLE   | ENABLE     |            |
|          | NONE     |          | R/W1TS   |          | R/W      | R/W        |            |
|          | 0h       |          | 0h       |          | 0h       | 0h         |            |

Table 14-3254. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                      |

Table 14-3255. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8444h         |

Figure 14-1616. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_0 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3256. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.95 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_0 Register

## 14.1.8.2.95.1 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_0 Register

## (Offset = 444h) [reset = 0h]

The FW Region 2 Permission 0 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 2 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-3256.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3257. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8448h         |

Figure 14-1617. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_1 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3258. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.96 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_1 Register

## 14.1.8.2.96.1 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_1 Register

## (Offset = 448h) [reset = 0h]

The FW Region 2 Permission 1 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 2 firewall.

Return to Summary Table

<!-- image -->

## Table 14-3258.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3259. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 844Ch         |

Figure 14-1618. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_2 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_2 Register

Table 14-3260. Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.97 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_2 Register

## 14.1.8.2.97.1 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_2 Register

## (Offset = 44Ch) [reset = 0h]

The FW Region 2 Permission 2 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 2 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-3260.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3261. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8450h         |

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_START\_ADDRESS\_L

Figure 14-1619. Name Register

| 31              | 30              | 29                     | 28                     | 27              | 26              | 25              | 24              |
|-----------------|-----------------|------------------------|------------------------|-----------------|-----------------|-----------------|-----------------|
| START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L        | START_ADDRESS_L        | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L |
| 22              | 22              | 22                     | 22                     | 22              | 22              | 22              | 22              |
| 21              | 21              | 21                     | 21                     | 21              | 21              | 21              | 21              |
| 23 20 15        | 19              | 18                     | 17                     | 16              | START_ADDRESS_L | R/W 0h 14       | 13              |
| 12              | 12              | 12                     | 12                     | 12              | 12              | 12              | 12              |
| 11              | 11              | 11                     | 11                     | 11              | 11              | 11              | 11              |
| 10              | 10              | 10                     | 10                     | 10              | 10              | 10              | 10              |
| 9               | 8 3             | START_ADDRESS_L R/W 0h | START_ADDRESS_LSB R 0h | 7               | 6               | 5               | 4 0             |
|                 |                 |                        |                        | 2               | 2               | 2               | 2               |
|                 |                 |                        |                        | 1               | 1               | 1               | 1               |
|                 |                 |                        |                        | 0h              | 0h              | 0h              | 0h              |

Table 14-3262. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

<!-- image -->

14.1.8.2.98 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_START\_ADDRESS\_L Register

## 14.1.8.2.98.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_START\_ADDRESS\_L Register (Offset = 450h) [reset = 0h]

The FW Region 2 Start Address Low Register defines the start address bits 31 to 0 for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 2 firewall.

Return to Summary Table

<!-- image -->

14.1.8.2.99 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_START\_ADDRESS\_H Register

## 14.1.8.2.99.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_START\_ADDRESS\_H Register (Offset = 454h) [reset = 0h]

The FW Region 2 Start Address High Register defines the start address bits 47 to 32 for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 2 firewall.

Return to Summary Table

Table 14-3263. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8454h         |

## Figure 14-1620. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_START\_ADDRESS\_H

## Name Register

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

## Table 14-3264. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_START\_ADDRESS\_H

## Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                  |
|-------|-----------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32.                 |
|       |                 |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

Table 14-3265. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8458h         |

Figure 14-1621.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_END\_ADDRESS\_L Name Register

Table 14-3266.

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
|               |               |               |                        |               | 2             | 2             | 2             |
|               |               |               |                        |               | 1             | 1             | 1             |
|               |               |               |                        |               | FFFh          | FFFh          | FFFh          |

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

<!-- image -->

14.1.8.2.100 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_END\_ADDRESS\_L Register

## 14.1.8.2.100.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_END\_ADDRESS\_L Register (Offset = 458h) [reset = FFFh]

The FW Region 2 End Address Low Register defines the end address bits 31 to 0 to include for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 2 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.101 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_END\_ADDRESS\_H Register

14.1.8.2.101.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_END\_ADDRESS\_H Register (Offset = 45Ch) [reset = 0h]

The FW Region 2 End Address High Register defines the end address bits 47 to 32 to include for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 2 firewall.

Return to Summary Table

Table 14-3267. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 845Ch         |

Figure 14-1622. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_END\_ADDRESS\_H Name Register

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

Table 14-3268. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_2\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |
|       |               |        |         | Reset Source: domain_default_rst_mod_g_rst_n       |

Table 14-3269. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8460h         |

Figure 14-1623. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_CONTROL Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25         | 24         |
|----------|----------|----------|----------|----------|----------|------------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 23       | 22       | 21       | 20       | 19       | 18       | 17         | 16         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 15       | 14       | 13       | 12       | 11       | 10       | 9          | 8          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | CACHE_MODE | BACKGROUND |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 7        | 6        | 5        | 4        | 3        | 2        | 1          | 0          |
|          | RESERVED |          | LOCK     |          | ENABLE   | ENABLE     |            |
|          | NONE     |          | R/W1TS   |          | R/W      | R/W        |            |
|          | 0h       |          | 0h       |          | 0h       | 0h         |            |

Table 14-3270. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                      |

<!-- image -->

14.1.8.2.102 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_CONTROL Register

## 14.1.8.2.102.1 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_CONTROL Register (Offset = 460h) [reset = 0h]

The FW Region 3 Control Register defines the control fields for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 3 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.103 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_0 Register

14.1.8.2.103.1

CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_0 Register (Offset = 464h) [reset = 0h]

The FW Region 3 Permission 0 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 3 firewall.

Return to Summary Table

Table 14-3271. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8464h         |

Figure 14-1624. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_0 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

## Table 14-3272.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

## Table 14-3272.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.104 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_1 Register

14.1.8.2.104.1

CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_1 Register (Offset = 468h) [reset = 0h]

The FW Region 3 Permission 1 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 3 firewall.

Return to Summary Table

Table 14-3273. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8468h         |

Figure 14-1625. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_1 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

## Table 14-3274. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

## Table 14-3274. Field Descriptions (continued)

<!-- image -->

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_1 Register

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.105 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_2 Register

## 14.1.8.2.105.1

CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_2 Register (Offset = 46Ch) [reset = 0h]

The FW Region 3 Permission 2 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 3 firewall.

Return to Summary Table

Table 14-3275. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 846Ch         |

Figure 14-1626. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_2 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

## Table 14-3276.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

## Table 14-3276. Field Descriptions (continued)

<!-- image -->

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_PERMISSION\_2 Register

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

14.1.8.2.106 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_START\_ADDRESS\_L Register

## 14.1.8.2.106.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_START\_ADDRESS\_L Register (Offset = 470h) [reset = 0h]

The FW Region 3 Start Address Low Register defines the start address bits 31 to 0 for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 3 firewall.

Return to Summary Table

Table 14-3277. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8470h         |

Figure 14-1627.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_START\_ADDRESS\_L Name Register

| 31              | 30              | 29                     | 28                     | 27              | 26              | 25              | 24              |
|-----------------|-----------------|------------------------|------------------------|-----------------|-----------------|-----------------|-----------------|
| START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L        | START_ADDRESS_L        | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L |
| 22              | 22              | 22                     | 22                     | 22              | 22              | 22              | 22              |
| 21              | 21              | 21                     | 21                     | 21              | 21              | 21              | 21              |
| 23 20 15        | 19              | 18                     | 17                     | 16              | START_ADDRESS_L | R/W 0h 14       | 13              |
| 12              | 12              | 12                     | 12                     | 12              | 12              | 12              | 12              |
| 11              | 11              | 11                     | 11                     | 11              | 11              | 11              | 11              |
| 10              | 10              | 10                     | 10                     | 10              | 10              | 10              | 10              |
| 9               | 8 3             | START_ADDRESS_L R/W 0h | START_ADDRESS_LSB R 0h | 7               | 6               | 5               | 4 0             |
|                 |                 |                        |                        | 2               | 2               | 2               | 2               |
|                 |                 |                        |                        | 1               | 1               | 1               | 1               |
|                 |                 |                        |                        | 0h              | 0h              | 0h              | 0h              |

Table 14-3278. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

Table 14-3279. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8474h         |

## Figure 14-1628.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_START\_ADDRESS\_H Name Register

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

## Table 14-3280. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                  |
|-------|-----------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32.                 |
|       |                 |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

14.1.8.2.107 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_START\_ADDRESS\_H Register

## 14.1.8.2.107.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_START\_ADDRESS\_H Register (Offset = 474h) [reset = 0h]

The FW Region 3 Start Address High Register defines the start address bits 47 to 32 for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 3 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.108 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_END\_ADDRESS\_L Register

## 14.1.8.2.108.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_END\_ADDRESS\_L Register (Offset = 478h) [reset = FFFh]

The FW Region 3 End Address Low Register defines the end address bits 31 to 0 to include for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 3 firewall.

Return to Summary Table

Table 14-3281. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8478h         |

Figure 14-1629. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_END\_ADDRESS\_L Name

Register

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
|               |               |               |                        |               | 2             | 2             | 2             |
|               |               |               |                        |               | 1             | 1             | 1             |
|               |               |               |                        |               | FFFh          | FFFh          | FFFh          |

Table 14-3282. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

Table 14-3283. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 847Ch         |

Figure 14-1630. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_END\_ADDRESS\_H Name Register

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

Table 14-3284. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |
|       |               |        |         | Reset Source: domain_default_rst_mod_g_rst_n       |

<!-- image -->

14.1.8.2.109 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_END\_ADDRESS\_H Register

## 14.1.8.2.109.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_3\_END\_ADDRESS\_H Register (Offset = 47Ch) [reset = 0h]

The FW Region 3 End Address High Register defines the end address bits 47 to 32 to include for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 3 firewall.

Return to Summary Table

<!-- image -->

14.1.8.2.110 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_CONTROL Register

## 14.1.8.2.110.1 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_CONTROL Register (Offset = 480h) [reset = 0h]

The FW Region 4 Control Register defines the control fields for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 4 firewall.

Return to Summary Table

Table 14-3285. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8480h         |

Figure 14-1631. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_CONTROL Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25         | 24         |
|----------|----------|----------|----------|----------|----------|------------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 23       | 22       | 21       | 20       | 19       | 18       | 17         | 16         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 15       | 14       | 13       | 12       | 11       | 10       | 9          | 8          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | CACHE_MODE | BACKGROUND |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 7        | 6        | 5        | 4        | 3        | 2        | 1          | 0          |
|          | RESERVED |          | LOCK     |          | ENABLE   | ENABLE     |            |
|          | NONE     |          | R/W1TS   |          | R/W      | R/W        |            |
|          | 0h       |          | 0h       |          | 0h       | 0h         |            |

Table 14-3286. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                      |

Table 14-3287. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8484h         |

## Figure 14-1632. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_0 Name

## Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_0 Register

Table 14-3288. Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.111 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_0 Register

14.1.8.2.111.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_0 Register (Offset = 484h) [reset = 0h]

The FW Region 4 Permission 0 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 4 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-3288.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3289. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8488h         |

Figure 14-1633.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_1 Name

## Register

Table 14-3290.

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.112 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_1 Register

## 14.1.8.2.112.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_1 Register (Offset = 488h) [reset = 0h]

The FW Region 4 Permission 1 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 4 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-3290.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3291. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 848Ch         |

Figure 14-1634. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_2 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

Table 14-3292. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.113 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_2 Register

## 14.1.8.2.113.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_2 Register (Offset = 48Ch) [reset = 0h]

The FW Region 4 Permission 2 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 4 firewall.

Return to Summary Table

<!-- image -->

## Table 14-3292.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3293. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8490h         |

Figure 14-1635.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_START\_ADDRESS\_L Name Register

| 31              | 30              | 29                     | 28                     | 27              | 26              | 25              | 24              |
|-----------------|-----------------|------------------------|------------------------|-----------------|-----------------|-----------------|-----------------|
| START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L        | START_ADDRESS_L        | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L |
| 22              | 22              | 22                     | 22                     | 22              | 22              | 22              | 22              |
| 21              | 21              | 21                     | 21                     | 21              | 21              | 21              | 21              |
| 23 20 15        | 19              | 18                     | 17                     | 16              | START_ADDRESS_L | R/W 0h 14       | 13              |
| 12              | 12              | 12                     | 12                     | 12              | 12              | 12              | 12              |
| 11              | 11              | 11                     | 11                     | 11              | 11              | 11              | 11              |
| 10              | 10              | 10                     | 10                     | 10              | 10              | 10              | 10              |
| 9               | 8 3             | START_ADDRESS_L R/W 0h | START_ADDRESS_LSB R 0h | 7               | 6               | 5               | 4 0             |
|                 |                 |                        |                        | 2               | 2               | 2               | 2               |
|                 |                 |                        |                        | 1               | 1               | 1               | 1               |
|                 |                 |                        |                        | 0h              | 0h              | 0h              | 0h              |

Table 14-3294. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

<!-- image -->

14.1.8.2.114 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_START\_ADDRESS\_L Register

## 14.1.8.2.114.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_START\_ADDRESS\_L Register (Offset = 490h) [reset = 0h]

The FW Region 4 Start Address Low Register defines the start address bits 31 to 0 for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 4 firewall.

Return to Summary Table

<!-- image -->

14.1.8.2.115 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_START\_ADDRESS\_H Register

14.1.8.2.115.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_START\_ADDRESS\_H Register (Offset = 494h) [reset = 0h]

The FW Region 4 Start Address High Register defines the start address bits 47 to 32 for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 4 firewall.

Return to Summary Table

Table 14-3295. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8494h         |

## Figure 14-1636. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_START\_ADDRESS\_H

## Name Register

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

## Table 14-3296. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                  |
|-------|-----------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32.                 |
|       |                 |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

Table 14-3297. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 8498h         |

Figure 14-1637. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_END\_ADDRESS\_L Name

Register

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
|               |               |               |                        |               | 2             | 2             | 2             |
|               |               |               |                        |               | 1             | 1             | 1             |
|               |               |               |                        |               | FFFh          | FFFh          | FFFh          |

Table 14-3298. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

<!-- image -->

14.1.8.2.116 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_END\_ADDRESS\_L Register

## 14.1.8.2.116.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_END\_ADDRESS\_L Register (Offset = 498h) [reset = FFFh]

The FW Region 4 End Address Low Register defines the end address bits 31 to 0 to include for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 4 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.117 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_END\_ADDRESS\_H Register

14.1.8.2.117.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_END\_ADDRESS\_H Register (Offset = 49Ch) [reset = 0h]

The FW Region 4 End Address High Register defines the end address bits 47 to 32 to include for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 4 firewall.

Return to Summary Table

Table 14-3299. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 849Ch         |

Figure 14-1638. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_END\_ADDRESS\_H Name Register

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

Table 14-3300. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_4\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |
|       |               |        |         | Reset Source: domain_default_rst_mod_g_rst_n       |

Table 14-3301. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84A0h         |

Figure 14-1639. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_CONTROL Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25         | 24         |
|----------|----------|----------|----------|----------|----------|------------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 23       | 22       | 21       | 20       | 19       | 18       | 17         | 16         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 15       | 14       | 13       | 12       | 11       | 10       | 9          | 8          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | CACHE_MODE | BACKGROUND |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 7        | 6        | 5        | 4        | 3        | 2        | 1          | 0          |
|          | RESERVED |          | LOCK     |          | ENABLE   | ENABLE     |            |
|          | NONE     |          | R/W1TS   |          | R/W      | R/W        |            |
|          | 0h       |          | 0h       |          | 0h       | 0h         |            |

Table 14-3302. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                      |

<!-- image -->

14.1.8.2.118 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_CONTROL Register

## 14.1.8.2.118.1 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_CONTROL Register (Offset = 4A0h) [reset = 0h]

The FW Region 5 Control Register defines the control fields for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 5 firewall.

Return to Summary Table

<!-- image -->

14.1.8.2.119 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_0 Register

## 14.1.8.2.119.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_0 Register (Offset = 4A4h) [reset = 0h]

The FW Region 5 Permission 0 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 5 firewall.

Return to Summary Table

Table 14-3303. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84A4h         |

Figure 14-1640. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_0 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_0 Register

Table 14-3304. Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

## Table 14-3304. Field Descriptions (continued)

<!-- image -->

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_0 Register

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.120 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_1 Register

14.1.8.2.120.1

CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_1 Register (Offset = 4A8h) [reset = 0h]

The FW Region 5 Permission 1 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 5 firewall.

Return to Summary Table

Table 14-3305. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84A8h         |

Figure 14-1641. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_1 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

## Table 14-3306.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

## Table 14-3306. Field Descriptions (continued)

<!-- image -->

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_1 Register

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.121 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_2 Register

14.1.8.2.121.1

CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_2 Register (Offset = 4ACh) [reset = 0h]

The FW Region 5 Permission 2 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 5 firewall.

Return to Summary Table

Table 14-3307. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84ACh         |

Figure 14-1642. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_2 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

## Table 14-3308.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

## Table 14-3308. Field Descriptions (continued)

<!-- image -->

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_PERMISSION\_2 Register

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

14.1.8.2.122 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_START\_ADDRESS\_L Register

14.1.8.2.122.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_START\_ADDRESS\_L Register (Offset = 4B0h) [reset = 0h]

The FW Region 5 Start Address Low Register defines the start address bits 31 to 0 for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 5 firewall.

Return to Summary Table

Table 14-3309. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84B0h         |

Figure 14-1643.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_START\_ADDRESS\_L Name Register

| 31              | 30              | 29                     | 28                     | 27              | 26              | 25              | 24              |
|-----------------|-----------------|------------------------|------------------------|-----------------|-----------------|-----------------|-----------------|
| START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L        | START_ADDRESS_L        | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L |
| 22              | 22              | 22                     | 22                     | 22              | 22              | 22              | 22              |
| 21              | 21              | 21                     | 21                     | 21              | 21              | 21              | 21              |
| 23 20 15        | 19              | 18                     | 17                     | 16              | START_ADDRESS_L | R/W 0h 14       | 13              |
| 12              | 12              | 12                     | 12                     | 12              | 12              | 12              | 12              |
| 11              | 11              | 11                     | 11                     | 11              | 11              | 11              | 11              |
| 10              | 10              | 10                     | 10                     | 10              | 10              | 10              | 10              |
| 9               | 8 3             | START_ADDRESS_L R/W 0h | START_ADDRESS_LSB R 0h | 7               | 6               | 5               | 4 0             |
|                 |                 |                        |                        | 2               | 2               | 2               | 2               |
|                 |                 |                        |                        | 1               | 1               | 1               | 1               |
|                 |                 |                        |                        | 0h              | 0h              | 0h              | 0h              |

Table 14-3310. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

Table 14-3311. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84B4h         |

## Figure 14-1644. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_START\_ADDRESS\_H

## Name Register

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

Table 14-3312. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                  |
|-------|-----------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32.                 |
|       |                 |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

14.1.8.2.123 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_START\_ADDRESS\_H Register

## 14.1.8.2.123.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_START\_ADDRESS\_H Register (Offset = 4B4h) [reset = 0h]

The FW Region 5 Start Address High Register defines the start address bits 47 to 32 for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 5 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.124 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_END\_ADDRESS\_L Register

## 14.1.8.2.124.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_END\_ADDRESS\_L Register (Offset = 4B8h) [reset = FFFh]

The FW Region 5 End Address Low Register defines the end address bits 31 to 0 to include for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 5 firewall.

Return to Summary Table

Table 14-3313. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84B8h         |

Figure 14-1645. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_END\_ADDRESS\_L Name Register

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
|               |               |               |                        |               | 2             | 2             | 2             |
|               |               |               |                        |               | 1             | 1             | 1             |
|               |               |               |                        |               | FFFh          | FFFh          | FFFh          |

Table 14-3314. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

Table 14-3315. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84BCh         |

Figure 14-1646. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_END\_ADDRESS\_H Name Register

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

Table 14-3316. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |
|       |               |        |         | Reset Source: domain_default_rst_mod_g_rst_n       |

<!-- image -->

14.1.8.2.125 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_END\_ADDRESS\_H Register

## 14.1.8.2.125.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_5\_END\_ADDRESS\_H Register (Offset = 4BCh) [reset = 0h]

The FW Region 5 End Address High Register defines the end address bits 47 to 32 to include for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 5 firewall.

Return to Summary Table

<!-- image -->

14.1.8.2.126 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_CONTROL Register

## 14.1.8.2.126.1 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_CONTROL Register (Offset = 4C0h) [reset = 0h]

The FW Region 6 Control Register defines the control fields for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 6 firewall.

Return to Summary Table

Table 14-3317. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84C0h         |

Figure 14-1647. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_CONTROL Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25         | 24         |
|----------|----------|----------|----------|----------|----------|------------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 23       | 22       | 21       | 20       | 19       | 18       | 17         | 16         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 15       | 14       | 13       | 12       | 11       | 10       | 9          | 8          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | CACHE_MODE | BACKGROUND |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 7        | 6        | 5        | 4        | 3        | 2        | 1          | 0          |
|          | RESERVED |          | LOCK     |          | ENABLE   | ENABLE     |            |
|          | NONE     |          | R/W1TS   |          | R/W      | R/W        |            |
|          | 0h       |          | 0h       |          | 0h       | 0h         |            |

Table 14-3318. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                      |

Table 14-3319. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84C4h         |

Figure 14-1648. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_0 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

## Table 14-3320.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.127 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_0 Register

## 14.1.8.2.127.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_0 Register (Offset = 4C4h) [reset = 0h]

The FW Region 6 Permission 0 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 6 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-3320.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_0 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3321. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84C8h         |

Figure 14-1649. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_1 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

## Table 14-3322.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.128 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_1 Register

## 14.1.8.2.128.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_1 Register (Offset = 4C8h) [reset = 0h]

The FW Region 6 Permission 1 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 6 firewall.

Return to Summary Table

<!-- image -->

## Table 14-3322.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_1 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3323. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84CCh         |

Figure 14-1650. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_2 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

## Table 14-3324.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

<!-- image -->

14.1.8.2.129 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_2 Register

## 14.1.8.2.129.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_2 Register (Offset = 4CCh) [reset = 0h]

The FW Region 6 Permission 2 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 6 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

## Table 14-3324.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_PERMISSION\_2 Register Field Descriptions (continued)

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

Table 14-3325. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84D0h         |

Figure 14-1651.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_START\_ADDRESS\_L

## Name Register

| 31              | 30              | 29                     | 28                     | 27              | 26              | 25              | 24              |
|-----------------|-----------------|------------------------|------------------------|-----------------|-----------------|-----------------|-----------------|
| START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L        | START_ADDRESS_L        | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L |
| 22              | 22              | 22                     | 22                     | 22              | 22              | 22              | 22              |
| 21              | 21              | 21                     | 21                     | 21              | 21              | 21              | 21              |
| 23 20 15        | 19              | 18                     | 17                     | 16              | START_ADDRESS_L | R/W 0h 14       | 13              |
| 12              | 12              | 12                     | 12                     | 12              | 12              | 12              | 12              |
| 11              | 11              | 11                     | 11                     | 11              | 11              | 11              | 11              |
| 10              | 10              | 10                     | 10                     | 10              | 10              | 10              | 10              |
| 9               | 8 3             | START_ADDRESS_L R/W 0h | START_ADDRESS_LSB R 0h | 7               | 6               | 5               | 4 0             |
|                 |                 |                        |                        | 2               | 2               | 2               | 2               |
|                 |                 |                        |                        | 1               | 1               | 1               | 1               |
|                 |                 |                        |                        | 0h              | 0h              | 0h              | 0h              |

Table 14-3326. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

<!-- image -->

14.1.8.2.130 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_START\_ADDRESS\_L Register

## 14.1.8.2.130.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_START\_ADDRESS\_L Register (Offset = 4D0h) [reset = 0h]

The FW Region 6 Start Address Low Register defines the start address bits 31 to 0 for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 6 firewall.

Return to Summary Table

<!-- image -->

14.1.8.2.131 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_START\_ADDRESS\_H Register

14.1.8.2.131.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_START\_ADDRESS\_H Register (Offset = 4D4h) [reset = 0h]

The FW Region 6 Start Address High Register defines the start address bits 47 to 32 for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 6 firewall.

Return to Summary Table

Table 14-3327. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84D4h         |

## Figure 14-1652.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_START\_ADDRESS\_H Name Register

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

## Table 14-3328. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                  |
|-------|-----------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32.                 |
|       |                 |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

Table 14-3329. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84D8h         |

Figure 14-1653. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_END\_ADDRESS\_L Name Register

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
|               |               |               |                        |               | 2             | 2             | 2             |
|               |               |               |                        |               | 1             | 1             | 1             |
|               |               |               |                        |               | FFFh          | FFFh          | FFFh          |

Table 14-3330. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

<!-- image -->

14.1.8.2.132 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_END\_ADDRESS\_L Register

## 14.1.8.2.132.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_END\_ADDRESS\_L Register (Offset = 4D8h) [reset = FFFh]

The FW Region 6 End Address Low Register defines the end address bits 31 to 0 to include for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 6 firewall.

Return to Summary Table

<!-- image -->

14.1.8.2.133 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_END\_ADDRESS\_H Register

## 14.1.8.2.133.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_END\_ADDRESS\_H Register (Offset = 4DCh) [reset = 0h]

The FW Region 6 End Address High Register defines the end address bits 47 to 32 to include for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 6 firewall.

Return to Summary Table

Table 14-3331. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84DCh         |

Figure 14-1654. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_END\_ADDRESS\_H Name Register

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

Table 14-3332. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_6\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |
|       |               |        |         | Reset Source: domain_default_rst_mod_g_rst_n       |

Table 14-3333. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84E0h         |

Figure 14-1655. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_CONTROL Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25         | 24         |
|----------|----------|----------|----------|----------|----------|------------|------------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 23       | 22       | 21       | 20       | 19       | 18       | 17         | 16         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED   | RESERVED   |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE       | NONE       |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 15       | 14       | 13       | 12       | 11       | 10       | 9          | 8          |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | CACHE_MODE | BACKGROUND |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W        | R/W        |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h         | 0h         |
| 7        | 6        | 5        | 4        | 3        | 2        | 1          | 0          |
|          | RESERVED |          | LOCK     |          | ENABLE   | ENABLE     |            |
|          | NONE     |          | R/W1TS   |          | R/W      | R/W        |            |
|          | 0h       |          | 0h       |          | 0h       | 0h         |            |

Table 14-3334. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_CONTROL Register Field Descriptions

| Bit   | Field      | Type   | Reset   | Description                                                                                                                                                                                              |
|-------|------------|--------|---------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:10 | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 9     | CACHE_MODE | R/W    | 0h      | Cache mode for region. Set to 1 to check cache permissions. Set to 0 to ignore cache permissions. Reset Source: domain_default_rst_mod_g_rst_n                                                           |
| 8     | BACKGROUND | R/W    | 0h      | Background enable for region. There can be 1 backgroun region per FW and foreground regions can have overlapping addresses only with the background region. Reset Source: domain_default_rst_mod_g_rst_n |
| 7:5   | RESERVED   | NONE   | 0h      | Reserved                                                                                                                                                                                                 |
| 4     | LOCK       | R/W1TS | 0h      | Lock region. Once set region values cannot be modified. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                     |
| 3:0   | ENABLE     | R/W    | 0h      | Enable region. A value of 0xA enables, others disable. Reset Source: domain_default_rst_mod_g_rst_n                                                                                                      |

<!-- image -->

14.1.8.2.134 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_CONTROL Register

## 14.1.8.2.134.1 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_CONTROL Register (Offset = 4E0h) [reset = 0h]

The FW Region 7 Control Register defines the control fields for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 7 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.135 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_0 Register

## 14.1.8.2.135.1

CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_0 Register (Offset = 4E4h) [reset = 0h]

The FW Region 7 Permission 0 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 7 firewall.

Return to Summary Table

Table 14-3335. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84E4h         |

Figure 14-1656. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_0 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

## Table 14-3336.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_0 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

## Table 14-3336. Field Descriptions (continued)

<!-- image -->

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_0 Register

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.136 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_1 Register

## 14.1.8.2.136.1 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_1 Register

(Offset = 4E8h) [reset = 0h]

The FW Region 7 Permission 1 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 7 firewall.

Return to Summary Table

Table 14-3337. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84E8h         |

Figure 14-1657. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_1 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

## Table 14-3338.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_1 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

## Table 14-3338. Field Descriptions (continued)

<!-- image -->

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_1 Register

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.137 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_2 Register

14.1.8.2.137.1

CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_2 Register (Offset = 4ECh) [reset = 0h]

The FW Region 7 Permission 2 Register defines the permissions for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 7 firewall.

Return to Summary Table

Table 14-3339. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84ECh         |

Figure 14-1658. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_2 Name Register

| 31                 | 30                      | 29                | 28                 | 27                 | 26                      | 25                | 24                 |
|--------------------|-------------------------|-------------------|--------------------|--------------------|-------------------------|-------------------|--------------------|
| RESERVED           | RESERVED                | RESERVED          | RESERVED           | RESERVED           | RESERVED                | RESERVED          | RESERVED           |
| NONE               | NONE                    | NONE              | NONE               | NONE               | NONE                    | NONE              | NONE               |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 23                 | 22                      | 21                | 20                 | 19                 | 18                      | 17                | 16                 |
| PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            | PRIV_ID            | PRIV_ID                 | PRIV_ID           | PRIV_ID            |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 15                 | 14                      | 13                | 12                 | 11                 | 10                      | 9                 | 8                  |
| NONSEC_USE R_DEBUG | NONSEC_USE R_CACHEABL E | NONSEC_USE R_READ | NONSEC_USE R_WRITE | NONSEC_SUP V_DEBUG | NONSEC_SUP V_CACHEABL E | NONSEC_SUP V_READ | NONSEC_SUP V_WRITE |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |
| 7                  | 6                       | 5                 | 4                  | 3                  | 2                       | 1                 | 0                  |
| SEC_USER_D EBUG    | SEC_USER_C ACHEABLE     | SEC_USER_R EAD    | SEC_USER_W RITE    | SEC_SUPV_D EBUG    | SEC_SUPV_C ACHEABLE     | SEC_SUPV_R EAD    | SEC_SUPV_W RITE    |
| R/W                | R/W                     | R/W               | R/W                | R/W                | R/W                     | R/W               | R/W                |
| 0h                 | 0h                      | 0h                | 0h                 | 0h                 | 0h                      | 0h                | 0h                 |

## Table 14-3340.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_2 Register Field Descriptions

| Bit   | Field                  | Type   | Reset   | Description                                                                     |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------|
| 31:24 | RESERVED               | NONE   | 0h      | Reserved                                                                        |
| 23:16 | PRIV_ID                | R/W    | 0h      | Allowed privid. Reset Source: domain_default_rst_mod_g_rst_n                    |
| 15    | NONSEC_USER_DEBUG      | R/W    | 0h      | Non-secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
| 14    | NONSEC_USER_CACHE ABLE | R/W    | 0h      | Non-secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
| 13    | NONSEC_USER_READ       | R/W    | 0h      | Non-secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |

## Table 14-3340. Field Descriptions (continued)

<!-- image -->

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_PERMISSION\_2 Register

|   Bit | Field                  | Type   | Reset   | Description                                                                           |
|-------|------------------------|--------|---------|---------------------------------------------------------------------------------------|
|    12 | NONSEC_USER_WRITE      | R/W    | 0h      | Non-secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|    11 | NONSEC_SUPV_DEBUG      | R/W    | 0h      | Non-secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|    10 | NONSEC_SUPV_CACHE ABLE | R/W    | 0h      | Non-secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n |
|     9 | NONSEC_SUPV_READ       | R/W    | 0h      | Non-secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n      |
|     8 | NONSEC_SUPV_WRITE      | R/W    | 0h      | Non-secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     7 | SEC_USER_DEBUG         | R/W    | 0h      | Secure user debug allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     6 | SEC_USER_CACHEABL E    | R/W    | 0h      | Secure user cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n           |
|     5 | SEC_USER_READ          | R/W    | 0h      | Secure user read allowed. Reset Source: domain_default_rst_mod_g_rst_n                |
|     4 | SEC_USER_WRITE         | R/W    | 0h      | Secure user write allowed. Reset Source: domain_default_rst_mod_g_rst_n               |
|     3 | SEC_SUPV_DEBUG         | R/W    | 0h      | Secure supervisor debug allowed. Reset Source: domain_default_rst_mod_g_rst_n         |
|     2 | SEC_SUPV_CACHEABL E    | R/W    | 0h      | Secure supervisor cacheable allowed. Reset Source: domain_default_rst_mod_g_rst_n     |
|     1 | SEC_SUPV_READ          | R/W    | 0h      | Secure supervisor read allowed. Reset Source: domain_default_rst_mod_g_rst_n          |
|     0 | SEC_SUPV_WRITE         | R/W    | 0h      | Secure supervisor write allowed. Reset Source: domain_default_rst_mod_g_rst_n         |

<!-- image -->

14.1.8.2.138 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_START\_ADDRESS\_L Register

## 14.1.8.2.138.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_START\_ADDRESS\_L Register (Offset = 4F0h) [reset = 0h]

The FW Region 7 Start Address Low Register defines the start address bits 31 to 0 for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 7 firewall.

Return to Summary Table

Table 14-3341. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84F0h         |

Figure 14-1659.

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_START\_ADDRESS\_L Name Register

| 31              | 30              | 29                     | 28                     | 27              | 26              | 25              | 24              |
|-----------------|-----------------|------------------------|------------------------|-----------------|-----------------|-----------------|-----------------|
| START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L        | START_ADDRESS_L        | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L | START_ADDRESS_L |
| 22              | 22              | 22                     | 22                     | 22              | 22              | 22              | 22              |
| 21              | 21              | 21                     | 21                     | 21              | 21              | 21              | 21              |
| 23 20 15        | 19              | 18                     | 17                     | 16              | START_ADDRESS_L | R/W 0h 14       | 13              |
| 12              | 12              | 12                     | 12                     | 12              | 12              | 12              | 12              |
| 11              | 11              | 11                     | 11                     | 11              | 11              | 11              | 11              |
| 10              | 10              | 10                     | 10                     | 10              | 10              | 10              | 10              |
| 9               | 8 3             | START_ADDRESS_L R/W 0h | START_ADDRESS_LSB R 0h | 7               | 6               | 5               | 4 0             |
|                 |                 |                        |                        | 2               | 2               | 2               | 2               |
|                 |                 |                        |                        | 1               | 1               | 1               | 1               |
|                 |                 |                        |                        | 0h              | 0h              | 0h              | 0h              |

Table 14-3342. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_START\_ADDRESS\_L Register Field Descriptions

| Bit   | Field             | Type   | Reset   | Description                                                                                                                              |
|-------|-------------------|--------|---------|------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | START_ADDRESS_L   | R/W    | 0h      | Start address bits 31 to 12. Lowest 12 bits are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | START_ADDRESS_LSB | R      | 0h      | Start address bits 11 to 0 are forced to 0 as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n                  |

Table 14-3343. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84F4h         |

## Figure 14-1660. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_START\_ADDRESS\_H

## Name Register

Table 14-3344.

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

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_START\_ADDRESS\_H Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                  |
|-------|-----------------|--------|---------|----------------------------------------------|
| 31:16 | RESERVED        | NONE   | 0h      | Reserved                                     |
| 15:0  | START_ADDRESS_H | R/W    | 0h      | Start address bits 47 to 32.                 |
|       |                 |        |         | Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

14.1.8.2.139 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_START\_ADDRESS\_H Register

## 14.1.8.2.139.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_START\_ADDRESS\_H Register (Offset = 4F4h) [reset = 0h]

The FW Region 7 Start Address High Register defines the start address bits 47 to 32 for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 7 firewall.

Return to Summary Table

<!-- image -->

[www.ti.com](https://www.ti.com/)

14.1.8.2.140 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_END\_ADDRESS\_L Register

## 14.1.8.2.140.1

CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_END\_ADDRESS\_L Register (Offset = 4F8h) [reset = FFFh]

The FW Region 7 End Address Low Register defines the end address bits 31 to 0 to include for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 7 firewall.

Return to Summary Table

Table 14-3345. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84F8h         |

Figure 14-1661. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_END\_ADDRESS\_L Name Register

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
|               |               |               |                        |               | 2             | 2             | 2             |
|               |               |               |                        |               | 1             | 1             | 1             |
|               |               |               |                        |               | FFFh          | FFFh          | FFFh          |

Table 14-3346. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_END\_ADDRESS\_L Register Field Descriptions

| Bit   | Field           | Type   | Reset   | Description                                                                                                                                                     |
|-------|-----------------|--------|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 31:12 | END_ADDRESS_L   | R/W    | 0h      | End address bits 31 to 12 to include in the match. Lowest 12 bits are forced to 1s as address must be 4KB aligned. Reset Source: domain_default_rst_mod_g_rst_n |
| 11:0  | END_ADDRESS_LSB | R      | FFFh    | End address bits 11 to 0 are forced to 1s as address must be 4KB aligned minus 1. Reset Source: domain_default_rst_mod_g_rst_n                                  |

Table 14-3347. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 4502 84FCh         |

Figure 14-1662. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_END\_ADDRESS\_H Name Register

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

Table 14-3348. CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_END\_ADDRESS\_H Register Field Descriptions

| Bit   | Field         | Type   | Reset   | Description                                        |
|-------|---------------|--------|---------|----------------------------------------------------|
| 31:16 | RESERVED      | NONE   | 0h      | Reserved                                           |
| 15:0  | END_ADDRESS_H | R/W    | 0h      | End address bits 47 to 32 to include in the match. |
|       |               |        |         | Reset Source: domain_default_rst_mod_g_rst_n       |

<!-- image -->

14.1.8.2.141 CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_END\_ADDRESS\_H Register

## 14.1.8.2.141.1

## CBASS\_IPCSS\_FW\_ISA3SS\_AM62\_MAIN\_0\_IPCSS\_VBM\_DST\_FW\_REGION\_7\_END\_ADDRESS\_H Register (Offset = 4FCh) [reset = 0h]

The FW Region 7 End Address High Register defines the end address bits 47 to 32 to include for the target Isa3ss\_am62\_main\_0.ipcss\_vbm\_dst region 7 firewall.

Return to Summary Table

<!-- image -->

## 14.1.8.2.142 CBASS\_IPCSS\_GLB\_PID Register

## 14.1.8.2.142.1 CBASS\_IPCSS\_GLB\_PID Register (Offset = 0h) [reset = 66000102h]

The Revision Register contains the major and minor revisions for the module.

Return to Summary Table

## Table 14-3349. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 45B0 1000h         |

## Figure 14-1663. CBASS\_IPCSS\_GLB\_PID Name Register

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

## Table 14-3350. CBASS\_IPCSS\_GLB\_PID Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                                                |
|-------|---------|--------|---------|--------------------------------------------------------------------------------------------|
| 31:30 | SCHEME  | R      | 1h      | PID register scheme Reset Source: domain_default_rst_mod_g_rst_n                           |
| 29:28 | BU      | R      | 2h      | Business Unit: 10 = Processors Reset Source: domain_default_rst_mod_g_rst_n                |
| 27:16 | FUNC    | R      | 600h    | Module ID Reset Source: domain_default_rst_mod_g_rst_n                                     |
| 15:11 | RTL     | R      | 0h      | RTL revision. Will vary depending on release. Reset Source: domain_default_rst_mod_g_rst_n |
| 10:8  | MAJOR   | R      | 1h      | Major revision Reset Source: domain_default_rst_mod_g_rst_n                                |
| 7:6   | CUSTOM  | R      | 0h      | Custom Reset Source: domain_default_rst_mod_g_rst_n                                        |
| 5:0   | MINOR   | R      | 2h      | Minor revision Reset Source: domain_default_rst_mod_g_rst_n                                |

## 14.1.8.2.143 CBASS\_IPCSS\_GLB\_DESTINATION\_ID Register

## 14.1.8.2.143.1 CBASS\_IPCSS\_GLB\_DESTINATION\_ID Register (Offset = 4h) [reset = 0h]

The Destination ID Register defines the destination ID value for error messages.

Return to Summary Table

## Table 14-3351. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 45B0 1004h         |

## Figure 14-1664. CBASS\_IPCSS\_GLB\_DESTINATION\_ID Name Register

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

## Table 14-3352. CBASS\_IPCSS\_GLB\_DESTINATION\_ID Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                      |
|-------|----------|--------|---------|------------------------------------------------------------------|
| 31:8  | RESERVED | NONE   | 0h      | Reserved                                                         |
| 7:0   | DEST_ID  | R/W    | 0h      | The destination ID. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.1.8.2.144 CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_CONTROL Register

## 14.1.8.2.144.1 CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_CONTROL Register (Offset = 20h) [reset = 0h]

The Exception Logging Control Register controls the exception logging.

Return to Summary Table

Table 14-3353. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 45B0 1020h         |

## Figure 14-1665. CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_CONTROL Name Register

| 31       | 30       | 29       | 28       | 27       | 26       | 25            | 24        |
|----------|----------|----------|----------|----------|----------|---------------|-----------|
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED  |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h        |
| 23       | 22       | 21       | 20       | 19       | 18       | 17            | 16        |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED  |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h        |
| 15       | 14       | 13       | 12       | 11       | 10       | 9             | 8         |
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED      | RESERVED  |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE          | NONE      |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h            | 0h        |
| 7        | 6        | 5        | 4        | 3        | 2        | 1             | 0         |
|          |          | RESERVED |          |          |          | DISABLE_PEN D | DISABLE_F |
|          |          | NONE     |          |          |          | R/W           | R/W       |
|          |          | 0h       |          |          |          | 0h            | 0h        |

## Table 14-3354. CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_CONTROL Register Field Descriptions

| Bit   | Field        | Type   | Reset   | Description                                                                     |
|-------|--------------|--------|---------|---------------------------------------------------------------------------------|
| 31:2  | RESERVED     | NONE   | 0h      | Reserved                                                                        |
| 1     | DISABLE_PEND | R/W    | 0h      | Disables logging pending when set. Reset Source: domain_default_rst_mod_g_rst_n |
| 0     | DISABLE_F    | R/W    | 0h      | Disables logging when set. Reset Source: domain_default_rst_mod_g_rst_n         |

## 14.1.8.2.145 CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_HEADER0 Register

## 14.1.8.2.145.1 CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_HEADER0 Register (Offset = 24h) [reset = 0h]

The Exception Logging Header 0 Register contains the first word of the header.

Return to Summary Table

Table 14-3355. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 45B0 1024h         |

## Figure 14-1666. CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_HEADER0 Name Register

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

## Table 14-3356. CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_HEADER0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                  |
|-------|---------|--------|---------|--------------------------------------------------------------|
| 31:24 | TYPE_F  | R      | 0h      | Type. Reset Source: domain_default_rst_mod_g_rst_n           |
| 23:8  | SRC_ID  | R      | 0h      | Source ID. Reset Source: domain_default_rst_mod_g_rst_n      |
| 7:0   | DEST_ID | R      | 0h      | Destination ID. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.1.8.2.146 CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_HEADER1 Register

## 14.1.8.2.146.1 CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_HEADER1 Register (Offset = 28h) [reset = 0h]

The Exception Logging Header 1 Register contains the second word of the header.

Return to Summary Table

Table 14-3357. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 45B0 1028h         |

## Figure 14-1667. CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_HEADER1 Name Register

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

## Table 14-3358. CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_HEADER1 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                         |
|-------|----------|--------|---------|-----------------------------------------------------|
| 31:24 | GROUP    | R      | 0h      | Group. Reset Source: domain_default_rst_mod_g_rst_n |
| 23:16 | CODE     | R      | 0h      | Code. Reset Source: domain_default_rst_mod_g_rst_n  |
| 15:0  | RESERVED | NONE   | 0h      | Reserved                                            |

## 14.1.8.2.147 CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_DATA0 Register

## 14.1.8.2.147.1 CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_DATA0 Register (Offset = 2Ch) [reset = 0h]

The Exception Logging Data 0 Register contains the first word of the data.

Return to Summary Table

Table 14-3359. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 45B0 102Ch         |

Figure 14-1668. CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_DATA0 Name Register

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

## Table 14-3360. CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_DATA0 Register Field Descriptions

| Bit   | Field   | Type   | Reset   | Description                                                         |
|-------|---------|--------|---------|---------------------------------------------------------------------|
| 31:0  | ADDR_L  | R      | 0h      | Address lower 32 bits. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.1.8.2.148 CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_DATA1 Register

## 14.1.8.2.148.1 CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_DATA1 Register (Offset = 30h) [reset = 0h]

The Exception Logging Data 1 Register contains the second word of the data.

Return to Summary Table

## Table 14-3361. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 45B0 1030h         |

Figure 14-1669. CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_DATA1 Name Register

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

## Table 14-3362. CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_DATA1 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                         |
|-------|----------|--------|---------|---------------------------------------------------------------------|
| 31:16 | RESERVED | NONE   | 0h      | Reserved                                                            |
| 15:0  | ADDR_H   | R      | 0h      | Address upper 16 bits. Reset Source: domain_default_rst_mod_g_rst_n |

## 14.1.8.2.149 CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_DATA2 Register

## 14.1.8.2.149.1 CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_DATA2 Register (Offset = 34h) [reset = 0h]

The Exception Logging Data 2 Register contains the third word of the data.

Return to Summary Table

Table 14-3363. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 45B0 1034h         |

Figure 14-1670. CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_DATA2 Name Register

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

## Table 14-3364. CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_DATA2 Register Field Descriptions

| Bit   | Field     | Type   | Reset   | Description                                             |
|-------|-----------|--------|---------|---------------------------------------------------------|
| 31:28 | RESERVED  | NONE   | 0h      | Reserved                                                |
| 27:16 | ROUTEID   | R      | 0h      | Route ID. Reset Source: domain_default_rst_mod_g_rst_n  |
| 15:14 | RESERVED  | NONE   | 0h      | Reserved                                                |
| 13    | WRITE     | R      | 0h      | Write. Reset Source: domain_default_rst_mod_g_rst_n     |
| 12    | READ      | R      | 0h      | Read. Reset Source: domain_default_rst_mod_g_rst_n      |
| 11    | DEBUG     | R      | 0h      | Debug. Reset Source: domain_default_rst_mod_g_rst_n     |
| 10    | CACHEABLE | R      | 0h      | Cacheable. Reset Source: domain_default_rst_mod_g_rst_n |
| 9     | PRIV      | R      | 0h      | Priv. Reset Source: domain_default_rst_mod_g_rst_n      |
| 8     | SECURE    | R      | 0h      | Secure. Reset Source: domain_default_rst_mod_g_rst_n    |

<!-- image -->

<!-- image -->

## Table 14-3364. CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_DATA2 Register Field Descriptions (continued)

| Bit   | Field   | Type   | Reset   | Description                                           |
|-------|---------|--------|---------|-------------------------------------------------------|
| 7:0   | PRIV_ID | R      | 0h      | Priv ID. Reset Source: domain_default_rst_mod_g_rst_n |

## 14.1.8.2.150 CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_DATA3 Register

## 14.1.8.2.150.1 CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_DATA3 Register (Offset = 38h) [reset = 0h]

The Exception Logging Data 3 Register contains the fourth word of the data.

Return to Summary Table

## Table 14-3365. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 45B0 1038h         |

Figure 14-1671. CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_DATA3 Name Register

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

## Table 14-3366. CBASS\_IPCSS\_GLB\_EXCEPTION\_LOGGING\_DATA3 Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                              |
|-------|----------|--------|---------|----------------------------------------------------------|
| 31:10 | RESERVED | NONE   | 0h      | Reserved                                                 |
| 9:0   | BYTECNT  | R      | 0h      | Byte count. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->

<!-- image -->

## 14.1.8.2.151 CBASS\_IPCSS\_GLB\_EXCEPTION\_PEND\_SET Register

## 14.1.8.2.151.1 CBASS\_IPCSS\_GLB\_EXCEPTION\_PEND\_SET Register (Offset = 40h) [reset = 0h]

The Exception Logging Pending Set Register allows to set the pend signal.

Return to Summary Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 45B0 1040h         |

## Table 14-3367. Instance Table

Figure 14-1672. CBASS\_IPCSS\_GLB\_EXCEPTION\_PEND\_SET Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | PEND_SET |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TS   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-3368. CBASS\_IPCSS\_GLB\_EXCEPTION\_PEND\_SET Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                 |
|-------|----------|--------|---------|---------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                    |
| 0     | PEND_SET | R/W1TS | 0h      | Write a 1 to set the exception pend signal. |

## 14.1.8.2.152 CBASS\_IPCSS\_GLB\_EXCEPTION\_PEND\_CLEAR Register

## 14.1.8.2.152.1 CBASS\_IPCSS\_GLB\_EXCEPTION\_PEND\_CLEAR Register (Offset = 44h) [reset = 0h]

The Exception Logging Pending Clear Register allows to clear the pend signal.

Return to Summary Table

## Table 14-3369. Instance Table

| Instance Name   | Physical Address   |
|-----------------|--------------------|
| CBASS_IPCSS0    | 45B0 1044h         |

Figure 14-1673. CBASS\_IPCSS\_GLB\_EXCEPTION\_PEND\_CLEAR Name Register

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
| RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | RESERVED | PEND_CLR |
| NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | NONE     | R/W1TC   |
| 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       | 0h       |

## Table 14-3370. CBASS\_IPCSS\_GLB\_EXCEPTION\_PEND\_CLEAR Register Field Descriptions

| Bit   | Field    | Type   | Reset   | Description                                                                                |
|-------|----------|--------|---------|--------------------------------------------------------------------------------------------|
| 31:1  | RESERVED | NONE   | 0h      | Reserved                                                                                   |
| 0     | PEND_CLR | R/W1TC | 0h      | Write a 1 to clear the exception pend signal. Reset Source: domain_default_rst_mod_g_rst_n |

<!-- image -->